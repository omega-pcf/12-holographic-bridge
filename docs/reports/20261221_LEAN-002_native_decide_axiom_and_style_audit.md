# Lean audit of 12-holographic-bridge: the native_decide decision, the axiom report and a readability pass

| Field | Value |
|---|---|
| **id** | `LEAN-002` |
| **title** | Lean audit of 12-holographic-bridge: the native_decide decision, the axiom report and a readability pass |
| **status** | applied |
| **date** | 2026-12-21 |
| **version** | 1.0 |

**Scope.** Repository `12-holographic-bridge`, branch `wave/12-lean-audit`
(two commits on top of `ab24bb8`, merged `--no-ff`). Everything here is
`lean/` plus this report: the axiom audit of `lean/holographic_bridge.lean`,
one bounded trial per `native_decide` use with a replace-only-where-green
policy, a layout-only readability pass, and the port-or-drop verdict on
`lean_espejo_puente.py`. The manuscripts (`main.tex`, `main_en.tex`),
`package.json`, `tests/`, `scripts/` and the dated reports already in
`docs/reports/` are untouched; no proposition changed.

## 1. Axiom audit

Two instruments, following the family's precedent (08-sp-clock keeps
`lean/.lake/axiom_probe.lean`, 05-kkgt's `PRF-001` gates on
`#print axioms`): the built-in `leanchecker` for the kernel re-check, and a
`#print axioms` probe over all 54 theorems for the axiom report itself.

### 1.1 `leanchecker` — the correct invocation for this project

* **tool:** `leanchecker` from the pinned toolchain
  `leanprover/lean4:v4.36.0-rc2` (built in since 4.28; the binary also ships
  `leanchecker-paranoid`).
* **invocation:** `cd lean && lake env leanchecker holographic_bridge` —
  exit **0**, no output, **122 s**. The module name must be given explicitly;
  with no argument the tool falls back to a stale default module and dies with
  `uncaught exception: Could not find any oleans for: «Kk-golden-throat»`
  (that is the error behind the earlier naive `--help` attempt — it is not a
  flag error, it is the missing-module default).
* **why it is slow under `lake env`:** `lake env` exports a `LEAN_PATH` that
  lists the symlinked 8 GB mathlib tree of `05-kkgt`; run directly against a
  minimal path the same check is **1.6 s, exit 0**:
  `LEAN_PATH=$PWD/.lake/build/lib/lean:$HOME/.elan/toolchains/leanprover--lean4---v4.36.0-rc2/lib/lean leanchecker holographic_bridge`.
* **note:** the checker is silent on success — it re-checks the olean's proof
  terms and reports only failures, so exit 0 is the whole result; it is not an
  axiom report. Its failure modes were exercised as controls: a missing module
  (`leanchecker NoSuchModule`) exits **1** with `Could not find any oleans for:
  NoSuchModule`, and a forged copy of `holographic_bridge.olean` (byte 64
  flipped) exits **1** with `leanchecker found a problem in
  holographic_bridge` (byte 200 flipped: the checker segfaults, exit 139 — it
  reads past the corrupted header; a flip at the mid-payload offset 412176 was
  tolerated, so the check is a structural re-check, not a checksum).
  `leanchecker-paranoid holographic_bridge` was also run on the final build.

### 1.2 The axiom report (`#print axioms`, verbatim)

Probe: `import holographic_bridge` + one `#print axioms` per theorem, run as
`lake env lean axiom_probe.lean` (exit 0). Output after this wave, verbatim:

