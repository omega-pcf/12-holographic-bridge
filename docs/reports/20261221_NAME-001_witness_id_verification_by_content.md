# Name verification of the witness ids: the ambiguity inventory and the `p:seisraiz` confirmation

| Field | Value |
|---|---|
| **id** | `NAME-001` |
| **title** | Name verification of every witness id of both manuscripts, content-level confirmation of the one ambiguous name, and the correction that follows |
| **status** | applied — one id renamed, one non-standard id kept with its reason (documented remainder of 2) |
| **date** | 2026-12-22 (wave ordered 2026-12-21; the file name follows the order) |
| **version** | 1.0 |

**Scope.** `12-holographic-bridge`, branch `wave/12-name-verification`
(branched from `main` at `8361325`). The corpus is the two tracked
manuscript sources, `main.tex` and `main_en.tex`: every id inside the
brackets of a `\witness[…]` call, and every declaration name the prose
prints. `lean/` is read only, `03-crystalline-worldsheet` is read only,
and `scripts/`, `tests/`, `citation.csl.json` and `package.json` are not
touched. The report answers the question the order posed — whether more
than one id carries the ambiguity of `M8_epsilon0_from_projection` — and
records, per id, how it was classified and what was done about it.

## 1. Method

The classification of an id follows `docs/witness-contract.md` §6.5
(ids only: a `\testref{…}` or the raw name of a declaration, of this
repository or of a sibling's) and the naming rule of §6.4 (snake_case,
English; an id that is neither snake_case nor namespace-qualified is a
work item, which is exactly what the census measures).

Resolution was mechanical first, then read:

1. `lean/holographic_bridge.lean` was parsed with namespace tracking
   (`namespace`/`end` pairs over comment-stripped lines), so an id
   resolves by its full name or, uniquely, by its base name.
2. Every tracked `.lean` file of the family was parsed the same way
   (`01-hilbert-polya` ×2, `02-odd-zeta`, `03-crystalline-worldsheet`,
   `04-mersenne-cr`, `05-granularity`, `05-kkgt`, `08-sp-clock`) and the
   unresolved ids were matched against it verbatim.
3. What neither pass resolved went to content reading (§4).

The 53 distinct `\testref` ids of each file are not declaration ids:
they anchor the suite, and `counts:check` measures them unchanged
(`testref.occurrences=59, testref.distinct=53`). Three further bracket
lines (`main.tex` 58, 65, 137) are TeX comments carrying the macro's
placeholder `ids`; the census excludes comments and so does this
inventory.

## 2. Ambiguity inventory (state as delivered, commit `5a56639^`)

50 declaration ids per manuscript; the two files carry identical id
sets, so each row below covers both files.

| class | distinct ids | occurrences (both files) |
|---|--:|--:|
| internal — resolves to a declaration of `lean/holographic_bridge.lean` | 48 | 96 |
| external — resolves verbatim to a tracked sibling declaration | 1 | 2 |
| **ambiguous — resolves nowhere in the family** | **1** | **2** |

