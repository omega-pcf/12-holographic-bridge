# ES↔EN claim-level semantic divergence map of the two manuscripts

| Field | Value |
|---|---|
| **id** | `EQ-001` |
| **title** | ES↔EN claim-level semantic divergence map: a full paired read of `main.tex` and `main_en.tex`, the mechanical layers diffed first, every difference classified D1–D4, and a verdict on per-artifact bibliographies |
| **status** | report only — no manuscript line edited; one `D3` row left for the author, four `D4` rows closed as comment-only |
| **date** | 2026-12-22 |
| **version** | 1.0 |

**Scope.** `12-holographic-bridge` at commit `5f9277f`, the two mirrored
manuscripts `main.tex` (ES, 1791 lines) and `main_en.tex` (EN, 1784 lines).
This report answers the operator's question of 2026-12-22: *are the two
versions close enough that each could carry its own bibliography, or must
alignment happen first?* It reads meaning, claim by claim, and classifies what
it finds. It does **not** touch the manuscripts, the `.bib` records (owned by
`CIT-001`/`CIT-002`/`SIB-001`), the figures, or the build; it does not
re-verify the mathematics. Line numbers refer to `5f9277f` and move with
editing — the sentence tail identifies each site, per the report convention.

---

## 1. Method

### 1.1 Mechanical layers first (they bound the problem)

Programmatic extraction and stream comparison of both files, in this order:

| layer | ES | EN | result |
|---|---|---|---|
| `\label{…}` sites | 95 | 95 | streams identical, in order |
| `\ref`/`\eqref` sites (65 distinct targets) | 331 | 331 | streams identical, in order; 0 undefined targets in either file |
| `\cite…` tokens (34 distinct keys) | 62 | 62 | streams identical, in order; every key resolves in `src/bibliography.bib` |
| `\witness` / `\testref` marks | 128 / 62 | 128 / 62 | identical per paired block (ids and order) |
| section/subsection/subsubsection/paragraph headings | 27 | 27 | same commands at the same joints, paired 1:1 |
| theorem-family environments | 67 | 67 | same kinds in the same order (48 `proposicion`, 8 `corolario`, 5 `definicion`, 5 `lema`, 1 `teorema`) |
| `proof` environments | 61 | 61 | paired 1:1 |
| `\caption` sites | 26 | 26 | paired 1:1, same `\label`s |
| `\includegraphics` sites | 25 | 25 | 24 identical filenames, 1 localized (row `D1-6`) |
| numeric tokens in rendered text (comments stripped) | 4106 | 4105 | streams identical after 2 benign differences (`D1-1`, `D1-2`) |
| numeric tokens raw (comments included) | 4163 | 4159 | 4 comment-only differences (`D4-1`…`D4-4`) |

**Per-block structural signature.** Both files were split at the joints they
share (headings, statement environments, figures/tables, and the prose runs
between them) into **189 paired blocks each**, with matching kind sequences.
Each block's signature — numbers, `\ref`, `\cite`, `\label`, `\witness` — was
compared block by block: **187 of 189 blocks are signature-identical**, and
the 2 that differ are exactly `D1-1` (a clause order that moves the token `6`
of `CW6`) and `D1-2` (a numeral spelled out in English). Nothing crossed a
block boundary.

**Hedge/quantifier screen.** A lexicon screen (hedges, strength words,
negation, attribution markers) was run over all 189 block pairs; 105 blocks
flagged. On reading, the flags proved to be cross-language lexeme comparisons
by construction (`cada` vs `every`, `no` vs `not`, `parece` inside `aparece`)
— translation-choice noise, not divergence. The screen's one substantive hit
was `D3-1`. It was therefore used to *order* the reading, not to count
findings.

### 1.2 Then the reading

Paired, block by block, ES against EN at the same joints — every statement,
every proof (including the `\noindent` paragraphs glued to them), every
caption, every heading with its inline prose, every free prose block, and the
preamble/title/abstract/keywords block. Within a block the comparison was
claim by claim: numbers and symbols, quantifiers and modals, negation scope,
attribution and role, cross-references, hedging.

---

## 2. Scale honesty — what was read completely, what was sampled

**Read completely (both files, all of it):**

- **67/67 statement environments** — 48 propositions, 8 corollaries, 5
  definitions, 5 lemmas, 1 theorem, including all enumerate items inside them.
- **61/61 proofs**, plus the 12 `\noindent` remark paragraphs that sit inside
  proof blocks.
- **26/26 figure and table captions**, in full (the long `fig25`, `fig26`
  plates included).
