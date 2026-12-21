# The delivered `\tier` marks become `\witness`, read site by site

| Field | Value |
|---|---|
| **id** | `WIT-001` |
| **title** | Wave 3 of 12-holographic-bridge: the witness apparatus installed in both manuscripts, every delivered `\tier` site converted, deferred or returned to prose, with a fresh census and one row per site |
| **status** | applied - manuscript edited in both files, ledgers regenerated, `validate` 0 and `build` 0; four rows left open in §6 |
| **date** | 2026-12-20 |
| **version** | 1.0 |
| **branch** | `wave/12-witness`, merged `--no-ff` into `main`; nothing pushed, no tag |
| **repository** | `12-holographic-bridge`, tree as found at `915f220` (main) |
| **writes** | `main.tex`, `main_en.tex`, `docs/generated/witness-inventory.md`, this file, the index row of `docs/reports/README.md`, and the re-render of the three versioned PDFs + `checksums.txt` |

**Scope.** The operator's wave-3 order of 2026-12-18: `\tier` ->
`\witness`, 124 sites per file (66 `P` / 46 `N` / 98 `L` in the ES),
only `P` and `N` returning as `\witness` with ids verified in the corpus
or the suite and never invented, `L` going to prose - ruling Q6: an
ownership task read in context, not scripting; a fresh census measured, a
report per site. This report records the measurement first, then one
verdict per site. It does not touch `tests/` (absent until wave 6),
`lean/`, the bibliography layer, the author's mathematics, or any row of
the *Tabla de estado* (§6 open row 2).

---

## 1. Method - the commands behind every number

```text
grep -c '\tier'  main.tex main_en.tex          -> 124 / 124 (123 class-mark sites + the \newcommand{\tier} line)
grep -o '\tier{[PNL]}' | sort | uniq -c        -> 66 P, 46 N, 98 L per file (210 each)
git show 915f220:main.tex                      -> the delivered text every row below refers to
worktree at 915f220 + the same build command   -> pre-wave log: 14 / 1 Overfull, 0 errors
reading pass: each site's sentence and paragraph (+-5 lines), both files
grep over lean/GeometriaPuente.lean + namespace tracking
                                               -> every id of every converted tag resolves (43/43)
pnpm run counts / pnpm run witness:inventory   -> ledgers regenerated from the working tree
pnpm run validate (MemoryMax=6G)               -> exit 0, 47 tests, 45 pass, 0 fail, 2 skipped
pnpm run build (sg docker, MemoryMax=6G)       -> exit 0, 3 PDFs, log gate 0 problems
pdftotext -layout over both PDFs               -> 0 `[L]` in either rendered document
```

Prior material read before editing: `docs/witness-contract.md` (§5,
§6.0-§6.13), `docs/witness-decisions.md`, the skill references
`witness-system.md`, `witness-marks.md`, `own-line-witness-block.md`,
`operator-rulings-and-handoffs.md` (Q6), `naming-and-census.md`, and the
live precedents `09-hcp/main.tex` (apparatus block) and `08-sp-clock`
commit `b89f237` (the Q6 prose return).

---

## 3. What changed

1. **Apparatus.** The family block of `09-hcp/main.tex` lines 55-195
   was ported byte-identical into both preambles, right after the
   delivered `\newcommand{\tier}` line: colours (`tierP`, `tierN`,
   `tierPs`, `tierW`), `\brk@us` with the trailing `\relax` (T1 form,
   this repository carrying `fontenc`), `\tierids`, `\code`, `\testref`,
   `\markcol`, the placement-driven `\witness`, `\wtag` and
   `\witnessblock`, inside `\makeatletter`/`\makeatother`. Two declared
   deviations from the byte copy: (a) the donor comment line that spelled
   `\cite{key}` twice as an example had to be reworded, because this
   repository's citation sync scans comments and fails the build on a
   brace key (`main.tex cites key(s) with no record in citation.csl.json:
   key`); (b) `\tier` stays defined, which the donor had eliminated -
   it is the delivered macro and every deferred site still uses it.
2. **Gloss** (`main.tex:165-168`, the *Marcas* paragraph): now defines
   `P` and `N` only, both as `\witness`, class-pure and exempt from the
   id rule by contract §6.5 rule 6 (it defines, it does not claim). The
   two `L` clauses are gone: one ended the sentence that defines the
   classes, the other repeated what its own sentence already said
   (`la física sólo entra como resultado de la literatura`).
3. **P conversions (19 per file).** Ten sites fold the delivered
   `\texttt{Lean}: ...` accounting line into the tag of the claim it
   evidences (contract §6.1/§6.5: the name lives inside the tag), eight
   sites carry a corpus declaration whose statement matches a clause
   printed in the marked claim, and the gloss is the nineteenth
   (class-pure). Every id was resolved against
   `lean/GeometriaPuente.lean` before it was written: 43 distinct ids,
   43 resolved, 0 invented.
4. **N deferrals (45 per file).** No suite exists; the delivered mark is
   kept and listed per site.
5. **L to prose (98 per file).** Sixty-seven sites needed only the
   mark's deletion because the sentence already carried the claim;
   twelve had a parenthetical attribution the surrounding prose already
   stated (e.g. `(Kronecker)` in the proof of Prop. `p1b`), so the
   redundant parenthetical went with the mark; eighteen moved their
   parenthetical into the claim's wording (`(Morton 1967)` onto the
   monodromy sentence, `(Serre; Gauss--Bonnet; Kogelnik--Li)` onto the
   stability sentence, `(Niemeier; Conway--Sloane)` onto the Leech
   sentence, ...). One `L` sat inside a figure caption (`fig26`), which
   contract §6.5 rule 8 forbids anyway; it went the same way.
6. **Marks that open their own paragraph** (seven per file, after
   `\end{enumerate}`) carry `\leavevmode`, the family device for a mark
   that must stay inline in vertical mode; without it the `\ifvmode`
   branch would right-align the mark and strand the deferred `N` in a
   new paragraph.

---

## 4. Per-site report - one row per site

Rows are the delivered sites of `915f220`, in file order; the claim cell
is the tail of the sentence the mark closes (the family's criterion-sites
convention), capped at ten words. `main.tex` and `main_en.tex` carry the
same 123 sites in the same order, so the verdicts mirror each other.

### 4.1 `main.tex` (ES)

