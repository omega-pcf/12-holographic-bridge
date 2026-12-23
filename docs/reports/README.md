# docs/reports/ — specific reports

| Field | Value |
|---|---|
| **Document** | `docs/reports/README.md` |
| **Status** | In force |
| **Version** | 1.0 (generic template + local index) |
| **Date** | 2026-11-17 |
| **Scope** | The reports convention of the family: what a report is, how it is named and headed, and the index of the reports of *this* repository |

Reports are the *specific* material of the documentation: per-site
inventories, decision logs, verdict tables, audits and incident records
tied to one repository state. The generic, portable documents live one
level up in `docs/` (`README.md`, `architecture.md`, `citations.md`,
`figures.md`, `installation.md`, `style-guide.md`, `usage.md`,
`witness-contract.md`, `style/grammar.md`); a report is what a generic
rule *refers to* for its concrete instances. Anything tied to one
repository state goes here — never to a document at the `docs/` root: the
applied inventory of the placement criterion, the counters, the verdicts
and the pending rows are archived here, and the documents at the `docs/`
root are rules and rationale only.

## Naming

`YYYYMMDD_<ID>_<slug>.md` — ISO date of the report, stable id, slug in
kebab-case. The id is `<AREA>-<NNN>` with a sequence number that never
reuses a retired number; the area names the concern, e.g. `DEC`
(decisions), `WIT` (witness), `FIG` (figures), `AUD` (audits), `CIT`
(citations), `MRG` (merges), `SEC` (sections). A proposal that changes
the pipeline or a shared artifact is not a report: it is a specification
under `docs/specs/`, same naming, `SPEC-NNN` id.

## Report header

Every report opens with its title and an ISO field table:

```markdown
# <Title>

| Field | Value |
|---|---|
| **id** | `AREA-001` |
| **title** | <full title> |
| **status** | <applied / report only / snapshot / pending — the honest state> |
| **date** | YYYY-MM-DD |
| **version** | 1.0 |
```

A scope paragraph follows, naming the repository and, where relevant, the
commit the report was written from. Statuses are never optimistic: a
report that changed nothing says `report only`, and a row left to the
author says so.

## Index

The index of the reports of this repository is the table at the end of
this file, under *Reports of this repository*. Its columns are
`id · title · status · date · file`, one row per report, ordered by date.

## Snapshots

Reports are snapshots: their line numbers refer to the manuscript as
written and move with concurrent editing; the sentence tail (or the id)
identifies each site. A report is never edited to follow the manuscript —
a later state is a later report.

---

## Template for a new report

```markdown
# <Title>

| Field | Value |
|---|---|
| **id** | `AREA-001` |
| **title** | <full title> |
| **status** | <honest state> |
| **date** | YYYY-MM-DD |
| **version** | 1.0 |

**Scope.** <what this report holds, which repository, which commit if it
matters, and what it deliberately does not touch.>

<Body: the inventory, the table, the verdicts, the incident — with the
evidence and the method.>

---

## Related documents

- `docs/witness-contract.md` §6 — the generic rule this report instantiates (`docs/citations.md` §8 is only its index).
- `docs/witness-contract.md` — why the device exists.
```

---

## Reports of this repository

