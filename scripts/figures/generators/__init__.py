"""
Figure generator module.

Each generator is responsible for creating one or more specific figures.
The structure is flexible: a generator can create multiple figures,
or multiple generators can collaborate on a complex figure.
"""

import sys
from pathlib import Path
from typing import Callable, Dict, Optional

# Generator registry
_generators: Dict[str, Callable[[Path, bool], None]] = {}


def register(name: str):
    """Decorator to register a figure generator."""
    def decorator(func: Callable[[Path, bool], None]):
        _generators[name] = func
        return func
    return decorator


def generate(name: str, output_dir: Path, verbose: bool = False) -> None:
    """Execute a specific generator."""
    if name not in _generators:
        available = ", ".join(_generators.keys())
        raise KeyError(
            f"Generator '{name}' not found. "
            f"Available generators: {available}"
        )
    
    if verbose:
        print(f"  → Running generator: {name}")
    
    _generators[name](output_dir, verbose)


def generate_all(output_dir: Path, verbose: bool = False) -> None:
    """Execute all registered generators."""
    if verbose:
        print(f"Generating {len(_generators)} figure(s)...")
    
    for name in sorted(_generators.keys()):
        try:
            generate(name, output_dir, verbose)
        except Exception as e:
            print(f"⚠ Error generating '{name}': {e}", file=__import__("sys").stderr)
            raise


def list_figures() -> list[str]:
    """Return list of all registered generators."""
    return sorted(_generators.keys())


# Import the generators (they register themselves via @register).  These
# imports must happen AFTER the registry above is defined: each module does
# `from generators import register` while this package is still loading.
_parent_dir = Path(__file__).resolve().parent.parent
if str(_parent_dir) not in sys.path:
    sys.path.insert(0, str(_parent_dir))

# The delivered `figuras_puente.py` of round 261218-metak joins this
# registry through its routing entry (docs/figures.md): the 26 callables
# of its `FIGS`, which install the 25 plates of `images/` (24 of them
# also into `images_en/`) plus the join intermediates it keeps in its
# own working directory.
from generators import puente  # noqa: E402,F401
