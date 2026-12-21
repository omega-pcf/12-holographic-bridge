r"""The ring, the step and the forgotten volumes of 1D-3D — the claims the delivered
``verificacion_puente.py`` verified (SUPERSEDED-NOT-CARRIED, VER-001).

One owner per figure; the module owns exactly the claims its delivered script
owned and no figure is asserted here that a sibling module asserts too:

* ``p1`` (Los anillos son cierres): the ring word of level ``s`` is the
  mechanical word of slope ``F_{s+3}/F_{s+4}``, cyclically equal, ``gcd`` 1;
* ``lem:cassini``: Cassini's identity for ``n < 35``;
* ``p:alg`` (El algebra del paso): ``F^s = F_s F + F_{s-1} I`` for ``s <= 30``,
  ``F = J Y`` and ``[J, Y] = diag(1, -1)``;
* ``p1b`` (un solo cierre): the defect of ``e^{2 pi i theta_s}`` against
  ``e^{2 pi i/phi}`` at ``s = 4, 8, 12, 16`` — the four figures the manuscript
  prints are PARSED from ``main.tex`` and asserted at their printed precision;
* ``p8`` (tercera dimension): the cycle on ``Delta^{k-1}`` has sign
  ``(-1)^{k-1}``, so ``Sym^k(S^1)`` is orientable exactly for odd ``k``.  This
  is the ONE owner of that determinant: the delivered ``hilo_dimensiones.py``
  printed the same table and its copy was dropped here (VER-001 §conciliation);
* ``p:semiplano`` and ``p6`` (Busemann): the half-plane inversion bound and
  ``b(phi^-s) - b(1) = s log phi``;
* ``p7`` (log k!): the Monte Carlo volume of ``Sym^k[0, 1/phi]``, seeded as the
  round seeded it and bounded by the round's own rule;
* ``p9v`` (bolas): ``V_{2k} = phi^{-k}/k!`` exact and ``k* = floor(phi^sigma)`` —
  the printed ``k*`` list is parsed from the manuscript;
* ``p3`` (toro de Hopf): ``a/b = phi^{2n}`` and ``area = 4 pi^2 / L_{2|n|}``;
* ``p:seisraiz`` (factor ``6 sqrt 3``) and ``p9`` (esquinas en ``n = 5``).

Tolerances are the round's own declared slacks, named in
``holobridge.constants`` with the delivered line that declared them; no
tolerance is typed at an assertion site (defect D7).
"""
from __future__ import annotations

import cmath
import math
import random
import re
from fractions import Fraction as Fr

from holobridge.constants import (
    ANGLE_TOL,
    BALL_TOL,
    CORNER_TIGHT_TOL,
    CORNER_TOL,
    DEFECT_TOL,
    DENSITY_GAP_TOL,
    HOPF_TOL,
    LOG_PHI,
    MC_FLOOR,
    MC_MULTIPLIER,
    MC_SEED,
    MC_TRIALS,
    PHI,
    SEMIPLANE_TOL,
    SIX_SQRT3_LOOSE_TOL,
    SIX_SQRT3_TOL,
)
from holobridge.harness import fib, lucas, read_manuscript


def _mechanical(slope_num: int, slope_den: int) -> str:
    """The mechanical word of the given slope over one period (round: line 27)."""
    return "".join(
        "A" if (j + 1) * slope_num // slope_den - j * slope_num // slope_den == 1 else "B"
        for j in range(slope_den)
    )


def test_the_ring_word_is_the_mechanical_word() -> None:
    """p1: the ring word of level s closes after F_{s+4} letters with F_{s+3} turns."""
    # WIT-002: the sigma range the mark's note prints is read back from main.tex.
    printed = re.search(r"palabras de \$\\sigma=0,\\dots,(\d+)\$", read_manuscript())
    assert printed, "the manuscript no longer prints the word range"
    assert int(printed.group(1)) == 7, "the printed word range moved"
    word = "AAB"
    for s in range(8):
        # the round rebuilds the word from "AAB" once per level (lines 26-27).
        current = "AAB"
        for _ in range(s):
            current = "".join("AB" if c == "A" else "A" for c in current)
        word = current
        turns, length = fib(s + 3), fib(s + 4)
        mechanical = _mechanical(turns, length)
        assert len(current) == length and current.count("A") == turns
        assert any(current == mechanical[r:] + mechanical[:r] for r in range(length))
        assert math.gcd(length, turns) == 1


def test_cassini_identity_holds_below_35() -> None:
    """lem:cassini: F_{n+1} F_{n-1} - F_n^2 = (-1)^n for n < 35 (the manuscript's range)."""
    # WIT-002: the range the mark's note prints is read back from main.tex.
    printed = re.search(r"\(\$m<(\d+)\$\)", read_manuscript())
    assert printed, "the manuscript no longer prints the Cassini range"
    assert int(printed.group(1)) == 35, "the printed Cassini range moved"
    assert all(fib(n + 1) * fib(n - 1) - fib(n) ** 2 == (-1) ** n for n in range(1, 35))


