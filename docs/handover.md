# Handover — 12-holographic-bridge

| Field | Value |
|---|---|
| **Document** | `docs/handover.md` |
| **Status** | living — the work this repository has *not* finished, one row per gap |
| **Version** | 1.0 |
| **Date** | 2026-12-21 |
| **Scope** | the gaps of the witness apparatus of *this* repository: every `P` mark that carries no declaration id, what the claim states, why no declaration of `lean/holographic_bridge.lean` carries it, and what would close it; plus the rows of the manuscript this wave left to the author |

`docs/` stays generic, so this file is the one document of the directory
that is tied to a repository state; the per-site *evidence* for each row
lives in `docs/reports/` (WIT-001 §4, WIT-002 §3, WIT-003 §3 and
CIT-002 §2), and the
generated census of the marks lives in `docs/generated/witness-inventory.md`.
Nothing here is a rule: the rules are `docs/witness-contract.md` §6.

## Gaps

A **gap** is a `P` mark of the manuscript whose sentence carries no
declaration id. The mark stays class-pure — `\witness{P}`, `[P]` printed,
**no id invented** (contract §6.1: *a mark with no id keeps the bracket
class-pure; no id is invented for it*). Each gap below was re-read against
the 54 `theorem`s of `lean/holographic_bridge.lean` in wave WIT-003; the
verdict is *no declaration carries this claim*, not *the claim is false* —
every one of them has its proof in the manuscript or in the cited source.

