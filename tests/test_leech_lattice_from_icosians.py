r"""The Leech lattice from icosians — the claim the delivered ``leech_y_gargantas.py``
verified for Proposition ``p12`` (SUPERSEDED-NOT-CARRIED, VER-001).

One owner per figure; this module owns exactly ``p12``: with
``h = (-sqrt5 + i + j + k)/2`` the congruence lattice

    Lambda = {(x,y,z) in I^3 : x = y = z mod I h,  x+y+z = 0 mod I conj(h)}

    with Q_Lambda = Tr(phi/sqrt5 (nu(x) + nu(y) + nu(z)))

is EVEN, unimodular, of rank 24, has NO vectors of norm 2 and 196 560 of norm
4 — the printed count is PARSED from the manuscript — and multiplication by
phi preserves it with characteristic polynomial ``(x^2 - x - 1)^12``.

The construction itself lives in ``holobridge.leech`` (neutral support, shared
with the throats module); the short-vector count uses the suite's own
Fincke-Pohst enumeration (``holobridge.harness.count_short_vectors``) because
the delivered script used ``fpylll``, which this repository does not depend on.
The enumeration is marked ``slow``: about 40 s in rank 24, so ``pnpm run
verify:py`` (``-m 'not slow'``) skips it while ``pnpm run test`` and the
closing full-suite run include it.
"""
from __future__ import annotations

import re

import pytest
import sympy as sp

from holobridge import leech
from holobridge.harness import count_short_vectors, read_manuscript

X = sp.Symbol("x")


def test_the_leech_lattice_is_even_unimodular_of_rank_twenty_four() -> None:
    """p12: rank 24, determinant 1 and even diagonal (the fast half of the
    claim; the vector counts are the slow half, below)."""
    gram = leech.gram()
    assert gram.shape[0] == 24
    assert gram.det() == 1
    assert all(gram[i, i] % 2 == 0 for i in range(24))


@pytest.mark.slow
def test_the_leech_vector_counts() -> None:
    """p12: no vector of norm 2 and 196 560 of norm 4 — the count the
    manuscript prints, recomputed from the lattice."""
    tex = read_manuscript()
    assert re.search(r"196\\,560", tex), "the manuscript no longer prints the count"
    gram = leech.gram()
    assert count_short_vectors(gram, 2.5) == 0
    assert count_short_vectors(gram, 4.5) == 196560


def test_multiplication_by_phi_preserves_the_leech_lattice() -> None:
    """p12: phi acts integrally on Lambda with determinant 1 and characteristic
    polynomial (x^2 - x - 1)^12."""
    action = leech.phi_action()
    assert all(entry.is_integer for entry in action)
    assert action.det() == 1
    assert sp.factor(action.charpoly(X).as_expr()) == (X**2 - X - 1) ** 12
