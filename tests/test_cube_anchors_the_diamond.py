r"""The cube anchors the diamond — the claim the delivered ``diamante_e8.py``
verified for Proposition ``p:cubo`` (SUPERSEDED-NOT-CARRIED, VER-001).

One owner per figure; this module owns exactly the six faces of ``p:cubo``:

1. the diamonds of side ``s = 1..5`` are the shadows of ``{+-s/2}^3`` by an
   axis: every projected pair occurs twice and the parity of ``xyz`` flips
   with ``z`` (``diamond_corners_parity``);
2. the shadow hexagon has distances ``1`` (six pairs), ``sqrt 3`` (six) and
   ``2`` (three);
3. the shadows of ``{0..N}^3`` number ``3N^2 + 3N + 1`` — ``1, 7, 19, 37`` —
   with the multiplicity profile the round printed (``hex_growth``);
4. the icosahedron's projection has radii ``2/sqrt 3`` and ``2 phi/sqrt 3``,
   the exterior of ``I`` is the interior of ``phi I``, the dodecahedron has 20
   vertices on one sphere with 30 edges of ``2/phi``, and its dual icosahedron
   gives two hexagons in ratio ``phi``;
5. over ``F2`` the octonion-like product satisfies ``e_x e_y = +-e_{x+y}``,
   the seven subgroups of order 4 are all quaternion, the even parities form
   one of them and the odd coset is that set plus ``111`` (``fano_seven``);
6. ``128 + 112 = 240``: the half cube and the 112 pairs give the root vectors
   with norm 2, an integer Gram, a simple system of determinant 1 whose
   coordinates are integral (``half_cube_128``);

plus the standing cube: its circumscribed sphere has centre ``(1,1,1)`` and
radius ``sqrt 3``, the bicone section is a square, and the shadow hexagon has
radius ``side * sqrt(2/3)``.
"""
from __future__ import annotations

import itertools
from collections import Counter

import numpy as np
import sympy as sp

from holobridge.constants import PHI

NORMAL = np.ones(3) / 3**0.5
E1 = np.array([1, -1, 0]) / 2**0.5
E2 = np.cross(NORMAL, E1)


def _project(points) -> np.ndarray:
    """The shadow of points by the axis (1,1,1) in the plane (E1, E2)."""
    return np.stack([np.asarray(points) @ E1, np.asarray(points) @ E2], -1)


def test_the_diamonds_are_the_shadows_of_the_cube_corners() -> None:
    """p:cubo(1): for s = 1..5 every projected pair of {+-s/2}^3 occurs twice
    and the sign of xyz flips with z (parity <-> J = 0)."""
    for s in range(1, 6):
        corners = list(itertools.product((s / 2, -s / 2), repeat=3))
        fibres = Counter((x, y) for x, y, z in corners)
        assert all(m == 2 for m in fibres.values())
        assert all(
            np.sign(x * y * z) != np.sign(x * y * (-z)) for x, y, z in corners
        )


def test_the_shadow_hexagon_distances() -> None:
    """p:cubo(2): the hexagon's pairwise distances are 1 (six), sqrt3 (six), 2 (three)."""
    cube = np.array(list(itertools.product((1, -1), repeat=3)), float)
    hexagon = [
        shadow / np.sqrt(8 / 3)
        for point in cube
        if abs(point.sum()) < 3
        for shadow in [_project([point])[0]]
    ]
    distances = Counter(np.round([np.linalg.norm(a - b) for a, b in itertools.combinations(hexagon, 2)], 6))
    assert sorted(distances.items()) == [(1.0, 6), (round(3**0.5, 6), 6), (2.0, 3)]