| # | site (`main.tex` / `main_en.tex`) | the claim | why no declaration carries it | closes when |
|--:|---|---|---|---|
| 1 | 348 / 346 — (D7) | the starting equation sums to the exponential series at $z(-1)$ | an identity of analysis; the corpus holds equalities and counts over $\mathbb N$, $\mathbb Z$, $\mathbb Z[\varphi]$, $\mathbb Z[\sqrt5]$, $\mathbb F_5$ | a declaration of the series identity is added, or the mark is written `[P] in~\cite{…}` for the source that carries it. **EDIT-001 (2026-12-22) checked the register for this:** `citation.csl.json` holds no analysis source that carries $\sum_{k\ge0}\varphi^{-k}/k!=e^{1/\varphi}$ at $z(-1)$, so no key was invented and no record added — the mark stays class-pure and the missing record is a row for the author |
| 2 | 409 / 407 — `lem:esquinas` | $\lambda_n$ has norm $1$ and trace $2+4/(n-1)$ | `trace_integral` is a definition, not the lemma; `translation_lengths` *computes* with the trace and never proves it | a declaration of the norm and trace of $\lambda_n$ |
| 3 | 436 / 434 — `p:1d` | the step matrix $\mu$ and $\mu=JFJ^{-1}$ | no declaration of the step matrix | a declaration of $\mu$ and its conjugacy |
| 4 | 458 / 456 — `lem:nivel` | $K_k-\kappa_0-\log k!=k\log\varphi$ | no declaration of the term/level identity | a declaration of that identity |
| 5 | 478 / 476 — `lem:cassini` | $\gcd(F_m,F_{m+1})$ for all $m$ | the corpus carries no gcd or Cassini statement (`exact_arithmetic.fib` is a definition) | a declaration of coprimality |
| 6 | 487 / 485 — `p:alg` | $F^s=F_sF+F_{s-1}I$ and $[J,Y]=\operatorname{diag}(1,-1)$ | no declaration of the step algebra | a declaration of the algebra relations |
| 7 | 505 / 503 — `p1` | the defect limit $0.299064\ldots$ | a limit; outside the corpus's exact arithmetic | a declaration of the limit, or the mark stays numerical only |
| 8 | 542 / 540 — `p1b` | the direction/angle limit | as row 7 | as row 7 |
| 9 | 555 / 553 — `p1c` | $\lvert\det(F^p-I)\rvert$ for $p=1,\dots,6$ | `state.lucas_even` prints only $L_0,L_2,L_4,L_6$ | a declaration of $\det(F^p-I)$ |
| 10 | 576 / 574 — `p7` | $\operatorname{vol}\operatorname{Sym}^k$ and its monodromy | ~~Morton 1967 is a citation, not a declaration~~ — **closed by EDIT-001 (2026-12-22):** the register holds `morton1967` (*Symmetric products of the circle*), which the sentence itself names as the source of the bundle and its monodromy, and the mark now reads `[P] in~\cite{morton1967}` beside that claim (the prose name `(Morton 1967)` stays, the key moves to the mark; mathematics unchanged) | closed |
| 11 | 618 / 616 — `p5a` | the half-plane and horocycle geometry of `p5a` | geometry of $\mathbb H^2$; no declaration | a declaration of the inversion bound in the corpus |
| 12 | 634 / 632 — `p:orbifold` | the stability bound $\lvert A+D\rvert<2$ | ~~Kogelnik–Li is a citation~~ — **closed by EDIT-001 (2026-12-22):** the register holds `kogelnik1966` (*Laser Beams and Resonators*), the work the sentence already attributes the $ABCD$ stability condition to, and the mark now reads `[P] in~\cite{kogelnik1966}` beside that claim (the key moved from the source list to the mark; mathematics unchanged) | closed |
| 13 | 645 / 643 — `p6` | the Busemann difference between the levels $0$ and $-k$ | no declaration | a declaration of the difference |
| 14 | 663 / 661 — `p6b` | the line throat is unimodular of signature $(4,2)$ | no lattice material in the corpus (the suite owns the figure) | a declaration of the Gram form |
| 15 | 678 / 676 — `p:elipticos` | the elliptic points of the golden throat | no declaration of the elliptic points | a declaration of the three orders |
| 16 | 693 / 691 — `cor:K` | the increments of $K$ | no declaration | a declaration of the increments |
| 17 | 731 / 729 — `p:2d` | the $A_4$ lattice, determinant $5$, $20$ roots | no lattice material in the corpus | a declaration of the lattice data |
| 18 | 744 / 742 — `lem:plano` | the monodromy and the $\mathbb Z[\zeta_k]$ plane lemma | no declaration | a declaration of the plane lemma |
| 19 | 800 / 798 — `p:seisraiz` | the $6\sqrt3$ hexagon identities (items (2)–(4); item (1) now carries its own tag) | no declaration of the hexagon identities; the two external Lean names were sitting **inside the citation** of CW6, and contract §6.5 wants them in a tag beside the claim — **executed by CIT-002**: `\witness[epsilon0\_from\_projection, PaperS2.M\_PCF\_eq\_pi\_div\_eps0]{P}~in~\cite{gonzalez26cw}` at item (1), statement untouched (the `PaperS2.` qualification is EDIT-001's A5, see *Rows left to the author* 1) | what remains: a declaration of the hexagon identities (items (2)–(4) keep the class-pure `[P]`). **EDIT-001 (2026-12-22) read the three items one by one against the 54 `theorem`s and placed no id:** (2) is the triangular-bit geometry ($\lVert v\rVert=\sqrt3/2$, $\operatorname{Im}\omega$, $\pi/3$, $\tan(\pi/6)$) and attributes itself to Props. `p:orbifold`/`p:cristal` by `\ref`, not to a declaration; (3) is the $6\sqrt3$ hexagon area with twelve cells of covolume $\sqrt3/2$ — the corpus has no area or covolume statement (`hex_ball_37` counts nodes, `hex_growth` the hex numbers); (4) is $e^{i\varepsilon_0M}=-1$ identified with the eigenvalue of $S^2=(ST)^3=-I$, a consequence of $\varepsilon_0M=\pi$ that item (1)'s tag already carries and an identification the item attributes to Prop. `p:orbifold` — no declaration states it |
| 20 | 830 / 828 — `p8` | the orientation character $\operatorname{sgn}=(-1)^{k-1}=\det F^{k-1}$ | `state.parity_throat` is the mod-4 restatement, cited at `p18` | a declaration of the sign character |
| 21 | 841 / 839 — `p8` | the sign $(\det J)^{k-1}$ | no declaration | a declaration of the sign |
| 22 | 846 / 844 — `p:3d` | the $D_6$ lattice, determinant $4$, $60$ roots | no lattice material in the corpus | a declaration of the lattice data |
| 23 | 904 / 902 — `p:rhon` | $\rho=e^{-K}$ | the `state` material carries no such theorem | a declaration of $\rho=e^{-K}$ |
| 24 | 938 / 936 — `p4` | the torus-knot / word claim of `p4` | no declaration | a declaration of the word invariant |
| 25 | 965 / 963 — `p11` | $E_8$ as an even unimodular rank-$8$ lattice | no lattice material in the corpus | a declaration of the lattice |
| 26 | 981 / 979 — `p:e8ciclo` | the $\Phi_{20},\Phi_{15},\Phi_{30}$ modules | the corpus certifies only the exponent tables cited at `p:diamante` | a declaration of the modules |
| 27 | 991 / 989 — `p:e8ciclo` | the Coxeter element's eigenvalue and order $30$ | `state.weyl_e8_order` is $\lvert W(E_8)\rvert$ and is already quoted at `cor:e8K` | a declaration of the eigenvalue |
| 28 | 1154 / 1152 — `p9pi` | the $\pi$/$\varphi$ bridge identities | no declaration | a declaration of the bridge |
| 29 | 1171 / 1169 — `p5b` | the $SO(5,1)$ throat geometry | no declaration | a declaration of the ambient group data |
| 30 | 1189 / 1187 — `p13a` | $\mathrm{II}_{9,1}$ and the $E_8$ throat | no lattice material in the corpus | a declaration of the signature |
| 31 | 1201 / 1199 — `p13a` | the icosians densely embedded in $H=\mathbb R^4$ | no declaration | a declaration of the embedding |
| 32 | 1302 / 1300 — `p10b` | the three fives (conductor and clock) | `z_phi.red5_sqrt5` is a reduction mod $\sqrt5$, not the conductor/clock claims | a declaration of the conductor claims |
| 33 | 1386 / 1385 — `p16` | the Coxeter sums $H_2,\dots,H_4$ and the absence of $H_5$ | no declaration | a declaration of the sums |
| 34 | 1396 / 1395 — `p:rangos` | the golden cyclotomic ranks and $14$ not being a totient value | no declaration (the suite owns both) | a declaration of the ranks or of $\varphi(n)\ne14$ |
| 35 | 1409 / 1408 — `p12` | the Leech lattice and its $196\,560$ vectors (EDIT-001: **split** — the number is now witnessed on its own, so this row is the lattice only) | no lattice declaration; `leech_min_pairs` and `leech_to_monster` are arithmetic identities and are now quoted in the tag of `p:monstruo` (WIT-003), not here | **split executed by EDIT-001 (2026-12-22):** the mark after the claim became two — `\witness{P}` (class-pure) beside the lattice properties with `\witness[\testref{test\_the\_leech\_lattice\_is\_even\_unimodular\_of\_rank\_twenty\_four}]{N}`, and `\witness[\testref{test\_the\_leech\_vector\_counts}]{N}` beside `196\,560`, which is the number the suite verifies; what closes this row now is a declaration of the lattice |
| 36 | 1420 / 1419 — `p13b` | the Leech throat's signature $(26,2)/(13,1)$ | no declaration | a declaration of the signature |
| 37 | 1440 / 1439 — `cor:monstruoK` | the finiteness argument for $\mathrm{Co}_0$ and the Monster | `state.weyl_e8_order` is $\lvert W(E_8)\rvert$ | a declaration of the finiteness step |
| 38 | 1467 / 1466 — `lem:dual` | the compact-duality/parity lemma | `state.parity_throat` is the mod-4 restatement, cited at `p18` | a declaration of the duality |
| 39 | 1476 / 1475 — `p19` | rules 2 and 3: $8=2\cdot4$ and $13=12+1$ (EDIT-001: **split** — rule 1 is now witnessed on its own, so this row is rules 2 and 3) | **rule 1 is declared** as `corners_unit_only_235` (already quoted at `p10`); the 54 `theorem`s carry no declaration of $8=2\cdot4$ or of $13=12+1$ (no exact-arithmetic statement of either — `half_cube_128` and `coxeter_rings` are other facts about $8$), so the arithmetic of the two remaining rules stays a gap | **split executed by EDIT-001 (2026-12-22):** `\witness[corners\_unit\_only\_235]{P}` now sits on the first clause and a class-pure `\witness{P}` on `$12+1$`, the end of the third rule; what closes this row is a declaration of the icosian rank $8=2\cdot4$ and of the Leech throat $13=12+1$ |
| 40 | 1505 / 1504 — `p14` | the items of `p14` | the corpus carries no lattice or torus material | declarations of the items |
| 41 | 1545 / 1544 — `cor:hilo` | the summary of `cor:hilo` | it aggregates cited propositions | a declaration of the aggregate, or the mark moves to the propositions it aggregates |
| 42 | 1583 / 1582 — `cor:invariantes` | the list of invariants | `closings.corners_four` certifies the $n=4$ corner numbers only | a declaration of the list |
| 43 | 1601 / 1600 — `cor:quiebres` | the breakpoints summary | no declaration | a declaration of the summary |
| 44 | 1610 / 1609 — `cor:ciclo` | the crystallographic closing $k\in\{1,2,3,4,6\}$ | no declaration | a declaration of the closing |
| 45 | 1629 / 1628 — `cor:abel` | the maximal abelian table by dimension | no declaration | a declaration of the table |

**Total: 45 rows per file, 43 open gaps per file (86 open across the two
mirrored manuscripts) — rows 10 and 12 were closed by EDIT-001 with the
`[P] in~\cite{key}` form.** The same 45 rows are `main.tex` and
`main_en.tex` mirror images, so each row covers both files, exactly as
WIT-002 §3 counted them. The mechanical census of bare `\witness{P}`
marks is unchanged at 46 per file (45 gap rows + the gloss mark of the
*Marcas* paragraph), because the citable form is still a bare
`\witness{P}` set beside its `\cite`; what EDIT-001 changed there is the
*status* of the row, not the shape of the mark.

## Rows left to the author

1. **The external Lean names of `p:seisraiz` are converted (CIT-002,
   GO executed; name-verified by NAME-001).** Item (1) now carries
   `\witness[epsilon0\_from\_projection, M\_PCF\_eq\_pi\_div\_eps0]{P}~in~\cite{gonzalez26cw}`
   beside the claim CW6 carries, the names are out of the citation
   parenthesis, and the sentence's mathematics is unchanged. What remains
   of row 19: the proposition's own mark (800 / 798) stays class-pure,
   because items (2)–(4) still have no declaration.
   **Name-verification note (NAME-001, resolved):** of the two names,
   `M_PCF_eq_pi_div_eps0` does exist in
   `03-crystalline-worldsheet/lean/CW6_complete_v2.lean` (line 1638,
   inside `namespace PaperS2`) and was left exactly as delivered;
   `M8_epsilon0_from_projection` did **not** exist under that name in any
   tracked file of the family — the `[M8]` theorem there is
   `epsilon0_from_projection` (lines 257–259, same namespace), while
   03's own `tmp/ledger_mapping.json` records the qualified form
   `PaperS2.M8_epsilon0_from_projection`. NAME-001 confirmed the identity
   on content, not on plausibility: the tag's claim quotes
   $\varepsilon_0=\pi_{\mathrm{PCF}}(\sin\frac\pi6,\log\gold,\pi)$ and
   the declaration states
   `projection_PCF (Real.sin (π/6)) (Real.log φ) π = epsilon_0`, and 03's
   own tags print the bare name (`src/chapters/02-methods.tex` lines 346
   and 457), so both manuscripts now print `epsilon0_from_projection`
   with the tag's sentence, its `\cite` and its mark class byte-identical.
   The surviving name was why `witness-inventory` reported **2
   non-standard id parts** (`M_PCF_eq_pi_div_eps0` ×2
   files): the family lint wants snake_case or a namespace-qualified
   declaration. **Resolved by EDIT-001's A5 (2026-12-22):** both files
   now write `PaperS2.M\_PCF\_eq\_pi\_div\_eps0`, the lint-standard
   namespace-qualified form, which resolves at
   `03-crystalline-worldsheet/lean/CW6_complete_v2.lean:1638` inside
   `namespace PaperS2`; `witness-inventory` reports **0 non-standard id
   parts**. Only the qualification of the id changed — the tag's
   sentence, its `\cite` and its mark class are unchanged, and ES and EN
   stay structurally identical (the EN's legacy `\allowbreak{}` inside
   that id went with it, which the preamble's own `\brk@us`
   line-breaking comment already asks for).
2. **LEAN-002 open row O3 — the `lean_espejo_puente.py` mentions.** Two
   remain after WIT-003 removed the manuscript glosses:
   `lean/holographic_bridge.lean` L11 (the module header claim *Every
   statement is checked with exact arithmetic in `lean_espejo_puente.py`*)
   and `docs/figures.md:144` (documentation, not a claim). O2 — the one
   check only that script owned, `3.14159 < π < 3.14160` — is **closed**
   by CIT-002's test in `tests/test_klein_sphere_densification.py`, so
   the header claim can now be dropped or re-pointed at the suite:
   author's call, with the duplication proof at LEAN-002 §4.
3. **Citation rows (CIT-002 §3 carries the full read; the context is
   here).** Three records stay uncited in both manuscripts while
   remaining in `citation.csl.json` and in both printed bibliographies:
   * `coxeter1973` — all six CIT-001 candidate sites read: the *plano de
     Coxeter* of E₈ (fig00b caption), *Su elemento de Coxeter* (intro),
     *el elemento de Coxeter de E₈, de orden 30* (intro *Contraste*),
     *Φ₃₀, el polinomio del elemento de Coxeter* and *(número de Coxeter
     de E₈; ramificación ciclotómica)* (p:e8ciclo), *el elemento de
     Coxeter … tiene orden 30* (its proof) — every one a term-of-art use
     whose statement is computed here or attributed to Springer. The two
     contexts that could carry the book were read too: p11's *los120
     unidades icosianas … son los vértices de la 600-celdas* (proved in
     p11's own proof) and p16's *H₂, H₃, H₄, y no hay H₅*, which is
     cited to `humphreys1990`, whose subject that classification is.
   * `moodypatera1993` — read: p11's icosian lattice → E₈ (proved in
     its own proof), p13a's *los icosianos como un subgrupo denso* (an
     internal cross-reference to Prop. `p6b`), p:cristal(4)'s
     Ewald-sphere node counts (*las cuentas son exactas*) — the
     manuscript never mentions quasicrystals and no sentence's claim is
     carried by *Quasicrystals and icosians*.
   * `shcherbak1988` — read: `p:3d` in full (*las 30 raíces de H₃ … es
     el retículo D₆ (par, determinante 4, 60 raíces: las de H₃ y sus
     múltiplos por φ⁻¹)* with its all-computed proof) and fig15's
     caption; the word *wavefront* appears nowhere in either
     manuscript.

   **Pending for the principal author:** cite one at a site this wave
   did not earn, or rule that they stay uncited for this version. One
   row also holds the four sibling-side divergences reported by CIT-001
   (`03` Conway–Sloane year, `01` Connes year, `08` CW6 creator order,
   `09` PPT volume): zero siblings touched, report-only, left with their
   owners.
