# Lean wave of 12-holographic-bridge: scaffold, naming normalization, comment translation and the build gate

| Field | Value |
|---|---|
| **id** | `LEAN-001` |
| **title** | Lean wave of 12-holographic-bridge: scaffold, naming normalization, comment translation and the build gate |
| **status** | applied |
| **date** | 2026-12-20 |
| **version** | 1.0 |

**Scope.** Repository `12-holographic-bridge`, branch `wave/12-lean` (five
commits on top of `c41d2bd`, merged `--no-ff`). The wave scaffolds `lean/`
from the converged sibling shape, renames the delivered module and its naming
space to snake_case English, translates the module's comments to English, and
propagates the two printed renames into both manuscripts. It does not touch
the mathematics (every proposition is invariant), the figure pipeline, the
citation layer, or the dated reports under `docs/reports/`, which stay
snapshots of their moment.

## 1. As-delivered vs post-wave `lake build`

| state | command | result |
|---|---|---|
| as delivered (no project) | `cd lean && lake build` | **exit 1** — `error: [root]: no configuration file with a supported extension: …/lakefile.lean …/lakefile.toml` |
| as delivered, standalone | `lean lean/GeometriaPuente.lean` | **no exit**: killed at 900 s (SIGKILL), output buffered, nothing printed |
| delivered bytes at the family pin | `lean lean/holographic_bridge.lean` (pinned `leanprover/lean4:v4.36.0-rc2`) | **non-terminating**, killed at 120 s; line-buffered run prints the census below first |
| after `fix(lean)` | `lake build` | **exit 0** — `✔ [2/4] Built holographic_bridge (3.3s)` / `Build completed successfully (4 jobs)` |
| after the naming wave | `lake build` | **exit 0** — `Build completed successfully (4 jobs)` (3.3 s) |
| after the comment translation (final) | `lake build` | **exit 0** — `✔ [2/4] Built holographic_bridge (2.0s)` / `Build completed successfully (4 jobs)` |

The as-delivered census at the pinned toolchain (the file never reached its
end, so the last two defects were found by compiling the file in contiguous
line ranges):

| # | site | defect | repair |
|---|---|---|---|
| 1 | L97, L136, L170 | `Invalid field 'bind' … The environment does not contain List.bind` (removed from core) | `List.flatMap` — `closure`, `hex_ball_37`, `fano_seven` |
| 2 | L210, L213, L215 (4 occurrences) | `Invalid field 'enum' … does not contain List.enum` (removed from core) | `List.zipIdx`, whose pair is `(element, index)` rather than `(index, element)`, so the projections and patterns adapt (`minor`, `det`, `subDiag`); the computations are unchanged |
| 3 | L136 | `Application type mismatch: List.range 13 has type List Nat but is expected to have type List Int` — the ascription `(i : Int)` forces the lambda binder to `Int` | binders annotated `fun i : Nat =>` / `fun j : Nat =>`; proposition unchanged |
| 4 | L288 | parse error `unexpected token '='; expected ':=', 'where' or '|'` — `X \|>.all f = true` fails because `\|>` binds tighter than `=` | receiver parenthesised, `.all` applied directly; proposition unchanged |
| 5 | L276–277 | `native_decide` on `floor_phi_pow_formula` does not terminate (killed at 100 s, 120 s and 150 s on that declaration alone) | tactic `decide`, which closes it in 0 s — kernel-only, no `Lean.ofReduceBool` |