```
'z_phi.phi_sq' does not depend on any axioms
'z_phi.phi_unit' does not depend on any axioms
'z_phi.sqrt5_sq' does not depend on any axioms
'z_phi.norm_phi' does not depend on any axioms
'z_phi.conj_phi' does not depend on any axioms
'z_phi.red5_sqrt5' does not depend on any axioms
'corners_unit_only_235' depends on axioms: [corners_unit_only_235._native.native_decide.ax_1_1]
'corners_glued_235' depends on axioms: [corners_glued_235._native.native_decide.ax_1_1]
'f5.phi_root' does not depend on any axioms
'f5.phi_is_half' does not depend on any axioms
'f5.double_root' does not depend on any axioms
'f5.cat_order_five' depends on axioms: [propext, Quot.sound]
'f5.cat_fixes_phi' depends on axioms: [propext, Quot.sound]
'f5.psl2_f5_order' depends on axioms: [propext, Quot.sound]
'f5.gamma5_width' depends on axioms: [propext, Quot.sound]
'f5.three_sq_neg_one' does not depend on any axioms
'f5.fib_mod5_order20' does not depend on any axioms
'closings.cat_mod2_order3' does not depend on any axioms
'closings.corners_four' does not depend on any axioms
'closings.translation_lengths' does not depend on any axioms
'closings.hex_ball_37' does not depend on any axioms
'diamond.e8_exponents_units30' does not depend on any axioms
'diamond.corners_exponents' does not depend on any axioms
'diamond.shadow_pairs_exponents' does not depend on any axioms
'diamond.no_degree_four' depends on axioms: [propext, Classical.choice, Quot.sound]
'diamond.lambda_e8_sq' does not depend on any axioms
'diamond.minkowski_signature' does not depend on any axioms
'diamond.coxeter_rings' does not depend on any axioms
'diamond.diamond_corners_parity' does not depend on any axioms
'diamond.hex_growth' does not depend on any axioms
'diamond.fano_seven' does not depend on any axioms
'diamond.half_cube_128' does not depend on any axioms
'e8_fibres' does not depend on any axioms
'five_cubes' does not depend on any axioms
'icosa_euler' does not depend on any axioms
'mckay_sum_squares' does not depend on any axioms
'mckay_eigen' does not depend on any axioms
'mckay_symmetric' depends on axioms: [propext]
'omega_no_fixed' does not depend on any axioms
'omega_order_three' does not depend on any axioms
'cusps_per_c' does not depend on any axioms
'cusps_crossed' does not depend on any axioms
'state.lucas_even' does not depend on any axioms
'state.two_mode_levels' depends on axioms: [propext, Quot.sound]
'state.parity_throat' does not depend on any axioms
'state.weyl_e8_order' does not depend on any axioms
'leech_to_monster' does not depend on any axioms
'leech_min_pairs' does not depend on any axioms
'exact_arithmetic.floor_phi_pow_formula' does not depend on any axioms
'exact_arithmetic.poisson_mode_values' does not depend on any axioms
'exact_arithmetic.poisson_mode_bracket' does not depend on any axioms
'exact_arithmetic.cmax_values_lower' does not depend on any axioms
'exact_arithmetic.cmax_values_upper' does not depend on any axioms
'exact_arithmetic.cmax_initial_segment' does not depend on any axioms
```

The two remaining native axioms, printed with their type:

```
axiom corners_unit_only_235._native.native_decide.ax_1_1 : decide
    (List.filter (fun n => decide (n ≥ 2) && !is_square n && trace_integral n) (List.range 2000) = [2, 3, 5]) =
  true
```

Counts, before this wave → after:

