# Figure pipeline: the 26 plates of the two documents

| Field | Value |
|---|---|
| **document** | `docs/figures.md` |
| **status** | active |
| **version** | 1.0 |
| **date** | 2026-12-20 |
| **scope** | This repository's figures: what ships in `images/` and `images_en/`, where each plate comes from, and what `pnpm run figures` does here. The evidence of the delivered-zip comparison is a report: [`docs/reports/20261220_FIG-001_delivered_generator_wired_and_plates_compared.md`](reports/20261220_FIG-001_delivered_generator_wired_and_plates_compared.md). |

## What ships

`images/` holds 26 files: the 25 plates `main.tex` includes (24 generated
plus the delivered `epilogo_pantera.png`) and `fig00_route.png`, the
English route map `main_en.tex` includes from `images_en/`.
`images_en/` holds the 25 files `main_en.tex` includes: the same 24
generated plates byte for byte, `fig00_route.png`, and the delivered
`epilogo_pantera.png`. Both documents declare their set in
`package.json` `artifacts[].figures` (25 rows each) and resolve it with
`\graphicspath{{images/}}` (ES) / `\graphicspath{{images_en/}}` (EN).

`epilogo_pantera.png` has **no generator**: it is delivered content,
extracted from the round's zip (`figuras/figs/epilogo_pantera.png`,
sha256 `29af58433ed9b239b5b6ee31d80cd6747eb9e03a6ac3410f2978266eb6ae40e1`)
and committed as delivered. Nothing in `scripts/figures/` ever writes it.

## What generates them

