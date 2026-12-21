r"""The icosahedron carries E8 — the claims the delivered ``icosaedro_e8_monstruo.py``
verified for Proposition ``p:ico`` (SUPERSEDED-NOT-CARRIED, VER-001).

One owner per figure; this module owns exactly the four items of ``p:ico``:

1. ``u -> (x -> u x conj(u))`` sends the 120 unit icosians onto the 60
   rotations of R^3 with 15, 20 and 24 of orders 2, 3 and 5; the 30 pure units
   are the H3 root system of Prop. ``p:3d`` AFTER SWAPPING TWO COORDINATES —
   the comparison the delivered script printed ``False`` for was comparing
   rounded keys of different shapes (pairs against floats), not a failed
   claim; the corrected comparison is asserted here (VER-001, finding 1);
2. a unit of order 10, 6 or 4 sends the 120 units to 12, 20 or 30 points of
   S^2, and its orbits on the 240 roots of E8 are 24 decagons, 40 hexagons and
   60 squares: ``240 = 24*10 = 40*6 = 60*4``, with inner products 1 (A2 roots)
   on the hexagons and 0 on the squares; the order-4 base points are the 30
   H3 roots;
3. the 24 units without phi form an index-5 subgroup whose 12 rotations
   preserve the tetrahedron, and the 60 rotations carry the cube to 5 cubes
   whose 20 vertices are the 20 order-6 base points times ``sqrt 3``;
4. (McKay) the characters are orthonormal, the dimensions are
   ``1,2,3,4,5,6,4,2,3`` with ``sum dim^2 = 120``, and the fusion graph is the
   affine E8 Dynkin diagram: 9 nodes, 8 edges, a connected tree with degree
   sequence ``1,1,1,2,2,2,2,2,3`` and ``M dim = 2 dim``.

The Leech-to-Monster sum of the delivered script's item 7 is owned by
``test_leech_weight_two_dimension.py``; the F5 closure and the fixed point of
the triangular bit are owned by their own modules.
"""
from __future__ import annotations

import itertools
from collections import Counter

import numpy as np

from holobridge import icos
from holobridge.constants import PHI
from holobridge.harness import place, quat_conj, quat_mul

# The E8 root form at the two places (round: icosaedro_e8_monstruo.py:35).
C1 = 2 * PHI / 5**0.5
C2 = 2 / (PHI * 5**0.5)


def _key(vector, decimals: int = 6) -> tuple:
    return tuple(np.round(np.asarray(vector, float), decimals) + 0.0)


def _rotation(unit: np.ndarray) -> np.ndarray:
    """The rotation x -> u x conj(u) on the imaginary part of the quaternions."""
    images = [
        quat_mul(quat_mul(unit, np.array([0.0, *basis])), quat_conj(unit))[1:]
        for basis in np.eye(3)
    ]
    return np.array(images).T


def _order(matrix: np.ndarray) -> int:
    power = np.eye(3)
    for n in range(1, 11):
        power = power @ matrix
        if np.allclose(power, np.eye(3), atol=1e-9):
            return n
    raise ValueError("rotation of order > 10")


def _h3_root_system() -> set:
    """The 30 roots of H3 of Prop. p:3d: the axis vectors plus the cyclic
    shifts of (1, phi, 1/phi) at half scale."""
    roots = set()
    for i in range(3):
        for s in (1, -1):
            vector = [0.0, 0.0, 0.0]
            vector[i] = s
            roots.add(_key(vector))
    for shift in range(3):
        for signs in itertools.product((1, -1), repeat=3):
            roots.add(
                _key(
                    [
                        0.5 * signs[i] * (1, PHI, 1 / PHI)[(i - shift) % 3]
                        for i in range(3)
                    ]
                )
            )
    return roots


def _e8_roots(units_place1: np.ndarray, units_place2: np.ndarray) -> list[tuple]:
    """The 240 roots of E8 as pairs of real 4-vectors (round: lines 36-37)."""
    roots = list(zip(units_place1, units_place2))
    roots += [(a / PHI, -PHI * b) for a, b in zip(units_place1, units_place2)]
    return roots


def _form(x: tuple, y: tuple) -> float:
    return float(C1 * (x[0] @ y[0]) + C2 * (x[1] @ y[1]))


