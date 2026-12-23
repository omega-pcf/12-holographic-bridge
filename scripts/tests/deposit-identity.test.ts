/**
 * Deposit identity gate — IDENT-001 §4 rules (c)/(e), ratified RUL-001 P3.
 *
 * `artifacts[].identity` is the per-artifact language/title/abstract triple
 * (the manuscript's OWN identity, additive beside `keywordsPrinted`), and
 * `deposit.identityArtifact` names the artifact whose identity the deposit
 * renders — the current behaviour made explicit (rule (c)). The top-level
 * `description` / `metadata.abstract` / `metadata.language` stay THE
 * canonical work identity the CFF, Zenodo and README projections render;
 * this gate turns "the deposit renders the canonical identity" from an
 * architectural intention into a build failure: the named artifact's
 * identity block must state exactly the top-level triple (rule (e)),
 * *when both exist* — a repository without the declaration has nothing to
 * assert, so the gate is vacuous there by design, not wrong.
 *
 * `keywords` is deliberately NOT part of the comparison: the catalog is
 * allowed to be richer than any one printed line (keywords-parity.test.ts)
 * and `keywordsPrinted` keeps owning the printed line (rule (d)).
 *
 * This lives in the shared TS harness because `test:build` runs in every
 * repository of the family, while pytest does not.
 */
import { test } from 'node:test';
import assert from 'node:assert/strict';
import { readFileSync } from 'fs';
import { join } from 'path';

interface IdentityBlock {
  language: string;
  title: string;
  abstract: string;
}

interface Pkg {
  description: string;
  metadata: { abstract: string; language: string };
  artifacts?: Array<{ id: string; identity?: IdentityBlock }>;
  deposit?: { identityArtifact?: string };
}

function repoFile(name: string): string {
  return readFileSync(join(import.meta.dirname, '..', '..', name), 'utf8');
}

test('deposit.identityArtifact names an artifact that carries an identity block', () => {
  const pkg = JSON.parse(repoFile('package.json')) as Pkg;
  const target = pkg.deposit?.identityArtifact;
  if (target === undefined) {
    // Rule (c): the declaration is optional — its absence states nothing.
    return;
  }
  const artifact = (pkg.artifacts ?? []).find(a => a.id === target);
  assert.ok(
    artifact,
    `deposit.identityArtifact names "${target}" but the artifacts array declares no artifact with that id`
  );
  assert.ok(
    artifact.identity,
    `artifact "${target}" is the deposit's identity carrier (rule (c)) and must carry its identity block`
  );
});

test('the deposit renders the canonical top-level identity (rule (e))', () => {
  const pkg = JSON.parse(repoFile('package.json')) as Pkg;
  const target = pkg.deposit?.identityArtifact;
  if (target === undefined) return;
  const identity = (pkg.artifacts ?? []).find(a => a.id === target)?.identity;
  if (identity === undefined) return; // "when both exist"
  assert.equal(
    identity.language,
    pkg.metadata.language,
    `deposit identity language drifted from package.json metadata.language; the top-level block is THE canonical identity — edit the identity of "${target}" instead`
  );
  assert.equal(
    identity.title,
    pkg.description,
    `deposit identity title drifted from package.json description; the top-level block is THE canonical identity — edit the identity of "${target}" instead`
  );
  assert.equal(
    identity.abstract,
    pkg.metadata.abstract,
    `deposit identity abstract drifted from package.json metadata.abstract; the top-level block is THE canonical identity — edit the identity of "${target}" instead`
  );
});
