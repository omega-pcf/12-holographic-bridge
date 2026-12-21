r"""The pentagon is the third elliptic point — the claim the delivered
``puente_ciclotomico.py`` verified for Proposition ``p:elipticos``
(SUPERSEDED-NOT-CARRIED, VER-001).

One owner per figure; this module owns exactly ``p:elipticos``: the elliptic
elements of ``SL2(Z[phi])`` of trace ``0``, ``1`` and ``phi`` have order
``4``, ``6`` and ``10`` in ``SL2`` and ``2``, ``3``, ``5`` in ``PSL2`` — the
golden throat's three elliptic points, the third of which is the pentagon.

The orders are computed with EXACT Q(sqrt 5) pair arithmetic (the suite's
``holobridge.icos``), never with symbolic matrix powers: those swell the
expression tree and hang the suite.
"""
from __future__ import annotations

from fractions import Fraction as Fr

from holobridge import icos

MINUS_ONE = (Fr(-1), Fr(0))
ZERO_PAIR = icos.Z0
IDENTITY = [[icos.ONE, ZERO_PAIR], [ZERO_PAIR, icos.ONE]]


def _mul2(a: list, b: list) -> list:
    """2x2 product over Q(sqrt 5) pairs."""
    return [
        [
            icos.kadd(icos.kmul(a[0][0], b[0][0]), icos.kmul(a[0][1], b[1][0])),
            icos.kadd(icos.kmul(a[0][0], b[0][1]), icos.kmul(a[0][1], b[1][1])),
        ],
        [
            icos.kadd(icos.kmul(a[1][0], b[0][0]), icos.kmul(a[1][1], b[1][0])),
            icos.kadd(icos.kmul(a[1][0], b[0][1]), icos.kmul(a[1][1], b[1][1])),
        ],
    ]


def _element(trace: tuple) -> list:
    """((trace, -1), (1, 0)) — the round's elliptic element of the given trace."""
    return [[trace, MINUS_ONE], [(Fr(1), Fr(0)), ZERO_PAIR]]


def _order(element: list, limit: int = 30) -> int | None:
    """The order of a matrix of finite order, searching up to ``limit``."""
    power = [row[:] for row in IDENTITY]
    for n in range(1, limit + 1):
        power = _mul2(power, element)
        if power == IDENTITY:
            return n
    return None


def test_the_three_elliptic_orders_of_the_golden_throat() -> None:
    """p:elipticos: trace 0 -> order 4 (PSL 2), trace 1 -> 6 (3), trace phi -> 10 (5)."""
    traces = ((ZERO_PAIR, 4), (icos.ONE, 6), (icos.PHI, 10))
    for trace, sl2_order in traces:
        element = _element(trace)
        # det = trace*0 - (-1)*1 = 1 and the trace is what the element declares
        determinant = icos.ksub(
            icos.kmul(element[0][0], element[1][1]),
            icos.kmul(element[0][1], element[1][0]),
        )
        assert determinant == icos.ONE
        assert element[0][0] == trace
        assert _order(element) == sl2_order
        assert sl2_order % 2 == 0
    assert [order // 2 for _, order in traces] == [2, 3, 5]