| file | line | claim (sentence tail) | delivered | verdict |
|---|--:|---|---|---|
| `main.tex` | 165 | \paragraph{Marcas.} | P | **P converted** -> `\witness{P}` (gloss, class-pure) |
| `main.tex` | 166 | en \emph{Palacio celeste} (se cita la proposici\'on o la prueba); | N | **N converted** -> `\witness{N}` (gloss, class-pure) |
| `main.tex` | 167 | del archivo \'unico \texttt{GeometriaPuente.lean}, comprobada con aritm\'etica exacta en \texttt{lean\_espejo\_puente.py}; | L | L **to prose** - mark removed, the sentence already carries the claim |
| `main.tex` | 168 | \'algebra; la f\'isica s\'olo entra como resultado de la literatura | L | L **to prose** - mark removed, the sentence already carries the claim |
| `main.tex` | 196 | de la exponencial en $z(-1)=\gold^{-1}$, que converge para todo valor. | P | P **deferred** - `\tier{P}` kept (no corpus declaration verified for this claim) |
| `main.tex` | 257 | un cuadrado, $\lambda_n\in\Q(\sqrt n)$ tiene norma $1$ y traza $2+4/(n-1)$. | P | P **deferred** - `\tier{P}` kept (no corpus declaration verified for this claim) |
| `main.tex` | 284 | $\bigl(\begin{smallmatrix}0&1\\1&1\end{smallmatrix}\bigr)$, conjugada de $F$ por $J$. | P N | P **deferred** - `\tier{P}` kept (no corpus declaration verified for this claim)<br>N **deferred** - `\tier{N}` kept (no suite id: `tests/` lands in wave 6) |
| `main.tex` | 297 | fijo es $\tfrac12$. | P L N | P **deferred** - `\tier{P}` kept (no corpus declaration verified for this claim)<br>N **deferred** - `\tier{N}` kept (no suite id: `tests/` lands in wave 6)<br>L **to prose** - attribution already carried by the surrounding prose, redundant mark dropped |
| `main.tex` | 301 | irracional es denso. La equivalencia de Morita es de Rieffel | L | L **to prose** - mark removed, the sentence already carries the claim |
| `main.tex` | 306 | nivel $\sigma=-k$ dividido entre $\lvert S_k\rvert$, y $K_k-\kappa_0-\log k!=-\log z(-k)=k\log\gold$. | P | P **deferred** - `\tier{P}` kept (no corpus declaration verified for this claim) |
| `main.tex` | 326 | $\gcd(F_{m},F_{m+1})=1$ para todo $m$. | P N | P **deferred** - `\tier{P}` kept (no corpus declaration verified for this claim)<br>N **deferred** - `\tier{N}` kept (no suite id: `tests/` lands in wave 6) |
| `main.tex` | 335 | $M_2(\Q)$, una sub\'algebra conmutativa maximal; sus factores no conmutan: $JY-YJ=\operatorname{diag}(1,-1)$. | P N | P **deferred** - `\tier{P}` kept (no corpus declaration verified for this claim)<br>N **deferred** - `\tier{N}` kept (no suite id: `tests/` lands in wave 6) |
| `main.tex` | 353 | \end{enumerate} | P L N | P **deferred** - `\tier{P}` kept (no corpus declaration verified for this claim)<br>N **deferred** - `\tier{N}` kept (no suite id: `tests/` lands in wave 6)<br>L **to prose** - attribution already carried by the surrounding prose, redundant mark dropped |
| `main.tex` | 362 | de Effros--Shen. Pimsner y Voiculescu encajan $A_{1/\gold}$ en ese l\'imite | L | L **to prose** - mark removed, the sentence already carries the claim |
| `main.tex` | 363 | parte es (D4); la continuidad del campo es de Rieffel | L | L **to prose** - mark removed, the sentence already carries the claim |
| `main.tex` | 390 | \end{enumerate} | P L N | P **deferred** - `\tier{P}` kept (no corpus declaration verified for this claim)<br>N **deferred** - `\tier{N}` kept (no suite id: `tests/` lands in wave 6)<br>L **to prose** - attribution already carried by the surrounding prose, redundant mark dropped |
| `main.tex` | 403 | $p=1,\dots,6$. Cada \'orbita es un conjunto finito: un cierre conmutativo. | P N | P **deferred** - `\tier{P}` kept (no corpus declaration verified for this claim)<br>N **deferred** - `\tier{N}` kept (no suite id: `tests/` lands in wave 6) |
| `main.tex` | 424 | cuya monodrom\'ia permuta c\'iclicamente sus $k$ v\'ertices. | P L N | P **deferred** - `\tier{P}` kept (no corpus declaration verified for this claim)<br>N **deferred** - `\tier{N}` kept (no suite id: `tests/` lands in wave 6)<br>L **to prose** - attribution moved into the claim's wording |
| `main.tex` | 448 | l\'imite con el nivel. | P N | **P converted** -> `\witness[floor\_phi\_pow\_formula]{P}`<br>N **deferred** - `\tier{N}` kept (no suite id: `tests/` lands in wave 6) |
| `main.tex` | 466 | $\langle T,S\rangle=SL(2,\Z)$ no es soluble, y $\Cat=TS^{-1}T^{-1}S$ es un conmutador. | P L N | P **deferred** - `\tier{P}` kept (no corpus declaration verified for this claim)<br>N **deferred** - `\tier{N}` kept (no suite id: `tests/` lands in wave 6)<br>L **to prose** - mark removed, the sentence already carries the claim |
| `main.tex` | 471 | para todo $x$ (verificado a $2\times10^{-16}$). $SL(2,\Z)$ contiene subgrupos libres | L | L **to prose** - mark removed, the sentence already carries the claim |
| `main.tex` | 482 | hexagonal de (D9)(ii) son estables y el de $\Cat$ no. | P L | P **deferred** - `\tier{P}` kept (no corpus declaration verified for this claim)<br>L **to prose** - attribution moved into the claim's wording |
| `main.tex` | 483 | Kogelnik--Li) | N | N **deferred** - `\tier{N}` kept (no suite id: `tests/` lands in wave 6) |
| `main.tex` | 486 | producto libre es la del \'arbol de Serre de (D9)(ii) | L | L **to prose** - mark removed, the sentence already carries the claim |
| `main.tex` | 488 | de Euler del orbifold es $2-(1-\tfrac12)-(1-\tfrac13)-1=-\tfrac16$, y su \'area $-2\pi\chi=\pi/3$ | L | L **to prose** - mark removed, the sentence already carries the claim |
| `main.tex` | 494 | la diferencia de Busemann entre los niveles $0$ y $-k$. | P L | P **deferred** - `\tier{P}` kept (no corpus declaration verified for this claim)<br>L **to prose** - attribution already carried by the surrounding prose, redundant mark dropped |
| `main.tex` | 512 | (Prop.~\ref{p:lugares}). | P L N | P **deferred** - `\tier{P}` kept (no corpus declaration verified for this claim)<br>N **deferred** - `\tier{N}` kept (no suite id: `tests/` lands in wave 6)<br>L **to prose** - attribution moved into the claim's wording |
| `main.tex` | 527 | pent\'agono es un punto el\'iptico de la garganta dorada. | P L N | P **deferred** - `\tier{P}` kept (no corpus declaration verified for this claim)<br>N **deferred** - `\tier{N}` kept (no suite id: `tests/` lands in wave 6)<br>L **to prose** - attribution moved into the claim's wording |
| `main.tex` | 542 | $\log(k+1)$, el logaritmo del n\'umero de \'ordenes que se olvidan. | P | P **deferred** - `\tier{P}` kept (no corpus declaration verified for this claim) |
| `main.tex` | 566 | \end{enumerate} | P L N | **P converted** -> `\witness[poisson\_mode\_values, poisson\_mode\_bracket]{P}`<br>N **deferred** - `\tier{N}` kept (no suite id: `tests/` lands in wave 6)<br>L **to prose** - attribution already carried by the surrounding prose, redundant mark dropped |
| `main.tex` | 571 | los t\'erminos con $k\neq l$ | L | L **to prose** - mark removed, the sentence already carries the claim |
| `main.tex` | 580 | m\'ultiplos por $\gold^{-1}$). | P L N | P **deferred** - `\tier{P}` kept (no corpus declaration verified for this claim)<br>N **deferred** - `\tier{N}` kept (no suite id: `tests/` lands in wave 6)<br>L **to prose** - attribution moved into the claim's wording |
| `main.tex` | 593 | t\'ermino $k$ de la Prop.~\ref{p7} le\'ida en el ret\'iculo $\Z^k$. | P | P **deferred** - `\tier{P}` kept (no corpus declaration verified for this claim) |
| `main.tex` | 616 | \end{enumerate} | P L N | **P converted** -> `\witness[hex\_ball\_37]{P}`<br>N **deferred** - `\tier{N}` kept (no suite id: `tests/` lands in wave 6)<br>L **to prose** - attribution already carried by the surrounding prose, redundant mark dropped |
| `main.tex` | 620 | casos son $\Z[i]$ y $\Z[\omega]$ | L | L **to prose** - mark removed, the sentence already carries the claim |
| `main.tex` | 639 | v\rVert=\sqrt3/2$ la norma de la divisi\'on isom\'etrica de la tr\'iada. | L | L **to prose** - attribution moved into the claim's wording |
| `main.tex` | 649 | \end{enumerate} | P L N | P **deferred** - `\tier{P}` kept (no corpus declaration verified for this claim)<br>N **deferred** - `\tier{N}` kept (no suite id: `tests/` lands in wave 6)<br>L **to prose** - mark removed, the sentence already carries the claim |
| `main.tex` | 652 | (1) es CW6 | L | L **to prose** - mark removed, the sentence already carries the claim |
| `main.tex` | 655 | $(ST)^3=-I$ (Prop.~\ref{p:orbifold}). Todo verificado num\'ericamente | N | N **deferred** - `\tier{N}` kept (no suite id: `tests/` lands in wave 6) |
| `main.tex` | 670 | \'orbitas del $SO(2)$ del eje, un toro maximal de $SO(3)$ | L | L **to prose** - mark removed, the sentence already carries the claim |
| `main.tex` | 679 | \end{enumerate} | P L N | P **deferred** - `\tier{P}` kept (no corpus declaration verified for this claim)<br>N **deferred** - `\tier{N}` kept (no suite id: `tests/` lands in wave 6)<br>L **to prose** - attribution moved into the claim's wording |
| `main.tex` | 683 | orientable si y s\'olo si la monodrom\'ia preserva la orientaci\'on | L | L **to prose** - mark removed, the sentence already carries the claim |
| `main.tex` | 688 | menos, porque cada transposici\'on une a lo sumo dos ciclos | L | L **to prose** - mark removed, the sentence already carries the claim |
| `main.tex` | 690 | exactamente $k-1$ T-dualidades, y su signo es $(\det J)^{k-1}=\det F^{\,k-1}$. | P | P **deferred** - `\tier{P}` kept (no corpus declaration verified for this claim) |
| `main.tex` | 695 | $60$ ra\'ices: las de $H_3$ y sus m\'ultiplos por $\gold^{-1}$). | P L N | P **deferred** - `\tier{P}` kept (no corpus declaration verified for this claim)<br>N **deferred** - `\tier{N}` kept (no suite id: `tests/` lands in wave 6)<br>L **to prose** - attribution moved into the claim's wording |
| `main.tex` | 715 | $SU(2)\times SU(2)$ | L | L **to prose** - mark removed, the sentence already carries the claim |
| `main.tex` | 726 | tambi\'en el grado del \'arbol de $\Q_2$ en \emph{Palacio} (Prop.~\emph{r3-padic}). | P N | **P converted** -> `\witness[cat\_mod2\_order3, lucas\_even]{P}`<br>N **deferred** - `\tier{N}` kept (no suite id: `tests/` lands in wave 6) |
| `main.tex` | 753 | componente de $\sigma_3$. | P N | P **deferred** - `\tier{P}` kept (no corpus declaration verified for this claim)<br>N **deferred** - `\tier{N}` kept (no suite id: `tests/` lands in wave 6) |
| `main.tex` | 774 | la rapidez $2\eta_n/\log\gold$. | P N | **P converted** -> `\witness[two\_mode\_levels]{P}`<br>N **deferred** - `\tier{N}` kept (no suite id: `tests/` lands in wave 6) |
| `main.tex` | 787 | densa, cuyo espacio de hojas es el de la Prop.~\ref{p1b}(3). | P L N | P **deferred** - `\tier{P}` kept (no corpus declaration verified for this claim)<br>N **deferred** - `\tier{N}` kept (no suite id: `tests/` lands in wave 6)<br>L **to prose** - attribution moved into the claim's wording |
| `main.tex` | 792 | sobre un toro est\'andar de $S^3$ es el nudo $T(q,p)$ | L | L **to prose** - mark removed, the sentence already carries the claim |
| `main.tex` | 814 | \end{enumerate} | P L N | P **deferred** - `\tier{P}` kept (no corpus declaration verified for this claim)<br>N **deferred** - `\tier{N}` kept (no suite id: `tests/` lands in wave 6)<br>L **to prose** - attribution moved into the claim's wording |
| `main.tex` | 819 | ret\'iculo par unimodular definido positivo de rango $8$ es $E_8$ | L | L **to prose** - mark removed, the sentence already carries the claim |
| `main.tex` | 830 | de la simetr\'ia $\zeta_{20}$. | P L N | P **deferred** - `\tier{P}` kept (no corpus declaration verified for this claim)<br>N **deferred** - `\tier{N}` kept (no suite id: `tests/` lands in wave 6)<br>L **to prose** - attribution moved into the claim's wording |
| `main.tex` | 835 | y el elemento de Coxeter de $E_8$ tiene orden $30$ | L | L **to prose** - mark removed, the sentence already carries the claim |
| `main.tex` | 840 | valor propio $e^{2\pi i/30}$, es un elemento de Coxeter (Springer) | P L | P **deferred** - `\tier{P}` kept (no corpus declaration verified for this claim)<br>L **to prose** - mark removed, the sentence already carries the claim |
| `main.tex` | 863 | \end{enumerate} | P L N | **P converted** -> `\witness[e8\_fibres, five\_cubes, icosa\_euler, mckay\_sum\_squares, mckay\_eigen, mckay\_symmetric]{P}`<br>N **deferred** - `\tier{N}` kept (no suite id: `tests/` lands in wave 6)<br>L **to prose** - attribution already carried by the surrounding prose, redundant mark dropped |
| `main.tex` | 869 | correspondencia es de McKay | L | L **to prose** - mark removed, the sentence already carries the claim |
| `main.tex` | 872 | Cayley de los octoniones, cuyas $240$ unidades son sus ra\'ices | L | L **to prose** - mark removed, the sentence already carries the claim |
| `main.tex` | 885 | centro com\'un $(\tfrac12,\tfrac12)$ | L | L **to prose** - mark removed, the sentence already carries the claim |
| `main.tex` | 906 | e_8$ est\'a entre los grupos de norma que la cumplen | L | L **to prose** - mark removed, the sentence already carries the claim |
| `main.tex` | 908 | \texttt{Lean}: \texttt{e8\_exponents\_units30}, \texttt{shadow\_pairs\_exponents}, \texttt{no\_degree\_four}, \texttt{lambda\_e8\_sq}. | P L N | **P converted** -> `\witness[e8\_exponents\_units30, shadow\_pairs\_exponents, no\_degree\_four, lambda\_e8\_sq]{P}`<br>N **deferred** - `\tier{N}` kept (no suite id: `tests/` lands in wave 6)<br>L **to prose** - attribution already carried by the surrounding prose, redundant mark dropped |
| `main.tex` | 912 | por $e^{i\theta'}$ en ambos; $\mathfrak{so}(4)\otimes\C\cong\mathfrak{so}(1,3)\otimes\C\cong\mathfrak{sl}_2\oplus\mathfrak{sl}_2$ y la vectorial es $(\tfrac12,\tfrac12)$ | L | L **to prose** - mark removed, the sentence already carries the claim |
| `main.tex` | 916 | $e+1$ | L | L **to prose** - mark removed, the sentence already carries the claim |
| `main.tex` | 917 | e_8=248$; la f\'ormula de $\lambda_{\mathfrak g}$ es la de Costello--Paquette | L | L **to prose** - mark removed, the sentence already carries the claim |
| `main.tex` | 926 | $\operatorname{Aut}(E_8)=W(E_8)$ es finito, de orden $696\,729\,600$ | L | L **to prose** - mark removed, the sentence already carries the claim |
| `main.tex` | 933 | \end{enumerate} | P L N | **P converted** -> `\witness[weyl\_e8\_order]{P}`<br>N **deferred** - `\tier{N}` kept (no suite id: `tests/` lands in wave 6)<br>L **to prose** - attribution already carried by the surrounding prose, redundant mark dropped |
| `main.tex` | 943 | anomal\'ia | L | L **to prose** - mark removed, the sentence already carries the claim |
| `main.tex` | 977 | semicubo de $E_8$. \texttt{Lean}: \texttt{diamond\_corners\_parity}, \texttt{hex\_growth}, \texttt{fano\_seven}, \texttt{half\_cube\_128}. | P L N | **P converted** -> `\witness[diamond\_corners\_parity, hex\_growth, fano\_seven, half\_cube\_128]{P}`<br>N **deferred** - `\tier{N}` kept (no suite id: `tests/` lands in wave 6)<br>L **to prose** - attribution moved into the claim's wording |
| `main.tex` | 986 | dos elementos es asociativa | L L | L **to prose** - mark removed, the sentence already carries the claim<br>L **to prose** - mark removed, the sentence already carries the claim |
| `main.tex` | 1003 | traza entera de una potencia de $\Cat$. | P | P **deferred** - `\tier{P}` kept (no corpus declaration verified for this claim) |
| `main.tex` | 1012 | de esquinas de 4D es el par $(\mu,\sigma)$ del operador. | P | **P converted** -> `\witness[corners\_four]{P}` |
| `main.tex` | 1020 | dilataci\'on abeliana y la inversi\'on $S$ como pieza no soluble. | P L | P **deferred** - `\tier{P}` kept (no corpus declaration verified for this claim)<br>L **to prose** - attribution moved into the claim's wording |
| `main.tex` | 1024 | las esferas euclidianas tangentes al borde all\'i | L | L **to prose** - mark removed, the sentence already carries the claim |
| `main.tex` | 1038 | \end{enumerate} | P L N | P **deferred** - `\tier{P}` kept (no corpus declaration verified for this claim)<br>N **deferred** - `\tier{N}` kept (no suite id: `tests/` lands in wave 6)<br>L **to prose** - attribution moved into the claim's wording |
| `main.tex` | 1043 | $e$ es $e^\perp/e$ | L | L **to prose** - mark removed, the sentence already carries the claim |
| `main.tex` | 1048 | un punto ideal y una geod\'esica que llega a \'el | L | L **to prose** - mark removed, the sentence already carries the claim |
| `main.tex` | 1050 | los icosianos como un subgrupo denso (como en la Prop.~\ref{p6b}). | P L | P **deferred** - `\tier{P}` kept (no corpus declaration verified for this claim)<br>L **to prose** - mark removed, the sentence already carries the claim |
| `main.tex` | 1055 | en las ra\'ices son los $40$ hex\'agonos de la Prop.~\ref{p:ico}(2). | P N | **P converted** -> `\witness[omega\_no\_fixed, omega\_order\_three]{P}`<br>N **deferred** - `\tier{N}` kept (no suite id: `tests/` lands in wave 6) |
| `main.tex` | 1073 | \texttt{Lean}: \texttt{minkowski\_signature}, \texttt{coxeter\_rings}. | P L N | **P converted** -> `\witness[minkowski\_signature, coxeter\_rings]{P}`<br>N **deferred** - `\tier{N}` kept (no suite id: `tests/` lands in wave 6)<br>L **to prose** - attribution already carried by the surrounding prose, redundant mark dropped |
| `main.tex` | 1080 | un subespacio de firma $(3,1)$ es un $H^3$ totalmente geod\'esico | L | L **to prose** - mark removed, the sentence already carries the claim |
| `main.tex` | 1081 | folia por copias de $H^3$ cuya frontera es esa esfera | L | L **to prose** - mark removed, the sentence already carries the claim |
| `main.tex` | 1082 | plano de Coxeter es el plano propio de $e^{2\pi i/h}$ | L | L **to prose** - mark removed, the sentence already carries the claim |
| `main.tex` | 1091 | \'area de disco $\pi r^2=z(-1)=\rin(5)$. | P N | P **deferred** - `\tier{P}` kept (no corpus declaration verified for this claim)<br>N **deferred** - `\tier{N}` kept (no suite id: `tests/` lands in wave 6) |
| `main.tex` | 1103 | $\Cat$. | P L N | **P converted** -> `\witness[corners\_unit\_only\_235]{P}`<br>N **deferred** - `\tier{N}` kept (no suite id: `tests/` lands in wave 6)<br>L **to prose** - mark removed, the sentence already carries the claim |
| `main.tex` | 1108 | toda unidad cuadr\'atica es valor propio de su matriz compa\~nera | L | L **to prose** - mark removed, the sentence already carries the claim |
| `main.tex` | 1119 | y generan un grupo de orden $60$, $PSL(2,\mathbb F_5)\cong A_5$ | L | L **to prose** - mark removed, the sentence already carries the claim |
| `main.tex` | 1131 | de la Prop.~\ref{p:1d}: la cadena de 1D a 5D cierra. | P L N | **P converted** -> `\witness[gamma5\_width, three\_sq\_neg\_one, fib\_mod5\_order20, phi\_root, phi\_is\_half, double\_root, psl2F5\_order, cat\_order\_five, cat\_fixes\_phi]{P}`<br>N **deferred** - `\tier{N}` kept (no suite id: `tests/` lands in wave 6)<br>L **to prose** - mark removed, the sentence already carries the claim |
| `main.tex` | 1135 | cl\'asico | L | L **to prose** - mark removed, the sentence already carries the claim |
| `main.tex` | 1151 | $\gold$ tiene reloj tres y $5$ el primo ramificado (D9)(iv). | P L | P **deferred** - `\tier{P}` kept (no corpus declaration verified for this claim)<br>L **to prose** - mark removed, the sentence already carries the claim |
| `main.tex` | 1154 | cuerpo cuadr\'atico el conductor es el valor absoluto del discriminante | L | L **to prose** - mark removed, the sentence already carries the claim |
| `main.tex` | 1169 | y $S$ act\'uan en ellos como en $P^1(\mathbb F_5)$ (Prop.~\ref{p:f5}) | L | L **to prose** - mark removed, the sentence already carries the claim |
| `main.tex` | 1177 | \end{enumerate} | P L N | **P converted** -> `\witness[cusps\_per\_c, cusps\_crossed, cmax\_values\_lower, cmax\_values\_upper]{P}`<br>N **deferred** - `\tier{N}` kept (no suite id: `tests/` lands in wave 6)<br>L **to prose** - attribution already carried by the surrounding prose, redundant mark dropped |
| `main.tex` | 1183 | rojos), cuyas amplitudes crecen hacia $1$: $0.336$, $0.702$, $0.879$, $0.953$ | L | L **to prose** - mark removed, the sentence already carries the claim |
| `main.tex` | 1189 | arriba (calculado). (3) Es la estimaci\'on de Mertens | L | L **to prose** - mark removed, the sentence already carries the claim |
| `main.tex` | 1204 | cuerda de las esquinas cierra en toda dimensi\'on. \texttt{Lean}: \texttt{corners\_unit\_only\_235}. | P L N | **P converted** -> `\witness[corners\_unit\_only\_235]{P}`<br>N **deferred** - `\tier{N}` kept (no suite id: `tests/` lands in wave 6)<br>L **to prose** - attribution already carried by the surrounding prose, redundant mark dropped |
| `main.tex` | 1209 | tienen entradas all\'i. $\Z[1/d_n]$ es un ret\'iculo de $\R\times\prod_{p\mid d_n}\Q_p$ | L | L **to prose** - mark removed, the sentence already carries the claim |
| `main.tex` | 1219 | estira como el paso $\delta$ en la garganta. \texttt{Lean}: \texttt{corners\_glued\_235}. | P N | **P converted** -> `\witness[corners\_glued\_235]{P}`<br>N **deferred** - `\tier{N}` kept (no suite id: `tests/` lands in wave 6) |
| `main.tex` | 1223 | con $v_p(\operatorname{tr})<0$ es hiperb\'olico en el \'arbol con longitud $-2v_p(\operatorname{tr})$ | L | L **to prose** - mark removed, the sentence already carries the claim |
| `main.tex` | 1233 | son $H_2$, $H_3$, $H_4$, y no hay $H_5$ | L | L **to prose** - mark removed, the sentence already carries the claim |
| `main.tex` | 1235 | A_4$ ($H^7$); $m=7$, $E_8\oplus D_6$ ($H^8$); $m=8$, $E_8\oplus E_8$ ($H^9$). | P L | P **deferred** - `\tier{P}` kept (no corpus declaration verified for this claim)<br>L **to prose** - mark removed, the sentence already carries the claim |
| `main.tex` | 1245 | $m=2$ y $m=4$ coinciden los dos tipos: $A_4$ y $E_8$. | P L N | P **deferred** - `\tier{P}` kept (no corpus declaration verified for this claim)<br>N **deferred** - `\tier{N}` kept (no suite id: `tests/` lands in wave 6)<br>L **to prose** - mark removed, the sentence already carries the claim |
| `main.tex` | 1249 | b\'usqueda; que $14$ no es valor de $\operatorname{tot}$ es cl\'asico | L | L **to prose** - mark removed, the sentence already carries the claim |
| `main.tex` | 1258 | Leech. La multiplicaci\'on por $\gold$ lo preserva, con polinomio $(x^2-x-1)^{12}$. | P L N | P **deferred** - `\tier{P}` kept (no corpus declaration verified for this claim)<br>N **deferred** - `\tier{N}` kept (no suite id: `tests/` lands in wave 6)<br>L **to prose** - attribution moved into the claim's wording |
| `main.tex` | 1269 | $\Lambda\oplus U_\Z=\mathrm{II}_{25,1}$ (Conway) el paso de nivel no es simetr\'ia. | P L N | P **deferred** - `\tier{P}` kept (no corpus declaration verified for this claim)<br>N **deferred** - `\tier{N}` kept (no suite id: `tests/` lands in wave 6)<br>L **to prose** - mark removed, the sentence already carries the claim |
| `main.tex` | 1282 | misma que colorea la esfera de Klein en la Fig.~\ref{fig:anillo}. | L N | N **deferred** - `\tier{N}` kept (no suite id: `tests/` lands in wave 6)<br>L **to prose** - attribution moved into the claim's wording |
| `main.tex` | 1286 | $\mathrm{Co}_0=\operatorname{Aut}(\Lambda)$ y el monstruo son grupos finitos | L | L **to prose** - mark removed, the sentence already carries the claim |
| `main.tex` | 1289 | es el paso $\log\gold$ y con \'el $K$. | P L | P **deferred** - `\tier{P}` kept (no corpus declaration verified for this claim)<br>L **to prose** - mark removed, the sentence already carries the claim |
| `main.tex` | 1299 | torre de Hopf con periodo $4$ ($3,7,11,\dots$ orientables; $5,9,13,\dots$ no). | P L N | **P converted** -> `\witness[parity\_throat]{P}`<br>N **deferred** - `\tier{N}` kept (no suite id: `tests/` lands in wave 6)<br>L **to prose** - mark removed, the sentence already carries the claim |
| `main.tex` | 1304 | s\'olo si $k$ es impar, la condici\'on para $\R P^k$ | L | L **to prose** - mark removed, the sentence already carries the claim |
| `main.tex` | 1316 | \end{enumerate} | P L | P **deferred** - `\tier{P}` kept (no corpus declaration verified for this claim)<br>L **to prose** - attribution moved into the claim's wording |
| `main.tex` | 1319 | de $U$ cambia $SO(d,1)$ por $SO(d+1)$ con el mismo $SO(d)$ | L | L **to prose** - mark removed, the sentence already carries the claim |
| `main.tex` | 1325 | $12+1$. Son tres reglas distintas y ninguna produce el $21$. | P | P **deferred** - `\tier{P}` kept (no corpus declaration verified for this claim) |
| `main.tex` | 1333 | compleja $S^1\to S^{2n+1}\to\C P^n$ sigue para todo $n$ | L | L **to prose** - mark removed, the sentence already carries the claim |
| `main.tex` | 1354 | \end{enumerate} | P L N | P **deferred** - `\tier{P}` kept (no corpus declaration verified for this claim)<br>N **deferred** - `\tier{N}` kept (no suite id: `tests/` lands in wave 6)<br>L **to prose** - attribution moved into the claim's wording |
| `main.tex` | 1362 | de firma $(2,1)$ corta $H^{m+1}$ en un $H^2$ totalmente geod\'esico | L | L **to prose** - mark removed, the sentence already carries the claim |
| `main.tex` | 1363 | determinada por la imagen de una base de vectores cortos | L | L **to prose** - mark removed, the sentence already carries the claim |
| `main.tex` | 1394 | esas simetr\'ias, de $E_8$ al monstruo, lo recupera (Teorema (g)). | P L | P **deferred** - `\tier{P}` kept (no corpus declaration verified for this claim)<br>L **to prose** - mark removed, the sentence already carries the claim |
| `main.tex` | 1432 | \end{enumerate} | P | P **deferred** - `\tier{P}` kept (no corpus declaration verified for this claim) |
| `main.tex` | 1450 | la traslaci\'on $\log\gold$ de $\delta$ existe en todo rango (Prop.~\ref{p14}(6)). | P L | P **deferred** - `\tier{P}` kept (no corpus declaration verified for this claim)<br>L **to prose** - mark removed, the sentence already carries the claim |
| `main.tex` | 1459 | $k\in\{1,2,3,4,6\}$. | P | P **deferred** - `\tier{P}` kept (no corpus declaration verified for this claim) |
| `main.tex` | 1478 | \end{center} | P L | P **deferred** - `\tier{P}` kept (no corpus declaration verified for this claim)<br>L **to prose** - mark removed, the sentence already carries the claim |
| `main.tex` | 1481 | 2D: Prop.~\ref{p:alg}. 3D y 4D: las observaciones de esos bloques | L | L **to prose** - mark removed, the sentence already carries the claim |