def test_the_step_algebra_of_the_fibonacci_matrix() -> None:
    """p:alg: F^s = F_s F + F_{s-1} I, F = J Y and [J, Y] = diag(1, -1)."""
    def mm(a, b):
        return [[sum(a[i][k] * b[k][j] for k in range(2)) for j in range(2)] for i in range(2)]

    step = [[1, 1], [1, 0]]
    j_mat, y_mat = [[0, 1], [1, 0]], [[1, 0], [1, 1]]
    assert mm(j_mat, y_mat) == step
    power = [[1, 0], [0, 1]]
    for s in range(1, 31):
        power = mm(step, power)
        assert power == [[fib(s) + fib(s - 1), fib(s)], [fib(s), fib(s - 1)]]
    commutator = [
        [mm(j_mat, y_mat)[i][j] - mm(y_mat, j_mat)[i][j] for j in range(2)] for i in range(2)
    ]
    assert commutator == [[1, 0], [0, -1]]


def test_the_ring_defect_converges_to_the_printed_limit() -> None:
    """p1b: the defect against e^{2 pi i/phi}, at s = 4, 8, 12, 16, equals the
    four figures main.tex prints (parsed, asserted at their printed precision)."""
    tex = read_manuscript()
    match = re.search(
        r"\]\{N\} \(\$([0-9.]+),\\ ([0-9.]+),\\ ([0-9.]+),\\ ([0-9.]+)\$ para", tex
    )
    assert match, "the manuscript no longer prints the four defect figures"
    printed = [float(g) for g in match.groups()]
    limit = 2 * math.pi * math.sqrt(5) / PHI**8
    values = []
    for s in (4, 8, 12, 16):
        theta = Fr(fib(s + 3), fib(s + 4))
        defect = (
            abs(cmath.exp(2j * math.pi * float(theta)) - cmath.exp(2j * math.pi / PHI))
            * PHI ** (2 * s)
        )
        values.append(defect)
    assert [round(v, 6) for v in values] == printed
    # The round declares its bound for the converged tail only: its own
    # assertion ran once, on the last s of the loop (verificacion_puente.py:44),
    # which is where 2*pi*sqrt5*phi^-8 = 0.299064... is the limit statement.
    assert abs(values[-1] - limit) < DEFECT_TOL
    assert abs(printed[-1] - round(limit, 6)) < 1e-9


def test_symmetric_power_orientation_is_the_cycle_sign() -> None:
    """p8: det of the k-cycle on the hyperplane of sum zero is (-1)^{k-1}, so
    Sym^k(S^1) is orientable exactly for odd k (n = 2k+1 = 3 mod 4)."""
    # WIT-002: the k range the mark's note prints is read back from main.tex.
    printed = re.search(r"\(\$k=1,\\dots,(\d+)\$\)", read_manuscript())
    assert printed, "the manuscript no longer prints the p8 range"
    assert int(printed.group(1)) == 8, "the printed p8 range moved"

    def det(matrix):
        if len(matrix) == 1:
            return matrix[0][0]
        return sum(
            (-1) ** j
            * matrix[0][j]
            * det([row[:j] + row[j + 1 :] for row in matrix[1:]])
            for j in range(len(matrix))
        )

    for k in range(1, 9):
        if k == 1:
            sign = 1
        else:
            cycle = lambda v: v[-1:] + v[:-1]
            basis = [
                [1 if t == i else (-1 if t == k - 1 else 0) for t in range(k)]
                for i in range(k - 1)
            ]
            images = [cycle(b) for b in basis]
            coords = [[v[i] for i in range(k - 1)] for v in images]
            sign = det([[coords[j][i] for j in range(k - 1)] for i in range(k - 1)])
        assert sign == (-1) ** (k - 1)
        assert (sign == 1) == (k % 2 == 1)
        assert ((2 * k + 1) % 4 == 3) == (k % 2 == 1)


def test_the_half_plane_inversion_bound() -> None:
    """p:semiplane: S(z) = -1/z stays 1/(2t) away from i/(2t) on the round's grid."""
    worst = 0.0
    for t in (0.3, 1.0, 2.5):
        for x in (-3, -0.7, 0, 0.4, 5):
            w = -1 / complex(x, t)
            worst = max(worst, abs(abs(w - 1j / (2 * t)) - 1 / (2 * t)))
    assert worst < SEMIPLANE_TOL


def test_the_busemann_difference_is_the_step() -> None:
    """p6: b(phi^-s) - b(1) = s log phi (the manuscript's s = 3 at 12 decimals)."""
    s = 3
    difference = -math.log(PHI ** -s)
    assert abs(difference - s * LOG_PHI) < 1e-12
    assert abs(difference - 1.443635475179) < 1e-12