| # | `main.tex` line | id as delivered | class | resolves to |
|--:|--:|---|---|---|
| 1 | 449 | `conj_phi` | internal | `lean/holographic_bridge.lean:44` (`z_phi.conj_phi`) |
| 2 | 600 | `floor_phi_pow_formula` | internal | `lean/holographic_bridge.lean:343` (`exact_arithmetic.floor_phi_pow_formula`) |
| 3 | 717 | `poisson_mode_values` | internal | `lean/holographic_bridge.lean:350` (`exact_arithmetic.poisson_mode_values`) |
| 4 | 717 | `poisson_mode_bracket` | internal | `lean/holographic_bridge.lean:355` (`exact_arithmetic.poisson_mode_bracket`) |
| 5 | 767 | `hex_ball_37` | internal | `lean/holographic_bridge.lean:166` (`closings.hex_ball_37`) |
| 6 | 791 | `M8_epsilon0_from_projection` | **ambiguous** | — no tracked file of the family declares it |
| 7 | 791 | `M_PCF_eq_pi_div_eps0` | external | `03-crystalline-worldsheet/lean/CW6_complete_v2.lean:1638` (`PaperS2.M_PCF_eq_pi_div_eps0`) |
| 8 | 877 | `cat_mod2_order3` | internal | `lean/holographic_bridge.lean:146` (`closings.cat_mod2_order3`) |
| 9 | 877 | `lucas_even` | internal | `lean/holographic_bridge.lean:302` (`state.lucas_even`) |
| 10 | 925 | `two_mode_levels` | internal | `lean/holographic_bridge.lean:304` (`state.two_mode_levels`) |
| 11 | 1014 | `e8_fibres` | internal | `lean/holographic_bridge.lean:226` (`e8_fibres`) |
| 12 | 1014 | `five_cubes` | internal | `lean/holographic_bridge.lean:228` (`five_cubes`) |
| 13 | 1014 | `icosa_euler` | internal | `lean/holographic_bridge.lean:230` (`icosa_euler`) |
| 14 | 1014 | `mckay_sum_squares` | internal | `lean/holographic_bridge.lean:246` (`mckay_sum_squares`) |
| 15 | 1014 | `mckay_eigen` | internal | `lean/holographic_bridge.lean:249` (`mckay_eigen`) |
| 16 | 1014 | `mckay_symmetric` | internal | `lean/holographic_bridge.lean:250` (`mckay_symmetric`) |
| 17 | 1059 | `e8_exponents_units30` | internal | `lean/holographic_bridge.lean:178` (`diamond.e8_exponents_units30`) |
| 18 | 1059 | `shadow_pairs_exponents` | internal | `lean/holographic_bridge.lean:187` (`diamond.shadow_pairs_exponents`) |
| 19 | 1059 | `no_degree_four` | internal | `lean/holographic_bridge.lean:189` (`diamond.no_degree_four`) |
| 20 | 1059 | `lambda_e8_sq` | internal | `lean/holographic_bridge.lean:193` (`diamond.lambda_e8_sq`) |
| 21 | 1084 | `weyl_e8_order` | internal | `lean/holographic_bridge.lean:313` (`state.weyl_e8_order`) |
| 22 | 1128 | `diamond_corners_parity` | internal | `lean/holographic_bridge.lean:199` (`diamond.diamond_corners_parity`) |
| 23 | 1128 | `hex_growth` | internal | `lean/holographic_bridge.lean:203` (`diamond.hex_growth`) |
| 24 | 1128 | `fano_seven` | internal | `lean/holographic_bridge.lean:214` (`diamond.fano_seven`) |
| 25 | 1128 | `half_cube_128` | internal | `lean/holographic_bridge.lean:220` (`diamond.half_cube_128`) |
| 26 | 1163 | `corners_four` | internal | `lean/holographic_bridge.lean:152` (`closings.corners_four`) |
| 27 | 1206 | `omega_no_fixed` | internal | `lean/holographic_bridge.lean:269` (`omega_no_fixed`) |
| 28 | 1206 | `omega_order_three` | internal | `lean/holographic_bridge.lean:275` (`omega_order_three`) |
| 29 | 1224 | `minkowski_signature` | internal | `lean/holographic_bridge.lean:195` (`diamond.minkowski_signature`) |
| 30 | 1224 | `coxeter_rings` | internal | `lean/holographic_bridge.lean:197` (`diamond.coxeter_rings`) |
| 31 | 1242 | `phi_sq` | internal | `lean/holographic_bridge.lean:40` (`z_phi.phi_sq`) |
| 32 | 1254 | `corners_unit_only_235` | internal | `lean/holographic_bridge.lean:56` (`corners_unit_only_235`) |
| 33 | 1282 | `gamma5_width` | internal | `lean/holographic_bridge.lean:120` (`f5.gamma5_width`) |
| 34 | 1282 | `three_sq_neg_one` | internal | `lean/holographic_bridge.lean:125` (`f5.three_sq_neg_one`) |
| 35 | 1282 | `fib_mod5_order20` | internal | `lean/holographic_bridge.lean:133` (`f5.fib_mod5_order20`) |
| 36 | 1282 | `phi_root` | internal | `lean/holographic_bridge.lean:77` (`f5.phi_root`) |
| 37 | 1282 | `phi_is_half` | internal | `lean/holographic_bridge.lean:80` (`f5.phi_is_half`) |
| 38 | 1282 | `double_root` | internal | `lean/holographic_bridge.lean:81` (`f5.double_root`) |
| 39 | 1282 | `psl2_f5_order` | internal | `lean/holographic_bridge.lean:116` (`f5.psl2_f5_order`) |
| 40 | 1282 | `cat_order_five` | internal | `lean/holographic_bridge.lean:101` (`f5.cat_order_five`) |
| 41 | 1282 | `cat_fixes_phi` | internal | `lean/holographic_bridge.lean:104` (`f5.cat_fixes_phi`) |
| 42 | 1328 | `cusps_per_c` | internal | `lean/holographic_bridge.lean:286` (`cusps_per_c`) |
| 43 | 1328 | `cusps_crossed` | internal | `lean/holographic_bridge.lean:290` (`cusps_crossed`) |
| 44 | 1328 | `cmax_values_lower` | internal | `lean/holographic_bridge.lean:369` (`exact_arithmetic.cmax_values_lower`) |
| 45 | 1328 | `cmax_values_upper` | internal | `lean/holographic_bridge.lean:373` (`exact_arithmetic.cmax_values_upper`) |
| 46 | 1355 | `corners_unit_only_235` | internal | `lean/holographic_bridge.lean:56` (`corners_unit_only_235`) |
| 47 | 1370 | `corners_glued_235` | internal | `lean/holographic_bridge.lean:68` (`corners_glued_235`) |
| 48 | 1433 | `leech_to_monster` | internal | `lean/holographic_bridge.lean:318` (`leech_to_monster`) |
| 49 | 1433 | `leech_min_pairs` | internal | `lean/holographic_bridge.lean:322` (`leech_min_pairs`) |
| 50 | 1450 | `parity_throat` | internal | `lean/holographic_bridge.lean:308` (`state.parity_throat`) |