4. **Deferred to the next major version.** The R4 per-artifact shape of
   `docs/citations.md` §1 — each artifact `\addbibresource`-ing only its
   own `src/bibliography/<id>.bib` and dropping `\nocite{*}` — still
   needs an author ruling, because it would print the 34 cited records
   instead of the full 37-entry register. The emissions themselves are
   no longer empty (CIT-002): both hold 34 of the 37.
5. **The figure parentheticals** `(\texttt{fig00})` … `(\texttt{fig26})`
   and `(\texttt{\_fig\_densifica})` were **kept**: they name figures, not
   superseded scripts, and rule 9 governs the filename *inside a tag*.
   WIT-002's open row 3 named only the four delivered scripts; those four
   are now gone from both manuscripts.
6. **`p19`'s mark** (row 39) was the one gap closable by an editorial
   split rather than by Lean, and EDIT-001 executed it: the first clause
   now carries `corners_unit_only_235` of its own, the class-pure mark
   sits on rules 2 and 3, and those two stay a gap (no declaration of
   $8=2\cdot4$ or $13=12+1$ in the 54 `theorem`s).
7. **The hedging pass** of WIT-003 found three hedges around statements
   and fixed them (both files); nothing else in the manuscript hedges a
   claim — the scan and its word list are in WIT-003 §5.
