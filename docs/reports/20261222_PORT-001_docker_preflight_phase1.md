# PORT-001 — the docker preflight ported to the six idle phase-1 repositories

| Field | Value |
|---|---|
| **id** | `PORT-001` |
| **title** | Phase 1 of the family docker-preflight port: `assertDockerReachable` + `docs/installation.md` §2 from `12-holographic-bridge` `8361325` applied to `08-sp-clock`, `01-hilbert-polya`, `02-odd-zeta`, `03-crystalline-worldsheet`, `04-mersenne-cr` and `06-law-instrument` |
| **status** | applied — six ports committed locally, every `compile.ts` byte-identical to `12`'s, all three gates green in all six repos, nothing pushed |
| **date** | 2026-12-22 |
| **version** | 1.0 |

**Scope.** Executes phase 1 of `docs/reports/20261222_REC-001_family_reconciliation_recon.md`
(§7, on `wave/12-recon`): the docker preflight half (B) of the family fix, which
the 12-20 wave (A) never carried, ported to the six repos the recon marked
"port now". Every git command ran with `-c core.fileMode=false` (NTFS mount).
Nothing was pushed, no tag was created, no file outside
`scripts/tasks/compile.ts`, `docs/installation.md` and the repinned
`scripts/shared-files.json` was edited, and no repo outside the six phase-1
targets was modified. `pnpm run validate` was deliberately not run (it rebuilds
the PDFs); the three prescribed gates were. The source repo
`12-holographic-bridge` was read only (`git show 8361325`), never checked out
or stashed — this report and its index row are the only writes into it.

**Method.** The patch was extracted once, read-only, from the origin:
`git -C 12-holographic-bridge show 8361325 -- scripts/tasks/compile.ts
docs/installation.md > scratch/PORT-001_8361325.patch` (142 lines,
`docs/installation.md` +14, `compile.ts` +80/−8). Per repo, in this order:
(1) re-verify eligibility — `HEAD=main`, `git status --porcelain` empty, newest
commit ≥ 3 h old, `pnpm run manifest:check` rc=0, `sha256(scripts/tasks/compile.ts)`
== the baseline `3b25d8090e4ae0e3c8870391e032dd1eb21f75e0791586a662960c36f147426c`;
(2) `git apply --check` then `git apply` of that one patch file, then
`sha256sum` of the result; (3) `pnpm run manifest` (repin);
(4) `pnpm run manifest:check`, `pnpm run type-check`, `pnpm run test:build`
(the last capped: `timeout --signal=KILL 540 systemd-run --user --scope -p
MemoryMax=6G pnpm run test:build` — the OOM guard, never an uncapped node
suite); (5) `git add` of exactly the three paths, conventional commit with the
source commit and the verification sha in the body. A failed gate or a sha
mismatch would have reverted the repo and moved on; neither happened.

## 1. Eligibility (re-verified immediately before each port, 16:56–17:00 CST)

| repo | HEAD | dirty | newest commit before the port | age | baseline `compile.ts` | `manifest:check` | verdict |
|---|---|---|---|---|---|---|---|
| `08-sp-clock` | `main` | 0 | `79b10ae` 12-21 15:23 | 25 h | `3b25d809…` | rc=0 (53 files) | eligible |
| `01-hilbert-polya` | `main` | 0 | `61dad49` 12-21 15:15 | 25 h | `3b25d809…` | rc=0 (53) | eligible |
| `02-odd-zeta` | `main` | 0 | `809be20` 12-21 15:23 | 25 h | `3b25d809…` | rc=0 (53) | eligible |
| `03-crystalline-worldsheet` | `main` | 0 | `bb03915` 12-21 15:23 | 25 h | `3b25d809…` | rc=0 (53) | eligible |
| `04-mersenne-cr` | `main` | 0 | `d2b84ce` 12-21 15:23 | 25 h | `3b25d809…` | rc=0 (53) | eligible |
| `06-law-instrument` | `main` | 0 | `30cd7b9` 12-21 15:23 | 25 h | `3b25d809…` | rc=0 (53) | eligible |