**Answer to the order's question — *¿hay más ítems con esa ambigüedad?*:
no.** Exactly one id fails to resolve: `M8_epsilon0_from_projection`, at
one site (`p:seisraiz` item (1)), mirrored in `main_en.tex` line 789.
Every other id resolves (48 internal, 1 external), and no prose mention
of a declaration name is ambiguous (§3).

## 3. Prose declaration-name mentions

Both files carry 30 `\texttt{…}`/`\code{…}` mentions each: the version
token, the figure ids (`fig00`…`fig26`), the manuscript file name
(`holographic_bridge.lean`) and two script names
(`icosaedro_e8_monstruo`, `_fig_densifica`). None names a Lean
declaration. There is no `\Lean{…}`/`\leanline{…}` left in either
manuscript (contract §6.5 retires them; the census reports 0 for both
macros). **0 ambiguous prose mentions.**

## 4. Content confirmation of the one ambiguous name

The name was not corrected on plausibility: the claim the tag sits on
and the declaration it was proposed to be were read side by side.

**The claim (as delivered).** `main.tex` 788–791, item (1) of
`\begin{proposicion}[El factor $6\sqrt3$ es el triángulo del
bit]\label{p:seisraiz}`:

```latex
\item CW6 deriva $\varepsilon_0=\pi_{\mathrm{PCF}}(\sin\tfrac\pi6,\log\gold,\pi)=\mu\lVert P\rVert\log\gold/3$, y, por la condición de cierre
$\varepsilon_0M=\pi$, $M=d^2\pi/(\lVert v\rVert\log\gold)$, … (CW6, Teorema de derivación de $\varepsilon_0$ y
Proposición ``$M_{\mathrm{PCF}}$ is fixed by the ring'') \witness[M8\_epsilon0\_from\_projection, M\_PCF\_eq\_pi\_div\_eps0]{P}~in~\cite{gonzalez26cw}
```

The English mirror carries the same sentence at `main_en.tex` 786–789.
The tag therefore witnesses the two things the sentence names: the CW6
*theorem deriving $\varepsilon_0$* and the CW6 *proposition
"$M_{\mathrm{PCF}}$ is fixed by the ring"*.

**Candidate declaration 1.** `03-crystalline-worldsheet/lean/CW6_complete_v2.lean`
257–259, inside `namespace PaperS2` (opened line 30, closed line 575):

```lean
/-- [M8] derivation of ε₀ from the projection (uses sin(π/6)=1/2). -/
theorem epsilon0_from_projection :
    projection_PCF (Real.sin (π/6)) (Real.log φ) π = epsilon_0 := by
```

