# Documentation close-out of 12-holographic-bridge: the reports index, the citation document and the donor-residue sweep

| Field | Value |
|---|---|
| **id** | `DOC-001` |
| **title** | Documentation close-out of 12-holographic-bridge: the reports index audited, `citations.md` rewritten for this repository, donor residue scrubbed from the living documents |
| **status** | applied |
| **date** | 2026-12-21 |
| **version** | 1.0 |
| **repository** | `12-holographic-bridge`, branch `wave/12-docs` cut from `main` at `42961cc`, merged `--no-ff`; nothing pushed, no tag |

**Scope.** The operator's wave-7 order of 2026-12-18: audit the index of
`docs/reports/`, verify `docs/counts.md` and the pinned
`docs/build-pipeline.md`, rewrite `docs/citations.md` for this
repository's citation reality, and scrub donor residue from every
non-pinned document while keeping the self-citation regions of `README.md`
byte-stable. It touches no manuscript, no Lean file, no test, no pinned
file and no dated report (snapshots are never edited to follow progress).

## 1. Reports index audit (`docs/reports/README.md`)

All seven reports have a row; every link resolves to the file it names;
every date equals the report's own header date. Corrections applied to the
index (the index is live, the reports are snapshots):

| id | field | as found | as corrected | basis |
|---|---|---|---|---|
| `SCF-001` | title | "…donor, decisions, census, script run and gate status" | "…provenance, decisions, census, script runs and gate status" | the report's own title line |
| `WIT-001` | title | "The delivered `\tier` marks become `\witness`, read site by site: apparatus, conversions…" | the report's declared `title` field | the convention's `title` column = the report's `**title**` |
| `WIT-001` | status | `applied` | `applied — four rows left open in §6` | the report's own status field; the convention forbids optimistic status |
| `LEAN-001` | title | "Lean wave: the lean project is scaffolded from the converged sibling shape…" | the report's declared `title` field | as above |
| `VER-001` | title | "Verification wave: the round's eleven verification scripts become a claim suite that recomputes…" | the report's declared `title` field | as above |
| `WIT-002` | title | "The 184 deferred tier-mark sites are re-audited against the suite…" | the report's declared `title` field | as above |
| `WIT-002` | status | `applied` | `applied — five rows left open in §7` | the report's own status field |

`CIT-001` and `FIG-001` were already exact on every column and were not
touched. Header convention: six of the seven reports open with the
`id · title · status · date · version` field table the template prescribes;
`SCF-001` opens with the older `Document · Status · Version · Date · Scope`
table and declares no `title`. Its snapshot was left untouched (§7, row 1).
`WIT-002`'s file name carries `20261220` while its header date is
`2026-12-21`; the row follows the header (§7, row 2). This report joins the
index as `DOC-001`.

## 2. `docs/counts.md` and `docs/build-pipeline.md` — verified, not edited

- `pnpm run counts:check` → **0**: `0 marked region(s) and docs/counts.md
  match the measured values (testref.occurrences=59, testref.distinct=53,
  images.files=26)`. The file still carries its generated header and states
  that no document of this repository quotes a measured number yet. No
  drift → no edit.
- `docs/build-pipeline.md` is manifest-pinned and already carries the
  generic `artifacts[]` rule: `package.json` `artifacts[]` is the single
  declaration of what the repository renders (rows for `id`, `source`,
  `output`, `keywordsPrinted`, `figures`), one PDF per entry, with the
  absent-array transition default named. Pinned → not touched; the rule
  text is quoted here because the operator asked for verification, not
  amendment.

## 3. `docs/citations.md` — rewritten for this repository

The previous file was the generic family text with a single-artifact
`build/document-vX.Y.Z.pdf` row, a stale "all seven repositories" clause
and no statement of this repository's own citation layer. The rewrite keeps
the family form (the same section skeleton the siblings carry) and
documents the reality measured by `CIT-001`:

| § | content |
|---|---|
| header | document/status/version 3.0/date/scope: the family rule §1–§8, this repository's applied state §9 |
| §1 | two raw files; derived-file table now lists `src/bibliography.bib` (all 37 records), the per-artifact `src/bibliography/bridge-es.bib` / `bridge-en.bib`, and the three PDFs `bridge` / `bridge_en` / `merged` with their stems from `artifacts[]` |
| §2 | the build end to end for a three-artifact declaration: `cleanBuildIntermediates` → `syncCitationMetadata` (aggregate + one `.bib` per artifact) → `syncSelfCitations` + `syncCounts` → two rounds of `compilePDF` with each artifact's own epoch → `mergeArtifacts` → `generateChecksums`; dates as projections of `metadata.dateReleased` (DEC-002) |
| §3 | the family preamble against both sources, and this repository's actual form: `\nocite{*}` + `\printbibliography[heading=none]` as the bridge, named as transitional |
| §4 | the checklist with the Q7 registry-verification pass as it was run here (donsetch as the fetch transport, the three no-DOI routes, artefact over register, the single `Registry check:` clause), pointing at `CIT-001`'s pass-1 table and stating honestly that no gate re-queries the register; `motion_picture` added to the type list; a new record may legitimately wait uncited |
| §5 | the family hygiene rules, plus the register-over-bibitem rule this repository's three divergences instantiate |
| §6–§7 | conventions and settled decisions, "all seven repositories" replaced by the count-free "across the family"; §7 gains the self-citation doctrine (family DataCite record is the authority, no external double-check beyond the DOI) |
| §8 | the witness index, unchanged |
| §9 | **this repository's citation layer**: the 37 records authored from the delivered 37-item list (12 book / 19 article-journal / 4 article / 1 chapter / 1 motion_picture; 28 DOI = 24 Crossref + 4 DataCite, 9 with none each naming its negative search); verification 33 external + 4 family DataCite = 0 unverifiable, 37 clauses (26 / 9 / 2); the three bibitem-vs-register divergences (`elser1987` pages, `duke2005` pages, `mckay1981` year), the two short-title-vs-deposit rows (`gonzalez26oddzeta`, `conwaysmith2003`) and the four sibling divergences left with their owners; the open addressing row — zero `\cite` sites in either source, `\nocite{*}` prints 37 uncited entries, the per-artifact `.bib`s therefore hold 0 records, and CIT-001 §Author row carries the candidate-site proposal (29 of 37 with a candidate, 8 with none); the self-citation regions and their owner; and the gate table (`csl:check`, `bibliography-fidelity` inside `test:build`, `selfcitations:check`, the build's sync and log gate) |

## 4. Donor-residue sweep — every non-pinned document audited

