# Verification wave of 12-holographic-bridge: the round's eleven scripts become a claim suite, registered as superseded

| Field | Value |
|---|---|
| **id** | `VER-001` |
| **title** | Verification wave of 12-holographic-bridge: the round's eleven scripts become a claim suite, registered as superseded |
| **status** | applied |
| **date** | 2026-12-20 |
| **version** | 1.0 |

**Scope.** Repository `12-holographic-bridge`, branch `wave/12-tests`
(commit `09a95d0` on top of `f189323`, merged `--no-ff`). The wave ports the
delivered round's verification scripts into `tests/` as pytest claim modules
that RECOMPUTE every check from the repository's own inputs, registers the
delivered scripts as SUPERSEDED-NOT-CARRIED, makes `verify:py` a real gate,
and ends with `validate` and `build` green. It does not touch the manuscripts
(no `\tier`/`\witness` mark is converted — that is the separate follow-up
wave), the Lean project, the citation layer, or the dated reports already in
`docs/reports/`.

## 1. Census of the delivered package (measured, not taken from the brief)

Archive: `geometria_del_puente_paquete_completo.zip`, sha256
`de19ae2c50588e7e777cdc38da08a12a084d49bac14d663ba0b2bb1bfca787b4`
(verified with `sha256sum` on this host). Extracted ONLY to the session
scratch; nothing of it enters the tree.

