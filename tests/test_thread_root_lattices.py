r"""The thread of dimensions: the first three strings carry their root lattices,
and every string's roots lie on its sphere — the claims the delivered
``hilo_dimensiones.py`` verified (SUPERSEDED-NOT-CARRIED, VER-001).

One owner per figure; this module owns exactly:

* ``p1d`` / ``p2d`` / ``p3d``: the Z[phi]-span of the H1, H2 and H3 roots is
  the root lattice ``A1+A1`` (rank 2, det 4, 4 roots), ``A4`` (rank 4, det 5,
  20 roots) and ``D6`` (rank 6, det 4, 60 roots);
* ``p41`` (las cuerdas de todo rango): the roots of H1..H4 have Euclidean norm
  1 at the first place, i.e. they sit on S^0, S^1, S^2 and S^3.

Conciliations (VER-001): the H4 row of the delivered script is the SAME claim as
``p11``'s and is asserted in ``test_corner_units_and_e8_icosians.py``; the
orientability table is owned by ``test_rings_steps_and_volumes.py`` (``p8``);
the corner-prime table is owned by ``test_e8_cyclotomic_and_corner_primes.py``
(``p235``); ``{d+1 : d | 4}`` is owned by the corner-units module.

Short vectors are counted by the suite's own Fincke-Pohst enumeration
(``holobridge.harness.count_short_vectors``): the delivered script used
``fpylll``, which is not a dependency of this repository.
"""
from __future__ import annotations

import itertools
import re
from fractions import Fraction as Fr

import sympy as sp
from sympy.combinatorics.permutations import Permutation
from sympy.matrices.normalforms import hermite_normal_form

from holobridge import icos
from holobridge.constants import PHI
from holobridge.harness import count_short_vectors, read_manuscript

HALF = Fr(1, 2)


def _pair(a: int, b: int = 0) -> tuple:
    return (Fr(a), Fr(b))


def _span(generators: list) -> list:
    """The Z[phi]-span of the generators (the round's span, lines 22-27)."""
    extended = list(generators) + [
        tuple(icos.kmul(icos.PHI, c) for c in g) for g in generators
    ]
    matrix = sp.Matrix([[int(2 * c) for x in g for c in x] for g in extended])
    reduced = hermite_normal_form(matrix.T)
    width = len(generators[0])
    return [
        tuple(
            (Fr(int(reduced[2 * i, j]), 2), Fr(int(reduced[2 * i + 1, j]), 2))
            for i in range(width)
        )
        for j in range(reduced.shape[1])
    ]


def _gram(basis: list, bilinear) -> sp.Matrix:
    return sp.Matrix(
        len(basis),
        len(basis),
        lambda i, j: sp.Rational(
            icos.ktr(icos.kmul(icos.C_E8, bilinear(basis[i], basis[j])))
        ),
    )


def _euclid(u, v):
    total = icos.Z0
    for a, b in zip(u, v):
        total = icos.kadd(total, icos.kmul(a, b))
    return total


def _string_two_roots() -> list:
    """The 10 roots of H2: Z[zeta5] over K with zeta^2 = (phi-1) zeta - 1."""
    def zeta_times(v):
        a, b = v
        return ((-b[0], -b[1]), icos.kadd(a, icos.kmul(b, icos.PHIINV)))

    powers = [(_pair(1), icos.Z0)]
    for _ in range(4):
        powers.append(zeta_times(powers[-1]))
    return powers + [((-a[0], -a[1]), (-b[0], -b[1])) for a, b in powers]


def _hermitian(u, v):
    """Re<u,v> = a1a2 + b1b2 + (phi-1)/2 (a1b2 + a2b1) (round: line 50)."""
    (a1, b1), (a2, b2) = u, v
    half_phi_inv = (icos.PHIINV[0] * HALF, icos.PHIINV[1] * HALF)
    return icos.kadd(
        icos.kadd(icos.kmul(a1, a2), icos.kmul(b1, b2)),
        icos.kmul(half_phi_inv, icos.kadd(icos.kmul(a1, b2), icos.kmul(a2, b1))),
    )


def _string_three_roots() -> list:
    """The 30 roots of H3: icosidodecahedron (round: lines 52-61)."""
    roots = set()
    for i in range(3):
        for s in (1, -1):
            v = [icos.Z0] * 3
            v[i] = _pair(s)
            roots.add(tuple(v))
    base = [_pair(1), icos.PHI, icos.PHIINV]
    for p in itertools.permutations(range(3)):
        if Permutation(list(p)).is_even:
            for sg in itertools.product((1, -1), repeat=3):
                roots.add(
                    tuple(
                        (base[p[k]][0] * HALF * sg[k], base[p[k]][1] * HALF * sg[k])
                        for k in range(3)
                    )
                )
    return list(roots)


def test_the_first_three_strings_carry_their_root_lattices() -> None:
    """p1d / p2d / p3d: H1 -> A1+A1 (2, det 4, 4 roots), H2 -> A4 (4, det 5,
    20 roots), H3 -> D6 (6, det 4, 60 roots)."""
    cases = (
        (1, [(_pair(1),), (_pair(-1),)], _euclid, 2, 4, 4),
        (2, _string_two_roots(), _hermitian, 4, 5, 20),
        (3, _string_three_roots(), _euclid, 6, 4, 60),
    )
    for m, roots, bilinear, rank, determinant, root_count in cases:
        gram = _gram(_span(roots), bilinear)
        assert gram.shape[0] == rank, f"H{m} rank"
        assert gram.det() == determinant, f"H{m} det"
        assert all(gram[i, i] % 2 == 0 for i in range(rank)), f"H{m} even"
        assert count_short_vectors(gram, 2.5) == root_count, f"H{m} roots"
    # WIT-002: the step matrix the proposition prints in the basis 1, phi, and
    # its conjugacy with the step F of (D2) — the figure no test read before.
    printed = re.search(
        r"\\bigl\(\\begin\{smallmatrix\}(\d+)&(\d+)\\\\(\d+)&(\d+)"
        r"\\end\{smallmatrix\}\\bigr\)\$, conjugada de \$F\$ por \$J\$",
        read_manuscript(),
    )
    assert printed, "the manuscript no longer prints the step matrix"
    mu = sp.Matrix(
        [
            [int(printed.group(1)), int(printed.group(2))],
            [int(printed.group(3)), int(printed.group(4))],
        ]
    )
    step, swap = sp.Matrix([[1, 1], [1, 0]]), sp.Matrix([[0, 1], [1, 0]])
    assert mu == sp.Matrix([[0, 1], [1, 1]])
    assert swap * step * swap == mu


def test_the_roots_of_every_string_lie_on_its_sphere() -> None:
    """p41: the roots of H1..H3 have norm 1 at the first place, and the 120
    unit icosians (H4) have norm 1 on S^3."""
    def embed(x) -> float:
        return float(x[0]) + float(x[1]) * PHI

    for roots, bilinear in (
        ([(_pair(1),), (_pair(-1),)], _euclid),
        (_string_two_roots(), _hermitian),
        (_string_three_roots(), _euclid),
    ):
        norms = {round(embed(bilinear(r, r)), 9) for r in roots}
        assert norms == {1.0}
    assert {round(embed(icos.kdot(u, u)), 9) for u in icos.UNITS} == {1.0}
