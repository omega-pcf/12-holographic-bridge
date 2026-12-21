r"""The crystallographic bit — the claims the delivered ``puente_ciclotomico.py``
verified for Proposition ``p:cristal`` and Lemma ``lem:plano``
(SUPERSEDED-NOT-CARRIED, VER-001).

One owner per figure; this module owns exactly:

* ``lem:plano`` / ``p:cristal``(1): ``Z[zeta_k]`` is a lattice if and only if
  ``[Q(zeta_k):Q] <= 2``, i.e. ``k in {1,2,3,4,6}`` — dense otherwise;
* ``p:cristal``(2): the spectrum of ``1/2 c_3`` is ``{1/2, 1/2 omega,
  1/2 omega^2}``, the module 1/2 on the diagonal and the triad in the plane;
* ``p:cristal``(3): ``k = 5`` gives the sum-zero lattice of ``Z^5``, ``A_4``
  with determinant 5 and characteristic polynomial ``Phi_5``;
* ``p:cristal``(4): the rod counts of the ``Z[omega]`` layer from ``k = 1.9``
  are ``13, 37, 85, 241, 613, 1627, ...`` — the printed prefix is PARSED from
  ``main.tex`` — and the 37 nodes below ``1.9 phi`` are exactly the hexagonal
  ball of radius 3, ``3*4^2 - 3*4 + 1``.

The qualitative "grows like phi^2" of item (4) is not asserted: the manuscript
declares no tolerance for it, and inventing one would be defect D7 (open row in
VER-001).
"""
from __future__ import annotations

import math
import re

import numpy as np
import sympy as sp

from holobridge.constants import PHI
from holobridge.harness import read_manuscript


def test_zeta_k_is_a_lattice_exactly_in_degree_two() -> None:
    """lem:plano / p:cristal(1): Z[zeta_k] is a lattice iff deg <= 2, i.e.
    k in {1,2,3,4,6}; for the other k <= 12 it is dense."""
    lattice_k = [k for k in range(1, 13) if int(sp.totient(k)) <= 2]
    assert lattice_k == [1, 2, 3, 4, 6]
    assert all((int(sp.totient(k)) <= 2) == (k in {1, 2, 3, 4, 6}) for k in range(1, 13))


def test_the_third_of_c3_is_the_half_triad() -> None:
    """p:cristal(2): (1/2) c_3 has spectrum {1/2, 1/2 omega, 1/2 omega^2}."""
    cycle = np.roll(np.eye(3), 1, axis=0) / 2
    omega = np.exp(2j * np.pi / 3)
    expected = sorted([0.5, 0.5 * omega, 0.5 * np.conj(omega)], key=lambda z: (z.real, z.imag))
    spectrum = sorted(np.linalg.eigvals(cycle), key=lambda z: (z.real, z.imag))
    assert np.allclose(spectrum, expected, atol=1e-12)
    assert abs(sum(spectrum)) < 1e-12  # the three cube roots of unity sum to 0


def test_k_five_is_the_a4_sum_zero_lattice() -> None:
    """p:cristal(3): the sum-zero lattice of Z^5 is A_4 with determinant 5 and
    characteristic polynomial Phi_5."""
    eye5 = np.eye(5)
    basis = np.array([eye5[i] - eye5[i + 1] for i in range(4)]).T
    gram = basis.T @ basis
    assert round(np.linalg.det(gram)) == 5
    cycle = np.roll(eye5, 1, axis=0)
    action = np.linalg.lstsq(basis, cycle @ basis, rcond=None)[0]
    matrix = sp.Matrix(np.round(action).astype(int))
    x = sp.Symbol("x")
    assert sp.factor(matrix.charpoly(x).as_expr()) == sp.cyclotomic_poly(5, x)


def test_the_layer_counts_and_the_hexagonal_ball() -> None:
    """p:cristal(4): the printed rod counts 13,37,85,241,613,1627 (parsed) and
    the 37 nodes below 1.9 phi are the hexagonal ball 3*4^2 - 3*4 + 1."""
    tex = read_manuscript()
    match = re.search(r"\(\$13,37,85,241,613,1627", tex)
    assert match, "the manuscript no longer prints the layer counts"
    omega = np.exp(2j * np.pi / 3)
    points = np.array([a + b * omega for a in range(-90, 91) for b in range(-90, 91)])
    counts = [int(np.sum(np.abs(points) < 1.9 * PHI**s)) for s in range(8)]
    assert counts[:6] == [13, 37, 85, 241, 613, 1627]
    assert counts[1] == 37 == 3 * 4**2 - 3 * 4 + 1
    assert all(a < b for a, b in zip(counts, counts[1:]))