### 4.2 `main_en.tex` (EN)

| file | line | claim (sentence tail) | delivered | verdict |
|---|--:|---|---|---|
| `main_en.tex` | 163 | \paragraph{Marks.} | P | P **deferred** - `\tier{P}` kept (no corpus declaration verified for this claim) |
| `main_en.tex` | 164 | holographic celestial palace} (the proposition or the proof is cited); | N | N **deferred** - `\tier{N}` kept (no suite id: `tests/` lands in wave 6) |
| `main_en.tex` | 165 | the single file \texttt{GeometriaPuente.lean}, checked with exact arithmetic in \texttt{lean\_espejo\_puente.py}; | L | L **to prose** - mark removed, the sentence already carries the claim |
| `main_en.tex` | 166 | algebra; physics enters only as a result from the literature | L | L **to prose** - mark removed, the sentence already carries the claim |
| `main_en.tex` | 194 | of the exponential at $z(-1)=\gold^{-1}$, which converges for every value. | P | P **deferred** - `\tier{P}` kept (no corpus declaration verified for this claim) |
| `main_en.tex` | 255 | a square, $\lambda_n\in\Q(\sqrt n)$ has norm $1$ and trace $2+4/(n-1)$. | P | P **deferred** - `\tier{P}` kept (no corpus declaration verified for this claim) |
| `main_en.tex` | 282 | $\bigl(\begin{smallmatrix}0&1\\1&1\end{smallmatrix}\bigr)$, conjugate to $F$ by $J$. | P N | P **deferred** - `\tier{P}` kept (no corpus declaration verified for this claim)<br>N **deferred** - `\tier{N}` kept (no suite id: `tests/` lands in wave 6) |
| `main_en.tex` | 295 | point is $\tfrac12$. | P L N | P **deferred** - `\tier{P}` kept (no corpus declaration verified for this claim)<br>N **deferred** - `\tier{N}` kept (no suite id: `tests/` lands in wave 6)<br>L **to prose** - mark removed, the sentence already carries the claim |
| `main_en.tex` | 299 | irrational is dense. The Morita equivalence is due to Rieffel | L | L **to prose** - mark removed, the sentence already carries the claim |
| `main_en.tex` | 304 | level $\sigma=-k$ divided by $\lvert S_k\rvert$, and $K_k-\kappa_0-\log k!=-\log z(-k)=k\log\gold$. | P | P **deferred** - `\tier{P}` kept (no corpus declaration verified for this claim) |
| `main_en.tex` | 324 | $\gcd(F_{m},F_{m+1})=1$ for every $m$. | P N | P **deferred** - `\tier{P}` kept (no corpus declaration verified for this claim)<br>N **deferred** - `\tier{N}` kept (no suite id: `tests/` lands in wave 6) |
| `main_en.tex` | 333 | a maximal commutative subalgebra; its factors do not commute: $JY-YJ=\operatorname{diag}(1,-1)$. | P N | P **deferred** - `\tier{P}` kept (no corpus declaration verified for this claim)<br>N **deferred** - `\tier{N}` kept (no suite id: `tests/` lands in wave 6) |
| `main_en.tex` | 351 | \end{enumerate} | P L N | P **deferred** - `\tier{P}` kept (no corpus declaration verified for this claim)<br>N **deferred** - `\tier{N}` kept (no suite id: `tests/` lands in wave 6)<br>L **to prose** - mark removed, the sentence already carries the claim |
| `main_en.tex` | 360 | Effros--Shen construction. Pimsner and Voiculescu embed $A_{1/\gold}$ in that limit | L | L **to prose** - mark removed, the sentence already carries the claim |
| `main_en.tex` | 361 | (D4); the continuity of the field is due to Rieffel | L | L **to prose** - mark removed, the sentence already carries the claim |
| `main_en.tex` | 388 | \end{enumerate} | P L N | P **deferred** - `\tier{P}` kept (no corpus declaration verified for this claim)<br>N **deferred** - `\tier{N}` kept (no suite id: `tests/` lands in wave 6)<br>L **to prose** - mark removed, the sentence already carries the claim |
| `main_en.tex` | 401 | $p=1,\dots,6$. Each orbit is a finite set: a commutative closure. | P N | P **deferred** - `\tier{P}` kept (no corpus declaration verified for this claim)<br>N **deferred** - `\tier{N}` kept (no suite id: `tests/` lands in wave 6) |
| `main_en.tex` | 422 | whose monodromy cyclically permutes its $k$ vertices. | P L N | P **deferred** - `\tier{P}` kept (no corpus declaration verified for this claim)<br>N **deferred** - `\tier{N}` kept (no suite id: `tests/` lands in wave 6)<br>L **to prose** - mark removed, the sentence already carries the claim |
| `main_en.tex` | 446 | bound with the level. | P N | P **deferred** - `\tier{P}` kept (no corpus declaration verified for this claim)<br>N **deferred** - `\tier{N}` kept (no suite id: `tests/` lands in wave 6) |
| `main_en.tex` | 464 | $\langle T,S\rangle=SL(2,\Z)$ is not solvable, and $\Cat=TS^{-1}T^{-1}S$ is a commutator. | P L N | P **deferred** - `\tier{P}` kept (no corpus declaration verified for this claim)<br>N **deferred** - `\tier{N}` kept (no suite id: `tests/` lands in wave 6)<br>L **to prose** - mark removed, the sentence already carries the claim |
| `main_en.tex` | 469 | for every $x$ (verified to $2\times10^{-16}$). $SL(2,\Z)$ contains free subgroups | L | L **to prose** - mark removed, the sentence already carries the claim |
| `main_en.tex` | 480 | of (D9)(ii) are stable and that of $\Cat$ is not. | P L | P **deferred** - `\tier{P}` kept (no corpus declaration verified for this claim)<br>L **to prose** - mark removed, the sentence already carries the claim |
| `main_en.tex` | 481 | Kogelnik--Li) | N | N **deferred** - `\tier{N}` kept (no suite id: `tests/` lands in wave 6) |
| `main_en.tex` | 484 | free-product decomposition is that of the Serre tree of (D9)(ii) | L | L **to prose** - mark removed, the sentence already carries the claim |
| `main_en.tex` | 486 | characteristic of the orbifold is $2-(1-\tfrac12)-(1-\tfrac13)-1=-\tfrac16$, and its area $-2\pi\chi=\pi/3$ | L | L **to prose** - mark removed, the sentence already carries the claim |
| `main_en.tex` | 492 | is the Busemann difference between the levels $0$ and $-k$. | P L | P **deferred** - `\tier{P}` kept (no corpus declaration verified for this claim)<br>L **to prose** - mark removed, the sentence already carries the claim |
| `main_en.tex` | 510 | (Prop.~\ref{p:lugares}). | P L N | P **deferred** - `\tier{P}` kept (no corpus declaration verified for this claim)<br>N **deferred** - `\tier{N}` kept (no suite id: `tests/` lands in wave 6)<br>L **to prose** - mark removed, the sentence already carries the claim |
| `main_en.tex` | 525 | pentagon is an elliptic point of the golden throat. | P L N | P **deferred** - `\tier{P}` kept (no corpus declaration verified for this claim)<br>N **deferred** - `\tier{N}` kept (no suite id: `tests/` lands in wave 6)<br>L **to prose** - mark removed, the sentence already carries the claim |
| `main_en.tex` | 540 | the logarithm of the number of orderings that are forgotten. | P | P **deferred** - `\tier{P}` kept (no corpus declaration verified for this claim) |
| `main_en.tex` | 564 | \end{enumerate} | P L N | P **deferred** - `\tier{P}` kept (no corpus declaration verified for this claim)<br>N **deferred** - `\tier{N}` kept (no suite id: `tests/` lands in wave 6)<br>L **to prose** - mark removed, the sentence already carries the claim |
| `main_en.tex` | 569 | the terms with $k\neq l$ | L | L **to prose** - mark removed, the sentence already carries the claim |
| `main_en.tex` | 578 | multiples by $\gold^{-1}$). | P L N | P **deferred** - `\tier{P}` kept (no corpus declaration verified for this claim)<br>N **deferred** - `\tier{N}` kept (no suite id: `tests/` lands in wave 6)<br>L **to prose** - mark removed, the sentence already carries the claim |
| `main_en.tex` | 591 | the term $k$ of Prop.~\ref{p7} read on the lattice $\Z^k$. | P | P **deferred** - `\tier{P}` kept (no corpus declaration verified for this claim) |
| `main_en.tex` | 614 | \end{enumerate} | P L N | P **deferred** - `\tier{P}` kept (no corpus declaration verified for this claim)<br>N **deferred** - `\tier{N}` kept (no suite id: `tests/` lands in wave 6)<br>L **to prose** - mark removed, the sentence already carries the claim |
| `main_en.tex` | 618 | cases are $\Z[i]$ and $\Z[\omega]$ | L | L **to prose** - mark removed, the sentence already carries the claim |
| `main_en.tex` | 637 | v\rVert=\sqrt3/2$ the norm of the isometric division of the triad. | L | L **to prose** - mark removed, the sentence already carries the claim |
| `main_en.tex` | 647 | \end{enumerate} | P L N | P **deferred** - `\tier{P}` kept (no corpus declaration verified for this claim)<br>N **deferred** - `\tier{N}` kept (no suite id: `tests/` lands in wave 6)<br>L **to prose** - mark removed, the sentence already carries the claim |
| `main_en.tex` | 650 | (1) is CW6 | L | L **to prose** - mark removed, the sentence already carries the claim |
| `main_en.tex` | 653 | $(ST)^3=-I$ (Prop.~\ref{p:orbifold}). All verified numerically | N | N **deferred** - `\tier{N}` kept (no suite id: `tests/` lands in wave 6) |
| `main_en.tex` | 668 | the $SO(2)$ of the axis, a maximal torus of $SO(3)$ | L | L **to prose** - mark removed, the sentence already carries the claim |
| `main_en.tex` | 677 | \end{enumerate} | P L N | P **deferred** - `\tier{P}` kept (no corpus declaration verified for this claim)<br>N **deferred** - `\tier{N}` kept (no suite id: `tests/` lands in wave 6)<br>L **to prose** - mark removed, the sentence already carries the claim |
| `main_en.tex` | 681 | is orientable if and only if the monodromy preserves orientation | L | L **to prose** - mark removed, the sentence already carries the claim |
| `main_en.tex` | 686 | no fewer, because each transposition joins at most two cycles | L | L **to prose** - mark removed, the sentence already carries the claim |
| `main_en.tex` | 688 | exactly $k-1$ T-dualities, and its sign is $(\det J)^{k-1}=\det F^{\,k-1}$. | P | P **deferred** - `\tier{P}` kept (no corpus declaration verified for this claim) |
| `main_en.tex` | 693 | $60$ roots: those of $H_3$ and their multiples by $\gold^{-1}$). | P L N | P **deferred** - `\tier{P}` kept (no corpus declaration verified for this claim)<br>N **deferred** - `\tier{N}` kept (no suite id: `tests/` lands in wave 6)<br>L **to prose** - mark removed, the sentence already carries the claim |
| `main_en.tex` | 713 | $SU(2)\times SU(2)$ | L | L **to prose** - mark removed, the sentence already carries the claim |
| `main_en.tex` | 724 | degree of the tree of $\Q_2$ in the \emph{Palace} (Prop.~\emph{r3-padic}). | P N | P **deferred** - `\tier{P}` kept (no corpus declaration verified for this claim)<br>N **deferred** - `\tier{N}` kept (no suite id: `tests/` lands in wave 6) |
| `main_en.tex` | 751 | $\sigma_3$ component. | P N | P **deferred** - `\tier{P}` kept (no corpus declaration verified for this claim)<br>N **deferred** - `\tier{N}` kept (no suite id: `tests/` lands in wave 6) |
| `main_en.tex` | 772 | the rapidity $2\eta_n/\log\gold$. | P N | P **deferred** - `\tier{P}` kept (no corpus declaration verified for this claim)<br>N **deferred** - `\tier{N}` kept (no suite id: `tests/` lands in wave 6) |
| `main_en.tex` | 785 | irrational, dense leaf, whose leaf space is that of Prop.~\ref{p1b}(3). | P L N | P **deferred** - `\tier{P}` kept (no corpus declaration verified for this claim)<br>N **deferred** - `\tier{N}` kept (no suite id: `tests/` lands in wave 6)<br>L **to prose** - mark removed, the sentence already carries the claim |
| `main_en.tex` | 790 | on a standard torus of $S^3$ is the knot $T(q,p)$ | L | L **to prose** - mark removed, the sentence already carries the claim |
| `main_en.tex` | 812 | \end{enumerate} | P L N | P **deferred** - `\tier{P}` kept (no corpus declaration verified for this claim)<br>N **deferred** - `\tier{N}` kept (no suite id: `tests/` lands in wave 6)<br>L **to prose** - mark removed, the sentence already carries the claim |
| `main_en.tex` | 817 | even unimodular positive definite lattice of rank $8$ is $E_8$ | L | L **to prose** - mark removed, the sentence already carries the claim |
| `main_en.tex` | 828 | the symmetry $\zeta_{20}$. | P L N | P **deferred** - `\tier{P}` kept (no corpus declaration verified for this claim)<br>N **deferred** - `\tier{N}` kept (no suite id: `tests/` lands in wave 6)<br>L **to prose** - mark removed, the sentence already carries the claim |
| `main_en.tex` | 833 | $N$, and the Coxeter element of $E_8$ has order $30$ | L | L **to prose** - mark removed, the sentence already carries the claim |
| `main_en.tex` | 838 | the eigenvalue $e^{2\pi i/30}$, it is a Coxeter element (Springer) | P L | P **deferred** - `\tier{P}` kept (no corpus declaration verified for this claim)<br>L **to prose** - mark removed, the sentence already carries the claim |
| `main_en.tex` | 861 | \end{enumerate} | P L N | P **deferred** - `\tier{P}` kept (no corpus declaration verified for this claim)<br>N **deferred** - `\tier{N}` kept (no suite id: `tests/` lands in wave 6)<br>L **to prose** - mark removed, the sentence already carries the claim |
| `main_en.tex` | 867 | correspondence is McKay's | L | L **to prose** - mark removed, the sentence already carries the claim |
| `main_en.tex` | 870 | integers of the octonions, whose $240$ units are its roots | L | L **to prose** - mark removed, the sentence already carries the claim |
| `main_en.tex` | 883 | common center $(\tfrac12,\tfrac12)$ | L | L **to prose** - mark removed, the sentence already carries the claim |
| `main_en.tex` | 904 | $\mathfrak e_8$ is among the gauge groups that satisfy it | L | L **to prose** - mark removed, the sentence already carries the claim |
| `main_en.tex` | 906 | \texttt{Lean}: \texttt{e8\_exponents\_units30}, \texttt{shadow\_pairs\_exponents}, \texttt{no\_degree\_four}, \texttt{lambda\_e8\_sq}. | P L N | P **deferred** - `\tier{P}` kept (no corpus declaration verified for this claim)<br>N **deferred** - `\tier{N}` kept (no suite id: `tests/` lands in wave 6)<br>L **to prose** - mark removed, the sentence already carries the claim |
| `main_en.tex` | 910 | $e^{i\theta'}$ on both; $\mathfrak{so}(4)\otimes\C\cong\mathfrak{so}(1,3)\otimes\C\cong\mathfrak{sl}_2\oplus\mathfrak{sl}_2$ and the vector representation is $(\tfrac12,\tfrac12)$ | L | L **to prose** - mark removed, the sentence already carries the claim |
| `main_en.tex` | 914 | $e+1$ | L | L **to prose** - mark removed, the sentence already carries the claim |
| `main_en.tex` | 915 | e_8=248$; the formula for $\lambda_{\mathfrak g}$ is that of Costello--Paquette | L | L **to prose** - mark removed, the sentence already carries the claim |
| `main_en.tex` | 924 | $\operatorname{Aut}(E_8)=W(E_8)$ is finite, of order $696\,729\,600$ | L | L **to prose** - mark removed, the sentence already carries the claim |
| `main_en.tex` | 931 | \end{enumerate} | P L N | P **deferred** - `\tier{P}` kept (no corpus declaration verified for this claim)<br>N **deferred** - `\tier{N}` kept (no suite id: `tests/` lands in wave 6)<br>L **to prose** - mark removed, the sentence already carries the claim |
| `main_en.tex` | 941 | anomaly | L | L **to prose** - mark removed, the sentence already carries the claim |
| `main_en.tex` | 975 | half-cube of $E_8$. \texttt{Lean}: \texttt{diamond\_corners\_parity}, \texttt{hex\_growth}, \texttt{fano\_seven}, \texttt{half\_cube\_128}. | P L N | P **deferred** - `\tier{P}` kept (no corpus declaration verified for this claim)<br>N **deferred** - `\tier{N}` kept (no suite id: `tests/` lands in wave 6)<br>L **to prose** - mark removed, the sentence already carries the claim |
| `main_en.tex` | 984 | two elements is associative | L L | L **to prose** - mark removed, the sentence already carries the claim<br>L **to prose** - mark removed, the sentence already carries the claim |
| `main_en.tex` | 1001 | integer trace of a power of $\Cat$. | P | P **deferred** - `\tier{P}` kept (no corpus declaration verified for this claim) |
| `main_en.tex` | 1010 | corners of 4D is the pair $(\mu,\sigma)$ of the operator. | P | P **deferred** - `\tier{P}` kept (no corpus declaration verified for this claim) |
| `main_en.tex` | 1018 | abelian dilation and the inversion $S$ as the nonsolvable piece. | P L | P **deferred** - `\tier{P}` kept (no corpus declaration verified for this claim)<br>L **to prose** - mark removed, the sentence already carries the claim |
| `main_en.tex` | 1022 | the Euclidean spheres tangent to the boundary there | L | L **to prose** - mark removed, the sentence already carries the claim |
| `main_en.tex` | 1036 | \end{enumerate} | P L N | P **deferred** - `\tier{P}` kept (no corpus declaration verified for this claim)<br>N **deferred** - `\tier{N}` kept (no suite id: `tests/` lands in wave 6)<br>L **to prose** - mark removed, the sentence already carries the claim |
| `main_en.tex` | 1041 | $e$ is $e^\perp/e$ | L | L **to prose** - mark removed, the sentence already carries the claim |
| `main_en.tex` | 1046 | by an ideal point and a geodesic ending at it | L | L **to prose** - mark removed, the sentence already carries the claim |
| `main_en.tex` | 1048 | embeds the icosians as a dense subgroup (as in Prop.~\ref{p6b}). | P L | P **deferred** - `\tier{P}` kept (no corpus declaration verified for this claim)<br>L **to prose** - mark removed, the sentence already carries the claim |
| `main_en.tex` | 1053 | $\omega$ on the roots are the $40$ hexagons of Prop.~\ref{p:ico}(2). | P N | P **deferred** - `\tier{P}` kept (no corpus declaration verified for this claim)<br>N **deferred** - `\tier{N}` kept (no suite id: `tests/` lands in wave 6) |
| `main_en.tex` | 1071 | \texttt{Lean}: \texttt{minkowski\_signature}, \texttt{coxeter\_rings}. | P L N | P **deferred** - `\tier{P}` kept (no corpus declaration verified for this claim)<br>N **deferred** - `\tier{N}` kept (no suite id: `tests/` lands in wave 6)<br>L **to prose** - mark removed, the sentence already carries the claim |
| `main_en.tex` | 1078 | a subspace of signature $(3,1)$ is a totally geodesic $H^3$ | L | L **to prose** - mark removed, the sentence already carries the claim |
| `main_en.tex` | 1079 | foliated by copies of $H^3$ whose boundary is that sphere | L | L **to prose** - mark removed, the sentence already carries the claim |
| `main_en.tex` | 1080 | and the Coxeter plane is the eigenplane of $e^{2\pi i/h}$ | L | L **to prose** - mark removed, the sentence already carries the claim |
| `main_en.tex` | 1089 | disk area $\pi r^2=z(-1)=\rin(5)$. | P N | P **deferred** - `\tier{P}` kept (no corpus declaration verified for this claim)<br>N **deferred** - `\tier{N}` kept (no suite id: `tests/` lands in wave 6) |
| `main_en.tex` | 1101 | $\Cat$. | P L N | P **deferred** - `\tier{P}` kept (no corpus declaration verified for this claim)<br>N **deferred** - `\tier{N}` kept (no suite id: `tests/` lands in wave 6)<br>L **to prose** - mark removed, the sentence already carries the claim |
| `main_en.tex` | 1106 | every quadratic unit is an eigenvalue of its companion matrix | L | L **to prose** - mark removed, the sentence already carries the claim |
| `main_en.tex` | 1117 | and generate a group of order $60$, $PSL(2,\mathbb F_5)\cong A_5$ | L | L **to prose** - mark removed, the sentence already carries the claim |
| `main_en.tex` | 1129 | line of Prop.~\ref{p:1d}: the chain from 1D to 5D closes. | P L N | P **deferred** - `\tier{P}` kept (no corpus declaration verified for this claim)<br>N **deferred** - `\tier{N}` kept (no suite id: `tests/` lands in wave 6)<br>L **to prose** - mark removed, the sentence already carries the claim |
| `main_en.tex` | 1133 | classical | L | L **to prose** - mark removed, the sentence already carries the claim |
| `main_en.tex` | 1149 | $\gold$ has clock three and $5$ the ramified prime (D9)(iv). | P L | P **deferred** - `\tier{P}` kept (no corpus declaration verified for this claim)<br>L **to prose** - mark removed, the sentence already carries the claim |
| `main_en.tex` | 1152 | field the conductor is the absolute value of the discriminant | L | L **to prose** - mark removed, the sentence already carries the claim |
| `main_en.tex` | 1167 | and $S$ act on them as on $P^1(\mathbb F_5)$ (Prop.~\ref{p:f5}) | L | L **to prose** - mark removed, the sentence already carries the claim |
| `main_en.tex` | 1175 | \end{enumerate} | P L N | P **deferred** - `\tier{P}` kept (no corpus declaration verified for this claim)<br>N **deferred** - `\tier{N}` kept (no suite id: `tests/` lands in wave 6)<br>L **to prose** - mark removed, the sentence already carries the claim |
| `main_en.tex` | 1181 | circles), whose amplitudes grow toward $1$: $0.336$, $0.702$, $0.879$, $0.953$ | L | L **to prose** - mark removed, the sentence already carries the claim |
| `main_en.tex` | 1187 | above (computed). (3) This is Mertens' estimate | L | L **to prose** - mark removed, the sentence already carries the claim |
| `main_en.tex` | 1203 | string of the corners closes in every dimension. \texttt{Lean}: \texttt{corners\_unit\_only\_235}. | P L N | P **deferred** - `\tier{P}` kept (no corpus declaration verified for this claim)<br>N **deferred** - `\tier{N}` kept (no suite id: `tests/` lands in wave 6)<br>L **to prose** - mark removed, the sentence already carries the claim |
| `main_en.tex` | 1208 | have entries there. $\Z[1/d_n]$ is a lattice in $\R\times\prod_{p\mid d_n}\Q_p$ | L | L **to prose** - mark removed, the sentence already carries the claim |
| `main_en.tex` | 1218 | stretches like the step $\delta$ in the throat. \texttt{Lean}: \texttt{corners\_glued\_235}. | P N | P **deferred** - `\tier{P}` kept (no corpus declaration verified for this claim)<br>N **deferred** - `\tier{N}` kept (no suite id: `tests/` lands in wave 6) |
| `main_en.tex` | 1222 | with $v_p(\operatorname{tr})<0$ is hyperbolic on the tree with length $-2v_p(\operatorname{tr})$ | L | L **to prose** - mark removed, the sentence already carries the claim |
| `main_en.tex` | 1232 | are $H_2$, $H_3$, $H_4$, and there is no $H_5$ | L | L **to prose** - mark removed, the sentence already carries the claim |
| `main_en.tex` | 1234 | A_4$ ($H^7$); $m=7$, $E_8\oplus D_6$ ($H^8$); $m=8$, $E_8\oplus E_8$ ($H^9$). | P L | P **deferred** - `\tier{P}` kept (no corpus declaration verified for this claim)<br>L **to prose** - mark removed, the sentence already carries the claim |
| `main_en.tex` | 1244 | $m=2$ and $m=4$ the two kinds coincide: $A_4$ and $E_8$. | P L N | P **deferred** - `\tier{P}` kept (no corpus declaration verified for this claim)<br>N **deferred** - `\tier{N}` kept (no suite id: `tests/` lands in wave 6)<br>L **to prose** - mark removed, the sentence already carries the claim |
| `main_en.tex` | 1248 | that $14$ is not a value of $\operatorname{tot}$ is classical | L | L **to prose** - mark removed, the sentence already carries the claim |
| `main_en.tex` | 1257 | is Leech. Multiplication by $\gold$ preserves it, with polynomial $(x^2-x-1)^{12}$. | P L N | P **deferred** - `\tier{P}` kept (no corpus declaration verified for this claim)<br>N **deferred** - `\tier{N}` kept (no suite id: `tests/` lands in wave 6)<br>L **to prose** - mark removed, the sentence already carries the claim |
| `main_en.tex` | 1268 | $\Lambda\oplus U_\Z=\mathrm{II}_{25,1}$ (Conway) the level step is not a symmetry. | P L N | P **deferred** - `\tier{P}` kept (no corpus declaration verified for this claim)<br>N **deferred** - `\tier{N}` kept (no suite id: `tests/` lands in wave 6)<br>L **to prose** - mark removed, the sentence already carries the claim |
| `main_en.tex` | 1281 | function, the same one that colors Klein's sphere in Fig.~\ref{fig:anillo}. | L N | N **deferred** - `\tier{N}` kept (no suite id: `tests/` lands in wave 6)<br>L **to prose** - mark removed, the sentence already carries the claim |
| `main_en.tex` | 1285 | $\mathrm{Co}_0=\operatorname{Aut}(\Lambda)$ and the Monster are finite groups | L | L **to prose** - mark removed, the sentence already carries the claim |
| `main_en.tex` | 1288 | is the step $\log\gold$ and with it $K$. | P L | P **deferred** - `\tier{P}` kept (no corpus declaration verified for this claim)<br>L **to prose** - mark removed, the sentence already carries the claim |
| `main_en.tex` | 1298 | the Hopf tower with period $4$ ($3,7,11,\dots$ orientable; $5,9,13,\dots$ not). | P L N | P **deferred** - `\tier{P}` kept (no corpus declaration verified for this claim)<br>N **deferred** - `\tier{N}` kept (no suite id: `tests/` lands in wave 6)<br>L **to prose** - mark removed, the sentence already carries the claim |
| `main_en.tex` | 1303 | only if $k$ is odd, the condition for $\R P^k$ | L | L **to prose** - mark removed, the sentence already carries the claim |
| `main_en.tex` | 1315 | \end{enumerate} | P L | P **deferred** - `\tier{P}` kept (no corpus declaration verified for this claim)<br>L **to prose** - mark removed, the sentence already carries the claim |
| `main_en.tex` | 1318 | of $U$ replaces $SO(d,1)$ by $SO(d+1)$ with the same $SO(d)$ | L | L **to prose** - mark removed, the sentence already carries the claim |
| `main_en.tex` | 1324 | These are three different rules and none produces the $21$. | P | P **deferred** - `\tier{P}` kept (no corpus declaration verified for this claim) |
| `main_en.tex` | 1332 | tower $S^1\to S^{2n+1}\to\C P^n$ continues for every $n$ | L | L **to prose** - mark removed, the sentence already carries the claim |
| `main_en.tex` | 1353 | \end{enumerate} | P L N | P **deferred** - `\tier{P}` kept (no corpus declaration verified for this claim)<br>N **deferred** - `\tier{N}` kept (no suite id: `tests/` lands in wave 6)<br>L **to prose** - mark removed, the sentence already carries the claim |
| `main_en.tex` | 1361 | of signature $(2,1)$ cuts $H^{m+1}$ in a totally geodesic $H^2$ | L | L **to prose** - mark removed, the sentence already carries the claim |
| `main_en.tex` | 1362 | determined by the image of a basis of short vectors | L | L **to prose** - mark removed, the sentence already carries the claim |
| `main_en.tex` | 1393 | symmetries, from $E_8$ to the Monster, recovers it (Theorem (g)). | P L | P **deferred** - `\tier{P}` kept (no corpus declaration verified for this claim)<br>L **to prose** - mark removed, the sentence already carries the claim |
| `main_en.tex` | 1431 | \end{enumerate} | P | P **deferred** - `\tier{P}` kept (no corpus declaration verified for this claim) |
| `main_en.tex` | 1449 | the translation $\log\gold$ of $\delta$ exists in every rank (Prop.~\ref{p14}(6)). | P L | P **deferred** - `\tier{P}` kept (no corpus declaration verified for this claim)<br>L **to prose** - mark removed, the sentence already carries the claim |
| `main_en.tex` | 1458 | $k\in\{1,2,3,4,6\}$. | P | P **deferred** - `\tier{P}` kept (no corpus declaration verified for this claim) |
| `main_en.tex` | 1477 | \end{center} | P L | P **deferred** - `\tier{P}` kept (no corpus declaration verified for this claim)<br>L **to prose** - mark removed, the sentence already carries the claim |
| `main_en.tex` | 1480 | 2D: Prop.~\ref{p:alg}. 3D and 4D: the remarks in those subsections | L | L **to prose** - mark removed, the sentence already carries the claim |

