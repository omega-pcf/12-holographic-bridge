# Sibling divergence proposals of 12-holographic-bridge: CIT-001's four sibling-side divergences re-verified against the registers, with a specific fix per divergence

| Field | Value |
|---|---|
| **id** | `SIB-001` |
| **title** | Sibling divergence proposals of 12-holographic-bridge: CIT-001's four sibling-side divergences re-verified against the registers, with a specific fix per divergence |
| **status** | report only — two register fixes proposed for their owners (`03`, `01`), two records confirmed correct (`08`, `09`); zero siblings and zero records touched by this wave |
| **date** | 2026-12-22 |
| **version** | 1.0 |
| **repository** | `12-holographic-bridge` at the wave head of `wave/12-sibling-divergence` (from `main` @ `564ff4c`), merged `--no-ff`, not pushed |

**Scope.** `CIT-001` reported four sibling-side divergences while verifying this
repository's 37 records (its §Counts row: *sibling-record divergences reported
(no sibling edited in this wave) — 4*), and left them with their owners
(`docs/handover.md` row 3). This report re-reads each divergence where it
lives — the sibling's `citation.csl.json`, its printed bibliography (the
generated `src/bibliography.bib` **and** the text of its built PDF) and the
sibling's own citation reports — fetches the authority itself (Crossref,
DataCite, the Zenodo record page, Elsevier's product page, SCOAP3, OpenLibrary,
INSPIRE-HEP), decides which side is bibliographically correct, records whether a
later family wave already fixed it, and writes one specific proposal per
divergence: the file, the field, the value, the source that settles it and the
one command the sibling's owner would run. **Nothing outside these two files is
written: no sibling repository, no record, no gate is touched, and no remediation
command in this report has been executed.** The operator's instruction for this
pass is *correctness in the cite* — the verifiable bibliographic fact wins over
the printed or delivered wording.

## Method

1. **Read the divergence where it was recorded**: `CIT-001` §Pass-1 rows 5, 7,
   20, 29 and the §Counts sibling row; `docs/handover.md` row 3 of this
   repository (the four divergences held as *report-only, left with their
   owners*).
2. **Read the sibling's three surfaces**: the `citation.csl.json` record (the
   register — the family's single source of truth), the printed form
   (`src/bibliography.bib`, which `pnpm run metadata` generates from the
   register, plus `pdftotext` over the sibling's `build/*.pdf`), and the
   sibling's own citation reports (each sibling's `CIT-*` verification and its
   `CIT-*` propagation pass).
3. **Fetch the authority fresh on 2026-12-22**: Crossref
   `api.crossref.org/works/<doi>` and DataCite `api.datacite.org/dois/<doi>`
   with `curl | jq`, the Zenodo record page, Elsevier's product page for the
   ISBN, SCOAP3's publisher-side record, OpenLibrary and INSPIRE-HEP. Quotes
   below are the responses as returned.
4. **Ask the git history** whether a later wave already fixed it: `git log
   -S'<value>'` over each sibling's `citation.csl.json`, the log of the
   2026-12-20/21 family waves (`wave/q7-propagation`, `wave/cit-material`) and
   the record-level `MATERIAL` addenda.
5. **Decide** — register vs printed vs register-of-record — and, where the two
   readings are both verifiable (year conventions), present both with their
   sources and leave the ruling to the owner, leaning to the verifiable fact.

---

## 1. `03-crystalline-worldsheet` — the Conway–Sloane YEAR divergence

**The divergence as `CIT-001` recorded it** (row 7):
*register year 1999 = the bibitem's 3rd ed.; sibling `03/ConwaySloane` pairs the
same DOI with issued 1988 — divergence reported.*

**Where each side lives today.**

- Register — `03-crystalline-worldsheet/citation.csl.json`, record
  `"id": "ConwaySloane"`:
  `"issued": {"date-parts": [[1988]]}`, `"DOI": "10.1007/978-1-4757-6568-7"`,
  `"publisher": "Springer"`, `"publisher-place": "New York"`,
  `"note": "Registry check: Crossref, 2026-12-20; discrepancy reported (CIT-001)."`
