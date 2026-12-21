"""puente — the delivered `figuras_puente.py` wired into the family registry.

Routing only (docs/figures.md): the author's driver draws with relative
paths and saves every plate into ITS OWN working directory, so each entry
here runs its function inside one shared temporary directory and installs
the plates it produced into the output directory (`images/`), plus the
plates `main_en.tex` shares into the sibling `images_en/`. The driver's
numerics, asserts, drawing code and delivered math are never touched:
`figuras_puente.py` is imported verbatim and only its `FIGS` callables
are called from here, in the delivered `FIGS` order.

Registered entries run in the registry's sorted order, which preserves
the delivered dependencies: every `figNN` name sorts before `fig_pares`
(`_` > digit), so the join intermediates `fig13`, `fig14`, `fig18`,
`fig19` and `fig18c` exist in the shared work directory by the time
`fig_pares` reads them back; `laminas_palacio` sorts last and nothing
depends on it.

`epilogo_pantera.png` has no generator: it is delivered content (the
excluded zip's plate, recorded in docs/figures.md) and this module never
writes it.
"""

import os
import shutil
import sys
import tempfile
from pathlib import Path

from generators import register

_HERE = Path(__file__).resolve().parent  # scripts/figures/generators
_FIGDIR = _HERE.parent  # scripts/figures
if str(_FIGDIR) not in sys.path:
    sys.path.insert(0, str(_FIGDIR))

import figuras_puente as delivered  # noqa: E402  (importable: RUN_FIGS is unset)

# The plates each delivered callable installs, by function name.
# Nothing else is copied out of the work directory: the join
# intermediates stay there, and `fig1819_garganta_corte.png` (the
# non-`c` join that `fig_pares` also draws) is not part of either
# document's `artifacts[].figures` and so is never installed.
_PLATES: dict[str, tuple[str, ...]] = {
    "laminas_palacio": (
        "fig01_toro.png",
        "fig06_anidamiento.png",
        "fig12_plano_termino.png",
        "fig22_cadena_cerrada.png",
    ),
    "fig00": ("fig00_recorrido.png",),
    "fig00_en": ("fig00_route.png",),
    "fig00b": ("fig00b_miniaturas.png",),
    "fig02": ("fig02_esquinas.png",),
    "fig03": ("fig03_recta.png",),
    "fig05": ("fig05_cierres.png",),
    "fig07": ("fig07_paso_toro.png",),
    "fig08": ("fig08_sym.png",),
    "fig09": ("fig09_K.png",),
    "fig10": ("fig10_horociclos.png",),
    "fig11": ("fig11_orbifold.png",),
    "fig13": (),  # join intermediate for fig_pares
    "fig14": (),  # join intermediate for fig_pares
    "fig15": ("fig15_icosaedro.png",),
    "fig16": ("fig16_hopf_nudo.png",),
    "fig17": ("fig17_E8.png",),
    "fig18": (),  # join intermediate for fig_pares
    "fig18c": (),  # join intermediate for fig_pares
    "fig19": (),  # join intermediate for fig_pares
    "fig20": ("fig20_mas_alla.png",),
    "fig23": ("fig23_icosaedro_E8.png",),
    "fig24": ("fig24_anillo_densifica.png",),
    "fig25": ("fig25_diamante_E8.png",),
    "fig26": ("fig26_compacta.png",),
    "fig_pares": (
        "fig1314_capa_hexagono.png",
        "fig1819c_garganta_cubos_corte.png",
    ),
}

_WORK: Path | None = None


def _workdir() -> Path:
    """One temporary working directory per process: the join intermediates
    must survive between the entries that draw them and `fig_pares`."""
    global _WORK
    if _WORK is None:
        _WORK = Path(tempfile.mkdtemp(prefix="pcf-puente-"))
    return _WORK


def _install(output_dir: Path, plates: tuple[str, ...], verbose: bool) -> None:
    """Move the plates this entry produced from the work directory into
    `images/`, and — except the Spanish route map, which only `main.tex`
    includes — into the sibling `images_en/` the English document reads."""
    work = _workdir()
    en_dir = output_dir.parent / "images_en"
    for plate in plates:
        src = work / plate
        if not src.is_file():
            raise FileNotFoundError(f"{plate}: the delivered function did not write it into {work}")
        shutil.copyfile(src, output_dir / plate)
        if output_dir.name == "images" and plate != "fig00_recorrido.png":
            en_dir.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(src, en_dir / plate)
        if verbose:
            print(f"  → installed {plate}")


def _entry(fn, plates: tuple[str, ...]):
    """Wrap one delivered callable as a registry entry (signature
    `(output_dir: Path, verbose: bool = None)`), running it in the shared
    work directory and installing its plates afterwards."""

    def run(output_dir: Path, verbose: bool = False) -> None:
        work = _workdir()
        cwd = os.getcwd()
        os.chdir(work)  # the driver saves by relative name into the CWD
        try:
            fn()
        finally:
            os.chdir(cwd)
        _install(output_dir, plates, verbose)

    run.__name__ = fn.__name__
    run.__qualname__ = fn.__qualname__
    run.__doc__ = fn.__doc__
    return run


# The registry carries exactly the delivered FIGS list — every callable
# the author's driver runs, with the plates it installs named above.
_delivered_names = {fn.__name__ for fn in delivered.FIGS}
if _delivered_names != set(_PLATES):
    raise RuntimeError(
        "figuras_puente.FIGS and the routing table disagree: "
        f"only in FIGS {sorted(_delivered_names - set(_PLATES))}, "
        f"only in the table {sorted(set(_PLATES) - _delivered_names)}"
    )
for _fn in delivered.FIGS:
    register(_fn.__name__)(_entry(_fn, _PLATES[_fn.__name__]))
