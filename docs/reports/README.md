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
| `SCF-001` | Scaffold of 12-holographic-bridge: donor, decisions, census, script run and gate status | applied | 2026-12-20 | [20261220_SCF-001_scaffold_and_gate_status.md](20261220_SCF-001_scaffold_and_gate_status.md) |
| `CIT-001` | Citation wave of 12-holographic-bridge: 37 records, registry verification, biblatex port | applied | 2026-12-20 | [20261220_CIT-001_37_record_verification.md](20261220_CIT-001_37_record_verification.md) |
| `WIT-001` | The delivered `\tier` marks become `\witness`, read site by site: apparatus, conversions, prose returns, fresh census | applied | 2026-12-20 | [20261220_WIT-001_tier_to_witness_site_by_site.md](20261220_WIT-001_tier_to_witness_site_by_site.md) |
| `FIG-001` | The delivered figure generator is wired into the family registry (routing only), and its plates are compared against the round's zip | applied | 2026-12-20 | [20261220_FIG-001_delivered_generator_wired_and_plates_compared.md](20261220_FIG-001_delivered_generator_wired_and_plates_compared.md) |
| `LEAN-001` | Lean wave: the lean project is scaffolded from the converged sibling shape, the delivered module and its naming space become snake_case English, the comments become English, and the renames propagate into both manuscripts | applied | 2026-12-20 | [20261220_LEAN-001_scaffold_naming_comments_and_build.md](20261220_LEAN-001_scaffold_naming_comments_and_build.md) |
| `VER-001` | Verification wave: the round's eleven verification scripts become a claim suite that recomputes, are registered as superseded-not-carried with their shas, and `verify:py` becomes a real gate | applied | 2026-12-20 | [20261220_VER-001_verification_scripts_ported_to_pytest.md](20261220_VER-001_verification_scripts_ported_to_pytest.md) |
| `WIT-002` | The 184 deferred tier-mark sites are re-audited against the suite and the renamed corpus: every `N` and two `P` convert with verified ids, 45 `P` stay deferred with a reason, ten tests are extended, the census is fresh | applied | 2026-12-21 | [20261220_WIT-002_deferred_sites_resolve_against_the_suite.md](20261220_WIT-002_deferred_sites_resolve_against_the_suite.md) |
