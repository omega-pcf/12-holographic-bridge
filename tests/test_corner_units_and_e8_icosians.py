r"""The corner units and E8 from icosians — the claims the delivered
``e8_icosianos.py`` verified (SUPERSEDED-NOT-CARRIED, VER-001).

One owner per figure; this module owns exactly:

* ``p10`` / ``p17`` (esquinas en n = 5, en toda dimension): the corner ratio
  ``2(n+1)/(n-1)`` is a unit only for the non-square ``n = 2, 3, 5`` — the
  sweep runs to ``n <= 2000`` as the round ran it, and the arithmetic behind it
  (``{d+1 : d | 4}``) is asserted here too, its copy in the delivered
  ``hilo_dimensiones.py:89`` being the same claim (conciled, VER-001);
* ``p11`` (la cuerda de rango 4): E8 IS the icosian lattice — 120 units, an
  8-dimensional integer basis, unimodular even Gram, 240 roots of norm exactly
  2 — and the multiplication by phi PRESERVES the ring (its coordinates are
  integers).

The characteristic polynomial, determinant and trace of the phi action, and the
eigenspace split it induces, are owned by
``test_closures_and_rank_m_limit.py`` (``p14``): the same matrix backs both
propositions and is asserted once.
"""
from __future__ import annotations

import math
import re
from fractions import Fraction as Fr

import sympy as sp

from holobridge import icos
from holobridge.harness import count_short_vectors, read_manuscript


def test_the_corner_ratio_is_a_unit_only_at_two_three_five() -> None:
    """p10 / p17: 2(n+1)/(n-1) has denominator 1 only for n = 2, 3, 5 (n <= 2000),
    equivalently (n-1) divides 4, equivalently {d+1 : d | 4} = {2,3,5}."""
    # WIT-002: both ranges the marks' notes print are read back from main.tex.
    tex = read_manuscript()
    upto = re.search(r"\(hasta \$n=(\d+)\$\)", tex)
    assert upto, "the manuscript no longer prints the p10 sweep"
    assert int(upto.group(1)) == 2000, "the printed p10 sweep moved"
    bounded = re.search(r"\(\$n\\le(\d+)\$\)", tex)
    assert bounded, "the manuscript no longer prints the p17 range"
    assert int(bounded.group(1)) <= int(upto.group(1)), "the printed p17 range is not swept"
    unit_ratio = [
        n
        for n in range(2, 2001)
        if math.isqrt(n) ** 2 != n and Fr(2 * (n + 1), n - 1).denominator == 1
    ]
    assert unit_ratio == [2, 3, 5]
    divides_four = [n for n in range(2, 2001) if math.isqrt(n) ** 2 != n and 4 % (n - 1) == 0]
    assert unit_ratio == divides_four == [2, 3, 5]
    assert sorted(d + 1 for d in sp.divisors(4)) == [2, 3, 5]


def test_e8_is_the_icosian_lattice_with_240_roots() -> None:
    """p11: 120 unit icosians, an 8-dimensional integer basis of I, unimodular
    even Gram for Tr(2 phi/sqrt5 * xy) and exactly 240 roots of norm 2."""
    assert len(icos.UNITS) == 120
    assert len(icos.BASIS) == 8
    gram = icos.gram_I(icos.C_E8)
    assert gram.det() == 1
    assert all(gram[i, i] % 2 == 0 for i in range(8))
    assert count_short_vectors(gram, 1.5) == 0  # nothing below norm 2
    assert count_short_vectors(gram, 2.5) == 240  # the 240 roots of norm 2


def test_multiplication_by_phi_preserves_the_icosian_ring() -> None:
    """p11: phi * b has integer coordinates for every basis icosian b, so phi is
    an automorphism of the ring I (integrality only — the action's invariants
    belong to p14's module)."""
    action = sp.Matrix(
        [icos.coords(tuple(icos.kmul(icos.PHI, c) for c in b)) for b in icos.BASIS]
    ).T
    assert all(entry.is_integer for entry in action)
    assert all(icos.in_I(tuple(icos.kmul(icos.PHI, c) for c in b)) for b in icos.BASIS)
