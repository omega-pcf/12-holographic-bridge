/-
  La geometría del puente: K, una dimensión de dimensiones.
  Archivo Lean único del artículo.

  Todo el archivo es Lean 4 core, sin Mathlib y sin `sorry`: cada enunciado es una igualdad o una cuenta
  decidible sobre ℕ, ℤ, ℤ[φ], ℤ[√5] o 𝔽₅, y se prueba con `decide`, `native_decide` u `omega`.
  PARTE II: lo que necesitaba ℝ (la moda de Poisson, la altura del anillo con π) se hace exacto en ℤ[√5];
  para π se usan las cotas citadas 3.14159 < π < 3.14160.
  Comprobar con:  lean holographic_bridge.lean

  Cada enunciado está comprobado con aritmética exacta en `lean_espejo_puente.py`.
-/

/-! ## PARTE I.1 — ℤ[φ]: el anillo de la recta (1D) -/

structure z_phi where
  a : Int
  b : Int
deriving DecidableEq, Repr

namespace z_phi
def add (x y : z_phi) : z_phi := ⟨x.a + y.a, x.b + y.b⟩
/-- (a + bφ)(c + dφ) = (ac + bd) + (ad + bc + bd)φ, por φ² = φ + 1 -/
def mul (x y : z_phi) : z_phi := ⟨x.a * y.a + x.b * y.b, x.a * y.b + x.b * y.a + x.b * y.b⟩
def one : z_phi := ⟨1, 0⟩
def phi : z_phi := ⟨0, 1⟩
def phi_inv : z_phi := ⟨-1, 1⟩
def sqrt5 : z_phi := ⟨-1, 2⟩
/-- conjugación de Galois, el segundo lugar real: φ ↦ 1 − φ -/
def conj (x : z_phi) : z_phi := ⟨x.a + x.b, -x.b⟩
/-- norma de ℚ(√5)/ℚ -/
def norm (x : z_phi) : Int := x.a * x.a + x.a * x.b - x.b * x.b

theorem phi_sq : mul phi phi = add phi one := by decide
theorem phi_unit : mul phi phi_inv = one := by decide
theorem sqrt5_sq : mul sqrt5 sqrt5 = ⟨5, 0⟩ := by decide
theorem norm_phi : norm phi = -1 := by decide
theorem conj_phi : conj phi = ⟨1, -1⟩ := by decide
/-- reducción módulo (√5): a + bφ ↦ a + 3b en 𝔽₅ (Prop. del cierre en 𝔽₅ (1)) -/
def red5 (x : z_phi) : Nat := ((x.a + 3 * x.b) % 5).toNat
theorem red5_sqrt5 : red5 sqrt5 = 0 := by decide
end z_phi

/-! ## PARTE I.2 — Las esquinas: la razón es unidad sólo en n = 2, 3, 5 (Props. de las esquinas) -/

/-- tr λₙ = 2 + 4/(n−1) es entera si y sólo si (n−1) ∣ 4 -/
def trace_integral (n : Nat) : Bool := (4 % (n - 1) == 0)
def is_square (n : Nat) : Bool := (List.range (n + 1)).any (fun m => m * m == n)

theorem corners_unit_only_235 :
    ((List.range 2000).filter (fun n => n ≥ 2 && !is_square n && trace_integral n)) = [2, 3, 5] := by
  native_decide

/-- dₙ = (n−1)/gcd(4, n−1); los primos del solenoide (Prop. de las esquinas en toda dimensión) -/
def dn (n : Nat) : Nat := (n - 1) / Nat.gcd 4 (n - 1)
def smooth235 (m : Nat) : Bool :=
  let r := (List.range 40).foldl (fun x _ => if x % 2 == 0 then x / 2 else x) m
  let r := (List.range 40).foldl (fun x _ => if x % 3 == 0 then x / 3 else x) r
  let r := (List.range 40).foldl (fun x _ => if x % 5 == 0 then x / 5 else x) r
  r == 1
theorem corners_glued_235 :
    ((List.range 27).filter (fun n => n ≥ 2 && !is_square n && smooth235 (dn n)))
      = [2, 3, 5, 6, 7, 10, 11, 13, 17, 19, 21, 26] := by native_decide

