r"""The corners glued by the primes of E8 — the claim the delivered
``puente_ciclotomico.py`` verified for Proposition ``p235``
(SUPERSEDED-NOT-CARRIED, VER-001).

One owner per figure; this module owns exactly ``p235``:

* the non-square dimensions whose solenoid uses only the primes ``2,3,5`` are
  the ``n`` with ``d_n = (n-1)/gcd(4,n-1)`` smooth over ``{2,3,5}`` — the
  printed prefix ``2,3,5,6,7,10,11,13,17,19,21,26`` is PARSED and the sweep
  runs to ``n < 70``, the range the manuscript's mark declares;
* the first dimension needing another prime is ``n = 8``, which needs the 7;
* ``tr lambda_n = 2 + 4/(n-1)`` is always above 2 and tends to 2 (the corner
  step is hyperbolic in every dimension);
* for every ``p | d_n`` with ``n <= 26`` the translation length
  ``-2 v_p(tr lambda_n)`` is 2 or 4.

The delivered ``hilo_dimensiones.py:77`` printed the same table of denominators
and primes; its copy is conciled here (VER-001), as is the exact list Lean
certifies as ``translation_lengths`` — this module asserts the printed
``{2,4}`` range, not the certificate.
"""
from __future__ import annotations

import math
import re
from fractions import Fraction as Fr

import sympy as sp

from holobridge.harness import read_manuscript


def _smooth(m: int) -> bool:
    """Whether every prime factor of m lies in {2,3,5}."""
    for p in (2, 3, 5):
        while m % p == 0:
            m //= p
    return m == 1


def _conductor(n: int) -> int:
    """d_n = (n-1)/gcd(4, n-1) — the denominator of tr lambda_n = 2(n+1)/(n-1)."""
    return (n - 1) // math.gcd(4, n - 1)


def test_the_glued_corners_are_exactly_the_smooth_conductors() -> None:
    """p235: the printed prefix matches the sweep for n < 70 (the mark's range)."""
    tex = read_manuscript()
    # WIT-002: the range the mark's note prints is read back from main.tex.
    printed = re.search(r"\(\$n<(\d+)\$\)", tex)
    assert printed, "the manuscript no longer prints the glued-corner range"
    assert int(printed.group(1)) == 70, "the printed glued-corner range moved"
    match = re.search(r"n=2,3,5,6,7,10,11,13,17,19,21,26", tex)
    assert match, "the manuscript no longer prints the glued-corner prefix"
    glued = [
        n
        for n in range(2, 70)
        if math.isqrt(n) ** 2 != n and _smooth(_conductor(n))
    ]
    assert glued[:12] == [2, 3, 5, 6, 7, 10, 11, 13, 17, 19, 21, 26]
    assert glued == [
        n
        for n in range(2, 70)
        if math.isqrt(n) ** 2 != n
        and all(p in (2, 3, 5) for p in sp.primefactors(_conductor(n)))
    ]


def test_eight_is_the_first_corner_that_needs_another_prime() -> None:
    """p235: n = 8 is not glued and its conductor 7 is the first foreign prime."""
    assert not _smooth(_conductor(8))
    assert sp.primefactors(_conductor(8)) == [7]
    assert _smooth(_conductor(6)) and sp.primefactors(_conductor(6)) == [5]
    assert _smooth(_conductor(7)) and sp.primefactors(_conductor(7)) == [3]


def _vp(p: int, x: Fr) -> int:
    """The p-adic valuation of a rational (round: lean_espejo_puente.vp)."""
    value = x
    exponent = 0
    while value.numerator % p == 0:
        value = Fr(value.numerator // p, value.denominator)
        exponent += 1
    while value.denominator % p == 0:
        value = Fr(value.numerator, value.denominator // p)
        exponent -= 1
    return exponent


def test_the_corner_trace_stays_hyperbolic_and_tends_to_two() -> None:
    """p235: tr lambda_n = 2 + 4/(n-1) > 2 for every non-square n, tending to 2,
    and the p-adic translation length is 2 or 4 for n <= 26."""
    non_squares = [n for n in range(2, 1001) if math.isqrt(n) ** 2 != n]
    traces = {n: Fr(2 * (n + 1), n - 1) for n in non_squares}
    assert all(t > 2 for t in traces.values())
    assert abs(float(traces[1000 - 1]) - 2.0) < 0.01  # tends to 2
    assert sp.limit(2 * (sp.Symbol("n") + 1) / (sp.Symbol("n") - 1), sp.Symbol("n"), sp.oo) == 2
    for n in range(2, 27):
        if math.isqrt(n) ** 2 == n:
            continue
        trace = Fr(2 * (n + 1), n - 1)
        for p in sp.primefactors(trace.denominator):
            assert -2 * _vp(p, trace) in (2, 4), f"n={n}, p={p}"