| class | before (`ab24bb8`) | after |
|---|---|---|
| theorems with **no** axioms at all | 28 | **45** |
| theorems with a `_native.native_decide.ax_1_1` axiom (Lean 4.36's form of `ofReduceBool`: "the compiled evaluation returned true") | 24 | **2** |
| theorems with `propext` / `Quot.sound` / `Classical.choice` only (decide and omega proofs, statements that need them) | 2 | 7 |
| `sorryAx` anywhere | 0 | **0** |

No `Lean.ofReduceBool` constant appears by name — 4.36 emits one axiom per
`native_decide` site — and no declaration reaches `sorryAx`.

## 2. `native_decide` decision table (24 uses)

Method: one bounded trial per use — a copy of the file with **only that
tactic** swapped, compiled with `timeout --signal=KILL 15
systemd-run --user --scope -p MemoryMax=4G lake env lean <copy>`; 15 s of
wall clock ≈ 4 s of baseline elaboration + **>10 s of proof time**. `omega`
was tried wherever `decide` failed (it fails fast, so running it everywhere
would only re-measure the same failures). Durations are whole-file wall
milliseconds; the unmodified file compiles in 3.7–4.2 s.

| # | declaration (original line) | `decide` trial | `omega` trial | decision | reason |
|---|---|---|---|---|---|
| 1 | `corners_unit_only_235` (L52) | **fail** 4080 ms, `maximum recursion depth has been reached` | fail 4033 ms | **kept** | kernel reduction of the `range 2000` sweep exceeds `maxRecDepth`; with `maxRecDepth 1000000` it still fails, at `maxHeartbeats`, after 22 s |
| 2 | `corners_glued_235` (L63) | **fail** 3779 ms, `maximum recursion depth has been reached` | fail 3821 ms | **kept** | same failure at default limits; a raised `maxRecDepth 1000000` does close it in 4.6 s, but an option change is not one of the sanctioned alternatives — open row O1 |
| 3 | `cat_order_five` (L89) | ok 3831 ms | not run | **replaced** | closes under `decide` |
| 4 | `cat_fixes_phi` (L90) | ok 3907 ms | not run | **replaced** | idem |
| 5 | `psl2_f5_order` (L99) | ok 6707 ms (≈3 s of proof — the slowest trial) | not run | **replaced** | idem |
| 6 | `gamma5_width` (L104) | ok 3834 ms | not run | **replaced** | idem |
| 7 | `fib_mod5_order20` (L113) | ok 3768 ms | not run | **replaced** | idem |
| 8 | `translation_lengths` (L132) | ok 3787 ms | not run | **replaced** | idem |
| 9 | `hex_ball_37` (L137) | ok 3744 ms | not run | **replaced** | idem |
| 10 | `e8_exponents_units30` (L145) | ok 3893 ms | not run | **replaced** | idem |
| 11 | `corners_exponents` (L150) | ok 3861 ms | not run | **replaced** | idem |
| 12 | `shadow_pairs_exponents` (L152) | ok 3671 ms | not run | **replaced** | idem |
| 13 | `no_degree_four` (L154) | ok 3728 ms | not run | **replaced** | idem |
| 14 | `hex_growth` (L165) | ok 3802 ms | not run | **replaced** | idem |
| 15 | `fano_seven` (L170) | ok 3876 ms | not run | **replaced** | idem |
| 16 | `omega_no_fixed` (L217) | ok 3757 ms | not run | **replaced** | idem |
| 17 | `cusps_crossed` (L233) | ok 3697 ms | not run | **replaced** | idem |
| 18 | `lucas_even` (L242) | ok 3862 ms | not run | **replaced** | idem |
| 19 | `parity_throat` (L247) | ok 3875 ms | not run | **replaced** | idem |
| 20 | `poisson_mode_values` (L284) | ok 3769 ms | not run | **replaced** | idem |
| 21 | `poisson_mode_bracket` (L289) | ok 3882 ms | not run | **replaced** | idem |
| 22 | `cmax_values_lower` (L300) | ok 4305 ms | not run | **replaced** | idem |
| 23 | `cmax_values_upper` (L302) | ok 4371 ms | not run | **replaced** | idem |
| 24 | `cmax_initial_segment` (L308) | ok 3365 ms | not run | **replaced** | idem |

**Totals: 24 uses — 22 replaced, 2 kept.** No replacement was made blind:
every one was proven by its own trial first, the batch was rebuilt after the
swap (`lake build` exit 0, 5.9 s), and the two failures kept `native_decide`
with the trust note now in the module header (lines 13–18).

## 3. Syntax and clarity pass (layout only)

House style taken from the converged siblings (`05-kkgt`,
`08-sp-clock`): statements over 100 columns broken at a top-level connective
with 4-space continuations, a multi-line statement ending in `:= by` with the
tactic alone on the next line indented 2, single-line statements keeping
`:= by tactic` inline, match definitions with one alternative per line, and
exactly one blank line between declarations, `/-! ## ... -/` section markers
and namespace boundaries.

* **Edits:** 38 reflows + 1 blank-line normalization set in commit 1's
  successor (`style(lean)`): **112 insertions, 43 deletions** across 155 diff
  lines; the file went from 309 to 384 lines. All six namespaces
  (`z_phi`, `f5`, `closings`, `diamond`, `state`, `exact_arithmetic`) and the
  root-level sections now have the same shape; the double blank before
  `PART I.4b` and the two section markers that ran straight into `namespace`
  (`closings`, `diamond`) are fixed. **Zero code lines exceed 100 columns**
  (57 did before); docstrings were not re-wrapped, so their bytes are intact.
* **Invariants, asserted by the applier before it wrote (twice, once per
  commit):** the comment-stripped, whitespace-collapsed token stream of the
  new file is byte-identical to the old one after normalising `native_decide`
  to `decide`, and every comment text is unchanged — i.e. the only differences
  anywhere are whitespace and the tactic swaps. The census is unchanged:
  54 theorems, 51 defs, 1 abbrev, 1 structure, 6 namespaces, 0 `sorry`.
* **Lines where content, not layout, changed — the complete list:**
  1. `lean/holographic_bridge.lean` L60, L71 (post-reflow numbering) and the
     other 20 tactic lines: `native_decide` → `decide` — proof side, §2;
  2. the module header (L13–18): a **new** trust note comment naming the two
     kept uses and why. That is the only added text in the file; no existing
     comment, docstring, statement, definition or name was altered.

## 4. `lean_espejo_puente.py` — verdict: duplication, with one gap

The zip was located at
`~/Downloads/261218-metak/geometria_del_puente_paquete_completo.zip`,
sha256 `de19ae2c…fca787b4` (matches VER-001), and extracted **only** to the
session scratch; `python/lean_espejo_puente.py` came out at sha256
`91f2d441…6a10a52e`, 8050 bytes, 129 lines — the exact file VER-001
recorded. It runs clean (`todos: True`, exit 0).

Coverage, key by key (54 keys):

| class | count | keys |
|---|---|---|
| keys that restate a Lean theorem of `holographic_bridge.lean`, byte-for-byte in meaning | **51** | e.g. `phi_sq` … `red5_sqrt5`, `corners_*`, `f5.*`, `closings.*`, `diamond.*`, `mckay_*`, `omega_*`, `cusps_*`, `state.*`, `leech_to_monster`, all six `exact_arithmetic.*` (`psl2F5_order` = `psl2_f5_order`) |
| keys that restate a figure the pytest suite already asserts | **2** | `cmax_values (Parte II, numerico)` → `tests/test_klein_sphere_densification.py:77-78` (`cmax = floor(1/sqrt(5·φ^(-σ)/(2π)))`, the same formula as the script's `floor(sqrt(2πφ^σ/5))`); `poisson_mode (Parte II, numerico)` → `tests/test_rings_steps_and_volumes.py:228` (the same `max(range(400), key=…lgamma…)` argmax) |
| keys covered by **neither** | **1** | `3.14159 < pi < 3.14160 (cota citada)` — the cited π interval used by the module header and `main.tex:1340`; no Lean theorem asserts it (core-only, no `Real.pi`) and no test or `src/` file contains `3.14159` |

The mirror is also **not** a superset of the corpus: it never checks
`z_phi.conj_phi`, `icosa_euler` or `leech_min_pairs`, three of the 54 Lean
theorems. So it is a strict subset of the Lean corpus, plus two figures the
suite owns, plus one check nobody owns.

**Verdict: do not port the script; port one line.** Under *one claim, one
owner*, carrying 129 lines that re-prove 53 already-owned checks would create
exactly the double ownership VER-001 refused. What it would add, precisely:
a single assertion `3.14159 < math.pi < 3.14160` — best placed in
`tests/test_klein_sphere_densification.py` beside the c_max formula that
interval feeds (or, since it is a *cited* bound, as a citation check in the
CIT wave). `tests/` is outside this wave's scope, so the port is left as a
coordinated follow-up (open row O2). Until that lands, the script's name is
still asserted in three places, which the author decides:

* `lean/holographic_bridge.lean` L11 — `Every statement is checked with
  exact arithmetic in lean_espejo_puente.py.` (this wave's scope, but a
  claim about the file's own header, so left for the author);
* `main.tex:320` — `… comprobada con aritmética exacta en
  \texttt{lean\_espejo\_puente.py}` (other wave's scope);
* `main_en.tex:318` — `… checked with exact arithmetic in
  \texttt{lean\_espejo\_puente.py}` (other wave's scope);
* `docs/figures.md:144` mentions it as a delivered script (documentation,
  not a claim).

## 5. Gates

| gate | exit | note |
|---|---|---|
| `cd lean && lake build holographic_bridge` (after the decide batch) | **0** | `✔ [2/4] Built holographic_bridge (5.9s)` |
| `cd lean && lake build holographic_bridge` (after the style pass) | **0** | `✔ [2/4] Built holographic_bridge (6.3s)` |
| `lake env leanchecker holographic_bridge` (final olean) | **0** | 122 s, silent; §1.1 |
| `lake env leanchecker-paranoid holographic_bridge` (final olean) | **0** | silent, same module resolution |
| `lake env lean axiom_probe.lean` | **0** | §1.2, 54 lines |
| `pnpm run validate` (capped 6 G, tree of the branch) | **0** | selfcitations → parity → counts → inventory → manifest → csl → `type-check` → `test:build` (47 tests, 45 pass, 0 fail, 2 skipped) → `verify:py` (76 passed, 1 deselected, 3.4 s) → `verify:lean` (`Build completed successfully (4 jobs)`) |
| `pnpm run validate` (re-run after the report commits) | **0** | the final gate on the merged branch state; recorded in the commit that lands this report |

## 6. Open rows

| # | row | options | recommendation |
|---|---|---|---|
| O1 | `corners_glued_235` would close with `decide` under `set_option maxRecDepth 1000000` (measured 4.6 s); `corners_unit_only_235` still fails (maxHeartbeats at 22 s) | keep both `native_decide` (done) / raise `maxRecDepth` for one or both | leave as is; the option change is a red line of 05-kkgt's `PRF-001` unless the author asks for it |
| O2 | the one check `lean_espejo_puente.py` owns and nothing else does: `3.14159 < π < 3.14160` | one-line test in `tests/` (out of scope here) / a CIT-wave citation check / drop with the name | add the single assertion in the `tests/` wave, then drop the script's name everywhere |
| O3 | the three `lean_espejo_puente.py` mentions (header L11, `main.tex:320`, `main_en.tex:318`) | drop the name / re-point it at the suite | author's call; the duplication proof is §4 |

---

## Related documents

- `docs/reports/20261220_LEAN-001_scaffold_naming_comments_and_build.md` —
  the wave that produced this file (and its open row L1, which §4 answers).
- `docs/reports/20261220_VER-001_verification_scripts_ported_to_pytest.md`
  §5 and §7 — the earlier duplication reading this report refines.
- `docs/reports/20261117_PRF-001_lean_build_performance.md` (05-kkgt) —
  the family's `#print axioms` gate and its red lines.
