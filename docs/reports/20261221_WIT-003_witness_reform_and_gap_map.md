# WIT-003 — the delivered marks reformed to the family standard, and the 45 bare `P` mapped as gaps

| Field | Value |
|---|---|
| **id** | `WIT-003` |
| **title** | Wave 5 of 12-holographic-bridge: every delivered `\tier{P}` converted to the `\witness` body form, the adjacent double-marks separated, the `L` class labels and the superseded script names removed, the `Lean:` accounting line folded into a tag, the central hedges fixed, the ledgers regenerated and the 45 unverifiable `P` sites mapped row by row in `docs/handover.md` |
| **status** | applied — 45 gaps mapped per file (§3), four rows left to the author (§7) |
| **date** | 2026-12-21 |
| **version** | 1.0 |

Scope: `/run/media/aficio/Media/dev/12-holographic-bridge`, branch
`wave/12-witness-reform` cut from `ab24bb8`, local commits only, no push.
The order was the 09-hcp witness standard applied to this manuscript:
read every mark site in context, resolve the 45 bare `[P]` per file into
verified ids or mapped gaps by content-level matching against the 54
`theorem`s of `lean/holographic_bridge.lean`, eliminate the adjacent
double-marks, the Lean-accounting duplications and the stale script-name
parentheticals, kill every `L` class label including the *Tabla de
estado*, fix the mathematical hedging, regenerate the ledgers, `validate`
0 and `build` 0, then the report and the gaps section of
`docs/handover.md`.

## 1. Method — the commands behind every number

```text
grep -c '\\tier{P}' main.tex main_en.tex          # 45 / 45 before, 0 / 0 after
python3 (this wave's edit script)                  # one pass, both files, idempotent
pnpm run counts                                    # docs/counts.md + the marked regions
pnpm run witness:inventory                         # docs/generated/witness-inventory.md
timeout --signal=KILL 580 systemd-run --user --scope --quiet -p MemoryMax=6G pnpm run validate
sg docker -c "… MemoryMax=6G pnpm run build"        # the docker group, see §6
python3 (census probes)                            # adjacency, L labels, script names, hedges
```

Every count below was re-measured from the working tree after the edits;
nothing is inherited from an earlier report. The two manuscripts mirror
each other, so **every count in this report is per file** unless the row
says *both files*.

## 2. What changed

| # | change | per file | contract |
|--:|---|--:|---|
| 1 | `\tier{P}` → `\witness{P}` (45) with `\leavevmode` at the 7 sites where TeX was in vertical mode, so the render stays inline exactly as delivered | 45 converted, 0 left | §6.1: one body form, every site is `\witness`; §6.12 |
| 2 | adjacent `P`/`N` double-marks separated by a clause (`… \witness{P}, verificado numéricamente \witness[\testref{…}]{N}` / `…, checked numerically …`) | 43 separated, 0 left | §6.5 rule 1: no two tags are ever adjacent; a clause separates them, each tag keeps its class |
| 3 | superseded script-name parentheticals removed — 10 tag-adjacent `(\texttt{rho\_k\_e8})`, `(\texttt{diamante\_e8})`, `(\texttt{anillo\_densifica})`, `(\texttt{icosaedro\_e8\_monstruo})` and 3 whole `Calculado/Computed (…)` sentences | 13 removed, 0 left | §6.5 rule 9: the id routes the reader, the script is SUPERSEDED-NOT-CARRIED |
| 4 | `p:monstruo`'s `Lean:` accounting line folded into the tag it should have been: `\witness[leech\_to\_monster, leech\_min\_pairs]{P}` (both names exist in the corpus); its *Tabla* row moves `[L, N]` → `[P, N]` | 1 folded, 1 left | §6.1: every internal name lives inside the tag; closes WIT-001 open row 3 |
| 5 | the eliminated `L` class removed from the *Tabla de estado* class labels: 46 `\textbf{[…]}` cells rewritten (`[P, L, N]`→`[P, N]`, `[P, L]`→`[P]`, `[L, N]`→`[N]`) | 46 cells, `L` left 0 | §6.9 / WD-03: `L` and `R` were eliminated; class labels are retired in tables |
| 6 | the gloss's superseded script list and its `lean_espejo_puente.py` claim replaced by the suite/kernel wording the standard uses | 1 sentence each file | §6.5 rule 6: the gloss defines the classes and nothing else; rule 9 |
| 7 | the hedging pass (§5) | 1 (ES) / 2 (EN) | style guide §9: the hedging formula replaces the evidence with a posture |

Prose touches, both files: **97** = 86 clause insertions + 6 sentence
trims + 2 gloss rewrites + 3 de-hedges. Everything else in the table is
mechanical (macro, label or name substitution) and changed no sentence.

