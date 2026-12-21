r"""The golden throats of E8 and of Leech — the claims the delivered
``leech_y_gargantas.py`` verified for Propositions ``p13a`` and ``p13b``
(SUPERSEDED-NOT-CARRIED, VER-001).

One owner per figure; this module owns exactly:

* ``p13a``: ``I (+) U_{Z[phi]}`` with ``c = 2 phi/sqrt5`` is even, unimodular
  of signature ``(10,2)`` and ``(5,1)`` at each real place; its level step
  ``delta`` is an INTEGRAL ISOMETRY of determinant 1 whose eigenvalue at ``e``
  is ``phi``, i.e. it translates ``log phi``; and ``E8 (+) U_Z = II_{9,1}`` has
  determinant ``-1`` and signature ``(9,1)``;
* ``p13b``: ``Lambda (+) U_{Z[phi]}`` is even, unimodular of signature
  ``(26,2)`` and ``(13,1)`` at each real place, its step is an isometry of
  determinant 1, and ``II_{25,1}`` has determinant ``-1`` and signature
  ``(25,1)``.

The per-place signatures are recomputed from the place embeddings of the basis
(rank-one blocks at each place), never copied from the printed totals.  The
negative claim that ``phi`` is not an isometry of the E8 FORM is owned by
``test_density_state_of_the_equation.py`` (``cor:e8K``); the Leech vector
counts by ``test_leech_lattice_from_icosians.py`` (``p12``).
"""
from __future__ import annotations

import numpy as np
import sympy as sp

from holobridge import icos, leech
from holobridge.constants import PHI

PHI_AT_PLACE = {1: PHI, 2: 1 - PHI}
U_FORM = sp.Matrix([[0, 1], [1, 0]])


def _signature(matrix) -> tuple[int, int]:
    eigenvalues = np.linalg.eigvalsh(np.array(matrix.tolist(), dtype=float))
    # rank-deficient place blocks carry exact zeros that float noise signs;
    # a 1e-9 cut is the numerical zero, not a tolerance on a printed figure.
    return (int((eigenvalues > 1e-9).sum()), int((eigenvalues < -1e-9).sum()))


def _embed(pair: tuple, place_index: int) -> float:
    return float(pair[0]) + float(pair[1]) * PHI_AT_PLACE[place_index]


def _icosian_place_gram(coefficient: tuple, place_index: int) -> np.ndarray:
    """The place-k part of Tr(c <,>) on the icosian basis (rank one per place)."""
    scale = np.sqrt(_embed(coefficient, place_index))
    rows = np.array(
        [[_embed(coordinate, place_index) for coordinate in vector] for vector in icos.BASIS]
    )
    scaled = scale * rows
    return scaled @ scaled.T


def _leech_place_gram(place_index: int) -> np.ndarray:
    """The place-k Gram of the Leech basis: each vector is three icosians, and
    the place-k part of Q is iota_k(phi/sqrt5) times the sum of their norms."""
    scale = np.sqrt(_embed(icos.C_HALF, place_index))
    basis = leech.basis()
    rows = []
    for column in range(24):
        coordinates = [int(basis[i, column]) for i in range(24)]
        vector = np.zeros(12)
        for slot in range(3):
            for t in range(4):
                vector[slot * 4 + t] = sum(
                    coordinates[slot * 8 + j] * _embed(icos.BASIS[j][t], place_index)
                    for j in range(8)
                )
        rows.append(vector)
    scaled = scale * np.array(rows)
    return scaled @ scaled.T


def _hyperbolic_block() -> sp.Matrix:
    """The U part: the off-diagonal trace form of phi/sqrt5 on Z[phi]^2."""
    basis = [(1, 0), (0, 1)]
    gram = sp.Matrix(
        2,
        2,
        lambda i, j: sp.Rational(
            icos.ktr(icos.kmul(icos.C_HALF, icos.kmul(basis[i], basis[j])))
        ),
    )
    block = sp.zeros(4, 4)
    block[:2, 2:] = gram
    block[2:, :2] = gram
    return block