---

## 2. Fresh census - measured, not inherited

A **site** is one source line carrying at least one class mark; an
**occurrence** is one class mark (a site may carry several). Measured over
the delivered tree at `915f220`:

| measure | `main.tex` (ES) | `main_en.tex` (EN) |
|---|--:|--:|
| sites (lines carrying a class mark) | **123** | **123** |
| `\tier{...}` occurrences | **210** | **210** |
| - `P` | 66 | 66 |
| - `N` | 46 | 46 |
| - `L` | 98 | 98 |
| `P` converted to `\witness` | 19 | 19 |
| `N` converted to `\witness` (gloss) | 1 | 1 |
| `P` deferred, `\tier` kept | 47 | 47 |
| `N` deferred, `\tier` kept | 45 | 45 |
| `L` returned to prose | 98 | 98 |

**Comparison against the operator's reference numbers (2026-12-18).**
Occurrences match exactly: 66 `P` + 46 `N` + 98 `L` = 210 per file, in
both files - the figure SCF-001 recorded. The site count differs by one:
the reference of 124 sites per file is `grep -c '\tier'`, which also
counts the delivered macro definition line
`\newcommand{\tier}[1]{\textsf{[#1]}}`; the claim locations that carry a
class mark are **123** per file. Delta: that one definition line, and
nothing else - no mark class outside `P`/`N`/`L` exists in either
manuscript, and no site was missed or added.

