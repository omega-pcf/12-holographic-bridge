# TYP-001 — the Overfull census 13/1 → 0/0, and the 89.7 pt vbox attributed to the wrong figure

| Field | Value |
|---|---|
| **id** | `TYP-001` |
| **title** | Typography wave of 12-holographic-bridge: the post-WIT-003 Overfull census taken page by page, the 89.7 pt `main_en` `\vbox` traced to the page that really carries it (the `fig22` + `fig24` floats, not `fig1819c`) and closed with one float-placement parameter, the Spanish manuscript given the `\emergencystretch` its English counterpart was delivered with, a zero-width break hint in the one box no break could reach, 13 `Overfull \hbox` + 1 `Overfull \vbox` → **0 and 0**, with a word-level `pdftotext` proof that nothing was written, deleted or re-symbolised |
| **status** | applied — `build` 0, log gate `^!` = 0 in both logs, `validate` 0, census 0/0; three findings left as open rows (§8) |
| **date** | 2026-12-22 |
| **version** | 1.0 |

Scope: `/run/media/aficio/Media/dev/12-holographic-bridge`, branch
`wave/12-typography` cut from `main` (`e45373d`), local commits only, no push,
no tags. Edits confined to `main.tex`, `main_en.tex`, this report and the
`docs/reports/README.md` index row; `scripts/figures/*` and `images/*` are
**byte-untouched** (§3 explains why the generator was not the lever), and the
other wave's untracked `20261222_PORT-001_docker_preflight_phase1.md` plus its
pending `README.md` row were left alone.

## 1. Method — the commands behind every number

```text
python3 <census probe>  build/main.log build/main_en.log     # every Overfull/Underfull, page-tracked
pdfimages -list build/bridge_en-v0.2.0.pdf                   # which plate sits on which page
pdftotext -bbox / -layout  (pages 28-32)                     # line x/y extents, the off-sheet caption
python3 <margins probe>  images/fig*.png                     # ink bbox: how much paper is croppable
python3 <word proof>     before_*.txt after2_*.txt           # seq + character-bag equivalence
timeout --signal=KILL 900 systemd-run --user --scope --quiet -p MemoryMax=6G pnpm run build     # EXIT=0
timeout --signal=KILL 900 systemd-run --user --scope --quiet -p MemoryMax=6G pnpm run validate  # EXIT=0
grep -c '^!' build/main.log build/main_en.log                # 0 / 0
```

Page numbers in the census are the page being built when TeX reported the box
(last shipped `[n]` marker + 1), cross-checked against `pdfimages -list` and
`pdftotext -bbox` on the rendered PDF.

## 2. Baseline census (before) — 13 in `main.log`, 1 in `main_en.log`

| # | log | page | size (pt) | `main.tex` lines | cause |
|---|--:|--:|--:|---|---|
| 1 | 978 | 7 | 7.760 | 479–480 | Lemma 3.4 statement ending in `P` / `N[test_cassini_identity_holds_below_35]` — a long unbreakable `tt` id at the paragraph end |
| 2 | 1006 | 8 | **56.163** | 537–540 | Prop. p1(3) area item: the line carrying `$\angle(F^sv_0,(\gold,1))\,\gold^{2s}\to\gold^{-1}$` |
| 3 | 1027 | 10 | 31.642 | 571–572 | Prop. 3.9 head shares its first line with the display-opening text |
| 4 | 1082 | 15 | **30.972** | 789–793 | Prop. 3.21 head + the CW6 item's first line: `$\varepsilon_0=\pi_{\mathrm{PCF}}(\sin\tfrac\pi6,\log\gold,\pi)=\mu\lVert P\rVert\log\gold/3$` — the box that survived the first fix (§4.2) |
| 5 | 1132 | 18 | 1.125 | 898–900 | tensor-basis item (math-dense line) |
| 6 | 1159 | 20 | 5.602 | 977–983 | icosian-units paragraph, `tt` id `test_the_step_is_a_polynomial_in_the_order_twenty_isometry` |
| 7 | 1193 | 23 | 3.213 | 1085–1086 | corollary witness line, `tt` id `test_multiplication_by_phi_is_not_an_isometry_of_e8` |
| 8 | 1202 | 24 | 4.287 | 1125–1127 | the $E_8$ dimension item |
| 9 | 1243 | 29 | **49.258** | 1282–1284 | Prop. 3.41 tail: the ten-id `P[…]` list followed by the two-id `N[…]` list |
| 10 | 1299 | 35 | 1.709 | 1505–1507 | witness line `test_the_periodic_orbits_are_the_phi_norms` |
| 11 | 1308 | 36 | 9.973 | 1534–1536 | the proof's closing (a)–(g) reference list |
| 12 | 1317 | 37 | 6.437 | 1592–1593 | the `k=5` / `n=4` item |
| 13 | 1326 | 37 | 3.234 | 1632–1633 | the proof's closing 1D–5D line |

`main_en.log`: **1** box — `Overfull \vbox (89.72292pt too high) has occurred
while \output is active`, log line 1248, page **30**.

Also counted, because the fix trades against them: **Underfull** boxes, before
`main.log` **8** / `main_en.log` **16**, after **15** / **15** (§5).