`unzip -l` measures **76 entries, 87,242,245 bytes**: 1 `README.md`, 32
plates under `figuras/figs/`, 2 figure generators (`figuras_puente.py`,
`figuras/palacio/reproduce_hcp_v1.py`), 2 manuscripts + 2 PDFs +
`figs` under `articulo/`, 11 `anexos/salidas/*.txt`, 1
`anexos/SPRINT_57_…md`, 1 `lean/GeometriaPuente.lean`, and
**13 files under `python/`** — matching the brief exactly (the zip's own
README says "los once scripts de verificación, `icos_core.py` y
`verificar_todo.py`", i.e. eleven scripts *including* the runner).

`python/`, 13 files, 62,520 bytes total:

| # | file | bytes | sha256 |
|---|---|---|---|
| 1 | `anillo_densifica.py` | 2338 | `7114f81807ea9df71a27ea08e6fac17dc0b359e9b89e3a53d7935645da41c794` |
| 2 | `cierre_puente.py` | 4200 | `517683469431cae14abc5e12684ddc287e2ece76f908ea04b662d7ed6dffa9e8` |
| 3 | `diamante_e8.py` | 9126 | `5f1c4860e961c8a1d29738825044be7f3577ca645d3acb12d47ada0e27368014` |
| 4 | `e8_icosianos.py` | 2540 | `32c3413e0bf2afa2d2605c2326490dfa8f595f8af3d95eb6de7fdb7b2fe756f5` |
| 5 | `hilo_dimensiones.py` | 4408 | `856a973e30ddec94c0a7e44113895a3921933481cd26f07fbce513a3e72703ea` |
| 6 | `icosaedro_e8_monstruo.py` | 7133 | `91370ec951afdd04215775ce5457a5e5693a6cf2a29dfd07c1a0e1162067f64e` |
| 7 | `icos_core.py` | 2959 | `073c9c579efd61da1e283c9dd04ddda7b2223a74cfcfcf066059ddbedbffe4d6` |
| 8 | `lean_espejo_puente.py` | 8050 | `91f2d441a44c89ccf9f6fe5020df42c3a3e8299d9ceac51e7433368a6a10a52e` |
| 9 | `leech_y_gargantas.py` | 4337 | `0d3fa9a775810a712c30770a381ed55b07180669e3b1d18a5c512cfcc6143676` |
| 10 | `puente_ciclotomico.py` | 3836 | `2ec39cb383bbbcee056f862a298f90da2794f98c840bd644e76d73678a3039b6` |
| 11 | `rho_k_e8.py` | 6149 | `28d25b6cad4ada4f440eb103b7cd4ee96651af81b486cc26cfba839b4bd4c0fb` |
| 12 | `verificacion_puente.py` | 6376 | `f8e801c40f82a0a34c1f82ca34ff4df5b84690323bc6694d2a0247b21a6865bb` |
| 13 | `verificar_todo.py` | 1068 | `19d7bef76550ef21daaebf61294d512d5f2632c28810d3c5a63e8c932c3279d9` |

## 2. Claim → test mapping (one row per delivered script)

Every module recomputes; none reads `anexos/salidas/`, none imports a
delivered file (`tests/test_contract.py` proves both). "Inputs" are the
repository's own: `main.tex`, the icosian core ported into
`tests/src/holobridge/icos.py`, and exact arithmetic.

| delivered script | claim owned | test file(s) | how it recomputes | inputs |
|---|---|---|---|---|
| `verificacion_puente.py` | ring word = mechanical word (`p1`), Cassini, step algebra, ring defect (`p1b`), `Sym^k` orientation (`p8`), semiplane (`p:semiplano`), Busemann (`p6`), `log k!` Monte Carlo (`p7`), ball volumes and `k*` (`p9v`), Hopf tori (`p3`), `6√3` (`p:seisraiz`), corners at `n=5` (`p9`) | `test_rings_steps_and_volumes.py` | rebuilds the words and the mechanical word, expands `F^s`, evaluates the defects and limits, runs the seeded Monte Carlo with the round's own bound, solves `argmax` for `k*`, checks the exact identities | `main.tex` (defect figures, `k*` list), `constants.py` slacks |
| `cierre_puente.py` | periodic-orbit determinants (`p1c`), ring direction limit (`p1b`), the `E8` torus action and the printed rate (`p14`) | `test_closures_and_rank_m_limit.py` | `|det(F^p−I)| = |N(φ^p−1)| = |L_p−1−(−1)^p|` and `|det(A8^p−I)| = N^4` in exact sympy; the angle limit; the eigenspace split and the `φ^{2s}`-scaled distance | `main.tex` (period list, angle figures, rate) |
| `cierre_puente.py` | two places, density and covolume (`p:lugares`), line-throat Gram and signature (`p6b`) | `test_two_places_and_line_throat.py` | trace forms over `Q(√5)` pairs, the `121×121` gap sweep, the 6×6 determinant and signature | `main.tex` (`covolumen √5`) |
| `e8_icosianos.py` | corner units at `n=2,3,5` (`p10`,`p17`), `E8` as the icosian lattice (`p11`) | `test_corner_units_and_e8_icosians.py` | sweep to `n≤2000`, `(n−1) | 4`, `{d+1 : d|4}`; HNF basis, unimodular even Gram, exact root counts, φ-integrality | `icos.py` |
| `hilo_dimensiones.py` | `H1→A1+A1`, `H2→A4`, `H3→D6` (`p1d`,`p2d`,`p3d`), roots on `S^{m−1}` (`p41`) | `test_thread_root_lattices.py` | Z[φ]-span by HNF, the two bilinear forms, exact short-vector counts (4/20/60), place-1 norms | `icos.py` |
| `puente_ciclotomico.py` | crystallographic bit (`p:cristal`, `lem:plano`), cusp orbifold (`p:orbifold`), elliptic points (`p:elipticos`), `E8` cyclotomic modules (`p:e8ciclo`), golden ranks (`p:rangos`), glued corners (`p235`) | `test_crystallographic_bit.py`, `test_cusp_orbifold_relations.py`, `test_elliptic_points_of_the_throat.py`, `test_e8_cyclotomic_modules.py`, `test_goldic_cyclic_ranks.py`, `test_corners_glued_by_e8_primes.py` | totient criterion, exact `Q(√5)` matrix orders, cyclotomic polynomials from `sp.cyclotomic_poly`, the `F5` group, the rank table parsed from `main.tex`, smooth conductors and `p`-adic valuations | `main.tex` (rank table, layer counts) |
| `icosaedro_e8_monstruo.py` | icosahedron → `E8` (`p:ico`), closure in `F5` (`p:f5`), triangular bit (`p:punto`), Leech → Monster (`p:monstruo`) | `test_icosahedron_carries_e8.py`, `test_f5_closure_group.py`, `test_triangular_bit_fixed_point.py`, `test_leech_weight_two_dimension.py` | quaternion rotations and orders, base points and orbits over the 240 roots, McKay characters, `P^1(F5)` group order, exact cube of ω, the weight-2 sum | `main.tex` (weight-2 display) |
| `diamante_e8.py` | Coxeter exponents and plane (`p:diamante`, `p:esferas`), cube anchoring (`p:cubo`) | `test_coxeter_element_in_the_diamond.py`, `test_cube_anchors_the_diamond.py` | eigendecomposition of `LR`, exponent/shadow/degree tables, 240 root vectors, shadow geometry and the `F2` octonion check | — |
| `rho_k_e8.py` | density state of the equation (`p:rho`), level state and two modes (`p:rhon`, `p:dosmodos`), what `E8` does not recover (`cor:e8K`) | `test_density_state_of_the_equation.py`, `test_level_state_and_two_modes.py` | Poisson law and its operator, seeded dephasing, qubit spectrum and boost, two-mode weights, the `K` differences | — |
| `anillo_densifica.py` | densification on the Klein sphere (`p:anillo`) | `test_klein_sphere_densification.py` | the `SL2(Z)` word algorithm for cusp values, vertex recognition, the Ford-horodisc sweep for `σ=2..10` | `main.tex` (cusp, `c_max`, vertex rows) |
| `leech_y_gargantas.py` | Leech lattice (`p12`), golden throats (`p13a`,`p13b`) | `test_leech_lattice_from_icosians.py`, `test_golden_throats_and_signatures.py` | the round's congruence construction, exact short-vector counts (0 / 196 560), φ-action charpoly, place-wise signatures, the level step as an integral isometry | `main.tex` (196 560) |
| `verificar_todo.py` | "every check passes" — the runner has no claim of its own | (none; the suite is its owner) | `pnpm run verify:py` runs the whole suite | — |

`icos_core.py` is not a claim: its needed functions are ported into
`tests/src/holobridge/icos.py` (Q(√5) pairs, quaternions, the 120 units, the
integer basis of `I`, `coords`, `gram_I`) exactly as the wave's order
prescribes, with English docstrings.

## 3. Superseded-not-carried (the "registro como borrados")

The eleven delivered scripts named by the wave's order, none of which exists
in the tree (`tests/test_contract.py::test_no_delivered_script_sits_in_the_tree`
fails if any does):

| # | delivered script | bytes | sha256 | status |
|---|---|---|---|---|
| 1 | `anillo_densifica.py` | 2338 | `7114f81807ea9df71a27ea08e6fac17dc0b359e9b89e3a53d7935645da41c794` | SUPERSEDED-NOT-CARRIED |
| 2 | `cierre_puente.py` | 4200 | `517683469431cae14abc5e12684ddc287e2ece76f908ea04b662d7ed6dffa9e8` | SUPERSEDED-NOT-CARRIED |
| 3 | `diamante_e8.py` | 9126 | `5f1c4860e961c8a1d29738825044be7f3577ca645d3acb12d47ada0e27368014` | SUPERSEDED-NOT-CARRIED |
| 4 | `e8_icosianos.py` | 2540 | `32c3413e0bf2afa2d2605c2326490dfa8f595f8af3d95eb6de7fdb7b2fe756f5` | SUPERSEDED-NOT-CARRIED |
| 5 | `hilo_dimensiones.py` | 4408 | `856a973e30ddec94c0a7e44113895a3921933481cd26f07fbce513a3e72703ea` | SUPERSEDED-NOT-CARRIED |
| 6 | `icosaedro_e8_monstruo.py` | 7133 | `91370ec951afdd04215775ce5457a5e5693a6cf2a29dfd07c1a0e1162067f64e` | SUPERSEDED-NOT-CARRIED |
| 7 | `leech_y_gargantas.py` | 4337 | `0d3fa9a775810a712c30770a381ed55b07180669e3b1d18a5c512cfcc6143676` | SUPERSEDED-NOT-CARRIED |
| 8 | `puente_ciclotomico.py` | 3836 | `2ec39cb383bbbcee056f862a298f90da2794f98c840bd644e76d73678a3039b6` | SUPERSEDED-NOT-CARRIED |
| 9 | `rho_k_e8.py` | 6149 | `28d25b6cad4ada4f440eb103b7cd4ee96651af81b486cc26cfba839b4bd4c0fb` | SUPERSEDED-NOT-CARRIED |
| 10 | `verificacion_puente.py` | 6376 | `f8e801c40f82a0a34c1f82ca34ff4df5b84690323bc6694d2a0247b21a6865bb` | SUPERSEDED-NOT-CARRIED |
| 11 | `verificar_todo.py` | 1068 | `19d7bef76550ef21daaebf61294d512d5f2632c28810d3c5a63e8c932c3279d9` | SUPERSEDED-NOT-CARRIED (runner) |

Two further delivered files, outside the eleven: `icos_core.py`
(sha256 `073c9c…ffe4d6`) is PORTED, not carried — its functions live in
`tests/src/holobridge/icos.py`; `lean_espejo_puente.py` (sha256
`91f2d441…10a52e`) is NOT ported and NOT carried — see §5.

## 4. The suite: runs, gates, dependencies

| gate | command | result |
|---|---|---|
| collect (full) | `uv run pytest tests/ -q --collect-only` | **77 tests collected** |
| collect (gate) | `uv run pytest tests/ -q -m 'not slow' --collect-only` | **76 collected, 1 deselected** |
| full suite | `uv run pytest tests/ -q` | **77 passed in 38.19 s, exit 0** |
| `verify:py` (gate) | `pnpm run verify:py` = `uv run pytest tests/ -q -m 'not slow'` | **76 passed, 1 deselected in 2.78 s, exit 0** |
| `validate` | `pnpm run validate` (capped 6 G) | **exit 0** — selfcitations, parity, counts, inventory, manifest, csl, then `type-check`, `test:build` (47 tests, 45 pass, 2 skipped), `verify:py`, `verify:lean` (4 jobs) |
| `build` | `sg docker -c 'pnpm run build'` (capped 6 G) | **exit 0** — `build/bridge-v0.1.0.pdf`, `bridge_en-v0.1.0.pdf`, `merged-v0.1.0.pdf` (84 pages), `checksums.txt` regenerated; `git status` clean afterwards (no artifact churn) |
| lock | `uv lock --check` | **exit 0** — "Resolved 23 packages", no delta: no dependency was added |

Dependencies: `pyproject.toml` already declared `pytest`, `sympy`,
`cairocffi` and `numpy` (the `[dependency-groups] dev` group `uv run`
installs), so the suite needed no change and **`uv.lock` is untouched**. The
one library the delivered scripts used that is NOT available here is
`fpylll` (`hilo_dimensiones.py`, `leech_y_gargantas.py`); instead of adding a
C extension the suite counts short vectors with its own exact
Fincke–Pohst enumeration (`tests/src/holobridge/harness.py`), validated
against the round's own printed counts (4/20/60 roots, 0 and 196 560 Leech
vectors).