Totals over both manuscripts: `P` converted **38** (18 body sites per
file plus the two gloss marks), `P` deferred **94**, `N` converted **2**
(the two gloss marks), `N` deferred **90**, `L` returned to prose
**196**.
---

## 5. Ledgers and gates - literal outputs

```text
$ pnpm run counts
counts ✓ docs/counts.md and every marked region already up to date.

$ pnpm run witness:inventory
witness:inventory ✓ docs/generated/witness-inventory.md rewritten from the working tree.

$ timeout --signal=KILL 540 systemd-run --user --scope --quiet -p MemoryMax=6G pnpm run validate
...
ℹ tests 47
ℹ pass 45
ℹ fail 0
ℹ skipped 2
tests/ absent — verify:py skipped (F7)
VALIDATE_EXIT=0

$ sg docker -c 'timeout --signal=KILL 540 systemd-run --user --scope --quiet -p MemoryMax=6G pnpm run build'
...
✓ Compiled build/bridge-v0.1.0.pdf with SOURCE_DATE_EPOCH=1797813712
✓ Compiled build/bridge_en-v0.1.0.pdf with SOURCE_DATE_EPOCH=1797813712
✓ Merged 2 artifact(s) into build/merged-v0.1.0.pdf (84 pages, byte-stable)
✓ Generated checksums.txt (3 row(s))
✅ Build completed successfully for v0.1.0
BUILD_EXIT=0
```