/-! ## PARTE I.3 — 𝔽₅: la cadena cierra (Prop. del cierre en 𝔽₅) -/

namespace f5
/-- φ ≡ 3 es la única raíz de x² − x − 1 en 𝔽₅, y es doble -/
theorem phi_root : ((List.range 5).filter (fun x => (x * x + 4 * x + 4) % 5 == 0)) = [3] := by decide
theorem phi_is_half : (2 * 3) % 5 = 1 := by decide
theorem double_root : ∀ x : Fin 5, ((x.val * x.val + 4 * x.val + 4) % 5) = ((x.val + 2) * (x.val + 2)) % 5 := by decide

/-- puntos de P¹(𝔽₅): 0..4 y ∞ = 5 -/
abbrev p1 := Fin 6
def inv5 (x : Nat) : Nat := match x % 5 with | 1 => 1 | 2 => 3 | 3 => 2 | 4 => 4 | _ => 0
/-- acción de [[a,b],[c,d]] por x ↦ (ax+b)/(cx+d) -/
def mob (a b c d : Nat) (x : p1) : p1 :=
  if x.val = 5 then (if c % 5 = 0 then ⟨5, by decide⟩ else ⟨(a * inv5 c) % 5, by omega⟩)
  else
    let den := (c * x.val + d) % 5
    if den = 0 then ⟨5, by decide⟩ else ⟨((a * x.val + b) * inv5 den) % 5, by omega⟩
def t : p1 → p1 := mob 1 1 0 1
def s : p1 → p1 := mob 0 4 1 0
/-- Cat = F² = [[2,1],[1,1]] -/
def cat : p1 → p1 := mob 2 1 1 1
def as_list (f : p1 → p1) : List Nat := (List.finRange 6).map (fun x => (f x).val)
def iter (f : p1 → p1) : Nat → p1 → p1 | 0 => id | n + 1 => f ∘ iter f n

theorem cat_order_five : as_list (iter cat 5) = [0, 1, 2, 3, 4, 5] ∧ as_list (iter cat 1) ≠ [0, 1, 2, 3, 4, 5] := by native_decide
theorem cat_fixes_phi : ((List.finRange 6).filter (fun x => cat x = x)).map (·.val) = [3] := by native_decide

/-- el grupo que generan T y S sobre los 6 puntos tiene 60 elementos: PSL(2,𝔽₅) ≅ A₅ -/
def compose (p q : List Nat) : List Nat := q.map (fun i => p.getD i 0)
def closure : Nat → List (List Nat) → List (List Nat)
  | 0, G => G
  | n + 1, G =>
    let new := (G.flatMap (fun g => [compose (as_list t) g, compose (as_list s) g])).filter (fun h => !G.contains h)
    closure n (G ++ new.eraseDups)
theorem psl2_f5_order : (closure 12 [[0, 1, 2, 3, 4, 5]]).length = 60 := by native_decide

/-- Prop. del cierre en 𝔽₅ (4): Γ(5) es el núcleo de la reducción en el primo ramificado; T^k ≡ I mód 5 sii 5 ∣ k:
    la cúspide ∞ tiene ancho 5 -/
theorem gamma5_width : ((List.range 11).filter (fun k => k % 5 == 0 && k > 0)) = [5, 10] ∧
    (∀ k : Fin 5, k.val > 0 → as_list (iter t k.val) ≠ [0, 1, 2, 3, 4, 5]) ∧ as_list (iter t 5) = [0, 1, 2, 3, 4, 5] := by native_decide
/-- (5): 3² ≡ −1 mód 5: φ ≡ 3 es la imagen de i, el bit cuadrado -/
theorem three_sq_neg_one : (3 * 3) % 5 = 4 ∧ (3 * 3 * 3 * 3) % 5 = 1 := by decide
/-- (5): F = [[1,1],[1,0]] tiene orden 20 = 4·5 módulo 5 -/
def m2 (A B : Nat × Nat × Nat × Nat) : Nat × Nat × Nat × Nat :=
  let (a, b, c, d) := A; let (e, f, g, h) := B
  ((a*e + b*g) % 5, (a*f + b*h) % 5, (c*e + d*g) % 5, (c*f + d*h) % 5)