def test_the_units_are_the_sixty_icosahedral_rotations() -> None:
    """p:ico(1): 120 units -> 60 rotations with 15, 20 and 24 of orders 2, 3, 5."""
    place1 = np.array([place(u, 1) for u in icos.UNITS])
    rotations = {_key(_rotation(u).ravel()): _rotation(u) for u in place1}
    assert len(place1) == 120
    assert len(rotations) == 60
    assert Counter(_order(m) for m in rotations.values()) == {1: 1, 2: 15, 3: 20, 5: 24}


def test_the_pure_units_are_the_h3_root_system() -> None:
    """p:ico(1): the 30 pure units are the H3 roots of p:3d after swapping two
    coordinates, and the 60 rotations preserve the set."""
    place1 = np.array([place(u, 1) for u in icos.UNITS])
    rotations = list({_key(_rotation(u).ravel()): _rotation(u) for u in place1}.values())
    pure = {_key(u[1:]) for u in place1 if abs(u[0]) < 1e-9}
    assert len(pure) == 30
    roots = _h3_root_system()
    assert len(roots) == 30
    # "el de la Prop. p:3d tras intercambiar dos coordenadas" (main.tex, p:ico)
    exchanged = {_key([v[0], v[2], v[1]]) for v in pure}
    assert exchanged == roots
    # "y las 60 rotaciones lo conservan" — the invariant set is the pure units
    # themselves (the manuscript's swap is what aligns them with p:3d's system).
    assert all({_key(m @ np.array(v)) for v in pure} == pure for m in rotations)


def test_the_three_hopf_fibres_fibration_of_the_roots() -> None:
    """p:ico(2): base points 12, 20, 30; orbits 24x10, 40x6, 60x4 over the 240
    roots; inner products 0 or 1 as the manuscript states; the order-4 base
    points are the 30 H3 roots."""
    place1 = np.array([place(u, 1) for u in icos.UNITS])
    place2 = np.array([place(u, 2) for u in icos.UNITS])
    roots = _e8_roots(place1, place2)
    assert len(roots) == 240
    assert {round(_form(r, r), 9) for r in roots} == {2.0}

    expectations = (
        (PHI / 2, 12, 24, 10, {0.0, 1.0}),
        (0.5, 20, 40, 6, {1.0}),
        (0.0, 30, 60, 4, {0.0}),
    )
    for real_part, base_size, orbit_count, orbit_size, inner in expectations:
        index = next(i for i in range(120) if abs(place1[i][0] - real_part) < 1e-9)
        axis = place1[index][1:] / np.linalg.norm(place1[index][1:])
        base = {
            _key(quat_mul(quat_mul(quat_conj(x), np.array([0.0, *axis])), x)[1:])
            for x in place1
        }
        assert len(base) == base_size, f"base points for order {real_part}"
        if real_part == 0.0:
            # the order-4 base points are the 30 pure units, i.e. the H3 system
            # of item 1 in the same coordinate convention.
            pure = {_key(u[1:]) for u in place1 if abs(u[0]) < 1e-9}
            assert base == pure
        seen: set = set()
        orbits = 0
        products = set()
        for root in roots:
            key = _key(np.concatenate(root))
            if key in seen:
                continue
            orbits += 1
            current = root
            for _ in range(20):
                for s in (1, -1):
                    seen.add(_key(np.concatenate([s * current[0], s * current[1]])))
                current = (
                    quat_mul(place1[index], current[0]),
                    quat_mul(place2[index], current[1]),
                )
            products.add(round(_form(root, (quat_mul(place1[index], root[0]), quat_mul(place2[index], root[1]))), 6))
        assert orbits == orbit_count and 240 == orbit_count * orbit_size
        assert products == inner
        assert 240 // orbit_size == orbit_count


