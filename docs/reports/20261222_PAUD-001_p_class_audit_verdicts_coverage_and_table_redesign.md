# PAUD-001 — every `P` mark of both manuscripts read: 69 verdicts, the ordered coverage plan, and the two tables redesigned

| Field | Value |
|---|---|
| **id** | `PAUD-001` |
| **title** | The 138 `P`-class occurrences of `main.tex` and `main_en.tex` read one by one in their mathematical context, each given a verdict (`V1` correct id / `V2` really-N / `V3` needs-future-declaration / `V4` class-misuse / `V5` keep) with the evidence beside it; then the ordered coverage plan for the open gaps and a concrete column redesign for `docs/generated/witness-inventory.md` and the `## Gaps` table of `docs/handover.md` |
| **status** | report only — verdicts, plan, redesign proposal; **no manuscript line, no mark, no table and no script edited** |
| **date** | 2026-12-22 |
| **version** | 1.0 |
| **repository** | `12-holographic-bridge`; this file is the only path this wave stages, nothing is pushed, no tag is made |

**Scope.** Read-only over `main.tex`, `main_en.tex`, `docs/witness-contract.md` (§6.1–§6.3), `docs/handover.md` (`## Gaps`), `docs/generated/witness-inventory.md`, `lean/holographic_bridge.lean`, `tests/`, and the reports `WIT-001`, `NAME-001`, `EDIT-001`. Nothing in `main.tex`, `main_en.tex`, `package.json`, `citation.csl.json`, `scripts/`, `lean/`, `tests/` or `docs/citations.md` is touched; no sibling repository is opened; nothing is pushed.

## 1. Method

1. **The census is re-derived from the source, not copied.** One pass over each manuscript with the body form of contract §6.1, `\witness[ids]{X}`, skipping every line whose first non-space character is `%` (the three commented `\witness{X}` macro-documentation lines are excluded and counted separately).
2. **The contract first.** §6.1 (one body form, placement-driven, a mark with no id stays class-pure and no id is invented for it) and §6.2 (what each mark asserts: `P` is a declaration certificate of the named Lean module, `N` is an executable numerical test, a mark never carries a citation and never a degree of confidence) are the rules the verdicts are read against.
3. **One site at a time.** For each `P` mark: the claim it follows is read in ES in its context — the text the mark closes, the `N` mark and `\testref`s it shares the sentence with, the enclosing environment (`proposicion` / `lema` / `corolario` / `enumerate` / document) and the section head — and the EN mirror site is checked against it.
4. **Ids resolved, not assumed.** Every bracket is split on `, `, each name unescaped (`\_` → `_`) and looked up in the `theorem`/`def`/`abbrev` headers of `lean/holographic_bridge.lean`; the one pair that is not declared there was resolved by `NAME-001` §5 to `03-crystalline-worldsheet/lean/CW6_complete_v2.lean` (external, content-checked there).
5. **Cross-checked against the two tables that already judge these marks**: `docs/handover.md` `## Gaps` (45 rows, one per class-pure `P` whose sentence carries no id) and the later rulings on it — `EDIT-001` closed rows 10 and 12 and split rows 35 and 39.
6. **One verdict per site**, no scripted replacement anywhere: nothing in the manuscripts was rewritten by this wave.

### The rubric the five labels were read as

The brief names the five verdicts; these are the operational rules applied here, so the counts are reproducible:

| verdict | rule applied |
|---|---|
| **V1 correct id** | the mark carries ids, every id resolves to a declaration, and the declaration is the one the claim names → keep the tag as printed |
| **V2 really-N** | the content the mark carries is numerical verification only → the class should be `N`, the `P` is wrong |
| **V3 needs-future-declaration** | class-pure `[P]`, no id, and no declaration carries the claim → it belongs to the coverage plan of §6 |
| **V4 class-misuse** | the class does not fit the site at all — a claim mark on text that is not a claim, or a mark where the contract allows none |
| **V5 keep** | correct as it stands, no action owed: the gloss/legend mark, or a gap row the operator has already closed |

## 2. The census (measured, both files)

| quantity | `main.tex` | `main_en.tex` | both |
|---|--:|--:|--:|
| `P` marks (comments excluded) | 69 | 69 | **138** |
| — with ids in the bracket | 23 | 23 | 46 |
| — class-pure `[P]` | 46 | 46 | 92 |
| `N` marks | 47 | 47 | 94 |
| commented macro-documentation `\witness{X}` lines | 3 | 3 | 6 |

- **The EN mirror matches the ES file mark for mark**: the 69 ids (23 populated, 46 empty) are the same sequence in the same order, so the ES verdict table below is also the EN table (the `main_en.tex` line of each site is printed with it).
- **Cross-check against the generated census**: `docs/generated/witness-inventory.md` reports inline `\witness[ids]{P}` = 46 and inline bare `\witness{P}` = 92, i.e. **138 `P`**, and `\witness` = 234 (119 per file = 69 `P` + 47 `N` + 3 commented). The two counts agree exactly.
- **Placement**: 49 marks inside `proposicion`, 8 inside `corolario`, 5 inside `lema`, 2 inside `enumerate`, 5 at document level (the legend, the (D7) item, the two `p19`/4D-corners paragraphs). **No `P` sits in a caption, a table cell or a figure note.**
- **The brief's 170 does not match any measured quantity.** The measured `P` census is 138 (69 per file); the nearest counts in the tree are 234 (`\witness` tokens) and 232 (`P` + `N` real marks). Every verdict below is keyed to a measured site, so the counts sum to 69, not to 170 — the discrepancy is recorded as an open row (§9).