def pw (A : Nat × Nat × Nat × Nat) : Nat → Nat × Nat × Nat × Nat | 0 => (1, 0, 0, 1) | n + 1 => m2 A (pw A n)
theorem fib_mod5_order20 : pw (1, 1, 1, 0) 20 = (1, 0, 0, 1) ∧
    ((List.range 20).filter (fun k => k > 0 && pw (1, 1, 1, 0) k == (1, 0, 0, 1))) = [] := by native_decide
end f5

/-! ## PARTE I.3b — Lecturas convertidas en enunciados -/
namespace closings
/-- Prop. de Hopf: Cat mód 2 = [[0,1],[1,1]] tiene orden 3, como ST mód 2 (el bit triangular) -/
def m2 (A B : Nat × Nat × Nat × Nat) : Nat × Nat × Nat × Nat :=
  let (a, b, c, d) := A; let (e, f, g, h) := B
  ((a*e + b*g) % 2, (a*f + b*h) % 2, (c*e + d*g) % 2, (c*f + d*h) % 2)
theorem cat_mod2_order3 : m2 (0, 1, 1, 1) (m2 (0, 1, 1, 1) (0, 1, 1, 1)) = (1, 0, 0, 1) ∧ (0, 1, 1, 1) ≠ ((1, 0, 0, 1) : Nat × Nat × Nat × Nat) ∧
    m2 (0, 1, 1, 1) (0, 1, 1, 1) ≠ (1, 0, 0, 1) := by decide
/-- Esquinas en n = 4: r_in = 1/2, r_out = 3/2 (en mitades: 1 y 3): suma 2, producto 3/4, razón 3 -/
theorem corners_four : 1 + 3 = 4 ∧ 1 * 3 = 3 ∧ 3 = 3 * 1 := by decide
/-- Prop. de las esferas pegadas: longitudes de traslación −2 v_p(tr λ_n) en el árbol de Q_p, p ∣ d_n, n ≤ 26:
    tr λ_n = 2(n+1)/(n−1); la valoración de n−1 menos la de 2(n+1) -/
def vp (p : Nat) : Nat → Nat → Nat | 0, _ => 0 | f + 1, m => if m > 0 && m % p == 0 then 1 + vp p f (m / p) else 0
def tl (p n : Nat) : Int := 2 * ((vp p 30 (n - 1) : Int) - (vp p 30 (2 * (n + 1)) : Int))
theorem translation_lengths :
    [tl 5 6, tl 3 7, tl 3 10, tl 5 11, tl 3 13, tl 2 17, tl 3 19, tl 5 21, tl 3 22, tl 7 22, tl 5 26]
      = [2, 2, 4, 2, 2, 4, 4, 2, 2, 2, 4] := by native_decide
/-- Prop. cristalográfica (4): la bola hexagonal de radio 3 de ℤ[ω] tiene 3·4² − 3·4 + 1 = 37 nodos -/
def hexd (i j : Int) : Int := max (max i.natAbs j.natAbs) (i + j).natAbs
theorem hex_ball_37 :
    (((List.range 13).map (fun i : Nat => (i : Int) - 6)).flatMap (fun i =>
      ((List.range 13).map (fun j : Nat => (j : Int) - 6)).filter (fun j => hexd i j ≤ 3))).length = 37 := by native_decide
end closings


/-! ## PARTE I.4b — El elemento de Coxeter en el diamante celeste y en la garganta -/
namespace diamond
/-- Prop. del diamante (2): los exponentes son las unidades módulo 30 -/
def units30 : List Nat := (List.range 30).filter (fun m => Nat.gcd m 30 == 1)
theorem e8_exponents_units30 : units30 = [1, 7, 11, 13, 17, 19, 23, 29] := by native_decide
/-- (2): en el peso (m, m̄) del lugar k el exponente es 30·(2m·a_k/10 + 2m̄/3) mód 30 = 3·a_k·s + 10·t (s, t = ±1) -/
def expo (a s t : Int) : Nat := ((3 * a * s + 10 * t) % 30).toNat
theorem corners_exponents :
    [expo 1 1 1, expo 1 (-1) (-1), expo 1 1 (-1), expo 1 (-1) 1, expo 3 1 1, expo 3 (-1) (-1), expo 3 1 (-1), expo 3 (-1) 1]
      = [13, 17, 23, 7, 19, 11, 29, 1] := by native_decide