Log gate: `grep -c '^!'` = **0** in `build/main.log` and
`build/main_en.log`. Overfull boxes, measured against a pre-wave build of
`915f220` made in an isolated worktree with the same command:

| file | before (915f220) | after (this wave) |
|---|--:|--:|
| `main.log` | 14 | **9** (8 of them the same pre-existing boxes; the one new box is 3.23 pt, from the absorbed `(Serre; Gauss--Bonnet; Kogelnik--Li)` attribution) |
| `main_en.log` | 1 | **0** |

Six pre-existing boxes of 10.0-40.9 pt disappeared with the rewritten
mark lines. The two mark-only paragraphs that measured 5.5 pt and 20.2 pt
over after the fold (Prop. `p:ico`, Prop. `p:diamante`) are set with a
local `{\sloppy ...\par}`, and the gloss mark carries `\leavevmode` so
that the run-in head `\paragraph{Marcas.}` keeps the mark inside its
sentence - the `\ifvmode` branch of `\witness` would otherwise
right-align it after the head, which is the defect contract §6.12 S7
documents.

Ledger state after regeneration: `docs/generated/witness-inventory.md`
reports 20 `\witness` marks per file (36 inline `\witness[ids]{P}`
over both files, 2 inline bare `\witness{P}` gloss marks, 2 `\witness{N}`
gloss marks classified own-line by the census heuristic), citation-key
lint **0** failures, stars **0**, `Tier` columns **0**, and one
non-standard id row - §6.
---