- Printed — generated from that register (`src/bibliography.bib`,
  `@book{ConwaySloane … date = {1988} … doi = {10.1007/978-1-4757-6568-7}}`),
  so the PDF prints it too, from `build/document-v1.5.0.pdf`:

  > `[26] J. H. Conway and N. J. A. Sloane. Sphere Packings, Lattices and
  > Groups. New York: Springer, 1988. doi: 10.1007/978-1-4757-6568-7.`

  There is no hand-maintained reference list in `03`: the record entered with
  the CW6 v4 wave (`a9eea8f`, 2026-08-24, `feat!: CW6 v4 — paper, lean
  backing, numerical verify, and bibliography`) and every printed form is
  derived from the register.

**The verified fact (fetched 2026-12-22).**

- Crossref, `https://api.crossref.org/works/10.1007/978-1-4757-6568-7`:

  ```json
  {"title":["Sphere Packings, Lattices and Groups"],
   "issued":{"date-parts":[[1999]]},"published":{"date-parts":[[1999]]},
   "publisher":"Springer New York",
   "ISBN":["9781441931344","9781475765687"],"type":"book",
   "DOI":"10.1007/978-1-4757-6568-7"}
  ```

- Springer's own landing page for that DOI
  (`link.springer.com/book/10.1007/978-1-4757-6568-7`) heads the work
  *"Third Edition. J.H. Conway and N.J.A. Sloane."*