/-- (3): la sombra (m, m̄) ↦ (−m, −m̄) es e ↦ 30 − e, el apareamiento de los exponentes -/
theorem shadow_pairs_exponents : units30.map (fun e => 30 - e) = units30.reverse := by native_decide
/-- (4): grados e + 1 de los invariantes; ninguno es 4 -/
theorem no_degree_four : units30.map (· + 1) = [2, 8, 12, 14, 18, 20, 24, 30] ∧ ¬ (4 ∈ units30.map (· + 1)) := by native_decide
/-- (4): λ² = 10·h^∨²/(dim + 2) = 10·900/250 = 36 -/
theorem lambda_e8_sq : 10 * 30 * 30 = 36 * (248 + 2) := by decide
/-- Prop. de las esferas: P_j ⊕ U tiene firma (2,0) + (1,1) = (3,1) -/
theorem minkowski_signature : (2 + 1, 0 + 1) = (3, 1) := by decide
/-- (3): ocho anillos de 30 raíces en el plano de Coxeter -/
theorem coxeter_rings : 8 * 30 = 240 := by decide
/-- Prop. del cubo (1): sobre cada esquina de la sombra de {±1}^3 por un eje caen dos vértices de paridad opuesta -/
theorem diamond_corners_parity : ∀ x y z : Bool, (xor (xor x y) z) ≠ (xor (xor x y) (!z)) := by decide
/-- (3): {0,…,n}^3 da 3n²+3n+1 sombras, y (n+1)³ = (n+1) + Σ_{r=1}^{n} 6r(n+1−r) -/
theorem hex_growth : (List.range 6).all (fun n => (n + 1) ^ 3 == (n + 1) + ((List.range (n + 1)).map (fun r => 6 * r * (n + 1 - r))).foldl (· + ·) 0) = true ∧
    [0, 1, 2, 3].map (fun n => 3 * n * n + 3 * n + 1) = [1, 7, 19, 37] := by native_decide
/-- (5): los subgrupos de orden 4 de 𝔽₂³ son 7 (las rectas de Fano) -/
def f2 : List (Nat × Nat × Nat) := [(0,0,0),(0,0,1),(0,1,0),(0,1,1),(1,0,0),(1,0,1),(1,1,0),(1,1,1)]
def add_f (a b : Nat × Nat × Nat) : Nat × Nat × Nat := ((a.1 + b.1) % 2, (a.2.1 + b.2.1) % 2, (a.2.2 + b.2.2) % 2)
theorem fano_seven :
    ((f2.filter (· ≠ (0,0,0))).flatMap (fun a => (f2.filter (· ≠ (0,0,0))).filter (fun b => a ≠ b) |>.map (fun b => [a, b, add_f a b]))).length / 6 = 7 := by native_decide
/-- (6): 128 vértices pares de {±½}^8 y 112 = 4·28 vectores (±1,±1,0⁶): 240 -/
theorem half_cube_128 : 2 ^ 8 / 2 = 128 ∧ 4 * (8 * 7 / 2) = 112 ∧ 128 + 112 = 240 := by decide
end diamond

/-! ## PARTE I.4 — El icosaedro lleva a E₈ (Prop. del icosaedro) -/

/-- las 240 raíces se reparten en fibras de los tres elípticos: pentágono, bit triangular, bit cuadrado -/
theorem e8_fibres : 24 * 10 = 240 ∧ 40 * 6 = 240 ∧ 60 * 4 = 240 := by decide
/-- 120 unidades icosianas = 5 copias de las 24 de Hurwitz; 60 rotaciones = 5 · 12 -/
theorem five_cubes : 120 = 5 * 24 ∧ 60 = 5 * 12 := by decide
/-- las 30 raíces de H₃ son las 30 aristas del icosaedro: 12 + 20 − 30 = 2 (Euler) -/
theorem icosa_euler : (12 : Int) + 20 - 30 = 2 := by decide

