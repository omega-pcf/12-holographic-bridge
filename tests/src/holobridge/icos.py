"""Q(sqrt 5), the quaternions over it and the icosian ring ``I``.

Ported from the round's shared library ``icos_core.py`` (SUPERSEDED-NOT-CARRIED,
VER-001): the claim tests recompute from these functions instead of importing a
delivered script.  Arithmetic is exact — pairs ``(a, b)`` mean ``a + b*phi``
with ``phi^2 = phi + 1``, entries are ``fractions.Fraction`` — so every
determinant, coordinate and Gram entry a test asserts is an integer or a
rational, never a rounded float.

Names follow the delivered library (``kmul`` multiplies in Q(sqrt 5),
``qmul`` multiplies quaternions); docstrings are the suite's own.
"""
from __future__ import annotations

import itertools
from fractions import Fraction as Fr

import sympy as sp
from sympy.combinatorics.permutations import Permutation
from sympy.matrices.normalforms import hermite_normal_form

# --- Q(sqrt 5) as pairs (a, b) = a + b*phi -----------------------------------
Z0 = (Fr(0), Fr(0))
ONE = (Fr(1), Fr(0))
PHI = (Fr(0), Fr(1))          # phi
PHIINV = (Fr(-1), Fr(1))      # 1/phi = phi - 1
SIG = (Fr(1), Fr(-1))         # sigma = 1 - phi
C_E8 = (Fr(4, 5), Fr(2, 5))   # 2*phi/sqrt5  (the form of E8)
C_HALF = (Fr(2, 5), Fr(1, 5))  # phi/sqrt5    (the form of the Leech lattice)


def kmul(x: tuple, y: tuple) -> tuple:
    """Product in Q(sqrt 5): (a,b)*(c,d) with phi^2 = phi + 1."""
    a, b = x
    c, d = y
    return (a * c + b * d, a * d + b * c + b * d)


def kadd(x: tuple, y: tuple) -> tuple:
    return (x[0] + y[0], x[1] + y[1])


def ksub(x: tuple, y: tuple) -> tuple:
    return (x[0] - y[0], x[1] - y[1])


def ktr(x: tuple) -> Fr:
    """Trace 2a + b of a + b*phi."""
    return 2 * x[0] + x[1]


def kconj(x: tuple) -> tuple:
    """The non-trivial automorphism (phi -> 1 - phi)."""
    return (x[0] + x[1], -x[1])


# --- quaternions over Q(sqrt 5), as 4-tuples of pairs -------------------------
def qmul(p: tuple, q: tuple) -> tuple:
    a1, b1, c1, d1 = p
    a2, b2, c2, d2 = q
    m = kmul

    def s(*t):
        r = Z0
        for sign, x in t:
            r = kadd(r, x) if sign > 0 else ksub(r, x)
        return r

    return (
        s((1, m(a1, a2)), (-1, m(b1, b2)), (-1, m(c1, c2)), (-1, m(d1, d2))),
        s((1, m(a1, b2)), (1, m(b1, a2)), (1, m(c1, d2)), (-1, m(d1, c2))),
        s((1, m(a1, c2)), (-1, m(b1, d2)), (1, m(c1, a2)), (1, m(d1, b2))),
        s((1, m(a1, d2)), (1, m(b1, c2)), (-1, m(c1, b2)), (1, m(d1, a2))),
    )


def qconj(p: tuple) -> tuple:
    return (p[0], ksub(Z0, p[1]), ksub(Z0, p[2]), ksub(Z0, p[3]))


def kdot(p: tuple, q: tuple) -> tuple:
    """Componentwise product summed over the four slots (the quaternion norm form)."""
    r = Z0
    for i in range(4):
        r = kadd(r, kmul(p[i], q[i]))
    return r


def to8(p: tuple) -> list:
    return [c for x in p for c in x]


def from8(v) -> tuple:
    return tuple((Fr(v[2 * i]), Fr(v[2 * i + 1])) for i in range(4))


# --- the 120 unit icosians and the integer basis of I -------------------------
def unit_icosians() -> list:
    """The 120 units of the icosian ring I, as 4-tuples of Q(sqrt 5) pairs."""
    half = Fr(1, 2)
    units: set = set()
    for i in range(4):
        for s in (1, -1):
            v = [Z0] * 4
            v[i] = (Fr(s), Fr(0))
            units.add(tuple(v))
    for sg in itertools.product((1, -1), repeat=4):
        units.add(tuple((Fr(s) * half, Fr(0)) for s in sg))
    base = [Z0, ONE, SIG, PHI]
    for p in itertools.permutations(range(4)):
        if Permutation(list(p)).is_even:
            for sg in itertools.product((1, -1), repeat=4):
                units.add(
                    tuple(
                        (base[p[k]][0] * half * sg[k], base[p[k]][1] * half * sg[k])
                        for k in range(4)
                    )
                )
    return list(units)


UNITS = unit_icosians()
assert len(UNITS) == 120

_M = sp.Matrix([[int(2 * c) for c in to8(v)] for v in UNITS])
_H = hermite_normal_form(_M.T)
# Z-basis of I: 8 icosians, coordinates halved back out of the integer matrix.
BASIS = [from8([Fr(int(x), 2) for x in _H[:, j]]) for j in range(_H.shape[1])]
assert len(BASIS) == 8
_BM = sp.Matrix([[sp.Rational(c) for c in to8(b)] for b in BASIS]).T
_BMinv = _BM.inv()


def coords(p: tuple) -> list:
    """Integer coordinates of an icosian in BASIS; raises when p is not in I."""
    c = _BMinv * sp.Matrix([sp.Rational(x) for x in to8(p)])
    assert all(x.is_integer for x in c), "not an icosian"
    return [int(x) for x in c]


def in_I(p: tuple) -> bool:
    c = _BMinv * sp.Matrix([sp.Rational(x) for x in to8(p)])
    return all(x.is_integer for x in c)


def gram_I(c: tuple) -> sp.Matrix:
    """The trace form Tr(c*x*y) of the icosians in the integer basis."""
    return sp.Matrix(8, 8, lambda i, j: sp.Rational(ktr(kmul(c, kdot(BASIS[i], BASIS[j])))))