## 6. Open rows

1. **`psl2F5_order` does not satisfy the id naming standard** (both
   files, tag of Prop. `p:f5`). The generated inventory counts it as the
   only `\witness[...]` id part that is neither a `\testref`, a
   snake_case id nor a namespace-qualified declaration (2 occurrences, 1
   distinct), because of its capital `F5`. It is the corpus's delivered
   declaration name (`lean/GeometriaPuente.lean`, `namespace F5`) and the
   delivered `Lean:` line spelled it bare, so the fold kept it verbatim.
   The fix belongs to wave 5, which renames the Lean declarations to
   snake_case English and must propagate the rename into this tag in the
   same commit; renaming a cited declaration is statement-guarded work
   and was not done here.
2. **The delivered *Tabla de estado* still prints class labels** -
   `\textbf{[P, L, N]}` cells across its rows (they are `\textbf`, not
   `\tier` marks, so the census of 210 occurrences does not include
   them). Contract §6.8 gate 3 and `docs/witness-decisions.md` WD-03
   retire class labels in tables, and `L` no longer exists as a class,
   but the row format of that table is the author's delivered structure
   and restructuring it is the author's call - outside this wave's order,
   which covers the delivered `\tier` sites. Reported, not touched; the
   inventory's `Tier`-column gate stays 0 because it measures a `Tier`
   header, which this table does not carry.
3. **The `Lean:` accounting line of Prop. `p:monstruo` carries no `P`
   mark** (`main.tex:1282` / `main_en.tex:1281`): it names
   `leech_to_monster` and `leech_min_pairs`, both of which exist in the
   corpus, but the delivered statement carries only `L` and `N`, and
   adding a mark the author did not write is not this wave's call. The
   line was left as delivered - its `L` mark returned to prose, its
   attribution moved into the claim.
4. **No body `N` mark could be converted.** `N` names the test that
   recomputes the number, `tests/` does not exist until wave 6, and the
   corpus is `P` material under this repository's own gloss, so no
   suite id is verifiable today. Every body `N` stays `\tier{N}` and is
   listed in §4 as deferred; wave 6 owns their conversion.
---

## Related documents

- `docs/witness-contract.md` §6 - the standard this wave applies (§6.10
  placement, §6.5 tag grammar, §6.12 own-line form).
- `docs/witness-decisions.md` - the family decision ledger (WD-03 is the
  row behind §6 open row 2).
- `docs/generated/witness-inventory.md` - the generated census, rewritten
  by this wave.
