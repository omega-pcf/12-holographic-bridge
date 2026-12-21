r"""The closure in F5 — the claim the delivered ``icosaedro_e8_monstruo.py``
verified for Proposition ``p:f5`` (SUPERSEDED-NOT-CARRIED, VER-001).

One owner per figure; this module owns exactly ``p:f5``:

* ``<T, S>`` on the six points of ``P^1(F5)`` has order 60 (the icosahedral
  group ``A_5``);
* the roots of ``x^2 - x - 1`` mod 5 are ``{3}``, and ``3 = 1/2`` mod 5 with
  ``3^2 = -1`` (``phi`` is a fourth root of unity there);
* the cusp matrix ``Cat = ((2,1),(1,1))`` mod 5 has order 5 and fixes 3 — the
  cusp of ``Gamma(5)`` has width 5.

The Lean certificates behind the same row (``cat_order_five``,
``cat_fixes_phi``, ``phi_root``, ``phi_is_half``, ``three_sq_neg_one``,
``fib_mod5_order20``, ``gamma5_width``) are the derivation class; this module
is the numeric recomputation the ``N`` mark attests.
"""
from __future__ import annotations

import itertools


def _mobius(a: int, b: int, c: int, d: int) -> tuple:
    """A Möbius map on P^1(F5) as a tuple over the six points 0..4, inf."""
    points = list(range(5)) + ["inf"]

    def image(x):
        if x == "inf":
            return "inf" if c % 5 == 0 else (a * pow(c, -1, 5)) % 5
        denominator = (c * x + d) % 5
        return "inf" if denominator == 0 else ((a * x + b) * pow(denominator, -1, 5)) % 5

    return tuple(image(x) for x in points)


def test_the_two_generators_make_the_icosahedral_group() -> None:
    """p:f5: <T,S> on P^1(F5) has order 60."""
    points = list(range(5)) + ["inf"]
    identity = tuple(points)
    t_map, s_map = _mobius(1, 1, 0, 1), _mobius(0, -1, 1, 0)
    group = {identity}
    frontier = [identity]
    while frontier:
        new = []
        for word in frontier:
            for generator in (t_map, s_map):
                image = tuple(generator[points.index(x)] for x in word)
                if image not in group:
                    group.add(image)
                    new.append(image)
        frontier = new
    assert len(group) == 60


def test_phi_mod_five_is_the_fixed_point_of_the_cusp() -> None:
    """p:f5: x^2 - x - 1 has the single root 3 mod 5, 3 = 1/2 and 3^2 = -1, and
    the cusp matrix Cat has order 5 fixing 3."""
    assert [x for x in range(5) if (x * x - x - 1) % 5 == 0] == [3]
    assert (2 * 3) % 5 == 1
    assert (3 * 3) % 5 == 4 == -1 % 5
    assert pow(3, 4, 5) == 1 and pow(3, 2, 5) != 1  # a fourth root, not a square
    labels = list(range(5)) + ["inf"]
    cat = _mobius(2, 1, 1, 1)
    identity = tuple(labels)
    power = identity
    order = 0
    for n in range(1, 7):
        power = tuple(cat[labels.index(x)] for x in power)
        if power == identity:
            order = n
            break
    assert order == 5
    assert [x for x, y in zip(identity, cat) if x == y] == [3]