| id | title | status | date | file |
|---|---|---|---|---|
| `SCF-001` | Scaffold of 12-holographic-bridge: provenance, decisions, census, script runs and gate status | applied | 2026-12-20 | [20261220_SCF-001_scaffold_and_gate_status.md](20261220_SCF-001_scaffold_and_gate_status.md) |
| `CIT-001` | Citation wave of 12-holographic-bridge: 37 records, registry verification, biblatex port | applied | 2026-12-20 | [20261220_CIT-001_37_record_verification.md](20261220_CIT-001_37_record_verification.md) |
| `WIT-001` | Wave 3 of 12-holographic-bridge: the witness apparatus installed in both manuscripts, every delivered `\tier` site converted, deferred or returned to prose, with a fresh census and one row per site | applied — four rows left open in §6 | 2026-12-20 | [20261220_WIT-001_tier_to_witness_site_by_site.md](20261220_WIT-001_tier_to_witness_site_by_site.md) |
| `FIG-001` | The delivered figure generator is wired into the family registry (routing only), and its plates are compared against the round's zip | applied | 2026-12-20 | [20261220_FIG-001_delivered_generator_wired_and_plates_compared.md](20261220_FIG-001_delivered_generator_wired_and_plates_compared.md) |
| `LEAN-001` | Lean wave of 12-holographic-bridge: scaffold, naming normalization, comment translation and the build gate | applied | 2026-12-20 | [20261220_LEAN-001_scaffold_naming_comments_and_build.md](20261220_LEAN-001_scaffold_naming_comments_and_build.md) |
| `VER-001` | Verification wave of 12-holographic-bridge: the round's eleven scripts become a claim suite, registered as superseded | applied | 2026-12-20 | [20261220_VER-001_verification_scripts_ported_to_pytest.md](20261220_VER-001_verification_scripts_ported_to_pytest.md) |
| `WIT-002` | Wave 4 of 12-holographic-bridge: the 184 deferred sites of WIT-001 re-audited one by one against the 23-module suite and the renamed Lean corpus, every site that resolves converted, the rest kept `\tier` with a reason, ledgers regenerated and a fresh census | applied — five rows left open in §7 | 2026-12-21 | [20261220_WIT-002_deferred_sites_resolve_against_the_suite.md](20261220_WIT-002_deferred_sites_resolve_against_the_suite.md) |
| `DOC-001` | Documentation close-out of 12-holographic-bridge: the reports index audited, `citations.md` rewritten for this repository, donor residue scrubbed from the living documents | applied | 2026-12-21 | [20261221_DOC-001_documentation_close_out.md](20261221_DOC-001_documentation_close_out.md) |
| `LEAN-002` | Lean audit of 12-holographic-bridge: the native_decide decision, the axiom report and a readability pass | applied — three rows left open in §6 | 2026-12-21 | [20261221_LEAN-002_native_decide_axiom_and_style_audit.md](20261221_LEAN-002_native_decide_axiom_and_style_audit.md) |
| `WIT-003` | Wave 5 of 12-holographic-bridge: the delivered marks reformed to the family standard — the 45 bare `\tier{P}` per file mapped as gaps or given ids, the adjacent double-marks separated, the `L` class labels and the superseded script names removed, the `Lean:` accounting line folded into a tag, the hedges fixed, ledgers regenerated | applied — 45 gaps mapped in `docs/handover.md`, six rows left open in §7 | 2026-12-21 | [20261221_WIT-003_witness_reform_and_gap_map.md](20261221_WIT-003_witness_reform_and_gap_map.md) |
| `CIT-002` | The addressing layer placed by reading: 62 `\cite` tokens per manuscript over 34 of the 37 records (45 candidate sites placed, 48 withheld with reasons), the `p:seisraiz` guarded row executed, LEAN-002 O2's π interval owned by one test, and the three bibitem-vs-register divergences reconciled against the built PDFs | applied — 3 records pending for the author in `docs/handover.md`, `validate` 0, `build` 0 | 2026-12-21 | [20261221_CIT-002_addressing_layer_by_reading.md](20261221_CIT-002_addressing_layer_by_reading.md) |
| `NAME-001` | Name verification of every witness id of both manuscripts (50 declaration ids classified: 48 internal, 1 external, 1 ambiguous — the answer to the order's question is *one*), content-level confirmation of the `p:seisraiz` claim against the CW6 declarations, the `M8_epsilon0_from_projection` → `epsilon0_from_projection` rename statement-guarded in both files, and the 2-id remainder kept with its reasons | applied — 1 rename, inventory non-standard 4 → 2, `build` 0 with log gate 0, `validate` 1 on the pre-existing `manifest:check` drift attributed in §7 | 2026-12-22 | [20261221_NAME-001_witness_id_verification_by_content.md](20261221_NAME-001_witness_id_verification_by_content.md) |
| `REC-001` | Family reconciliation recon: per-repo state and recency, the `compile.ts` docker-port matrix, the branch inventory, the claims-registry map, an ordered collision-aware landing plan and the deferred A12 status checklist | report only | 2026-12-22 | [20261222_REC-001_family_reconciliation_recon.md](20261222_REC-001_family_reconciliation_recon.md) |
| `EDIT-001` | Editorial splits and citable gaps: the `p19`, `p:seisraiz` and `p12` marks split so each sub-claim carries its own honest id, `corners_unit_only_235` placed on `p19` rule 1, the Leech vector-count test placed on `p12`'s number, `M_PCF_eq_pi_div_eps0` qualified to `PaperS2.…`, the two register-backed gaps converted to `[P] in~\cite{}` and row 1 withheld for a missing record | applied — 45 → 43 open gap rows per file, inventory non-standard 2 → 0, `validate` 0, `build` 0 with log gate 0 | 2026-12-22 | [20261222_EDIT-001_editorial_splits_and_citable_gaps.md](20261222_EDIT-001_editorial_splits_and_citable_gaps.md) |
| `SIB-001` | Sibling divergence proposals of 12-holographic-bridge: CIT-001's four sibling-side divergences re-verified against Crossref, DataCite, Zenodo, Elsevier and SCOAP3 — `03` Conway–Sloane year and `01` Connes year are register fixes proposed for their owners, `08` CW6 creator order and `09` PPT volume are confirmed correct in the siblings (the wrong sides are `12`'s own records), with a file+field+value+source+owner-command proposal per divergence and a family JHEP convention row left open | report only — zero siblings and zero records touched, no remediation executed | 2026-12-22 | [20261222_SIB-001_sibling_divergence_proposal.md](20261222_SIB-001_sibling_divergence_proposal.md) |
| `PORT-001` | Phase 1 of the family docker-preflight port: `assertDockerReachable` + `docs/installation.md` §2 from `8361325` applied to `08-sp-clock`, `01-hilbert-polya`, `02-odd-zeta`, `03-crystalline-worldsheet`, `04-mersenne-cr` and `06-law-instrument` — six clean ports, every `compile.ts` byte-identical to `12`'s `3f337443…`, gates green, phase 2 still waiting on sessions | applied — 6/6 ports committed locally (sha matched, `manifest:check`/`type-check`/`test:build` rc=0 each), nothing pushed, no repo skipped | 2026-12-22 | [20261222_PORT-001_docker_preflight_phase1.md](20261222_PORT-001_docker_preflight_phase1.md) |
| `IDENT-001` | Identity EN switch of 12-holographic-bridge: the standard identity fields (root title, catalog keywords, abstract, language) re-sourced from `main_en.tex`, the schema shape of all three keywords-bearing fields proven unchanged, the ES/EN abstracts audited as translations (0 divergences), the identity chain answered for build refactor with a per-artifact `identity` schema proposed but not implemented, the EN keyword set benchmarked against comparable literature (2 catalog additions proposed) and MSC 2020 codes proposed and verified against the AMS listing | applied — language switch and both gates; keyword/MSC/schema proposals pending the operator's ruling; `validate` 0, `build` 0, three PDFs byte-identical | 2026-12-22 | [20261222_IDENT-001_identity_en_switch_schema_parity_and_classification.md](20261222_IDENT-001_identity_en_switch_schema_parity_and_classification.md) |
| `LEAN-003` | The two `native_decide` keepers of 12-holographic-bridge closed by the kernel: `corners_unit_only_235` by arithmetic plus a truncation of the sweep, `corners_glued_235` after `smooth235` became an equivalent fuel recursion, both propositions byte-identical, the two `_native` axioms gone; the A3 removal of the stale `lean_espejo_puente.py` mentions | applied — two rows left open in §8, `validate` 0, `leanchecker` 0 | 2026-12-22 | [20261222_LEAN-003_native_decide_keepers_restructured.md](20261222_LEAN-003_native_decide_keepers_restructured.md) |
| `TYP-001` | Typography wave: the post-WIT-003 Overfull census taken page by page (13 `Overfull \hbox` in `main.log` + the 89.7 pt `main_en` `\vbox`, sizes, pages and causes tabulated), the vbox traced to the page that really carries it (`main_en` 30, the `fig22` and `fig24` floats — `fig1819c` ships on 28, so the WIT-002/WIT-003 attribution is disproved) and closed with the `fig24` float `[H]` → `[!htbp]`, the Spanish preamble given the `\emergencystretch` its English twin was delivered with, and one zero-width `\allowbreak` in the box no break could reach | applied — census 13 + 1 → 0/0 (worst remaining 0 pt), `build` 0 with log gate `^!` = 0 in both logs, `validate` 0 (`images.files=26`), `pdftotext` character-identical in ES and no character removed in EN; no generator edit and no image byte touched | 2026-12-22 | [20261222_TYP-001_overfull_census_and_float_fit.md](20261222_TYP-001_overfull_census_and_float_fit.md) |
| `A1-001` | The three uncited records read again: `coxeter1973`, `moodypatera1993` and `shcherbak1988` re-read against their own works (IOP abstracts, mathnet record, Coxeter's 600-cell vertex data) and against a fresh 47-site re-scan of both manuscripts beyond CIT-002's candidate list — one cite proposed (`p11`'s 600-cell clause, `main.tex:969` / `main_en.tex:957`, plain `~\cite{coxeter1973}`, standard reference for the {3,3,5} vertex list) and two evidenced leave-uncited rulings, ending in the decision table | report only — 1 proposal + 2 recommendations; no cite placed, no record dropped, no manuscript line edited; 3 records still uncited pending the operator | 2026-12-22 | [20261222_A1-001_uncited_records_proposal.md](20261222_A1-001_uncited_records_proposal.md) |
| `EQ-001` | ES↔EN claim-level semantic divergence map: both manuscripts split at the joints they share and every paired segment compared claim by claim — all 67 statements, 61 proofs, 26 captions, 27 headings and 7 prose blocks read in full in both languages, the label/ref/cite/mark/number streams token-diffed first, each finding classified D1 to D4 with both sides quoted at file:line | report only — D1 6, D2 1, D3 1 (`main.tex:1442` "la menor representación del monstruo" vs `main_en.tex:1435` "the smallest nontrivial representation", EN correct against the paper's own McKay caption, left for the author), D4 4 (all four comment-only, 0 rendered defects); no manuscript line edited, no cite touched; verdict: cite streams byte-identical (62 tokens, 34 keys, same order) and 187 of 189 paired blocks signature-identical, so per-artifact bibliographies are safe | 2026-12-22 | [20261222_EQ-001_es_en_semantic_divergence_map.md](20261222_EQ-001_es_en_semantic_divergence_map.md) |
| `PAUD-001` | Every P mark of both manuscripts read in context: 138 occurrences (69 per file) inventoried and given individual verdicts — V1 23 with correct ids (all 51 bracketed ids resolve against the corpus, the 2 external names evidenced by NAME-001), V3 43 needing a future declaration (the handover gaps, re-confirmed), V5 3 keep, V2/V4 0 with the evidence that no P sits on a purely numerical sentence or outside a claim — plus the 43-row coverage plan in five waves (W4/W5 need rulings) and the column redesign for the witness-inventory and gaps tables (claim text as a column, element-kind columns, rendered sample) | report only — no manuscript edit, no scripted replace; validate green | 2026-12-22 | [20261222_PAUD-001_p_class_audit_verdicts_coverage_and_table_redesign.md](20261222_PAUD-001_p_class_audit_verdicts_coverage_and_table_redesign.md) |
| `RUL-001` | The operator's five ratified rulings applied: the +2 English keyword catalog (`lattices`, `quadratic field` — catalog-only, printed lines and `keywordsPrinted` untouched), `\subjclass[2020]{11R11, 11H06, 46L30, 20D08}` in both manuscripts placed by sibling precedent with the rebuild proving it on page 1, the ratified per-artifact `identity` schema + `deposit.identityArtifact` + the new equality gate (IDENT-001 §4 verbatim, deposit still EN-canonical, family port to all nine siblings per the manifest gate), the family JHEP Crossref-shape rule written into `docs/citations.md` §6 and applied to `pasterski2021`/`costello2022` with live Crossref quotes, and SIB-001's two register fixes (`01` `connes95` → 1994, `03` `ConwaySloane` → 1999 + edition 3) | applied — P1–P5 all landed; `validate` 0 and `build` 0 in `12` (49 tests, log gate `^!` = 0), `validate` 0 in `01` and `03`, port gates 0 in the other seven siblings; 7 open rows in §7 | 2026-12-22 | [20261222_RUL-001_rulings_applied.md](20261222_RUL-001_rulings_applied.md) |
