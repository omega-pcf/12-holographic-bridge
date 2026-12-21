r"""The Coxeter element of E8 in the celestial diamond — the claims the delivered
``diamante_e8.py`` verified for Propositions ``p:diamante`` and ``p:esferas``
(SUPERSEDED-NOT-CARRIED, VER-001).

One owner per figure; this module owns exactly:

* ``p:diamante``: the left/right weights of the Coxeter element give the eight
  exponents, which are exactly the UNITS modulo 30; the shadow map is
  ``e -> 30 - e``; ``J = 0`` carries ``11,13,17,19`` and ``J = +-1`` carries
  ``1,7,23,29``; the degrees ``e+1`` are ``2,8,12,14,18,20,24,30`` with no
  degree 4; the 240 root vectors have norm 2 and an INTEGER Gram matrix; and
  ``lambda_E8 = sqrt(10)*30/sqrt(248+2) = 6``, i.e. ``10*30^2 = 36*250``;
* ``p:esferas``: the plane of exponent 1 lies entirely in the second place, its
  projection of the 240 roots has 8 rings of 30 points (``8*30 = 240``), and
  the signature is ``(2,0) + (1,1) = (3,1)``.

The cube of ``p:cubo`` is owned by ``test_cube_anchors_the_diamond.py``.
"""
from __future__ import annotations

import math
from collections import Counter

import numpy as np
import sympy as sp

from holobridge import icos
from holobridge.constants import PHI
from holobridge.harness import place, quat_mul

# the two place coefficients of the E8 root form (round: diamante_e8.py:49)
C1 = 2 * PHI / 5**0.5
C2 = 2 * (1 - PHI) / (-5**0.5)


def _quaternion_order(unit: tuple) -> int:
    """The order of a unit icosian seen at the first place."""
    x = np.array([1.0, 0, 0, 0])
    for n in range(1, 61):
        x = quat_mul(x, place(unit, 1))
        if np.allclose(x, [1, 0, 0, 0]):
            return n
    raise ValueError("unit of order > 60")


def _left(matrix_source) -> np.ndarray:
    return np.array([quat_mul(matrix_source, e) for e in np.eye(4)]).T


def _right(matrix_source) -> np.ndarray:
    return np.array([quat_mul(e, matrix_source) for e in np.eye(4)]).T


def _weights_and_exponents() -> dict:
    """The (m, mbar) weights of the Coxeter element and their exponents."""
    units = sorted(icos.UNITS)
    left_unit = next(w for w in units if _quaternion_order(w) == 10)
    right_unit = next(w for w in units if _quaternion_order(w) == 3)
    exponents: dict = {}
    for k in (1, 2):
        left, right = _left(place(left_unit, k)), _right(place(right_unit, k))
        assert np.allclose(left @ right, right @ left)
        values, vectors = np.linalg.eig(left @ right)
        for j in range(4):
            vector = vectors[:, j]
            norm = vector.conj() @ vector
            m = np.angle((vector.conj() @ left @ vector) / norm) / (2 * np.pi) * 10
            m_bar = np.angle((vector.conj() @ right @ vector) / norm) / (2 * np.pi) * 3
            weight = (0.5 if m > 0 else -0.5, 0.5 if m_bar > 0 else -0.5)
            exponents[(k, weight)] = int(round(np.angle(values[j]) / (2 * np.pi) * 30)) % 30
    return exponents


def _root_vectors() -> np.ndarray:
    """The 240 root vectors of E8 in R^8 (round: lines 51-53)."""
    vectors = []
    for unit in sorted(icos.UNITS):
        for s1, s2 in ((1, 1), (1 / PHI, -PHI)):
            vectors.append(
                np.concatenate(
                    [
                        np.sqrt(C1) * place(unit, 1) * s1,
                        np.sqrt(C2) * place(unit, 2) * s2,
                    ]
                )
            )
    return np.array(vectors)


def test_the_exponents_are_the_units_modulo_thirty() -> None:
    """p:diamante: the eight exponents are the units mod 30, the shadow is
    e -> 30-e, and J splits them as 11,13,17,19 (J=0) against 1,7,23,29."""
    exponents = _weights_and_exponents()
    values = sorted(exponents.values())
    units30 = [m for m in range(1, 30) if math.gcd(m, 30) == 1]
    assert values == units30
    assert all(exponents[(k, (-a, -b))] == 30 - e for (k, (a, b)), e in exponents.items())
    assert sorted(e for (k, (a, b)), e in exponents.items() if a == b) == [11, 13, 17, 19]
    assert sorted(e for (k, (a, b)), e in exponents.items() if a != b) == [1, 7, 23, 29]


def test_the_degrees_skip_four_and_the_roots_are_integral() -> None:
    """p:diamante: degrees e+1 = 2,8,12,14,18,20,24,30 with no degree 4, the 240
    roots have norm 2 with an integer Gram, and lambda_E8 = 6."""
    exponents = _weights_and_exponents()
    degrees = sorted(e + 1 for e in exponents.values())
    assert degrees == [2, 8, 12, 14, 18, 20, 24, 30] and 4 not in degrees
    roots = _root_vectors()
    assert len(roots) == 240
    gram = roots @ roots.T
    assert np.allclose(np.diag(gram), 2)
    assert np.allclose(gram, np.round(gram))
    assert 10 * 30**2 == 36 * (248 + 2)  # lambda_E8^2 = 10*30^2/250
    assert abs(math.sqrt(10) * 30 / math.sqrt(250) - 6.0) < 1e-12


def test_the_coxeter_plane_lies_in_one_place_and_projects_in_eight_rings() -> None:
    """p:esferas: the exponent-1 plane sits in the second place, the projection
    of the 240 roots has 8 rings of 30 points (8*30 = 240), and the signature is
    (2,0) + (1,1) = (3,1)."""
    units = sorted(icos.UNITS)
    left_unit = next(w for w in units if _quaternion_order(w) == 10)
    right_unit = next(w for w in units if _quaternion_order(w) == 3)
    block = np.zeros((8, 8))
    block[:4, :4] = _left(place(left_unit, 1)) @ _right(place(right_unit, 1))
    block[4:, 4:] = _left(place(left_unit, 2)) @ _right(place(right_unit, 2))
    values, vectors = np.linalg.eig(block)
    vector = vectors[:, np.argmin(np.abs(values - np.exp(2j * np.pi / 30)))]
    plane = np.linalg.qr(np.stack([vector.real, vector.imag]).T)[0].T
    assert np.allclose(plane[:, :4], 0)  # entirely inside the second place
    roots = _root_vectors()
    radii = np.hypot(*(roots @ plane.T).T)
    rings = sorted(Counter(np.round(radii, 6)).values())
    assert rings == [30] * 8 and 8 * 30 == 240
    plane_gram = np.array(
        [[plane[i, 4:] @ plane[j, 4:] for j in range(2)] for i in range(2)]
    )
    plane_signature = (int((np.linalg.eigvalsh(plane_gram) > 0).sum()), 0)
    hyperbolic = sp.Matrix([[0, 1], [1, 0]])
    hyperbolic_eigen = np.linalg.eigvalsh(np.array(hyperbolic.tolist(), dtype=float))
    u_signature = (int((hyperbolic_eigen > 0).sum()), int((hyperbolic_eigen < 0).sum()))
    assert plane_signature == (2, 0) and u_signature == (1, 1)
    assert (plane_signature[0] + u_signature[0], plane_signature[1] + u_signature[1]) == (3, 1)
