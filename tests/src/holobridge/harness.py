"""Neutral helpers for the claim tests: sequences, placements, exact enumeration.

No assertion and no print lives here (family rule: a helper never asserts).
The one non-trivial routine is ``count_short_vectors``, the suite's own
Fincke-Pohst enumeration over a Cholesky factor: the delivered scripts counted
short vectors with ``fpylll``, which this environment does not provide and
which the suite therefore does not depend on.  The count is of INTEGER vectors
with ``x^T G x <= bound``, so a claim such as "196 560 vectors of norm 4" is
recomputed from the lattice itself.
"""
from __future__ import annotations

import math
from functools import lru_cache
from pathlib import Path

import numpy as np

REPO_ROOT = Path(__file__).resolve().parents[3]
MAIN_TEX = REPO_ROOT / "main.tex"


def fib(n: int) -> int:
    a, b = 0, 1
    for _ in range(n):
        a, b = b, a + b
    return a


def lucas(n: int) -> int:
    a, b = 2, 1
    for _ in range(n):
        a, b = b, a + b
    return a


def quat_mul(p, q) -> np.ndarray:
    """Hamilton product of two 4-vectors (the round's ``qm``)."""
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


def quat_conj(p) -> np.ndarray:
    return np.array([p[0], -p[1], -p[2], -p[3]])


def place(u, k: int) -> np.ndarray:
    """Real embedding of a Q(sqrt 5) pair 4-tuple at place k (k=1: phi, k=2: 1-phi)."""
    phi = (1.0 + 5.0**0.5) / 2.0
    return np.array([float(a) + float(b) * (phi if k == 1 else 1 - phi) for a, b in u])


def count_short_vectors(gram, bound: float) -> int:
    """Number of integer vectors x with ``x^T G x <= bound`` (Fincke-Pohst).

    ``gram`` must be positive definite.  The recursion runs on the Cholesky
    factor ``U`` with ``G = U^T U`` so that ``Q(x) = |U x|^2``; the 1e-9
    margins absorb float noise at a bound the lattice does not sit on (the
    bounds used by the suite are 2.5 and 4.5 against norms 2 and 4).
    """
    g = np.asarray(gram, dtype=float)
    n = g.shape[0]
    upper = np.linalg.cholesky(g).T  # G = U^T U
    x = np.zeros(n)
    count = 0

    def rec(i: int, partial: float) -> None:
        nonlocal count
        remaining = bound - partial
        if remaining < -1e-9:
            return
        diag = upper[i, i]
        tail = float(upper[i, i + 1 :] @ x[i + 1 :])
        if remaining <= 0.0:
            root = -tail / diag
            nearest = round(root)
            if abs(root - nearest) <= 1e-9:
                x[i] = nearest
                if i == 0:
                    if np.any(x):
                        count += 1
                else:
                    rec(i - 1, partial)
            return
        spread = math.sqrt(remaining)
        low = math.ceil((-tail - spread) / diag - 1e-9)
        high = math.floor((-tail + spread) / diag + 1e-9)
        for xi in range(int(low), int(high) + 1):
            x[i] = xi
            y = diag * xi + tail
            if i == 0:
                if np.any(x):  # the zero vector is not a root
                    count += 1
            else:
                rec(i - 1, partial + y * y)

    rec(n - 1, 0.0)
    return count


@lru_cache(maxsize=1)
def read_manuscript() -> str:
    """The text of ``main.tex`` — the figures a test parses come from here."""
    return MAIN_TEX.read_text(encoding="utf8")
