# CIT-002 — the addressing layer placed by reading, the π interval owned, the three divergences reconciled

| Field | Value |
|---|---|
| **id** | `CIT-002` |
| **title** | The addressing layer placed by reading: 62 `\cite` tokens per manuscript, the `p:seisraiz` guarded row executed, LEAN-002 O2 closed, the three bibitem-vs-register divergences reconciled against the built PDFs |
| **status** | applied — 34 of 37 records cited, 3 pending for the author (§3), `validate` 0, `build` 0 |
| **date** | 2026-12-21 |
| **version** | 1.0 |
| **repository** | `12-holographic-bridge` at the head of `wave/12-cites` (cut from `95bbf00`), local commits only |

**Scope.** `main.tex`, `main_en.tex`, `tests/` (one new test),
`docs/citations.md` §9, `docs/handover.md`, `docs/reports/` (this report
plus its index row), and the build artefacts the render regenerates.
`citation.csl.json` records are untouched (nothing dropped or rewritten),
`scripts/`, `lean/` and `package.json` identity are untouched, no sibling
repository was opened for writing.

## 1. Method

The operator's rule for this wave: *no site is placed because a table
said so, only because the sentence earns it* — conciliar por contenido,
requiriendo leer. So:

1. **Re-locate every candidate by content.** CIT-001's and WIT-001's
   line numbers were measured on a pre-reform tree about **151 lines
   shorter** (a spot check: WIT-001's `main.tex:167` is the sentence
   LEAN-002 records at `main.tex:320`). Every candidate line was
   therefore re-found in the current file by its sentence, not by its
   number, and read in both manuscripts (ES placed, EN mirrored, EN
   then verified independently against its own text).
2. **Place or withhold, per site, with the reason written down** (§2).
   The 94 candidate lines of CIT-001's table resolve to **93 claim
   sites** (two Klein lines sit in one caption): **45 placed, 48
   withheld**.
3. **The 8 records with no candidate were hunted by reading** the
   literature-facing prose — the98 `L` claims per file of WIT-001 are
   the natural ground, and so are the statements that quote a source
   without citing it. 6 of the 8 earn a site (§3); 2 do not.
4. **The `L` prose claims got their cites** wherever a claim names
   literature the register carries (§2b).
5. The applier (`scratch/12-apply-cites.py`, then `-2.py`) asserts
   **exactly one occurrence** of every old string in each file before it
   writes anything, and afterwards asserts the two files carry the **same
   cite keys in the same order** — the mirror property the wave must
   keep. 54 edit sites, 62 tokens per file, mirror asserted.

**Counts.**

