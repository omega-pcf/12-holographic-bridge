# The Holographic Bridge K / El puente holográfico K — paquete completo

Este paquete reproduce todo lo que el artículo marca como verificado ([N]) o formalizado (Lean), y todas sus figuras.

## Estructura

- `lean/` — `GeometriaPuente.lean`
- `python/` — el espejo de Lean, los once scripts de verificación, `icos_core.py` y `verificar_todo.py`
- `figuras/` — `figuras_puente.py`, `palacio/reproduce_hcp_v1.py` y `figs/` (las 32 láminas ya generadas)
- `articulo/` — el artículo en español y en inglés (`.tex` y `.pdf`); `articulo/figs` apunta a `../figuras/figs`
- `anexos/` — `salidas/` (la salida de cada script) y el registro de la revisión del párrafo de contraste

Para comprobar: `cd python && python verificar_todo.py`. Para regenerar las figuras: `cd figuras/figs && python ../figuras_puente.py`. Para compilar: `cd articulo && pdflatex geometria_del_puente.tex` (tres veces).

## Qué hay

| Archivo | Qué hace |
|---|---|
| `GeometriaPuente.lean` | Un solo archivo de Lean 4 *core* (sin Mathlib, sin `sorry`). Tiene 54 teoremas decidibles sobre ℕ, ℤ, ℤ[φ], ℤ[√5] y 𝔽₅. La Parte II hace exactas en ℤ[√5] la moda de Poisson y la altura del anillo. Para la altura usa las cotas citadas 3.14159 < π < 3.14160. Se comprueba con `lean GeometriaPuente.lean`. |
| `lean_espejo_puente.py` | Espejo en Python de cada teorema del archivo Lean, con aritmética entera exacta. |
| `verificacion_puente.py` | 1D–3D: palabras de los anillos, Cassini, defecto, álgebra del paso, log k! (Monte Carlo), bolas y k*, orientabilidad, Busemann, inversión S, toro de Hopf, 6√3, esquinas en n = 5. |
| `cierre_puente.py` | Órbitas periódicas (rango 1 y E₈), tasa φ^(−2s), garganta de la recta (Gram, firma), densidad y covolumen. |
| `e8_icosianos.py`, `hilo_dimensiones.py`, `puente_ciclotomico.py`, `icosaedro_e8_monstruo.py`, `diamante_e8.py`, `rho_k_e8.py`, `anillo_densifica.py`, `leech_y_gargantas.py` | El resto de las verificaciones numéricas; ver la tabla de abajo. `leech_y_gargantas.py` necesita `fpylll`. |
| `icos_core.py` | Núcleo común: ℚ(√5), cuaterniones y la base entera de los icosianos (necesita `sympy`). |
| `verificar_todo.py` | Corre todos los scripts y escribe sus salidas en `salidas/` (copiadas en `anexos/salidas/`). |
| `figuras_puente.py` | Todas las láminas, una función por figura. Desde `figs/`: `python ../figuras_puente.py`. Las láminas tomadas de *Palacio celeste* se generan con `palacio/reproduce_hcp_v1.py` (o con la ruta de la variable `PALACIO_REPRODUCE`). |
| `figs/` | Las figuras de las dos versiones del artículo, ya generadas. |
| `geometria_del_puente.tex/.pdf`, `geometry_of_the_bridge.tex/.pdf` | El artículo en español y en inglés, con las demostraciones completas. |

Dependencias de Python: numpy, sympy, matplotlib, pycairo, Pillow; `fpylll` solo para Leech.

## Qué demuestra cada parte

Las demostraciones están en el artículo. Lean formaliza los enunciados que son cuentas decidibles. Los scripts comprueban numéricamente lo marcado [N]. Lo marcado [L] es un resultado de la literatura citada.

Las geometrías (gargantas, horosferas, foliaciones, fibrados) están demostradas en el texto y no se formalizan en Lean, porque requieren ℝ y Mathlib.

Los números de enunciado son los de la versión en español.

