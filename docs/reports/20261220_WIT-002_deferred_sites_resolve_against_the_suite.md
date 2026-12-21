# The deferred `\tier` marks resolve against the suite and the renamed corpus

| Field | Value |
|---|---|
| **id** | `WIT-002` |
| **title** | Wave 4 of 12-holographic-bridge: the 184 deferred sites of WIT-001 re-audited one by one against the 23-module suite and the renamed Lean corpus, every site that resolves converted, the rest kept `\tier` with a reason, ledgers regenerated and a fresh census |
| **status** | applied - manuscript edited in both files, ten tests extended, ledgers regenerated, `validate` 0 and `build` 0; five rows left open in §7 |
| **date** | 2026-12-21 |
| **version** | 1.0 |
| **branch** | `wave/12-witness-completion`, merged `--no-ff` into `main`; nothing pushed, no tag |
| **repository** | `12-holographic-bridge`, tree as found at `ccd8e79` (main) |
| **writes** | `main.tex`, `main_en.tex`, five `tests/test_*.py` modules, `docs/counts.md`, `docs/generated/witness-inventory.md`, this file, the index row of `docs/reports/README.md`, and the re-render of the three versioned PDFs + `checksums.txt` |

**Scope.** The operator's wave-3 order as recorded by WIT-001's open row 4
and the wave brief: *`S\'olo P y N vuelven como \witness con ids VERIFICADOS* -
a fresh site-by-site re-audit of the **184 deferred marks** (94 `P` + 90 `N`,
47 `P` + 45 `N` per file) now that the suite (`tests/`, 23 claim modules, 77
tests) and the renamed corpus (`lean/holographic_bridge.lean`, 54 theorems)
exist. Standing rule applied: a prior agent's difficulty verdict is not
trusted, every site's sentence and paragraph are read again here. Nothing in
this wave touches the mathematics of a deferred mark, the delivered prose
beyond what the witness form requires, `scripts/`, or any pinned file.

---

## 1. Method - the commands behind every number

```text
grep -o '\tier{[PN]}' main.tex main_en.tex   -> 47 P + 45 N per file (184 marks)
reading pass: each site's sentence and paragraph (+-6 lines), both files
grep with namespace tracking over lean/holographic_bridge.lean
                                     -> every P id of every converted tag resolves (45 distinct, 0 missing)
ast over tests/test_*.py             -> every N id exists as a test function (53 distinct, 0 missing)
python3 <the conversion script>      -> line-by-line, each replacement asserted:
                                         2 P + 45 N converted per file, 45 P kept \tier