**The named 33.5 pt `p1` defect paragraph does not exist in this baseline.**
`grep -n '33.5' build/main.log build/main_en.log` returns nothing in either
log; at the `p1` site (`main.tex:511–512` today, `506–507` before the preamble
line) TeX now reports `Underfull \hbox (badness 10000)` — the `\sloppy`
wrapper WIT-002 left there turned the old overfull into a loose line. WIT-002's
open row 2 is therefore half stale: the hbox is gone, only the vbox was real.

## 3. The 89.7 pt vbox: which page, which figure, and why the generator was not the lever

**The operator's premise (and WIT-002/WIT-003's rows) name "the page that
carries `fig1819c`". That attribution is wrong in this build.** Evidence:

* `build/main_en.log` ships `fig1819c_garganta_cubos_corte.png` on page
  **28** (`[28 <./images_en/fig1819c_garganta_cubos_corte.png (PNG copy)>]`,
  log line 1217); `pdfimages -list` puts object 551 on page 28 too.
* The overfull is reported *between* `[29]` and `[30 <./images_en/fig22_…
  > <./images_en/fig24_…>]` — it is page **30**, and page 30's shipout names
  `fig22_cadena_cerrada.png` (Figure 21) and `fig24_anillo_densifica.png`
  (Figure 22).
* `pdftotext -bbox` on page 30 measures the sheet exactly: text starts at
  y = 70.87 pt, the two image boxes are 278.91 pt + 249.36 pt, and the last
  caption line sits at y = 774…784 against a text bottom limit of 721.13 pt —
  content = 650.27 pt (`\textheight`, letter + 2.5 cm margins) + 89.72 pt.
  The Figure 22 caption was literally running off the bottom of the sheet: the
  baseline PDF's extracted text stops at *"…the stroke becomes"* and never
  prints *"thinner. Plate 34 … (fig24)"* anywhere.

**The generator exists** — `scripts/figures/figuras_puente.py` (delivered
driver, `@register`-free `FIGS` list) wired into
`scripts/figures/generators/puente.py` (`@register` registry, `_PLATES`
routing, `pnpm run generate:figures`). `fig1819c` comes from
`fig_pares()` → `_junta("fig18c_…", "fig19_…", "fig1819c_…")`; `fig24` has its
own entry with real layout parameters (`W,H=3180,1680`, `pos=[(420+780*(i%4),
470+800*(i//4)) …]`, `Rs=360`); `fig22` is a Palacio plate copied verbatim by
`laminas_palacio()`.

**Why no generator change was made** — three measured reasons:

1. **`fig1819c` is not on the overflowing page** (above). Reshaping it cannot
   move a box that lives on page 30.
2. **Neither plate on page 30 has croppable paper.** Ink-bbox measurement of
   the delivered PNGs: `fig24` 3180×1680 with 16 px of paper top and bottom,
   `fig22` 4400×2600 with 21 px, `fig1819c` 4478×2440 with 30 px — the frames
   sit on the edge. Trimming the canvas buys at most ~1 % of the height
   (~3 pt), against a 89.7 pt deficit.
3. **A layout change would falsify the author's captions.** `fig24`'s caption
   says *"in two rows of four"* and `fig22`'s says *"Top, from right to left …
   Bottom, from left to right"* — both describe the internal arrangement.
   Collapsing `fig24` to one row would save ~175 pt and make the delivered
   sentence false; the caption is author prose this wave may not touch.

The cheapest lever that does not touch a word, a symbol or a drawing is the
float's own placement parameter.

## 4. The three edits

### 4.1 `main.tex` — `\setlength{\emergencystretch}{3em}` in the preamble

The Spanish manuscript was delivered **without** the emergency stretch its
English counterpart already carries (`main_en.tex:35`, present since the
scaffold commit `618d6ba` — both files arrived that way). Emergency stretch
does not shrink a line; it lets TeX accept a looser break instead of the
overfull one, which is exactly the defect class of rows 1–3 and 5–13: every
one of those boxes was a *break-choice* overfull where a fitting break existed
but its badness was above tolerance. One line, mirroring the sibling file,
same length, same position.

**Result: 13 → 1.** The only box left was #4, at an identical 30.97157 pt —
i.e. a box with *no* acceptable alternative break at all.

### 4.2 `main.tex` — one zero-width `\allowbreak` in the CW6 formula

`pdftotext -bbox` on page 15 measured the overfull line to the point:
x = 70.9 … 572.0 against a right edge of 541.13 (30.87 pt past). The line
carries the proposition head (70.9–347.1), the item label (369.5), "CW6
deriva" (382.9–438.6) and the whole formula to the second `=` (441.4–572.0).
The break after that `=` is what TeX had taken; every earlier break was either
too short (after the first `=`: x = 462.7 → 80 pt of stretch needed, more than
3 em of emergency stretch can give) or still too wide (after `π)`: 489.6 pt).
The comma after `$\tfrac\pi6$` (x = 519.9) is the only earlier point whose
line — 449 pt, 22 pt of stretch needed — fits inside 3 em.