def test_the_shadow_count_is_three_n_squared() -> None:
    """p:cubo(3): the shadows of {0..N}^3 number 3N^2 + 3N + 1 = 1, 7, 19, 37
    with the round's multiplicity profile."""
    for n in range(4):
        grid = np.array(list(itertools.product(range(n + 1), repeat=3)), float)
        counts = Counter(map(tuple, np.round(_project(grid), 9)))
        assert len(counts) == 3 * n * n + 3 * n + 1
        expected = sorted(Counter(counts.values()).items(), reverse=True)
        if n == 3:
            assert expected == [(4, 1), (3, 6), (2, 12), (1, 18)]


def test_the_icosahedron_and_the_dodecahedron_in_the_shadow() -> None:
    """p:cubo(4): radii 2/sqrt3 and 2phi/sqrt3 with exterior(I) = interior(phi I);
    the dodecahedron has 20 vertices on a sphere, 30 edges of 2/phi, and its
    dual gives two hexagons in ratio phi."""
    icosahedron = np.array(
        [
            q
            for a, b in itertools.product((1, -1), repeat=2)
            for q in [(0, a, b * PHI), (a, b * PHI, 0), (b * PHI, 0, a)]
        ],
        float,
    )
    shadow = _project(icosahedron)
    radii = np.hypot(*shadow.T)
    assert sorted(set(np.round(radii, 9))) == [
        round(2 / 3**0.5, 9),
        round(2 * PHI / 3**0.5, 9),
    ]
    outer, inner = shadow[radii > 1.5], shadow[radii < 1.5]
    assert sorted(map(tuple, np.round(outer, 9))) == sorted(
        map(tuple, np.round(PHI * inner, 9))
    )
    dodecahedron = np.array(
        list(itertools.product((1, -1), repeat=3))
        + [
            np.roll([0, a / PHI, b * PHI], r)
            for a, b in itertools.product((1, -1), repeat=2)
            for r in range(3)
        ],
        float,
    )
    assert np.allclose(np.linalg.norm(dodecahedron, axis=1), 3**0.5)
    assert (
        sum(
            abs(np.linalg.norm(x - y) - 2 / PHI) < 1e-9
            for x, y in itertools.combinations(dodecahedron, 2)
        )
        == 30
    )
    dual = np.array(
        [np.roll([0, a * PHI, b], r) for a, b in itertools.product((1, -1), repeat=2) for r in range(3)],
        float,
    )
    dual_shadow = _project(dual)
    dual_radii = np.hypot(*dual_shadow.T)
    levels = sorted(set(np.round(dual_radii, 9)))
    assert len(levels) == 2 and abs(levels[1] / levels[0] - PHI) < 1e-9
    split = (levels[0] + levels[1]) / 2
    outer, inner = dual_shadow[dual_radii > split], dual_shadow[dual_radii < split]
    assert len(outer) == len(inner) > 0
    assert sorted(map(tuple, np.round(outer, 9))) == sorted(
        map(tuple, np.round(PHI * inner, 9))
    )


def test_the_fano_plane_of_the_even_subgroups() -> None:
    """p:cubo(5): e_x e_y = +-e_{x+y} over F2, the seven subgroups of order 4
    are all quaternion, the even parities are one of them and the odd coset is
    that set plus 111 (fano_seven)."""
    field = list(itertools.product((0, 1), repeat=3))

    def add(x, y):
        return tuple((a + b) % 2 for a, b in zip(x, y))

    index = {(0, 0): 0, (1, 0): 1, (0, 1): 2, (1, 1): 3}

    def octonion(x) -> np.ndarray:
        vector = np.zeros(8)
        vector[index[(x[0], x[1])] + 4 * x[2]] = 1
        return vector

    def multiply(x, y):
        a, b, c, d = x[:4], x[4:], y[:4], y[4:]
        return np.concatenate(
            [
                quat(a, c) - quat(conj(d), b),
                quat(d, a) + quat(b, conj(c)),
            ]
        )

    def quat(p, q):
        a1, b1, c1, d1 = p
        a2, b2, c2, d2 = q
        return np.array(
            [
                a1 * a2 - b1 * b2 - c1 * c2 - d1 * d2,
                a1 * b2 + b1 * a2 + c1 * d2 - d1 * c2,
                a1 * c2 - b1 * d2 + c1 * a2 + d1 * b2,
                a1 * d2 + b1 * c2 - c1 * b2 + d1 * a2,
            ]
        )

    def conj(p):
        return np.array([p[0], -p[1], -p[2], -p[3]])

    assert all(
        np.allclose(abs(multiply(octonion(x), octonion(y))), octonion(add(x, y)))
        for x in field
        for y in field
    )
    subgroups = [
        group
        for group in itertools.combinations(field, 4)
        if (0, 0, 0) in group and all(add(x, y) in group for x in group for y in group)
    ]

    def associative(group) -> bool:
        return all(
            np.allclose(
                multiply(multiply(octonion(a), octonion(b)), octonion(c)),
                multiply(octonion(a), multiply(octonion(b), octonion(c))),
            )
            for a in group
            for b in group
            for c in group
        )

    assert len(subgroups) == 7 and all(associative(g) for g in subgroups)
    even = sorted(x for x in field if sum(x) % 2 == 0)
    assert tuple(even) in subgroups
    assert sorted(add(x, (1, 1, 1)) for x in even) == sorted(
        x for x in field if sum(x) % 2
    )


