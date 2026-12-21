# Citation wave of 12-holographic-bridge: 37 records, registry verification, biblatex port

| Field | Value |
|---|---|
| **id** | `CIT-001` |
| **title** | Citation wave of 12-holographic-bridge: 37 records, registry verification, biblatex port |
| **status** | applied |
| **date** | 2026-12-20 |
| **version** | 1.0 |
| **repository** | `12-holographic-bridge` at the wave head of `wave/12-citations` |

**Scope.** The citation wave that (a) authors the 37 delivered references as
`citation.csl.json` records, each verified against its register through the
documented Q7 registry-verification process (donsetch as the fetch transport
against Crossref/DataCite, publisher pages as the artefact), (b) ports both
manuscripts' delivered `itemize` bibliography to the family biblatex print
form, and (c) regenerates `CITATION.cff`, `.zenodo.json` and
`src/bibliography.bib` — closing the `SCF-001` D-g build red. It adds no
`\cite` to either manuscript: WHERE each work is cited is the principal
author's editorial call (§Author row). Two pre-existing `Float too large`
sites that blocked the first compile are attributed and fixed here (§Float
gate); no other prose, figure or Lean surface is touched.

## Wave shape

- **Input:** the delivered `Referencias`/`References` list — one
  `\begin{itemize}` of exactly 37 `\item` entries per manuscript, ES and EN
  the same 37 works (34 byte-identical, 3 differing only in language glue,
  measured at scaffold). Extraction: a regex split on `\\item(?![a-zA-Z])`
  after the section heading, header chunk dropped — 37 in each file.
- **Reuse scan** over the siblings' `citation.csl.json` (1 642 records): 11
  reuse seeds adopted (4 family self-citations by DOI; `Serre1980`,
  `EffrosShen1980`, `Klein1884`, `Hatcher`, `CS03`, `ConwaySloane` and the
  two celestial-holography records from `09-hcp`), each re-checked against the
  register before adoption — a sibling body is triage, never source.
- **Types:** book 12, article-journal 19, article (family preprints) 4,
  chapter 1, motion_picture 1. `csl:check --strict`: **37 items, 0 errors,
  0 warnings**.
- **DOI split:** 28 records with a DOI (24 Crossref, 4 DataCite), 9 with none
  (pre-DOI books, the 1980 JOT article, the film) — each of the 9 carries the
  closed negative-search clause and names its rejected candidate where one
  exists (Rolfsen, Klein, FLM).
- **Rendered:** each artifact prints all 37 entries (`\nocite{*}` +
  `\printbibliography[heading=none]`), last index `[37]` present in both
  PDFs, 37 `Registry check` clauses, 31 DOI strings in the text = 28 record
  DOIs + the 3 surrogate DOIs carried in notes, 0 `Missing character` lines.

## Method (the Q7 registry-verification pass)