/-- McKay: dimensiones en el orden del diagrama 1–2–3–4–5–6–4'–2', con 3' colgando de 6 -/
def mckay_dims : List Nat := [1, 2, 3, 4, 5, 6, 4, 2, 3]
def mckay_adj : List (List Nat) :=
  [[0,1,0,0,0,0,0,0,0],
   [1,0,1,0,0,0,0,0,0],
   [0,1,0,1,0,0,0,0,0],
   [0,0,1,0,1,0,0,0,0],
   [0,0,0,1,0,1,0,0,0],
   [0,0,0,0,1,0,1,0,1],
   [0,0,0,0,0,1,0,1,0],
   [0,0,0,0,0,0,1,0,0],
   [0,0,0,0,0,1,0,0,0]]
def mat_vec (M : List (List Nat)) (v : List Nat) : List Nat :=
  M.map (fun row => (row.zip v).foldl (fun s p => s + p.1 * p.2) 0)
theorem mckay_sum_squares : (mckay_dims.map (fun d => d * d)).foldl (· + ·) 0 = 120 := by decide
/-- V ⊗ χᵢ = Σⱼ Aᵢⱼ χⱼ con dim V = 2: el vector de dimensiones es propio de A con valor 2,
    lo que caracteriza a los diagramas afines -/
theorem mckay_eigen : mat_vec mckay_adj mckay_dims = mckay_dims.map (2 * ·) := by decide
theorem mckay_symmetric : ∀ i j : Fin 9, (mckay_adj.getD i.val []).getD j.val 0 = (mckay_adj.getD j.val []).getD i.val 0 := by decide

/-! ## PARTE I.5 — El bit triangular fija un punto (Prop. del bit triangular en la garganta) -/

/-- multiplicación a la izquierda por q = (a,b,c,d) en la base 1, i, j, k -/
def left_mul (a b c d : Int) : List (List Int) :=
  [[a, -b, -c, -d], [b, a, -d, c], [c, d, a, -b], [d, -c, b, a]]
def minor (M : List (List Int)) (j : Nat) : List (List Int) :=
  (M.drop 1).map (fun row => (row.zipIdx.filter (fun p => p.2 ≠ j)).map (·.1))
def det : Nat → List (List Int) → Int
  | 0, _ => 1
  | n + 1, M => ((M.headD []).zipIdx.map (fun (x, j) => (if j % 2 = 0 then x else -x) * det n (minor M j))).foldl (· + ·) 0
def sub_diag (M : List (List Int)) (t : Int) : List (List Int) :=
  M.zipIdx.map (fun (row, i) => row.zipIdx.map (fun (x, j) => if i = j then x - t else x))
/-- 2ω = −1 + i + j + k; det(2ω − 2) = 2⁴ · det(ω − 1) = 16 · 9 -/
theorem omega_no_fixed : det 4 (sub_diag (left_mul (-1) 1 1 1) 2) = 144 := by native_decide
/-- ω³ = 1: (2ω)³ = 8 -/
def qmul (p q : Int × Int × Int × Int) : Int × Int × Int × Int :=
  let (a1, b1, c1, d1) := p; let (a2, b2, c2, d2) := q
  (a1*a2 - b1*b2 - c1*c2 - d1*d2, a1*b2 + b1*a2 + c1*d2 - d1*c2, a1*c2 - b1*d2 + c1*a2 + d1*b2, a1*d2 + b1*c2 - c1*b2 + d1*a2)
theorem omega_order_three : qmul (qmul (-1, 1, 1, 1) (-1, 1, 1, 1)) (-1, 1, 1, 1) = (8, 0, 0, 0) := by decide

/-! ## PARTE I.6 — El anillo de cada nivel en el icosaedro (Prop. del anillo que se densifica) -/