Same three arguments (`sin(π/6)`, `log φ`, `π`), same operator
(`projection_PCF`, the paper's $\pi_{\mathrm{PCF}}$), same conclusion
(the value of $\varepsilon_0$). The claim's `M8` prefix is the marker of
the doc comment `[M8]` and of the section header `§2.3 — ProjectionPCF,
norms, ε₀ (M7, M8)` (line 237); it belongs to no declaration name.
**Identity confirmed.**

**Candidate declaration 2.** Same file, 1637–1638, inside the second
`namespace PaperS2` block (1624–1667):

```lean
/-- Equivalent form used in §2: M_PCF = π/ε₀ (eq:Mpcf, second equality). -/
theorem M_PCF_eq_pi_div_eps0 : M_PCF = Real.pi / epsilon_0 := by
```

$M=\pi/\varepsilon_0$ is exactly the closure condition
$\varepsilon_0M=\pi$ the sentence quotes, and the proposition the
sentence names is `prop:mpcf-forced` of
`03-crystalline-worldsheet/src/chapters/02-methods.tex` 435–457, whose
own tag at line 457 reads
`\witness[M\_PCF\_eq\_pi\_div\_eps0, epsilon0\_from\_projection, bulk\_boundary\_isometry]{P}`.
**Identity confirmed.**

**Corroboration from the carrying repository.** `03`'s manuscript
prints both names **bare** in its tags — `src/chapters/02-methods.tex`
346 (`\witness[epsilon0\_from\_projection]{P}`, under the theorem whose
statement is
$\varepsilon_0=\pi_{\mathrm{PCF}}(\sin(\tfrac\pi6),\ln\golden,\pi)=\frac{\ln\golden}{6\sqrt3}$)
and 457 — and `03`'s claim registry records them unqualified
(`claims.json`: `thm:eps0` → `epsilon0_from_projection`;
`prop:mpcf-forced` → `M_PCF_eq_pi_div_eps0`, `epsilon0_from_projection`),
as does the family ledger (`11-ledger/data/ledger.json`). The tracked
`lean/CW6_alignment_ledger.json` records the namespace-qualified forms
`PaperS2.epsilon0_from_projection` and `PaperS2.M_PCF_eq_pi_div_eps0`.
`03`'s untracked `tmp/ledger_mapping.json` records
`PaperS2.M8_epsilon0_from_projection` — a string no file declares, and
the origin of the delivered error.

## 5. The rename

One id changed, in both files:

| file | before | after |
|---|---|---|
| `main.tex:791` | `\witness[M8\_epsilon0\_from\_projection, M\_PCF\_eq\_pi\_div\_eps0]{P}~in~\cite{gonzalez26cw}` | `\witness[epsilon0\_from\_projection, M\_PCF\_eq\_pi\_div\_eps0]{P}~in~\cite{gonzalez26cw}` |
| `main_en.tex:789` | `\witness[M8\_\allowbreak{}epsilon0\_\allowbreak{}from\_\allowbreak{}projection, M\_\allowbreak{}PCF\_\allowbreak{}eq\_\allowbreak{}pi\_\allowbreak{}div\_\allowbreak{}eps0]{P}~in~\cite{gonzalez26cw}` | `\witness[epsilon0\_from\_projection, M\_\allowbreak{}PCF\_\allowbreak{}eq\_\allowbreak{}pi\_\allowbreak{}div\_\allowbreak{}eps0]{P}~in~\cite{gonzalez26cw}` |

**Statement guard.** Only the name inside the brackets changed. The
claim's mathematics, the `~in~\cite{gonzalez26cw}` and the mark class
`{P}` are byte-identical in both files: each file's diff is one line,
and inside that line only the id token differs. In the English file the
`\allowbreak{}` decoration that CIT-002 introduced for the delivered
name was dropped with the name it decorated — every other id of both
files is written plain — while the decoration of the surviving
`M\_PCF\_eq\_pi\_div\_eps0` was left exactly as delivered.

Render after the change (`pdftotext`, both PDFs):
`P[epsilon0_from_projection, M_PCF_eq_pi_div_eps0] in [18]`.

## 6. The non-rename and the documented remainder

`M_PCF_eq_pi_div_eps0` is **kept as delivered**, and it is the whole of
the remainder: `witness-inventory` now reports **2 non-standard id
parts** (that name ×2 files) instead of 4.

Reasons, in order of weight:

1. It resolves verbatim (`CW6_complete_v2.lean:1638`,
   `PaperS2.M_PCF_eq_pi_div_eps0`) and its content was confirmed (§4),
   so there is nothing to correct: a name is corrected only where the
   content confirms an identity the printed name does not have.
2. The carrying repository prints this exact raw name in its own tag
   (`03/src/chapters/02-methods.tex:457`), and both family registries
   record it unqualified (`03/claims.json`, `11-ledger/data/ledger.json`).
   The manuscript is the family's record of a name; the raw form is the
   form the family already uses for it.
3. The only form that would satisfy the lint — the namespace-qualified
   `PaperS2.M_PCF_eq_pi_div_eps0` — has **no precedent in any sibling
   tag**: measured over the nine sibling manuscripts, 0 qualified ids,
   against 82 initial-capital raw ids (05-kkgt 26, 09-hcp 50,
   08-sp-clock 6). Prefixing would make this repository the only one in
   the family printing a dotted id, and would change the printed name of
   a declaration that exists, for a shape rule.
4. `inventory:check` measures drift only and is not a gate; contract
   §6.4 calls an id that fails the standard a work item, and the work
   item here is the shape of a delivered name that cannot be lowercased
   without ceasing to resolve.

The English copy's remainder additionally carries the delivered
`\allowbreak{}` encoding of that name, which the shape lint also
counts; it was left untouched for the same reason.

## 7. Gates

| gate | exit | note |
|---|--:|---|
| `pnpm run witness:inventory` | 0 | `docs/generated/witness-inventory.md` rewritten: non-standard id parts **4 → 2**, every other figure unchanged (marks 230, per-file 114, `N` ids 118 over 53 distinct) |
| `pnpm run counts:check` (in `validate`) | 0 | `testref.occurrences=59, testref.distinct=53, images.files=26` — unchanged |
| `pnpm run inventory:check` (in `validate`) | 0 | census matches the tree |
| `selfcitations:check`, `parity`, `csl:check` | 0 | 37 records, 0 errors, 0 warnings |
| `pnpm run verify` | 0 | `type-check` 0; `test:build` 47/47; `verify:py` 77 passed, 1 deselected; `verify:lean` `lake build` completed (4 jobs) |
| `pnpm run manifest:check` (in `validate`) | **1** | **pre-existing, not caused by this wave — attribution below** |
| `pnpm run validate` | **1** | fails only at `manifest:check`; every other stage 0 |
| `pnpm run build` | 0 | `bridge-v0.1.0.pdf`, `bridge_en-v0.1.0.pdf`, `merged-v0.1.0.pdf`, `checksums.txt` 3 rows, `SOURCE_DATE_EPOCH=1797963819` (the rename commit); **log gate 0 problems** per artifact (`logGateProblems`: no undefined reference or citation, no foreign `.aux`, exactly one `Output written`, no `Float too large`) |

**Attribution of the red `validate`.** `manifest:check` compares
`scripts/tasks/compile.ts` against its pin in `scripts/shared-files.json`
and reports `expected sha256 3b25d809…, found 3f337443…`. Both files are
outside this wave's scope (`scripts/` is the pinned shared shell) and
neither was touched: the commits on this branch are the rename, the
handover row and this report. The drift was introduced on `main` by
`8361325` *fix(build): fail fast when the docker daemon rejects the
client*, which edited `scripts/tasks/compile.ts` without refreshing the
pin. The honest remediation belongs to that wave: the file is a family
file and the nine siblings still hold other bytes (eight at
`3b25d809…`, `09-hcp` at a third variant `a8d56aa3…`), so the fix is the
port to every repository plus `pnpm run manifest` in each one, committed
together with the change — a family repin chain, not a repository-local
pin refresh, which would certify bytes no clone carries. Until it lands,
`validate` stays red for a reason this wave does not own.

**PDFs move only by the tag-name change.** `pdftotext` of the committed
PDF against the rebuilt one differs in two places per artifact: the
page-1 footnote (date and dev identifier, which follow the source
commit) and the `p:seisraiz` tag line — nothing else.

## 8. Open rows

1. **`manifest:check` drift** (§7): `scripts/tasks/compile.ts` unpinned
   on `main` by `8361325`; the remediation is the family port plus the
   repin, owned by that wave. `validate` cannot reach 0 before it.
2. **The 2-id remainder** (§6): `M_PCF_eq_pi_div_eps0` ×2 files, kept
   with the reasons stated. Revisiting it means either a family rule for
   how an external name with an initial capital is printed, or a
   `PaperS2.` prefix accepted family-wide — the principal author's call;
   neither is a gate.
3. Unchanged from the previous reports: row 19 of `docs/handover.md`
   (the proposition's own mark over items (2)–(4), which still have no
   declaration) and the citation rows of CIT-002.

---

## Related documents

- `docs/witness-contract.md` §6.4–§6.5 — the naming and tag grammar this report applies.
- `docs/reports/20261221_CIT-002_addressing_layer_by_reading.md` §4 — where the two delivered names entered the tag.
- `docs/generated/witness-inventory.md` — the measured census, regenerated by this wave.
