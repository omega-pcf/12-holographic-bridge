# The delivered figure generator is wired, and its plates are compared against the round's zip

| Field | Value |
|---|---|
| **id** | `FIG-001` |
| **title** | The delivered figure generator is wired into the family registry (routing only), and its plates are compared against the round's zip |
| **status** | applied |
| **date** | 2026-12-20 |
| **version** | 1.0 |

**Scope.** 12-holographic-bridge, branch `wave/12-figures` (from `main`
at `299739f`). This report holds the wave-4 evidence: what the registry
wiring changed, how the plates were verified byte-stable against the
committed bytes, and the sha256 comparison of this tree's plates against
the 32 plates of the delivered zip. It does not touch the round's
verification scripts (wave 6, `tests/`), the delivered generator's
drawing code, or the plates themselves (no plate byte moved in this
wave).

## 1. What landed

| Commit | Subject |
|---|---|
| `ce12368` | chore(figures): vendor 09-hcp's reproduce_hcp_v1.py for the Palacio plates |
| `fa061a6` | feat(figures): register the delivered generator with routing only |
| `1c121c5` | docs(figures): document the figure pipeline and repair the dangling link |

- `scripts/figures/palacio/reproduce_hcp_v1.py` — vendored from
  **09-hcp@`67058a5f8646bbef7b63536b662d4de3cd8878d0`** (root blob of that
  commit), sha256 `507be4a3198da6cf92aa417f33dd25640879ced17118d99b7f90c833fe52de60`.
  The copy inside the delivered zip (`figuras/palacio/reproduce_hcp_v1.py`)
  carries the SAME sha256, so both provenances agree. It satisfies the
  driver's first `_PALACIO_DEFAULT` candidate with **zero code edit**:
  `env -u PALACIO_REPRODUCE pnpm run generate:figures` runs clean.
- `scripts/figures/generators/puente.py` — routing entry: every callable
  of the delivered driver's own `FIGS` list (26) registered via
  `@register`, with an explicit plate table; a guard raises at import if
  `FIGS` and the table ever disagree.
- `scripts/figures/generators/__init__.py` — imports the entry (the
  registry's trailing comment said "no generator is registered"; it does
  now).