All six were clean, on `main`, idle ≥ 25 h (the recon's snapshot was 25 h old
and still accurate), and on the identical baseline the patch was written
against. **No repo was skipped.**

## 2. Patch result and gates

| repo | applied? | `compile.ts` sha256 after the patch | == `3f337443…`? | gates (`manifest:check` / `type-check` / `test:build`) | commit |
|---|---|---|---|---|---|
| `08-sp-clock` | yes | `3f3374433e7ecb00b333d10cb390ba0603437367db8bd52c8a80c0361c47a0fa` | **yes** | 0 / 0 / 0 — 47 pass, 0 fail | `5a4e7d8dbca021989ee3fdee6f0bda39dfd85177` |
| `01-hilbert-polya` | yes | `3f3374433e7ecb00b333d10cb390ba0603437367db8bd52c8a80c0361c47a0fa` | **yes** | 0 / 0 / 0 — rc=0 | `da2a64a1202103c1323de49a7e9070f5a9612a12` |
| `02-odd-zeta` | yes | `3f3374433e7ecb00b333d10cb390ba0603437367db8bd52c8a80c0361c47a0fa` | **yes** | 0 / 0 / 0 — 47 pass, 0 fail | `af16efc66e0ec40aa2e128a355b3266f0cd234ea` |
| `03-crystalline-worldsheet` | yes | `3f3374433e7ecb00b333d10cb390ba0603437367db8bd52c8a80c0361c47a0fa` | **yes** | 0 / 0 / 0 — 47 pass, 0 fail | `44d7dae2b73c52e7c8331f2ea9e5417f965f7ccc` |
| `04-mersenne-cr` | yes | `3f3374433e7ecb00b333d10cb390ba0603437367db8bd52c8a80c0361c47a0fa` | **yes** | 0 / 0 / 0 — 47 pass, 0 fail | `32546ec5baafc0f314a0757075b5b0ae46ce8720` |
| `06-law-instrument` | yes | `3f3374433e7ecb00b333d10cb390ba0603437367db8bd52c8a80c0361c47a0fa` | **yes** | 0 / 0 / 0 — 47 pass, 0 fail | `9225537991b1ea9f86f1e519bce133a4ca62dc82` |

\* Every commit hash above was read back from the repository with
`git log -1 --format=%H` after the commit, not from the writer's memory.

**Byte-identity verification (the acceptance criterion of REC-001 §4).** In all
six repos `sha256(scripts/tasks/compile.ts)` after the patch — measured both
before the commit and again after it — equals
`3f3374433e7ecb00b333d10cb390ba0603437367db8bd52c8a80c0361c47a0fa`, the exact
sha256 of `12-holographic-bridge`'s own file (re-measured on the source: same
value). Identical baseline (`3b25d809…`) + identical patch (`8361325`) =
identical result, as the recon predicted. No repo needed a sha exception.

**Repins.** `pnpm run manifest` rewrote `scripts/shared-files.json` in each repo
("53 files, sha256"), refreshing the `compile.ts` and `docs/installation.md`
digests; nothing else in the working tree changed (verified with
`git status --porcelain` after each repin: exactly the three paths).
A post-commit `pnpm run manifest:check` re-ran green (rc=0) in all six, so the
committed pins match the committed bytes.

**Commits.** Each commit carries the subject
`fix(build): fail fast when the docker daemon rejects the client (port of
12-holographic-bridge 8361325)` and a body naming the source commit
(`83613256a5de975c7145f316ab1e5c5f9cebea19`, 2026-12-21 15:59 CST, Victor
Gonzalez) and the verification sha. Staged paths were exactly
`scripts/tasks/compile.ts`, `docs/installation.md`, `scripts/shared-files.json`
in every repo; no other file was staged, nothing was tagged, nothing was
pushed. All six repos remain clean (`git status --porcelain` empty) with
`HEAD=main`.

## 3. Skips

**None.** Every phase-1 repo passed the eligibility re-check; no repo was
dirty, off `main`, recently committed, or off-baseline.

## 4. What the port adds (unchanged from the source)