- **27/27 headings** and their inline prose (the `Cómo se demuestra`, `K como
  operador`, `Contraste con…`, `Lo que podría limitar…`, `Preguntas abiertas`,
  `Conclusiones`, `Epilogue` paragraphs).
- **7/7 free prose blocks** and the whole preamble block (title, authors,
  abstract, keywords, theorem names, `\graphicspath`, witness machinery).

That is **189/189 paired blocks**: ES 168,812 characters + EN 166,576
characters of manuscript text. No prose segment was left unread; no sampling
was needed for the prose.

**Token-diffed only (not re-argued):** the label/ref/cite/mark/number streams
of §1.1 — complete and programmatic, i.e. every such token in both files was
compared, whether or not it sat in a block I read closely.

**Not done, deliberately:**

- No re-verification of the mathematics behind the claims (only the internal
  consistency of `D3-1` was checked, against the paper's own `fig23` caption).
- The `.bib` records themselves: not re-audited here (`CIT-001`, `CIT-002`,
  `SIB-001` own them). This report only proves the two manuscripts *address*
  the same records, in the same order.
- Figure pixels: filenames and presence checked (`images/` 26 files,
  `images_en/` 25; every referenced file exists in its own directory), plate
  content not compared — `FIG-001`/`TYP-001` territory.
- No build was run in this wave.
- No algorithmic bilingual alignment (no MT round-trip, no embedding
  similarity): the alignment is the shared structural joints plus reading.

---

## 3. Findings

### 3.1 `D1` — lexical choices, meaning preserved (6)

| # | site | ES | EN | note |
|---|---|---|---|---|
| `D1-1` | `main.tex:799` / `main_en.tex:787` | `\item CW6 deriva $\varepsilon_0=\pi_{\mathrm{PCF}}(\sin\tfrac\pi6,\allowbreak\log\gold,\pi)=…$ y, por la condición de cierre` | `\item The value of $\varepsilon_0$ is derived in CW6 as $\pi_{\mathrm{PCF}}(\sin\tfrac\pi6,\log\gold,\pi)=…$, and, by the closure condition` | same claim, same citation, `CW6` moved from subject to adjunct. This is the only reason the raw number streams differ here (the `6` of `CW6` precedes the `0` of `\varepsilon_0` in ES, follows it in EN). |
| `D1-2` | `main.tex:1283` / `main_en.tex:1271` | `Hay una biyección entre los $6$ ejes de orden $5$ del icosaedro` | `There is a bijection between the $6$ five-fold axes of the icosahedron` | numeral spelled out in EN; the numeral survives later in the same sentence on both sides (`orden $5$` / `order $5$`). |
| `D1-3` | `main.tex:331` / `main_en.tex:324` | `\paragraph{Datos tomados de \emph{Palacio celeste} v2…}` | `\paragraph{Data taken from \emph{The holographic celestial palace} v2…}` | `único` → `single` also at `main.tex:324` / `main_en.tex:317` (`declaración del archivo único` / `a declaration in the single file`). |
| `D1-4` | systemic, ~60 sites | `verificado numéricamente \witness[…]{N}` | `checked numerically \witness[…]{N}` | one gloss, used identically everywhere; the mark ids are byte-identical. |
| `D1-5` | systemic, ~10 sites | `Es la lámina~45 de \emph{Palacio celeste}` | `This is Plate~45 of \emph{The holographic celestial palace}` | cross-references to the companion's plates; `lám.`/`Plate` consistently, no plate number differs. |
| `D1-6` | `main.tex:296` / `main_en.tex:289` | `\includegraphics[…]{fig00_recorrido.png}` | `\includegraphics[…]{fig00_route.png}` | the one localized asset; both files exist in `images/` and `images_en/` respectively, both build. The other 24 filenames are identical. |

### 3.2 `D2` — shifts, meaning preserved, register/stance moved (1)

| # | site | ES | EN | note |
|---|---|---|---|---|
| `D2-1` | `main.tex:331`, `main.tex:324` (38 `Palacio` sites) / `main_en.tex:324`, `main_en.tex:317` (28 `Palace` sites) | cites the companion as `\emph{Palacio celeste}` / `\emph{Palacio}` | cites it as `\emph{The holographic celestial palace}` / `\emph{Palace}` | same work, same key `gonzalez26hcp`, same DOI `10.5281/zenodo.25304931`. The register's title is English — `src/bibliography.bib` `gonzalez26hcp`: `title = {The holographic celestial palace: Between {Palatial} {Twistor} {Theory}…}` — and the record's own note records the short form `"The holographic celestial palace (Palacio celeste v2)"`, so the ES short title is acknowledged by the register. Report only, no action: EN matches the DataCite title exactly, ES uses the Spanish short form of the same record. |

### 3.3 `D3` — divergence: the two texts do not say the same thing (1)

**This is the payload.**

| # | side | quote |
|---|---|---|
| `D3-1` | **ES** `main.tex:1442` | `…, $196\,883$ la dimensión de la menor representación del monstruo y $196\,884$ el coeficiente de $q$ en la…` |
| `D3-1` | **EN** `main_en.tex:1435` | `…, $196\,883$ the dimension of the smallest nontrivial representation of the Monster and $196\,884$ the coefficient of $q$ in the…` |

- **What differs.** EN adds the qualifier `nontrivial`; ES does not. ES as
  written says *196,883 is the dimension of the smallest representation of the
  Monster*.
- **Which side is correct: EN.** The Monster has a one-dimensional trivial
  representation, so "the smallest representation" is 1, not 196,883 — the
  ES sentence is false as literally written. The document itself agrees with
  EN elsewhere: the McKay graph caption (`main.tex:1046` / `main_en.tex:1034`)
  lists `1 (oro, la trivial)` / `1 (gold, the trivial one)` as a dimension of
  an irrep of the same group, and `main.tex:1072` gives the irreducible
  dimensions as `1,2,3,4,5,6,4,2,3` with $\sum\dim^2=120$. The EN wording is
  also the standard phrasing (196,883 is the smallest *nontrivial* irrep).
- **Scope of the divergence.** One clause, one site; it is inside
  `p:monstruo`, a proposition that is otherwise isometric; it involves no
  number, symbol, citation, label or mark (all of those match byte-for-byte on
  this line).
- **What it would take to align.** One word in the ES: `la menor representación`
  → `la menor representación no trivial` (`main.tex:1442`). No other edit is
  needed; nothing downstream depends on it (the weight-2 dimension formula on
  `main.tex:1440` is unchanged, and no `\ref`/`\cite` sits in the clause). It
  was left unedited because this wave is read-only outside the report.

### 3.4 `D4` — mechanical differences found by the token diff (4)

All four are **numbers inside TeX comments** — never rendered, never read by a
reader of the PDF, and each one is truthful for its own file (the two captions
have different lengths in the two languages, so their measured overflow
differs; TYP-001 measured them separately). None is a defect in the rendered
text, in a label, in a ref, in a cite, or in the bibliography.

| # | ES side | EN side | verdict |
|---|---|---|---|
| `D4-1` | `main.tex:1153` — `% The caption alone overflows \textheight by 61.3pt under this class;` (fig25) | `main_en.tex:1141` — `% The caption alone overflows \textheight by 74.9pt under this class;` (same figure) | benign, comment-only; each measures its own language's caption. No action. |
| `D4-2` | `main.tex:1343` — `% Caption-driven overflow of 78.6pt under this class;` (fig26) | `main_en.tex:1335` — `% Caption-driven overflow of 90.4pt under this class;` (same figure) | benign, comment-only; same reason. No action. |
| `D4-3` | no counterpart: ES `fig24` block `main.tex:1321`–`1324` carries no overflow comment | `main_en.tex:1310`–`1312` — `% TYP-001: delivered as [H] … measured 89.7pt past \textheight (the caption ran off the sheet).` | benign, comment-only; the EN vbox was an EN-only event (`TYP-001` traced it to `main_en` page 30). No action. |
| `D4-4` | `main.tex:794`–`798` — `% TYP-001: a break hint, zero width … which measured 30.97pt past the margin` (`p:seisraiz`) | no counterpart: EN `main_en.tex:785`–`790` has no break-hint comment | benign, comment-only; the `\allowbreak` exists only in ES because only the ES line broke there. No action. |

**Rendered `D4` defects: 0.** No label, ref, cite, mark, caption, heading,
figure reference or displayed number differs between the two manuscripts in
anything the reader sees.

---

## 4. Counts

| class | count | meaning |
|---|---|---|
| `D1` lexical (meaning preserved) | **6** | 3 individual sites + 3 systemic choices (verification gloss, plate cross-reference, localized plate filename) |
| `D2` shift (meaning preserved, register/stance moved) | **1** | the companion work's short title, ES-Spanish vs registered English |
| `D3` divergence (the texts do not say the same thing) | **1** | `D3-1`, `main.tex:1442` vs `main_en.tex:1435` — EN correct |
| `D4` mechanical (token-diff number mismatches) | **4** | all comment-only, all benign; **0** rendered defects |
| **enumerated findings** | **12** | |

Cross-check on the enumeration: the mechanical screens surfaced exactly 6
rendered-number/order differences (2 → `D1`, 4 → `D4`), 0 label/ref/cite/mark
differences, and 1 substantive feature-screen hit (→ `D3`). Every one of them
is accounted for above; the remaining 5 `D1`/`D2` rows are choices surfaced
while reading (systemic glosses, the plate filename, the work title).

---

## 5. Verdict: is a per-artifact bibliography safe?

**Yes — the two documents are isometric enough that each could carry its own
bibliography today, with no alignment prerequisite.** The evidence:

1. **The addressing layer is byte-identical.** 62 `\cite` tokens over 34
   distinct keys in *both* files, in the *same order* (stream comparison), and
   every key resolves in the single shared `src/bibliography.bib`. There is no
   site where one language cites a work the other does not, none where the
   attribution role changes (`según`/`according to` sites were read: both
   attach the same claim to the same source), and none where a citation moved
   to a different sentence.
2. **The claim skeleton around the citations is isometric.** 95 labels, 331
   refs, 128 witness marks, 67 statements, 61 proofs, 26 captions, 27
   headings — identical tokens at identical joints, and 187/189 blocks
   structurally signature-identical (the 2 exceptions are `D1-1`/`D1-2`, token
   order and numeral spelling, both meaning-preserving).
3. **The one real divergence (`D3-1`) is prose-only.** It changes no number
   that a bibliography would key on, no cite, no label. It is a correctness
   blemish in one ES clause, and it should be fixed — but it does not gate the
   bibliography decision.
4. **The four mechanical rows are comments**, invisible to the built PDF and
   to any bibliography extracted from it.

Recommendation, in order: (a) fix `D3-1` in `main.tex:1442` when the author
next touches the manuscript; (b) proceed with per-artifact bibliographies if
the build refactor wants them — nothing in this map argues against it;
(c) keep the single shared `.bib` as the source of truth so the two rendered
bibliographies cannot drift independently, since the *keys* are the part this
report proved identical.

---

## 6. What a future formal check could automate

The operator's `quizás en el futuro podamos literalmente ver esas
divergencias` is realistic, and most of it is already half-built:

1. **Structural gate (ready now, cheap, exact).** The per-block signature
   comparison of §1.1 — numbers, `\ref`, `\cite`, `\label`, `\witness` per
   paired block — is a script, not a judgement. Run it in CI on every wave: it
   catches every `D4` and every `D1-1`/`D1-2`-class token drift, and it fails
   loudly the day a cite is added to one language only. Comments must be
   stripped *before* diffing (the raw diff's four hits were all comment noise);
   that single decision is what made the mechanical layer come out clean.
2. **Rendered-bibliography diff.** Build both PDFs and diff the reference
   lists with `pdftotext` (the `TYP-001` technique): it verifies what the key
   stream promises — that the two bibliographies are the same list, not merely
   addressed by the same keys.
3. **Controlled-vocabulary modality screen, language-aware.** The screen that
   produced 105 noisy flags must compare *paired lexemes*, not identical
   strings: ES `si y sólo si` ↔ EN `if and only if`, ES `nunca` ↔ EN `never`,
   ES `único` ↔ EN `unique`/`only`, ES `todos/cada` ↔ EN `all/each/every`, plus
   hedging (`parece/quizás/podría` ↔ `seems/perhaps/might`). Counts of the same
   word in two languages measure translation, not divergence; counts of the
   *aligned* pairs measure divergence. That check, run block-wise, would have
   flagged `D3-1` on its own (`nontrivial` present in one file, absent in the
   other, inside a block whose numbers match).
4. **Alignment for the residual prose.** Sentence alignment anchored on the
   structural joints and the (already identical) number/label streams, then a
   bilingual similarity pass (embedding or MT round-trip) to rank segments;
   a human reads only the ranked tail. Anchoring on numbers and labels is what
   made the manual read tractable here and is fully mechanical.
5. **Attestation diff.** The `\witness[…]` id lists already match block by
   block; a formal check can diff them as sets *and* sequences, so a claim
   demoted from `P` to `N` in one language only cannot pass unnoticed.

---

---

## Related documents

- `docs/reports/20261222_IDENT-001_identity_en_switch_schema_parity_and_classification.md` — title, abstract and keyword set already proven faithful (0 divergences); this report is the body-level companion.
- `docs/reports/20261221_CIT-002_addressing_layer_by_reading.md` — where the 62 `\cite` tokens per manuscript were placed and reasoned about.
- `docs/reports/20261222_TYP-001_overfull_census_and_float_fit.md` — the source of the per-language overflow numbers in `D4-1`…`D4-4`.
- `docs/citations.md` — why the addressing layer exists.
- `docs/witness-contract.md` — the `\witness` marks this report diffed.
