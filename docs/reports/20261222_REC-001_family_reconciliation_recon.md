# Family reconciliation recon: branch, commit and `compile.ts` state across the omega-pcf family

| Field | Value |
|---|---|
| **id** | `REC-001` |
| **title** | Family reconciliation recon: per-repo state, active-session signals, the `compile.ts` docker-port matrix, the branch inventory, the claims-registry map, an ordered collision-aware landing plan and the deferred A12 status checklist |
| **status** | report only — no repository state changed apart from this report and its index row |
| **date** | 2026-12-22 |
| **version** | 1.0 |

**Scope.** The fourteen family repositories under `/run/media/aficio/Media/dev/`
(`01-hilbert-polya`, `01-primitive-complex-field-dup`, `02-odd-zeta`,
`03-crystalline-worldsheet`, `04-mersenne-cr`, `05-granularity`, `05-kkgt`,
`06-law-instrument`, `07-rep-wh`, `08-sp-clock`, `09-hcp`, `10-graph-ontology`,
`11-ledger`, `12-holographic-bridge`) plus
`/home/aficio/Documents/DevelopmentV2/www.omega-pcf.com`. Every git command ran
with `-c core.fileMode=false` (NTFS mount). Nothing was edited, committed,
pushed, merged, checked out or stashed anywhere except this report and its index
row, which land on `wave/12-recon` from `main` of 12-holographic-bridge, merged
`--no-ff`, not pushed. Snapshot window: **2026-12-22 16:30–16:45 CST** — the
window matters, because 09-hcp, 10-graph-ontology, 11-ledger, 07-rep-wh and
12-holographic-bridge were all committing or running tests inside it.

**Method.** Per repo: `git log -3`, `git for-each-ref refs/heads` with
committer dates, `git status --porcelain` (count), `git rev-list --left-right
--count main...origin/main`, `git tag --sort=-creatordate`, `git branch --merged
main`; `sha256` of `scripts/tasks/compile.ts` read as bytes (both the working
tree and, per ref, `git show <ref>:scripts/tasks/compile.ts` captured in binary);
the pin read from `scripts/shared-files.json`; `pnpm run manifest:check` run in
every repo that has `node_modules` (read-only: `scripts/tasks/manifest.ts` calls
`check()` under `--check` and only `write()` calls `writeFileSync`, line 175-176);
recency measured with `--date=format-local:` (one commit in the family carries a
`+0000` offset, see §8 row 10).

---

## 1. Per-repo state (snapshot 16:30–16:45 CST, 2026-12-22)