`assertDockerReachable()` — a `docker info` probe before round 1 that fails fast
and names the surviving-`systemd --user` group-token cause when the daemon
rejects the client; a docker-layer rejection decoded in the failure path
instead of a missing-log tail; and `docs/installation.md` §2 documenting the
nuance (`groups` must list `docker`, else `sg docker -c …` or a reboot).

## 5. Post-commit verification sweep

Re-read from the repositories after the last commit (`git log -1 --format='%H
%s'`, `sha256sum`, `git status --porcelain`, `pnpm run manifest:check`):

```
08-sp-clock              main  clean  3f337443…  5a4e7d8dbca021989ee3fdee6f0bda39dfd85177  manifest:check rc=0
01-hilbert-polya         main  clean  3f337443…  da2a64a1202103c1323de49a7e9070f5a9612a12  manifest:check rc=0
02-odd-zeta              main  clean  3f337443…  af16efc66e0ec40aa2e128a355b3266f0cd234ea  manifest:check rc=0
03-crystalline-worldsheet main clean  3f337443…  44d7dae2b73c52e7c8331f2ea9e5417f965f7ccc  manifest:check rc=0
04-mersenne-cr           main  clean  3f337443…  32546ec5baafc0f314a0757075b5b0ae46ce8720  manifest:check rc=0
06-law-instrument        main  clean  3f337443…  9225537991b1ea9f86f1e519bce133a4ca62dc82  manifest:check rc=0
```

`3f337443…` abbreviates the full target
`3f3374433e7ecb00b333d10cb390ba0603437367db8bd52c8a80c0361c47a0fa`.

## 6. Open rows

1. **Phase 2 repos, re-checked at 17:00 CST** (preconditions, all still unmet):
   `05-kkgt` — `M deposits.json` still dirty (someone else's deposit work);
   `11-ledger` — clean, on `main`, but its last commit is 12-22 15:33 (≈90 min
   old, below the 2 h precondition) and it has **no remote** (push N/A);
   `07-rep-wh` — clean, on `main`, last commit 12-22 15:18 (v0.5.0 release
   session, ≈100 min old) → wait; `09-hcp` — still on `wave/suite-s1`
   (S1 lot 5/32, `e402a97` 16:24) with 6 dirty files → needs patch (A) *then*
   (B); `10-graph-ontology` — still on `feat/claims-registry` (`0ef8dc5` 16:17,
   M1–M6 off `main`, no remote) → (B) as a three-way merge keeping `deferSwap`,
   expected sha ≠ `3f337443…`.
2. **Nothing is pushed.** The six phase-1 repos are now 23–35 commits ahead of
   their `origin/main`; the port commits sit on local `main` awaiting an
   explicit push order.
3. `01-hilbert-polya`'s `test:build` was recorded as rc=0 but its
   tests/pass/fail lines were not captured separately (the log was rotated by
   the next repo's run); the other five all reported 47 tests / 47 pass / 0
   fail. Non-blocking, worth a re-read if the count matters.
4. 12's manifest tracks **52** shared files vs **53** in every sibling
   (`scripts/tasks/verify-citations.ts` unpinned here) — REC-001 §4's pre-existing
   drift, untouched by this port.
5. REC-001 §9 rows 1–11 (05-granularity exemption, 12's `feat/claims-registry`
   merge + `generate:claims` obligation, the stale `www`/`10` branches, the
   `+0000` commit offset in `07-rep-wh`, the A12 roster re-update) are all
   untouched by phase 1 and still open.
6. This report's index row in `docs/reports/README.md` was written while the
   file was clean on `main`; neither the report nor the row has been committed
   in `12-holographic-bridge` (three live waves share that tree, and no commit
   there was ordered).

---

## Related documents

- `docs/reports/20261222_REC-001_family_reconciliation_recon.md` (on
  `wave/12-recon`) — §4 the matrix, §7 phase 1, the mandate this report executes.
- `docs/installation.md` §2 — where the preflight's messages point.
- `12-holographic-bridge` `8361325` — the source commit of the port.
