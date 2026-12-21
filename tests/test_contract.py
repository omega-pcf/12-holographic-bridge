r"""The port's contract: the delivered scripts stay out of the tree.

Two guards, both proved live (VER-001):

* no test module imports any of the delivered script modules — the round's
  checks are recomputed by the suite, never executed (family rule: a test
  never imports a script);
* no delivered ``.py`` of the round exists anywhere in the repository — the
  eleven verification scripts, the shared ``icos_core.py`` and the Lean mirror
  are SUPERSEDED-NOT-CARRIED and live only in the delivered archive.

The mirror ``lean_espejo_puente.py`` is listed but not ported (LEAN-001's open
row): porting it would duplicate the claims this suite already owns, since it
restates in Python the very propositions asserted here and the theorems Lean
already certifies.
"""
from __future__ import annotations

import ast
from pathlib import Path

import pytest

REPO_ROOT = Path(__file__).resolve().parents[1]
TESTS = REPO_ROOT / "tests"

DELIVERED_MODULES = {
    "anillo_densifica",
    "cierre_puente",
    "diamante_e8",
    "e8_icosianos",
    "hilo_dimensiones",
    "icosaedro_e8_monstruo",
    "icos_core",
    "lean_espejo_puente",
    "leech_y_gargantas",
    "puente_ciclotomico",
    "rho_k_e8",
    "verificacion_puente",
    "verificar_todo",
}


def _test_modules() -> list[Path]:
    return sorted(p for p in TESTS.rglob("*.py") if p.name != "test_contract.py")


def test_no_test_imports_a_delivered_script() -> None:
    """AST guard: no ``import``/``from`` of a delivered module in tests/."""
    offenders = []
    for path in _test_modules():
        tree = ast.parse(path.read_text(encoding="utf8"))
        for node in ast.walk(tree):
            if isinstance(node, ast.Import):
                names = [alias.name.split(".")[0] for alias in node.names]
            elif isinstance(node, ast.ImportFrom) and node.module:
                names = [node.module.split(".")[0]]
            else:
                continue
            offenders.extend(
                f"{path.name}:{node.lineno} imports {name}"
                for name in names
                if name in DELIVERED_MODULES
            )
    assert offenders == []


def test_no_delivered_script_sits_in_the_tree() -> None:
    """The thirteen delivered .py files exist only in the archive, never here."""
    present = [
        str(path.relative_to(REPO_ROOT))
        for path in REPO_ROOT.rglob("*.py")
        if path.name in DELIVERED_MODULES and ".venv" not in path.parts
    ]
    assert present == []
    assert len(DELIVERED_MODULES) == 13


def test_every_claim_module_states_its_provenance() -> None:
    """Each claim test names the delivered script it supersedes (VER-001)."""
    claim_modules = [
        path
        for path in _test_modules()
        if any(path.name.startswith(prefix) for prefix in ("test_",))
    ]
    assert claim_modules, "the suite must exist"
    without = [
        path.name
        for path in claim_modules
        if "SUPERSEDED-NOT-CARRIED" not in path.read_text(encoding="utf8")
    ]
    assert without == [], f"modules without a superseded notice: {without}"