Cascades of those defects (L98 `eraseDups`, the `native_decide` "contains
errors" messages at L99/L137/L170/L217) disappeared with their causes.

Declaration census before and after the wave, identical: **54 theorems,
51 defs, 1 abbrev, 1 structure, 6 namespaces, 0 `sorry`**; file 309 lines.

## 2. Rename map (old → new, every entity)

28 entities: the file, the 6 namespaces, 21 declarations.

**File (scaffold commit):**

| old | new |
|---|---|
| `lean/GeometriaPuente.lean` | `lean/holographic_bridge.lean` |

**Namespaces (6)** — `structure Zphi` and `namespace Zphi` move together:

| old | new | why |
|---|---|---|
| `Zphi` | `z_phi` | CamelCase → snake_case (ℤ[φ]) |
| `F5` | `f5` | CamelCase → snake_case (𝔽₅) |
| `Cierres` | `closings` | Spanish → English |
| `Diamante` | `diamond` | Spanish → English |
| `Estado` | `state` | Spanish → English |
| `Exacto` | `exact_arithmetic` | Spanish → English (the Part II section: exact arithmetic in ℤ[√5]) |

**Declarations (21):**

| old | new | | old | new |
|---|---|---|---|---|
| `phiInv` | `phi_inv` | | `cuspsUpTo` | `cusps_up_to` |
| `traceIntegral` | `trace_integral` | | `ltSqrt5` | `lt_sqrt5` |
| `isSquare` | `is_square` | | `ltPhiPow` | `lt_phi_pow` |
| `P1` | `p1` | | `floorPhiPow` | `floor_phi_pow` |
| `T` | `t` | | `isFloor` | `is_floor` |
| `S` | `s` | | `cmaxWith` | `cmax_with` |
| `Cat` | `cat` | | `addF` | `add_f` |
| `asList` | `as_list` | | `mckayDims` | `mckay_dims` |
| `psl2F5_order` | `psl2_f5_order` | | `mckayAdj` | `mckay_adj` |
| `matVec` | `mat_vec` | | `leftMul` | `left_mul` |
| `subDiag` | `sub_diag` | | | |

Scope note: local binders and mathematical variables (`M`, `N`, `P`, `Q`,
`σ`, `φ`, …) are not declaration names and are untouched — they are the
manuscript's own notation. Every rename rewrites only references to the
renamed entity, so no proposition changed; each reference was re-read in its
statement context before the edit, and `lake build` stayed green after each
layer.

## 3. Propagation into non-Lean files

Grep of all 28 old names across `*.lean *.tex *.json *.py *.md *.ts *.bib`
(excluding `node_modules/`, `.venv/`, `build/` and the dated `docs/reports/`):

| class | sites | disposition |
|---|---|---|
| witness id `psl2F5_order` → `psl2_f5_order` | **2** (`main.tex:1284`, `main_en.tex:1282`, escaped as `psl2\_f5\_order`) | renamed in the same commit as the Lean entity |
| file name `GeometriaPuente.lean` → `holographic_bridge.lean` | **2** (`main.tex:320`, `main_en.tex:318`, escaped as `holographic\_bridge.lean`) | renamed in the scaffold commit that moved the file |
| other 42 of the 43 recorded witness ids | **0** | none of them is owned by a renamed entity (all were already snake_case) |
| `addFormats` / `addFile` in `scripts/**` | 4+4 | substring false positives of `addF`, not Lean names |
| `Estados`, `Exacto`, `diamantes` (Spanish prose) in `scripts/figures/palacio/reproduce_hcp_v1.py` | 3 | the delivered generator's own comments — author's script, untouched |
| `F_5`, `PSL2(F5)`, `Cat`, `T`, `S` in the manuscripts and in the delivered generator | many | mathematical notation, not Lean names — legitimate residues |

Ledgers regenerated after the rename:

- `pnpm run witness:inventory` → the non-standard-id row went from
  **2 occurrences over 1 distinct** (`psl2F5\_order` ×2) to **0**, and the
  id list line disappeared; `inventory:check` (inside `validate`) exit 0.
- `pnpm run counts` → no drift (`docs/counts.md` and every marked region
  already up to date; this repository declares no measured Lean counter).

Rendered evidence (`pdftotext -layout` against the artifacts of the parent
commit): the Spanish PDF moved **3 line pairs** — the page-1 development id,
the file-name sentence, and the printed witness id — and the English PDF the
same 3 hunks. Nothing else in either text layer changed.

## 4. Lean tooling

- **Installed by hand: nothing.** `elan` 4.5.0 (`36ddaff58 2026-11-30`) was
  already at `~/.elan/bin` with the family toolchain
  `leanprover/lean4:v4.36.0-rc2` present; that directory is not on `PATH`, so
  every gate run prefixed `PATH=$HOME/.elan/bin:$PATH` and `lake`/`lean`
  resolved the pinned toolchain from `lean-toolchain`.
- One artifact was fetched automatically: the first `lake build` probe, run
  *before* the scaffold existed, fell back to elan's default toolchain and
  downloaded `leanprover/lean4:v4.37.1` into `~/.elan/toolchains/`. It is not
  used by any gate (the repository pins `v4.36.0-rc2`).
- `lean/` scaffolding follows the converged sibling shape:
  `lean-toolchain` byte-identical across 02/03/05/08 (sha256
  `11c697ae…`), `lake-manifest.json` identical to 05/08 (sha256 `addd5d19…`),
  `lakefile.toml` modelled on 05/08 (same `leanOptions` block, same mathlib
  rev `a8754b1…`) with this repository's own package name and library target.
  `lean/.lake/packages` is a symlink to `05-kkgt`'s prebuilt package tree —
  the `08-sp-clock` precedent — so no `lake update`, no fetch and no 8 GB
  copy happened; `.lake` stays gitignored.

## 5. Gates

| gate | exit | note |
|---|---|---|
| `lake build` (as delivered, no project) | 1 | no configuration file — the before state |
| `lake build` (delivered bytes at the pin) | n/a | non-terminating: killed at 120 s with the §1 census printed |
| `lake build` (branch tip) | **0** | `Build completed successfully (4 jobs)`, 2.0 s |
| `pnpm run validate` (branch tip) | **0** | selfcitations:check → parity → counts:check → inventory:check → manifest:check → csl:check → type-check → test:build (47 tests, 45 pass, 0 fail, 2 skipped) → verify:py (skipped, F7) → verify:lean (lake, 4 jobs) |
| `pnpm run build` (branch tip) | **0** | 3 versioned PDFs + `checksums.txt` (3 rows), memory-capped under Docker |
| `pnpm run counts` | 0 | no drift |
| `pnpm run witness:inventory` + `inventory:check` | 0 | non-standard id parts **0** |

Comment-translation invariants (asserted by the applier before it wrote):
comment-stripped code sha256 `e106b44f5badc2d16e6b24d0a6f99dac3c9c41e60c7a904abdeecf8e60e241fb`
before and after (byte-identical), 309 lines, 66 comment blocks, 87 comment
lines, declaration counts unchanged; 61 of the 66 spans carried Spanish and
were translated 1:1 per span (the other 5 are language-neutral formulas); the
final sweep found 0 Spanish accented characters and 0 Spanish vocabulary
words in the comments.

## 6. Open rows

| # | row | what it decides / options | recommendation |
|---|---|---|---|
| L1 | `lean_espejo_puente.py`, named by the module header and by both manuscripts as the exact-arithmetic checker, is not in the tree | whether the family ports it as a test (cost: re-deriving the `by decide` arithmetic) or the manuscript drops the name | leave with the author; the kernel already checks every statement here |
| L2 | `tests/` still absent, so the id-coverage test that would resolve witness ids to declarations does not exist in this repository (`inventory:check` lints id *form* only) | the suite wave (6) closes this | keep on the wave-6 list |
| L3 | The two statement-site repairs of §1 (items 3 and 4) touched statement *syntax* — binder annotation and parenthesisation — with the propositions unchanged | confirm the repairs read as intended | reviewed here; flagged so the author sees exactly what moved |
| L4 | Spanish remains in the manuscript's own `\texttt` labels (`diamante_e8`, `cierre_puente`, …) and in the delivered figure generator's comments | manuscript prose and the author's script are out of this wave's scope | leave; a prose/translation wave owns the manuscript |
| L5 | Dated reports still quote the pre-wave state (`SCF-001` calls the module unwired, `WIT-001` quotes `namespace F5` and `psl2F5_order`) | reports are snapshots and are never edited to follow progress | leave |

---

## Related documents

- `references/lean-naming-normalization.md` and
  `references/lean-comment-translation.md` of the `omega-pcf-paper-repos`
  skill — the binding references this wave executed.
- `docs/witness-contract.md` §6 — the witness id grammar whose
  non-standard row this wave drove to 0.
- `docs/reports/20261220_WIT-001_tier_to_witness_site_by_site.md` — the
  census that recorded `psl2F5_order` as the one non-conformant id.