def _u_place_signature(place_index: int) -> tuple[int, int]:
    """The place-k signature of U: an off-diagonal pair of rank-one blocks."""
    phi_k = PHI_AT_PLACE[place_index]
    rank_one = _embed(icos.C_HALF, place_index) * np.outer([1.0, phi_k], [1.0, phi_k])
    off_diagonal = np.zeros((4, 4))
    off_diagonal[:2, 2:] = rank_one
    off_diagonal[2:, :2] = rank_one
    return _signature(sp.Matrix(off_diagonal.tolist()))


def _level_step(dimension: int) -> sp.Matrix:
    """The step delta: phi on the e slot and 1/phi on the f slot."""
    step = sp.zeros(4, 4)
    for j, (a, slot) in enumerate(
        [(icos.ONE, "e"), (icos.PHI, "e"), (icos.ONE, "f"), (icos.PHI, "f")]
    ):
        multiplier = icos.PHI if slot == "e" else icos.PHIINV
        product = icos.kmul(multiplier, a)
        offset = 0 if slot == "e" else 2
        step[offset, j] = product[0]
        step[offset + 1, j] = product[1]
    return sp.diag(sp.eye(dimension), step)


def test_the_e8_throat_is_even_unimodular_of_signature_ten_two() -> None:
    """p13a: I (+) U is even, unimodular, signature (10,2) with (5,1) at each
    real place, and II_{9,1} = E8 (+) U_Z has det -1 and signature (9,1)."""
    gram = sp.diag(icos.gram_I(icos.C_E8), _hyperbolic_block())
    assert gram.shape[0] == 12
    assert gram.det() == 1
    assert all(gram[i, i] % 2 == 0 for i in range(12))
    assert _signature(gram) == (10, 2)
    for place_index in (1, 2):
        e8_part = _signature(
            sp.Matrix(_icosian_place_gram(icos.C_E8, place_index).tolist())
        )
        u_part = _u_place_signature(place_index)
        assert e8_part == (4, 0) and u_part == (1, 1)
        assert (e8_part[0] + u_part[0], e8_part[1] + u_part[1]) == (5, 1)
    rational = sp.diag(icos.gram_I(icos.C_E8), U_FORM)
    assert rational.det() == -1
    assert _signature(rational) == (9, 1)


def test_the_level_step_is_an_integral_isometry_of_log_phi() -> None:
    """p13a: delta is an integral isometry of determinant 1 whose eigenvalue at
    e is phi, so it translates log phi."""
    gram = sp.diag(icos.gram_I(icos.C_E8), _hyperbolic_block())
    step = _level_step(8)
    assert step.T * gram * step == gram
    assert step.det() == 1
    assert all(entry.is_integer for entry in step)
    eigenvalues = np.linalg.eigvals(np.array(step.tolist(), dtype=float))
    assert any(abs(value - PHI) < 1e-9 for value in eigenvalues)
    assert any(abs(value + 1 / PHI) < 1e-9 for value in eigenvalues)


def test_the_leech_throat_is_even_unimodular_of_signature_twenty_six_two() -> None:
    """p13b: Lambda (+) U is even, unimodular, signature (26,2) with (13,1) at
    each real place, its step is an isometry of determinant 1, and II_{25,1}
    has det -1 and signature (25,1)."""
    gram = sp.diag(leech.gram(), _hyperbolic_block())
    assert gram.shape[0] == 28
    assert gram.det() == 1
    assert all(gram[i, i] % 2 == 0 for i in range(28))
    assert _signature(gram) == (26, 2)
    step = _level_step(24)
    assert step.T * gram * step == gram
    assert step.det() == 1
    for place_index in (1, 2):
        leech_part = _signature(sp.Matrix(_leech_place_gram(place_index).tolist()))
        u_part = _u_place_signature(place_index)
        assert leech_part == (12, 0) and u_part == (1, 1)
        assert (leech_part[0] + u_part[0], leech_part[1] + u_part[1]) == (13, 1)
    rational = sp.diag(leech.gram(), U_FORM)
    assert rational.det() == -1
    assert _signature(rational) == (25, 1)