## 3. Verdict counts

| verdict | count |
|---|--:|
| V1 correct id | 23 |
| V2 really-N | **0** |
| V3 needs-future-declaration | 43 |
| V4 class-misuse | **0** |
| V5 keep | 3 |
| **total `P` sites (ES; EN mirrors identical)** | **69** |

**Why V2 = 0.** Every one of the 69 marks sits beside a *statement* — a lemma, a proposition, a corollary or an item that asserts something (a gcd, a conjugacy, a lattice, a limit of a sequence, a table of ranks). Not one of them carries a number alone, and where the sentence's content is a number the manuscript already carries a separate `\witness[\testref{…}]{N}` in the same sentence: the numeric half of the evidence is already `N`'s, and the `P` never duplicates it. The two rows whose gap entry records the fallback *or the mark stays numerical only* (rows 7 and 8, sites 511 and 548) are limits **inside** propositions whose content is not numerical only (a non-existence of a finite representation, a foliation) — they are `V3` with that fallback recorded, not `V2`.

**Why V4 = 0.** The only `P` mark on text that is not a claim is the legend (`\paragraph{Marcas.}`, `main.tex:324`), and it is a deliberate, documented **gloss** mark — `WIT-001` §5 converted it as "gloss, class-pure" and gave it `\leavevmode` so the run-in head keeps it inside its sentence. A mark the contract's own wave delivered on purpose is `V5 keep`, not a misuse; a misuse would be a mark the contract forbids, and there is none (no mark in a caption, a table, a definition or a decoration line).

## 4. The 69 verdicts, one row per site

Each row: the ES site, its EN mirror, the bracket exactly as printed, the verdict, and the evidence.

