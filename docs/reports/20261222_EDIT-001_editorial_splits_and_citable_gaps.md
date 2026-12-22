# Editorial splits and citable gaps: the p19, p:seisraiz and p12 marks split, the two register-backed gaps converted to `[P] in~\cite{}`, `M_PCF_eq_pi_div_eps0` qualified

| Field | Value |
|---|---|
| **id** | `EDIT-001` |
| **title** | Editorial splits and citable gaps of 12-holographic-bridge |
| **status** | applied — 43 open gap rows per file, one register record missing for the author |
| **date** | 2026-12-22 |
| **version** | 1.0 |
| **repository** | `12-holographic-bridge` at `wave/12-editorial-splits` (from `main` = `564ff4c`) |

**Scope.** The A2a / A2b / A5 rulings of 2026-12-22, executed in
`main.tex` and `main_en.tex` and recorded in `docs/handover.md`. The
marks are split so each sub-claim carries exactly what is honestly its
own, no id is invented anywhere, and a citable gap becomes
`[P] in~\cite{key}` only where `citation.csl.json` actually holds a
record that carries the claim. The report does not touch `lean/`,
`docs/figures.md`, `package.json`, `CITATION.cff`, `.zenodo.json` or
`README.md` — those belong to the parallel waves.

---

## 1. Per-site before / after

Every row is stated for both files: the site is `main.tex` /
`main_en.tex`, and the two were edited in lockstep (ES first, EN then
verified independently).

| row | site (ES / EN) | before | after |
|--:|---|---|---|
| 39 | `p19` — 1476 / 1475 | one class-pure `\witness{P}` after the third rule, covering all three rules | **split.** `\witness[corners\_unit\_only\_235]{P}` on clause 1 (`$\{d+1:d\mid4\}=\{2,3,5\}$`), the id `p10` already quotes; a class-pure `\witness{P}` at the end of rule 3 (`$12+1$`), covering rules 2 and 3. The 54 `theorem`s were re-read for `8=2\cdot4` and `13=12+1`: **no exact-arithmetic statement of either exists** (`half_cube_128`, `coxeter_rings`, `lambda_e8_sq` are other facts about 8), so no id was placed there |
| 35 | `p12` — 1409 / 1408 | one class-pure `\witness{P}` + one `N` carrying both Leech testrefs, after the claim | **split.** `\witness{P}` (class-pure) + `N[\testref{test_the_leech_lattice_is_even_unimodular_of_rank_twenty_four}]` sit with the lattice properties (`par, unimodular, rango 24, sin norma 2`), and `N[\testref{test_the_leech_vector_counts}]` sits with `196\,560`. Both testrefs survive; the trailing own-mark line is gone |
| 19 | `p:seisraiz` — 800 / 798 | item (1) carried `M\_PCF\_eq\_pi\_div\_eps0`; items (2)–(4) covered by one class-pure mark | **A5 only; no split warranted.** The three items were read one by one against the 54 `theorem`s: (2) is triangular-bit geometry attributed to Props. `p:orbifold`/`p:cristal` by `\ref`; (3) is the `6\sqrt3` hexagon area — the corpus has no area/covolume statement (`hex_ball_37` counts nodes, `hex_growth` the hex numbers); (4) is `e^{i\varepsilon_0M}=-1` identified with the eigenvalue of `S^2=(ST)^3=-I`, a consequence of `\varepsilon_0M=\pi` that item (1)'s tag already carries and an identification the item attributes to Prop. `p:orbifold`. **No declaration carries any of the three, so the class-pure mark stays and no id was invented.** What changed here is the id of item (1): `PaperS2.M\_PCF\_eq\_pi\_div\_eps0` in both files (the EN's legacy `\allowbreak{}` inside that id went with it) |
| 10 | `p7` — 576 / 574 | `(Morton 1967~\cite{morton1967}). \witness{P}` | **cite placed.** `(Morton 1967). \witness{P}~in~\cite{morton1967}` — the register holds `morton1967`, *Symmetric products of the circle*, the work the sentence itself names as the source of the bundle and its monodromy. The prose keeps the name, the key moves to the mark; the mathematics is byte-identical and the key's first appearance stays on the same line, so the bibliography does not renumber |
| 12 | `p:orbifold` — 634 / 632 | `…Kogelnik--Li~\cite{kogelnik1966}). \witness{P}` | **cite placed.** `…Kogelnik--Li). \witness{P}~in~\cite{kogelnik1966}` — the register holds `kogelnik1966`, *Laser Beams and Resonators*, the work the sentence already attributes the `ABCD` stability condition `\lvert A+D\rvert<2` to. Same move, same guarantees as row 10 |
| 1 | `(D7)` — 348 / 346 | class-pure `\witness{P}` on the series identity at `z(-1)` | **withheld.** `citation.csl.json` holds 37 records and none is an analysis source that carries `\sum_{k\ge0}\varphi^{-k}/k!=e^{1/\varphi}` — the family preprints are about zeta values, the Hilbert–Pólya plane and celestial holography; the rest are group theory, lattices, trees, continued fractions and modular functions. **No key invented, no record added** (records are verified separately); the mark stays class-pure and the missing record is a row for the author (handover, author row 8) |