- OpenLibrary's title record: `first_publish_year 1988`,
  `publish_year [1888 → 1988, 1993, 1999, 2010, 2013]` — 1988 is the **first**
  edition, 1999 is the **third**, and `9781475765687` (the DOI's ISBN) belongs
  to the 1999 printing.

**Verdict: the sibling's register is WRONG.** The record pairs the year of the
first edition (1988) with the DOI of the third edition (1999) — an internally
inconsistent citation: the DOI a reader follows lands on the 1999 book. The
verifiable bibliographic fact for *this record as constituted* (it carries the
DOI) is 1999; `12`'s register and `12`'s delivered bibitem (*Springer, 3rd ed.,
1999*) agree with Crossref.

**Status: still open — no later wave fixed it.**

- `03`'s own propagation pass already flagged it:
  `docs/reports/20261220_CIT-001_registry_verification_propagation.md` line 96 —
  `` | `ConwaySloane` | MISMATCH | https://api.crossref.org/works/10.1007/978-1-4757-6568-7 | issued: record "1988" vs registry "1999 (published-print/issued), 2013 (created)" (no registry year equals the record) | ``
  (that wave's own rule: *records edited by this wave: 0 — report, never fix*).
- The 2026-12-21 `MATERIAL` triage that followed (`9015d77
  fix(citation): apply the MATERIAL registry fixes (CIT-001, triage 2026-12-21)`,
  11 rows) does **not** include `ConwaySloane` — `git show 9015d77 --
  citation.csl.json | grep -c ConwaySloane` → `0`.
- `git log -S'1988' -- citation.csl.json` → one commit, `a9eea8f`
  (2026-08-24). The value has never been corrected.

**Specific proposal (for `03`'s owner — not executed here).**

| item | value |
|---|---|
| file | `03-crystalline-worldsheet/citation.csl.json` |
| record | `ConwaySloane` |
| field → value | `issued.date-parts[0][0]`: `1988` → **`1999`** (Crossref `issued` for the carried DOI); add `"edition": "3"` to name the printing the DOI resolves to |
| companion field | `note`: → `Registry check: Crossref, 2026-12-22; fields match.` (the clause must stay inside the closed vocabulary of `scripts/tasks/verify-citations.ts`, which `csl:verify` re-checks offline) |
| source | `https://api.crossref.org/works/10.1007/978-1-4757-6568-7` (`issued` 1999) + Springer's *Third Edition* page for the same DOI |
| regenerated outputs | `src/bibliography.bib` (`@book{ConwaySloane … date = {1999}}`), `CITATION.cff`, `.zenodo.json`, then `build/document-*.pdf` (the entry that today prints `Springer, 1988. doi: …`) |
| owner command | `pnpm run metadata && pnpm run selfcitations:check && pnpm run csl:check && pnpm run validate` — **never run by this wave** |

**Alternative reading (owner's call, recorded for completeness):** if the
owner intends the *first* edition, then 1988 is right and the **DOI must be
removed** instead (Crossref registers no DOI for the 1988 printing; the 1999
third edition is the only edition behind `10.1007/978-1-4757-6568-7`). The two
fields cannot both stay: `1988 + that DOI` is the one combination no register
supports. Per the operator's rule the proposal above (1999 with the DOI) is the
one to apply.

---

## 2. `01-hilbert-polya` — the Connes YEAR divergence

**The divergence as `CIT-001` recorded it** (row 5):
*sibling `01/connes95` carries issued 1995 (the paperback printing) —
divergence reported, not propagated.*

**Where each side lives today.**

- Register — `01-hilbert-polya/citation.csl.json`, record `"id": "connes95"`:
  `"issued": {"date-parts": [[1995]]}`, `"ISBN": "9780080571751"`,
  `"publisher": "Academic Press"`, `"title": "Noncommutative Geometry"`,
  `"note": "Registry check: Crossref and DataCite, 2026-12-20; no DOI record (negative title search)."`
- Printed — generated (`src/bibliography.bib`, `@book{connes95 … date = {1995}}`)
  and derived `.zenodo.json` line `"Connes, A. (1995). Noncommutative Geometry. Academic Press."`;
  from `build/document-v2.8.0.pdf`:

  > `[15] A. Connes. Noncommutative Geometry. Academic Press, 1995.`

  No hand-maintained list carries it: `01` prints from `\printbibliography`
  (`main.tex:213`), and the delivered V10 bibliography (commit `3d02c96`,
  2026-02-18) held no book entry for this work at all — the record was authored
  by the metadata pipeline (`8b0296c`, 2026-04-10) and has carried `1995` ever
  since.
- `12`'s register and delivered bibitem: `issued 1994`;
  `\item A.~Connes, \emph{Noncommutative Geometry}, Academic Press, 1994.`

**The verified facts (fetched 2026-12-22).** There is no DOI (Crossref and
DataCite negative — both registers agree with the record's clause), so the
identifiers and the publisher settle it:

| source | what it says |
|---|---|
| **Elsevier, the publisher** — `shop.elsevier.com/books/noncommutative-geometry/connes/978-0-08-057175-1` (the record's own ISBN `9780080571751`) | `ISBN 9780121858605, 9780080571751 # Noncommutative Geometry - 1st Edition - November 22, 1994 - Author: Alain Connes` — one product page, both ISBNs, **1st Edition, November 22, 1994** |
| **INSPIRE-HEP** `inspirehep.net/literature/391003` | `Noncommutative geometry, Alain Connes, 1994, 661 pages, ISBN: 9780121858605` |
| **Amazon** (the record's ISBN `9780080571751`) | `ISBN-13 9780080571751 · Edition 1st · Publisher Academic Press · Publication date January 17, 1995` |
| **Google Books** (same ISBN) | `Alain Connes, Academic Press, 17 gen 1995 - 661 pagine` |
| **OpenLibrary** edition `OL35515433M` (ISBN `9780080571751`) | `publish_date 1995`, `Elsevier Science & Technology Books`, `pagination 661`; the *other* binding, ISBN `9780121858605` (`OL1101645M`), is `1994, Academic Press` |

**Two readings — both verifiable; the ruling is the owner's.**

- **Reading A — 1994, the edition's publication date.** The publisher's own
  product page for the carried ISBN says *1st Edition — November 22, 1994*;
  INSPIRE says 1994; `12`'s delivered bibitem and `12`'s register say 1994. On
  this reading `01`'s `1995` is the retail/e-book date of one binding, not the
  year of the work.
- **Reading B — 1995, the date of the exact ISBN the record carries.** Amazon,
  Google Books and OpenLibrary all date ISBN `9780080571751` to **17 January
  1995**; the record's own identifier therefore points at 1995, and the record
  is internally consistent as written. (The family precedent for *citing the
  printing in hand* exists: `12`'s `busemann1955` and `coxeter1973` keep the
  Dover printing year and note the earlier first publication.)

**Lean: Reading A (1994)** — the publisher's edition date is the bibliographic
fact for the work, and it is the date three independent registers (Elsevier,
INSPIRE, and the `12` delivery) print; 1995 is the listing date of one binding.
**Final ruling: `01`'s owner**, per this pass's instruction to leave genuine
convention questions to him.

**Status: still open — no later wave fixed it, and `01`'s own gate never saw it.**

- `git log -S'1995' -- citation.csl.json` → one commit, `8b0296c`
  (2026-04-10); the 2026-07-28 metadata correction pass (`a285d78`, *All 134
  citations verified*) left the value untouched.
- The 2026-12-20 propagation pass (`docs/reports/20261220_CIT-001_registry_verification_propagation.md`)
  itemises 38 finding rows; `connes95` is **not among them** — with no DOI it
  falls in the `NO-DOI-NEGATIVE` set, which the pass does not itemise, so the
  sibling's own process has never compared this year against anything.
- The 2026-12-21 `MATERIAL` triage (`3cc11f0`) does not touch it.

**Specific proposal (for `01`'s owner — not executed here; leans Reading A).**

| item | value |
|---|---|
| file | `01-hilbert-polya/citation.csl.json` |
| record | `connes95` |
| field → value | `issued.date-parts[0][0]`: `1995` → **`1994`** (Elsevier's *1st Edition – November 22, 1994* for ISBNs `9780121858605, 9780080571751`; INSPIRE `1994, 661 pages`) |
| keep / amend | keep `"ISBN": "9780080571751"` (Elsevier's page pairs it with the 1994 edition) and extend `note` with the alternative date, e.g. `…; no DOI record (negative title search). Publisher dates the 1st edition 1994-11-22; the carried ISBN is listed as 1995-01-17 (Amazon/Google/OpenLibrary) — year ruled by the owner.` |
| source | `https://shop.elsevier.com/books/noncommutative-geometry/connes/978-0-08-057175-1` + `https://inspirehep.net/literature/391003` (both quoted above) |
| regenerated outputs | `src/bibliography.bib` (`date = {1994}`), `CITATION.cff`, `.zenodo.json` (`Connes, A. (1994). …`), `build/document-*.pdf` (the entry that today prints `Academic Press, 1995`) |
| owner command | `pnpm run metadata && pnpm run selfcitations:check && pnpm run csl:check && pnpm run validate` — **never run by this wave** |

If the owner rules Reading B instead: **nothing to change in `01`'s register** —
the year matches the ISBN's own listing — and the divergence is closed as a
family note (edition year vs printing year), with `12`'s `connes1994` the record
that would then have to change.

---

## 3. `08-sp-clock` — the CW6 CREATOR ORDER divergence

**The divergence as `CIT-001` recorded it** (row 20):
*DataCite's creator order is Jorge, Víctor, Itzel, Luz; sibling
`08/gonzalez26cw` carries Luz before Itzel — the register's order is used,
sibling divergence reported.*

**Where each side lives today.**

- `08`'s register — `08-sp-clock/citation.csl.json`, record `"id": "gonzalez26cw"`:

  ```json
  "author": [{"given":"Jorge Armando","family":"González García"},
             {"given":"Víctor Manuel","family":"González García"},
             {"given":"Luz María","family":"García Ordóñez"},
             {"given":"Itzel Marion","family":"Dressler Pérez"}],
  "note": "Preprint, version 1.3.0, issued 2026-11-27. Registry check: DataCite, 2026-12-20; fields match."
  ```

- `08`'s printed form — generated (`src/bibliography.bib`,
  `@article{gonzalez26cw …}`) in the same order; the PDF entry prints the
  byline as `J. A. González García et al.` (biblatex truncation), so the order
  is visible only in the register and the `.bib`, both correct:
  `build/document-v0.4.0.pdf` → `[22] J. A. González García et al. “The
  Crystalline Worldsheet …”. In: Zenodo (2026). … doi: 10.5281/zenodo.21343602.`
- `12`'s register — `gonzalez26cw` lists **Itzel third** (Jorge, Víctor, Itzel,
  Luz) under the same clause *Registry check: DataCite, 2026-12-20; fields
  match*, and `CIT-001` row 20 asserted that order as DataCite's.

**The verified fact (fetched 2026-12-22).**

- DataCite, `https://api.datacite.org/dois/10.5281/zenodo.21343602`, creators
  in deposit order:

  ```json
  ["González García, Jorge Armando",
   "González García, Víctor Manuel",
   "García Ordóñez, Luz María",
   "Dressler Pérez, Itzel Marion"]
  ```

  with `"version":"1.3.0"`, `"dates":[{"date":"2026-11-27","dateType":"Issued"}]`,
  `"updated":"2026-11-28T04:39:38.000Z"` — the deposit metadata was last
  touched **before** `CIT-001`'s 2026-12-20 read, so the order it now returns
  is the order that was there.
- The Zenodo record page (`zenodo.org/records/21343602`) lists the same four
  creators in the same order.
- The order `CIT-001` quoted (Itzel third) is the order of the deposit's
  **earlier versions**, which are separate DOIs:
  `10.5281/zenodo.21344578` (`v0.3.0`) → `[…, Dressler Pérez, García Ordóñez]`
  and `10.5281/zenodo.21695633` (`v0.4.1`) → `[…, Dressler Pérez,
  García Ordóñez]` (v0.2.0 `21343603` adds a fifth creator, `Moreno`). The
  record both repositories cite (`21343602`, v1.3.0) has Luz third.
- Cross-sibling check: `02`, `05-kkgt`, `07`, `08`, `09`, `11` all carry
  *Jorge, Víctor, Luz, Itzel*; **only `12`** carries *Jorge, Víctor, Itzel,
  Luz*.

**Verdict: `08`'s register is CORRECT — nothing to change in `08`.** Its
register and its generated bibliography both match the register of record for
the cited DOI. The wrong side is `12`'s own record (it quotes an older version
of the deposit as if it were the cited one). Correctness in the cite therefore
points at `12`, not at this sibling.

**Status: correct as-is; never wrong — no fix required in `08`.**

- `git log -S'Dressler' -- citation.csl.json` → one commit, `26740fa`
  (2026-12-14, the wave that authored the 49 records); the record has never
  carried any other order, and no later wave changed it.
- `08`'s own verification (`docs/reports/20261214_CIT-001_49_record_verification.md`
  row `CW6`) already recorded *DataCite confirms title, all four creators,
  publicationYear 2026, publisher Zenodo*, and its `note` says `fields match` —
  that verdict holds on today's read.

**Specific proposal (for `08`'s owner): none — the register is right.**

| item | value |
|---|---|
| file | `08-sp-clock/citation.csl.json` — **no field changes** (record `gonzalez26cw`, `author` order `Jorge, Víctor, Luz, Itzel` = DataCite `10.5281/zenodo.21343602`) |
| instead | the divergence is recorded here so `08`'s owner does **not** "correct" his record toward `12`'s order |
| open row (for `12`'s owner) | `12-holographic-bridge/citation.csl.json` record `gonzalez26cw`: `author[2]`/`author[3]` are swapped — move `Luz María García Ordóñez` ahead of `Itzel Marion Dressler Pérez` to match DataCite (and the six siblings), then `pnpm run metadata && pnpm run validate` in `12` — **not executed here** |
| owner command for `08` | none; the usual `pnpm run metadata && pnpm run csl:check && pnpm run validate` only if some other field changes |

*Side note, not a citation defect:* `08`'s manuscript byline is deliberately
its own order — `main.tex:232-237` comments *the byline follows the manuscript's
own order (González García, García Ordóñez, González García, Dressler Pérez)* —
which differs from both the deposit and the record. The byline is delivered
content, not a register field; if the family ever wants it to track the deposit,
that is an author's call.

---

## 4. `09-hcp` — the PPT VOLUME divergence

**The divergence as `CIT-001` recorded it** (row 29):
*JHEP convention: issue in `volume` (11), article number in `page` (072);
sibling `09/PPT2021` body otherwise reused.*

**Where each side lives today.**

- `09`'s register — `09-hcp/citation.csl.json`, record `"id": "PPT2021"`:
  `"volume": "2021"`, `"issue": "11"`, `"page": "072"`,
  `"container-title": "Journal of High Energy Physics"`,
  `"DOI": "10.1007/JHEP11(2021)072"`,
  `"note": "arXiv:2105.03516. Registry check: Crossref, 2026-12-21; fields match."`
- `09`'s printed form — generated (`src/bibliography.bib`,
  `@article{PPT2021 … volume = {2021}, number = {11}, pages = {072}}`), from
  `build/document-v0.2.0.pdf`:

  > `[131] S. Pasterski, A. Puhm, and E. Trevisani. “Celestial diamonds:
  > conformal multiplets in celestial CFT”. In: Journal of High Energy Physics
  > 2021.11 (2021). arXiv:2105.03516, p. 072. doi: 10.1007/JHEP11(2021)072.`

- `12`'s register — `pasterski2021`: `"volume": "11"`, no `issue`,
  `"page": "072"`; taken from `12`'s **delivered** bibitem
  (`\item S.~Pasterski, A.~Puhm, E.~Trevisani, Celestial diamonds: …,
  \emph{JHEP} 11 (2021) 072, arXiv:2105.03516.`) and kept as *the family's
  kept convention (JHEP: issue in `volume`, article number in `page`)* in
  `CIT-001` §Method.

**The verified fact (fetched 2026-12-22).**

- Crossref, `https://api.crossref.org/works/10.1007/JHEP11%282021%29072`:

  ```json
  {"volume":"2021","issue":"11","page":null,"article_number":"72",
   "published":[[2021,11,10]]}
  ```

  — Crossref deposits **volume = 2021, issue = 11, article-number = 72** and
  no `page`.
- SCOAP3's publisher-side record (`repo.scoap3.org/records/65890`):
  *Published in: Journal of High Energy Physics, **Volume 2021 (2021) Issue
  11** Pages 1-54. Article ID: JHEP11(2021)072. DOI: 10.1007/JHEP11(2021)072.*

**Two readings — both documented in the family as "the convention"; the ruling
is the owner's.**

- **Reading A — `09` is right (the register of record's own shape).** `volume
  2021` + `issue 11` is exactly what Crossref and the publisher-side
  repository deposit, and `09`'s record matches it field for field (its own
  `CIT-001` row 206: *Exact match (title, Pasterski/Puhm/Trevisani,
  2021-11-10)*; its `AUD-001` row 156 confirms `article-number "72"` vs the
  record's `page "072"` as a rendering of the same article). On this reading
  `12`'s `volume: "11"` puts the journal's *citation style* (`JHEP 11 (2021)
  072`) into the `volume` field, which no register calls volume 11.
- **Reading B — the issue-in-volume form is the family's kept convention.** It
  is real and widespread: `12`'s `CIT-001` §Method, `08`'s
  `CIT-001` §*JHEP style* (*Crossref deposits `volume = year`, `issue = NN`;
  the record puts the issue in `volume` … bibitem `JHEP 02 (2013) 062`*), and
  34 of the 96 JHEP records in the family use it, because the delivered
  bibitems print `JHEP NN (YYYY) AAA`.

**Family census (measured 2026-12-22 over all 14 `citation.csl.json`):** 96
JHEP records — **62** in the Crossref year-form (`volume = year`, `issue = NN`),
**34** in the issue-in-volume form; `09` itself holds **10 vs 11** of the two.
Both forms are called "the family convention" by different sibling reports
(`09` `CIT-001` row: *Family convention for modern JHEP applied (volume = year,
issue = month, page = article number), matching the 30+ sibling records*), and
`12`'s `docs/citations.md` §6 *Conventions* writes **no** JHEP rule at all.

**Verdict (lean): `09`'s register is CORRECT as a bibliographic fact** — volume
2021, issue 11, article number 072 is what the DOI, Crossref and SCOAP3 all
say, and `09` reproduces it exactly; nothing to change in `09`. **Final ruling:
the owner's**, because the underlying question is a family representation rule,
not a fact about this article — and it should be settled once, in
`docs/citations.md` §6, rather than per record.

**Status: correct as-is in `09`; the divergence itself is still open as a
family-convention ruling.**

- `git log -S'PPT2021' -- citation.csl.json` → one commit, `6b21756`
  (2026-12-15, *add the 178 manuscript references*); the 2026-12-21 `MATERIAL`
  triage (`96c430d`, 2 rows: `Mersenne2026`, `Bhaskar2013`) does not touch it,
  and `09`'s propagation pass (`20261220_CIT-003`) raises no finding against it
  — the record matches Crossref, so the gate has nothing to report.
- `12`'s `pasterski2021` (`volume: "11"`) is unchanged since `CIT-001`.

**Specific proposal (for `09`'s owner): none in `09`.**

| item | value |
|---|---|
| file | `09-hcp/citation.csl.json` — **no field changes** (record `PPT2021`, `volume "2021"` / `issue "11"` / `page "072"` = Crossref `10.1007/JHEP11(2021)072` + SCOAP3) |
| instead | record the divergence as a *convention* question; do **not** "fix" `09` toward `12`'s `volume: "11"` |
| owner ruling to ask for | one family rule in `12`'s `docs/citations.md` §6 (e.g. *JHEP records deposit Crossref's shape: `volume` = year, `issue` = month, `page` = article number*) — until it is written, both forms are defensible and the two records will keep diverging |
| open row (for `12`'s owner) | `12-holographic-bridge/citation.csl.json` `pasterski2021` / `costello2022`: `volume "11"` / `"10"` carry the citation style, not Crossref's `volume` — either adopt the Crossref shape (`volume "2021"`, `issue "11"`) or write the issue-in-volume rule down and let the 62 Crossref-shaped records follow it; **not executed here** |
| owner command for `09` | none; `pnpm run metadata && pnpm run csl:check && pnpm run validate` only if the owner adopts the other convention |

---

## Summary table

| divergence | sibling | register says | printed says | verified fact (source) | status | specific fix (file+field+value) | owner action |
|---|---|---|---|---|---|---|---|
| Conway–Sloane YEAR | `03-crystalline-worldsheet` (`ConwaySloane`) | `issued 1988` **+** `DOI 10.1007/978-1-4757-6568-7` | `Springer, 1988. doi: 10.1007/978-1-4757-6568-7` — generated from the register (`src/bibliography.bib` `date = {1988}`, `build/document-v1.5.0.pdf` p. [26]); no hand-maintained list | **Crossref** `issued [1999]`, `publisher "Springer New York"`, ISBNs `9781441931344, 9781475765687`; Springer page *Third Edition*; OpenLibrary `first_publish_year 1988` (1st ed.) vs `1999` (3rd ed., the DOI's ISBN) — **the register is wrong** | **still open** — already `MISMATCH` in `03`'s own propagation report (2026-12-20, line 96); the 2026-12-21 `MATERIAL` triage did not include it (`git show 9015d77 … \| grep -c ConwaySloane` = 0); value unchanged since `a9eea8f` (2026-08-24) | `03-crystalline-worldsheet/citation.csl.json` → record `ConwaySloane` → `issued.date-parts[0][0]` `1988` → **`1999`**, add `"edition": "3"`, `note` → `Registry check: Crossref, 2026-12-22; fields match.`; regenerates `src/bibliography.bib`, `CITATION.cff`, `.zenodo.json`, `build/*.pdf` | owner runs `pnpm run metadata && pnpm run selfcitations:check && pnpm run csl:check && pnpm run validate` (never run here); alternative if the 1st ed. is intended: keep `1988` and **drop the DOI** |
| Connes YEAR | `01-hilbert-polya` (`connes95`) | `issued 1995` + `ISBN 9780080571751` | `Academic Press, 1995` — generated (`src/bibliography.bib` `date = {1995}`, `.zenodo.json` line, `build/document-v2.8.0.pdf` p. [15]); delivered V10 list carried no such entry | **Elsevier (publisher)** for the carried ISBN: *1st Edition – November 22, 1994*; **INSPIRE-HEP**: *1994, 661 pages*; against them **Amazon/Google Books/OpenLibrary**: ISBN `9780080571751` = *17 January 1995* — **lean 1994; both readings verifiable** | **still open** — unchanged since `8b0296c` (2026-04-10); `01`'s own propagation pass (38 finding rows, 2026-12-20) never itemised it (no DOI → `NO-DOI-NEGATIVE`); `MATERIAL` triage (`3cc11f0`) did not touch it | `01-hilbert-polya/citation.csl.json` → record `connes95` → `issued.date-parts[0][0]` `1995` → **`1994`** (keep `ISBN 9780080571751`; extend `note` with the 1995 listing and the owner's ruling); regenerates `src/bibliography.bib`, `CITATION.cff`, `.zenodo.json`, `build/*.pdf` | owner rules 1994 (proposed) vs 1995 (the ISBN's listing), then runs `pnpm run metadata && pnpm run selfcitations:check && pnpm run csl:check && pnpm run validate` (never run here) |
| CW6 CREATOR ORDER | `08-sp-clock` (`gonzalez26cw`) | `Jorge, Víctor, Luz, Itzel` (+ clause `Registry check: DataCite, 2026-12-20; fields match`) | `J. A. González García et al. … doi: 10.5281/zenodo.21343602` — generated `src/bibliography.bib` carries the same four-name order (`build/document-v0.4.0.pdf` p. [22], truncated by biblatex) | **DataCite** `10.5281/zenodo.21343602` creators in order *Jorge, Víctor, Luz, Itzel* (`updated 2026-11-28`, before `CIT-001`'s read), **Zenodo record page** the same; the order `CIT-001` quoted belongs to older versions `21344578`/`21695633` — **`08`'s register is correct; `12`'s own record is the wrong side** | **correct as-is in `08` — never wrong** (one commit, `26740fa` 2026-12-14); `08`'s own `CIT-001` row `CW6` already recorded the four creators; `12`'s register still carries Itzel third | **none for `08`** — `08-sp-clock/citation.csl.json` needs no field change; open row for `12`: `12-holographic-bridge/citation.csl.json` record `gonzalez26cw`, swap `author[2]`/`author[3]` so `Luz María García Ordóñez` precedes `Itzel Marion Dressler Pérez` (DataCite + the six siblings) | `08`'s owner: no action (do not "correct" toward `12`'s order). `12`'s owner: fix `12`'s record, then `pnpm run metadata && pnpm run validate` in `12` (never run here) |
| PPT VOLUME | `09-hcp` (`PPT2021`) | `volume "2021"`, `issue "11"`, `page "072"` | `Journal of High Energy Physics 2021.11 (2021), p. 072, doi: 10.1007/JHEP11(2021)072` — generated `src/bibliography.bib` (`build/document-v0.2.0.pdf` p. [131]) | **Crossref** `volume "2021"`, `issue "11"`, `page null`, `article-number "72"`; **SCOAP3** *Volume 2021 (2021) Issue 11 … Article ID JHEP11(2021)072* — **`09`'s register is correct; `12`'s `volume "11"` encodes the printed citation style** | **correct as-is in `09`** (one commit `6b21756` 2026-12-15; `MATERIAL` triage `96c430d` untouched; `09`'s own `CIT-001` row 206 `CONFIRMED`); the divergence stays open only as a family-convention question | **none for `09`** — `09-hcp/citation.csl.json` needs no field change; open row for `12`: `pasterski2021`/`costello2022` `volume "11"`/`"10"` vs Crossref's year-shape, or write the issue-in-volume rule down | `09`'s owner: no action. Family ruling needed once in `12`'s `docs/citations.md` §6 (62 Crossref-shaped vs 34 issue-in-volume JHEP records across 14 repos); `12`'s owner then applies it with `pnpm run metadata && pnpm run validate` (never run here) |

## Open rows

1. **`12`'s own `gonzalez26cw` author order** — `author[2]`/`author[3]` are
   swapped against DataCite `10.5281/zenodo.21343602` (and against the six
   siblings). `CIT-001` row 20 built that order from an older version of the
   deposit. Fix belongs to `12`'s owner; this wave only reports it.
2. **The family JHEP representation rule** — 62 Crossref-shaped vs 34
   issue-in-volume JHEP records over 14 repositories, each convention called
   "the family convention" by a different sibling report, and no rule in
   `docs/citations.md` §6. One written rule closes `09`/`12` (and `03`/`08`
   style divergence) for good.
3. **`01`'s Connes year ruling** — 1994 (publisher edition date; proposed) vs
   1995 (the carried ISBN's listing). Owner's call; both sources are quoted in
   §2.
4. **`03`'s Conway–Sloane edition intent** — if the owner means the 1988 first
   edition, the DOI must be dropped instead of the year being changed; the pair
   `1988 + 10.1007/978-1-4757-6568-7` is unsupported by any register.
5. **`08`'s byline vs the deposit** — `main.tex:232-237` keeps the
   manuscript's own author order (Jorge, Luz, Víctor, Itzel) against the
   deposit's (Jorge, Víctor, Luz, Itzel). Delivered content, deliberately
   commented; an author's call if the family ever wants them aligned.
6. **No remediation was executed** — every command above is a proposal for the
   sibling's owner. This wave wrote exactly two files: this report and its index
   row.

---

## Related documents

- `docs/reports/20261220_CIT-001_37_record_verification.md` — rows 5, 7, 20,
  29 and the §Counts sibling row: where the four divergences were reported.
- `docs/reports/20261221_CIT-002_addressing_layer_by_reading.md` — the wave that
  kept the four divergences *report-only, zero siblings touched*.
- `docs/handover.md` row 3 — the four divergences held for their owners.
- `03-crystalline-worldsheet` `docs/reports/20261220_CIT-001_registry_verification_propagation.md`
  line 96 — `03`'s own `MISMATCH` row for `ConwaySloane`.
- `08-sp-clock` `docs/reports/20261214_CIT-001_49_record_verification.md` row
  `CW6` — `08`'s DataCite check that this report confirms.
- `09-hcp` `docs/reports/20261215_CIT-001_178_record_verification.md` row
  `PPT2021` — `09`'s Crossref check that this report confirms.
- `docs/citations.md` §6 — where the missing JHEP convention rule belongs.
