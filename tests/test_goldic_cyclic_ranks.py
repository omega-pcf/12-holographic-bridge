r"""The ranks with irreducible symmetry — the claim the delivered
``puente_ciclotomico.py`` verified for Proposition ``p:rangos``
(SUPERSEDED-NOT-CARRIED, VER-001).

One owner per figure; this module owns exactly ``p:rangos``: for
``m = 1..12`` the ranks whose golden cyclotomic ring lands at ``m`` (``5 | N``
and ``tot(N) = 2m``) are the cells the manuscript's table prints — ``5,10`` at
``m = 2``; ``15,20,30`` at ``4``; ``40,60`` at ``8``; ``25,50`` at ``10``;
``35,45,70,90`` at ``12`` and empty otherwise — and ``14`` is not a value of
``tot``.

The table cells are PARSED from ``main.tex``, never retyped.
"""
from __future__ import annotations

import sympy as sp


def _printed_rank_cells() -> dict[int, list[int]]:
    """The rank table of main.tex: {m: [N, ...]}, '-' cells as empty lists."""
    from holobridge.harness import read_manuscript

    cells: dict[int, list[int]] = {}
    for line in read_manuscript().splitlines():
        parts = [p.strip() for p in line.split("&")]
        if len(parts) >= 4 and parts[0].isdigit() and parts[1].startswith("$H^{"):
            m = int(parts[0])
            cell = parts[3].replace("$", "").strip()
            cells[m] = [] if cell in {"---", r"---"} else [int(v) for v in cell.split(",")]
    return cells


def test_the_goldic_cyclotomic_ranks_match_the_printed_table() -> None:
    """p:rangos: {N : 5 | N, tot(N) = 2m, N < 500} equals the printed cell of
    every row m = 1..12 of the manuscript's rank table."""
    printed = _printed_rank_cells()
    assert sorted(printed) == list(range(1, 13)), "the rank table no longer has rows 1..12"
    computed: dict[int, list[int]] = {}
    for m in range(1, 13):
        computed[m] = [n for n in range(5, 500, 5) if int(sp.totient(n)) // 2 == m]
    for m in range(1, 13):
        assert computed[m] == printed[m], f"rank m={m}"


def test_fourteen_is_not_a_value_of_the_totient() -> None:
    """p:rangos: 14 is not a value of tot (the manuscript's 'clasico' step)."""
    assert all(int(sp.totient(n)) != 14 for n in range(1, 1000))
