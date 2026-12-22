# LEAN-003: the two `native_decide` keepers of 12-holographic-bridge, closed by the kernel

| Field | Value |
|---|---|
| **id** | `LEAN-003` |
| **title** | LEAN-003: the two `native_decide` keepers of 12-holographic-bridge, closed by the kernel |
| **status** | applied — two rows left open in §8 |
| **date** | 2026-12-22 |
| **version** | 1.0 |

**Scope.** Repository `12-holographic-bridge`, branch `wave/12-lean-native-decide`
(two commits on top of `564ff4c`, merged `--no-ff`). Everything here is
`lean/holographic_bridge.lean`, `docs/figures.md` and this report: the A3
removal of the two stale `lean_espejo_puente.py` mentions, and the A4
investigation of whether `corners_unit_only_235` and `corners_glued_235` —
LEAN-002's two surviving `native_decide` uses — can be closed without
`native_decide`, proposition byte-identical. The manuscripts, `package.json`
and the other parallel-wave files are untouched. Because a parallel wave had
checked its own branch out of the shared working tree mid-wave, all of this
wave's builds ran in a detached `git worktree` of
`wave/12-lean-native-decide` (moved to a path whose basename is
`12-holographic-bridge`, since `witness-inventory` titles its output from the
directory name); the shared tree was never switched.

## 1. What each keeper certifies (manuscript context)

| theorem | manuscript site | what it certifies |
|---|---|---|
| `corners_unit_only_235` | Prop. p10 *En 5 termina el cierre aritmético de las esquinas* (`main.tex:1251`), witness `\witness[corners_unit_only_235]{P}` *hasta n = 2000*; also cited by Prop. p17 (`main.tex:1352`, *n ≤ 20*) | for non-square `n`, `λₙ` is a unit iff `tr λₙ = 2 + 4/(n−1)` is an integer iff `(n−1) ∣ 4`, hence only `n ∈ {2,3,5}` — the sweep `range 2000` is the finite certificate of that `iff` in the direction the witness claims |
| `corners_glued_235` | Prop. p:235 *Las esquinas que se pegan con los primos de E₈* (`main.tex:1364`), witness `\witness[corners_glued_235]{P}` (*n < 70* in the test) | the non-square `n ≤ 26` whose solenoid uses only the primes `2,3,5` — i.e. `dₙ = (n−1)/gcd(4,n−1)` is `{2,3,5}`-smooth — are exactly `2,3,5,6,7,10,11,13,17,19,21,26`; the first dimension needing another prime is `n = 8` (it needs the `7`), the sentence the proposition builds on |

**What the "235" in the names means:** the primes `2, 3, 5` themselves —
`corners_unit_only_235` (the ratio is a unit only at `n = 2,3,5`) and
`corners_glued_235` (the corners glue exactly at the `{2,3,5}`-smooth
conductors, the primes of `ℚ(ζ₃₀)`). Neither count is a length or a bound: it
is the prime set of the statement.

## 2. The sibling tactic diet on analogous bounded facts

All ten sibling corpora under `/run/media/aficio/Media/dev/` were read (never
edited). Counts are textual (`native_decide` / `by decide` / `omega`):

| sibling | native_decide | decide | omega | relevant precedent |
|---|---:|---:|---:|---|
| `02-odd-zeta` | 13 | 896 | 593 | `set_option maxHeartbeats 1000000 in` for the Frobenius over GF(p²) (twice); `set_option maxRecDepth 10000/100000` kept *inside namespaces* so it does not leak |
| `03-crystalline-worldsheet` | 1 | 39 | 56 | **the closest precedent:** `set_option maxRecDepth 8000 in decide` closes `interval_uniqueness`, a `filter` over a `flatMap` of three `range`s (4896 triples), commented *«Closed by KERNEL-LEVEL `decide` (maxRecDepth 8000; 4896 triples): no `native_decide`, no suppression»* |
| `05-kkgt` | 0 | 1 | 11 | `set_option maxRecDepth 100000 in` scoped over one theorem (`pisano_orders`); its `PRF-001` is the red line that made LEAN-002 reject option changes |
| `04-mersenne-cr` | 15 | 12 | 25 | still carries its `native_decide` uses (not attempted there) |
| `01-hilbert-polya` | 0 | 17 | 9 | kernel-only |
| `08-sp-clock` | 0 | 0 | 1 | kernel-only |
| `10-graph-ontology` | 0 | 0 | 0 | kernel-only |
| `06-law-instrument`, `07-rep-wh`, `11-ledger` | — | — | — | no `lean/` tree |