- `docs/figures.md` (new, family form), `docs/architecture.md` (the
  dangling `figures.md` link resolves; row 7 said "none yet … thirty
  figures … round 261217-hcp", false here, now names the wiring),
  `README.md` (two bullets that said "not yet wired").

The delivered driver is untouched: `scripts/figures/figuras_puente.py`
sha256 `5cf6337481b96a4f3c590491863630df33b886d537ab293cc80c17e1b6b37802`,
byte-identical to `261218-metak/figuras_puente.py` and to the copy inside
the zip. Numeric asserts, drawing code and delivered math: not touched.

`scripts/shared-files.json` did not move: `scripts/figures/*` is neither
in `files` nor in `excluded`, so registering figures changes no pinned
byte and no manifest repin was needed.

## 2. How the registry runs it (routing only)

- 26 entries install **25 distinct plates** into `images/` (24 of them,
  everything except `fig00_recorrido.png`, also into the sibling
  `images_en/`); `epilogo_pantera.png` (delivered content, sha256
  `29af58433ed9b239b5b6ee31d80cd6747eb9e03a6ac3410f2978266eb6ae40e1`)
  is never written by anything.
- The driver saves by relative name into the CWD, so each entry runs in
  one shared `tempfile.mkdtemp` per process: the join intermediates
  (`fig13`, `fig14`, `fig18`, `fig19`, `fig18c`) must survive between
  the entries that draw them and `fig_pares`, which reads them back.
- The registry's sorted order preserves the delivered dependencies:
  every `figNN` sorts before `fig_pares` (`_` > digit); `laminas_palacio`
  runs last and nothing depends on it. Consequence (documented):
  `--figure fig_pares` alone in a fresh process raises
  `FileNotFoundError`; the gate is the full run.
- Never installed: the five join intermediates and
  `fig1819_garganta_corte.png` (drawn by `fig_pares`, claimed by no
  artifact). They stay in the work directory, which is fresh under
  `TMPDIR` on every run.

## 3. Delivered zip vs this tree — 32 plates, sha256 each

Method: the zip (`geometria_del_puente_paquete_completo.zip`, sha256
`de19ae2c50588e7e777cdc38da08a12a084d49bac14d663ba0b2bb1bfca787b4`)
was extracted to the scratch directory ONLY — it never entered the tree —
and each of its `figuras/figs/*.png` was hashed against
`images/<same name>` (or, for the six files this tree does not commit,
against the copy our own regeneration produced in the work directory).
Prefixes below are the first 16 hex of sha256. "Pixels" = both PNGs
decoded to RGB and compared per pixel (max channel delta).

| Plate | zip | ours | Verdict |
|---|---|---|---|
| `epilogo_pantera.png` | `29af58433ed9b239` | `29af58433ed9b239` | **IDENTICAL** (byte-for-byte) |
| `fig00_recorrido.png` | `2b235382cfc84827` | `2a373407f4c55a08` | differs — canvas 2802×1034 → 2802×1028 (text: rótulos, DejaVu fallback) |
| `fig00_route.png` | `249428bddece2251` | `bbf22c336de272ad` | differs — canvas 2802×1040 → 2802×1035 (text, same cause) |
| `fig00b_miniaturas.png` | `bcb7026529fb2774` | `ecd3c48c689c856a` | differs — pixels identical (Δ0), IDAT compression only |
| `fig01_toro.png` | `284796f2f9ca789c` | `fcab6db43a57035c` | differs — pixels identical (Δ0), IDAT only |
| `fig02_esquinas.png` | `90225e59a9206dcf` | `244a8c5b0a0797e7` | differs — 0.014 % pixels, Δ2 |
| `fig03_recta.png` | `11b371a2623c01e3` | `357dccc2cb8ef1ca` | differs — pixels identical (Δ0), IDAT only |
| `fig05_cierres.png` | `98a8cc156a839bf5` | `bbd3077a0bca3a41` | differs — pixels identical (Δ0), IDAT only |
| `fig06_anidamiento.png` | `2afb75e5ef196c1a` | `9ec33e42711e3026` | differs — 0.018 % pixels, Δ1 |
| `fig07_paso_toro.png` | `1c115ddbfb7a7fe2` | `8cd99e2f45d86e89` | differs — pixels identical (Δ0), IDAT only |
| `fig08_sym.png` | `fe734831da2cf90b` | `f7fe2eb69db5ee64` | differs — pixels identical (Δ0), IDAT only |
| `fig09_K.png` | `7d6d4973a393027a` | `83505c11f68a94ad` | differs — pixels identical (Δ0), IDAT only |
| `fig10_horociclos.png` | `e43775879062ed48` | `826de8921be1b480` | differs — pixels identical (Δ0), IDAT only |
| `fig11_orbifold.png` | `3998a167fae38978` | `d33ecc1e2b6937bf` | differs — pixels identical (Δ0), IDAT only |
| `fig12_plano_termino.png` | `d25c685acd280a30` | `42fbe5fb6598e600` | differs — pixels identical (Δ0), IDAT only |
| `fig1314_capa_hexagono.png` | `ef1ceefb0fdb5e7e` | `06f11bfd7ed5c198` | differs — pixels identical (Δ0), IDAT only |
| `fig13_capa.png` | `c8f99695a867c155` | not committed | join intermediate — our regenerated copy is pixel-identical (Δ0) |
| `fig14_seis_raiz_tres.png` | `1909356db68c228c` | not committed | join intermediate — regenerated copy pixel-identical (Δ0) |
| `fig15_icosaedro.png` | `0c43256fafd2fea8` | `807ae5c60ff95eb3` | differs — pixels identical (Δ0), IDAT only |
| `fig16_hopf_nudo.png` | `31074bf39ac3b4a6` | `8cb1adbcd5a2992b` | differs — 0.006 % pixels, Δ4 |
| `fig17_E8.png` | `a8fcbe833e1e6704` | `05d44d85f8e75e4e` | differs — pixels identical (Δ0), IDAT only |
| `fig1819c_garganta_cubos_corte.png` | `bf0b2a4def46267a` | `f918840d60336aa0` | differs — pixels identical (Δ0), IDAT only |
| `fig1819_garganta_corte.png` | `3b2fd4190fdb4c4c` | not committed | drawn by `fig_pares`, claimed by no artifact — regenerated copy pixel-identical (Δ0) |
| `fig18c_garganta_cubos.png` | `562c481fd92d7f4e` | not committed | join intermediate — regenerated copy pixel-identical (Δ0) |
| `fig18_garganta.png` | `e1479f257fe55396` | not committed | join intermediate — regenerated copy pixel-identical (Δ0) |
| `fig19_cierre_en_5.png` | `649f267c33659e08` | not committed | join intermediate — regenerated copy pixel-identical (Δ0) |
| `fig20_mas_alla.png` | `d5916ee9aff79b27` | `68fbeedf65c7b277` | differs — pixels identical (Δ0), IDAT only |
| `fig22_cadena_cerrada.png` | `fefbd4ac1fd6c6fb` | `b715d1009f4d079b` | differs — pixels identical (Δ0), IDAT only |
| `fig23_icosaedro_E8.png` | `12e2eb699f720a81` | `8ee99120db9c2516` | differs — pixels identical (Δ0), IDAT only |
| `fig24_anillo_densifica.png` | `7ef06eeb2722fe7f` | `79121bca576fec24` | differs — pixels identical (Δ0), IDAT only |
| `fig25_diamante_E8.png` | `359ec7842542c8bc` | `f5ddccf132de3f30` | differs — 0.036 % pixels, Δ193 |
| `fig26_compacta.png` | `09930fa4f6b0d548` | `cadc7949092926bc` | differs — pixels identical (Δ0), IDAT only |

**Totals: 1 identical, 25 differing, 6 not committed.** The expectation
of the wave order held exactly: `epilogo_pantera` (delivered content,
never regenerated) matches byte-for-byte, and the rest differ. The
difference is NOT what the order predicted wholesale — it is not all
font:

- **19 of the 25** are pixel-identical: same canvas, same RGB, sha
  differs only inside `IDAT` (a PNG chunk audit shows every plate —
  ours, regenerated and the zip's — is exactly `IHDR` + `IDAT…` +
  `IEND`: no timestamp, no text chunk, nothing wall-clock). The
  author's encoder and this host's zlib compress the same pixels to
  different bytes.
- **4** differ in ≤ 0.036 % of pixels (`fig02` Δ2, `fig06` Δ1,
  `fig16` Δ4, `fig25` Δ193) — sub-pixel/antialiasing level, canvas
  identical.
- **2** are the font-driven deltas the order expected: the `fig00`
  maps carry rótulos, and without Latin Modern (`/usr/share/texmf` is
  absent on this host) the driver's font block falls back to DejaVu
  Serif — canvas height moves by 6 px (recorrido) and 5 px (route).
- **6** are the join intermediates this tree deliberately does not
  commit; our own regeneration reproduces each of them pixel-identical
  to the zip's copy.

The delivered bytes stay where they were delivered (the zip, in the
rounds directory); nothing was adopted from it, and the zip itself never
enters the tree.

## 4. Byte stability (this tree, this host)

Three full `env -u PALACIO_REPRODUCE pnpm run generate:figures` runs
(the pre-commit run, the post-commit run and the final gate) each exited
0 and left `git status --porcelain` **EMPTY**: the committed plates are
byte-for-byte what the registry reproduces — no PNG metadata or
timestamp finding, no churn to measure, nothing to report as a delta.
`images_en/` holds 25 files, all 25 byte-identical to their `images/`
counterpart (`cmp` over every pair).

## 5. Gates (branch `wave/12-figures`, all capped)

| Gate | Exit | Evidence |
|---|---|---|
| `env -u PALACIO_REPRODUCE pnpm run generate:figures` | 0 | three full runs; porcelain empty after each; Palacio resolved from the vendored first candidate |
| `env -u PALACIO_REPRODUCE pnpm run generate:figures:list` | 0 | 26 names printed |
| `pnpm run validate` (`MemoryMax=6G`) | 0 | 47 tests / 45 pass / 0 fail / 2 skipped; `manifest ✓ 52 shared files match scripts/shared-files.json (sha256); 10 documented exclusions` |
| `pnpm run build` (`sg docker`, `MemoryMax=6G`) | 0 | `bridge-v0.1.0.pdf`, `bridge_en-v0.1.0.pdf`, `merged-v0.1.0.pdf` (84 pages), `checksums.txt` 3 rows; `SOURCE_DATE_EPOCH=1797819668`; README self-citation regions regenerated byte-identically |
| byte-stability | — | `git status --porcelain` empty after full regeneration (3 runs) |

## 6. Open rows

1. The round's verification scripts (`python/`: 13 files, 11 of them the
   round's verification scripts plus `icos_core.py` and
   `lean_espejo_puente.py`) are wave 6 (`tests/`) work — listed here for
   the plate comparison, otherwise untouched.
2. `references/figure-pipeline.md`, named by the wave-4 order as the
   routing doctrine, does not exist in this repository (no `references/`
   directory), in any sibling repository under
   `/run/media/aficio/Media/dev/`, nor in the delivered rounds directory;
   routing followed the live precedent instead (10-graph-ontology
   `generators/fig_grafo.py`).
3. `images/fig00_route.png` (the English map) sits in `images/` claimed
   by no artifact, and `fig1819_garganta_corte.png` is drawn by
   `fig_pares` but never installed — both kept exactly as the delivered
   round left them.
4. Latin Modern is not installed (host policy: no `/usr/share/texmf`), so
   the DejaVu Serif fallback is baked into the committed plates.
   Installing Latin Modern would move the two `fig00` plates and break
   byte-stability against the committed bytes; deliberately not done.
5. The zip's `palacio/reproduce_hcp_v1.py` and 09-hcp's carry the same
   sha256 today; if 09-hcp moves that file family-wide, this vendored
   copy must be re-vendored (it is not manifest-pinned).

---

## Related documents

- `docs/figures.md` — the pipeline this report instantiates (what ships, routing, determinism).
- `docs/architecture.md` §Sources of truth row 7 — the figures chain.
- `docs/reports/README.md` — the report convention and index.