`pnpm run generate:figures` → `uv run python scripts/figures/main.py`,
which dispatches the registry (`scripts/figures/generators/__init__.py`).
The registry carries **every callable of the delivered driver's own
`FIGS` list** — 26 entries — through the routing module
`scripts/figures/generators/puente.py`. The driver
`scripts/figures/figuras_puente.py` is imported VERBATIM (sha256
`5cf6337481b96a4f3c590491863630df33b886d537ab293cc80c17e1b6b37802`,
byte-identical to the round's file and to the copy inside the zip); its
numerics, asserts, drawing code and delivered math are never touched.

| File | Generator entry (the driver's `FIGS`) | Consumer |
|---|---|---|
| `epilogo_pantera.png` | — (delivered content, no generator) | both artifacts |
| `fig00_recorrido.png` | `fig00` | `bridge-es` only |
| `fig00_route.png` | `fig00_en` (`fig00(lang="en")`) | `bridge-en` (also present in `images/`, claimed by no artifact) |
| `fig00b_miniaturas.png` | `fig00b` | both |
| `fig01_toro.png` | `laminas_palacio` (Palacio lámina 45, `v3_toro`) | both |
| `fig02_esquinas.png` | `fig02` | both |
| `fig03_recta.png` | `fig03` | both |
| `fig05_cierres.png` | `fig05` | both |
| `fig06_anidamiento.png` | `laminas_palacio` (Palacio lámina 47, `v3_anillo`) | both |
| `fig07_paso_toro.png` | `fig07` | both |
| `fig08_sym.png` | `fig08` | both |
| `fig09_K.png` | `fig09` | both |
| `fig10_horociclos.png` | `fig10` | both |
| `fig11_orbifold.png` | `fig11` | both |
| `fig12_plano_termino.png` | `laminas_palacio` (Palacio lámina 38, `ciclotomia_poligonos`) | both |
| `fig1314_capa_hexagono.png` | `fig_pares` (join of `fig13` + `fig14`) | both |
| `fig15_icosaedro.png` | `fig15` | both |
| `fig16_hopf_nudo.png` | `fig16` | both |
| `fig17_E8.png` | `fig17` | both |
| `fig1819c_garganta_cubos_corte.png` | `fig_pares` (join of `fig18c` + `fig19`) | both |
| `fig20_mas_alla.png` | `fig20` | both |
| `fig22_cadena_cerrada.png` | `laminas_palacio` (Palacio lámina 56, `cadena_cerrada`) | both |
| `fig23_icosaedro_E8.png` | `fig23` | both |
| `fig24_anillo_densifica.png` | `fig24` (Palacio `_fig_densifica`, patched in memory by `inspect.getsource`) | both |
| `fig25_diamante_E8.png` | `fig25` | both |
| `fig26_compacta.png` | `fig26` | both |

26 entries install 25 distinct plates. Five entries install nothing —
`fig13`, `fig14`, `fig18`, `fig19`, `fig18c` draw the join intermediates
`fig_pares` reads back — and `fig_pares` also draws
`fig1819_garganta_corte.png`, which no artifact claims and the registry
therefore never installs.

## Routing (what `generators/puente.py` adapts, and what it does not)

The driver saves by relative name into **its own working directory**, so
every entry runs inside one shared temporary directory per process and
installs its plates afterwards:

- **into `images/`**: every plate of the table above;
- **into the sibling `images_en/`**: every plate except
  `fig00_recorrido.png`, which only `main.tex` includes;
- **never installed**: the five join intermediates and
  `fig1819_garganta_corte.png` (they stay in the work directory, which
  is a fresh `tempfile.mkdtemp` under `TMPDIR` on every run);
- **never written**: `epilogo_pantera.png`.

Order is the registry's sorted order, which preserves the delivered
dependencies: every `figNN` name sorts before `fig_pares` (`_` >
digit), so the intermediates exist by the time `fig_pares` reads them,
and `laminas_palacio` runs last (nothing depends on it). Consequence:
`--figure fig_pares` on its own in a fresh process raises
`FileNotFoundError` — the join needs its inputs, so run the full
`generate:figures` (the gate is the full run).

The driver's numerics, asserts and drawing code are untouched: this
module only chooses WHERE the CWD is and WHERE the produced bytes are
copied. A guard at import time requires the routing table to name
exactly the driver's `FIGS`; a future edit of `FIGS` fails loudly instead
of dropping a plate.

## The Palacio dependency

Three entries (`laminas_palacio`, `fig24`, and the driver's
`_PALACIO_DEFAULT` first candidate) resolve
`scripts/figures/palacio/reproduce_hcp_v1.py`, vendored from
**09-hcp@`67058a5f8646bbef7b63536b662d4de3cd8878d0`** (blob
`reproduce_hcp_v1.py` at that commit's root), sha256
`507be4a3198da6cf92aa417f33dd25640879ced17118d99b7f90c833fe52de60` —
the SAME sha256 as the copy inside the delivered zip
(`figuras/palacio/reproduce_hcp_v1.py`), so both provenances agree and
`fig24`'s `assert code.count(old) == 1` string replacements keep
asserting against the bytes the author shipped.

Because the file sits at the driver's first candidate,
`env -u PALACIO_REPRODUCE pnpm run generate:figures` runs with no
environment variable set (the gate). The family manifest does not move:
`scripts/figures/*` is neither in `files` nor in `excluded` of
`scripts/shared-files.json`.

## Determinism (measured on this host)

- Two full `env -u PALACIO_REPRODUCE pnpm run generate:figures` runs
  exit 0 and leave `git status --porcelain` EMPTY: the committed plates
  are byte-for-byte what the registry reproduces. No PNG timestamp or
  text chunk exists in either the committed plates or the regenerated
  ones (each file is `IHDR` + `IDAT…` + `IEND`), so nothing moves with
  the wall clock.
- This host has **no Latin Modern** (`/usr/share/texmf` is absent), so
  the driver's font block falls back to `DejaVu Serif` and that fallback
  is baked into the committed plates. The fallback is already what the
  delivered round's own text plates differ by against the author's
  machine (below); installing Latin Modern here would MOVE the plates of
  the two text-bearing `fig00` maps and is therefore not done.
- The zip's plates were compared against ours as evidence, never
  adopted: see [`FIG-001`](reports/20261220_FIG-001_delivered_generator_wired_and_plates_compared.md)
  §3 for the 32-row sha256 table (1 identical, 25 differing, 6 not
  committed) and the pixel-level breakdown of the differences.

## What is not wired

The round's zip also carries its verification scripts (`python/`:
13 files — the 11 round verification scripts plus `icos_core.py` and
`lean_espejo_puente.py`, the latter superseded and not carried: the Lean
corpus and the test suite own those checks
[VER-001](20261220_VER-001_verification_scripts_ported_to_pytest.md))
and the Palacio source beside its plates. Those
belong to wave 6 (`tests/`) and were not touched here beyond being listed
for the plate comparison; the zip itself is extracted to the scratch
directory only and never enters the tree.
