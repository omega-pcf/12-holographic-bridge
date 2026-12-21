r"""The two places of Q(sqrt 5) and the line's golden throat — the claims the
delivered ``cierre_puente.py`` verified (SUPERSEDED-NOT-CARRIED, VER-001).

One owner per figure; this module owns the two propositions the delivered
script's tail computed, and no figure asserted here appears in
``test_closures_and_rank_m_limit.py``:

* ``p:lugares`` (dos lugares o uno): the embeddings of ``2 phi/sqrt5`` at the
  two places are positive and sum to the trace, ``Z + Z phi`` mod 1 is DENSE
  (the round's gap rule, ``< 0.02`` over ``|a|, |b| <= 60``), and the lattice of
  the two places has covolume ``sqrt 5`` — the value the manuscript prints;
* ``p6b`` (la garganta dorada de la recta): the trace form of ``phi/sqrt5`` on
  ``Z[phi]`` is the Gram ``((1,1),(1,2))`` with total determinant ``1`` and
  signature ``(4,2)`` — the triple main.tex prints — and the companion
  ``2 phi/sqrt5`` form is the Gram ``((2,2),(2,4))`` with total determinant
  ``4``, the round's own second row.

Tolerances are the round's declared slacks in ``holobridge.constants``
(cierre_puente.py:73 and :61-65).
"""
from __future__ import annotations

import re

import numpy as np
import sympy as sp

from holobridge import icos
from holobridge.constants import COVOLUME_TOL, DENSITY_GAP_TOL, PHI
from holobridge.harness import read_manuscript


def trace_form(c: tuple) -> sp.Matrix:
    """Tr(c*x*y) on Z[phi] in the basis 1, phi (round: cierre_puente.py:49-53)."""
    basis = [(1, 0), (0, 1)]
    return sp.Matrix(
        2, 2, lambda i, j: sp.Rational(icos.ktr(icos.kmul(c, icos.kmul(basis[i], basis[j]))))
    )


def throat_form(c: tuple) -> tuple[sp.Matrix, int, tuple[int, int]]:
    """The 6x6 form of the line's throat (L direct-sum U) with det and signature."""
    other = trace_form(icos.C_HALF)
    big = sp.zeros(6, 6)
    big[:2, :2] = trace_form(c)
    big[2:4, 4:6] = other
    big[4:6, 2:4] = other
    eigenvalues = np.linalg.eigvalsh(np.array(big.tolist(), dtype=float))
    signature = (int((eigenvalues > 0).sum()), int((eigenvalues < 0).sum()))
    return big, int(big.det()), signature


def test_the_two_places_are_positive_and_sum_to_the_trace() -> None:
    """p:lugares: both real places of 2 phi/sqrt5 are positive and add to Tr = 2;
    phi + (1 - phi) = 1 and the second place's reflection x -> 1-x fixes 1/2."""
    c1 = 4 / 5 + 2 / 5 * PHI
    c2 = 4 / 5 + 2 / 5 * (1 - PHI)
    assert c1 > 0 and c2 > 0
    assert abs((c1 + c2) - 2.0) < 1e-12  # the trace of 2 phi/sqrt5
    assert abs((PHI + (1 - PHI)) - 1.0) < 1e-15  # the manuscript's Tr(phi) = 1
    assert abs((1 - 0.5) - 0.5) < 1e-15  # the fixed point of x -> 1-x


def test_z_plus_z_phi_is_dense_and_has_covolume_sqrt5() -> None:
    """p:lugares: Z + Z phi mod 1 leaves no gap above 0.02 over |a|,|b| <= 60, and
    the two-place lattice has covolume sqrt 5 (the figure main.tex prints)."""
    tex = read_manuscript()
    assert re.search(r"covolumen \$\\sqrt5\$", tex), "the manuscript no longer prints sqrt5"
    points = sorted({(a + b * PHI) % 1 for a in range(-60, 61) for b in range(-60, 61)})
    gap = max(b - a for a, b in zip(points, points[1:] + [points[0] + 1]))
    assert gap < DENSITY_GAP_TOL
    covolume = abs(np.linalg.det(np.array([[1, PHI], [1, 1 - PHI]])))
    assert abs(covolume - 5**0.5) < COVOLUME_TOL


def test_the_line_throat_is_unimodular_of_signature_four_two() -> None:
    """p6b: Tr(phi/sqrt5 * xy) on Z[phi] is the printed Gram with total
    determinant 1 and signature (4,2); the 2 phi/sqrt5 companion is ((2,2),(2,4))
    with total determinant 4."""
    gram = trace_form(icos.C_HALF)
    assert gram.tolist() == [[1, 1], [1, 2]]
    _, det, signature = throat_form(icos.C_HALF)
    assert det == 1 and signature == (4, 2)
    assert trace_form(icos.C_E8).tolist() == [[2, 2], [2, 4]]
    _, companion_det, companion_signature = throat_form(icos.C_E8)
    assert companion_det == 4 and companion_signature == (4, 2)