**Conclusion of the survey:** for a bounded `filter … = list` fact the family
has exactly two proven routes — plain `decide` when the computation is shallow
(the rule LEAN-002 applied to its 22 conversions), and a *scoped*
`set_option maxRecDepth` around a kernel `decide` (`03-crystalline`,
`05-kkgt`). No sibling has a route that closes a genuinely deep predicate by
lemma factoring alone; and no sibling refactors a definition to make `decide`
fit. The scoped-option route was measured here (§3.2, route S2) and rejected
as the primary answer because it changes the options — LEAN-002 O1 recorded
that as `05-kkgt`'s `PRF-001` red line — while leaving the >1200-deep
computation in place.

## 3. Decision table, per keeper

| keeper | routes tried | measurements | verdict |
|---|---|---|---|
| `corners_unit_only_235` | S1 plain `decide` on the original sweep; S2 `omega` (LEAN-002); S3 raise options (LEAN-002); **S4 arithmetic lemma + `take`/`drop` truncation + `decide` on `range 6` (this wave)** | S1 fails at the default `maxRecDepth` **512** (`Init/Prelude.lean:4988`) — `(List.range 600).length = 600` alone fails while `range 27` passes, so `range 2000` is already over budget before the predicate runs; LEAN-002: `maxRecDepth 1000000` still dies at `maxHeartbeats` after **22 s**; S2 fails (list goal); S4 closes at default limits, whole proof file wall **1.3 s** | **closed by the kernel** — proposition byte-identical, no options, no `native_decide` |
| `corners_glued_235` | G1 plain `decide`; G2 `omega` (LEAN-002); **G3 per-element `have`s + list assembly**; **G4 split `range 27` into answer + complement**; **G5 scoped `set_option maxRecDepth` (sibling route)**; **G6 refactor `smooth235` to a fuel recursion + equivalence lemmas + plain `decide` (this wave, implemented)** | G1 fails at 512; a *single* `smooth235 (dn 26) = true` fails at `maxRecDepth` **600, 700, 800, 1000 and 1200** — the cost is structural (three `range 40` `foldl` stages nested inside each other's `let`s; even `smooth235 1` fails, one isolated foldl passes), so G3 is impossible at the default (every per-element fact needs the same >1200 evaluation) and G4 inherits it; G5 closes at **2000** (fails at 1000; LEAN-002: 1000000 → **4.6 s**) but changes the options; G6 closes at the default 512, whole proof file wall **1.3 s** | **closed by the kernel** — proposition byte-identical; `smooth235` refactored, the equivalence to the original folds machine-proved (`strip_eq_foldl`, `smooth235_eq`) |

### 3.1 `corners_unit_only_235` — route S4

The mathematics of Prop. p10 *is* the proof: `trace_integral n = (4 % (n−1) == 0)`,
so with `n ≥ 2` we get `(n−1) ∣ 4` (`Nat.dvd_of_mod_eq_zero`), hence
`n − 1 ≤ 4` (`Nat.le_of_dvd`) and `n ≤ 5`; four `omega`-visible cases leave
`n ∈ {2,3,5}` (`n = 4` dies on `4 % 3`). That is the new lemma
`trace_integral_only_235`, and it makes the `is_square` conjunct irrelevant
below 6: `corners_pred_lt_six` says the sweep predicate cannot hold at
`n ≥ 6`. The proof then never evaluates `range 2000`:

* `← List.take_append_drop 6` splits the sweep into a head and a tail;
* `List.take_range` truncates the head to `range 6` (a rewrite — `min 6 2000`
  is closed by `decide`, no big list is built);
* `List.range_eq_range'` + `List.drop_range'` turn the tail into
  `range' 6 1994`, and `List.filter_eq_nil_iff` + `List.mem_range'` +
  `corners_pred_lt_six` show it filters to `[]` (`6 ≤ a` vs `a < 6`);
* `filter … (range 6) = [2,3,5]` is a plain `decide` (6 elements, `is_square`
  over ranges ≤ 7 — depth ≈ 30).

Why this matters structurally: the original failure was never the predicate —
it was `List.range`'s accumulator loop (`Init/Data/List/Basic.lean:2094`,
`loop (n+1) acc = loop n (n::acc)`, depth `n`) against a default
`maxRecDepth` of **512**. Any proof that *computes* `range 2000` dies; the
truncation avoids computing it at all.

### 3.2 `corners_glued_235` — routes G3–G6

Here the range is small (`range 27`, depth 27 — passes) and the predicate is
the blocker. Profiling, in order:

* one `(List.range 40).foldl (fun x _ => if x % 2 == 0 then x / 2 else x) m`:
  **passes** at 512;
