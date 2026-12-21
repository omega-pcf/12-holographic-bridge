# Witness inventory — 12-holographic-bridge

> **GENERATED** — `pnpm run witness:inventory` (`scripts/tasks/witness-inventory.ts`) rewrites
> this file from the working tree; `pnpm run inventory:check` (inside `validate`) fails with
> a diff when it drifts. Do not edit by hand.

Measured over the tracked manuscript sources (`main.tex`, `main_en.tex` and `src/**/*.tex`) — 2 files. TeX comments (a line whose first non-space character is `%`) and the lines that *define* a counted macro are excluded; nothing here is copied from an older document. The form taxonomy is the one of `docs/witness-contract.md` §6.1.

## Marks

| form | count |
|---|--:|
| own-line `\witness[ids]{P}` | 0 |
| own-line `\witness[ids]{N}` | 0 |
| own-line `\witness{P}` (bare) | 0 |
| own-line `\witness{N}` (bare) | 2 |
| inline `\witness[ids]{P}` | 36 |
| inline `\witness[ids]{N}` | 0 |
| inline `\witness{P}` (bare) | 2 |
| inline `\witness{N}` (bare) | 0 |
| `\witness[\testref{…}]{N}` marks | 0 |

Ids carried by `N` marks: **0 ids over 0 distinct**.

## Decoration and accounting macros

| macro | occurrences in the manuscript |
|---|--:|
| `\LeanInline` | 0 |
| `\LeanStar` | 0 |
| `\LeanTally` | 0 |
| `\LeanCW` | 0 |
| `\leanline` | 0 |
| `\code` | 0 |
| `\testref` | 2 |
| `\witness` | 42 |
| `\witnessblock` | 0 |

## Gates measured here

| gate | result |
|---|---|
| citation-key lint (no key, no `\cite` inside a tag) | **0 failures** |
| stars (`\LeanStar` body uses) | **0** |
| `Tier` column in a table | **0** |
| `pending(D7)` markers | **0** |
| `\witness[…]` id parts that are neither a `\testref`, a snake_case id nor a qualified declaration | **2** |
| open sites (`(open;`) | **0** |

`\witness[…]` ids that are neither a `\testref`, a snake_case id nor a namespace-qualified declaration (2 occurrences, 1 distinct):

- `psl2F5\_order` ×2

## Per-file marks

| file | `\witness` marks |
|---|--:|
| `main.tex` | 20 |
| `main_en.tex` | 20 |

Re-generate with `pnpm run witness:inventory`; a hand-edited figure is a defect.
