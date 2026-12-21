# Tests for the manuscript (package `holobridge`)

The verification suite of this repository: the numerical checks the
manuscript's `N` marks attest, ported from the round's delivered verification
scripts into pytest modules that assert **values** (never stdout, never a
delivered output file) and recompute every figure from the repository's own
inputs. No test imports a delivered script — `tests/test_contract.py`
enforces that on every run — and none of the delivered `.py` files exists in
the tree: all thirteen are **SUPERSEDED-NOT-CARRIED** and are registered with
their bytes and sha256 in `docs/reports/20261220_VER-001_verification_scripts_ported_to_pytest.md`.

## The one command

```bash
pnpm run verify:py   # = uv run pytest tests/ -q -m 'not slow'   (the gate `verify` and `validate` run)
pnpm run test        # = uv run pytest tests/ -q                 (the whole suite, slow included)
```

`package.json` keys, verbatim: `"verify:py": "uv run pytest tests/ -q -m 'not slow'"`
and `"test": "uv run pytest tests/ -q"`; `verify` is
`type-check && test:build && verify:py && verify:lean`, and `validate` ends in
`verify`, so both gates carry the suite with no further edit.

## Layout

```
tests/
├── README.md                     # this file: the command, the claim table, the counts
├── src/holobridge/
│   ├── constants.py              # neutral numbers and the round's DECLARED tolerances
│   │                             #   (each cited by the delivered line that declared it)
│   ├── icos.py                   # Q(sqrt5) pairs, quaternions, the icosian ring I
│   ├── leech.py                  # the round's Leech construction (neutral support)
│   └── harness.py                # fib/lucas, placements, the exact short-vector
│                                 #   enumeration, the manuscript reader
├── test_*.py                     # claim modules, one owner per figure
└── test_contract.py              # no delivered import, no delivered file, provenance
```

Short vectors are counted by the suite's own Fincke–Pohst enumeration
(`holobridge.harness.count_short_vectors`): the delivered scripts used
`fpylll`, which this repository does not depend on.

## Claim → module table

| Delivered script (superseded) | Claim(s) owned | Test module |
|---|---|---|
| `verificacion_puente.py` | ring word, Cassini, step algebra, ring defect, `Sym^k` orientation, semiplane, Busemann, `log k!`, ball volumes and `k*`, Hopf tori, `6 sqrt3`, corners at `n = 5` | `test_rings_steps_and_volumes.py` |
| `cierre_puente.py` | periodic-orbit determinants, ring direction limit, `E8` torus action (`p14`) | `test_closures_and_rank_m_limit.py` |
| `cierre_puente.py` | two places, density and covolume, line-throat Gram (`p:lugares`, `p6b`) | `test_two_places_and_line_throat.py` |
| `e8_icosianos.py` | corner units at `n = 2,3,5`, E8 as the icosian lattice | `test_corner_units_and_e8_icosians.py` |
| `hilo_dimensiones.py` | `H1..H3` root lattices, roots on the spheres | `test_thread_root_lattices.py` |
| `puente_ciclotomico.py` | the crystallographic bit (`p:cristal`, `lem:plano`) | `test_crystallographic_bit.py` |
| `puente_ciclotomico.py` | cusp orbifold relations | `test_cusp_orbifold_relations.py` |
| `puente_ciclotomico.py` | elliptic points of the throat | `test_elliptic_points_of_the_throat.py` |
| `puente_ciclotomico.py` | the cyclotomic `E8` modules | `test_e8_cyclotomic_modules.py` |
| `puente_ciclotomico.py` | golden cyclic ranks | `test_goldic_cyclic_ranks.py` |
| `puente_ciclotomico.py` | corners glued by the primes of `E8` | `test_corners_glued_by_e8_primes.py` |
| `icosaedro_e8_monstruo.py` | the icosahedron carries `E8` (`p:ico`) | `test_icosahedron_carries_e8.py` |
| `icosaedro_e8_monstruo.py` | the closure in `F5` | `test_f5_closure_group.py` |
| `icosaedro_e8_monstruo.py` | the triangular bit's fixed point | `test_triangular_bit_fixed_point.py` |
| `icosaedro_e8_monstruo.py` | the weight-2 dimension (`p:monstruo`) | `test_leech_weight_two_dimension.py` |
| `diamante_e8.py` | Coxeter exponents and the Coxeter plane | `test_coxeter_element_in_the_diamond.py` |
| `diamante_e8.py` | the cube anchors the diamond | `test_cube_anchors_the_diamond.py` |
| `rho_k_e8.py` | the density state of the equation | `test_density_state_of_the_equation.py` |
| `rho_k_e8.py` | the level state and the two modes | `test_level_state_and_two_modes.py` |
| `anillo_densifica.py` | densification on the Klein sphere | `test_klein_sphere_densification.py` |
| `leech_y_gargantas.py` | the Leech lattice (`p12`) | `test_leech_lattice_from_icosians.py` |
| `leech_y_gargantas.py` | the golden throats (`p13a`, `p13b`) | `test_golden_throats_and_signatures.py` |
| `verificar_todo.py` | the runner — the suite is its owner | (no module; contract only) |
| `lean_espejo_puente.py` | **not ported** — see VER-001 / LEAN-001 | (listed only) |

## Counts

Measured at the VER-001 close with `uv run pytest tests/ -q`:
**77 tests**, of which **1 is marked `slow`** (the rank-24 Leech vector
enumeration, about 35 s); the fast subset the gate runs is **76**.