def test_log_factorial_is_the_monte_carlo_volume() -> None:
    """p7: the fraction of ordered points of [0, 1/phi]^k is (1/phi)^k / k! —
    the round's seed and the round's bound (4 sigma + 1e-4)."""
    # WIT-002: the k list the mark's note prints is read back from main.tex.
    printed = re.search(r"\(Monte Carlo \$k=([0-9,]+)\$\)", read_manuscript())
    assert printed, "the manuscript no longer prints the Monte Carlo range"
    assert tuple(int(v) for v in printed.group(1).split(",")) == (2, 3, 4)
    random.seed(MC_SEED)
    for k in (2, 3, 4):
        hits = sum(
            1
            for _ in range(MC_TRIALS)
            if (lambda v: v == sorted(v))([random.random() for _ in range(k)])
        )
        estimate = hits / MC_TRIALS * (1 / PHI) ** k
        exact = (1 / PHI) ** k / math.factorial(k)
        sigma = math.sqrt(exact * (1 / PHI) ** k / MC_TRIALS)
        assert abs(estimate - exact) < MC_MULTIPLIER * sigma + MC_FLOOR


def test_the_ball_volumes_and_the_typical_dimension() -> None:
    """p9v: V_{2k} = phi^{-k}/k! exactly, and k* = floor(phi^sigma) — the printed
    k* list is parsed from main.tex, never retyped."""
    for k in range(9):
        radius_sq = (1 / PHI) / math.pi
        volume = math.pi**k * radius_sq**k / math.gamma(k + 1)
        assert abs(volume - PHI ** -k / math.factorial(k)) < BALL_TOL
    tex = read_manuscript()
    match = re.search(r"k\^\{\*\}=([0-9]+(?:,[0-9]+)+)", tex)
    assert match, "the manuscript no longer prints the k* list"
    printed = [int(v) for v in match.group(1).split(",")]
    assert printed == [math.floor(PHI**s) for s in range(1, 12)]
    assert printed == [
        max(range(400), key=lambda k: k * s * LOG_PHI - math.lgamma(k + 1))
        for s in range(1, 12)
    ]


def test_the_hopf_torus_ratio_and_area() -> None:
    """p3: a/b = phi^{2n} and area = 4 pi^2 / L_{2|n|} for n = -2..4."""
    # WIT-002: the n range the mark's note prints is read back from main.tex.
    printed = re.search(r"\(\$n=-2,\\dots,(\d+)\$\)", read_manuscript())
    assert printed, "the manuscript no longer prints the Hopf-torus range"
    assert int(printed.group(1)) == 4, "the printed Hopf-torus range moved"
    for n in range(-2, 5):
        eta = math.tanh(2 * n * LOG_PHI)
        a_sq, b_sq = (1 + eta) / 2, (1 - eta) / 2
        area = 4 * math.pi**2 * math.sqrt(a_sq * b_sq)
        assert abs(math.sqrt(a_sq / b_sq) - PHI ** (2 * n)) < HOPF_TOL
        assert abs(area - 4 * math.pi**2 / lucas(2 * abs(n))) < HOPF_TOL


def test_the_six_sqrt3_factor() -> None:
    """p:seisraiz: eps0 = log phi/(6 sqrt3), eps0 M = pi, and the hexagon identities."""
    root3 = 3**0.5
    mu, lattice_density, cell = 0.5, 1 / root3, root3 / 2
    eps0 = mu * lattice_density * LOG_PHI / 3
    modulus = 9 * math.pi / (cell * LOG_PHI)
    assert abs(eps0 - LOG_PHI / (6 * root3)) < SIX_SQRT3_TOL
    assert abs(eps0 * modulus - math.pi) < SIX_SQRT3_LOOSE_TOL
    assert abs(9 / cell - 6 * root3) < SIX_SQRT3_LOOSE_TOL
    assert abs(1.5 * root3 * 4 - 6 * root3) < SIX_SQRT3_LOOSE_TOL
    assert abs(12 * root3 / 2 - 6 * root3) < SIX_SQRT3_LOOSE_TOL
    assert abs(abs(0.5 - 0.5 * cmath.exp(2j * math.pi / 3)) - root3 / 2) < SIX_SQRT3_TOL
    assert abs(math.tan(math.pi / 6) - lattice_density) < SIX_SQRT3_TOL


def test_the_corner_product_is_one_only_at_five() -> None:
    """p9: r_in * r_out = 1 only for n = 5 (n < 30), r_out(5) = phi, lambda_5 = phi^2."""
    # WIT-002: the equality the proposition prints — pi r^2 = z(-1) = r_in(5).
    assert re.search(r"z\(-1\)=\\rin\(5\)", read_manuscript()), (
        "the manuscript no longer prints z(-1) = r_in(5)"
    )
    assert abs((5**0.5 - 1) / 2 - 1 / PHI) < CORNER_TIGHT_TOL
    for n in range(1, 30):
        inner, outer = (n**0.5 - 1) / 2, (n**0.5 + 1) / 2
        assert abs(outer - inner - 1) < CORNER_TOL
        assert (abs(inner * outer - 1) < CORNER_TOL) == (n == 5)
    assert abs((5**0.5 + 1) / 2 - PHI) < CORNER_TIGHT_TOL
    assert abs((5**0.5 + 1) / (5**0.5 - 1) - PHI**2) < CORNER_TOL
