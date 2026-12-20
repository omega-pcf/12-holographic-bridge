"""
Shared utilities for figure generation.

This module contains helper functions common to multiple generators:
- The determinism pins EVERY figure draws through (apply_rc)
- Matplotlib configuration
- Plotting functions
- Data processing
- Mathematical constants
"""

import os

# Deterministic PDFs: matplotlib writes the wall clock into /CreationDate
# unless SOURCE_DATE_EPOCH is set, so every run would rewrite these bytes
# and leave `git status images/` dirty.  Pinned to the timestamp of the
# round's own last figure render (2026-12-04 21:14:58 -06:00, the render
# behind images/fig_background.pdf), and FORCED rather than defaulted: a
# build or a release exports its own SOURCE_DATE_EPOCH, which matplotlib
# would stamp into every figure and drift the committed bytes on each
# release.  Set before matplotlib is imported and re-forced inside
# apply_rc(), the only path a generator may draw through.
SOURCE_DATE_EPOCH = "1796440498"
os.environ["SOURCE_DATE_EPOCH"] = SOURCE_DATE_EPOCH

import matplotlib
import matplotlib.pyplot as plt
import numpy as np
from pathlib import Path

# Matplotlib configuration for academic publication
# Professional style, high resolution, appropriate typography
plt.style.use("seaborn-v0_8-paper")  # Professional base style
matplotlib.rcParams.update({
    # Typography
    "font.family": "serif",
    "font.serif": ["DejaVu Serif", "Liberation Serif", "Computer Modern Roman", "serif"],
    "font.size": 10,
    "axes.labelsize": 10,
    "axes.titlesize": 12,

    "xtick.labelsize": 9,
    "ytick.labelsize": 9,
    "legend.fontsize": 9,
    "figure.titlesize": 12,
    
    # Resolution and format
    "figure.dpi": 300,
    "savefig.dpi": 300,
    "savefig.format": "pdf",
    "savefig.bbox": "tight",
    "savefig.pad_inches": 0.1,

    # Type 42 (TrueType/CID) embeds /ToUnicode, so pdftotext reads the
    # figures back; the default Type 3 does not.
    "pdf.fonttype": 42,
    "pdf.use14corefonts": False,

    # Without a salt the SVG backend mints a fresh uuid4 per render, so an
    # svg figure would change on every single run.
    "svg.hashsalt": "omega-pcf-figures",

    # Line quality
    "lines.linewidth": 1.5,
    "lines.markersize": 4,
    "axes.linewidth": 1.0,

    # Colors
    "axes.prop_cycle": plt.cycler(
        "color",
        ["#1f77b4", "#ff7f0e", "#2ca02c", "#d62728", "#9467bd", "#8c564b"]
    ),
})


def apply_rc() -> None:
    """Apply the shared pins; call it once BEFORE each figure.

    Per figure and not once at import, because:

    * The round's drivers reset ``rcParams`` to ``rcParamsDefault`` when
      they finish and set only their own font keys, so the publication
      style above would reach the FIRST figure of a run and nothing after
      it — the output would depend on the registry order.  Starting each
      figure from ``matplotlib.rcdefaults()`` gives every one the baseline
      the author's scripts ran on (matplotlib's defaults): keeping the
      style's ``figure.dpi = 300`` instead would move the pixel
      thresholds of fig_background's text-collision layout and change his
      drawing.
    * The pins are re-forced, never ``setdefault``: an ambient
      ``SOURCE_DATE_EPOCH`` (a release exports one) must not win.

    The drivers then set their own ``font.family`` / ``mathtext.fontset``
    on top; the pipeline owns only the date and the font embedding, never
    the author's numerics.
    """
    os.environ["SOURCE_DATE_EPOCH"] = SOURCE_DATE_EPOCH  # FORCED, never defaulted
    matplotlib.rcdefaults()
    # Type 42 (TrueType/CID) embeds /ToUnicode, so pdftotext reads the
    # mathematical glyphs back; Type 3 mangles them on older matplotlib.
    matplotlib.rcParams["pdf.fonttype"] = 42
    matplotlib.rcParams["pdf.use14corefonts"] = False
    # Without a salt the SVG backend mints a fresh uuid4 per render.
    matplotlib.rcParams["svg.hashsalt"] = "omega-pcf-figures"
    # Family defaults for a figure that declares no fonts of its own.
    matplotlib.rcParams["font.family"] = "sans-serif"
    matplotlib.rcParams["font.sans-serif"] = ["DejaVu Sans"]
    matplotlib.rcParams["mathtext.fontset"] = "dejavusans"


# Mathematical constants relevant to the paper
PHI = (1 + np.sqrt(5)) / 2  # Golden ratio
PI = np.pi
E = np.e


def setup_figure(width: float = 6.0, height: float = 4.0, dpi: int = 300) -> tuple[plt.Figure, plt.Axes]:
    """
    Create a figure with standard configuration for the paper.
    
    Args:
        width: Figure width in inches (default: 6.0, approx. \textwidth/2 in LaTeX)
        height: Figure height in inches (default: 4.0)
        dpi: Resolution (default: 300, high quality)
    
    Returns:
        Tuple (fig, ax) ready to use
    """
    fig, ax = plt.subplots(figsize=(width, height), dpi=dpi)
    return fig, ax


def save_figure(
    fig: plt.Figure,
    output_path: Path,
    formats: list[str] | None = None,
    verbose: bool = False
) -> None:
    """
    Save a figure in one or more formats.
    
    Args:
        fig: Matplotlib figure
        output_path: Base path (without extension)
        formats: List of formats (default: ["png", "svg", "pdf"])
        verbose: If True, show information
    """
    if formats is None:
        formats = ["pdf", "svg"]
    
    output_path.parent.mkdir(parents=True, exist_ok=True)
    
    for fmt in formats:
        # If output_path already has an extension that matches fmt, use it directly
        # Otherwise, add/replace extension
        if output_path.suffix == f".{fmt}":
            full_path = output_path
        else:
            full_path = output_path.with_suffix(f".{fmt}")
            
        # Use high DPI for raster, vector formats handle themselves
        dpi = 300 if fmt == "png" else None
        
        try:
            fig.savefig(full_path, format=fmt, bbox_inches="tight", dpi=dpi, pad_inches=0.02)
            if verbose:
                print(f"    Saved: {full_path}")
        except Exception as e:
            print(f"    ⚠ Error saving {fmt}: {e}")


def close_all() -> None:
    """Close all open figures (useful for cleanup)."""
    plt.close("all")
