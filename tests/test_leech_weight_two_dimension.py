r"""From Leech to the Monster — the claim the delivered ``icosaedro_e8_monstruo.py``
verified for Proposition ``p:monstruo`` (SUPERSEDED-NOT-CARRIED, VER-001).

One owner per figure; this module owns exactly ``p:monstruo``: the weight-2
dimension of the Frenkel-Lepowsky-Selman module is

    1/2 * 196560 + 24*25/2 + 2^12 * 24 = 98280 + 300 + 98304 = 196884
    = 196883 + 1,

the coefficient of ``q`` in the ``j`` function.  The arithmetic is recomputed
from its own terms and the printed total is PARSED from the manuscript's
display equation; the count ``196560`` itself is owned by
``test_leech_lattice_from_icosians.py``, which enumerates it from the lattice —
this module uses the number the manuscript prints, never the enumeration.
"""
from __future__ import annotations

import re

from holobridge.harness import read_manuscript


def test_the_weight_two_dimension_is_the_j_coefficient() -> None:
    """p:monstruo: 196560/2 + 300 + 98304 = 196884 = 196883 + 1."""
    tex = read_manuscript()
    match = re.search(
        r"\\tfrac12\\cdot196\\,560\+\\tfrac\{24\\cdot25\}\{2\}\+2\^\{12\}\\cdot24"
        r"=98\\,280\+300\+98\\,304=196\\,884=196\\,883\+1",
        tex,
    )
    assert match, "the manuscript no longer prints the weight-2 display"
    minimal_vectors = 196560
    terms = (minimal_vectors // 2, 24 * 25 // 2, 2**12 * 24)
    assert terms == (98280, 300, 98304)
    assert sum(terms) == 196884 == 196883 + 1