| # | `main.tex` | `main_en.tex` | ids as printed | verdict | evidence |
|--:|--:|--:|---|:--:|---|
| 1 | 324 | 317 | — | **V5** | the legend (`\paragraph{Marcas.}`) — a deliberate class-pure **gloss** mark (WIT-001 §5: `\leavevmode` keeps it inside the run-in head); it annotates no claim, so no declaration is owed |
| 2 | 354 | 347 | — | **V3** | handover §Gaps row 1 (348/346) — *the starting equation sums to the exponential series at $z(-1)$*; closes when: a declaration of the series identity is added, or the mark is written `[P] in~\cite{…}` for the source that carries it. **EDIT-001 (2026-12-22) checked the register for this:** `citation.csl.json` holds no analysis source that carries $\sum_{k\ge0}\varphi^{-k}/k!=e^{1/\varphi}$ at $z(-1)$, so no key was invented and no record added — the mark stays class-pure and the missing record is a row for the author |
| 3 | 415 | 408 | — | **V3** | handover §Gaps row 2 (409/407) — *$\lambda_n$ has norm $1$ and trace $2+4/(n-1)$*; closes when: a declaration of the norm and trace of $\lambda_n$ |
| 4 | 442 | 435 | — | **V3** | handover §Gaps row 3 (436/434) — *the step matrix $\mu$ and $\mu=JFJ^{-1}$*; closes when: a declaration of $\mu$ and its conjugacy |
| 5 | 455 | 448 | `conj_phi` | **V1** | id resolves: `lean/holographic_bridge.lean:45` |
| 6 | 464 | 457 | — | **V3** | handover §Gaps row 4 (458/456) — *$K_k-\kappa_0-\log k!=k\log\varphi$*; closes when: a declaration of that identity |
| 7 | 484 | 477 | — | **V3** | handover §Gaps row 5 (478/476) — *$\gcd(F_m,F_{m+1})$ for all $m$*; closes when: a declaration of coprimality |
| 8 | 493 | 486 | — | **V3** | handover §Gaps row 6 (487/485) — *$F^s=F_sF+F_{s-1}I$ and $[J,Y]=\operatorname{diag}(1,-1)$*; closes when: a declaration of the algebra relations |
| 9 | 511 | 504 | — | **V3** | handover §Gaps row 7 (505/503) — *the defect limit $0.299064\ldots$*; closes when: a declaration of the limit, or the mark stays numerical only |
| 10 | 548 | 541 | — | **V3** | handover §Gaps row 8 (542/540) — *the direction/angle limit*; closes when: as row 7 |
| 11 | 561 | 554 | — | **V3** | handover §Gaps row 9 (555/553) — *$\lvert\det(F^p-I)\rvert$ for $p=1,\dots,6$*; closes when: a declaration of $\det(F^p-I)$ |
| 12 | 582 | 575 | — | **V5** | handover §Gaps row 10 **closed by EDIT-001** — the mark now reads `[P] in~\cite{...}` beside the claim the source itself attributes; no declaration is owed |
| 13 | 606 | 599 | `floor_phi_pow_formula` | **V1** | id resolves: `lean/holographic_bridge.lean:450` |
| 14 | 624 | 617 | — | **V3** | handover §Gaps row 11 (618/616) — *the half-plane and horocycle geometry of `p5a`*; closes when: a declaration of the inversion bound in the corpus |
| 15 | 640 | 633 | — | **V5** | handover §Gaps row 12 **closed by EDIT-001** — the mark now reads `[P] in~\cite{...}` beside the claim the source itself attributes; no declaration is owed |
| 16 | 651 | 644 | — | **V3** | handover §Gaps row 13 (645/643) — *the Busemann difference between the levels $0$ and $-k$*; closes when: a declaration of the difference |
| 17 | 669 | 662 | — | **V3** | handover §Gaps row 14 (663/661) — *the line throat is unimodular of signature $(4,2)$*; closes when: a declaration of the Gram form |
| 18 | 684 | 677 | — | **V3** | handover §Gaps row 15 (678/676) — *the elliptic points of the golden throat*; closes when: a declaration of the three orders |
| 19 | 699 | 692 | — | **V3** | handover §Gaps row 16 (693/691) — *the increments of $K$*; closes when: a declaration of the increments |
| 20 | 723 | 716 | `poisson_mode_values`, `poisson_mode_bracket` | **V1** | ids resolve: `lean/holographic_bridge.lean:457`; `lean/holographic_bridge.lean:462` |
| 21 | 737 | 730 | — | **V3** | handover §Gaps row 17 (731/729) — *the $A_4$ lattice, determinant $5$, $20$ roots*; closes when: a declaration of the lattice data |
| 22 | 750 | 743 | — | **V3** | handover §Gaps row 18 (744/742) — *the monodromy and the $\mathbb Z[\zeta_k]$ plane lemma*; closes when: a declaration of the plane lemma |
| 23 | 773 | 766 | `hex_ball_37` | **V1** | id resolves: `lean/holographic_bridge.lean:273` |
| 24 | 802 | 790 | `epsilon0_from_projection`, `PaperS2.M_PCF_eq_pi_div_eps0` | **V1** | ids resolve: `03-crystalline-worldsheet/lean/CW6_complete_v2.lean:1638` (external, resolved by NAME-001 §5); `03-crystalline-worldsheet/lean/CW6_complete_v2.lean:1638` (external, resolved by NAME-001 §5) |
| 25 | 811 | 799 | — | **V3** | handover §Gaps row 19 (800/798) — *the $6\sqrt3$ hexagon identities (items (2)–(4); item (1) now carries its own tag)*; closes when: what remains: a declaration of the hexagon identities (items (2)–(4) keep the class-pure `[P]`). **EDIT-001 (2026-12-22) read the three items one by one against the 54 `theorem`s and placed no id:** (2) is the triangular-bit geometry ($\lVert v\rVert=\sqrt3/2$, $\operatorname{Im}\omega$, $\pi/3$, $\tan(\pi/6)$) and attributes itself to Props. `p:orbifold`/`p:cristal` by `\ref`, not to a declaration; (3) is the $6\sqrt3$ hexagon area with twelve cells of covolume $\sqrt3/2$ — the corpus has no area or covolume statement (`hex_ball_37` counts nodes, `hex_growth` the hex numbers); (4) is $e^{i\varepsilon_0M}=-1$ identified with the eigenvalue of $S^2=(ST)^3=-I$, a consequence of $\varepsilon_0M=\pi$ that item (1)'s tag already carries and an identification the item attributes to Prop. `p:orbifold` — no declaration states it |
| 26 | 841 | 829 | — | **V3** | handover §Gaps row 20 (830/828) — *the orientation character $\operatorname{sgn}=(-1)^{k-1}=\det F^{k-1}$*; closes when: a declaration of the sign character |
| 27 | 852 | 840 | — | **V3** | handover §Gaps row 21 (841/839) — *the sign $(\det J)^{k-1}$*; closes when: a declaration of the sign |
| 28 | 857 | 845 | — | **V3** | handover §Gaps row 22 (846/844) — *the $D_6$ lattice, determinant $4$, $60$ roots*; closes when: a declaration of the lattice data |
| 29 | 888 | 876 | `cat_mod2_order3`, `lucas_even` | **V1** | ids resolve: `lean/holographic_bridge.lean:253`; `lean/holographic_bridge.lean:409` |
| 30 | 915 | 903 | — | **V3** | handover §Gaps row 23 (904/902) — *$\rho=e^{-K}$*; closes when: a declaration of $\rho=e^{-K}$ |
| 31 | 936 | 924 | `two_mode_levels` | **V1** | id resolves: `lean/holographic_bridge.lean:411` |
| 32 | 949 | 937 | — | **V3** | handover §Gaps row 24 (938/936) — *the torus-knot / word claim of `p4`*; closes when: a declaration of the word invariant |
| 33 | 976 | 964 | — | **V3** | handover §Gaps row 25 (965/963) — *$E_8$ as an even unimodular rank-$8$ lattice*; closes when: a declaration of the lattice |
| 34 | 992 | 980 | — | **V3** | handover §Gaps row 26 (981/979) — *the $\Phi_{20},\Phi_{15},\Phi_{30}$ modules*; closes when: a declaration of the modules |
| 35 | 1002 | 990 | — | **V3** | handover §Gaps row 27 (991/989) — *the Coxeter element's eigenvalue and order $30$*; closes when: a declaration of the eigenvalue |
| 36 | 1025 | 1013 | `e8_fibres`, `five_cubes`, `icosa_euler`, `mckay_sum_squares`, `mckay_eigen`, `mckay_symmetric` | **V1** | ids resolve: `lean/holographic_bridge.lean:333`; `lean/holographic_bridge.lean:335`; `lean/holographic_bridge.lean:337`; `lean/holographic_bridge.lean:353`; `lean/holographic_bridge.lean:356`; `lean/holographic_bridge.lean:357` |
| 37 | 1070 | 1058 | `e8_exponents_units30`, `shadow_pairs_exponents`, `no_degree_four`, `lambda_e8_sq` | **V1** | ids resolve: `lean/holographic_bridge.lean:285`; `lean/holographic_bridge.lean:294`; `lean/holographic_bridge.lean:296`; `lean/holographic_bridge.lean:300` |
| 38 | 1095 | 1083 | `weyl_e8_order` | **V1** | id resolves: `lean/holographic_bridge.lean:420` |
| 39 | 1139 | 1127 | `diamond_corners_parity`, `hex_growth`, `fano_seven`, `half_cube_128` | **V1** | ids resolve: `lean/holographic_bridge.lean:306`; `lean/holographic_bridge.lean:310`; `lean/holographic_bridge.lean:321`; `lean/holographic_bridge.lean:327` |
| 40 | 1165 | 1153 | — | **V3** | handover §Gaps row 28 (1154/1152) — *the $\pi$/$\varphi$ bridge identities*; closes when: a declaration of the bridge |
| 41 | 1174 | 1162 | `corners_four` | **V1** | id resolves: `lean/holographic_bridge.lean:259` |
| 42 | 1182 | 1170 | — | **V3** | handover §Gaps row 29 (1171/1169) — *the $SO(5,1)$ throat geometry*; closes when: a declaration of the ambient group data |
| 43 | 1200 | 1188 | — | **V3** | handover §Gaps row 30 (1189/1187) — *$\mathrm{II}_{9,1}$ and the $E_8$ throat*; closes when: a declaration of the signature |
| 44 | 1212 | 1200 | — | **V3** | handover §Gaps row 31 (1201/1199) — *the icosians densely embedded in $H=\mathbb R^4$*; closes when: a declaration of the embedding |
| 45 | 1217 | 1205 | `omega_no_fixed`, `omega_order_three` | **V1** | ids resolve: `lean/holographic_bridge.lean:376`; `lean/holographic_bridge.lean:382` |
| 46 | 1235 | 1223 | `minkowski_signature`, `coxeter_rings` | **V1** | ids resolve: `lean/holographic_bridge.lean:302`; `lean/holographic_bridge.lean:304` |
| 47 | 1253 | 1241 | `phi_sq` | **V1** | id resolves: `lean/holographic_bridge.lean:41` |
| 48 | 1265 | 1253 | `corners_unit_only_235` | **V1** | id resolves: `lean/holographic_bridge.lean:81` |
| 49 | 1293 | 1281 | `gamma5_width`, `three_sq_neg_one`, `fib_mod5_order20`, `phi_root`, `phi_is_half`, `double_root`, `psl2_f5_order`, `cat_order_five`, `cat_fixes_phi` | **V1** | ids resolve: `lean/holographic_bridge.lean:227`; `lean/holographic_bridge.lean:232`; `lean/holographic_bridge.lean:240`; `lean/holographic_bridge.lean:184`; `lean/holographic_bridge.lean:187`; `lean/holographic_bridge.lean:188`; `lean/holographic_bridge.lean:223`; `lean/holographic_bridge.lean:208`; `lean/holographic_bridge.lean:211` |
| 50 | 1313 | 1301 | — | **V3** | handover §Gaps row 32 (1302/1300) — *the three fives (conductor and clock)*; closes when: a declaration of the conductor claims |
| 51 | 1339 | 1331 | `cusps_per_c`, `cusps_crossed`, `cmax_values_lower`, `cmax_values_upper` | **V1** | ids resolve: `lean/holographic_bridge.lean:393`; `lean/holographic_bridge.lean:397`; `lean/holographic_bridge.lean:476`; `lean/holographic_bridge.lean:480` |
| 52 | 1366 | 1359 | `corners_unit_only_235` | **V1** | id resolves: `lean/holographic_bridge.lean:81` |
| 53 | 1381 | 1374 | `corners_glued_235` | **V1** | id resolves: `lean/holographic_bridge.lean:176` |
| 54 | 1397 | 1390 | — | **V3** | handover §Gaps row 33 (1386/1385) — *the Coxeter sums $H_2,\dots,H_4$ and the absence of $H_5$*; closes when: a declaration of the sums |
| 55 | 1407 | 1400 | — | **V3** | handover §Gaps row 34 (1396/1395) — *the golden cyclotomic ranks and $14$ not being a totient value*; closes when: a declaration of the ranks or of $\varphi(n)\ne14$ |
| 56 | 1419 | 1412 | — | **V3** | handover §Gaps row 35 (1409/1408) — *the Leech lattice and its $196\,560$ vectors (EDIT-001: **split** — the number is now witnessed on its own, so this row is the lattice only)*; closes when: **split executed by EDIT-001 (2026-12-22):** the mark after the claim became two — `\witness{P}` (class-pure) beside the lattice properties with `\witness[\testref{test\_the\_leech\_lattice\_is\_even\_unimodular\_of\_rank\_twenty\_four}]{N}`, and `\witness[\testref{test\_the\_leech\_vector\_counts}]{N}` beside `196\,560`, which is the number the suite verifies; what closes this row now is a declaration of the lattice |
| 57 | 1430 | 1423 | — | **V3** | handover §Gaps row 36 (1420/1419) — *the Leech throat's signature $(26,2)/(13,1)$*; closes when: a declaration of the signature |
| 58 | 1443 | 1436 | `leech_to_monster`, `leech_min_pairs` | **V1** | ids resolve: `lean/holographic_bridge.lean:425`; `lean/holographic_bridge.lean:429` |
| 59 | 1450 | 1443 | — | **V3** | handover §Gaps row 37 (1440/1439) — *the finiteness argument for $\mathrm{Co}_0$ and the Monster*; closes when: a declaration of the finiteness step |
| 60 | 1460 | 1453 | `parity_throat` | **V1** | id resolves: `lean/holographic_bridge.lean:415` |
| 61 | 1477 | 1470 | — | **V3** | handover §Gaps row 38 (1467/1466) — *the compact-duality/parity lemma*; closes when: a declaration of the duality |
| 62 | 1485 | 1478 | `corners_unit_only_235` | **V1** | id resolves: `lean/holographic_bridge.lean:81` |
| 63 | 1486 | 1479 | — | **V3** | handover §Gaps row 39 (1476/1475) — *rules 2 and 3: $8=2\cdot4$ and $13=12+1$ (EDIT-001: **split** — rule 1 is now witnessed on its own, so this row is rules 2 and 3)*; closes when: **split executed by EDIT-001 (2026-12-22):** `\witness[corners\_unit\_only\_235]{P}` now sits on the first clause and a class-pure `\witness{P}` on `$12+1$`, the end of the third rule; what closes this row is a declaration of the icosian rank $8=2\cdot4$ and of the Leech throat $13=12+1$ |
| 64 | 1515 | 1508 | — | **V3** | handover §Gaps row 40 (1505/1504) — *the items of `p14`*; closes when: declarations of the items |
| 65 | 1555 | 1548 | — | **V3** | handover §Gaps row 41 (1545/1544) — *the summary of `cor:hilo`*; closes when: a declaration of the aggregate, or the mark moves to the propositions it aggregates |
| 66 | 1593 | 1586 | — | **V3** | handover §Gaps row 42 (1583/1582) — *the list of invariants*; closes when: a declaration of the list |
| 67 | 1611 | 1604 | — | **V3** | handover §Gaps row 43 (1601/1600) — *the breakpoints summary*; closes when: a declaration of the summary |
| 68 | 1620 | 1613 | — | **V3** | handover §Gaps row 44 (1610/1609) — *the crystallographic closing $k\in\{1,2,3,4,6\}$*; closes when: a declaration of the closing |
| 69 | 1639 | 1632 | — | **V3** | handover §Gaps row 45 (1629/1628) — *the maximal abelian table by dimension*; closes when: a declaration of the table |