| repo | last commit (local) | HEAD | uncommitted | main vs origin/main (ahead/behind) | tags (newest) |
|---|---|---|---|---|---|
| `01-hilbert-polya` | `61dad49` 12-21 15:15 fix(witness): port the census span exclusion… | `main` | 0 | 22 / 0 | v2.8.0 (97) |
| `01-primitive-complex-field-dup` | `934e6b1` 11-17 01:03 docs: extend the style guide… | `main` | 1 (`?? .claude/`) | 1 / 0 | — |
| `02-odd-zeta` | `809be20` 12-21 15:23 feat(claims): count the Spanish statement kinds | `main` | 0 | 22 / 0 | v2.4.0 (61) |
| `03-crystalline-worldsheet` | `bb03915` 12-21 15:23 feat(claims): count the Spanish statement kinds | `main` | 0 | 22 / 0 | v1.5.0 (27) |
| `04-mersenne-cr` | `d2b84ce` 12-21 15:23 feat(claims): count the Spanish statement kinds | `main` | 0 | 23 / 0 | v0.7.0 (29) |
| `05-granularity` | `3cef343` 12-04 14:54 fix(release): run non-interactive by design… | `master` | 4 (`.zenodo.json`, `CITATION.cff`, `build/document-v0.1.0.pdf`, `checksums.txt`) | **no remote** | — |
| `05-kkgt` | `838c928` 12-21 15:23 feat(claims): count the Spanish statement kinds | `main` | 1 (`M deposits.json`) | 21 / 0 | v0.10.0 (9) |
| `06-law-instrument` | `30cd7b9` 12-21 15:23 feat(claims): count the Spanish statement kinds | `main` | 0 | 22 / 0 | v0.4.0 (4) |
| `07-rep-wh` | `a190ba9` **12-22 15:18** chore: release v0.5.0 | `main` | 0 | 0 / 0 (in sync) | v0.5.0 (6) |
| `08-sp-clock` | `79b10ae` 12-21 15:23 feat(claims): count the Spanish statement kinds | `main` | 0 | 34 / 0 | v0.4.0 (3) |
| `09-hcp` | `e402a97` **12-22 16:24** test(suite): move the sprint60 checks… (S1 lot 5/32) | `wave/suite-s1` | **6** | 17 / 0 | v0.2.0 (1) |
| `10-graph-ontology` | `0ef8dc5` **12-22 16:17** feat(claims): M6 … F1-F9 green | `feat/claims-registry` | 0 | **no remote** | — |
| `11-ledger` | `0d88ec2` **12-22 15:33** docs(reports): promote the handoff plan to the delivered L13 handover | `main` | 0 | **no remote** | — |
| `12-holographic-bridge` | `main` = `564ff4c` 12-22 13:11; new commits `d3878ad` 16:40 and later on `wave/*` | churned `wave/12-lean-native-decide` (16:40) → `wave/12-editorial-splits` (16:44) during this recon | **6** | 0 / 0 | v0.2.0 (1) |
| `www.omega-pcf.com` | `995bad1` **12-22 15:05** fix(site): write the holographic-bridge entry in English | `main` | 0 | 0 / 0 | v5.5.1 (39) |

Every family repo except `05-granularity` and `10`/`11` has `origin`
(`https://github.com/omega-pcf/<repo>.git`); `05-granularity`, `10-graph-ontology`
and `11-ledger` are **local-only** (no remote at all), so "ahead of origin" is
N/A for them, not zero.

## 2. Recency as the active-session proxy

Commit timestamps in the last ~2 hours (measured 16:30–16:45 CST), plus the
corroborating working-tree evidence:

| repo | newest commit | age at 16:44 | corroborating evidence | verdict |
|---|---|---|---|---|
| `09-hcp` | `e402a97` 16:24 | 20 min | `uv run pytest tests/ -q` **running live** (pid 312460/312469 in `09-hcp/.venv`, 419 s elapsed at 16:44); 6 dirty files; `tests/__pycache__/*.pyc` 9 min old | **ACTIVE — hard evidence** |
| `10-graph-ontology` | `0ef8dc5` 16:17 | 27 min | HEAD on the unmerged `feat/claims-registry`; `tests/__pycache__/conftest…pyc` 27 min old | **ACTIVE** |
| `11-ledger` | `0d88ec2` 15:33 | 71 min | `docs/reports/20261222_handover_11-ledger.md` written 69 min ago | **ACTIVE** |
| `07-rep-wh` | `a190ba9` 15:18 | 86 min | `CHANGELOG.md` touched 73 min ago; release v0.5.0 just cut | **ACTIVE** |
| `www.omega-pcf.com` | `995bad1` 15:05 | 99 min | three-commit site edit run | recent (borderline) |
| `12-holographic-bridge` | `main` 13:11, but `d3878ad` 16:40 on `wave/12-lean-native-decide`, then HEAD moved again to `wave/12-editorial-splits` at 16:44 | <5 min (working files) | 6 dirty files (`.zenodo.json`, `CITATION.cff`, `README.md`, `package.json`, …); `docs/figures.md` modified 5 min ago; two branches created/switched inside the snapshot window | **ACTIVE — the operator did not list it** |
| `01…08`, `05-kkgt` | 12-21 15:15–15:23 | ~25 h | working trees clean except `05-kkgt` (1 file) | idle |
| `05-granularity`, `01-primitive-complex-field-dup` | 12-04 / 11-17 | days–weeks | dirty, but no session evidence | idle/stale |