## 3. The 45 gaps — mapped, not invented

Each of the 45 bare `[P]` per file was re-read against the 54 `theorem`s
of `lean/holographic_bridge.lean` (the corpus is checked by its kernel
under the pinned toolchain; the inventory's *non-standard id parts* gate
stays **0**). **None of the 45 has a declaration that carries its claim**
— the corpus holds equalities and counts over $\mathbb N$, $\mathbb Z$,
$\mathbb Z[\varphi]$, $\mathbb Z[\sqrt5]$ and $\mathbb F_5$, and the
marked claims are analysis, geometry and lattice material. So all 45 were
resolved the second way of the order: **as mapped gaps**.

The mark itself does not move: `\witness{P}` prints the class-pure `[P]`
and **no id is invented** (§6.1). The mapping — one row per gap, with
the site in both files, the claim, why no declaration carries it and what
would close it — is `docs/handover.md` §Gaps, 45 rows, 90 sites across
the two mirrors.

Three rows deserve the author's eye:

* **`p19` (1476/1475)** — rule 1 of the three, $\{d+1:d\mid4\}=\{2,3,5\}$,
  *is* declared as `corners_unit_only_235`, already quoted at `p10`;
  rules 2 and 3 are not, and the mark sits after all three. Split the mark
  and one gap closes with no Lean at all.
* **`p12` (1409/1408)** — `leech_min_pairs` and `leech_to_monster` are
  arithmetic identities; they are now quoted where they belong, in
  `p:monstruo`'s new tag (row 4 above), and the Leech *lattice* claim
  stays a gap.
* **`p:seisraiz` (800/798)** — the sentence already names the two Lean
  declarations of the cited CW6 (`M8_epsilon0_from_projection`,
  `M_PCF_eq_pi_div_eps0`, which exist in
  `03-crystalline-worldsheet/lean/CW6_complete_v2.lean`), but inside the
  citation's parenthesis. Contract §6.5 puts an external name in a tag
  beside its citation (`\witness[name]{P}~in~\cite{CW6}`); rewriting a
  citation sentence is statement-guarded, so it waits for a GO (§7).

The verdicts of WIT-002 §3 were re-derived here from the corpus rather
than copied; they agree, and the reasons are recorded in the handover
rows.

## 4. Census — measured before and after, per file

| measure | before | after |
|---|--:|--:|
| `\tier{P}` (the delivered bare mark) | **45** | **0** |
| `\witness{P}` class-pure (gloss + mapped gaps) | 1 | **46** |
| `\witness[ids]{P}` | 20 | **21** |
| `\witness[ids]{N}` | 45 | 45 |
| adjacent `P`\|`N` tag pairs | 43 | **0** |
| `L` class labels in the *Tabla de estado* | 46 cells | **0** |
| superseded script-name parentheticals | 13 | **0** |
| `Lean:` accounting lines | 1 | **0** (folded into a tag) |
| occurrences of the word `Lean` | 4 | 3 |

Generated ledger after regeneration (`pnpm run witness:inventory`):

```text
own-line \witness{N} (bare) 2 | inline \witness[ids]{P} 42 | inline \witness[ids]{N} 90
inline \witness{P} (bare) 92 | \witness[\testref{…}]{N} marks 90
ids carried by N marks 118 over 53 distinct | \witness 228 | \testref 120
non-standard id parts 0 | citation-key lint 0 failures | stars 0 | Tier columns 0
per-file marks: main.tex 113, main_en.tex 113
```

WIT-002's ledger, for the delta: `\witness` 136 → 228, per-file marks
67 → 113, inline `\witness[ids]{P}` 40 → 42, inline bare `\witness{P}`
2 → 92 (both files together).

## 5. The hedging pass

Word lists run over both manuscripts, comments excluded (the full list:
*parece, creemos, probable, posible, quizás, tal vez, se cree, supone,
supuestamente, seguramente, habría, podría, debería, en principio,
aproximad, aparente, sugier, se diría, sin duda, evidentemente,
obviamente, se espera, pareciera, coincide, concuerda, se sabe, es
conocido, clásico, conjetur, sospech, in principle, arguably,
presumably, apparently, it seems, it appears, we believe, one could,
should be, would suggest, consistent with, no está claro, por demostrar,
afirmamos, se dice, cabe, conviene, queda, tiende, puede, can be, we may,
it may, tends to*). What the scan found:

1. **ES** `El resultado de nuestro proyecto puede describirse … con $K$`
   → `se describe … con $K$`; **EN** `can be described` → `is described`
   — the hedge sat on the statement of the paper's result.