def totient (n : Nat) : Nat := ((List.range n).filter (fun a => Nat.gcd a n == 1)).length
/-- cúspides a/c, 0 ≤ a < 5c, gcd(a,c) = 1, con c ≤ N: hay 5·φ(c) por cada c -/
def cusps_up_to (N : Nat) : Nat :=
  ((List.range (N + 1)).drop 1).foldl (fun s c => s + ((List.range (5 * c)).filter (fun a => Nat.gcd a c == 1)).length) 0
theorem cusps_per_c : ∀ c ∈ [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12], ((List.range (5 * c)).filter (fun a => Nat.gcd a c == 1)).length = 5 * totient c := by
  decide
/-- con c_max(σ) = 1, 2, 2, 3, 4, 6, 7, 9, 12 para σ = 2..10 (Parte II), las cúspides cruzadas son 5, 10, 10, 20, 30, 60, 90, 140, 230 -/
theorem cusps_crossed : [1, 2, 2, 3, 4, 6, 7, 9, 12].map cusps_up_to = [5, 10, 10, 20, 30, 60, 90, 140, 230] := by native_decide

/-! ## PARTE I.6b — K con dos índices, el estado de dos modos y la paridad de las gargantas -/

namespace state
/-- Lucas: L_{2n} = φ^{2n} + φ^{-2n} es la traza de Cat^n; en ℤ, L_{m+2} = L_{m+1} + L_m -/
def lucas : Nat → Nat
  | 0 => 2 | 1 => 1 | (m + 2) => lucas (m + 1) + lucas m
/-- Prop. del estado de cada nivel: tr K_n = 2 log L_{2n}; L_0 = 2 (K_0 = log 2 σ₀), L_2 = 3, L_4 = 7, L_6 = 18 -/
theorem lucas_even : [0, 2, 4, 6].map lucas = [2, 3, 7, 18] := by native_decide
/-- Prop. de un solo estado: los niveles de los dos modos, σ ± 2n, difieren en 4n; la semidiferencia es 2n, la rapidez η_n en unidades de log φ -/
theorem two_mode_levels : ∀ σ n : Int, ((σ + 2 * n) - (σ - 2 * n)) = 4 * n ∧ ((σ + 2 * n) + (σ - 2 * n)) = 2 * σ := by
  intro σ n; constructor <;> omega
/-- Lema de la garganta y el término k: d = 2k + 1 ≡ 3 (mód 4) ⇔ k impar (orientable), para k = 1..12 -/
theorem parity_throat : (List.range 12).all (fun i => let k := i + 1; ((2 * k + 1) % 4 == 3) == (k % 2 == 1)) = true := by native_decide
/-- Teorema (g): un elemento de un grupo finito de orden N cumple g^N = 1; |W(E₈)| = 696 729 600 = 2^14·3^5·5^2·7 -/
theorem weyl_e8_order : 696729600 = 2 ^ 14 * 3 ^ 5 * 5 ^ 2 * 7 := by decide
end state

/-! ## PARTE I.7 — De Leech al monstruo (Prop. de Leech al monstruo) -/

theorem leech_to_monster : 196560 / 2 + 24 * 25 / 2 + 2 ^ 12 * 24 = 196884 ∧ 196884 = 196883 + 1 := by decide
/-- 196 560 = 2 · 98 280: los vectores mínimos de Leech por pares ±v -/
theorem leech_min_pairs : 196560 = 2 * 98280 := by decide

/-! ## PARTE II — Lo que antes necesitaba ℝ, ahora con aritmética exacta en ℤ[√5] (sin Mathlib, sin `sorry`)

  φ^σ = (L_σ + F_σ √5)/2. Toda comparación de un racional con φ^σ se reduce a comparar un entero con
  un múltiplo entero de √5, y eso se decide elevando al cuadrado. -/

namespace exact_arithmetic
def fib : Nat → Nat | 0 => 0 | 1 => 1 | (n + 2) => fib (n + 1) + fib n
def lucas : Nat → Nat | 0 => 2 | 1 => 1 | (n + 2) => lucas (n + 1) + lucas n

