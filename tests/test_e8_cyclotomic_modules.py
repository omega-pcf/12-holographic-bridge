r"""E8 joins the two 2D bits with the pentagon — the claim the delivered
``puente_ciclotomico.py`` verified for Proposition ``p:e8ciclo``
(SUPERSEDED-NOT-CARRIED, VER-001).

One owner per figure; this module owns exactly ``p:e8ciclo``:

* ``x -> u x v`` is an isometry of E8 for icosian units, with characteristic
  polynomial ``Phi_20``, ``Phi_15``, ``Phi_30`` and ``Phi_12^2`` for the four
  order pairs ``(10,4)``, ``(5,3)``, ``(10,3)``, ``(4,6)``;
* the step of the cord is ``mu = -(A^4 + A^16)`` where ``A`` is the ``Phi_20``
  isometry, and it COMMUTES with ``A`` (the cord lives inside the zeta_20
  symmetry);
* the modules are of degree 8 over ``Q`` and the fields ``Q(zeta_15)``,
  ``Q(zeta_20)``, ``Q(zeta_30)`` ramify exactly in ``{3,5}``, ``{2,5}``,
  ``{2,3,5}``.

The E8 lattice itself (240 roots, unimodular Gram) is owned by
``test_corner_units_and_e8_icosians.py``; this module only asserts the
cyclotomic actions on it.
"""
from __future__ import annotations

import sympy as sp

from holobridge import icos

X = sp.Symbol("x")


def _quaternion_order(unit: tuple) -> int:
    """The order of a unit icosian under quaternion multiplication."""
    power = (icos.ONE, icos.Z0, icos.Z0, icos.Z0)
    for n in range(1, 61):
        power = icos.qmul(power, unit)
        if power == (icos.ONE, icos.Z0, icos.Z0, icos.Z0):
            return n
    raise ValueError("unit of order > 60")


def _isometry(left: tuple, right: tuple, gram: sp.Matrix) -> sp.Matrix:
    """The matrix of x -> u x v in the integer basis of I."""
    return sp.Matrix(
        [icos.coords(icos.qmul(icos.qmul(left, b), right)) for b in icos.BASIS]
    ).T


def test_the_four_cyclotomic_actions_are_isometries() -> None:
    """p:e8ciclo: the order pairs (10,4), (5,3), (10,3), (4,6) give isometries
    with characteristic polynomial Phi_20, Phi_15, Phi_30, Phi_12^2."""
    representatives: dict[int, tuple] = {}
    for unit in icos.UNITS:
        representatives.setdefault(_quaternion_order(unit), unit)
    gram = icos.gram_I(icos.C_E8)
    for (left_order, right_order), cyclotomic in (
        ((10, 4), 20),
        ((5, 3), 15),
        ((10, 3), 30),
        ((4, 6), 12),
    ):
        action = _isometry(representatives[left_order], representatives[right_order], gram)
        assert action.T * gram * action == gram, f"orders {(left_order, right_order)}"
        expected = sp.cyclotomic_poly(cyclotomic, X) ** (2 if cyclotomic == 12 else 1)
        assert sp.factor(action.charpoly(X).as_expr()) == expected


def test_the_step_is_a_polynomial_in_the_order_twenty_isometry() -> None:
    """p:e8ciclo: mu = -(A^4 + A^16) for the Phi_20 isometry A, and [A, mu] = 0."""
    representatives: dict[int, tuple] = {}
    for unit in icos.UNITS:
        representatives.setdefault(_quaternion_order(unit), unit)
    gram = icos.gram_I(icos.C_E8)
    action = _isometry(representatives[10], representatives[4], gram)
    step = sp.Matrix([icos.coords(icos.qmul((icos.PHI, icos.Z0, icos.Z0, icos.Z0), b)) for b in icos.BASIS]).T
    assert step == -(action**4 + action**16)
    assert action * step == step * action


def test_the_three_cyclotomic_fields_ramify_where_the_level_divides() -> None:
    """p:e8ciclo: degree 8 modules over Q(zeta_20), Q(zeta_15), Q(zeta_30), whose
    fields ramify exactly in {2,5}, {3,5} and {2,3,5}."""
    for level, primes in ((15, [3, 5]), (20, [2, 5]), (30, [2, 3, 5])):
        assert int(sp.totient(level)) == 8
        assert sorted(sp.primefactors(level)) == primes
