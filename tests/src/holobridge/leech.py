"""The Leech lattice of the round's construction, as neutral support.

Ported from the delivered ``leech_y_gargantas.py`` (SUPERSEDED-NOT-CARRIED,
VER-001): ``Lambda`` is the congruence lattice of ``I^3`` cut by
``x = y = z mod I h`` and ``x + y + z = 0 mod I conj(h)`` with
``h = (-sqrt5 + i + j + k)/2``.  Nothing here asserts or prints — the claim
tests own the assertions (``p12`` in the lattice module, ``p13b`` in the
throats module).
"""
from __future__ import annotations

from fractions import Fraction as Fr

import sympy as sp
from sympy.matrices.normalforms import hermite_normal_form

from holobridge import icos

HALF = Fr(1, 2)
H_ICEOSIAN = ((HALF, Fr(-1)), (HALF, Fr(0)), (HALF, Fr(0)), (HALF, Fr(0)))


def _gf2_rows(matrix: list) -> tuple[list, list]:
    """Row reduction over F2; returns the reduced rows and the pivot columns."""
    rows = [r[:] for r in matrix]
    rank, pivots = 0, []
    for column in range(len(rows[0])):
        pivot = next((r for r in range(rank, len(rows)) if rows[r][column]), None)
        if pivot is None:
            continue
        rows[rank], rows[pivot] = rows[pivot], rows[rank]
        for r in range(len(rows)):
            if r != rank and rows[r][column]:
                rows[r] = [a ^ b for a, b in zip(rows[r], rows[rank])]
        pivots.append(column)
        rank += 1
    return rows[:rank], pivots


def _gf2_null(matrix: list, width: int) -> list:
    reduced, pivots = _gf2_rows(matrix)
    kernel = []
    for free in [c for c in range(width) if c not in pivots]:
        vector = [0] * width
        vector[free] = 1
        for row, pivot in zip(reduced, pivots):
            if row[free]:
                vector[pivot] = 1
        kernel.append(vector)
    return kernel


def _annihilator(unit: tuple) -> list:
    """The mod-2 functionals killing the ideal I*unit (2I lies inside it)."""
    rows, _ = _gf2_rows(
        [[c % 2 for c in icos.coords(icos.qmul(b, unit))] for b in icos.BASIS]
    )
    return _gf2_null(rows, 8)


def basis() -> sp.Matrix:
    """The integer basis of Lambda as the columns of a 24 x 24 matrix."""
    first, second = _annihilator(H_ICEOSIAN), _annihilator(icos.qconj(H_ICEOSIAN))
    constraints = (
        [w + w + [0] * 8 for w in first]
        + [[0] * 8 + w + w for w in first]
        + [w + w + w for w in second]
    )
    generators = _gf2_null(constraints, 24) + [
        [2 if i == j else 0 for i in range(24)] for j in range(24)
    ]
    reduced = hermite_normal_form(sp.Matrix(generators).T)
    return sp.Matrix.hstack(
        *[reduced[:, j] for j in range(reduced.shape[1]) if any(reduced[:, j])]
    )


def gram() -> sp.Matrix:
    """The Gram matrix of Q_Lambda = Tr(phi/sqrt5 (nu(x)+nu(y)+nu(z)))."""
    block = icos.gram_I(icos.C_HALF)
    return basis().T * sp.diag(block, block, block) * basis()


def phi_action_blocks() -> sp.Matrix:
    """Multiplication by phi on I^3, block diagonal in the icosian coordinates."""
    action = sp.Matrix(
        [icos.coords(tuple(icos.kmul(icos.PHI, c) for c in b)) for b in icos.BASIS]
    ).T
    return sp.diag(action, action, action)


def phi_action() -> sp.Matrix:
    """The action of phi in the integer basis of Lambda."""
    b = basis()
    return b.inv() * phi_action_blocks() * b