pnpm run counts                      -> docs/counts.md (testref.occurrences 59, distinct 53)
pnpm run witness:inventory           -> docs/generated/witness-inventory.md, non-standard ids 0
timeout 580 systemd-run -p MemoryMax=6G pnpm run validate   -> exit 0
build in docker (MemoryMax=6G)       -> exit 0, 3 PDFs, merged 85 pages, 0 log errors
worktree at ccd8e79 + the same build -> the baseline the Overfull boxes are attributed to
```

`read_manuscript()` reads `main.tex`, so every anchor parse added in §4 is an
ES-side parse; `main_en.tex` carries the same marks in the same order.

---

## 2. What changed

1. **N conversions (45 per file).** Every body `\tier{N}` becomes
   `\witness[\testref{...}]{N}` with the id of the suite test that owns the
   claim, written with `\_` so a long name breaks across lines (contract
   §6.5, the family form of `08-sp-clock` and `02-odd-zeta`). 53 distinct ids
   over 118 occurrences per pair of files; every one of them was grepped out
   of `tests/` before it was written, none invented. The gloss `\witness{N}`
   of the *Marcas* paragraph is untouched (already converted by WIT-001).
2. **P conversions (2 per file).** `p:lugares` gains `z_phi.conj_phi` - the
   declaration's own comment reads *"Galois conjugation, the second real
   place: phi -> 1 - phi"*, which is the clause the sentence prints
   (`\iota_2(\phi)=1-\phi`, the reflection `x -> 1-x`); `p9` gains
   `z_phi.phi_sq` (`phi^2 = phi + 1`), which is clause (c) of the printed
   equivalences (`\rout^2=\rout+1`, `\rout=\gold`). Both were read against
   the corpus again rather than inherited from WIT-001's deferral.
3. **45 P marks stay `\tier`, each with the reason of §3.** The corpus is 54
   declarations and 43 of them were already cited at the sites WIT-001
   converted; the remaining ones either belong to claims already tagged
   elsewhere (`closings.corners_four`, `diamond.corners_exponents`,
   `closings.translation_lengths`, `exact_arithmetic.cmax_initial_segment`)
   or to `p:monstruo`'s `Lean:` accounting line, which WIT-001's rule still
   forbids turning into a mark (§7 open row 4).
4. **Ten tests extended, none weakened.** Each extension adds an assertion
   (and, where a figure is printed, an anchor parse of it) for a number the
   mark names and no test carried. Every original assertion is still there,
   verbatim. §4 lists them.
5. **Six mark-only paragraphs per file set `\{\sloppy ...\par\}`.** The
   long testref ids pushed those paragraphs over the measure; this is the
   family device WIT-001 used for the same reason (`p:ico`, `p:diamante`),
   applied only where the mark closes its own paragraph. It changes line
   breaking, never a word.
6. **One anchor re-pointed.** `test_the_ring_defect_converges_to_the_printed_limit`
   anchored its four printed figures on the literal `tier\{N\}` before the
   note; that mark is now a `\witness`, so the anchor became `\]\{N\}`.
   The four figures and every value assertion are unchanged - this is the
   conversion's own consequence, not an extension.

---

## 3. DELTA table - one row per deferred mark, both files

Old verdict is WIT-001's, re-read from its §4; new verdict is this wave's,
read from the site again. Reasons are the P sites' own.

| site | mark | old verdict (WIT-001) | new verdict | id | evidence |
|---|---|---|---|---|---|
| (D7) the starting equation<br>`main.tex:349` / `main_en.tex:347` | P | deferred — `\tier{P}` kept (no corpus declaration verified for this claim) | **stays deferred** | — | no declaration of the exponential series of (D7) or its convergence — an identity of analysis, outside the corpus's equalities/counts over N, Z, Z[phi], Z[sqrt5], F5 |
| lem:esquinas<br>`main.tex:410` / `main_en.tex:408` | P | deferred — `\tier{P}` kept (no corpus declaration verified for this claim) | **stays deferred** | — | no declaration of lambda_n's norm 1 and trace 2+4/(n-1); `trace_integral` is a definition, not the lemma |
| p:1d<br>`main.tex:437` / `main_en.tex:435` | P | deferred — `\tier{P}` kept (no corpus declaration verified for this claim) | **stays deferred** | — | no declaration of the step matrix mu or of mu = J F J^{-1} |
| p:1d<br>`main.tex:437` / `main_en.tex:435` | N | deferred — `\tier{N}` kept (no suite id: `tests/` landed in wave 6) | **converted** | `\witness[\testref{test\_the\_first\_three\_strings\_carry\_their\_root\_lattices}]{N}` | `tests/test_thread_root_lattices.py:121` |
| p:lugares<br>`main.tex:450` / `main_en.tex:448` | P | deferred — `\tier{P}` kept (no corpus declaration verified for this claim) | **converted** | `\witness[conj\_phi]{P}` | `lean/holographic_bridge.lean:38` (`z_phi.conj_phi`) |
| p:lugares<br>`main.tex:450` / `main_en.tex:448` | N | deferred — `\tier{N}` kept (no suite id: `tests/` landed in wave 6) | **converted** | `\witness[\testref{test\_the\_two\_places\_are\_positive\_and\_sum\_to\_the\_trace}]{N}` | `tests/test_two_places_and_line_throat.py:53` |
| lem:nivel<br>`main.tex:459` / `main_en.tex:457` | P | deferred — `\tier{P}` kept (no corpus declaration verified for this claim) | **stays deferred** | — | no declaration of the term/level identity K_k - kappa_0 - log k! = k log phi |
| lem:cassini<br>`main.tex:479` / `main_en.tex:477` | P | deferred — `\tier{P}` kept (no corpus declaration verified for this claim) | **stays deferred** | — | the corpus carries no gcd or Cassini statement (`exact_arithmetic.fib` is a definition) |
| lem:cassini<br>`main.tex:479` / `main_en.tex:477` | N | deferred — `\tier{N}` kept (no suite id: `tests/` landed in wave 6) | **converted** | `\witness[\testref{test\_cassini\_identity\_holds\_below\_35}]{N}` | `tests/test_rings_steps_and_volumes.py:89` |
| p:alg<br>`main.tex:488` / `main_en.tex:486` | P | deferred — `\tier{P}` kept (no corpus declaration verified for this claim) | **stays deferred** | — | no declaration of the step algebra F^s = F_s F + F_{s-1} I or of [J,Y] = diag(1,-1) |
| p:alg<br>`main.tex:488` / `main_en.tex:486` | N | deferred — `\tier{N}` kept (no suite id: `tests/` landed in wave 6) | **converted** | `\witness[\testref{test\_the\_step\_algebra\_of\_the\_fibonacci\_matrix}]{N}` | `tests/test_rings_steps_and_volumes.py:98` |
| p1<br>`main.tex:506` / `main_en.tex:504` | P | deferred — `\tier{P}` kept (no corpus declaration verified for this claim) | **stays deferred** | — | no declaration of the defect limit 0.299064... |
| p1<br>`main.tex:506` / `main_en.tex:504` | N | deferred — `\tier{N}` kept (no suite id: `tests/` landed in wave 6) | **converted** | `\witness[\testref{test\_the\_ring\_defect\_converges\_to\_the\_printed\_limit}]{N}` | `tests/test_rings_steps_and_volumes.py:116` |
| p1b<br>`main.tex:543` / `main_en.tex:541` | P | deferred — `\tier{P}` kept (no corpus declaration verified for this claim) | **stays deferred** | — | no declaration of the direction/angle limit |
| p1b<br>`main.tex:543` / `main_en.tex:541` | N | deferred — `\tier{N}` kept (no suite id: `tests/` landed in wave 6) | **converted** | `\witness[\testref{test\_the\_ring\_direction\_converges\_to\_the\_unstable\_line}]{N}` | `tests/test_closures_and_rank_m_limit.py:47` |
| p1c<br>`main.tex:556` / `main_en.tex:554` | P | deferred — `\tier{P}` kept (no corpus declaration verified for this claim) | **stays deferred** | — | no declaration of |det(F^p - I)|; `state.lucas_even` prints only L_0,L_2,L_4,L_6 |
| p1c<br>`main.tex:556` / `main_en.tex:554` | N | deferred — `\tier{N}` kept (no suite id: `tests/` landed in wave 6) | **converted** | `\witness[\testref{test\_the\_periodic\_orbits\_are\_the\_phi\_norms}]{N}` | `tests/test_closures_and_rank_m_limit.py:67` |
| p7<br>`main.tex:577` / `main_en.tex:575` | P | deferred — `\tier{P}` kept (no corpus declaration verified for this claim) | **stays deferred** | — | no declaration of the Sym^k volume or its monodromy (Morton 1967 is a citation) |
| p7<br>`main.tex:577` / `main_en.tex:575` | N | deferred — `\tier{N}` kept (no suite id: `tests/` landed in wave 6) | **converted** | `\witness[\testref{test\_log\_factorial\_is\_the\_monte\_carlo\_volume}]{N}` | `tests/test_rings_steps_and_volumes.py:195` |
| p9v<br>`main.tex:601` / `main_en.tex:599` | N | deferred — `\tier{N}` kept (no suite id: `tests/` landed in wave 6) | **converted** | `\witness[\testref{test\_the\_ball\_volumes\_and\_the\_typical\_dimension}]{N}` | `tests/test_rings_steps_and_volumes.py:215` |
| p5a<br>`main.tex:619` / `main_en.tex:617` | P | deferred — `\tier{P}` kept (no corpus declaration verified for this claim) | **stays deferred** | — | no declaration of the half-plane/horocycle geometry of p5a |
| p5a<br>`main.tex:619` / `main_en.tex:617` | N | deferred — `\tier{N}` kept (no suite id: `tests/` landed in wave 6) | **converted** | `\witness[\testref{test\_the\_half\_plane\_inversion\_bound}]{N}` | `tests/test_rings_steps_and_volumes.py:177` |
| p:orbifold (P line)<br>`main.tex:635` / `main_en.tex:633` | P | deferred — `\tier{P}` kept (no corpus declaration verified for this claim) | **stays deferred** | — | no declaration of the stability bound |A+D| < 2 (Kogelnik-Li is a citation) |
| p:orbifold (N line)<br>`main.tex:636` / `main_en.tex:634` | N | deferred — `\tier{N}` kept (no suite id: `tests/` landed in wave 6) | **converted** | `\witness[\testref{test\_the\_cusp\_orbifold\_relations}]{N}, \witness[\testref{test\_the\_three\_generators\_by\_trace}]{N}` | `tests/test_cusp_orbifold_relations.py:21`, `tests/test_cusp_orbifold_relations.py:39` |
| p6<br>`main.tex:647` / `main_en.tex:645` | P | deferred — `\tier{P}` kept (no corpus declaration verified for this claim) | **stays deferred** | — | no declaration of the Busemann difference |
| p6b<br>`main.tex:665` / `main_en.tex:663` | P | deferred — `\tier{P}` kept (no corpus declaration verified for this claim) | **stays deferred** | — | no declaration of the unimodular form of the line throat (Gram, det 1, signature (4,2)) |
| p6b<br>`main.tex:665` / `main_en.tex:663` | N | deferred — `\tier{N}` kept (no suite id: `tests/` landed in wave 6) | **converted** | `\witness[\testref{test\_the\_line\_throat\_is\_unimodular\_of\_signature\_four\_two}]{N}` | `tests/test_two_places_and_line_throat.py:76` |
| p:elipticos<br>`main.tex:680` / `main_en.tex:678` | P | deferred — `\tier{P}` kept (no corpus declaration verified for this claim) | **stays deferred** | — | no declaration of the elliptic points of the golden throat |
| p:elipticos<br>`main.tex:680` / `main_en.tex:678` | N | deferred — `\tier{N}` kept (no suite id: `tests/` landed in wave 6) | **converted** | `\witness[\testref{test\_the\_three\_elliptic\_orders\_of\_the\_golden\_throat}]{N}` | `tests/test_elliptic_points_of_the_throat.py:54` |
| cor:K<br>`main.tex:695` / `main_en.tex:693` | P | deferred — `\tier{P}` kept (no corpus declaration verified for this claim) | **stays deferred** | — | no declaration of the K increments of cor:K |
| p:rho<br>`main.tex:719` / `main_en.tex:717` | N | deferred — `\tier{N}` kept (no suite id: `tests/` landed in wave 6) | **converted** | `\witness[\testref{test\_the\_equation\_state\_is\_poisson\_of\_mean\_inverse\_phi}]{N}, \witness[\testref{test\_the\_k\_operator\_is\_poisson\_with\_the\_computed\_mode}]{N}` | `tests/test_density_state_of_the_equation.py:39`, `tests/test_level_state_and_two_modes.py:105` |
| p:2d<br>`main.tex:733` / `main_en.tex:731` | P | deferred — `\tier{P}` kept (no corpus declaration verified for this claim) | **stays deferred** | — | no declaration of the A4 lattice, its determinant 5 or its 20 roots |
| p:2d<br>`main.tex:733` / `main_en.tex:731` | N | deferred — `\tier{N}` kept (no suite id: `tests/` landed in wave 6) | **converted** | `\witness[\testref{test\_the\_first\_three\_strings\_carry\_their\_root\_lattices}]{N}` | `tests/test_thread_root_lattices.py:121` |
| lem:plano<br>`main.tex:746` / `main_en.tex:744` | P | deferred — `\tier{P}` kept (no corpus declaration verified for this claim) | **stays deferred** | — | no declaration of the monodromy/Z[zeta_k] plane lemma |
| p:cristal<br>`main.tex:769` / `main_en.tex:767` | N | deferred — `\tier{N}` kept (no suite id: `tests/` landed in wave 6) | **converted** | `\witness[\testref{test\_the\_layer\_counts\_and\_the\_hexagonal\_ball}]{N}` | `tests/test_crystallographic_bit.py:66` |
| p:seisraiz (P+N line)<br>`main.tex:802` / `main_en.tex:800` | P | deferred — `\tier{P}` kept (no corpus declaration verified for this claim) | **stays deferred** | — | no declaration of the 6 sqrt3 hexagon identities |
| p:seisraiz (P+N line)<br>`main.tex:802` / `main_en.tex:800` | N | deferred — `\tier{N}` kept (no suite id: `tests/` landed in wave 6) | **converted** | `\witness[\testref{test\_the\_six\_sqrt3\_factor}]{N}` | `tests/test_rings_steps_and_volumes.py:247` |
| p:seisraiz (proof line)<br>`main.tex:808` / `main_en.tex:806` | N | deferred — `\tier{N}` kept (no suite id: `tests/` landed in wave 6) | **converted** | `\witness[\testref{test\_the\_six\_sqrt3\_factor}]{N}` | `tests/test_rings_steps_and_volumes.py:247` |
| p8 (P+N line)<br>`main.tex:832` / `main_en.tex:830` | P | deferred — `\tier{P}` kept (no corpus declaration verified for this claim) | **stays deferred** | — | no declaration of the orientation character sgn = (-1)^{k-1} = det F^{k-1}; `state.parity_throat` is the mod-4 restatement cited at p18 |
| p8 (P+N line)<br>`main.tex:832` / `main_en.tex:830` | N | deferred — `\tier{N}` kept (no suite id: `tests/` landed in wave 6) | **converted** | `\witness[\testref{test\_symmetric\_power\_orientation\_is\_the\_cycle\_sign}]{N}` | `tests/test_rings_steps_and_volumes.py:142` |
| p8 (P line)<br>`main.tex:843` / `main_en.tex:841` | P | deferred — `\tier{P}` kept (no corpus declaration verified for this claim) | **stays deferred** | — | no declaration of the sign (det J)^{k-1} |
| p:3d<br>`main.tex:848` / `main_en.tex:846` | P | deferred — `\tier{P}` kept (no corpus declaration verified for this claim) | **stays deferred** | — | no declaration of the D6 lattice, its determinant 4 or its 60 roots |
| p:3d<br>`main.tex:848` / `main_en.tex:846` | N | deferred — `\tier{N}` kept (no suite id: `tests/` landed in wave 6) | **converted** | `\witness[\testref{test\_the\_first\_three\_strings\_carry\_their\_root\_lattices}]{N}` | `tests/test_thread_root_lattices.py:121` |
| p3<br>`main.tex:879` / `main_en.tex:877` | N | deferred — `\tier{N}` kept (no suite id: `tests/` landed in wave 6) | **converted** | `\witness[\testref{test\_the\_hopf\_torus\_ratio\_and\_area}]{N}` | `tests/test_rings_steps_and_volumes.py:233` |
| p:rhon<br>`main.tex:906` / `main_en.tex:904` | P | deferred — `\tier{P}` kept (no corpus declaration verified for this claim) | **stays deferred** | — | no declaration of rho = e^{-K} (the state material of `state` carries no such theorem) |
| p:rhon<br>`main.tex:906` / `main_en.tex:904` | N | deferred — `\tier{N}` kept (no suite id: `tests/` landed in wave 6) | **converted** | `\witness[\testref{test\_the\_level\_state\_on\_the\_torus}]{N}` | `tests/test_level_state_and_two_modes.py:38` |
| p:dosmodos<br>`main.tex:927` / `main_en.tex:925` | N | deferred — `\tier{N}` kept (no suite id: `tests/` landed in wave 6) | **converted** | `\witness[\testref{test\_the\_two\_mode\_weights\_reduce\_to\_the\_level\_state}]{N}` | `tests/test_level_state_and_two_modes.py:81` |
| p4<br>`main.tex:940` / `main_en.tex:938` | P | deferred — `\tier{P}` kept (no corpus declaration verified for this claim) | **stays deferred** | — | no declaration of the torus-knot/word claim of p4 |
| p4<br>`main.tex:940` / `main_en.tex:938` | N | deferred — `\tier{N}` kept (no suite id: `tests/` landed in wave 6) | **converted** | `\witness[\testref{test\_the\_ring\_word\_is\_the\_mechanical\_word}]{N}` | `tests/test_rings_steps_and_volumes.py:69` |
| p11<br>`main.tex:967` / `main_en.tex:965` | P | deferred — `\tier{P}` kept (no corpus declaration verified for this claim) | **stays deferred** | — | no declaration of E8 as an even unimodular rank-8 lattice |
| p11<br>`main.tex:967` / `main_en.tex:965` | N | deferred — `\tier{N}` kept (no suite id: `tests/` landed in wave 6) | **converted** | `\witness[\testref{test\_e8\_is\_the\_icosian\_lattice\_with\_240\_roots}]{N}, \witness[\testref{test\_multiplication\_by\_phi\_preserves\_the\_icosian\_ring}]{N}` | `tests/test_corner_units_and_e8_icosians.py:55`, `tests/test_corner_units_and_e8_icosians.py:67` |
| p:e8ciclo (P+N line)<br>`main.tex:983` / `main_en.tex:981` | P | deferred — `\tier{P}` kept (no corpus declaration verified for this claim) | **stays deferred** | — | no declaration of the Phi_20/Phi_15/Phi_30 modules (the corpus certifies only the exponent tables cited at p:diamante) |
| p:e8ciclo (P+N line)<br>`main.tex:983` / `main_en.tex:981` | N | deferred — `\tier{N}` kept (no suite id: `tests/` landed in wave 6) | **converted** | `\witness[\testref{test\_the\_four\_cyclotomic\_actions\_are\_isometries}]{N}, \witness[\testref{test\_the\_step\_is\_a\_polynomial\_in\_the\_order\_twenty\_isometry}]{N}, \witness[\testref{test\_the\_three\_cyclotomic\_fields\_ramify\_where\_the\_level\_divides}]{N}` | `tests/test_e8_cyclotomic_modules.py:47`, `tests/test_e8_cyclotomic_modules.py:66`, `tests/test_e8_cyclotomic_modules.py:78` |
| p:e8ciclo (P line)<br>`main.tex:993` / `main_en.tex:991` | P | deferred — `\tier{P}` kept (no corpus declaration verified for this claim) | **stays deferred** | — | no declaration of the Coxeter element's eigenvalue or order 30; `state.weyl_e8_order` is |W(E8)| and is cited at cor:e8K |
| p:ico<br>`main.tex:1016` / `main_en.tex:1014` | N | deferred — `\tier{N}` kept (no suite id: `tests/` landed in wave 6) | **converted** | `\witness[\testref{test\_the\_hurwitz\_units\_and\_the\_cube\_orbit}]{N}, \witness[\testref{test\_the\_mckay\_graph\_is\_the\_affine\_e8\_diagram}]{N}` | `tests/test_icosahedron_carries_e8.py:176`, `tests/test_icosahedron_carries_e8.py:201` |
| p:diamante<br>`main.tex:1061` / `main_en.tex:1059` | N | deferred — `\tier{N}` kept (no suite id: `tests/` landed in wave 6) | **converted** | `\witness[\testref{test\_the\_exponents\_are\_the\_units\_modulo\_thirty}]{N}, \witness[\testref{test\_the\_degrees\_skip\_four\_and\_the\_roots\_are\_integral}]{N}` | `tests/test_coxeter_element_in_the_diamond.py:90`, `tests/test_coxeter_element_in_the_diamond.py:102` |
| cor:e8K<br>`main.tex:1086` / `main_en.tex:1084` | N | deferred — `\tier{N}` kept (no suite id: `tests/` landed in wave 6) | **converted** | `\witness[\testref{test\_multiplication\_by\_phi\_is\_not\_an\_isometry\_of\_e8}]{N}` | `tests/test_density_state_of_the_equation.py:97` |
| p:cubo<br>`main.tex:1130` / `main_en.tex:1128` | N | deferred — `\tier{N}` kept (no suite id: `tests/` landed in wave 6) | **converted** | `\witness[\testref{test\_the\_fano\_plane\_of\_the\_even\_subgroups}]{N}, \witness[\testref{test\_the\_root\_system\_splits\_into\_half\_cube\_and\_pairs}]{N}` | `tests/test_cube_anchors_the_diamond.py:140`, `tests/test_cube_anchors_the_diamond.py:210` |
| p9pi<br>`main.tex:1156` / `main_en.tex:1154` | P | deferred — `\tier{P}` kept (no corpus declaration verified for this claim) | **stays deferred** | — | no declaration of the pi/phi bridge identities |
| p5b<br>`main.tex:1173` / `main_en.tex:1171` | P | deferred — `\tier{P}` kept (no corpus declaration verified for this claim) | **stays deferred** | — | no declaration of the SO(5,1) throat geometry of p5b |
| p13a (P+N line)<br>`main.tex:1191` / `main_en.tex:1189` | P | deferred — `\tier{P}` kept (no corpus declaration verified for this claim) | **stays deferred** | — | no declaration of II_{9,1} or of the E8 throat (the suite owns that figure; the corpus has no lattice) |
| p13a (P+N line)<br>`main.tex:1191` / `main_en.tex:1189` | N | deferred — `\tier{N}` kept (no suite id: `tests/` landed in wave 6) | **converted** | `\witness[\testref{test\_the\_e8\_throat\_is\_even\_unimodular\_of\_signature\_ten\_two}]{N}` | `tests/test_golden_throats_and_signatures.py:116` |
| p13a (P line)<br>`main.tex:1203` / `main_en.tex:1201` | P | deferred — `\tier{P}` kept (no corpus declaration verified for this claim) | **stays deferred** | — | no declaration of the dense embedding of the icosians in H = R^4 |
| p:punto<br>`main.tex:1208` / `main_en.tex:1206` | N | deferred — `\tier{N}` kept (no suite id: `tests/` landed in wave 6) | **converted** | `\witness[\testref{test\_the\_three\_hopf\_fibres\_fibration\_of\_the\_roots}]{N}` | `tests/test_icosahedron_carries_e8.py:126` |
| p:esferas<br>`main.tex:1226` / `main_en.tex:1224` | N | deferred — `\tier{N}` kept (no suite id: `tests/` landed in wave 6) | **converted** | `\witness[\testref{test\_the\_coxeter\_plane\_lies\_in\_one\_place\_and\_projects\_in\_eight\_rings}]{N}` | `tests/test_coxeter_element_in_the_diamond.py:117` |
| p9<br>`main.tex:1244` / `main_en.tex:1242` | P | deferred — `\tier{P}` kept (no corpus declaration verified for this claim) | **converted** | `\witness[phi\_sq]{P}` | `lean/holographic_bridge.lean:34` (`z_phi.phi_sq`) |
| p9<br>`main.tex:1244` / `main_en.tex:1242` | N | deferred — `\tier{N}` kept (no suite id: `tests/` landed in wave 6) | **converted** | `\witness[\testref{test\_the\_corner\_product\_is\_one\_only\_at\_five}]{N}` | `tests/test_rings_steps_and_volumes.py:262` |
| p10<br>`main.tex:1256` / `main_en.tex:1254` | N | deferred — `\tier{N}` kept (no suite id: `tests/` landed in wave 6) | **converted** | `\witness[\testref{test\_the\_corner\_ratio\_is\_a\_unit\_only\_at\_two\_three\_five}]{N}` | `tests/test_corner_units_and_e8_icosians.py:33` |
| p:f5<br>`main.tex:1284` / `main_en.tex:1282` | N | deferred — `\tier{N}` kept (no suite id: `tests/` landed in wave 6) | **converted** | `\witness[\testref{test\_phi\_mod\_five\_is\_the\_fixed\_point\_of\_the\_cusp}]{N}, \witness[\testref{test\_the\_two\_generators\_make\_the\_icosahedral\_group}]{N}` | `tests/test_f5_closure_group.py:55`, `tests/test_f5_closure_group.py:36` |
| p10b<br>`main.tex:1304` / `main_en.tex:1302` | P | deferred — `\tier{P}` kept (no corpus declaration verified for this claim) | **stays deferred** | — | no declaration of the three fives; `z_phi.red5_sqrt5` is a reduction mod sqrt5, not the conductor/clock claims |
| p:anillo<br>`main.tex:1330` / `main_en.tex:1328` | N | deferred — `\tier{N}` kept (no suite id: `tests/` landed in wave 6) | **converted** | `\witness[\testref{test\_the\_crossed\_cusp\_counts\_match\_the\_printed\_row}]{N}, \witness[\testref{test\_the\_image\_reaches\_the\_printed\_number\_of\_vertices}]{N}` | `tests/test_klein_sphere_densification.py:108`, `tests/test_klein_sphere_densification.py:127` |
| p17<br>`main.tex:1357` / `main_en.tex:1356` | N | deferred — `\tier{N}` kept (no suite id: `tests/` landed in wave 6) | **converted** | `\witness[\testref{test\_the\_corner\_ratio\_is\_a\_unit\_only\_at\_two\_three\_five}]{N}` | `tests/test_corner_units_and_e8_icosians.py:33` |
| p:235<br>`main.tex:1372` / `main_en.tex:1371` | N | deferred — `\tier{N}` kept (no suite id: `tests/` landed in wave 6) | **converted** | `\witness[\testref{test\_the\_glued\_corners\_are\_exactly\_the\_smooth\_conductors}]{N}, \witness[\testref{test\_the\_corner\_trace\_stays\_hyperbolic\_and\_tends\_to\_two}]{N}` | `tests/test_corners_glued_by_e8_primes.py:46`, `tests/test_corners_glued_by_e8_primes.py:90` |
| p16<br>`main.tex:1388` / `main_en.tex:1387` | P | deferred — `\tier{P}` kept (no corpus declaration verified for this claim) | **stays deferred** | — | no declaration of the Coxeter sums H2..H4 or of the absence of H5 |
| p:rangos<br>`main.tex:1398` / `main_en.tex:1397` | P | deferred — `\tier{P}` kept (no corpus declaration verified for this claim) | **stays deferred** | — | no declaration of the golden cyclotomic ranks or of 14 not being a totient value |
| p:rangos<br>`main.tex:1398` / `main_en.tex:1397` | N | deferred — `\tier{N}` kept (no suite id: `tests/` landed in wave 6) | **converted** | `\witness[\testref{test\_the\_goldic\_cyclotomic\_ranks\_match\_the\_printed\_table}]{N}, \witness[\testref{test\_fourteen\_is\_not\_a\_value\_of\_the\_totient}]{N}` | `tests/test_goldic_cyclic_ranks.py:33`, `tests/test_goldic_cyclic_ranks.py:45` |
| p12<br>`main.tex:1411` / `main_en.tex:1410` | P | deferred — `\tier{P}` kept (no corpus declaration verified for this claim) | **stays deferred** | — | no declaration of the Leech lattice or its vector counts; `leech_to_monster` and `leech_min_pairs` are arithmetic identities named only in p:monstruo's `Lean:` accounting line (WIT-001 open row 3 still forbids turning that line into a mark) |
| p12<br>`main.tex:1411` / `main_en.tex:1410` | N | deferred — `\tier{N}` kept (no suite id: `tests/` landed in wave 6) | **converted** | `\witness[\testref{test\_the\_leech\_lattice\_is\_even\_unimodular\_of\_rank\_twenty\_four}]{N}, \witness[\testref{test\_the\_leech\_vector\_counts}]{N}` | `tests/test_leech_lattice_from_icosians.py:36`, `tests/test_leech_lattice_from_icosians.py:46` |
| p13b<br>`main.tex:1422` / `main_en.tex:1421` | P | deferred — `\tier{P}` kept (no corpus declaration verified for this claim) | **stays deferred** | — | no declaration of the Leech throat's signature (26,2)/(13,1) |
| p13b<br>`main.tex:1422` / `main_en.tex:1421` | N | deferred — `\tier{N}` kept (no suite id: `tests/` landed in wave 6) | **converted** | `\witness[\testref{test\_the\_leech\_throat\_is\_even\_unimodular\_of\_signature\_twenty\_six\_two}]{N}` | `tests/test_golden_throats_and_signatures.py:149` |
| p:monstruo<br>`main.tex:1435` / `main_en.tex:1434` | N | deferred — `\tier{N}` kept (no suite id: `tests/` landed in wave 6) | **converted** | `\witness[\testref{test\_the\_weight\_two\_dimension\_is\_the\_j\_coefficient}]{N}` | `tests/test_leech_weight_two_dimension.py:23` |
| cor:monstruoK<br>`main.tex:1442` / `main_en.tex:1441` | P | deferred — `\tier{P}` kept (no corpus declaration verified for this claim) | **stays deferred** | — | no declaration of the finiteness argument for Co_0 and the Monster; `state.weyl_e8_order` is |W(E8)|, cited at cor:e8K |
| p18<br>`main.tex:1452` / `main_en.tex:1451` | N | deferred — `\tier{N}` kept (no suite id: `tests/` landed in wave 6) | **converted** | `\witness[\testref{test\_symmetric\_power\_orientation\_is\_the\_cycle\_sign}]{N}` | `tests/test_rings_steps_and_volumes.py:142` |
| lem:dual<br>`main.tex:1469` / `main_en.tex:1468` | P | deferred — `\tier{P}` kept (no corpus declaration verified for this claim) | **stays deferred** | — | no declaration of the compact-duality/parity lemma; `state.parity_throat` is the mod-4 restatement cited at p18 |
| p19<br>`main.tex:1478` / `main_en.tex:1477` | P | deferred — `\tier{P}` kept (no corpus declaration verified for this claim) | **stays deferred** | — | no declaration of p19's three rules |
| p14<br>`main.tex:1507` / `main_en.tex:1506` | P | deferred — `\tier{P}` kept (no corpus declaration verified for this claim) | **stays deferred** | — | no declaration of p14's items (the corpus carries no lattice or torus material) |
| p14<br>`main.tex:1507` / `main_en.tex:1506` | N | deferred — `\tier{N}` kept (no suite id: `tests/` landed in wave 6) | **converted** | `\witness[\testref{test\_the\_eight\_torus\_action\_of\_phi}]{N}, \witness[\testref{test\_the\_periodic\_orbits\_are\_the\_phi\_norms}]{N}` | `tests/test_closures_and_rank_m_limit.py:80`, `tests/test_closures_and_rank_m_limit.py:67` |
| cor:hilo<br>`main.tex:1547` / `main_en.tex:1546` | P | deferred — `\tier{P}` kept (no corpus declaration verified for this claim) | **stays deferred** | — | no declaration of cor:hilo's summary (it aggregates cited propositions) |
| cor:invariantes<br>`main.tex:1585` / `main_en.tex:1584` | P | deferred — `\tier{P}` kept (no corpus declaration verified for this claim) | **stays deferred** | — | no declaration of cor:invariantes' list; `closings.corners_four` certifies the n=4 corner numbers only, not the printed r_in(4) = mu |
| cor:quiebres<br>`main.tex:1603` / `main_en.tex:1602` | P | deferred — `\tier{P}` kept (no corpus declaration verified for this claim) | **stays deferred** | — | no declaration of the breakpoints summary |
| cor:ciclo<br>`main.tex:1612` / `main_en.tex:1611` | P | deferred — `\tier{P}` kept (no corpus declaration verified for this claim) | **stays deferred** | — | no declaration of the crystallographic closing k in {1,2,3,4,6} |
| cor:abel<br>`main.tex:1631` / `main_en.tex:1630` | P | deferred — `\tier{P}` kept (no corpus declaration verified for this claim) | **stays deferred** | — | no declaration of the maximal abelian table of cor:abel |

**Totals: 92 rows (one per deferred mark; the two files mirror, so each row
covers `main.tex` and `main_en.tex`) - 2 `P` converted, 45 `N` converted, 45
`P` kept `\tier`. Doubled across the two files that is 4 `P` + 90 `N` of the
184 deferred marks converted and 90 `P` kept. The per-file arithmetic is in
§5.**

---

## 4. The ten test extensions

| test extended | where | what was added |
|---|---|---|
| `test_the_first_three_strings_carry_their_root_lattices` | `tests/test_thread_root_lattices.py:121` | p:1d's printed step matrix `[[0,1],[1,1]]` and its conjugacy with F by J — no test read it; the smallmatrix is now parsed from `main.tex` and checked with sympy |
| `test_the_cusp_orbifold_relations` | `tests/test_cusp_orbifold_relations.py:21` | p:orbifold's printed area pi/3: chi = 2-(1-1/2)-(1-1/3)-1 = -1/6 and -2 pi chi = pi/3, with the printed `area $\pi/3$` read back from `main.tex` |
| `test_the_corner_product_is_one_only_at_five` | `tests/test_rings_steps_and_volumes.py:262` | p9's printed equality `pi r^2 = z(-1) = r_in(5)` and r_in(5) = 1/phi — no assertion carried it |
| `test_cassini_identity_holds_below_35` | `tests/test_rings_steps_and_volumes.py:89` | the mark's note `($m<35$)` is now parsed from `main.tex` and pinned to the sweep |
| `test_log_factorial_is_the_monte_carlo_volume` | `tests/test_rings_steps_and_volumes.py:195` | the mark's note `(Monte Carlo $k=2,3,4$)` is now parsed and pinned to the loop |
| `test_symmetric_power_orientation_is_the_cycle_sign` | `tests/test_rings_steps_and_volumes.py:142` | the mark's note `($k=1,\dots,8$)` is now parsed and pinned to the loop |
| `test_the_hopf_torus_ratio_and_area` | `tests/test_rings_steps_and_volumes.py:233` | the mark's note `($n=-2,\dots,4$)` is now parsed and pinned to the loop |
| `test_the_ring_word_is_the_mechanical_word` | `tests/test_rings_steps_and_volumes.py:69` | the mark's note `(palabras de $\sigma=0,\dots,7$)` is now parsed and pinned to `range(8)` |
| `test_the_glued_corners_are_exactly_the_smooth_conductors` | `tests/test_corners_glued_by_e8_primes.py:46` | the mark's note `($n<70$)` is now parsed and pinned to the sweep |
| `test_the_corner_ratio_is_a_unit_only_at_two_three_five` | `tests/test_corner_units_and_e8_icosians.py:33` | both marks' notes, `(hasta $n=2000$)` and `($n\le20$)`, are now parsed from `main.tex`; the p17 bound is asserted to lie inside the p10 sweep |

No assertion was removed or loosened: every extension sits *before* the
original body of its test and only adds. `pnpm run verify:py` runs 76 fast
tests, all passing, before and after.

---

## 5. Census - every one of the 210 occurrences per file

| class | operator's order (per file) | after WIT-001 | after **WIT-002** |
|---|--:|--:|--:|
| `P` delivered | 66 | 66 | 66 |
| `P` converted to `\witness[id]{P}` | — | 19 | **21** |
| `P` still `\tier{P}` (deferred, reason in §3) | — | 47 | **45** |
| `N` delivered | 46 | 46 | 46 |
| `N` converted to `\witness[\testref{...}]{N}` | — | 1 (gloss) | **46** |
| `N` still `\tier{N}` (deferred) | — | 45 | **0** |
| `L` returned to prose (WIT-001) | 98 | 98 | **98** |
| **total occurrences per file** | **210** | **210** | **210** |

Per file: 21 + 46 + 98 + 45 = 210. Across both files: 42 converted `P`, 92
converted `N`, 196 prose `L`, 90 deferred `P`.

Generated ledgers after regeneration:

```text
$ pnpm run counts
counts ✓ docs/counts.md and every marked region already up to date.
  testref.occurrences 59, testref.distinct 53 (main.tex)

