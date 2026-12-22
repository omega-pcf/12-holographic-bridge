# The Holographic Bridge K, a dimension of dimensions: From the one-dimensional vector to the Monster group

<!-- selfcite:begin id="badge" -->
[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25540422.svg)](https://doi.org/10.5281/zenodo.25540422)
<!-- selfcite:end id="badge" -->

## Authors

**Jorge Armando González García**¹, **Víctor Manuel González García**¹, **Itzel Marion Dressler Pérez**², **Luz María García Ordóñez**¹

¹ *TTAMAYO PUNTO COM, S.A.P.I. de C.V., Research & Development Division, Mexico*
² *Independent Researcher*

---

## Abstract

A single equation, Σ_{k≥0} φ^(−k)/k! = e^(1/φ), measures how a string over ℤ[φ] passes from the commutative to the noncommutative. We call this passage the bridge K. The passage occurs on going up a level, which multiplies the frequency by φ, and it is read in every dimension: the same string runs through the line, the circle, the sphere, S³ and the throat H⁵, and in dimension d it is a lattice of rank d−1 over ℤ[φ] whose roots live on the sphere S^(d−2). In each dimension the string closes in a commutative object (a ring, a periodic orbit, a torus knot, a lattice); as the level rises, the closures tend to a limit that does not close, a dense foliation with a noncommutative algebra. The bridge between the two is the path, and it is measured by K_k(σ) = −log of the term k at level σ: it adds log φ per level, the translation of the golden throat H^(m+1), and log(k+1) per point. K is the modular operator of a Poisson state, and its mode, the typical dimension, grows by φ at each level: this is why it is a dimension of dimensions. The construction runs from the line to 5D, where the string is E₈ and the chain returns to the line through 𝔽₅, and continues to Leech in rank 12 and, through the literature, to the Monster. The step log φ, the factor φ and the ½ are preserved; the symmetry and the arithmetic change at breaking points; and no lattice, from E₈ to the Monster, recovers K from its symmetry, because their groups are finite and the step comes from the unit φ.

**Keywords:** string, bridge K, golden ratio, rings, periodic orbits, golden throat, dense foliation, Poisson state, E₈, Leech, Monster group.

<!-- selfcite:begin id="citation" -->
## Citation

González García, J. A., González García, V. M., Dressler Pérez, I. M., & García Ordóñez, L. M. (2026). *The Holographic Bridge K, a dimension of dimensions: From the one-dimensional vector to the Monster group*. Preprint. DOI: [10.5281/zenodo.25540422](https://doi.org/10.5281/zenodo.25540422).

```bibtex
@article{Gonzalez2026HolographicBridge,
  author  = {González García, J. A. and González García, V. M. and Dressler Pérez, I. M. and García Ordóñez, L. M.},
  title   = {The Holographic Bridge K, a dimension of dimensions: From the one-dimensional vector to the Monster group},
  journal = {Preprint},
  year    = {2026},
  doi     = {10.5281/zenodo.25540422},
  url     = {https://doi.org/10.5281/zenodo.25540422}
}
```
<!-- selfcite:end id="citation" -->

## Repository Structure

### Manuscript

- **`main.tex`**: the manuscript, in the Spanish version of the delivered round (the round's reference version: its package note compiles this file and takes the statement numbers from it).
- **`main_en.tex`**: the English version of the same manuscript, delivered with it.
- **`lean/holographic_bridge.lean`**: this article's Lean companion, the delivered Lean 4 file renamed to the family file-name standard (core, no Mathlib, no `sorry`); built by `pnpm run verify:lean` (`lake build holographic_bridge`) and named by the witness brackets that point at declarations.
- **`scripts/figures/figuras_puente.py`**: the delivered figure generator, wired into `generate:figures` through `scripts/figures/generators/puente.py` (routing only — [`docs/figures.md`](docs/figures.md)).

### Author round

- The round as delivered is not kept as a separate directory: its content was promoted to the build path (`main.tex`, `main_en.tex`, `lean/`, `scripts/figures/`) and its package note was pruned with the scaffold. Its provenance — the sha256 of each delivered file and the two commits that received and placed it — is recorded in [`SCF-001`](docs/reports/20261220_SCF-001_scaffold_and_gate_status.md).

### Build and metadata pipeline

- **`scripts/`**: the TypeScript tasks of the family build — citation, compile, checksums, self-citations, counts, manifest. Their chains are tabulated in [`docs/architecture.md`](docs/architecture.md).
- **`scripts/figures/`**: the figure entry point — the delivered generator's 26 `FIGS` callables are registered there and install the plates of `images/` and `images_en/` ([`docs/figures.md`](docs/figures.md)).
- **`docs/`**: the family documentation — index at [`docs/README.md`](docs/README.md).

## Verification Execution

```bash
pnpm run validate     # = selfcitations:check + parity + counts:check + inventory:check + manifest:check + csl:check + verify
pnpm run verify       # = type-check + test:build + verify:py (pytest) + verify:lean (lake)
pnpm run verify:lean  # cd lean && lake build holographic_bridge
```

## Build and Compilation

```bash
pnpm install           # once
pnpm run type-check    # tsc --noEmit
pnpm run build         # citation sync + Docker latexmk + checksums
pnpm run build:full    # generate:figures first, then build
pnpm metadata          # metadata only: re-render CITATION.cff + .zenodo.json, no LaTeX
```

> [!IMPORTANT]
> - **Metadata flow**: `package.json` + `citation.csl.json` → `CITATION.cff` + `.zenodo.json`; `citation.csl.json` → `src/bibliography.bib`, all regenerated by `pnpm run build`.
> - **Verification**: `build` produces the PDF only; the verification suite runs through `pnpm run verify`.

## Release

```bash
pnpm run release
```

Releases, tags and GitHub publication are handled by `release-it` and are **not** executed in this repository without an explicit instruction from the author.

## License

See [LICENSE](LICENSE) for details.