## 5. The three `V5` sites in full

1. **`main.tex:324` / `main_en.tex:317` — the legend.** `\paragraph{Marcas.} \leavevmode\witness{P} demostrado aquí o en \emph{Palacio celeste}~\cite{gonzalez26hcp} …` is the reader's key, not a claim: it explains what the printed `P` means. It is class-pure and carries no id by design (`WIT-001` §5: the two per-file gloss marks, one `P` and one `N`, delivered with `\leavevmode`). Keep.
2. **`main.tex:582` / `main_en.tex:575` — gap row 10 (`p7`, the monodromy of the bundle).** `EDIT-001` (2026-12-22) closed the row: the register holds `morton1967`, the work the sentence itself names as the source of the bundle, and the mark now reads `\witness{P}~in~\cite{morton1967}` beside that claim. No declaration is owed; keep.
3. **`main.tex:640` / `main_en.tex:633` — gap row 12 (`p:orbifold`, $\lvert A+D\rvert<2$).** Same ruling: the register holds `kogelnik1966`, the work the sentence already attributes the $ABCD$ stability condition to, and the mark reads `\witness{P}~in~\cite{kogelnik1966}`. Keep.

In both closed rows the citation sits in the prose **beside** the mark and the bracket stays class-pure — which is what §6.1 requires and what "a mark never carries a citation" (§6.2) means: the id slot stays empty rather than being filled with a bibliography key.

