# The holographic celestial palace: Between Palatial Twistor Theory, Celestial Holography and the 𝔽₁ Programme

<!-- selfcite:begin id="badge" -->
[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25304931.svg)](https://doi.org/10.5281/zenodo.25304931)
<!-- selfcite:end id="badge" -->

## Authors

**Jorge Armando González García**¹, **Víctor Manuel González García**¹, **Itzel Marion Dressler Pérez**², **Luz María García Ordóñez**¹

¹ *TTAMAYO PUNTO COM, S.A.P.I. de C.V., Research & Development Division, Mexico*
² *Independent Researcher*

---

## Abstract

Celestial holography and Penrose's palatial twistor theory meet at one datum, the infinity twistor, and each lacks what the other has: the first has the celestial sphere and its symmetries in flat space, without the scale that a cosmological constant sets; the second has that scale, without an explicit algebra in which the two gluings of twistor space live. We propose an object that shows the two programmes two faces of itself, as the carved block on the cover of Gödel, Escher, Bach casts different letters in different directions. The object is one microstate of modulus 1/2 on the quantum torus at θ=φ^-1, read in levels z=φ^σ that form a throat, each level a de Sitter patch with Λ=6φ^-σ. Seen from palatial twistor theory, it is the infinity twistor of each level, I_n=diag(ε, φ^-n ε): the quantum torus is a palatial algebra that contains both gluings, that of the nonlinear graviton and that of the googly; the bracket of I_n is the deformation of w(1+∞) by the cosmological constant, its form is preserved by the gluing of the level, whose metric is Einstein, and the flat sphere of celestial holography is the limit of the levels. Seen from quantum gravity and holography, it is a single closed string wound in a torus a Fibonacci number of times at each level: the degrees of its windings act as the Frobenius lifts of Z[φ], the shadow transform of the sphere is the functional equation of ζ, its amplitude carries ζ through the product of its p-adic factors, the levels generate the tree of each prime and are glued to it by cyclotomic factors, and at the compressed end the tube of flux that is read as confinement is the same winding. The results are organised by dimension, from the string to the five-dimensional throat, and each is checked by a reproducible script of 319 tests; of 56 requirements collected from the two programmes and from their joining, all but three are met, and the three are stated as open.

**Keywords:** twistor theory, palatial twistor theory, googly problem, celestial holography, w(1+∞), infinity twistor, de Sitter holography, golden ratio, p-adic numbers, Riemann zeta function, Crystalline Worldsheet.

<!-- selfcite:begin id="citation" -->
## Citation

González García, J. A., González García, V. M., Dressler Pérez, I. M., & García Ordóñez, L. M. (2026). *The holographic celestial palace: Between Palatial Twistor Theory, Celestial Holography and the 𝔽₁ Programme*. Preprint. DOI: [10.5281/zenodo.25304931](https://doi.org/10.5281/zenodo.25304931).

```bibtex
@article{Gonzalez2026HolographicPalace,
  author  = {González García, J. A. and González García, V. M. and Dressler Pérez, I. M. and García Ordóñez, L. M.},
  title   = {The holographic celestial palace: Between Palatial Twistor Theory, Celestial Holography and the 𝔽₁ Programme},
  journal = {Preprint},
  year    = {2026},
  doi     = {10.5281/zenodo.25304931},
  url     = {https://doi.org/10.5281/zenodo.25304931}
}
```
<!-- selfcite:end id="citation" -->

## Repository Structure

### Manuscript

- **`main.tex`**: the manuscript, a single file, in the English version of the delivered round.
- **`reproduce_hcp_v1.py`**: the round's own verification script — the 319 checks (T1–T311 and R1–R8) that gate every figure it draws; folded into `tests/` as a pytest suite (`TST-001`), with the root script kept as the thin runner over it.

### Author round

- The round as delivered is not kept as a separate directory: its content was promoted to the build path (`main.tex`, `images/`) and authored into the citation records. Its provenance — the sha256 of each delivered file (`holographic_celestial_palace.tex`: `358574d465b6c55757387835e45e334e7cf66e67d05585f8edcd12c6e49f9cf0`) and the two commits that received and placed it — is recorded in [`SCF-001`](docs/reports/20261214_SCF-001_scaffold_and_gate_status.md).

### Build and metadata pipeline

- **`scripts/`**: the TypeScript tasks of the family build — citation, compile, checksums, self-citations, counts, manifest. Their chains are tabulated in [`docs/architecture.md`](docs/architecture.md).
- **`scripts/figures/`**: the figure entry point. No generator is registered: the thirty figures of `images/` are committed assets delivered by round 261217-hcp (`reproduce_hcp_v1.py` draws each of them only after its own tests pass). See [`docs/figures.md`](docs/figures.md).
- **`docs/`**: the family documentation — index at [`docs/README.md`](docs/README.md).

## Verification Execution

```bash
pnpm run validate     # = selfcitations:check + parity + counts:check + inventory:check + manifest:check + csl:check + verify
pnpm run verify       # = type-check + test:build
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