Marker policy: `pyproject.toml` already declares `slow`; exactly one test
carries it — the rank-24 Leech enumeration (~35 s) — so the gate stays fast
and the full suite includes it.

## 5. `lean_espejo_puente.py` — the author's row stays open

LEAN-001 left "port it into the suite or drop the name" as the author's call.
This wave's choice: **listed only, not ported**, and the row stays OPEN.

Reasoning: the mirror restates in Python the very propositions the suite now
asserts (its keys `corners_unit_only_235`, `corners_glued_235`,
`leech_to_monster`, `cmax_values_*`, `e8_exponents_units30`,
`shadow_pairs_exponents`, `no_degree_four`, `minkowski_signature`,
`coxeter_rings`, `two_mode_levels`, `cat_*`, `phi_root`, `cusps_*`,
`floor_phi_pow_formula`, `poisson_mode_*` are duplicates of figures owned by
the modules of §2), and the remainder of its content is a restatement of the
54 theorems Lean already certifies — the derivation class the manuscript's
`\witness[…]` marks name. Porting it would create exactly the double
ownership the family rule forbids; dropping the name is the author's to
decide, not this wave's.

## 6. Findings from the port (delivered-script defects, reported not carried)

1. `icosaedro_e8_monstruo.py` printed `son las 30 raices de H3 del articulo:
   False (o su imagen especular: False)` in the round's own output. Root
   cause: the comparison keyed the pure units as rounded tuples of Q(√5)
   *pairs* (shape 6) against tuples of *floats* (shape 3), so it could never
   hold — a key-shape bug, not a failed claim. The corrected comparison holds,
   and holds exactly as the manuscript states it: after swapping two
   coordinates the 30 pure units equal the H3 system of `p3d`, and the 60
   rotations preserve them (`test_icosahedron_carries_e8.py`).