The operator's four (09, 11, 07, 10) are all confirmed; **12-holographic-bridge
is a fifth active session** and must be treated as such by anything that plans to
touch it (this report does not — see §7 phase 0).

## 3. The two fixes, distinguished (they are not one thing)

**(A) The 2026-12-20 family wave** — one commit, subject
`fix(build): fail fast on a missing Docker client; byte-identity asserts by
digest`, present in **01, 02, 03, 04, 05-kkgt, 06, 07, 08, 11** (`2d3422d` in
07-rep-wh, 14:29–14:43 CST). Its `compile.ts` hunk is only the `dependencyHint`
block (+12/−1, spawn-level failure naming the missing docker CLI); its second
half is the byte-identity digest in `scripts/tests/release-dates.test.ts`.
So the standing claim "the wave reached 01-08 and 11-ledger" is **true for this
commit** — the byte evidence that "contradicts" it (§ known fact (a)) is
measuring a *different, later* fix. Proof: the post-wave blob of
`scripts/tasks/compile.ts` is git oid `f5bbeff5a1b3…`, whose sha256 is
`3b25d8090e4a…` — exactly the file held by 01/02/03/04/05-kkgt/06/07/08/11.

**(B) The 12-21 preflight port** — `8361325` in 12-holographic-bridge,
`fix(build): fail fast when the docker daemon rejects the client`, 2026-12-21
15:59 CST by Victor Gonzalez (`docs/installation.md` +14, `compile.ts` +80/−8):
adds `assertDockerReachable()` (a `docker info` probe before round 1), decodes a
docker-layer rejection in the failure path instead of printing a missing-log
tail, and documents the surviving-`systemd --user` group-token nuance. Its
resulting file is sha256 `3f3374433e7e…`, repinned locally by `3d26040`
`chore(manifest): repin compile.ts after the docker preflight port` (both commits
are ancestors of `12`'s `main` — verified with `git merge-base --is-ancestor`).
**This half exists in 12-holographic-bridge and nowhere else in the family.**

**(B') the digest half of (A)** — `scripts/tests/release-dates.test.ts` line 175
in 12: *"Byte-identity via Buffer.equals (never strict deepEqual on Buffers…"*.
Present in **01, 02, 03, 04, 05-kkgt, 06, 07, 08, 10, 11, 12**; **absent in
`09-hcp`** (lines 137-139 still `assert.deepEqual` over `Buffer`s) and in
`05-granularity` (no `scripts/tests/` at all). 10-graph-ontology carries both
halves of (A) without the wave commit — they arrived inside its own `c91c125`
`fix(build): defer the publish until every gated round succeeds (spec §4)`
(12-20 13:34).

**09-hcp's `compile.ts` is byte-identical to the pre-wave blob**
(`a8d56aa387dc…` == sha256 of `2d3422d^:scripts/tasks/compile.ts`, git oid
`1400f9e6fa9c…`): it never received the 12-20 wave at all, so it needs (A) *and*
(B).

## 4. The `compile.ts` reconciliation matrix

`sha` is the sha256 of the working-tree bytes (identical to the bytes of that
repo's `main`, verified per ref). `manifest:check` was actually executed
(read-only, `node_modules` present in all 12 repos that have the script).

| repo | `compile.ts` sha256 | pin matches its own bytes? | docker fix (B) present? | recommended action |
|---|---|---|---|---|
| `01-hilbert-polya` | `3b25d8090e4a…` | **yes** — `manifest ✓ 53 shared files match` rc=0 | no (has (A)'s hint only) | **port now** (§7 phase 1) |
| `01-primitive-complex-field-dup` | n/a — no `scripts/` | n/a — no `scripts/shared-files.json` | n/a | skip: docs-only repo |
| `02-odd-zeta` | `3b25d8090e4a…` | **yes** (53 files, rc=0) | no | **port now** |
| `03-crystalline-worldsheet` | `3b25d8090e4a…` | **yes** (53 files, rc=0) | no | **port now** |
| `04-mersenne-cr` | `3b25d8090e4a…` | **yes** (53 files, rc=0) | no | **port now** (its `feat/claims-registry` is merged → no collision) |
| `05-granularity` | `8481c9e343c9…` (8 574 B, pre-`COMPILATION_ROUNDS` lineage) | **n/a** — no `scripts/shared-files.json`, no `manifest` script | no | **do not touch**: different lineage, `master` only, no remote, 4 dirty files → separate decision (§8 row 1) |
| `05-kkgt` | `3b25d8090e4a…` | **yes** (53 files, rc=0) | no | port in phase 2, after `M deposits.json` clears |
| `06-law-instrument` | `3b25d8090e4a…` | **yes** (53 files, rc=0) | no | **port now** |
| `07-rep-wh` | `3b25d8090e4a…` | **yes** (53 files, rc=0) | no | wait (§7 phase 2): v0.5.0 release session, last commit 86 min ago |
| `08-sp-clock` | `3b25d8090e4a…` | **yes** (53 files, rc=0) | no | **port now** (both its `wave/*` branches are merged) |
| `09-hcp` | `a8d56aa387dc…` (= pre-wave blob) | **yes** (53 files, rc=0 — the pin tracks the older bytes) | no — and it lacks (A)'s hint too | wait: live session (§7 phase 2); needs **(A) then (B)** |
| `10-graph-ontology` | `42cd25e670e0…` = baseline **+ the `deferSwap` feature** | **yes** (53 files, rc=0) | no | wait: live session; port must be a **3-way merge, never a file overwrite** — overwriting would delete `deferSwap` (§7 phase 2) |
| `11-ledger` | `3b25d8090e4a…` | **yes** (53 files, rc=0) | no | wait: session last committed 71 min ago |
| `12-holographic-bridge` | `3f3374433e7e…` | **yes** (`manifest ✓ 52 shared files match`, rc=0; pin refreshed by `3d26040`) | **YES — the only repo that has it** | nothing to do; origin of the port |
| `www.omega-pcf.com` | n/a — no `scripts/` | n/a | n/a | skip |

Note the 52-vs-53 file count: 12's manifest does not list
`scripts/tasks/verify-citations.ts` (08 pinned it in `f4b1e17`) — pre-existing
and unrelated to the port, tracked as an open row (§8 row 8).

**Acceptance criterion for every port:** after the patch,
`sha256(scripts/tasks/compile.ts)` must be exactly
`3f3374433e7ecb00b333d10cb390ba0603437367db8bd52c8a80c0361c47a0fa` for every repo
whose baseline is `3b25d8090e4a…` (byte-identical baseline + identical patch ⇒
identical result). Exceptions: `09-hcp` (two patches, same target),
`10-graph-ontology` (result = `3f337443…` **plus** the `deferSwap` hunk — verify
by `diff` against 12, not by hash), `05-granularity` (out of scope).

## 5. Branch inventory (every non-main branch in the family)

| repo | branch | last commit | merged into `main`? | same-file conflict with the port? |
|---|---|---|---|---|
| `04-mersenne-cr` | `feat/claims-registry` | `ed3ab9c` 12-21 12:10 | **MERGED** | no (same `compile.ts` as main) |
| `08-sp-clock` | `wave/bib-nattags` | `e5956e6` 12-20 22:44 | **MERGED** | no |
| `08-sp-clock` | `wave/q7-quote-verification` | `32eb62d` 12-20 16:28 | **MERGED** | no |
| `09-hcp` | `feat/claims-registry` | `41f70ec` 12-22 11:51 | **MERGED** | no |
| `09-hcp` | `wave/suite-s1` | `e402a97` 12-22 16:24 | **UNMERGED — active** (S1 lots 1–5 of 32) | no (`a8d56aa3…`, same as main) |
| `10-graph-ontology` | `chore/figures-shared` | `c738952` 12-20 22:39 | **UNMERGED — stale (2 days)** | no |
| `10-graph-ontology` | `feat/claims-registry` | `0ef8dc5` 12-22 16:17 | **UNMERGED — active, checked out** (M1–M6, none of it on `main`) | no (same `42cd25e6…` as main), but its *own* `deferSwap` divergence makes a naive port destructive |
| `11-ledger` | `chore/figures-shared` | `f335be0` 12-20 22:38 | **MERGED** | no |
| `11-ledger` | `feat/registry-consumption` | `fb8c42f` 12-21 12:28 | **MERGED** | no |
| `12-holographic-bridge` | `feat/claims-registry` | `193aa77` 12-21 15:47 (contains `084a6a7`) | **UNMERGED** | yes: carries the pre-port `3b25d8090e4a…` file — if it is merged later it needs the port re-applied on top |
| `12-holographic-bridge` | `wave/12-lean-native-decide` | `d3878ad` 12-22 16:40 | **UNMERGED — active** | no (`3f337443…`) |
| `12-holographic-bridge` | `wave/12-editorial-splits` | 12-22 16:44 (HEAD during this recon) | **UNMERGED — active** | no (`3f337443…`) |
| `12-holographic-bridge` | `wave/12-identity-en` | `564ff4c` 12-22 13:11 | MERGED (== `main` tip) | no |
| `12-holographic-bridge` | 13 older `wave/12-*` (`scaffold`, `artifacts`, `citations`, `witness`, `figures`, `lean`, `witness-completion`, `docs`, `tests`, `lean-audit`, `witness-reform`, `cites`, `name-verification`) | 12-20 16:44 → 12-22 12:43 | **all MERGED** (ancestors of `main`, verified) | they carry the pre-port `3b25d8090e4a…` file only because they predate `8361325` — never re-open one without re-applying the port |
| `05-granularity` | `master` (its only branch; there is no `main`) | `3cef343` 12-04 14:54 | n/a — it *is* the trunk | n/a |
| `www.omega-pcf.com` | `chore/astro-upgrade` | `5d2a21b` 12-05 10:29 | **UNMERGED — stale (17 days)** | n/a |

Stale unmerged branches to triage: `www` `chore/astro-upgrade`,
`10` `chore/figures-shared`, `12` `feat/claims-registry` (see §6), plus the
three active ones (09/10/12) which must be left alone.

## 6. The claims-registry footprint (SPEC-002 §7, `omega-pcf/claims@1`)

| repo | `feat/claims-registry` branch | `generate:claims` on `main` | `claims.json` on `main` | `tests/test_claims.py` on `main` | SPEC-002 §7 commit |
|---|---|---|---|---|---|
| `01-hilbert-polya` | — | yes | yes | **no** | `dc0dd49` 12-21 13:27 |
| `02-odd-zeta` | — | yes | yes | yes (+ `test_v_layer_claims.py`) | `bbb250b` 12-21 13:37 |
| `03-crystalline-worldsheet` | — | yes | yes | yes | `210e851` 12-21 13:36 |
| `04-mersenne-cr` | present, **merged** (`ed3ab9c`) | yes | yes | yes | `ed3ab9c` via merge `32e56c0` 12-21 13:04 |
| `05-granularity` | — | no | no | no | — |
| `05-kkgt` | — | yes | yes | yes | `4264326` 12-21 13:36 |
| `06-law-instrument` | — | yes | yes | yes | `2f12d82` 12-21 13:27 |
| `07-rep-wh` | — | yes | yes | **no** | `25fc68c` 12-21 13:27 |
| `08-sp-clock` | — | yes | yes | yes | `40b0a1a` 12-21 13:28 |
| `09-hcp` | present, **merged** (`41f70ec` 12-22 11:51) | yes | yes | yes | `2520a0f` 12-21 |
| `10-graph-ontology` | present, **UNMERGED, checked out** | **no on `main`** (`main` has its own `scripts/claims.json` + `scripts/tasks/claims.ts`); **yes on the branch** | no | no on `main`; yes on the branch | `f547c2c` 12-21 13:25 — **not an ancestor of `main`**; the whole M1–M6 milestone (`4e8aa0f` … `0ef8dc5`) sits on the branch |
| `11-ledger` | — (consumer: `feat/registry-consumption` merged) | no (consumes) | no | `tests/test_claims_contract.py` + `docs/specs/20261221_claims_v1.schema.json` | `80a6cea` / `c149b94` (§7 consumption), `50709e7` (§5, 12-22 13:30), SPEC-003 LinkML eval `405a058` 12-22 15:29 |
| `12-holographic-bridge` | present, **UNMERGED** (`193aa77`, contains `084a6a7` 12-21 13:25 by Victor Gonzalez) | **no on `main`** | no | no on `main` | `084a6a7` + `193aa77` add `claims.json`, `scripts/generate/claims.py`, `tests/fixtures/claims_v1.schema.json`, `tests/test_claims.py`, `package.json` +1 line (diff `main...branch`: 5 files, +2 879) |

Interaction (known fact (c), confirmed): merging 12's `feat/claims-registry`
introduces `tests/test_claims.py` **and** the `generate:claims` script in the
same diff, so `pnpm run generate:claims` must be re-run (or the committed
`claims.json` refreshed) before `pytest` is green — this is the CIT-002 note,
and it applies verbatim to 12 today (nothing of the registry exists on `main`).
Repo-side gaps worth an explicit decision: `01` and `07` emit `claims.json`
without a `test_claims.py`, and `07` also lacks the schema fixture.

## 7. The reconciliation plan (ordered, collision-aware)

### Phase 0 — preconditions, and what NOT to do (evidence: §1, §2, all measured 16:30–16:45)

- **Never touch a repo with another session's uncommitted changes:** `09-hcp` (6
  files + a live `pytest`, pid 312460), `12-holographic-bridge` (6 files, HEAD
  hopping between two `wave/*` branches), `05-kkgt` (1 file), `05-granularity`
  (4 files), `01-primitive-complex-field-dup` (1 untracked `.claude/`).
- **Never check out anything in `09`, `10` or `12` right now** — their HEAD is on
  a session's branch (`wave/suite-s1`, `feat/claims-registry`, and 12's churning
  `wave/*`). Switching would carry that session's dirty tree with it.
- **Never overwrite `scripts/tasks/compile.ts` in `10-graph-ontology`** — its
  `42cd25e670e0…` carries the `deferSwap` feature (45 diff lines vs baseline);
  a copy-from-12 would silently delete it.
- **Never push without an order.** `01`–`09` are already 17–34 commits ahead of
  their `origin/main`; `05-granularity`, `10` and `11` have no remote at all.
- **Never run `pnpm run manifest` (write mode) in a repo you have not just
  ported** — it rewrites `scripts/shared-files.json`; `manifest:check` is the
  read-only gate (and was the only manifest command run in this recon).

### Phase 1 — port now (idle: `HEAD=main`, dirty 0, last commit ≥ 24 h old, `manifest:check` green)

Order is arbitrary within the phase; each step is independent, so a failure in
one does not block the others. Per repo:

1. `08-sp-clock` → 2. `01-hilbert-polya` → 3. `02-odd-zeta` → 4. `03-crystalline-worldsheet` → 5. `04-mersenne-cr` → 6. `06-law-instrument`.

Evidence for eligibility (each measured): `HEAD=main`, `git status --porcelain`
empty, last commit 12-21 15:15–15:23 (≥25 h), `manifest:check` rc=0 in 0.5–0.8 s,
`compile.ts == 3b25d8090e4a…` (byte-identical baseline ⇒ the same patch applies
cleanly), no unmerged branch touching `compile.ts` (§5).

Command sequence per repo (the operator's standing gate order):
```bash
git -c core.fileMode=false checkout main          # already on main in phase 1
# apply the 8361325 patch to scripts/tasks/compile.ts + docs/installation.md §2
pnpm run manifest                                # repin scripts/shared-files.json
pnpm run manifest:check                          # read-only gate, must print "manifest ✓"
pnpm run type-check                              # tsc --noEmit
pnpm run test:build                              # the tsx --test suite
git -c core.fileMode=false add scripts/tasks/compile.ts scripts/shared-files.json docs/installation.md
git -c core.fileMode=false commit -m "fix(build): fail fast when the docker daemon rejects the client (port of 12-holographic-bridge 8361325)"
```
Verification after each commit: `sha256sum scripts/tasks/compile.ts` ==
`3f3374433e7ecb00b333d10cb390ba0603437367db8bd52c8a80c0361c47a0fa` and
`pnpm run manifest:check` rc=0. **No push.**

### Phase 2 — wait for the session to settle, then port (same commands, extra preconditions)

7. `05-kkgt` — precondition: `M deposits.json` gone (someone else's deposit work) and `HEAD=main`.
8. `11-ledger` — precondition: no commit for ≥2 h **and** `HEAD=main` (it was today's L13 handover; note it has **no remote**, so "push" is N/A).
9. `07-rep-wh` — precondition: the v0.5.0 release session done (it was 86 min old at snapshot and had just cut a tag); repo is in sync with `origin/main`, so this is the first repo where a push would actually be visible — still wait for the order.
10. `09-hcp` — precondition: `wave/suite-s1` merged or parked, `git status` empty, `pytest` not running. Then **two** patches in order: (A) the 12-20 `dependencyHint` + `release-dates.test.ts` digest (`2d3422d` equivalent), then (B) the `8361325` preflight; repin with `pnpm run manifest`; gates; target hash `3f337443…`. (Evidence: its file == the pre-wave blob `a8d56aa3…`, §3.)
11. `10-graph-ontology` — precondition: `feat/claims-registry` merged into `main` (M1–M6 are all on it, §6) and `HEAD=main`. Apply (B) as a **three-way merge** (it already has (A) via `c91c125`), keep `deferSwap`; verify with `git diff 12-holographic-bridge/main -- scripts/tasks/compile.ts` showing only the `deferSwap` hunk, then `pnpm run manifest` + the three gates. Expected hash is **not** `3f337443…`.
12. `12-holographic-bridge` — **no action** (already the origin, §4). Its own active session must finish first for anything else in that repo.

### Phase 3 — deliberately out of scope

13. `05-granularity` — do not port: pre-`COMPILATION_ROUNDS` lineage, no manifest, no remote, dirty. Decide exemption vs a backport as its own report (§8 row 1).
14. `01-primitive-complex-field-dup`, `www.omega-pcf.com` — no `compile.ts`, nothing to reconcile.
15. Pushing phase 1/2 commits — only on explicit order, and only to repos that have an `origin`.

### What this wave explicitly does not do

- Does not touch `09`, `10`, `11`, `07` (their sessions' repos) before their commits settle; does not touch `12`'s working tree at all.
- Does not merge `feat/claims-registry` anywhere (12's merge carries the `generate:claims` obligation, §6).
- Does not re-run `pnpm run manifest` outside a port, does not `stash`, does not `push`, does not delete any stale branch.

## 8. A12 — deferred status re-update of the active conversations (checklist, NOT an action)

Re-update of the roster/status entries for `09-hcp`, `11-ledger`, `07-rep-wh`,
`10-graph-ontology` is **deferred**. When it is authorised, each entry needs at
least these facts (all captured here as of 2026-12-22 16:44 CST):

- **`09-hcp`** — current branch `wave/suite-s1`, progress **S1 lot 5/32** (`e402a97` 16:24; lots 1–5 committed 14:59–16:24); 6 dirty files (`tests/README.md`, `tests/SECTION_NODE_MAP.md`, `tests/src/hcp/consolidado.py`, `tests/src/hcp/runner.py`, deleted `tests/test_sprint62.py`, new `tests/test_soft_sector_memory_tower.py`); a `pytest tests/ -q` run live at 16:44 (419 s, pid 312460); `main` = `2b46c45` 12-22 12:20, 17 ahead of `origin/main`; `feat/claims-registry` already merged; `compile.ts` = `a8d56aa3…` (**pre-12-20-wave** → the port list in §4 says wait); tag `v0.2.0`.
- **`11-ledger`** — `main` = `0d88ec2` 15:33 "promote the handoff plan to the delivered L13 handover"; earlier today `405a058` 15:29 (SPEC-003 canonical-LinkML evaluation) and `50709e7` 13:30 (SPEC-002 §5 `bf_coverage`); **no remote** (local-only); both non-main branches merged; dirty 0; carries `tests/test_claims_contract.py` (consumer side, no `generate:claims`); `compile.ts` = `3b25d8090e4a…` → phase 2.
- **`07-rep-wh`** — `main` = `a190ba9` "chore: release v0.5.0" (stored with a `+0000` offset, i.e. 21:18Z = 15:18 CST), tag `v0.5.0` cut, repo **in sync** with `origin/main` (0/0), dirty 0, `CHANGELOG.md` touched 73 min before the snapshot; `compile.ts` = `3b25d8090e4a…` → phase 2 (after the release session).
- **`10-graph-ontology`** — HEAD = `feat/claims-registry` = `0ef8dc5` 16:17, milestone **M6** (figure/measurement claims complete, F1–F9 green) with M1–M5 (`4e8aa0f`, `01c032d`, `a468007`, `811b585`, `1dc18bc`) **entirely off `main`** (`main` still `6af38cd` 12-21 13:06); **no remote**; dirty 0; `compile.ts` = `42cd25e670e0…` (`deferSwap`) → phase 2, 3-way merge only; `chore/figures-shared` stale unmerged; `pytest` bytecode 27 min old.
- Cross-cutting: the roster must also record that **12-holographic-bridge was a fifth active session** during this recon (two `wave/*` branches created/switched between 16:40 and 16:44, 6 dirty files) even though the operator named only four.

## 9. Open rows

1. `05-granularity`: port, backport-only, or declare exempt? (older lineage, no manifest, no remote, 4 dirty files, last commit 12-04.)
2. `09-hcp`: does its suite wave (`wave/suite-s1`, 5/32) land before the (A)+(B) port, and who re-runs the port list after it merges?
3. `10-graph-ontology`: M1–M6 live only on an unmerged branch with **no remote** — merge order and destination undecided; the port waits on it.
4. 12's `feat/claims-registry` (`084a6a7`/`193aa77`): merge order vs the mandatory `pnpm run generate:claims` re-run (CIT-002 obligation), and its `compile.ts` is pre-port.
5. `01-hilbert-polya` and `07-rep-wh` emit `claims.json` without `tests/test_claims.py` (`07` also lacks the schema fixture) — intended or a gap?
6. `01-primitive-complex-field-dup`: 1 untracked `.claude/` and 1 unpushed commit since 11-17.
7. Stale unmerged branches: `www` `chore/astro-upgrade` (12-05), `10` `chore/figures-shared` (12-20).
8. 12's manifest tracks 52 shared files vs 53 in every sibling — `scripts/tasks/verify-citations.ts` is unpinned here (08 pinned it in `f4b1e17`); intentional?
9. The 12-20 wave's "green gates" were not re-verified today beyond `manifest:check` (rc=0 in all 12); `type-check`/`test:build`/`pytest` were deliberately not run in this read-only recon.
10. `07-rep-wh`'s release commit carries a `+0000` offset while every other family commit is `-0600` — clock/timezone of that session worth confirming (it shifts naive `git log` dates by 6 h).
11. `www.omega-pcf.com` `chore/astro-upgrade` (12-05) and its relationship to the `v5.5.x` tag series.

---

## Related documents

- `docs/installation.md` §2 — where the docker preflight's messages point (`8361325`).
- `docs/reports/20261221_CIT-002_addressing_layer_by_reading.md` — the `generate:claims` obligation recorded for the registry merge.
- `docs/reports/20261221_NAME-001_witness_id_verification_by_content.md` — the last report to record a `manifest:check` drift attribution (§7 there).