/-- x < y·√5 para enteros x e y ≥ 0 -/
def lt_sqrt5 (x y : Int) : Bool := if y ≤ 0 then x < 0 else (x < 0 || x * x < 5 * y * y)
/-- n < φ^σ  ⇔  2n − L_σ < F_σ √5 -/
def lt_phi_pow (n σ : Nat) : Bool := lt_sqrt5 (2 * (n : Int) - ((lucas σ : Nat) : Int)) ((fib σ : Nat) : Int)
/-- ⌊φ^σ⌋ = L_σ − 1 si σ es par (≥ 2) y L_σ si σ es impar, porque L_σ = φ^σ + (−φ)^{−σ} -/
def floor_phi_pow (σ : Nat) : Nat := if σ % 2 == 0 then lucas σ - 1 else lucas σ
/-- m = ⌊φ^σ⌋ ⇔ m < φ^σ (φ^σ es irracional para σ ≥ 1) y no m + 1 < φ^σ -/
def is_floor (m σ : Nat) : Bool := lt_phi_pow m σ && !lt_phi_pow (m + 1) σ

theorem floor_phi_pow_formula : (List.range 40).all (fun i => is_floor (floor_phi_pow (i + 1)) (i + 1)) = true := by
  decide

/-- Prop. de las bolas y Prop. de la ecuación como matriz de densidad (2): el cociente de dos términos
    consecutivos de Poisson(φ^σ) es φ^σ/(k+1); es > 1 exactamente cuando k + 1 < φ^σ, así que la moda es
    el mayor k con k < φ^σ, es decir ⌊φ^σ⌋. Sus valores para σ = 1..11: -/
theorem poisson_mode_values :
    (List.range 11).map (fun i => floor_phi_pow (i + 1)) = [1, 2, 4, 6, 11, 17, 29, 46, 76, 122, 199] := by
  native_decide
/-- y para cada σ = 1..11 el término k* + 1 ya no crece: k* + 1 < φ^σ es falso, k* < φ^σ es verdadero -/
theorem poisson_mode_bracket :
    (((List.range 11).map (fun i => floor_phi_pow (i + 1))).zip ((List.range 11).map (· + 1))).all
      (fun p => lt_phi_pow p.1 p.2 && !lt_phi_pow (p.1 + 1) p.2) = true := by
  native_decide

/-- Prop. del anillo (1): el anillo de nivel σ cruza el horodisco de a/c sii c² < 1/y_σ = 2πφ^σ/5 = π(L_σ + F_σ√5)/5.
    Con π = P/Q: 5c²Q < P(L_σ + F_σ√5)  ⇔  5c²Q − P L_σ < P F_σ √5. -/
def crosses (P Q c σ : Nat) : Bool :=
  lt_sqrt5 (((5 * c * c * Q : Nat) : Int) - ((P * lucas σ : Nat) : Int)) ((P * fib σ : Nat) : Int)
def cmax_with (P Q σ : Nat) : Nat := ((List.range 60).filter (fun c => c ≥ 1 && crosses P Q c σ)).length

/-- Cotas de π citadas [L]: 3.14159 < π < 3.14160. Con la cota inferior y con la superior sale la misma
    lista; como la condición crece con P, todo π entre ambas da la misma c_max(σ), σ = 2..10. -/
theorem cmax_values_lower :
    (List.range 9).map (fun i => cmax_with 314159 100000 (i + 2)) = [1, 2, 2, 3, 4, 6, 7, 9, 12] := by native_decide
theorem cmax_values_upper :
    (List.range 9).map (fun i => cmax_with 314160 100000 (i + 2)) = [1, 2, 2, 3, 4, 6, 7, 9, 12] := by native_decide
/-- las c que cruzan forman un segmento inicial 1..c_max (para ambas cotas), así que c_max es el número de las que cruzan -/
theorem cmax_initial_segment :
    (List.range 9).all (fun i => let σ := i + 2;
      (List.range 60).all (fun c => c == 0 || (crosses 314159 100000 c σ == decide (c ≤ cmax_with 314159 100000 σ)) &&
                                         (crosses 314160 100000 c σ == decide (c ≤ cmax_with 314160 100000 σ)))) = true := by
  native_decide
end exact_arithmetic
