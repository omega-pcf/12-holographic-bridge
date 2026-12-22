# El puente holográfico K, una dimensión de dimensiones: Desde el vector unidimensional hasta el grupo monstruo

<!-- selfcite:begin id="badge" -->
[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25540422.svg)](https://doi.org/10.5281/zenodo.25540422)
<!-- selfcite:end id="badge" -->

## Authors

**Jorge Armando González García**¹, **Víctor Manuel González García**¹, **Itzel Marion Dressler Pérez**², **Luz María García Ordóñez**¹

¹ *TTAMAYO PUNTO COM, S.A.P.I. de C.V., Research & Development Division, Mexico*
² *Independent Researcher*

---

## Abstract

Una sola ecuación, Σ_{k≥0} φ^(−k)/k! = e^(1/φ), mide cómo una cuerda sobre ℤ[φ] pasa de lo conmutativo a lo no conmutativo. A ese tránsito lo llamamos el puente K. El paso ocurre al subir de nivel, multiplicando la frecuencia por φ, y se lee en cada dimensión: la misma cuerda recorre la recta, el círculo, la esfera, S³ y la garganta H⁵, y en la dimensión d es un retículo de rango d−1 sobre ℤ[φ] cuyas raíces viven en la esfera S^(d−2). En cada dimensión la cuerda cierra en un objeto conmutativo (un anillo, una órbita periódica, un nudo torico, un retículo); al subir de nivel los cierres tienden a un límite que no cierra, una foliación densa con álgebra no conmutativa. El puente entre ambos es el camino, y lo mide K_k(σ) = −log del término k en el nivel σ: suma log φ por nivel, la traslación de la garganta dorada H^(m+1), y log(k+1) por punto. K es el operador modular de un estado de Poisson, y su moda, la dimensión típica, crece por φ en cada nivel: por eso es una dimensión de dimensiones. Se construye desde la recta hasta 5D, donde la cuerda es E₈ y la cadena vuelve a la recta por 𝔽₅, y se sigue hasta Leech en rango 12 y, por la literatura, el monstruo. Se conservan el paso log φ, el factor φ y el ½; cambian la simetría y la aritmética en puntos de quiebre; y ningún retículo, de E₈ al monstruo, recupera K desde su simetría, porque sus grupos son finitos y el paso viene de la unidad φ.

**Keywords:** cuerda, puente K, razón áurea, anillos, órbitas periódicas, garganta dorada, foliación densa, estado de Poisson, E₈, Leech, grupo monstruo.

<!-- selfcite:begin id="citation" -->
## Citation

González García, J. A., González García, V. M., Dressler Pérez, I. M., & García Ordóñez, L. M. (2026). *El puente holográfico K, una dimensión de dimensiones: Desde el vector unidimensional hasta el grupo monstruo*. Preprint. DOI: [10.5281/zenodo.25540422](https://doi.org/10.5281/zenodo.25540422).

```bibtex
@article{Gonzalez2026HolographicBridge,
  author  = {González García, J. A. and González García, V. M. and Dressler Pérez, I. M. and García Ordóñez, L. M.},
  title   = {El puente holográfico K, una dimensión de dimensiones: Desde el vector unidimensional hasta el grupo monstruo},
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