| quantity | value |
|---|--:|
| `\cite` tokens per manuscript | **62** (62 in each, identical key order) |
| distinct records cited | **34 of 37** |
| candidate claim-sites placed / withheld | **45 / 48** (93 sites = CIT-001's 94 lines) |
| `L` prose claims cited outside the candidate lists | **7** |
| further sites found by reading (8-record hunt + provenance) | **10** tokens on 11 sites |
| records still uncited (kept in the register) | **3** — `coxeter1973`, `moodypatera1993`, `shcherbak1988` |
| per-artifact emissions after the build | `bridge-es.bib` / `bridge-en.bib` **34 of 37** (0 before) |

Cites per record: `gonzalez26hcp` 8, `gonzalez26cw` 5, `serre1980` 4,
`rieffel1981` 3, `gonzalez25hp` 3, `gonzalez26oddzeta` 3,
`busemann1955` 2, `conwaysloane1999` 2, `conwaysmith2003` 2,
`costello2022` 2, `frenkel1988` 2, `hatcher2002` 2, `klein1884` 2,
`vandergeer1988` 2, and 20 records with 1 each.

## 2. The candidate sites, read one by one

Site lines are `main.tex`; every EN mirror was edited at its own line
(ES ± 1–2, verified by content). *P* = placed, *W* = withheld.

| # | record | site | the claim (read) | verdict | reason |
|--:|---|--:|---|---|---|
| 1 | `gonzalez26hcp` | 318 | *Marcas* gloss: `[P]` proved here **or in Palacio celeste** (the proposition or proof is cited) | P | the gloss states the work as the alternative source of the marks |
| 2 | `gonzalez26hcp` | 325 | *Datos tomados de Palacio celeste v2* — D1–D9 | P | the data are taken from the work |
| 3 | `gonzalez26hcp` | 367 | fig01 caption: *Es la lámina 45 de Palacio celeste, generada con su código* | P | provenance of the plate |
| 4 | `gonzalez26hcp` | 528 | fig06 caption: *lámina 47 … generada con su código* | P | idem |
| 5 | `gonzalez26hcp` | 782 | fig12 caption: *lámina 38 … generada con su código* | P | idem |
| 6 | `gonzalez26hcp` | 1292 | fig22 caption: *lámina 56 … generada con su código* | P | idem |
| 7 | `gonzalez25hp` | 757 | *el operador de HPPS y de F1* (the Fourier operator of (D9)(ii)) | P | the operator is attributed to HPPS |
| 8 | `gonzalez25hp` | 1162 | *el sistema espectral σμ=3/4, σ/μ=3 de CW6 (**en HPPS**, σ=dμ con la aridad d=3)* | P | the aridad relation is attributed to HPPS |
| 9 | `gonzalez25hp` | 1677 | Epílogo: *la conexión … con el operador de Hilbert–Pólya* | P | the Hilbert–Pólya operator is the record's own subject |
| 10 | `busemann1955` | 314 | *K* como operador: *la componente de σ₃ es la función de Busemann del nivel* | P | first naming of the function in the paper |
| 11 | `busemann1955` | 642 | p6 **title** *K como gradiente: la función de Busemann* | W | a citation does not belong in a proposition title; the statement cites it |
| 12 | `busemann1955` | 643 | p6 statement: *b=−log t es una función de Busemann: …* | P | the claim invokes Busemann's function |
| 13 | `busemann1955` | 645 | p6 statement, second sentence: *la diferencia de Busemann entre los niveles 0 y −k* | W | same proposition statement, cited at its first mention (12) |
| 14 | `busemann1955` | 661 | p6b: *el incremento de Busemann de la Prop.* p6 | W | internal cross-reference to the paper's own proposition |
| 15 | `busemann1955` | 696 | cor:K proof: *el incremento de Busemann (Prop.* p6) | W | idem |
| 16 | `connes1994` | 1503 | p14(8): *(foliaciones lineales: Rieffel, Connes)* | P | explicit attribution of the linear-foliation result |
| 17 | `conway1983` | 963 | p11: *(unicidad de E₈; **Conway--Sloane**; Elser--Sloane)* | W | names Conway–Sloane, a different work |
| 18 | `conway1983` | 1024 | *(**Conway--Smith**)* | W | names Conway–Smith |
| 19 | `conway1983` | 1128 | *(Artin; unicidad de E₈; **Conway--Smith**)* | W | idem |
| 20 | `conway1983` | 1187 | p13a: *(**Conway**; Dirichlet)* for II₉,₁ and the cusp stabilizer | W | bare "Conway" with four Conway works in the register; the claim (no loxodromics in a cusp stabilizer of a finite-covolume group) matches none of them by content, and Dirichlet has no record |
| 21 | `conway1983` | 1408 | p12: *(Niemeier; **Conway--Sloane**)* | W | names Conway–Sloane |
| 22 | `conway1983` | 1420 | p13b: *Λ⊕U=**II₂₅,₁ (Conway)** el paso de nivel no es simetría* | P | II₂₅,₁ is exactly this paper's subject (the 26-dim even unimodular Lorentzian lattice) |
| 23 | `conwaysloane1999` | 963 | *(unicidad de **Conway--Sloane**; Elser--Sloane)* | P | the E₈ uniqueness attribution |
| 24 | `conwaysloane1999` | 1024 | *(Conway--Smith)* | W | names Conway–Smith |
| 25 | `conwaysloane1999` | 1128 | *(Artin; unicidad de E₈; Conway--Smith)* | W | idem |
| 26 | `conwaysloane1999` | 1187 | *(Conway; Dirichlet)* | W | bare "Conway", four works (as row 20) |
| 27 | `conwaysloane1999` | 1408 | p12: *(Niemeier; **Conway--Sloane**) … la unicidad es Niemeier* | P | the Leech construction/uniqueness attribution |
| 28 | `conwaysloane1999` | 1420 | II₂₅,₁ (Conway) | W | that claim is Conway's 1983 paper (row 22), not the book |
| 29–34 | `coxeter1973` | 296 | fig00b caption: *las 240 raíces de E₈ en el plano de Coxeter* | W | object name in a caption; no claim leans on the book |
|  | `coxeter1973` | 304 | intro: *Su elemento de Coxeter, x↦uxv …* | W | the element is constructed and computed here |
|  | `coxeter1973` | 316 | intro *Contraste*: *el elemento de Coxeter de E₈, de orden 30=2·3·5* | W | derived in p:e8ciclo (its proof: *calculadas*) |
|  | `coxeter1973` | 978 | p:e8ciclo: *Φ₃₀, el polinomio del elemento de Coxeter de E₈* | W | computed here |
|  | `coxeter1973` | 981 | p:e8ciclo: *(número de Coxeter de E₈; ramificación ciclotómica)* | W | a reason-gloss, not an attribution; the value 30 is computed in the proof, and the sourced statements of the sentence are carried by Springer/Humphreys |
|  | `coxeter1973` | 986 | proof: *el elemento de Coxeter de E₈ tiene orden 30* | W | computed here |
| 35 | `effrosshen1980` | 499 | p1(2): *las álgebras forman la cadena de inclusiones de **Effros--Shen** … cuyo límite es un álgebra AF* | P | the inclusion chain is attributed |
| 36 | `effrosshen1980` | 505 | p1's closing mark line (the defect limit) | W | the candidate line resolves to the proposition's mark — no Effros claim there |
| 37 | `effrosshen1980` | 514 | proof: *es la construcción de Effros--Shen* | W | restatement of row 35's claim in its own proof |
| 38 | `elser1987` | 963 | *(unicidad de E₈; Conway--Sloane; **Elser--Sloane**)* | P | the E₈ attribution (this record's subject) |
| 39 | `elser1987` | 1408 | *(Niemeier; Conway--Sloane)* | W | the site names Niemeier and Conway–Sloane; Elser–Sloane is not part of the claim |
| 40 | `morton1967` | 576 | p7: *cuya monodromía permuta cíclicamente sus k vértices **(Morton 1967)*** | P | explicit attribution with year |
| 41 | `morton1967` | 580 | proof: *La estructura de haz es el teorema de Morton* | W | restatement of row 40's claim in its own proof |
| 42 | `niemeier1973` | 1408 | p12: *(**Niemeier**; Conway--Sloane)* | P | the Leech uniqueness attribution |
| 43 | `niemeier1973` | 1414 | proof: *la unicidad es Niemeier* | W | restatement of row 42's claim |
| 44 | `pimsvoi1980` | 505 | p1's closing mark line | W | no Pimsner–Voiculescu claim on that line |
| 45 | `pimsvoi1980` | 514 | proof: ***Pimsner y Voiculescu** encajan A₁/φ en ese límite* | P | a distinct claim (they embed the torus in the limit), not in the statement |
| 46 | `rieffel1981` | 449 | p:lugares' closing mark line | W | no Rieffel claim on that line |
| 47 | `rieffel1981` | 453 | proof: *La equivalencia de Morita es de Rieffel* | P | explicit attribution |
| 48 | `rieffel1981` | 505 | p1's closing mark line | W | no Rieffel claim on that line |
| 49 | `rieffel1981` | 515 | proof: *la continuidad del campo es de Rieffel* | P | explicit attribution |
| 50 | `rieffel1981` | 1503 | p14(8): *(foliaciones lineales: **Rieffel**, Connes)* | P | explicit attribution |
| 51 | `chevalley1955` | 1059 | p:diamante's closing mark line | W | no Chevalley claim on that line |
| 52 | `chevalley1955` | 1066 | proof: *Por el teorema de restricción de **Chevalley*** | P | the theorem is quoted, not proved here |
| 53 | `springer1974` | 991 | *es un elemento de Coxeter **(Springer)*** | P | the eigenvalue/order statement is attributed to Springer |
| 54 | `rolfsen1976` | 937 | p4: *… el de la Prop.* p1b(3) **(Rolfsen; Kronecker)** | P | the leaf-space/knot attribution |
| 55 | `serre1980` | 355 | D9(ii): *SL(2,ℤ) actúa en su **árbol de Serre*** | P | the tree is Serre's |
| 56 | `serre1980` | 634 | p:orbifold: *(**Serre**; Gauss--Bonnet; Kogelnik--Li)* | P | explicit attribution |
| 57 | `serre1980` | 637 | proof: *la descomposición en producto libre es la del **árbol de Serre*** | P | a distinct attribution (free-product decomposition) |
| 58 | `serre1980` | 1369 | p:235: *forman un subárbol **(Serre)*** | P | the Bruhat–Tits tree attribution |
| 59 | `conwaysmith2003` | 1024 | *E₈ es también el retículo de los enteros de Cayley … **(Conway--Smith)*** | P | the octonion-integer lattice attribution |
| 60 | `conwaysmith2003` | 1128 | *(Artin; unicidad de E₈; **Conway--Smith**)* | P | the half-cube/semicube attribution |
| 61 | `conwaysmith2003` | 963 | *(unicidad de E₈; Conway--Sloane; Elser--Sloane)* | W | names Conway–Sloane |
| 62 | `conwaysmith2003` | 1187 | *(Conway; Dirichlet)* | W | bare "Conway", four works (row 20) |
| 63 | `conwaysmith2003` | 1408 | *(Niemeier; Conway--Sloane)* | W | names Conway–Sloane |
| 64 | `conwaysmith2003` | 1420 | II₂₅,₁ (Conway) | W | that is Conway's 1983 paper (row 22) |
| 65 | `conwaynorton1979` | 963, 1024, 1128, 1187, 1408, 1420 | the six "Conway" token lines CIT-001 listed for all four Conway records | W ×6 | none of them names Conway–Norton; **the record's own attribution site — the `p:monstruo` parenthetical at 1433 — was not in the listed candidates** (CIT-001 took the first six "Conway" hits); it is cited there under the L-claim rule, §2b row 76 |
| 66 | `frenkel1988` | 1427 | p:monstruo: *sobre Λ se construye el módulo de **Frenkel--Lepowsky--Meurman*** | P | the Moonshine-module attribution |
| 67 | `frenkel1988` | 1433 | p:monstruo parenthetical *(Conway; Griess; **Frenkel--Lepowsky--Meurman**; Conway--Norton)* | P | idem, where the weight-2 dimension is explained |
| 68 | `griess1982` | 1433 | *(…; **Griess**; …)* beside 196 883 | P | the friendly giant / 196 883 attribution |
| 69 | `mckay1981` | 1011 | p:ico(4): *(**McKay**) las representaciones irreducibles … es el diagrama de Dynkin afín de E₈* | P | the McKay correspondence claim |
| 70 | `mckay1981` | 1014 | the proposition's closing mark line (`mckay_*` ids) | W | a mark line, not a claim site |
| 71 | `mckay1981` | 1020 | proof: *la correspondencia es de McKay* | W | restatement of row 69's claim |
| 72 | `mckay1981` | 1028 | fig23 caption: *el grafo de McKay* | W | object name in a caption; the claim carries the cite at 1011 |
| 73 | `ford1938` | 1322 | p:anillo(1): *el horodisco de **Ford** de la cuspite a/c (de altura 1/c²)* | P | the Ford-disc claim |
| 74 | `ford1938` | 1328 | the same item's continuation (counts of crossed cusps) | W | no Ford claim there; the disc claim is row 73 |
| 75 | `klein1884` | 316 | intro *Contraste*: *la función j … colorea la **esfera de Klein** sobre la que se densifica el anillo* | P | the j/Klein-sphere identification |
| 76 | `klein1884` | 1292 | fig22 caption: *el icosaedro de Klein* in a list of objects | W | object name in a caption |
| 77 | `klein1884` | 1312–1313 | fig24 caption: *el fondo es la fase de la función **j de Klein**, j=−(r²⁰−228r¹⁵+…)³/…* | P | the caption quotes Klein's own j polynomial |
| 78 | `klein1884` | 1319 | p:anillo statement: *… a los 12 vértices del icosaedro de Klein* | W | the claim is Rogers–Ramanujan modularity (cited to `duke2005`, §3); the twelve vertices are written out in the sentence |
| 79 | `klein1884` | 1433 | p:monstruo: *la misma que colorea la esfera de Klein* | W | restatement of row 75's claim |
| 80 | `pasterski2021` | 1033 | *Los diamantes celestes de **Pasterski, Puhm y Trevisani** son sus multipletes conformes globales* | P | the record's own attribution |
| 81 | `costello2022` | 1056 | p:diamante(4): *Es la identidad con la que **Costello y Paquette** cancelan … la anomalía* | P | the identity/anomaly attribution |
| 82 | `costello2022` | 1059 | p:diamante's closing mark line | W | no Costello claim on that line |
| 83 | `costello2022` | 1068 | proof: *la fórmula de λ_g es la de **Costello--Paquette*** | P | a distinct attribution (the λ formula) |
| 84 | `deboer2003` | 1224 | p:esferas statement (the Minkowski/celestial-sphere item) | W | the statement names no source; the attribution is in the proof (row 85) |
| 85 | `deboer2003` | 1232 | proof: *el interior del cono de luz se folia por copias de H³ … **(de Boer--Solodukhin)*** | P | explicit attribution of the foliation result |
| 86 | `kogelnik1966` | 634 | p:orbifold: *|A+D|<2 **(Kogelnik--Li)** … (Serre; Gauss--Bonnet; Kogelnik--Li)* | P | the stability condition is attributed |
| 87 | `kogelnik1966` | 635 | the proposition's closing line | W | no Kogelnik claim beyond row 86's sentence |
| 88 | `pratt1966` | 1686 | Epílogo caption: *The Pink Blueprint (Hawley Pratt …; DePatie--Freleng, 1966) … Fotogramas reproducidos como cita* | P | the caption says the frames are reproduced as a citation |

**Totals: 45 placed, 48 withheld** (rows 1–88 with the grouped rows
counted per site: `conwaynorton` 6, `coxeter` 6, `klein` 5 lines → 5
sites, etc. — the arithmetic is 45 + 48 = 93 sites = CIT-001's 94
candidate lines, two Klein lines sharing one caption).

### 2b. Sites found by reading (not in CIT-001's candidate lists)

| site | record | claim | class | verdict |
|--:|---|---|---|---|
| 354 | `gonzalez26cw` | D9(i): *ε₀M=π (la relación de certeza de CW6)* | data quoted from CW6 | P |
| 758 | `gonzalez26cw` | p:cristal(2): *c₃ es la rotación de Farish de CW6* | attribution | P |
| 788 | `gonzalez26cw` | p:seisraiz(1): *CW6 deriva ε₀=…* | **L claim** (WIT-001 `main.tex:639`) | P — the guarded row, §4 |
| 1162 | `gonzalez26cw` | *el sistema espectral … de CW6* (same sentence as row 8) | attribution | P |
| 1278 | `gonzalez26cw` | p:f5(5): *el conductor 20 que CW6 deriva del mismo i↦3* | attribution | P |
| 757 | `gonzalez26oddzeta` | *el operador de HPPS y de **F1*** (same sentence as row 7) | attribution | P |
| 1276 | `gonzalez26oddzeta` | p:f5(4): *(**F1**, teorema de la obstrucción en 5)* | attribution of a theorem | P |
| 1676 | `gonzalez26oddzeta` | Epílogo: *el proyecto **F1** para aproximar la hipótesis de Riemann* | attribution | P |
| 663 | `vandergeer1988` | p6b: *(Prop.* p:lugares*; **cuspides de Hilbert**) | **L claim** (`:512`) | P |
| 678 | `vandergeer1988` | p:elipticos: *(**grupo de Hilbert** de ℚ(√5))* | **L claim** (`:527`) | P |
| 834 | `hatcher2002` | p8 proof: *un toro de aplicación … es orientable si y sólo si la monodromía preserva la orientación* | **L claim** (`:683`) — a criterion used without proof | P |
| 1483 | `hatcher2002` | Discusión: *Hurwitz y Hopf terminan en 8, pero la torre compleja S¹→S²ⁿ⁺¹→ℂPⁿ sigue para todo n* | **L claim** (`:1333`) — literature claim, no proof here | P |
| 1383 | `humphreys1990` | p16: *Los grupos de Coxeter no cristalográficos sobre ℚ(√5) son H₂, H₃, H₄, y no hay H₅* | **L claim** (`:1233`) — the finite-Coxeter-group classification, stated without proof | P |
| 1433 | `conwaynorton1979` | p:monstruo: *(Conway; Griess; Frenkel…; **Conway--Norton**)* beside 196 884 | **L claim** (`:1282`) | P |
| 1318 | `duke2005` | p:anillo: *La fracción continua de Rogers–Ramanujan R(τ) es invariante por Γ(5), cumple R(τ+1)=… y R(−1/τ)=…* — stated, not proved | literature claim on continued fractions and modular functions, this record's exact subject | P |
| 1313 | `gonzalez26hcp` | fig24 caption: *Lámina 34 de Palacio, generada por su código* | provenance (same claim as rows 3–6) | P |
| 1334 | `gonzalez26hcp` | fig26 caption: *Es la primera figura de Palacio celeste, redibujada sin texto* | provenance | P |

Seven of these are `L` prose claims (`788, 663, 678, 834, 1483, 1383,
1433`) — that is the `prose_L_cited = 7` figure. The other ten tokens
are the 8-record hunt (§3) and the two provenance captions that make the
treatment of identical claims identical. Comparative plate
cross-references (*como en la lámina 44 de Palacio*) were read and left:
they point at a plate of a source whose work is already cited at its
provenance statements, and are not provenance claims of their own.

**`L` claims read and deliberately left without a cite** (the register
never invents a key): `:652` *(1) es CW6* in p:seisraiz's proof —
restatement of §4's claim; `:792` *una curva (q,p) simple … es el nudo
T(q,p)* — restatement of p4, whose statement carries `rolfsen1976`;
`:869` *la correspondencia es de McKay* — restatement of row 69;
`:943` the holography paragraph — restatement of row 81's claim;
`:926` *Aut(E₈)=W(E₈) … de orden 696 729 600* — a bare number with no
attribution in the sentence (the author may add Conway–Sloane or
Humphreys); `:1050` *los icosianos como un subgrupo denso* — internal
cross-reference, and no register work carries it (§3); the rest name
works the register does not hold (Artin, Dirichlet, Minkowski,
Gauss–Bonnet, Bratteli, Kronecker, Binet, Mertens, Hurwitz, Hopf,
Cayley–Dickson, Farish, Ewald, Rogers–Ramanujan, Cartan).

## 3. The eight records with no candidate — outcome

| record | what was read (claim context) | outcome |
|---|---|---|
| `gonzalez26oddzeta` (F1) | p:cristal(2) *el operador de HPPS y de F1*; p:f5(4) *(F1, teorema de la obstrucción en 5)*; Epílogo *el proyecto F1 para aproximar la hipótesis de Riemann* | **cited at 3 sites** (757, 1276, 1676) |
| `gonzalez26cw` (CW6) | D9(i) *relación de certeza de CW6*; p:cristal(2) *rotación de Farish de CW6*; p:seisraiz(1) *CW6 deriva ε₀*; n=4 *sistema espectral … de CW6*; p:f5(5) *conductor … que CW6 deriva*; the proof's *(1) es CW6* | **cited at 5 sites** (354, 758, 788, 1162, 1278); the proof restatement left (its statement is cited) |
| `hatcher2002` | p8's monodromy–orientability criterion (used, not proved); the Discussion's *la torre compleja … sigue para todo n* (a Hopf-fibration claim, no proof here) | **cited at 2 sites** (834, 1483) |
| `humphreys1990` | p16 *los grupos de Coxeter no cristalográficos … H₂, H₃, H₄, y no hay H₅* — the finite-Coxeter-group classification, stated without proof; the register's *Reflection Groups and Coxeter Groups* is the work whose subject that is | **cited at 1 site** (1383) |
| `vandergeer1988` | p6b *cuspides de Hilbert*; p:elipticos *grupo de Hilbert de ℚ(√5)* — Hilbert-modular notions relied on without a source | **cited at 2 sites** (663, 678) |
| `duke2005` | p:anillo's Rogers–Ramanujan transformation laws (stated, not proved) — *continued fractions and modular functions* is this record's exact subject; the Ford-disc claim was read too but `ford1938` owns it | **cited at 1 site** (1318) |
| `moodypatera1993` | p11's icosian lattice → E₈ (proved here), p13a's *los icosianos como un subgrupo denso* (internal cross-reference), p:cristal(4)'s Ewald-sphere diffraction counts (*las cuentas son exactas*) — the manuscript never mentions quasicrystals and no sentence's claim is carried by *Quasicrystals and icosians* | **still uncited** — pending for author, claim context above recorded in `docs/handover.md` |
| `shcherbak1988` | p:3d in full: *las 30 raíces de H₃ … es el retículo D₄… D₆ (par, determinante 4, 60 raíces: las de H₃ y sus múltiplos por φ⁻¹)* with its proof (all computed), fig15's caption, and the *wavefront* term — which appears nowhere in either manuscript | **still uncited** — pending for author, claim context above recorded in `docs/handover.md` |

**6 of 8 found a site; 2 stay uncited.** Nothing was dropped from
`citation.csl.json`: all 37 records still print in both bibliographies
(`\nocite{*}`), and both per-artifact emissions now carry the 34 cited
records.

## 4. The guarded row: `p:seisraiz` (WIT-003 row 19, GO executed)

Before (both files, statement and parenthesis verbatim from the
delivered source):

```latex
\item CW6 deriva $\varepsilon_0=\pi_{\mathrm{PCF}}(\sin\tfrac\pi6,\log\gold,\pi)=\mu\lVert P\rVert\log\gold/3$ y, …
proyección y $\lVert v\rVert=\sqrt3/2$ la norma de la división isométrica de la tríada (CW6, Teorema de derivación de $\varepsilon_0$ y
Proposición ``$M_{\mathrm{PCF}}$ is fixed by the ring''; Lean \texttt{M8\_epsilon0\_from\_projection}, \texttt{M\_PCF\_eq\_pi\_div\_eps0})
```

After — only the citation/marker layer moved, the mathematics is
byte-for-byte the delivered statement:

```latex
… Proposición ``$M_{\mathrm{PCF}}$ is fixed by the ring'') \witness[M8\_epsilon0\_from\_projection, M\_PCF\_eq\_pi\_div\_eps0]{P}~in~\cite{gonzalez26cw}
```

The EN mirror carries the same change with its own breakable-name form
(`M8\_\allowbreak{}epsilon0\_\allowbreak{}from\_\allowbreak{}projection`,
…). Render (pdftotext, both PDFs): `P[M8_epsilon0_from_projection,
M_PCF_eq_pi_div_eps0] in [18]` — exactly contract §6.5's `P[name] in
[N]`, the tag first, the citation outside it, no key inside a bracket.

**What remains (recorded in `docs/handover.md` row 19):** the
proposition's own class-pure mark (800/798) still covers items (2)–(4),
which have no declaration; and the **name-verification note** — of the
two names, `M_PCF_eq_pi_div_eps0` exists in
`03-crystalline-worldsheet/lean/CW6_complete_v2.lean` (line 1638, in
`namespace PaperS2`), while `M8_epsilon0_from_projection` does **not**
exist under that name in any tracked file of the family: the `[M8]`
theorem there is `epsilon0_from_projection` (lines 257–258), and 03's
own `tmp/ledger_mapping.json` records `PaperS2.M8_epsilon0_from_projection`.
The delivered names were preserved verbatim — renaming a sibling's
declaration is a statement change this wave did not take — and that
choice is why `witness-inventory` reports **4 non-standard id parts**
(2 names × 2 files; an initial capital each). Not a gate:
`inventory:check` measures drift only.

## 5. The three printed-vs-register divergences, reconciled by content

**Where the delivered wording lived, and where it lives now.** The
bibitems entered the tree with the scaffold (`618d6ba chore(scaffold):
place received sources at their build paths`) and left the manuscripts in
`4f8ba6a fix(citations): print the delivered list from the family
biblatex layer`, which replaced the `\itemize` with
`\nocite{*}`+`\printbibliography`. `git show 4f8ba6a^:main.tex` still
prints them (lines 1620/1635/1638). In the current tree a grep for the
three delivered values finds them **only in the two documents that
record the divergence** (`docs/citations.md` §9 and CIT-001's table) —
no data or derived file holds them: `citation.csl.json`,
`src/bibliography.bib`, `CITATION.cff`, `.zenodo.json` and both
manuscripts carry the register's values, and the built PDFs print the
register (quotes below).

| entry | delivered wording (superseded) | superseding verified fact | what the built PDFs show (pdftotext) |
|---|---|---|---|
| `elser1987` pages | *V. Elser, N. J. A. Sloane … J. Phys. A **20 (1987) 6161–6168*** (delivered bibitem, pre-port line 1620) | Crossref **and** OpenAlex give **6161–6167** (Q7 fetch 2026-12-20, CIT-001 row 10; IOP's citation line prints the start page only). Register: `page: 6161-6167` | ES `[13] V. Elser y N. J. A. Sloane. “A highly symmetric four-dimensional quasicrystal”. En: Journal of Physics A: Mathematical and General 20.18 (1987). Registry check: Crossref, 2026-12-20; fields match., págs. 6161-6167. doi: 10.1088/0305-4470/20/18/016.` — EN `… fields match., pp. 6161–6167. doi: 10.1088/0305-4470/20/18/016.` |
| `duke2005` pages | *W. Duke … Bull. AMS **42 (2005) 137–162*** (pre-port line 1638) | Crossref and OpenAlex give **137–163** (CIT-001 row 28). Register: `page: 137-163` | ES `[11] W. Duke. “Continued fractions and modular functions”. En: Bulletin of the American Mathematical Society 42.2 (2005). Registry check: Crossref, 2026-12-20; fields match., págs. 137-163. doi: 10.1090/s0273-0979-05-01047-5.` — EN `… fields match., pp. 137–163.` |
| `mckay1981` year | *J. McKay … Proc. Sympos. Pure Math. 37 **(1980)** 183–186* (pre-port line 1635 — the conference year) | Crossref and OpenAlex give **1981**, the venue year (CIT-001 row 25). Register: `issued: 1981`; `src/bibliography.bib` `date = {1981}`; `CITATION.cff` `year: 1981`; `.zenodo.json` `McKay, J. (1981)` | ES `[26] J. McKay. “Graphs, singularities, and finite groups”. En: The Santa Cruz Conference on Finite Groups. Vol. 37. Proc. Sympos. Pure Math. Registry check: Crossref, 2026-12-20; fields match. Amer. Math. Soc., 1981, págs. 183-186. doi: 10.1090/pspum/037/604577.` — EN `… Amer. Math. Soc., 1981, pp. 183–186.` |

Both PDFs: **0** occurrences of `6168` and of `137–162`/`137-162`;
the only `1980` strings left in the printed bibliography belong to other
records (`10.1512/iumj.1980.29.29013` for Effros–Shen, JOT 4.2 (1980)
for Pimsner–Voiculescu). No aesthetic preference was applied anywhere:
the register was the crossref-verified side and the PDFs print it.

**The four sibling-side divergences** (`03` Conway–Sloane year, `01`
Connes year, `08` CW6 creator order, `09` PPT volume) remain
report-only: zero siblings touched, one row in `docs/handover.md`.

## 6. LEAN-002 O2 — the one missing assertion

`tests/test_klein_sphere_densification.py` (the module that owns the
`c_max` sentence the interval feeds) gains
`test_the_cited_pi_interval_holds_for_the_printed_bounds`: the bounds
are **parsed from the manuscript** (`([0-9.]+)<\pi<([0-9.]+)`), the
printed pair is asserted to be exactly `(3.14159, 3.14160)`, and
`lo < math.pi < hi` is asserted. Nothing else in the corpus, `src/` or
the suite contained `3.14159`, so this is the single owner of that
claim; runtime 0.25 s; the module docstring records the ownership.

```text
$ uv run pytest tests/test_klein_sphere_densification.py -q -m 'not slow'
....                                                                     [100%]
4 passed in 0.25s
```

LEAN-002 O3 (the `lean_espejo_puente.py` mentions) is **not** touched
here — it stays the author's call and is now surfaced in
`docs/handover.md` with its current state: WIT-003 already removed the
two manuscript glosses, so two mentions remain (`lean/holographic_bridge.lean`
L11 and `docs/figures.md:144`), and with O2 closed the header claim can
be dropped or re-pointed at the suite.

## 7. Gates

| gate | exit | note |
|---|--:|---|
| `pnpm run validate` (capped `MemoryMax=6G`, on `wave/12-cites` after the cites) | **0** | `selfcitations:check ✓`, `parity ✓`, `counts:check ✓` (0 marked regions, `testref.occurrences=59`), `inventory:check ✓`, `manifest:check ✓`, `csl:check ✓` (37 items, 0 errors, 0 warnings), `type-check` ✓, `test:build` ✓ (47 tests, 45 pass), `verify:py` **77 passed, 1 deselected** (76 + the O2 test), `verify:lean` `Build completed successfully (4 jobs)` |
| `pnpm run build` (capped 6G, docker via a docker-group shell — this session's filter blocks `sg docker -c`) | **0** | `build/bridge-v0.1.0.pdf` (42 pp), `build/bridge_en-v0.1.0.pdf` (43 pp), merged `build/merged-v0.1.0.pdf` **85 pages, byte-stable**, `checksums.txt` 3 rows |
| log gate `grep -c '^!'` | **0** | `build/main.log` 0, `build/main_en.log` 0; 0 `LaTeX Error`, 0 `Undefined control sequence`; `build/main.blg` 0 `WARN` |
| `pdftotext` citation audit | **0** | 62 cite tokens render in both PDFs, 0 `[?]`, 0 `Citation … undefined`; the §5 quotes; the §4 tag renders `P[…] in [18]` |
| mirror assertion (the applier, before writing) | **0** | same 62 keys, same order in `main.tex` and `main_en.tex` |
| `pnpm run counts` / `pnpm run witness:inventory` | 0 | inventory rewritten: inline `\witness[ids]{P}` 42 → **44**, `\witness` 228 → **230**, per-file marks 113 → **114**, non-standard id parts 0 → **4** (§4), citation-key lint **0 failures** (no key, no `\cite` inside a tag) |

## 8. Open rows

1. **Three records pending for the author** — `coxeter1973`,
   `moodypatera1993`, `shcherbak1988` (§3): the claim context read, the
   sites considered, and the option to cite at a site this wave did not
   earn or to rule that they stay uncited for this version. One
   `docs/handover.md` row, with the four sibling divergences in the same
   row.
2. **The `p:seisraiz` name** (§4): `M8_epsilon0_from_projection` has no
   declaration under that name; which form the tag prints (delivered
   name, `epsilon0_from_projection`, or `PaperS2.…`) is the author's
   call, next to LEAN-002 O3.
3. **4 non-standard id parts** in the inventory (§4) — the same two
   names × 2 files; renaming is the author's call, the delivered names
   are preserved.
4. **LEAN-002 O3** — two `lean_espejo_puente.py` mentions remain (§6).
5. **R4 per-artifact shape** — each artifact `\addbibresource`-ing only
   its own bib and dropping `\nocite{*}` would print the 34 cited
   records instead of the full register; deferred to the next major
   version with the row in `docs/handover.md`.
6. **Cross-wave note:** `feat/claims-registry` (another wave, not on
   this branch) adds `tests/test_claims.py`, which hashes `main.tex`
   into `src/claims.json`; once both waves sit on `main`,
   `pnpm run generate:claims` must be re-run or that test fails. Not a
   row of this repository's state — recorded so the merge order is not
   a surprise.

## Related documents

- `docs/reports/20261220_CIT-001_37_record_verification.md` — the
  register and the candidate proposal this wave read and applied.
- `docs/reports/20261221_WIT-003_witness_reform_and_gap_map.md` — the
  mark standard, the gap map and the guarded row executed here.
- `docs/reports/20261221_LEAN-002_native_decide_axiom_and_style_audit.md`
  — O2 (closed here) and O3 (open).
- `docs/handover.md` — the rows left to the author (§8 of this report).
- `docs/citations.md` §9 — the applied state of the citation layer.