8. **A register record is missing for gap row 1 (EDIT-001, 2026-12-22).**
   Gap row 1 (D7, 348 / 346) is the only citable gap that could **not**
   be converted to `[P] in~\cite{key}`: the claim is the series identity
   $\sum_{k\ge0}\varphi^{-k}/k!=e^{1/\varphi}=e^{z(-1)}$, an identity of
   analysis, and `citation.csl.json`'s 37 records hold no analysis source
   that carries it (no textbook or paper on the exponential series among
   them; the family preprints are about zeta values, the Hilbert–Pólya
   plane and celestial holography). No key was invented and no record was
   added — citation records are verified separately. **Closes when the
   author names the source**, the record is authored and verified in the
   usual pass, and the mark is written `[P] in~\cite{<key>}`.

## Related documents

- `docs/witness-contract.md` §6 — the standard (§6.1 the class-pure mark,
  §6.5 rule 3 and rule 9, §6.9 the alphabet without `L`).
- `docs/reports/20261221_WIT-003_witness_reform.md` — the wave that
  mapped these gaps and cleared the double-marks, the `L` labels and the
  stale script names.
- `docs/reports/20261220_WIT-002_deferred_sites_resolve_against_the_suite.md`
  §3 — the audit whose reasons these rows re-verify.
- `docs/generated/witness-inventory.md` — the generated census.
