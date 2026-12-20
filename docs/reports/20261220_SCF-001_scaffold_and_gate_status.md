# SCF-001 — Scaffold of 12-holographic-bridge: provenance, decisions, census, script runs and gate status

| Field | Value |
|---|---|
| **Document** | `docs/reports/20261220_SCF-001_scaffold_and_gate_status.md` |
| **Status** | Applied |
| **Version** | 1.0 |
| **Date** | 2026-12-20 |
| **Scope** | First scaffold of `12-holographic-bridge` from round `261218-metak`: what was received, what was decided, what the manuscript measures, what the delivered script does when executed, and which gates are green — with the two reds the citation and figure waves own |

## 1. Header

| Field | Value |
|---|---|
| Repository | `12-holographic-bridge` (local; no remote — pushing and tagging are separate authorizations) |
| Round | `261218-metak` (main author's package: two manuscripts ES/EN, one Lean file, one figure generator, one package note) |
| Scaffold source | donor `09-hcp@67058a5f8646bbef7b63536b662d4de3cd8878d0` (HEAD at scaffold time, clean tree, operator-named), archived with `git archive` — never rsync, never a clone |
| Branch | `wave/12-scaffold`, merged `--no-ff` into `main` at the end of the wave |
| Filesystem | fuseblk (NTFS) mount: `core.fileMode=false` set at `git init` |
| Lockfile | `pnpm-lock.yaml` is gitignored family-wide (absent from `git archive`); copied from the donor's working tree per `first-round-scaffold.md` §4 — `pnpm install --frozen-lockfile` then exits 0 |
| Family after the donor | §7 adoption measured over the 52 pinned paths at the donor SHA against `11-ledger` and `10-graph-ontology` HEAD, then confirmed against all 11 repositories: three paths were behind the family-majority bytes and were adopted from `11-ledger` (commit `2eb2cd4`); the refreshed `scripts/shared-files.json` is byte-identical to 11-ledger's (`sha256 c7b27938525c3392a73379aa58e6f6fa8365fca08ecf805924c0955afeb760fd`) |

Scaffold commits: `8d15914` received as delivered · `25691f8` shell + prune · `618d6ba` layout · `24f1af2` round note pruned · `2eb2cd4` §7 adoption · `2cf1a84` identity · `73b5176` amsart frontmatter · `bddd8ff` ledgers · `c8015be` test adaptation · this report.

## 2. Provenance of the received files

Delivery folder `261218-metak` (files dated 2026-12-18 19:09–19:10). Every sha256 was re-verified before the copy and again in the tree after it; all six match the operator's declared values:

| file | bytes | mtime | sha256 | state |
|---|---:|---|---|---|
| `geometria_del_puente.tex` (ES) | 154 693 | 19:10 | `8aa9cf5b2415756f0a992a4013bf8b41ba9588a5dde4ecfd53e93c4b92d6fc30` | received, now `main.tex` (`618d6ba`) |
| `geometry_of_the_bridge.tex` (EN) | 153 115 | 19:10 | `f048d700dcc9917c308cad1c5ea9f62002a2b082fa57b364797bd72c3ceb8677` | received, now `main_en.tex` (`618d6ba`) |
| `GeometriaPuente.lean` | 19 410 | 19:09 | `6af86fd6b3b19feb1768ddc2f5e5ade581f3b5d8e561854463be7f6e06ff73a1` | received, now `lean/GeometriaPuente.lean` (`618d6ba`) |
| `figuras_puente.py` | 102 877 | 19:09 | `5cf6337481b96a4f3c590491863630df33b886d537ab293cc80c17e1b6b37802` | received, now `scripts/figures/figuras_puente.py` (`618d6ba`) |
| `README_paquete.md` | 10 748 | 19:09 | `71fc4c3403bbb887030c97595e6dcf3ca4ba476cbf8a2d1d22e0f3f0d83626fe` | received (`8d15914`), pruned (`24f1af2`) — the round's own package note, provenance only |
| `geometria_del_puente_paquete_completo.zip` | 84 128 965 | 19:09 | `de19ae2c50588e7e777cdc38da08a12a084d49bac14d663ba0b2bb1bfca787b4` | **NOT received** (operator ruling: the zip never enters the tree; its sha256 is recorded here and nowhere else) |

Recovered later with `git show 8d15914:<path>`.

## 3. Decisions table

| # | Decision | Evidence |
|---|---|---|
| D-a | `main.tex` = the Spanish manuscript, `main_en.tex` = the English one | The round's own package note compiles `geometria_del_puente.tex` and takes the statement numbers from the Spanish version ("Los números de enunciado son de la versión en español"); the zip is ES-named; `11-ledger` (same donor, live two-artifact precedent) uses the same layout |
| D-b | Topology (one repository with two PDF artifacts vs two repositories) NOT ruled — open row for the author | Measured: no `\externaldocument`, no `xr`, no cross-document calls, no `\cite` in either file; 95 labels with an identical label set in both; 37 reference entries each (34 byte-identical, 3 differing only in language glue: `3.a ed./3rd ed.`, `con/with`, `historia/story`) |
| D-c | `artifacts[]` NOT declared in wave 1 | `resolveArtifacts` runs a figure contract for a declared repository: each source has 25 `\includegraphics` and `images/` is empty, so the declaration would throw inside `keywords-parity` and every consumer; `metadata.keywordsPrinted` therefore owns the primary's line (the transition default), and `main_en.tex` carries its own proposed line for the declaration wave |
| D-d | Keyword lines are a PROPOSAL derived from the delivered abstract's vocabulary (11 terms each), flagged as an author row | The delivered documents print no keyword line at all (grep `Keywords\|Palabras clave\|Key words` → 0 hits in both); `keywords-parity` requires the line, so it was authored from the abstract and declared verbatim (TeX form) in `metadata.keywordsPrinted` |
| D-e | Donor `09-hcp@67058a5f`, with the §7 adoption of three pinned paths from `11-ledger` | Family-majority measurement across all 11 repositories: `docs/build-pipeline.md` (donor stale), `scripts/tasks/compile.ts` and `scripts/tests/atomic-pdf-swap.test.ts` (donor stale; `10-graph-ontology` carries an unpropagated spec-§4 variant of its own and is not the source) |
| D-f | babel `[spanish,es-noshorthands]` (ES) and `[british]` (EN); `lmodern` and `hyphenat[htt]` NOT added | The delivered ES preamble's own comment asks for `es-noshorthands`; measured in the family image `kjarosh/latex:2024.4-full`: `spanish.ldf` loads and the probe compiles. One-grep-per-repo census: `lmodern` 7/12, `hyphenat` 6/12 — neither is a family line, so the delivered font setup stays |
| D-g | `citation.csl.json` seeded as `[]`; `CITATION.cff`, `.zenodo.json` and `src/bibliography.bib` RENDERED by `citation.ts`'s own writers (with the CFF `references` key omitted), not typed | Measured: `pnpm run metadata` cannot run on an empty store — it writes `references` unconditionally and `cff-schema.json` declares `references.minItems = 1` (`[CITATION.cff] Schema validation failed: data/references must NOT have fewer than 1 items`); a direct probe shows a one-record store fails the same way (citation-js formats the FIRST item as the CFF root) while two records succeed. Wave 2's records close this |
| D-h | The delivered figure generator is placed but not wired; no figure is generated | `generate:figures` runs `scripts/figures/main.py`, whose registry stays empty until the figure wave registers the delivered generator |
| D-i | `\subjclass` and the `\thanks{Zenodo DOI}` line are ABSENT, as author rows | No MSC codes were delivered; no Zenodo deposit exists (`metadata.doi` absent), so the DOI footnote must not be invented — `11-ledger` carries the same pair of absences |

## 4. Manuscript census (measured 2026-12-20, after the frontmatter conversion)

| measure | ES (`main.tex`) | EN (`main_en.tex`) |
|---|---|---|
| delivered class / engine | `article` 11pt, pdflatex (`\graphicspath{{figs/}}`, hyperref `hidelinks`) | same |
| class now | `amsart` 11pt reqno, pdflatex, `\graphicspath{{images/}}` | same |
| lines (`wc -l`) | 1646 (delivered 1607; the operator's census read 1608) | 1645 (delivered 1605; census read 1606) |
| non-ASCII characters | **0** (every accent is TeX — no `\DeclareUnicodeCharacter` entry is needed) | **0** |
| `\label` / `\ref` | 95 / 331 | 95 / 331 (identical label set) |
| `\cite` | 0 | 0 |
| reference entries in the delivered list | 37 (`\item` substring occurrences in the References region: 38 — the 38th is the `\itemsep` of the list setup) | 37 (same 38/37 shape) |
| uncited entries | 37 of 37 (no `\cite` exists anywhere) | 37 of 37 |
| `\tier` occurrences (wave 3's input) | 210 | 210 |
| `\testref` / `\Lean` / `\witness` | 0 / 0 / 0 | 0 / 0 / 0 |
| `\includegraphics` | 25 (none delivered outside the zip) | 25 |
| `\section` / `\subsection` | 7 / 7 | 7 / 7 |
| frontmatter (delivered) | no keywords line, no MSC, no selfcite markers, single `\author` block, `\date{17 de diciembre de 2026}` | same |
| coupling | no `\externaldocument`, no `xr`, no cross-document macro | same |

## 5. Delivered scripts executed at the scaffold

| script | invocation | result |
|---|---|---|
| `scripts/figures/figuras_puente.py` (as delivered) | `MPLBACKEND=Agg timeout --signal=KILL 420 uv run --project <repo> python <repo>/scripts/figures/figuras_puente.py`, cwd = scratch | **EXIT 1 in 4.5 s**, `FileNotFoundError: …/palacio/reproduce_hcp_v1.py` — the generator's first figure (`laminas_palacio`) needs an input the flat round did not deliver (it exists only inside the excluded zip; the delivered fallback path is an absolute path on the author's machine). **0 plates written.** The dependency set itself resolved from the project environment (numpy, matplotlib). The unbridged failure is recorded as the missing-input artifact; the figure wave owns the plates, the bridge and the `images/` registration |

No other script was delivered (the round's verification corpus lives inside the zip).

## 6. Gate table (literal outputs, 2026-12-20)

Every exit below is `pnpm run X >log 2>&1; echo $?` read from the log, run on `wave/12-scaffold`; the capped runs carry their caps.

| gate | exit | note |
|---|---:|---|
| `pnpm install --frozen-lockfile` | 0 | lockfile copied from the donor's working tree |
| `pnpm run type-check` | 0 | `tsc --noEmit` |
| `pnpm run test:build` (cap: `timeout --signal=KILL 600 systemd-run --user --scope -p MemoryMax=6G`) | 0 | 47 tests, **45 pass, 0 fail**, 2 skipped (pre-existing skips in other files) |
| `pnpm run selfcitations:check` | 0 | README regions, clean `v0.1.0` token inside `\texttt`, Received region matches the blank field |
| `pnpm exec tsx scripts/tasks/parity.ts` | 0 | SPEC-004 contract, one version marker pair per resolved artifact |
| `pnpm run counts:check` | 0 | `testref.occurrences=0, testref.distinct=0, images.files=0`, zero regions |
| `pnpm run inventory:check` | 0 | `docs/generated/witness-inventory.md` matches the measured census |
| `pnpm run manifest:check` | 0 | `manifest ✓ 52 shared files match scripts/shared-files.json (sha256); 10 documented exclusions.` |
| `pnpm run csl:check` (`--strict`) | 0 | `[csl] citation.csl.json: 0 items — 0 error(s), 0 warning(s) ✓` |
| `pnpm run validate` (cap: `timeout --signal=KILL 600 systemd-run --user --scope -p MemoryMax=6G`) | **0** | full chain green; run twice (before and after the report commit) |
| `pnpm exec tsx --test scripts/tests/identity-parity.test.ts` (cap: MemoryMax=4G) | 0 | 3/3 — title, authors, repository-code, license, keywords, abstract, date-released, preferred-citation, `.zenodo.json` types |
| `pnpm run build` | **1 (expected red)** | `[Fatal] Sync failed: [CITATION.cff] Schema validation failed: data/references must NOT have fewer than 1 items` — the citation wave's red (D-g). Side effect to know: the failed sync runs `cleanup()` first, so it DELETES `.zenodo.json` and rewrites `CITATION.cff` before failing; `git checkout -- CITATION.cff .zenodo.json` restores the tree (done, tree clean) |
| `uv lock` | 0 | `Removed 09-hcp v0.2.0 / Added 12-holographic-bridge v0.1.0` |
| delivered `figuras_puente.py` | 1 | see §5 |

`verify:py` is the family's conditional composition: no `tests/` directory exists yet (the archive never carries one), so it prints its skip line and exits 0.

## 7. Open items (in order)

1. **Citation wave (owns the red build)** — author the reference records from the delivered list (37 entries; the wave brief's "38" is the `\item` substring count, which includes the list's `\itemsep`), port the delivered `\begin{itemize}` bibliography to `\printbibliography` + the family biblatex line, then the first successful `pnpm run metadata` regenerates `CITATION.cff`, `.zenodo.json` and `src/bibliography.bib` with the records (closing D-g).
2. **Author row — keyword wording.** The printed lines are proposals from the abstract: ES `cuerda; puente $K$; razón áurea; anillos; órbitas periódicas; garganta dorada; foliación densa; estado de Poisson; $E_8$; Leech; grupo monstruo` and EN `string; bridge $K$; golden ratio; rings; periodic orbits; golden throat; dense foliation; Poisson state; $E_8$; Leech; Monster group`.
3. ~~Author row — topology.~~ **Resolved by the operator (2026-12-20):** one repository with two PDF artifacts, the `11-ledger` shape — declared in `806a4dd`; both sources carry the selfcite contract. Whether to KEEP the engine's combined ES+EN merged PDF remains an author row (§8, A-c context).
4. **Author row — `\subjclass[2020]` MSC codes** for both documents (no codes were delivered; the family verifies them against the AMS MSC2020 list before they enter the tex), and the `\thanks{Zenodo All Versions DOI: …}` line once the first deposit mints the concept DOI.
5. **Figure wave (narrowed by the addendum, §8)** — the 25 plates per document now EXIST in `images/` and `images_en/` (24 generated per set + the delivered `epilogo_pantera`); what remains: commit the generator's routing (`scripts/figures/main.py` `@register` + a vendored `palacio/reproduce_hcp_v1.py` so `generate:figures` runs without `PALACIO_REPRODUCE`), the sha256 comparison of our plates against the zip's 32 (font delta: the host has no Latin Modern), and `docs/figures.md` (its link in `docs/architecture.md` dangles until then, as in `11-ledger`).
6. **Lean wave** — `lean/GeometriaPuente.lean` is delivered and placed but unwired (no lakefile, no `verify:lean` key in this repository's `package.json`).
7. **Witness wave** — 210 `\tier` occurrences per document, no `\witness` apparatus installed (wave 3).
8. **Mechanism observation (family, not this repository)** — `citation.ts` cannot render a CFF from fewer than two records: citation-js formats the first CSL item as the CFF root, the single-item fallback writes into a throwaway array, and `cff-schema.json` enforces `references.minItems = 1`. It is a pinned file, so any fix is a family-wide propagation with manifest repins; wave 2's records make it moot here.

## 8. Addendum — the artifact declaration mini-wave (2026-12-20, wave/12-artifacts)

The wave-1 order asked for `artifacts[]` in `package.json`, but the pinned
engine forbids the declaration while the plates are missing: `assertFigures`
(`scripts/utils/artifacts.ts`) requires every `\includegraphics` to be covered
by an `artifacts[].figures` entry whose file EXISTS, and the coverage matches
the raw argument — an extension-less `{fig00_recorrido}` can only be covered
by an extension-less file, which pdflatex cannot load, while a declared
`images/fig00_recorrido.png` never matches it. The delivered arguments are
extension-less; `11-ledger` never met the contract (0 figures) and
`10-graph-ontology` declares only plates already on disk.

Operator decision (2026-12-20): pull the figure generation into this
mini-wave; the figure wave keeps `@register`, the zip comparison and
`docs/figures.md`.

| # | Decision / step | Evidence |
|---|---|---|
| A-a | Plates generated by the delivered `figuras_puente.py`, bridged ONLY through `PALACIO_REPRODUCE=09-hcp/reproduce_hcp_v1.py` (no delivered code edited); exit 0, 31 files, 6 join intermediates pruned as unreferenced | run log; `00ecd2d` |
| A-b | `epilogo_pantera.png` is produced by NO delivered script (grep: absent from `figuras_puente.py` and from `reproduce_hcp_v1.py`); extracted from the excluded zip as delivered content — sha256 `29af58433ed9b239b5b6ee31d80cd6747eb9e03a6ac3410f2978266eb6ae40e1`, member `figuras/figs/epilogo_pantera.png`, 2 189 215 B; the zip itself stays out of the tree | zip listing; scratch copy |
| A-c | Ownership layout: the engine forbids one file claimed by two artifacts (`a figure belongs to exactly one artifact`), so `images/` = the ES set (25) + `fig00_route.png` (the merged edition reaches it through the Spanish graphicspath) and `images_en/` = the EN set (25: 24 byte-identical copies + its `fig00_route.png`); 0 shared claimed paths (`comm -12` = 0) | `assertFigures` source; path diff |
| A-d | `.png` appended to the 50 `\includegraphics` sites (25 per document); EN `\graphicspath` → `images_en/`, ES keeps `images/` | `a65d865` |
| A-e | `release-dates.test.ts` (not family-pinned) fixtures copy the second source and both plate directories: `assertExistingSources`/`assertFigures` resolve paths relative to the fixture cwd | `a99e71e` |
| A-f | The host has no `/usr/share/texmf/fonts/opentype/public/lm` (post-reinstall): the generation fell back to DejaVu Serif — the figure wave's sha256 comparison against the zip's 32 plates must record the font delta | generator preamble `try/except` |

Gates re-measured on `main` after the merge (`bc0836d`), all literal:
`validate` **0** (47 tests, 45 pass, 0 fail, 2 skipped), `selfcitations:check`
0, `counts:check` 0 (`docs/counts.md` regenerated with `images.files`), 
`inventory:check` 0 (the census corpus is now both artifact sources),
`manifest:check` 0, `csl:check` 0 (0 items), `type-check` 0; `pnpm run build`
stays red at the citation sync (§6).

Commits: `00ecd2d` feat(plates) · `a65d865` fix(render) · `806a4dd`
feat(artifacts) · `a99e71e` test(tests) · merge `bc0836d` (no push, no tags).