## 6. The ordered coverage plan (43 open gaps)

**Pre-pass, before any declaration.** Re-read each open row for the `EDIT-001` pattern — *a source already in `citation.csl.json` that carries the claim, so the mark can read `[P] in~\cite{…}` and the row closes without Lean*. Rows 10 and 12 closed that way; row 1 was checked by `EDIT-001` and the register holds no analysis source for $\sum_{k\ge0}\varphi^{-k}/k!=e^{1/\varphi}$, so it stays open (and the missing record is already a row for the author). The rows below are the ones still owed a **declaration** after that pre-pass.

**The five waves, in the order to take them.**

- **W1 (13 rows) — exact arithmetic and algebra over the corpus's own domains** ($\mathbb N$, $\mathbb Z$, $\mathbb Z[\varphi]$, $\mathbb Z[\sqrt5]$, $\mathbb F_5$). Every object involved is already defined in `lean/holographic_bridge.lean` and the suite already asserts the printed values numerically, so each row is *a statement about things that exist*, not new theory. Cheapest first: coprimality of consecutive Fibonacci numbers, the step-matrix conjugacy, $\lvert\det(F^p-I)\rvert$, the step algebra, the $K$ increments, the $6\sqrt3$ items, the orientation sign, the conductor/clock claims, the ranks table, $8=2\cdot4$ and $13=12+1$.
- **W2 (11 rows) — lattice and group data.** The suite already checks every printed number (`test_the_first_three_strings_carry_their_root_lattices`, `test_the_leech_lattice_is_even_unimodular_of_rank_twenty_four`, `test_the_e8_is_the_icosian_lattice_with_240_roots`, …): formalise the printed table (Gram form, determinant, root count, signature), not the geometry around it. This is the wave that closes the biggest cluster of rows (17, 22, 25, 30, 35, 36, 40).
- **W3 (8 rows) — structural geometry**: horocycles and the half-plane, the Busemann difference, the $\mathbb Z[\zeta_k]$ plane lemma, the $SO(5,1)$ throat, the icosian embedding, the compact duality, the $\mathrm{Co}_0$ finiteness step, the $H_2,\dots,H_4$ sums. These need lemma material the corpus does not carry yet; they reuse the $\mathbb Z[\varphi]$ machinery W1 builds, which is why they come after it. Row 33 additionally cites `humphreys1990` for the classification and is a candidate for the `EDIT-001` pre-pass.
- **W4 (6 rows) — limits and identities of analysis** (rows 1, 4, 7, 8, 23, 28): the defect limit $0.299064\ldots$, the direction limit, $K_k-\kappa_0-\log k!=k\log\varphi$, the series identity at $z(-1)$, $\rho=e^{-K}$, the $\pi/\varphi$ bridge. The corpus's declarations are equalities and counts over exact domains; these are outside it. **Nothing here should be attempted before the operator rules on the fallback the gap table already records** — *a declaration of the limit, or the mark stays numerical only*.
- **W5 (5 rows) — the aggregates** (rows 41–45: `cor:hilo`, `cor:invariantes`, `cor:quiebres`, `cor:ciclo`, `cor:abel`): each is a summary of propositions the manuscript already cites. The decision is not "which declaration" but "should the mark move to the propositions it aggregates" — a design question under §6.2 (the claim belongs beside the mark), and it is cheapest to take it once, together.