1. **Resolve the identifier.** `10.5281/…` at DataCite, every other `10.x` at
   Crossref, fetched with `donsetch fetch --max-chars 400000 <api-url>` (the
   fetch transport; raw JSON saved under the wave's scratch).
2. **No DOI → three named routes:** Crossref bibliographic query, DataCite
   title query, `donsetch search` as the second path; plus the register the
   era asks for — OpenLibrary for the pre-1990 books, the Journal of Operator
   Theory archive (`mathjournals.org`, vol. 4 no. 2, pp. 201–210) for the
   1980 JOT article, IMDb (`tt0060834`) for the 1966 short. A candidate counts
   only when title AND year match; the rejected candidates are recorded in the
   record's own `note`.
3. **Compare field by field** — title wording, author families in order,
   `issued` year, venue, volume/issue/page with the family's kept conventions
   (JHEP: issue in `volume`, article number in `page`), type through the
   closed Crossref→CSL map. Case and punctuation are representation.
4. **Artefact over register** where the two disagree: the IUMJ page settles
   the Effros–Shen title and page range that Crossref's deposit drops.
5. **Embed the evidence** — every record carries exactly one
   `Registry check: <Authority>, 2026-12-20; <verdict>.` clause (26
   `fields match`, 9 `no DOI record (negative title search)`, 2
   `discrepancy reported (CIT-001)`).

## Pass-1 per-row table (the wave's verification)

Authority URLs are the ones fetched; `DataCite` rows are the family
self-citations verified against the family record (no external double-check
beyond the DOI, per the self-citation doctrine).

| # | id | work | DOI | authority | verdict | discrepancy / note |
|---|---|---|---|---|---|---|
| 1 | `gonzalez26hcp` | The holographic celestial palace (Palacio celeste v2) | 10.5281/zenodo.25304931 | https://api.datacite.org/dois/10.5281%2Fzenodo.25304931 | VERIFIED (family) | bibitem gives a short title and no author/year; the deposit's title and creator order are authority, bibitem form kept in `note` |
| 2 | `gonzalez25hp` | Hilbert–Pólya Operator … (HPPS) | 10.5281/zenodo.17619486 | https://api.datacite.org/dois/10.5281%2Fzenodo.17619486 | VERIFIED (family) | deposit title is longer than the bibitem's; sibling body reused |
| 3 | `gonzalez26oddzeta` | Odd Zeta Values from Pentagonal 𝔽₁-Descent (F1) | 10.5281/zenodo.19492791 | https://api.datacite.org/dois/10.5281%2Fzenodo.19492791 | VERIFIED (family) | **discrepancy**: deposit title adds `: a Λ-structure on ℤ[φ], the character χ₅, and the zeta function`; the short title is the family-converged body (6 siblings, `02` CIT-004 precedent) |
| 4 | `busemann1955` | The Geometry of Geodesics | — | https://openlibrary.org/search.json?q=The+Geometry+of+Geodesics+Busemann ; Crossref + DataCite negative | VERIFIED | first published Methuen 1948 (record notes it); no DOI exists |
| 5 | `connes1994` | Noncommutative Geometry | — | https://openlibrary.org/search.json?q=Noncommutative+Geometry+Connes ; Crossref + DataCite negative | VERIFIED | sibling `01/connes95` carries issued 1995 (the paperback printing) — divergence reported, not propagated |
| 6 | `conway1983` | Automorphism group of the 26-dim even unimodular Lorentzian lattice | 10.1016/0021-8693(83)90025-x | https://api.crossref.org/works/10.1016%2F0021-8693%2883%2990025-x | VERIFIED | J. Algebra 80(1) 159–163 matches the bibitem |
| 7 | `conwaysloane1999` | Sphere Packings, Lattices and Groups | 10.1007/978-1-4757-6568-7 | https://api.crossref.org/works/10.1007%2F978-1-4757-6568-7 | VERIFIED | register year 1999 = the bibitem's 3rd ed.; sibling `03/ConwaySloane` pairs the same DOI with issued 1988 — divergence reported |
| 8 | `coxeter1973` | Regular Polytopes | — | https://openlibrary.org/search.json?q=Regular+Polytopes+Coxeter ; Crossref + DataCite negative | VERIFIED | Dover 1973; first published Methuen 1948 |
| 9 | `effrosshen1980` | Approximately finite C∗-algebras and continued fractions | 10.1512/iumj.1980.29.29013 | https://api.crossref.org/works/10.1512%2Fiumj.1980.29.29013 ; http://www.iumj.indiana.edu/docs/29013/29013.asp | VERIFIED | Crossref's deposit has an EMPTY title and reverses the second author's name fields; the IUMJ page carries title, both names and 191–204 |
| 10 | `elser1987` | A highly symmetric four-dimensional quasicrystal | 10.1088/0305-4470/20/18/016 | https://api.crossref.org/works/10.1088%2F0305-4470%2F20%2F18%2F016 ; https://iopscience.iop.org/article/10.1088/0305-4470/20/18/016/meta | VERIFIED | **bibitem says 6161–6168; Crossref AND OpenAlex say 6161–6167** (IOP's citation line prints the start page only) — record follows the register |
| 11 | `hatcher2002` | Algebraic Topology | — | https://openlibrary.org/search.json?q=Algebraic+Topology+Hatcher ; Crossref + DataCite negative | VERIFIED | CUP 2002, sibling `05/Hatcher` body reused |
| 12 | `moodypatera1993` | Quasicrystals and icosians | 10.1088/0305-4470/26/12/022 | https://api.crossref.org/works/10.1088%2F0305-4470%2F26%2F12%2F022 | VERIFIED | J. Phys. A 26(12) 2829–2853 |
| 13 | `morton1967` | Symmetric products of the circle | 10.1017/s0305004100041256 | https://api.crossref.org/works/10.1017%2Fs0305004100041256 | VERIFIED | Proc. Camb. Phil. Soc. 63(2) 349–352 |
| 14 | `niemeier1973` | Definite quadratische Formen der Dimension 24 und Diskriminante 1 | 10.1016/0022-314x(73)90068-1 | https://api.crossref.org/works/10.1016%2F0022-314x%2873%2990068-1 | VERIFIED | the deposit lowercases the German title (representation); the artefact's title case is kept |
| 15 | `pimsvoi1980` | Imbedding the irrational rotation C∗-algebra into an AF-algebra | — | https://www.mathjournals.org/jot/1980-004-002/ (J. Operator Theory 4(2) 201–210) ; Crossref + DataCite negative | VERIFIED | the journal's own archive settles title, authors, volume, issue and pages; no DOI exists |
| 16 | `rieffel1981` | C∗-algebras associated with irrational rotations | 10.2140/pjm.1981.93.415 | https://api.crossref.org/works/10.2140%2Fpjm.1981.93.415 | VERIFIED | Pacific J. Math. 93(2) 415–429; sibling `09/Rieffel1981` body reused |
| 17 | `rolfsen1976` | Knots and Links | — | https://openlibrary.org/search.json?q=Knots+and+Links+Rolfsen ; Crossref + DataCite negative | VERIFIED | rejected candidate `10.1090/chel/346` = the 2003 AMS Chelsea reprint, named in the note |
| 18 | `shcherbak1988` | Wavefronts and reflection groups | 10.1070/rm1988v043n03abeh001741 | https://api.crossref.org/works/10.1070%2Frm1988v043n03abeh001741 | VERIFIED | Russian Math. Surveys 43(3) 149–194 |
| 19 | `serre1980` | Trees | 10.1007/978-3-642-61856-7 | https://api.crossref.org/works/10.1007%2F978-3-642-61856-7 | VERIFIED | Springer 1980; sibling `09/Serre1980` body reused |
| 20 | `gonzalez26cw` | The Crystalline Worldsheet (CW6) | 10.5281/zenodo.21343602 | https://api.datacite.org/dois/10.5281%2Fzenodo.21343602 | VERIFIED (family) | DataCite's creator order is Jorge, Víctor, Itzel, Luz; sibling `08/gonzalez26cw` carries Luz before Itzel — the register's order is used, sibling divergence reported |
| 21 | `conwaysmith2003` | On Quaternions and Octonions | 10.1201/9781439864180 | https://api.crossref.org/works/10.1201%2F9781439864180 | VERIFIED | **discrepancy**: Crossref carries the subtitle `Their Geometry, Arithmetic, and Symmetry`; the bibitem's and the family's short title is kept (sibling `05/CS03`, CIT-004 precedent) |
| 22 | `conwaynorton1979` | Monstrous Moonshine | 10.1112/blms/11.3.308 | https://api.crossref.org/works/10.1112%2Fblms%2F11.3.308 | VERIFIED | Bull. LMS 11(3) 308–339 |
| 23 | `frenkel1988` | Vertex Operator Algebras and the Monster | — | https://openlibrary.org/search.json?q=Vertex+Operator+Algebras+and+the+Monster ; Crossref + DataCite negative | VERIFIED | the book has no DOI, its chapters do (one named in the note) |
| 24 | `griess1982` | The friendly giant | 10.1007/bf01389186 | https://api.crossref.org/works/10.1007%2Fbf01389186 | VERIFIED | Invent. Math. 69(1) 1–102 |
| 25 | `mckay1981` | Graphs, singularities, and finite groups | 10.1090/pspum/037/604577 | https://api.crossref.org/works/10.1090%2Fpspum%2F037%2F604577 | VERIFIED | **bibitem says 1980 (the conference year); Crossref AND OpenAlex say 1981** — venue year wins, divergence reported; typed `chapter` under `collection-title: Proc. Sympos. Pure Math.` per the family precedent (`02/montgomery73`) |
| 26 | `ford1938` | Fractions | 10.1080/00029890.1938.11990863 | https://api.crossref.org/works/10.1080%2F00029890.1938.11990863 | VERIFIED | Amer. Math. Monthly 45(9) 586–601 |
| 27 | `klein1884` | Vorlesungen über das Ikosaeder … | — | https://openlibrary.org/search.json?q=Vorlesungen+uber+das+Ikosaeder+Klein ; Crossref + DataCite negative | VERIFIED | Teubner, Leipzig 1884; rejected candidate `10.1007/978-3-0348-8594-2` = the 1993 Springer reprint, named in the note |
| 28 | `duke2005` | Continued fractions and modular functions | 10.1090/s0273-0979-05-01047-5 | https://api.crossref.org/works/10.1090%2Fs0273-0979-05-01047-5 | VERIFIED | **bibitem says 137–162; Crossref AND OpenAlex say 137–163** — record follows the register |
| 29 | `pasterski2021` | Celestial diamonds | 10.1007/JHEP11(2021)072 | https://api.crossref.org/works/10.1007%2FJHEP11%282021%29072 | VERIFIED | JHEP convention: issue in `volume` (11), article number in `page` (072); sibling `09/PPT2021` body otherwise reused |
| 30 | `costello2022` | Celestial holography meets twisted holography | 10.1007/JHEP10(2022)193 | https://api.crossref.org/works/10.1007%2FJHEP10%282022%29193 | VERIFIED | JHEP convention, volume 10, page 193; sibling body reused |
| 31 | `pratt1966` | The Pink Blueprint (animated short) | — | https://www.imdb.com/title/tt0060834/ ; Crossref + DataCite negative | VERIFIED | IMDb settles title (1966), director Hawley Pratt and DePatie-Freleng; typed `motion_picture` (CSL 1.0.2; renders as biblatex `@movie`, probed green; CFF `film-broadcast`) |
| 32 | `deboer2003` | A holographic reduction of Minkowski space-time | 10.1016/S0550-3213(03)00494-2 | https://api.crossref.org/works/10.1016%2FS0550-3213%2803%2900494-2 | VERIFIED | Nucl. Phys. B 665 545–593; sibling body reused |
| 33 | `chevalley1955` | Invariants of Finite Groups Generated by Reflections | 10.2307/2372597 | https://api.crossref.org/works/10.2307%2F2372597 | VERIFIED | register holds the start page only (778); the bibitem's 778–782 is kept |
| 34 | `humphreys1990` | Reflection Groups and Coxeter Groups | 10.1017/cbo9780511623646 | https://api.crossref.org/works/10.1017%2Fcbo9780511623646 | VERIFIED | CUP 1990 |
| 35 | `kogelnik1966` | Laser Beams and Resonators | 10.1364/AO.5.001550 | https://api.crossref.org/works/10.1364%2FAO.5.001550 | VERIFIED | register holds the start page only (1550); the bibitem's 1550–1567 is kept |
| 36 | `springer1974` | Regular elements of finite reflection groups | 10.1007/bf01390173 | https://api.crossref.org/works/10.1007%2Fbf01390173 | VERIFIED | Invent. Math. 25(2) 159–198 |
| 37 | `vandergeer1988` | Hilbert Modular Surfaces | 10.1007/978-3-642-61553-5 | https://api.crossref.org/works/10.1007%2F978-3-642-61553-5 | VERIFIED | the deposit's `family` is `Geer` (the nobiliary particle dropped); the artefact byline `van der Geer` is kept |

**Counts**

| Quantity | Value |
|---|---|
| records authored | 37 of 37 |
| VERIFIED via donsetch (Crossref / OpenLibrary / publisher pages) | 33 |
| VERIFIED against the family record (DataCite, self-citation doctrine) | 4 |
| UNVERIFIABLE / BLOCKED | 0 |
| records with a DOI | 28 (24 Crossref + 4 DataCite) |
| records without a DOI | 9 — all three negative routes named in the note |
| records with a `Registry check` clause | 37 (26 `fields match`, 9 `no DOI record`, 2 `discrepancy reported`) |
| bibitem-vs-register divergences reported (record follows the register) | 3 (Elser pages, Duke pages, McKay year) |
| sibling-record divergences reported (no sibling edited in this wave) | 4 (`03` Conway–Sloane year, `01` Connes year, `08` CW6 creator order, `09` PPT volume) |
| rejected DOI candidates documented in a note | 3 (Rolfsen, Klein, FLM chapters) |

## The biblatex port

- Family preamble line in both sources
  (`docs/citations.md` §3): `\usepackage[backend=biber,style=numeric,sorting=nyt,giveninits=true,doi=true,url=true,isbn=false]{biblatex}`
  + `\addbibresource{src/bibliography.bib}` +
  `\AtEveryBibitem{\iffieldundef{doi}{}{\clearfield{url}}}`, inserted before
  `hyperref`.
- The delivered `\begin{itemize}…\end{itemize}` block (37 `\item`s, ES and
  EN) is replaced inside its own `\begin{multicols}…[\section*{Referencias}]`
  frame by `\nocite{*}` + `\printbibliography[heading=none]` — the form
  `docs/citations.md` §3 prescribes for entries that must be listed and are
  never `\cite`d; `heading=none` keeps the section heading the multicols
  optional argument already prints. **Open row (author):** the `\nocite{*}`
  is a bridge — once `\cite` sites exist, each artifact should
  `\addbibresource` its own `src/bibliography/<id>.bib` (the R4 per-artifact
  shape); those files are emitted today with 0 of 37 records because neither
  source cites anything.
- Four `\DeclareUnicodeCharacter` lines added to both preambles
  (`2217 → *`, `1D53D → 𝔽`, `2131 → ℱ`, `2081 → ₁`) so the family glyphs in
  the record titles render: **0 `Missing character` lines** in either log.
- Rendered check: `pdftotext` shows the list in `sorting=nyt` alphabetical
  order with babel-localised furniture (`En:`, `págs.`, `y`), `[1]`…`[37]`,
  each record's DOI once, and each `Registry check` clause once.

## Float gate: two pre-existing caption-driven overflows, attributed and fixed

The first compile died at the log gate: `2 'Float too large' line(s)` for
`bridge-es` (and 2 for `bridge-en`). **Attribution first:** the identical
build was re-run with both sources reverted to `089b139` (records kept so the
sync passes) — the same four lines, at the same magnitudes
(ES 61.25764 pt / 78.6376 pt, EN 74.8665 pt / 90.35965 pt), so the defect is
delivered content, not this wave's edit. The two sites are `fig25` and
`fig26`: image + caption exceed `\textheight = 652.70622pt` (measured in a
scratch probe under the manuscript's own class and geometry).

The family rule for a caption-driven overflow is `\footnotesize` on that
caption, leaving the drawing at full width (`author-round-integration.md`,
Float-too-large row). A probe established the mechanism before the edit: in
amsart a size command placed **before** `\caption` has no effect (the caption
stayed at 10.95 pt in all four variants tested), while `\caption{\footnotesize …}`
and `\renewcommand{\@captionfont}{…}` both work — the applied fix is
`\caption{\footnotesize …}` at the four sites (2 per source), with a comment
at each. Result: **0 `Float too large` lines in either log**, drawings
untouched, no caption text changed.

## Gates

| gate | exit | note |
|---|---|---|
| `pnpm run csl:check` | 0 | `citation.csl.json: 37 items — 0 error(s), 0 warning(s)` |
| `pnpm run metadata` | 0 | `src/bibliography.bib` 37 records; `CITATION.cff` + `.zenodo.json` regenerated and schema-validated (the D-g minItems red is closed); per-artifact `bridge-es.bib` / `bridge-en.bib` 0 of 37 (no `\cite` yet) |
| `pnpm run validate` | 0 | 47 tests, 45 pass, 0 fail, 2 skipped; `selfcitations:check`, parity, counts, inventory, manifest, `csl:check`, type-check, `test:build` all green (memory-capped, `MemoryMax=6G`) |
| `pnpm run build` | 0 | `build/bridge-v0.1.0.pdf` and `build/bridge_en-v0.1.0.pdf`, 42 pages each, merged edition 84 pages byte-stable, `checksums.txt` 3 rows; log gate 0 problems (memory-capped, docker) |
| `pdftotext` bibliography audit | 0 | 37 clauses, `[37]` present in both PDFs, 31 DOI strings = 28 + 3 surrogates, 0 `Missing character` |

## Author row: the addressing layer is missing

**Decision for the principal author (this wave does not touch it).** Both
manuscripts still contain **zero `\cite` sites** (`grep -c '\\cite'` = 0 in
`main.tex` and `main_en.tex`; the delivered round never shipped the addressing
layer — `SCF-001` triage: *falta toda la capa de addressing*). The reference
list therefore prints from `\nocite{*}`: complete, but uncited — 37 of 37
entries are uncited items. Placing each citation is an editorial decision of
the principal author, so this wave adds none.

**Proposal, not a change:** candidate sites where each work is already NAMED
in the prose (surname/token search over the sources, byline and status-table
excluded; ES line numbers, EN within 2 lines). 29 of 37 records have at least
one candidate site; the 8 with none are listed after the table.

| record | candidate ES lines | record | candidate ES lines |
|---|---|---|---|
| `gonzalez26hcp` (Palacio celeste) | 165, 173, 215, 376, 631, 1141 | `rolfsen1976` | 787 |
| `gonzalez25hp` (HPPS) | 606, 1011, 1526 | `serre1980` | 203, 482, 486, 1218 |
| `busemann1955` | 161, 491, 492, 494, 510, 545 | `conwaysmith2003` | 814, 873, 977, 1038, 1258, 1269 |
| `connes1994` | 1354 | `conwaynorton1979` | 814, 873, 977, 1038, 1258, 1269 |
| `conway1983` | 814, 873, 977, 1038, 1258, 1269 | `frenkel1988` | 1276, 1282 |
| `conwaysloane1999` | 814, 873, 977, 1038, 1258, 1269 | `griess1982` | 1282 |
| `coxeter1973` | 143, 151, 163, 827, 830, 835 | `mckay1981` | 860, 863, 869, 877 |
| `effrosshen1980` | 347, 353, 362 | `ford1938` | 1171, 1177 |
| `elser1987` | 814, 1258 | `klein1884` | 163, 1141, 1161, 1162, 1168, 1177 |
| `morton1967` | 424, 428 | `pasterski2021` | 882 |
| `niemeier1973` | 1258, 1263 | `costello2022` | 905, 908, 917 |
| `pimsvoi1980` | 353, 362 | `pratt1966` | 1535 |
| `rieffel1981` | 297, 301, 353, 363, 1354 | `deboer2003` | 1073, 1081 |
| `chevalley1955` | 908, 915 | `kogelnik1966` | 482, 483 |
| `springer1974` | 840 | | |

No candidate site: `gonzalez26oddzeta` (F1), `gonzalez26cw` (CW6),
`hatcher2002`, `moodypatera1993`, `shcherbak1988`, `duke2005`,
`humphreys1990`, `vandergeer1988` — for these the prose names neither the
author nor the work, so a citation would have to be introduced with new
wording (his call).

**What this row asks for:** the `\cite` sites themselves (which sentence
cites which work), or an explicit ruling to keep the list uncited for the
current version.

## What this report does not touch

- No `\cite`, no prose sentence, no figure, no Lean file, no witness mark.
- No sibling repository was edited; every sibling divergence found is
  reported here and left with its owner.
- No key rename (the delivered list carried no keys; the ids are this
  repository's own and are never cited yet).
- No record field was fixed by a later pass — every value above was written
  once from the bibitem plus its authority.