def test_the_hurwitz_units_and_the_cube_orbit() -> None:
    """p:ico(3): 24 units without phi (index 5), 12 rotations preserving the
    tetrahedron, and the 60 rotations carry the cube to 5 cubes whose 20
    vertices are the order-6 base points times sqrt 3."""
    place1 = np.array([place(u, 1) for u in icos.UNITS])
    hurwitz = [i for i, u in enumerate(icos.UNITS) if all(b == 0 for a, b in u)]
    assert len(hurwitz) == 24 and 120 // len(hurwitz) == 5
    tetra = { _key(v) for v in ((1, 1, 1), (1, -1, -1), (-1, 1, -1), (-1, -1, 1)) }
    rotations = { _key(_rotation(place1[i]).ravel()): _rotation(place1[i]) for i in hurwitz }
    assert len(rotations) == 12
    assert all({_key(m @ np.array(v)) for v in tetra} == tetra for m in rotations.values())
    cube = [np.array(v, float) for v in itertools.product((1, -1), repeat=3)]
    all_rotations = list({_key(_rotation(u).ravel()): _rotation(u) for u in place1}.values())
    cubes = {frozenset(_key(m @ v, 5) for v in cube) for m in all_rotations}
    vertices = set().union(*cubes)
    index = next(i for i in range(120) if abs(place1[i][0] - 0.5) < 1e-9)
    axis = place1[index][1:] / np.linalg.norm(place1[index][1:])
    base = {
        _key(quat_mul(quat_mul(quat_conj(x), np.array([0.0, *axis])), x)[1:])
        for x in place1
    }
    assert len(cubes) == 5 and len(vertices) == 20
    assert vertices == {_key(3**0.5 * np.array(v), 5) for v in base}


def test_the_mckay_graph_is_the_affine_e8_diagram() -> None:
    """p:ico(4): orthonormal characters, dimensions 1,2,3,4,5,6,4,2,3 with sum of
    squares 120, and the fusion graph is the affine E8 Dynkin diagram (9 nodes,
    8 edges, connected tree, degrees 1,1,1,2,2,2,2,2,3, M dim = 2 dim)."""
    place1 = np.array([place(u, 1) for u in icos.UNITS])
    place2 = np.array([place(u, 2) for u in icos.UNITS])
    t1 = np.arccos(np.clip(place1[:, 0], -1, 1))
    t2 = np.arccos(np.clip(place2[:, 0], -1, 1))

    def chebyshev(k, theta):
        with np.errstate(divide="ignore", invalid="ignore"):
            values = np.sin((k + 1) * theta) / np.sin(theta)
        values[np.isclose(theta, 0)] = k + 1
        values[np.isclose(theta, np.pi)] = (k + 1) * (-1) ** k
        return values

    characters = {
        "1": chebyshev(0, t1),
        "2": chebyshev(1, t1),
        "3": chebyshev(2, t1),
        "4": chebyshev(3, t1),
        "5": chebyshev(4, t1),
        "6": chebyshev(5, t1),
        "2'": chebyshev(1, t2),
        "3'": chebyshev(2, t2),
        "4'": chebyshev(1, t1) * chebyshev(1, t2),
    }
    names = list(characters)
    table = np.array([characters[n] for n in names])
    gram = table @ table.T / 120
    assert np.allclose(gram, np.eye(9), atol=1e-9)
    top = int(np.argmax(place1[:, 0]))
    dimensions = [int(round(c[top])) for c in table]
    assert sorted(dimensions) == sorted([1, 2, 3, 4, 5, 6, 4, 2, 3])
    assert sum(d * d for d in dimensions) == 120
    fusion = np.round((table * characters["2"]) @ table.T / 120).astype(int)
    assert (fusion == fusion.T).all() and set(fusion.ravel()) <= {0, 1}
    dims = np.array(dimensions, dtype=float)
    assert (fusion @ dims == 2 * dims).all()
    edges = [
        (names[i], names[j])
        for i in range(9)
        for j in range(i + 1, 9)
        if fusion[i, j]
    ]
    assert len(edges) == 8  # a tree on 9 nodes: the affine E8 diagram
    assert sorted(fusion.sum(1).tolist()) == [1, 1, 1, 2, 2, 2, 2, 2, 3]
    # connected
    adjacency = {n: set() for n in names}
    for a, b in edges:
        adjacency[a].add(b)
        adjacency[b].add(a)
    seen, frontier = {names[0]}, [names[0]]
    while frontier:
        for neighbour in adjacency[frontier.pop()]:
            if neighbour not in seen:
                seen.add(neighbour)
                frontier.append(neighbour)
    assert len(seen) == 9
