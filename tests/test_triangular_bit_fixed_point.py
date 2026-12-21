r"""The triangular bit fixes a point — the claim the delivered
``icosaedro_e8_monstruo.py`` verified for Proposition ``p:punto``
(SUPERSEDED-NOT-CARRIED, VER-001).

One owner per figure; this module owns exactly ``p:punto``: the icosian unit
with real part ``-1/2`` (``omega``, a primitive cube root of unity) has order
3, and its left-multiplication on a place has the primitive cube roots as
eigenvalues with ``det(L - I) = 9``, so the map is elliptic of order 3 — the
point it fixes on the throat is the elliptic fixed point asserted by
``test_elliptic_points_of_the_throat.py``.

The Lean certificates of the same row (``omega_order_three``,
``omega_no_fixed``) are the derivation class; this module recomputes the
numeric evidence.
"""
from __future__ import annotations

import numpy as np

from holobridge import icos
from holobridge.harness import place, quat_mul


def _omega_matrix() -> tuple[np.ndarray, int]:
    """The unit with real part -1/2 and the matrix of left multiplication."""
    place1 = np.array([place(u, 1) for u in icos.UNITS])
    index = next(i for i in range(120) if abs(place1[i][0] + 0.5) < 1e-9)
    unit = place1[index]
    matrix = np.array([quat_mul(unit, e) for e in np.eye(4)]).T
    return matrix, index


def test_the_triangular_bit_has_order_three() -> None:
    """p:punto: the unit of real part -1/2 is a primitive cube root of unity."""
    matrix, index = _omega_matrix()
    unit = icos.UNITS[index]
    # omega^3 = 1 in the icosians: multiply the pair representation three times
    power = unit
    for _ in range(2):
        power = icos.qmul(power, unit)
    assert power == (icos.ONE, icos.Z0, icos.Z0, icos.Z0)  # omega^3 = 1, omega != 1
    assert unit != (icos.ONE, icos.Z0, icos.Z0, icos.Z0)
    omega = np.exp(2j * np.pi / 3)
    assert abs(np.trace(matrix) - 2 * (omega + np.conj(omega)).real) < 1e-9


def test_the_bit_action_is_elliptic_of_order_three() -> None:
    """p:punto: the eigenvalues are the primitive cube roots (twice each) and
    det(L - I) = 9, so 1 is not an eigenvalue — the map is not the identity."""
    matrix, _ = _omega_matrix()
    eigenvalues = np.linalg.eigvals(matrix)
    omega = np.exp(2j * np.pi / 3)
    distance_to_omega = [min(abs(e - omega), abs(e - np.conj(omega))) for e in eigenvalues]
    assert all(d < 1e-9 for d in distance_to_omega)
    assert sum(abs(e - omega) < 1e-9 for e in eigenvalues) == 2
    assert sum(abs(e - np.conj(omega)) < 1e-9 for e in eigenvalues) == 2
    determinant = np.linalg.det(matrix - np.eye(4))
    assert round(float(determinant)) == 9 and abs(determinant - 9) < 1e-9
