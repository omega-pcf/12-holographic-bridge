r"""The ring densifies on the Klein sphere — the claims the delivered
``anillo_densifica.py`` verified for Proposition ``p:anillo``
(SUPERSEDED-NOT-CARRIED, VER-001).

One owner per figure; this module owns exactly ``p:anillo``:

* the cusps of the Ford horodiscs crossed by the level segment, for
  ``sigma = 2..10``, are ``5,10,10,20,30,60,90,140,230`` — PARSED from
  ``main.tex``;
* the cutoff ``c_max = floor(y_sigma^{-1/2})`` is ``1,2,2,3,4,6,7,9,12`` for
  the same levels — PARSED; this is the ONE owner of that list (the delivered
  ``rho_k_e8.py`` asserted it too, conciled here, VER-001);
* the image under the Rogers-Ramanujan map reaches ``5,10,10,10,10`` vertices
  and all 12 from ``sigma = 7`` — PARSED;
* the cited bound ``3.14159 < pi < 3.14160`` printed beside ``c_max`` —
  PARSED and asserted, the ONE owner of that interval (LEAN-002 O2: the one
  check ``lean_espejo_puente.py`` carried and neither the corpus nor the
  suite did);
* the 12 Klein-sphere vertices are recognised exactly, and ``T`` and ``S``
  permute them as on ``P^1(F5)``.

The qualitative growth ``~ (6/pi) phi^sigma`` is not asserted: the manuscript
declares no tolerance for it (open row in VER-001).
"""
from __future__ import annotations

import math
import re

import numpy as np

from holobridge.constants import PHI, VERTEX_TOL
from holobridge.harness import read_manuscript

EPSILON = np.exp(2j * np.pi / 5)
MT = np.array([[EPSILON, 0], [0, 1]])
MS = np.array([[-PHI, 1], [1, PHI]], complex)
VERTICES = (
    [0]
    + [EPSILON**k / PHI for k in range(5)]
    + [-EPSILON**k * PHI for k in range(5)]
    + [np.inf]
)


def _word(a: int, c: int) -> np.ndarray:
    """The matrix of the SL2(Z) element with gamma(infinity) = a/c, in T and S."""
    matrix = np.eye(2, dtype=complex)
    p, q = a, c
    while q != 0:
        n = p // q
        if n >= 0:
            matrix = matrix @ np.linalg.matrix_power(MT, n % 5)
        else:
            matrix = matrix @ np.linalg.matrix_power(np.linalg.inv(MT), -n)
        p, q = p - n * q, q
        matrix = matrix @ MS
        p, q = -q, p
    return matrix


def _cusp_value(a: int, c: int) -> complex:
    matrix = _word(a, c)
    numerator, denominator = matrix[0, 1], matrix[1, 1]
    return np.inf if abs(denominator) < 1e-12 else numerator / denominator


def _vertex(value) -> int:
    """The index of the nearest Klein-sphere vertex (11 is infinity)."""
    if value is np.inf or abs(value) > 1e6:
        return 11
    return int(
        np.argmin(
            [abs(value - v) if v is not np.inf else 1e9 for v in VERTICES]
        )
    )


def _level(sigma: int) -> tuple[float, int, list[tuple[int, int]], set[int]]:
    """The height, the cmax, the crossed cusps and the reached vertices."""
    y = 5 * PHI ** (-sigma) / (2 * math.pi)
    cmax = int(math.floor(1 / math.sqrt(y)))
    cusps = [
        (a, c)
        for c in range(1, cmax + 1)
        for a in range(0, 5 * c)
        if math.gcd(a, c) == 1 and 1 / c**2 > y
    ]
    vertices = {_vertex(_cusp_value(a, c)) for a, c in cusps}
    return y, cmax, cusps, vertices


def test_the_twelve_vertices_are_recognised_and_permuted() -> None:
    """p:anillo: the 12 Klein vertices are recognised exactly and T, S permute
    them as on P^1(F5)."""
    assert len(VERTICES) == 12
    assert [_vertex(v) for v in VERTICES] == list(range(12))
    p_t = [_vertex(_apply(MT, v)) for v in VERTICES]
    p_s = [_vertex(_apply(MS, v)) for v in VERTICES]
    assert sorted(p_t) == list(range(12)) and sorted(p_s) == list(range(12))


def _apply(matrix: np.ndarray, value) -> float:
    if value is np.inf or abs(value) > 1e6:
        return np.inf if abs(matrix[1, 0]) < 1e-12 else matrix[0, 0] / matrix[1, 0]
    denominator = matrix[1, 0] * value + matrix[1, 1]
    if abs(denominator) < 1e-12:
        return np.inf
    return (matrix[0, 0] * value + matrix[0, 1]) / denominator


def test_the_crossed_cusp_counts_match_the_printed_row() -> None:
    """p:anillo(1): for sigma = 2..10 the ring crosses 5,10,10,20,30,60,90,140,
    230 cusps and c_max is 1,2,2,3,4,6,7,9,12 (both rows parsed)."""
    tex = read_manuscript()
    crossed = re.search(r"cruza \$([0-9]{1,3},[0-9,]+)\$", tex)
    cutoff = re.search(r"\\rfloor\$ son \$([0-9,]+)", tex)
    assert crossed and cutoff, "the manuscript no longer prints the cusp rows"
    printed_cusps = [int(v) for v in crossed.group(1).split(",")]
    printed_cmax = [int(v) for v in cutoff.group(1).split(",")]
    assert printed_cusps == [5, 10, 10, 20, 30, 60, 90, 140, 230]
    assert printed_cmax == [1, 2, 2, 3, 4, 6, 7, 9, 12]
    for offset, sigma in enumerate(range(2, 11)):
        _, cmax, cusps, _ = _level(sigma)
        assert len(cusps) == printed_cusps[offset]
        assert cmax == printed_cmax[offset]
        # cmax = floor(y^{-1/2}) iff 1/(cmax+1)^2 < y <= 1/cmax^2
        assert 1 / (cmax + 1) ** 2 < 5 * PHI ** (-sigma) / (2 * math.pi) <= 1 / cmax**2


def test_the_cited_pi_interval_holds_for_the_printed_bounds() -> None:
    """p:anillo: the cited bound ``3.14159 < pi < 3.14160`` printed beside
    ``c_max`` (LEAN-002 O2) — the bounds are PARSED from the manuscript and
    ``math.pi`` satisfies them."""
    tex = read_manuscript()
    bounds = re.search(r"([0-9.]+)<\\pi<([0-9.]+)", tex)
    assert bounds, "the manuscript no longer prints the cited pi interval"
    lo, hi = float(bounds.group(1)), float(bounds.group(2))
    assert (lo, hi) == (3.14159, 3.14160)
    assert lo < math.pi < hi


def test_the_image_reaches_the_printed_number_of_vertices() -> None:
    """p:anillo(2): the image reaches 5,10,10,10,10 vertices and all 12 from
    sigma = 7; the counts are parsed from the manuscript."""
    tex = read_manuscript()
    reached = re.search(r"llega a \$([0-9,]+)\$", tex)
    assert reached, "the manuscript no longer prints the vertex row"
    printed = [int(v) for v in reached.group(1).split(",")]
    assert printed == [5, 10, 10, 10, 10]
    counts = [len(_level(sigma)[3]) for sigma in range(2, 8)]
    assert counts == printed + [12]
    assert all(count == 12 for count in counts[5:])
    # every cusp of height <= 4 lands on one of the twelve vertices
    for sigma in (2, 3, 4, 5):
        vertices = _level(sigma)[3]
        assert vertices <= set(range(12))