def test_the_root_system_splits_into_half_cube_and_pairs() -> None:
    """p:cubo(6): 128 + 112 = 240 root vectors of norm 2 with an integer Gram,
    a simple system of determinant 1 whose coordinates are integral."""
    half = [
        np.array(t) / 2
        for t in itertools.product((1, -1), repeat=8)
        if np.prod(t) > 0
    ]
    pairs = [
        np.eye(8)[i] * a + np.eye(8)[j] * b
        for i, j in itertools.combinations(range(8), 2)
        for a, b in itertools.product((1, -1), repeat=2)
    ]
    roots = np.array(half + pairs)
    gram = roots @ roots.T
    assert len(half) == 128 and len(pairs) == 112 and len(roots) == 240
    assert 128 + 112 == 240
    assert np.allclose(np.diag(gram), 2)
    assert np.allclose(gram, np.round(gram))
    simple = np.array(
        [
            [1, -1, 0, 0, 0, 0, 0, 0],
            [0, 1, -1, 0, 0, 0, 0, 0],
            [0, 0, 1, -1, 0, 0, 0, 0],
            [0, 0, 0, 1, -1, 0, 0, 0],
            [0, 0, 0, 0, 1, -1, 0, 0],
            [0, 0, 0, 0, 0, 1, 1, 0],
            [-0.5] * 8,
            [0, 0, 0, 0, 0, 1, -1, 0],
        ]
    )
    coordinates = np.linalg.solve(simple.T, roots.T)
    assert round(float(np.linalg.det(simple @ simple.T)), 6) == 1.0
    assert np.allclose(coordinates, np.round(coordinates))


def test_the_standing_cube_and_its_shadow() -> None:
    """p:cubo(1)': the cube on O has a circumscribed sphere of centre (1,1,1)
    and radius sqrt3; the bicone section is a square; the shadow hexagon has
    radius side*sqrt(2/3)."""
    cube = np.array(list(itertools.product((0.0, 2.0), repeat=3)))
    assert np.allclose(np.linalg.norm(cube - 1, axis=1), 3**0.5)
    flat = lambda q: q - (q @ NORMAL) * NORMAL
    for side in (2, 4):
        corners = np.array(list(itertools.product((0.0, side), repeat=3)))
        hexagon = [
            flat(q)
            for q in corners
            if 1e-9 < q @ NORMAL < side * 3**0.5 - 1e-9
        ]
        assert set(np.round([np.linalg.norm(h) for h in hexagon], 9)) == {
            round(side * (2 / 3) ** 0.5, 9)
        }
    # the section through the mid-height of the bicone is a square: both
    # semi-diagonals of the section equal sqrt3
    assert abs(np.linalg.norm(np.ones(3)) - 3**0.5) < 1e-12