**Mirror invariant.** Measured after the edit: both files carry the
**same 119-call `\witness` sequence in the same `(class, ids)` order**
(116 non-comment marks each, the census's own count) and the **same
62-key `\cite` order** — the ES/EN structural identity the parity gate
depends on holds.

## 2. Census delta

| measure | before (`564ff4c`) | after |
|---|--:|--:|
| open gap rows per file (handover `## Gaps`) | 45 | **43** (rows 10 and 12 closed by the cite form) |
| open gap rows, both files | 90 | 86 |
| bare `\witness{P}` marks per file (mechanical) | 46 | 46 — unchanged by design: the citable form is still a bare `\witness{P}` set beside its `\cite`; 46 = 45 gap rows + the gloss mark of the *Marcas* paragraph |
| `\witness` marks per file | 114 | 116 (the two splits each add one mark) |
| inline `\witness[ids]{P}` (both files) | 44 | 46 |
| inline `\witness[ids]{N}` (both files) | 90 | 92 |
| `N` marks whose ids are all `\testref` | 90 | 92 |
| **non-standard id parts** | **2** | **0** |
| `\cite` tokens per file | 62 | 62 (both conversions *move* a key, neither adds one) |

`pnpm run counts` and `pnpm run witness:inventory` were re-run; the
ledgers are regenerated from the working tree, not typed.

## 3. Gates

| gate | result |
|---|---|
| `pnpm run validate` (capped `MemoryMax=6G`, `timeout --signal=KILL`) | **exit 0** — `selfcitations:check`, `parity`, `counts:check`, `inventory:check`, `manifest:check`, `csl:check` (37 items, 0/0), `type-check`, `test:build` (47/47), `verify:py` (77 passed, 1 deselected), `verify:lean` (`Build completed successfully`) |
| `pnpm run build` (capped `MemoryMax=6G`) | **exit 0**, log gate `grep -c '^!'` = **0** — `build/bridge-v0.2.0.pdf`, `build/bridge_en-v0.2.0.pdf`, `build/merged-v0.2.0.pdf` (85 pages, byte-stable), `checksums.txt` (3 rows) |

Rendered check (`pdftotext`, both PDFs): `{2,3,5} P[corners_unit_only_235]; …
12 + 1 [P].`, `(Morton 1967). [P] in [28]`, `Kogelnik–Li). [P] in [25]`,
`… sin norma 2 [P], verificado numéricamente N[…twenty_four], y con
196 560 de norma 4 N[…vector_counts]: es Leech.`, and
`P[epsilon0_from_projection, PaperS2.M_PCF_eq_pi_div_eps0] in [18]` —
the same five sites in the EN.

## 4. Open rows

1. **Row 1 (D7) — a register record is missing.** The series identity
   at `z(-1)` has no source in `citation.csl.json`; no key was invented
   and no record was added. Closes when the author names the source and
   the record passes the usual verification, then the mark becomes
   `[P] in~\cite{<key>}`.
2. **Row 19 (`p:seisraiz` items 2–4)** — no declaration carries the
   triangular-bit geometry, the `6\sqrt3` hexagon area or the
   `e^{i\varepsilon_0M}=-1` identification; the class-pure mark stays.
3. **Row 35 (`p12`)** — the lattice itself still has no declaration;
   only the `196\,560` count is suite-witnessed.
4. **Row 39 (`p19`)** — rules 2 and 3 (`8=2\cdot4`, `13=12+1`) still
   have no declaration.
5. **Rows 2–9, 11, 13–18, 20–34, 36–38, 40–45** — untouched by this
   wave, still open as mapped by WIT-003.

---

## Related documents

- `docs/witness-contract.md` §6.1 (the class-pure mark), §6.5 rules 1–5 (one claim one tag, the citation outside the tag, the standard `[P] in~\cite{key}` form), §6.3 (placement is prose).
- `docs/handover.md` §Gaps — the 45 rows this wave re-scoped, and §Rows left to the author 1, 6 and 8.
- `docs/citations.md` §9 — the 37 records and the addressing layer.
