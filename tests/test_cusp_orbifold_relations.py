r"""The cusp as an orbifold — the claim the delivered ``puente_ciclotomico.py``
verified for Proposition ``p:orbifold`` (SUPERSEDED-NOT-CARRIED, VER-001).

One owner per figure; this module owns exactly ``p:orbifold`` (los dos bits de
2D): ``S^2 = -I``, ``(ST)^3 = -I`` and ``T S^{-1} T^{-1} S = C = ((2,1),(1,1))``
with traces ``0``, ``1`` and ``3`` — ``S`` elliptic fixing ``i``, ``ST``
elliptic fixing ``omega``, ``Cat`` hyperbolic.

The elliptic orders of the golden throat (``p:elipticos``) are owned by
``test_elliptic_points_of_the_throat.py``; no relation is asserted twice.
"""
from __future__ import annotations

import re

import sympy as sp

from holobridge.harness import read_manuscript


def test_the_cusp_orbifold_relations() -> None:
    """p:orbifold: S^2 = -I, (ST)^3 = -I, T S^-1 T^-1 S = Cat = ((2,1),(1,1))."""
    s = sp.Matrix([[0, -1], [1, 0]])
    t = sp.Matrix([[1, 1], [0, 1]])
    cat = t * s.inv() * t.inv() * s
    assert s**2 == -sp.eye(2)
    assert (s * t) ** 3 == -sp.eye(2)
    assert cat == sp.Matrix([[2, 1], [1, 1]])
    # WIT-002: the area the proposition prints for this quotient — chi = -1/6
    # and -2 pi chi = pi/3 — read from the manuscript, never retyped alone.
    assert re.search(r"de \\'area \$\\pi/3\$", read_manuscript()), (
        "the manuscript no longer prints the orbifold area"
    )
    chi = sp.Rational(2) - (1 - sp.Rational(1, 2)) - (1 - sp.Rational(1, 3)) - 1
    assert chi == -sp.Rational(1, 6)
    assert -2 * sp.pi * chi == sp.pi / 3


def test_the_three_generators_by_trace() -> None:
    """p:orbifold: tr S = 0 (elliptic, fixes i), tr ST = 1 (elliptic, fixes
    omega), tr Cat = 3 (hyperbolic) — the two2D bits of the cusp."""
    s = sp.Matrix([[0, -1], [1, 0]])
    t = sp.Matrix([[1, 1], [0, 1]])
    st = s * t
    cat = t * s.inv() * t.inv() * s
    assert s.trace() == 0 and st.trace() == 1 and cat.trace() == 3
    assert s.det() == 1 and st.det() == 1 and cat.det() == 1
    # S fixes i; ST fixes omega: the fixed point of x -> (ax+b)/(cx+d)
    x = sp.symbols("x")
    fixed_st = sp.solve(sp.Eq(x, (st[0, 0] * x + st[0, 1]) / (st[1, 0] * x + st[1, 1])), x)
    assert all(sp.simplify(root**2 + root + 1) == 0 for root in fixed_st)
    fixed_s = sp.solve(sp.Eq(x, (s[0, 0] * x + s[0, 1]) / (s[1, 0] * x + s[1, 1])), x)
    assert any(sp.simplify(root**2 + 1) == 0 for root in fixed_s)