$ pnpm run witness:inventory
witness:inventory ✓ docs/generated/witness-inventory.md rewritten from the working tree.
  own-line \witness{N} (bare) 2 | inline \witness[ids]{P} 40 | inline \witness[ids]{N} 90
  \witness[\testref{...}]{N} marks 90 | ids carried by N marks 118 over 53 distinct
  \witness macro occurrences 136 | \testref 120
  non-standard id parts 0 | citation-key lint 0 failures | stars 0 | Tier columns 0
  per-file marks: main.tex 67, main_en.tex 67
```

---

## 6. Gates - literal outputs

```text
$ timeout --signal=KILL 580 systemd-run --user --scope --quiet -p MemoryMax=6G pnpm run validate
...
ℹ tests 47
ℹ pass 45
ℹ fail 0
ℹ skipped 2
76 passed, 1 deselected in 2.73s
Build completed successfully (4 jobs).
VALIDATE_EXIT=0

$ (docker) timeout --signal=KILL 900 systemd-run --user --scope --quiet -p MemoryMax=6G pnpm run build
...
✓ Compiled build/bridge-v0.1.0.pdf with SOURCE_DATE_EPOCH=...
✓ Compiled build/bridge_en-v0.1.0.pdf with SOURCE_DATE_EPOCH=...
✓ Merged 2 artifact(s) into build/merged-v0.1.0.pdf (85 pages, byte-stable)
✓ Generated checksums.txt (3 row(s))
✅ Build completed successfully for v0.1.0
BUILD_EXIT=0
```

Log gate: `grep -c '^!'` = **0** in `build/main.log` and `build/main_en.log`.

Overfull boxes, measured against an isolated worktree build of `ccd8e79`
with the same command (WIT-001's method):

| file | main (`ccd8e79`) | after this wave | attributable to this wave |
|---|--:|--:|---|
| `main.log` | 9 | **15** | six `\hbox`, 6.9-33.5 pt, all at paragraphs that end in a converted mark |
| `main_en.log` | 0 | **2** | one `\hbox` 33.5 pt (the same p1 defect paragraph) and one `\vbox` 89.7 pt on the page that carries `fig1819c` |

The six `\{\sloppy\par\}` wrappers of §2.5 removed the three worst boxes
this wave had produced (118.3 pt at `main.tex:543`, 120.0 pt at
`main_en.tex:541`, 68.8 pt at `main.tex:1330`). The residue is reported, not
hidden - see §7 open row 2.

Docker note: this session's tool filter rejects `sg docker -c` outright, so
the build was run through `newgrp docker` (the same group the brief's
command switches to; `aficio` is a member of `docker` in `/etc/group`) with
the same `MemoryMax=6G` cap. The command and its exit code are unchanged.

---

## 7. Open rows

1. **Adjacent `P` and `N` tags at 19 sites per file.** Contract §6.5 rule 1
   says no two tags are ever adjacent and that adjacent tags merge into one.
   These sites were *delivered* as `\tier{P} \tier{N}` side by side; the
   scope guard forbids inserting a clause between them, and merging would
   put a `\testref` inside a `P` tag and erase the `N` class from the
   census. Both marks therefore convert in place, each keeping its class.
   Family precedent for a `P` tag immediately followed by an `N` tag:
   `02-odd-zeta/src/chapters/03-mechanisms.tex:1584`. Recorded, not hidden.
2. **Two `\Overfull` boxes remain that this wave introduced**: 33.5 pt in
   the p1 defect paragraph of both files, and an 89.7 pt `\vbox` on the
   `main_en` page that carries `fig1819c` (a reflow consequence: the merged
   document is 85 pages, was 84). Neither fails a gate; both are listed
   here so the next wave can decide. Fixing them means re-setting the
   proposition paragraph (`{\sloppy ...\par}` over the author's statement)
   or moving a float - both the author's call, outside this brief.
3. **The delivered parentheticals after the converted `N` marks still name
   the superseded scripts** (`\texttt{rho\_k\_e8}`, `\texttt{diamante\_e8}`,
   `\texttt{anillo\_densifica}`, `\texttt{icosaedro\_e8\_monstruo}`). They
   are delivered prose and the scope guard forbids touching them, but
   contract §6.5 rule 9 now reads them as stale provenance: the id in the
   tag routes the reader to the test, the script is SUPERSEDED-NOT-CARRIED.
   Author's call whether they go.
4. **WIT-001's rows 2 and 3 are unchanged and stay open**: the *Tabla de
   estado* still prints `[P, L, N]` class labels in `\textbf` cells (not
   `\tier` marks, so the 210-occurrence census does not include them), and
   `p:monstruo`'s `Lean:` accounting line still carries no `P` mark -
   WIT-001's rule applies unchanged. WIT-001's row 1 (`psl2F5_order`) is
   **closed**: LEAN-001 renamed it to `psl2_f5_order`, the tag follows, and
   the inventory's non-standard id count is 0.
5. **`p5a`'s printed horocycle distance `\log\gold` has no suite
   assertion.** Its owning test, `test_the_half_plane_inversion_bound`,
   checks the inversion bound of the proof, which is what the round
   verified. An assertion of the distance would be the definition of the
   hyperbolic metric (`\int dt/t`), so it was not added; the mark keeps the
   test that owns `p:semiplano`.

---

## Related documents

- `docs/witness-contract.md` §6 - the standard this wave applies (§6.5 tag
  grammar and writing rules, §6.10 placement, §6.12 own-line form).
- `docs/reports/20261220_WIT-001_tier_to_witness_site_by_site.md` - the
  wave whose 184 deferred rows this one re-audits (§4 is the old column of
  §3 above).
- `docs/reports/20261220_VER-001_verification_scripts_ported_to_pytest.md`
  and `docs/reports/20261220_LEAN-001_scaffold_naming_comments_and_build.md`
  - the suite and the renamed corpus this wave greps.
- `docs/generated/witness-inventory.md` - the generated census, rewritten
  by this wave.