ORDER_| order | gap row | site (`main.tex` / `main_en.tex`) | the claim (as the gap table prints it) | wave | why here |
|--:|--:|---|---|:--:|---|
| 1 | 2 | 409 / 407 | $\lambda_n$ has norm $1$ and trace $2+4/(n-1)$ | **W1** | objects already in the Lean file; the suite asserts the printed values |
| 2 | 3 | 436 / 434 | the step matrix $\mu$ and $\mu=JFJ^{-1}$ | **W1** | objects already in the Lean file; the suite asserts the printed values |
| 3 | 5 | 478 / 476 | $\gcd(F_m,F_{m+1})$ for all $m$ | **W1** | objects already in the Lean file; the suite asserts the printed values |
| 4 | 6 | 487 / 485 | $F^s=F_sF+F_{s-1}I$ and $[J,Y]=\operatorname{diag}(1,-1)$ | **W1** | objects already in the Lean file; the suite asserts the printed values |
| 5 | 9 | 555 / 553 | $\lvert\det(F^p-I)\rvert$ for $p=1,\dots,6$ | **W1** | objects already in the Lean file; the suite asserts the printed values |
| 6 | 16 | 693 / 691 | the increments of $K$ | **W1** | objects already in the Lean file; the suite asserts the printed values |
| 7 | 19 | 800 / 798 | the $6\sqrt3$ hexagon identities (items (2)–(4); item (1) now carries its own tag) | **W1** | objects already in the Lean file; the suite asserts the printed values |
| 8 | 20 | 830 / 828 | the orientation character $\operatorname{sgn}=(-1)^{k-1}=\det F^{k-1}$ | **W1** | objects already in the Lean file; the suite asserts the printed values |
| 9 | 21 | 841 / 839 | the sign $(\det J)^{k-1}$ | **W1** | objects already in the Lean file; the suite asserts the printed values |
| 10 | 24 | 938 / 936 | the torus-knot / word claim of `p4` | **W1** | objects already in the Lean file; the suite asserts the printed values |
| 11 | 32 | 1302 / 1300 | the three fives (conductor and clock) | **W1** | objects already in the Lean file; the suite asserts the printed values |
| 12 | 34 | 1396 / 1395 | the golden cyclotomic ranks and $14$ not being a totient value | **W1** | objects already in the Lean file; the suite asserts the printed values |
| 13 | 39 | 1476 / 1475 | rules 2 and 3: $8=2\cdot4$ and $13=12+1$ (EDIT-001: **split** — rule 1 is now witnessed on its own, so this ro | **W1** | objects already in the Lean file; the suite asserts the printed values |
| 14 | 14 | 663 / 661 | the line throat is unimodular of signature $(4,2)$ | **W2** | data table the suite already checks — formalise the table, not the geometry |
| 15 | 15 | 678 / 676 | the elliptic points of the golden throat | **W2** | data table the suite already checks — formalise the table, not the geometry |
| 16 | 17 | 731 / 729 | the $A_4$ lattice, determinant $5$, $20$ roots | **W2** | data table the suite already checks — formalise the table, not the geometry |
| 17 | 22 | 846 / 844 | the $D_6$ lattice, determinant $4$, $60$ roots | **W2** | data table the suite already checks — formalise the table, not the geometry |
| 18 | 25 | 965 / 963 | $E_8$ as an even unimodular rank-$8$ lattice | **W2** | data table the suite already checks — formalise the table, not the geometry |
| 19 | 26 | 981 / 979 | the $\Phi_{20},\Phi_{15},\Phi_{30}$ modules | **W2** | data table the suite already checks — formalise the table, not the geometry |
| 20 | 27 | 991 / 989 | the Coxeter element's eigenvalue and order $30$ | **W2** | data table the suite already checks — formalise the table, not the geometry |
| 21 | 30 | 1189 / 1187 | $\mathrm{II}_{9,1}$ and the $E_8$ throat | **W2** | data table the suite already checks — formalise the table, not the geometry |
| 22 | 35 | 1409 / 1408 | the Leech lattice and its $196\,560$ vectors (EDIT-001: **split** — the number is now witnessed on its own, so | **W2** | data table the suite already checks — formalise the table, not the geometry |
| 23 | 36 | 1420 / 1419 | the Leech throat's signature $(26,2)/(13,1)$ | **W2** | data table the suite already checks — formalise the table, not the geometry |
| 24 | 40 | 1505 / 1504 | the items of `p14` | **W2** | data table the suite already checks — formalise the table, not the geometry |
| 25 | 11 | 618 / 616 | the half-plane and horocycle geometry of `p5a` | **W3** | needs lemma material the corpus does not carry yet |
| 26 | 13 | 645 / 643 | the Busemann difference between the levels $0$ and $-k$ | **W3** | needs lemma material the corpus does not carry yet |
| 27 | 18 | 744 / 742 | the monodromy and the $\mathbb Z[\zeta_k]$ plane lemma | **W3** | needs lemma material the corpus does not carry yet |
| 28 | 29 | 1171 / 1169 | the $SO(5,1)$ throat geometry | **W3** | needs lemma material the corpus does not carry yet |
| 29 | 31 | 1201 / 1199 | the icosians densely embedded in $H=\mathbb R^4$ | **W3** | needs lemma material the corpus does not carry yet |
| 30 | 33 | 1386 / 1385 | the Coxeter sums $H_2,\dots,H_4$ and the absence of $H_5$ | **W3** | needs lemma material the corpus does not carry yet |
| 31 | 37 | 1440 / 1439 | the finiteness argument for $\mathrm{Co}_0$ and the Monster | **W3** | needs lemma material the corpus does not carry yet |
| 32 | 38 | 1467 / 1466 | the compact-duality/parity lemma | **W3** | needs lemma material the corpus does not carry yet |
| 33 | 1 | 348 / 346 | the starting equation sums to the exponential series at $z(-1)$ | **W4** | limit / identity of analysis — needs the operator ruling first |
| 34 | 4 | 458 / 456 | $K_k-\kappa_0-\log k!=k\log\varphi$ | **W4** | limit / identity of analysis — needs the operator ruling first |
| 35 | 7 | 505 / 503 | the defect limit $0.299064\ldots$ | **W4** | limit / identity of analysis — needs the operator ruling first |
| 36 | 8 | 542 / 540 | the direction/angle limit | **W4** | limit / identity of analysis — needs the operator ruling first |
| 37 | 23 | 904 / 902 | $\rho=e^{-K}$ | **W4** | limit / identity of analysis — needs the operator ruling first |
| 38 | 28 | 1154 / 1152 | the $\pi$/$\varphi$ bridge identities | **W4** | limit / identity of analysis — needs the operator ruling first |
| 39 | 41 | 1545 / 1544 | the summary of `cor:hilo` | **W5** | aggregate — decide whether the mark moves to what it aggregates |
| 40 | 42 | 1583 / 1582 | the list of invariants | **W5** | aggregate — decide whether the mark moves to what it aggregates |
| 41 | 43 | 1601 / 1600 | the breakpoints summary | **W5** | aggregate — decide whether the mark moves to what it aggregates |
| 42 | 44 | 1610 / 1609 | the crystallographic closing $k\in\{1,2,3,4,6\}$ | **W5** | aggregate — decide whether the mark moves to what it aggregates |
| 43 | 45 | 1629 / 1628 | the maximal abelian table by dimension | **W5** | aggregate — decide whether the mark moves to what it aggregates |


## 7. The two tables, redesigned

The proposal covers `docs/generated/witness-inventory.md` (machine-owned census, regenerated by `pnpm run witness:inventory`) and the `## Gaps` table of `docs/handover.md` (hand-owned). Both currently answer *how many marks of which form* and *why no declaration carries the claim*; neither carries the sentence the mark annotates, so a reader cannot judge a row without opening the manuscript.

### 7.1 `docs/handover.md` `## Gaps` — columns

| now | proposed | change |
|---|---|---|
| `#` | `row` | rename (it is a row id, not a count) |
| `site (main.tex / main_en.tex)` | `site` (`main.tex:582` / `main_en.tex:575`) | keep, but print **file:line** on both sides so a line shift (the +6/+11 drift this audit measured) is visible instead of silent |
| *—* | **`claim (verbatim)`** | **new**: the sentence the mark closes, quoted from the source, one line — this is the column that makes the row judgeable |
| *—* | **`mark as printed`** | **new**: `\witness{P}` or `\witness[id1, id2]{P}` exactly as the source has it |
| *—* | **`element kind`** | **new**, one of `statement` · `lattice-data` · `table` · `limit` · `aggregate` · `gloss` — the column that lets the coverage plan (§6) be *sorted* instead of re-derived |
| *—* | **`domain`** | **new**: `exact (ℕ,ℤ,ℤ[φ],ℤ[√5],𝔽₅)` · `analysis` · `geometry` · `group` — decides whether a declaration is even in the corpus's scope |
| `the claim` | `missing declaration` | rename: the column never held the claim, it held the *reason* |
| `why no declaration carries it` | `why` | keep, shortened — it overlaps the new `domain` column |
| `closes when` | `closure condition` | rename, and keep the `EDIT-001` annotations inline |
| *—* | **`status`** | **new**: `open` · `closed` (rows 10, 12) · `split` (rows 35, 39) — the current table encodes status inside prose, which is why a reader has to parse a paragraph to know a row is done |
| *—* | **`verdict`** | **new**: `V1`–`V5` from §4 of this report, so the table and the audit cannot drift apart |

Result: 9 columns → 11, with the four that matter to a planner (`claim (verbatim)`, `element kind`, `domain`, `status`) added and two renames that stop the columns from lying about their content.

### 7.2 `docs/generated/witness-inventory.md` — columns

It is a *form census* today (a count table: own-line/inline × `P`/`N`, plus macro tallies). The redesign keeps that table as the summary and adds a per-site table below it, generated from the same pass:

| proposed column | source | why |
|---|---|---|
| `site` (`main.tex:455` / `main_en.tex:448`) | the census pass | one row per mark, both files — the unit a reviewer works in |
| `class` + `ids as printed` | the bracket | already known, currently only counted |
| **`claim (verbatim)`** | the sentence the mark closes | the column the current file cannot have and the reason rows get re-read by hand |
| **`element kind`** | parse of the enclosing environment + the sentence | `proposition`/`lemma`/`corollary`/`item`/`gloss`, i.e. what the mark is attached to |
| **`covered by`** | id → `file:line` of the declaration, or `—` | makes `V1` vs `V3` a machine column instead of a hand audit |
| **`verdict`** | `V1`–`V5` | the same five labels in both tables |
| `gate` | the test/declaration that re-checks it (`\testref` for `N`, the declaration for `P`) | closes the loop between the mark and the suite |

The form-taxonomy count table (own-line/inline × class) stays as it is — it is what `inventory:check` diffs against, and this wave changes no macro and no mark, so its numbers must not move.

## 8. Gates

| # | gate | what it checked | exit |
|--:|---|---|---:|
| 1 | `p-audit/census` | re-derives the `P` census from both manuscripts (comment lines excluded) → 69 + 69, 23 with ids, 46 class-pure, ES/EN bracket sequence identical; cross-checks `docs/generated/witness-inventory.md` (46 `\witness[ids]{P}` + 92 bare = 138) against §2 of this report | 0 |
| 2 | `p-audit/verdict-table` | the §4 table has exactly 69 rows, one per measured site, in source order; every `ids` cell byte-matches the bracket in `main.tex`; the tally is V1 23 / V3 43 / V5 3; the §3 counts table prints the same numbers; the coverage plan has 43 rows; each table appears exactly once — this gate caught the first draft of the report, which had the verdict table twice and no coverage table | 0 |
| 3 | `p-audit/ids` | all 51 bracketed ids split on `, ` and resolved against the 112 `theorem`/`def`/`abbrev` headers of `lean/holographic_bridge.lean`; the 2 names that live elsewhere (`epsilon0_from_projection`, `PaperS2.M_PCF_eq_pi_div_eps0`) are evidenced by `NAME-001` §5 at `03-crystalline-worldsheet/lean/CW6_complete_v2.lean:1638` | 0 |
| 4 | `p-audit/scope` | `git add <this file>` then `git diff --cached --name-only` → exactly one path, this report; no manuscript, script, generated table or sibling repository written by this wave | 0 |

Checks 1–3 are the logic of `p_audit_gates.py` (this wave's scratch), executed in this wave's session; check 4 is the git staging output above. The commit carries this file alone (one path, `docs/reports/` only): this report on `main`, nothing pushed, no tag.

## 9. Open rows

1. **The brief's 170 vs the measured 138.** No quantity in the tree equals 170 (measured: 138 `P`, 234 `\witness` tokens, 232 real `P`+`N` marks). The audit is keyed to the measured sites; the number in the brief needs a correction at source.
2. **The `V4`/`V2` = 0 outcome.** Recorded with the evidence of §3 — no `P` sits on a purely numerical sentence and none sits outside a claim. If the operator's rubric meant something narrower by `V2`/`V4`, the labels in §1 are where to change it; the site table does not move.
3. **W4 needs a ruling before any work**: rows 1, 4, 7, 8, 23, 28 (limits and analysis), on the fallback the gap table already prints — *a declaration, or the mark stays numerical only*.
4. **W5 needs a design decision**: rows 41–45 — declare the aggregate, or move the mark to the propositions it aggregates.
5. **Row 1's missing record** (the analysis source for the series identity) is already a row for the author from `EDIT-001`; this wave adds no citation and invents no record.
6. **No index row for this report.** `docs/reports/README.md` is owned by the parallel index wave; `PAUD-001` is written here and left for that wave to index.