2. **EN** `and it can be read in every dimension` → `and it is read in
   every dimension` — the Spanish is already assertive (`se lee en cada
   dimensión`), so this was a hedged translation of a statement.
3. Everything else the scan returned was **not** hedging: `tiende a`
   (a limit, the mathematics), `se puede tomar u,v` / `we may take`
   (permission to choose, standard), `es decir`, `aparece`, `hace
   posible`, `se cumple`, and the motivating question of the Discussion
   (`nos preguntamos si … podría estar limitando` / `might be limiting`),
   which is a question, not a claim.

Three fixes, nothing else hedged a statement.

## 6. Gates — literal outputs

```text
$ pnpm run counts
counts ✓ docs/counts.md and every marked region already up to date.
COUNTS_EXIT=0

$ pnpm run witness:inventory
witness:inventory ✓ docs/generated/witness-inventory.md rewritten from the working tree.
INV_EXIT=0

$ timeout --signal=KILL 580 systemd-run --user --scope --quiet -p MemoryMax=6G pnpm run validate
ℹ tests 47   ℹ pass 45   ℹ fail 0   ℹ skipped 2
76 passed, 1 deselected in 2.99s
Build completed successfully (4 jobs).
VALIDATE_EXIT=0

$ sg docker -c "… MemoryMax=6G pnpm run build"
✓ Compiled build/bridge-v0.1.0.pdf with SOURCE_DATE_EPOCH=…
✓ Compiled build/bridge_en-v0.1.0.pdf with SOURCE_DATE_EPOCH=…
✓ Merged 2 artifact(s) into build/merged-v0.1.0.pdf (85 pages, byte-stable)
✓ Generated checksums.txt (3 row(s))
✅ Build completed successfully for v0.1.0
BUILD_EXIT=0
```

Docker note: this session's tool filter allows `sg docker -c` (it
auto-approved), so the build ran exactly as the family brief specifies;
`id` shows `aficio` outside the `docker` group, which is why the plain
`pnpm run build` fails with `permission denied … docker.sock` and the
group switch is required.

Log gate: `grep -c '^!'` = **0** in `build/main.log` and
`build/main_en.log`; no `LaTeX Error` and no `Undefined control sequence`
in either log.

Overfull boxes measured in this build: `main.log` **13** (largest
56.2 pt), `main_en.log` **1** (the 89.7 pt `\vbox` on the `fig1819c`
page that WIT-002 open row 2 already records). WIT-002 measured 15 and 2
on the same command, and 9 and 0 on its pre-wave baseline: this wave
reduced the count, none fails a gate, and the residue is the paragraph
reflow of WIT-002's row 2 — re-setting the author's proposition
paragraphs stays the author's call.

## 7. Open rows

1. **The 45 gaps** (`docs/handover.md` §Gaps, rows 1–45). Each closes
   with a declaration in `lean/holographic_bridge.lean`, or with the
   author's decision to write `[P] in~\cite{…}` where an external source
   carries the claim (rows 1, 10, 12 are citation-shaped already).
2. **`p:seisraiz`'s external names** (handover row 19) still print inside
   the citation; the contract's form is a tag beside it. Statement-
   guarded, needs a GO.
3. **The figure parentheticals** `(\texttt{fig00})` … `(\texttt{fig26})`
   and `(\texttt{\_fig\_densifica})` were kept: they name figures, not
   superseded scripts, and rule 9 governs a filename *inside a tag*.
   WIT-002's open row 3 named four scripts; those four are gone.
4. **`p19`'s split** (§3) closes one gap without Lean.
5. **Overfull boxes** (§6): 13 / 1, none gate-failing; the fix is
   re-setting the proposition paragraphs or moving a float — the
   author's call, as in WIT-002 open row 2.
6. **`docs/handover.md` is a new document at the `docs/` root** and is
   therefore tied to this repository's state, which `docs/README.md`
   sends to `docs/reports/`. It sits at the root because the order asked
   for it there; it is indexed in `docs/README.md` and every row of it
   cites the report that produced it.

## Related documents

- `docs/handover.md` — the gaps: 45 rows, one per unverifiable `P` site.
- `docs/witness-contract.md` §6 — the standard applied (§6.1 one body
  form, §6.5 rules 1/3/6/9, §6.9 the alphabet without `L`, §6.12).
- `docs/reports/20261220_WIT-002_deferred_sites_resolve_against_the_suite.md`
  — the audit whose 45 deferrals this wave re-verified and mapped.
- `docs/reports/20261220_WIT-001_tier_to_witness_site_by_site.md` —
  open rows 2 and 3, both closed here.
- `docs/generated/witness-inventory.md` — the generated census, rewritten
  by this wave.