| Enunciado | Título | Marcas | Lean | Python |
|---|---|---|---|---|
| Def. 1 (`def:cuerda`) | Cuerda de rango $m$ | — | — | — |
| Def. 2 (`def:cierre`) | Cierre y límite | — | — | — |
| Def. 3 (`def:garganta`) | Garganta dorada | — | — | — |
| Def. 4 (`def:K`) | $K$ | — | — | — |
| Def. 5 (`def:esquinas`) | Esferas en las esquinas | — | — | — |
| Lema 1 (`lem:esquinas`) | Las esquinas en dimensión $n$ | [P] | — | — |
| Prop. 1 (`p:1d`) | La cuerda de rango $1$ | [N] [P] | `conj_phi`, `norm_phi`, `phi_sq`, `phi_unit`, `sqrt5_sq` | `cierre_puente.py`, `hilo_dimensiones.py` |
| Prop. 2 (`p:lugares`) | El primer puente: dos lugares o uno | [L] [N] [P] | `conj_phi` | `cierre_puente.py` |
| Lema 2 (`lem:nivel`) | Nivel y término | [P] | — | — |
| Lema 3 (`lem:cassini`) |  | [N] [P] | — | `verificacion_puente.py` |
| Prop. 3 (`p:alg`) | El álgebra del paso | [N] [P] | — | `verificacion_puente.py` |
| Prop. 4 (`p1`) | Los anillos son cierres | [L] [N] [P] | — | `verificacion_puente.py` |
| Prop. 5 (`p1b`) | Los anillos son un solo cierre movido por el paso | [L] [N] [P] | — | `cierre_puente.py` |
| Prop. 6 (`p1c`) | Los cierres del paso: órbitas periódicas | [N] [P] | — | `cierre_puente.py` |
| Prop. 7 (`p7`) | $\log k!$: el volumen de lo que se olvida | [L] [N] [P] | — | `verificacion_puente.py` |
| Prop. 8 (`p9v`) | Los términos son volúmenes de bolas | [N] [P] | `floor_phi_pow_formula`, `poisson_mode_bracket`, `poisson_mode_values` | `verificacion_puente.py` |
| Prop. 9 (`p5a`) | El semiplano | [L] [N] [P] | — | `verificacion_puente.py`, `puente_ciclotomico.py` |
| Prop. 10 (`p:orbifold`) | La cúspide como orbifold: los dos bits de 2D | [L] [N] [P] | — | `puente_ciclotomico.py` |
| Prop. 11 (`p6`) | $K$ como gradiente: la función de Busemann | [L] [P] | — | `verificacion_puente.py` |
| Prop. 12 (`p6b`) | La garganta dorada de la recta es la cúspide de Palacio | [L] [N] [P] | — | `cierre_puente.py`, `puente_ciclotomico.py` |
| Prop. 13 (`p:elipticos`) | El pentágono es el tercer punto elíptico | [L] [N] [P] | — | `puente_ciclotomico.py` |
| Cor. 1 (`cor:K`) | $K$ mide el camino de la cuerda | [P] | — | — |
| Prop. 14 (`p:rho`) | La ecuación es una matriz de densidad y $K$ es su operador | [L] [N] [P] | `poisson_mode_bracket`, `poisson_mode_values` | `rho_k_e8.py` |
| Prop. 15 (`p:2d`) | La cuerda de rango $2$: $H_2\to A_4$ | [L] [N] [P] | — | `hilo_dimensiones.py` |
| Lema 4 (`lem:plano`) | El plano del término $k$ | [P] | — | `puente_ciclotomico.py` |
| Prop. 16 (`p:cristal`) | El bit cristalográfico | [L] [N] [P] | `hex_ball_37` | `puente_ciclotomico.py` |
| Prop. 17 (`p:seisraiz`) | El factor $6\sqrt3$ es el triángulo del bit | [L] [N] [P] | — | `verificacion_puente.py` |
| Prop. 18 (`p8`) | La tercera dimensión como toro de aplicación | [L] [N] [P] | — | `verificacion_puente.py` |
| Prop. 19 (`p:3d`) | La cuerda de rango $3$: $H_3\to D_6$ | [L] [N] [P] | — | `hilo_dimensiones.py` |
| Prop. 20 (`p3`) | El toro de Hopf de cada nivel | [N] [P] | `cat_mod2_order3`, `lucas_even` | `verificacion_puente.py` |
| Prop. 21 (`p:rhon`) | El estado de cada nivel: $\rho_n$ y $K_n$ como tensor | [N] [P] | — | `rho_k_e8.py` |
| Prop. 22 (`p:dosmodos`) | Un solo estado para las dos $K$ | [N] [P] | `two_mode_levels` | `rho_k_e8.py` |
| Prop. 23 (`p4`) | La cuerda en $S^3$ es un nudo tórico | [L] [N] [P] | — | `verificacion_puente.py` |
| Prop. 24 (`p11`) | La cuerda de rango $4$: $H_4\to E_8$ | [L] [N] [P] | — | `e8_icosianos.py`, `hilo_dimensiones.py` |
| Prop. 25 (`p:e8ciclo`) | $E_8$ junta los dos bits de 2D con el pentágono | [L] [N] [P] | — | `puente_ciclotomico.py` |
| Prop. 26 (`p:ico`) | El icosaedro lleva a $E_8$ | [L] [N] [P] | — | `icosaedro_e8_monstruo.py` |
| Prop. 27 (`p:diamante`) | El elemento de Coxeter de $E_8$ en el diamante celeste | [L] [N] [P] | `e8_exponents_units30`, `lambda_e8_sq`, `no_degree_four`, `shadow_pairs_exponents` | `diamante_e8.py` |
| Cor. 2 (`cor:e8K`) | Lo que $E_8$ genera y lo que no recupera | [L] [N] [P] | `weyl_e8_order` | `rho_k_e8.py` |
| Prop. 28 (`p:cubo`) | El cubo ancla el diamante: de $\\pm\tfrac12\^2$ a los octoniones y a $E_8$ | [L] [N] [P] | `diamond_corners_parity`, `fano_seven`, `half_cube_128`, `hex_growth` | `diamante_e8.py` |
| Prop. 29 (`p9pi`) | El puente entre $\pi$ y $\gold$ | [P] | — | — |
| Prop. 30 (`p5b`) | La garganta de Palacio | [L] [P] | — | — |
| Prop. 31 (`p13a`) | La garganta de $E_8$ | [L] [N] [P] | — | `leech_y_gargantas.py` |
| Prop. 32 (`p:punto`) | El bit triangular fija un punto de la garganta | [N] [P] | `omega_no_fixed`, `omega_order_three` | `icosaedro_e8_monstruo.py` |
| Prop. 33 (`p:esferas`) | El diamante en la garganta | [L] [N] [P] | `coxeter_rings`, `minkowski_signature` | `diamante_e8.py` |
| Prop. 34 (`p9`) | Esquinas en $n=5$: la autodualidad | [N] [P] | — | `verificacion_puente.py` |
| Prop. 35 (`p10`) | En $5$ termina el cierre aritmético de las esquinas | [L] [N] [P] | `corners_unit_only_235` | `e8_icosianos.py` |
| Prop. 36 (`p:f5`) | El cierre en $\mathbb F_5$ | [L] [N] [P] | `cat_fixes_phi`, `cat_order_five`, `double_root`, `fib_mod5_order20`, `gamma5_width`, `phi_is_half`, `phi_root`, `three_sq_neg_one` | `icosaedro_e8_monstruo.py` |
| Prop. 37 (`p10b`) | Las tres cincos | [L] [P] | — | — |
| Prop. 38 (`p:anillo`) | El anillo de cada nivel se densifica en el icosaedro | [L] [N] [P] | `cmax_initial_segment`, `cmax_values_lower`, `cmax_values_upper`, `cusps_crossed`, `cusps_per_c` | `anillo_densifica.py` |
| Prop. 39 (`p17`) | Las esquinas en toda dimensión | [L] [N] [P] | `corners_unit_only_235` | `hilo_dimensiones.py` |
| Prop. 40 (`p:235`) | Las esquinas que se pegan con los primos de $E_8$ | [N] [P] | `corners_glued_235`, `translation_lengths` | `puente_ciclotomico.py` |
| Prop. 41 (`p16`) | Las cuerdas de todo rango | [L] [P] | — | `hilo_dimensiones.py` |
| Prop. 42 (`p:rangos`) | Los rangos con simetría irreducible | [L] [N] [P] | — | `puente_ciclotomico.py` |
| Prop. 43 (`p12`) | La cuerda de rango $12$: Leech | [L] [N] [P] | — | `leech_y_gargantas.py` |
| Prop. 44 (`p13b`) | La garganta de Leech | [L] [N] [P] | — | `leech_y_gargantas.py` |
| Prop. 45 (`p:monstruo`) | De Leech al monstruo | [L] [N] | `leech_min_pairs`, `leech_to_monster` | `icosaedro_e8_monstruo.py` |
| Cor. 3 (`cor:monstruoK`) | Leech y el monstruo tampoco recuperan $K$ | [L] [P] | `weyl_e8_order` | — |
| Prop. 46 (`p18`) | La paridad $3,5,7$ | [L] [N] [P] | `parity_throat` | `hilo_dimensiones.py` |
| Lema 5 (`lem:dual`) | La dimensión de la garganta y el término $k$ | [L] [P] | `parity_throat` | — |
| Prop. 47 (`p19`) | Los números de Fibonacci no son estructurales | [P] | — | `hilo_dimensiones.py` |
| Prop. 48 (`p14`) | Cierre y límite en rango $m$ | [L] [N] [P] | — | `cierre_puente.py` |
| Teorema 1 (`thm:main`) | La geometría del puente | — | `weyl_e8_order` | — |
| Cor. 4 (`cor:hilo`) | El hilo de las dimensiones | [L] [P] | — | — |
| Cor. 5 (`cor:invariantes`) | Lo que se conserva a lo largo del hilo | [P] | — | — |
| Cor. 6 (`cor:quiebres`) | Los puntos de quiebre | [L] [P] | — | — |
| Cor. 7 (`cor:ciclo`) | El punto (c) en los lugares ciclotómicos | [P] | — | — |
| Cor. 8 (`cor:abel`) | La parte abeliana maximal en cada dimensión | [L] [P] | — | — |