The hint is inserted as `\allowbreak` inside the inline formula: zero width,
no glyph, no symbol, no sign of a relation moved. **Result: 1 → 0.**

### 4.3 `main_en.tex` — the `fig24` float `[H]` → `[!htbp]`

`[H]` (the `float` package's "here, absolutely") pinned the 365 pt
image+caption box to its source position, which was the page the `fig22` float
had already taken; with `!htbp` TeX may defer it. Measured effect:
`fig24` (object 578) moved from page **30** to page **31**, `fig22` stays on
30, both captions now fit on their sheets, and the page counts are unchanged
(42 / 43 / 85 merged). Drawing, `width=1\textwidth` and caption untouched;
a four-line comment in the source records the measurement.

## 5. Census after

| file | Overfull before | Overfull after | Underfull before | Underfull after | pages |
|---|--:|--:|--:|--:|--:|
| `build/main.log` (ES) | **13** | **0** | 8 | 15 | 42 (unchanged) |
| `build/main_en.log` (EN) | **1** | **0** | 16 | 15 | 43 (unchanged) |
| worst box remaining | 56.16 pt | **0.00 pt** | | | merged 85 (unchanged) |

The Underfull rise (ES 8 → 15) is the direct trade of §4.1: lines that used to
overrun the margin are now set loose instead. No gate counts Underfull boxes;
the loosest sites are named in §8 row 2 in case the author prefers to re-set
them by hand.

## 6. Gates

| gate | exit | note |
|---|--:|---|
| `pnpm run build` (docker, `MemoryMax=6G`) | **0** | `build/bridge-v0.2.0.pdf`, `bridge_en-v0.2.0.pdf`, `merged-v0.2.0.pdf` (85 pages, byte-stable), `checksums.txt` 3 rows |
| log gate `grep -c '^!'` | **0** / **0** | `build/main.log`, `build/main_en.log`; no `Float too large`, no undefined ref/cite in the final rounds (the build's own §4 gate passed, hence exit 0) |
| `pnpm run validate` (`MemoryMax=6G`) | **0** | `selfcitations:check`, `parity`, `counts:check` (`images.files=26`), `inventory:check`, `manifest:check` (52 shared files), `csl:check`, `type-check`, `test:build`, `verify:py` (77 passed), `verify:lean` (4 jobs) |
| text equivalence (§7) | **0** | ES: identical character stream; EN: no character removed |

## 7. Word-identity proof (`pdftotext`, before vs after)

The `git diff` itself carries no rendered token — four `%` comment lines, one
`\setlength`, one `[H]`→`[!htbp]`, one `\allowbreak`. The PDFs confirm it:

* **Spanish (`before_es.txt` vs `after2_es.txt`)**: after stripping whitespace
  and the hyphens LaTeX inserts at line breaks, the two extractions are the
  **same 98,684 characters** — nothing added, removed or altered. The 27
  sequence-level differences are all break positions, e.g.
  `N[test_cassini_identity_ holds_below_35]` → `N[test_cassini_ identity_holds_below_35]`,
  `poten cias;` → `potencias;`, and two pdftotext reading-order artefacts
  (a `√` and a `,` pulled across a line break).
* **English (`before_en.txt` vs `after2_en.txt`)**: **no character is missing
  from the after text**; the only additions are the caption tail the baseline
  could not print — `thinner. Plate 34 of the Palace [20], generated by its
  code (_fig_densifica) with the levels σ = 3, . . . , 10 and a stronger
  background. (fig24)` (0 occurrences of *"stronger background"* before, 1
  after; the before text stops at *"the stroke becomes"*). That is the defect
  being removed, not a text change.
* The build-injected version token (`v0.2.0-dev@<sha>`) differs on every run
  by construction and is excluded from both comparisons.

## 8. Open rows

1. **WIT-002 open row 2 and WIT-003 §6 still record the 89.7 pt `\vbox` as
   "the page that carries `fig1819c`"** — disproved here (§3): the page is
   `main_en` 30, carrying the `fig22` and `fig24` floats; `fig1819c` ships on
   28. Those are other waves' reports and were not edited; their owners should
   correct the attribution so the next wave does not reshape the wrong plate.
2. **15 Underfull boxes in `main.log`** (8 before) — the loose-line side of
   the emergency-stretch trade. No gate counts them and no line overruns the
   margin; if the author wants them re-set by hand, the sites are the same
   witness-mark paragraphs (`main.tex:511–512`, `723`, `976`, `987–993`,
   `1025`, `1095–1096`, `1200–1201`, `1235`, `1292–1294`, `1339`,
   `1515–1517`, …). Re-setting prose is the author's call.
3. **No generator change was made, by diagnosis rather than by omission** (§3).
   If the operator still wants a canvas iteration, the only honest candidates
   are `fig24`'s row spacing (`Rs`, `pos`, `H` in `fig24()` — ~15 pt of height
   available before the two rows collide) or the Palacio plate `fig22` itself;
   neither reaches 90 pt without contradicting a delivered caption, so the
   float parameter was used instead.

---

*Measured with the working tree at the commits below; every figure re-read
after the final build, nothing inherited from an earlier report.*