| file | residue found | action |
|---|---|---|
| `docs/installation.md` | the setup block cloned the donor (`git clone …/omega-pcf/09-hcp.git`, `cd 09-hcp`); the file was byte-identical to `09-hcp`'s | rewritten to `omega-pcf/12-holographic-bridge` / `cd 12-holographic-bridge` |
| `docs/usage.md` | (a) the swap paragraph described one `build/document-vX.Y.Z.pdf`; (b) the release re-upload recipe named `document-vX.Y.Z.pdf`; (c) the version token section said "nor `main.tex` in git" (this repository has two artifact sources); (d) a link to `docs/reports/20261120_CVR-001_build_standardization_coverage_review.md`, a report this repository does not carry; (e) the version chain omitted the `release-date.ts` hook this repository runs | all five rewritten: the three stems `bridge` / `bridge_en` / `merged`, both artifact sources, the broken report link dropped, the chain completed with the DEC-002 stamp |
| `docs/architecture.md` | the flow, the deposit asset set, the atomic-swap paragraph and rows 6–9 of the sources-of-truth table described the single `document-vX.Y.Z.pdf` build; the dates row and the closing paragraph described the retired `CST6` project-zone mechanism that no longer exists in this tree; the `after:bump` chain omitted `release-date`; row 5 named only `main.tex` | rewritten to the three artifacts, the per-artifact epochs and the merged edition; the `CST6` narrative replaced by the DEC-002 UTC account; a new row 7 records the release-owned `dateReleased`/`receivedDate` chain, rows renumbered 8–10 and the intro's cross-references updated with them |
| `docs/README.md` | the `citations.md` bullet predated §9 | extended by one clause pointing at §9 |
| `docs/figures.md` | the only `09-hcp` hits are the provenance of the vendored `scripts/figures/palacio/reproduce_hcp_v1.py` (commit, blob, sha256 and the delivered zip's copy) | **legitimate provenance, left byte-stable** — this is the origin of a dependency this repository vendors, not donor residue |
| `README.md` | audited in full: title, abstract, keywords, the self-citation regions, the structure section, the verification and build commands | no residue; untouched (the selfcite regions stay byte-stable — `selfcitations:check` ✓) |
| `docs/README.md`, `docs/architecture.md` (round mentions) | `round 261218-metak`, `figuras_puente.py`, `generators/puente.py` | this repository's own delivered round — kept |

Fresh greps over `README.md` and `docs/*.md` after the sweep for
`09-hcp`, `celestial palace`, `holographic_celestial`, `reproduce_hcp`,
`document-v`, `CST6`, `05-kk-golden` return only three intended classes:
the figures provenance, the family roster line of `docs/usage.md` §Shared
files, and the DEC-002 history that names `CST6` in order to record its
removal. No broken relative link remains: every `.md` target the living
documents name exists in this tree.

## 5. Pinned documents untouched

`scripts/shared-files.json` pins three documents of `docs/`
(`build-pipeline.md`, `witness-contract.md`, `witness-decisions.md`);
none is in this wave's change set. `pnpm run manifest:check`:

```
manifest ✓ 52 shared files match scripts/shared-files.json (sha256); 10 documented exclusions.
```

`git diff --stat` for the wave is `docs/README.md`, `docs/architecture.md`,
`docs/citations.md`, `docs/installation.md`, `docs/usage.md`,
`docs/reports/README.md` (its index rows) and this report —
no pinned file, no `scripts/**`, no `package.json`, no manuscript.

## 6. Gates

| gate | exit | note |
|---|---|---|
| `pnpm run validate` (MemoryMax=6G, `timeout --signal=KILL`) | 0 | `selfcitations:check` ✓, `parity` ✓, `counts:check` ✓ (59/53/26), `inventory:check` ✓, `manifest:check` ✓ (52 files, 10 exclusions), `csl:check` ✓ (37 items, 0 errors, 0 warnings), node 47 tests 45 pass 0 fail 2 skipped, pytest `76 passed, 1 deselected`, `lake build holographic_bridge` 4 jobs |
| `pnpm run build` (MemoryMax=6G, docker) | 0 | `build/bridge-v0.1.0.pdf`, `build/bridge_en-v0.1.0.pdf`, `build/merged-v0.1.0.pdf`, `checksums.txt`, `CITATION.cff`, `.zenodo.json`, README selfcite regions regenerated |
| `pnpm run manifest:check` | 0 | quoted in §5 |

**PDF stability — attributed, not assumed.** The rebuild leaves the three
tracked PDFs different from the committed ones, so the difference was
attributed before anything else was done:

1. With the wave's docs changes in place the build produces
   `8b6ef3ef…` (bridge), `74b02747…` (bridge_en), `b4a32415…` (merged).
2. The docs changes were stashed and the same build re-run on the pristine
   tree: **byte-identical** — the same three digests. The documentation
   edits move no PDF (they are outside the artifacts' source set).
3. Against the committed artifacts the only rendered difference is one
   line of page 1: the committed PDFs carry
   `Version: v0.1.0-dev@52bacc5-dirty` while a build at the committed tree
   carries `v0.1.0-dev@52bacc5` (`pdftotext` diff of the two page-1 texts =
   exactly that line). The committed artifacts were therefore rendered from
   a source state whose digest differed from HEAD; that is the wave-6
   build's state, not this wave's effect.

The working tree was restored to the committed PDFs and `checksums.txt`
(`git checkout -- build checksums.txt`), so the wave ships documentation
only and the artifacts on `main` are unchanged.

## 7. Findings and open rows

1. **`SCF-001`'s header predates the report-header convention** — it opens
   with `Document · Status · Version · Date · Scope` and declares no `id`
   or `title`. Snapshot left untouched; correcting it is the operator's call.
2. **`WIT-002`'s file name date (20261220) disagrees with its header date
   (2026-12-21)**; the index follows the header. Renaming a committed
   snapshot would break the links that name it; left as is.
3. **Family-wide stale text left in place**: `docs/usage.md` §Shared files
   carries the roster `01-hilbert-polya … 09-hcp` and the count "all seven
   repositories"; both are byte-identical in the siblings, so they are a
   family-wide correction (all repositories, one pass), not this
   repository's residue — out of this wave's scope.
4. **A rebuild at the committed tree renders the clean dev identifier**
   while the committed PDFs carry `-dirty` (§6). The next wave that renders
   artifacts can close it by committing a build made from a clean tree;
   this wave deliberately ships no artifact.
5. **The addressing row stays open** (carried from `CIT-001`): 37 of 37
   entries are uncited; the proposal table and the two options — place the
   `\cite` sites, or rule the list uncited for the current version — are
   the principal author's decision. `docs/citations.md` §9 records the state
   and decides nothing.

## Related documents

- `docs/reports/README.md` — the index convention this report's §1 audits.
- `docs/reports/20261220_CIT-001_37_record_verification.md` — every number
  `docs/citations.md` §9 quotes.
- `docs/build-pipeline.md` §artifacts — the generic `artifacts[]` rule
  verified in §2.