2. `leech_y_gargantas.py` printed `phi sobre E8 es isometria de Q: False`.
   That is the manuscript's own claim (`p13a`(2): "la multiplicación por φ no
   es isometría de E8"), asserted as the negative it is, in
   `test_density_state_of_the_equation.py` (`cor:e8K`).
3. The delivered defect bound (`|d − 2π√5/φ^8| < 1e-6`) was asserted once,
   after the loop, i.e. only on `s=16`; the earlier three values differ by up
   to `1.4e-4`. The port keeps the round's rule (bound at the converged tail,
   the four figures asserted at their printed precision) rather than
   inventing a tighter per-`s` rule.
4. Symbolic matrix powers for the elliptic orders of `p:elipticos` did not
   terminate (>90 s killed); the port computes the orders in exact Q(√5) pair
   arithmetic instead. No claim changed.
5. The delivered `diamante_e8.py` random `4`-design estimate (seed 0) is not
   asserted: it is neither printed by the manuscript nor covered by a
   declared tolerance (defect D7).

## 7. Conciliations (one claim, one owner)

Seven figures had two delivered owners; each is asserted once, and the
dropped copy is named in the surviving module's docstring:

| figure | owners delivered | owner now |
|---|---|---|
| `Sym^k(S^1)` orientation table | `verificacion_puente.py`, `hilo_dimensiones.py` | `test_rings_steps_and_volumes.py` |
| corner ratio unit only at `n=2,3,5` | `e8_icosianos.py`, `hilo_dimensiones.py` | `test_corner_units_and_e8_icosians.py` |
| `{d+1 : d | 4} = {2,3,5}` | `hilo_dimensiones.py`, `e8_icosianos.py` (reason) | `test_corner_units_and_e8_icosians.py` |
| smooth conductors (glued corners) | `hilo_dimensiones.py`, `puente_ciclotomico.py` | `test_corners_glued_by_e8_primes.py` |
| `c_max = 1,2,2,3,4,6,7,9,12` | `rho_k_e8.py`, `lean_espejo_puente.py`, `anillo_densifica.py` (claim) | `test_klein_sphere_densification.py` |
| `196 560/2 + 300 + 98 304 = 196 884` | `icosaedro_e8_monstruo.py`, `lean_espejo_puente.py` | `test_leech_weight_two_dimension.py` |
| `floor(φ^σ)` list (`k*`) | `verificacion_puente.py`, `rho_k_e8.py`, `lean_espejo_puente.py` | `test_rings_steps_and_volumes.py` |
| `φ` is not an isometry of `E8` | `leech_y_gargantas.py`, `rho_k_e8.py` | `test_density_state_of_the_equation.py` |

## 8. Open rows

1. **The 90 body `N` marks (45 per manuscript)** — WIT-001 deferred them
   because `tests/` did not exist. The suite now exists, so the conversion
   wave can map each `\tier{N}` to the `\testref` of the module that
   recomputes it. NOT done here (explicitly a separate follow-up wave: no
   `\tier`/`\witness` mark was touched).
2. **LEAN-001's `lean_espejo_puente.py` row** — port or drop the name, left
   OPEN to the author (§5 of this report).
3. **Style-A anchors** — the headline figures are parsed from `main.tex`
   (§2); the remaining printed figures are asserted as computed values at the
   round's declared slacks. Pairing every printed figure with a parsed anchor
   belongs to the `\testref` wave of row 1, which is where the manuscript
   starts naming the tests.
4. **Two qualitative growth statements carry no assertion**: `p:cristal`(4)
   "crece como φ²" and `p:anillo`(3) "crecen como (6/π)φ^σ". The manuscript
   declares no tolerance for either, and inventing one would be defect D7;
   the exact counts those sentences summarise ARE asserted (the layer counts
   and the cusp/c_max rows).
5. **The `4`-design estimate of `diamante_e8.py`** (seed 0, printed `0.01`)
   is not asserted — see finding 5.