* `smooth235 1`, `smooth235 25`, `smooth235 (dn 26)`: **fail** at 512 — and
  `smooth235 (dn 26)` still fails at `maxRecDepth` 600/700/800/1000/**1200**.
  The cost is input-independent and comes from the shape of the definition:
  the three stages are `let`-bound, so the kernel reduces stage 3 *while*
  stage 2 *while* stage 1 is being forced — the depths add (≈3 × 40 `foldl`
  frames × the per-step `mod`/`div` reduction) instead of running one after
  another;
* consequence for G3: no `have : smooth235 (dn n) = … := by decide` can exist
  at the default limit, so no assembly proof can exist either; G4 (splitting
  `range 27` into the answer plus the excluded elements) dies on the same
  per-element evaluation, and `range 27 = ans ++ exc` is not even an equality
  (the concatenation is not sorted — measured `decide` reports it *false*);
* G5 (scoped `set_option maxRecDepth 2000 in decide`) was measured working
  (fails at 1000, passes at 2000 and 4000) — one line, `03-crystalline`'s
  exact precedent — but it changes the options (the `PRF-001` red line LEAN-002
  recorded) and leaves a >1200-deep computation in the corpus;
* G6 (implemented): `smooth235` is refactored from the three `range 40`
  folds to the fuel recursion

  ```lean
  def strip (k fuel : Nat) (x : Nat) : Nat :=
    match fuel with
    | 0 => x
    | fuel + 1 => if x % k == 0 then strip k fuel (x / k) else x
  ```

  with the same `let` structure (`strip 2 40`, `strip 3 40`, `strip 5 40`).
  Early exit is *exactly* the fold: once `k ∤ x` the fold's remaining steps
  are no-ops, and `fuel = 40` is the same cap the fold had — so the functions
  agree on **all** inputs, and the agreement is machine-proved, not argued:
  `strip_eq_foldl` (induction on the fuel; `strip_of_not_div` for the
  early-exit case; `foldl_range_succ` and `foldl_ignore` to move the `foldl`
  across `range (s+1)` — a `foldl` with `fun x _ => g x` only sees the list's
  length), with `smooth235_eq` recording the pre-refactor form as the
  specification of the new definition. On the statement's inputs (`dₙ ≤ 25`)
  each stage stops after ≤ 4 divisions, the kernel depth of one predicate
  evaluation drops from >1200 to ≈100, and the whole
  `filter (range 27) = [12 elements]` closes with plain `decide` at the
  default `maxRecDepth` 512.

**Honest note on G6's cost:** it is the only route that touches a definition.
The proposition is byte-identical (verified by extraction: all 54 original
theorem statements are unchanged, §4), the definition's *meaning* is unchanged
(proved), and the alternative routes either change the options (G5) or cannot
exist at the default limits (G3, G4). The operator's instruction — restructure
the intermediate boolean so the kernel's `decide` closes it — is exactly what
G6 does.

## 4. What changed in `lean/holographic_bridge.lean`

* **census:** 54 → **61 theorems** (the 7 new helpers:
  `trace_integral_only_235`, `corners_pred_lt_six`, `strip_of_not_div`,
  `foldl_ignore`, `foldl_range_succ`, `strip_eq_foldl`, `smooth235_eq`),
  51 → **52 defs** (`strip`), 0 `sorry`, **0 `native_decide` uses**
  (textual occurrences of `native_decide`: 1 — the trust note).
* **propositions:** unchanged. Every one of the original 54 theorem statements
  extracts byte-identically against `d3878ad`; `corners_unit_only_235` and
  `corners_glued_235` in particular are byte-identical (statement-side diff
  empty; only their `:= by` proofs moved).
* **header:** the tactic list now reads *proved with `decide` or `omega`*; the
  LEAN-002 trust note is replaced by a LEAN-003 note recording how the last two
  conversions close (no statement rests on trusted code generation).
* **witnesses:** the ids `corners_unit_only_235` and `corners_glued_235` are
  untouched, so `witness-inventory` and both manuscripts are unaffected
  (`inventory:check` 0).

## 5. Axiom probe, before and after

Instrument: `import holographic_bridge` + `#print axioms` on all 54 original
theorems (namespaces resolved), run as `lake env lean <probe>`; exit 0 both
times, 0 unknown identifiers both times. Files:
`12-axiom_before.txt` / `12-axiom_after.txt` (session scratch).

**Before** (state of `d3878ad`): 45 theorems *does not depend on any axioms*,
7 on `[propext]` / `[propext, Quot.sound]` / `[propext, Classical.choice,
Quot.sound]`, and:

```
'corners_unit_only_235' depends on axioms: [corners_unit_only_235._native.native_decide.ax_1_1]
'corners_glued_235' depends on axioms: [corners_glued_235._native.native_decide.ax_1_1]
```

**After** (`fab621e`): 46 *does not depend on any axioms* — now including
`corners_glued_235` — 8 on the standard trio, and:

```
'corners_unit_only_235' depends on axioms: [propext, Classical.choice, Quot.sound]
```

`corners_glued_235` no longer appears in the non-empty list at all. **The two
`_native.native_decide.ax_1_1` axioms are gone: 2 → 0.** No `sorryAx`
anywhere. `corners_unit_only_235` now rests on the same
`propext`/`Quot.sound`/`Classical.choice` trio as `f5.cat_order_five` and six
others (its proof uses `simp`/`rcases`/`omega`) — the family's accepted
kernel-standard set, not a new kind of trust.

## 6. A3 — the two stale `lean_espejo_puente.py` mentions

1. **`lean/holographic_bridge.lean` module header (was line 11).** Removed:
   *«Every statement is checked with exact arithmetic in
   `lean_espejo_puente.py`.»* — false since CIT-002's π test closed O2 (the
   suite owns the arithmetic checks; the kernel checks the corpus at build).
   The header now says only what is true: *«Every statement is checked by the
   Lean kernel when this file is built.»* The rest of the header (the
   `decide`/`omega` line, the `check with` line, the trust note) is intact and
   updated (§4).
2. **`docs/figures.md` (the *What is not wired* inventory).** The zip's
   13-file enumeration keeps the script's name — it *is* in the zip — but now
   carries the superseded-not-carried verdict: *«`lean_espejo_puente.py`, the
   latter superseded and not carried: the Lean corpus and the test suite own
   those checks [VER-001](…)»*.

After this wave no `lean_espejo_puente.py` mention remains outside dated
reports (the manuscripts' two were already removed by WIT-003); the remaining
mentions are historical snapshots in `docs/reports/` and the row in
`docs/handover.md` (§8, row 1).

## 7. Gates

| gate | exit | note |
|---|---|---|
| `cd lean && lake build holographic_bridge` (after A3) | **0** | 5.2 s |
| `cd lean && lake build holographic_bridge` (after the keepers) | **0** | `✔ [2/4] Built holographic_bridge (4.2s)` |
| `lake env leanchecker holographic_bridge` (final olean) | **0** | 114 s, silent (LEAN-002 measured 122 s on its build) |
| `lake env lean <axiom probe>` before / after | **0** / **0** | §5 |
| `pnpm run validate` (capped 6 G, branch tree) | **0** | selfcitations → parity → counts → inventory → manifest → csl → `type-check` → `test:build` (47/47) → `verify:py` (77 passed, 1 deselected, 2.6 s) → `verify:lean` (Build completed successfully); wall 14.3 s |
| `pnpm run validate` (re-run after this report's commit) | **0** | the final gate on the branch state; recorded in the commit that lands this report |
| proof-file probe (`12-probe4.lean`: all 7 helpers + both proofs) | **0** | wall 1.3 s at default options |

One validation incident, recorded for the family: the first `validate` run
failed `inventory:check` with a *one-line* drift — `# Witness inventory —
12-wt` vs `— 12-holographic-bridge` — because `witness-inventory` titles its
output from the working directory's basename and the temporary worktree was
named `12-wt`. Renaming the worktree to end in `12-holographic-bridge`
resolved it; no generated file was hand-edited.

## 8. Open rows

| # | row | owner / options |
|---|---|---|
| 1 | `docs/handover.md` row 2 still records LEAN-002 O3 (the two `lean_espejo_puente.py` mentions) as open with *«author's call»*. Both mentions are now removed (§6), and the manuscript side was already cleaned by WIT-003. | `docs/handover.md` is outside this wave's scope — its next wave closes the row citing this report |
| 2 | `smooth235_eq` keeps the pre-refactor form (the three `range 40` folds) in the file as the specification of `smooth235`. It is 5 lines of legacy text in an otherwise core-only file. | author's call: keep (recommended — it is what makes the refactor checkable in-file) or drop it and cite this §3.2 instead |

Closed by this wave: **LEAN-002 O1** (both keepers, §3) and **O3** (both
mentions, §6). **O2** was already closed by CIT-002's π test.

---

## Related documents

- `docs/reports/20261221_LEAN-002_native_decide_axiom_and_style_audit.md` — the audit whose two keepers and open rows this wave resolves.
- `docs/reports/20261221_CIT-002_addressing_layer_by_reading.md` — closed O2, which made the header claim in §6 removable.
- `docs/reports/20261220_VER-001_verification_scripts_ported_to_pytest.md` §5 — the duplication verdict behind the `figures.md` wording in §6.
- `docs/reports/20261117_PRF-001_lean_build_performance.md` (05-kkgt) — the option-change red line that ruled out route G5 as the primary answer.
