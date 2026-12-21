r"""The closures of the step and the rank-m limit — the claims the delivered
``cierre_puente.py`` verified (SUPERSEDED-NOT-CARRIED, VER-001).

One owner per figure; this module owns exactly the propositions its delivered
script owned:

* ``p1b`` (un solo cierre): ``F^s(1,0) = (F_{s+1}, F_s)`` and the angle against
  the unstable direction, ``angle * phi^{2s} -> 1/phi`` for ``s = 4, 8, 12, 16``
  — the four figures the manuscript prints are PARSED and asserted at their
  printed precision, and the round's ``1e-7`` bound applies to the converged
  tail, which is where its own assertion ran;
* ``p1c`` (orbitas periodicas): ``|det(F^p - I)| = |N(phi^p - 1)| =
  |L_p - 1 - (-1)^p| = 1,1,4,5,11,16`` for ``p = 1..6`` and
  ``|det(A8^p - I)| = |N|^4`` — the printed list is parsed from ``main.tex``;
* ``p14`` (cierre y limite en rango m): ``det F = -1``, ``det A8 = 1``, the
  period list and its fourth powers, the eigenspace split ``dim E_u = dim E_s =
  4`` with ``rank[E_u|E_s] = 8``, and the printed rate ``distancia * phi^{2s} ->
  1.477056`` on ``E8`` (the figure is parsed, never retyped).

The companion module ``test_two_places_and_line_throat.py`` owns the rest of the
delivered script (``p:lugares`` and ``p6b``); no figure is asserted in both.
"""
from __future__ import annotations

import math
import re

import numpy as np
import sympy as sp

from holobridge import icos
from holobridge.constants import ANGLE_TOL, EIGENSPACE_TOL, PHI
from holobridge.harness import fib, lucas, read_manuscript

STEP = sp.Matrix([[1, 1], [1, 0]])
# The step phi on the integer basis of the icosians (the E8 torus action).
A8 = sp.Matrix([icos.coords(tuple(icos.kmul(icos.PHI, c) for c in b)) for b in icos.BASIS]).T


def _printed_periods() -> list[int]:
    tex = read_manuscript()
    match = re.search(r"ellos: \$([0-9]+(?:,[0-9]+)+)\$ para", tex)
    assert match, "the manuscript no longer prints the period list"
    return [int(v) for v in match.group(1).split(",")]


def test_the_ring_direction_converges_to_the_unstable_line() -> None:
    """p1b: F^s(1,0) = (F_{s+1}, F_s) and angle*phi^{2s} -> 1/phi, at the four
    printed figures of main.tex (s = 4, 8, 12, 16)."""
    tex = read_manuscript()
    match = re.search(
        r"s=4,8,12,16\$?: \$([0-9.]+),\\ ([0-9.]+),\\ ([0-9.]+),\\ ([0-9.]+)\$", tex
    )
    assert match, "the manuscript no longer prints the four angle figures"
    printed = [float(g) for g in match.groups()]
    values = []
    for s in (4, 8, 12, 16):
        direction = (fib(s + 1), fib(s))
        assert direction == tuple(STEP**s * sp.Matrix([1, 0]))  # p1b(1)
        angle = abs(math.atan2(fib(s), fib(s + 1)) - math.atan2(1.0, PHI))
        values.append(angle * PHI ** (2 * s))
    assert [round(v, 6) for v in values] == printed
    # the round's declared slack, applied where its own assertion ran (line 36)
    assert abs(values[-1] - 1 / PHI) < ANGLE_TOL


def test_the_periodic_orbits_are_the_phi_norms() -> None:
    """p1c: |det(F^p - I)| = |N(phi^p - 1)| = |L_p - 1 - (-1)^p| for p = 1..6,
    and on E8 |det(A8^p - I)| = |N|^4 — the printed list is parsed."""
    printed = _printed_periods()
    assert printed == [1, 1, 4, 5, 11, 16]
    for p in range(1, 7):
        norm = abs((fib(p - 1) - 1) ** 2 + (fib(p - 1) - 1) * fib(p) - fib(p) ** 2)
        plane = abs((STEP**p - sp.eye(2)).det())
        eight = abs((A8**p - sp.eye(8)).det())
        assert norm == printed[p - 1] == abs(lucas(p) - 1 - (-1) ** p)
        assert plane == norm and eight == norm**4


def test_the_eight_torus_action_of_phi() -> None:
    """p14(1): det F = -1, det A8 = 1 with dim E_u = dim E_s = 4 and rank 8, and
    the printed rate distancia*phi^{2s} -> 1.477056 on E8."""
    assert STEP.det() == -1 and A8.det() == 1
    assert A8.trace() == 4
    assert sp.factor(A8.charpoly(sp.Symbol("x")).as_expr()) == (
        sp.Symbol("x") ** 2 - sp.Symbol("x") - 1
    ) ** 4
    numeric = np.array(A8.tolist(), dtype=float)
    eigenvalues, eigenvectors = np.linalg.eig(numeric)
    stable = np.linalg.qr(np.real(eigenvectors[:, np.abs(eigenvalues - PHI) < EIGENSPACE_TOL]))[0]
    unstable = np.real(eigenvectors[:, np.abs(eigenvalues + 1 / PHI) < EIGENSPACE_TOL])
    assert stable.shape[1] == 4 and unstable.shape[1] == 4
    assert np.linalg.matrix_rank(np.hstack([stable, unstable])) == 8
    tex = read_manuscript()
    match = re.search(r"\\cdot\\gold\^\{2s\}\\to([0-9.]+)", tex)
    assert match, "the manuscript no longer prints the E8 rate"
    printed_rate = float(match.group(1))
    rates = []
    for s in (4, 8, 12):
        x = np.linalg.matrix_power(numeric, s) @ np.eye(8)[0]
        x /= np.linalg.norm(x)
        rates.append(np.linalg.norm(x - stable @ (stable.T @ x)) * PHI ** (2 * s))
    assert round(rates[-1], 6) == printed_rate
    assert abs(rates[-1] - rates[-2]) < 1e-6  # the rate has converged by s = 8
