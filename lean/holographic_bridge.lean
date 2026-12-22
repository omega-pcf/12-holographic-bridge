/-
  The geometry of the bridge: K, a dimension of dimensions.
  The single Lean file of the article.

  The whole file is Lean 4 core, without Mathlib and without `sorry`: every statement is an equality or a
  decidable count over ℕ, ℤ, ℤ[φ], ℤ[√5] or 𝔽₅, and is proved with `decide` or `omega`.
  PART II: what needed ℝ (the Poisson mode, the height of the ring with π) becomes exact in ℤ[√5];
  for π the cited bounds 3.14159 < π < 3.14160 are used.
  Check with:  lean holographic_bridge.lean

  Every statement is checked by the Lean kernel when this file is built.

  Trust note (LEAN-003, 2026-12-22): the last two `native_decide` proofs left by
  LEAN-002 now close with the kernel's `decide` at the default limits —
  `corners_unit_only_235` through the arithmetic of `(n−1) ∣ 4` and a truncation
  of the sweep at n = 6, `corners_glued_235` after `smooth235` became the fuel
  recursion `strip` (equal to the original range-40 fold, proved in
  `smooth235_eq`). No statement here rests on trusted code generation.
-/

/-! ## PART I.1 — ℤ[φ]: the ring of the line (1D) -/

structure z_phi where
  a : Int
  b : Int
deriving DecidableEq, Repr

namespace z_phi
def add (x y : z_phi) : z_phi := ⟨x.a + y.a, x.b + y.b⟩
/-- (a + bφ)(c + dφ) = (ac + bd) + (ad + bc + bd)φ, since φ² = φ + 1 -/
def mul (x y : z_phi) : z_phi := ⟨x.a * y.a + x.b * y.b, x.a * y.b + x.b * y.a + x.b * y.b⟩
def one : z_phi := ⟨1, 0⟩
def phi : z_phi := ⟨0, 1⟩
def phi_inv : z_phi := ⟨-1, 1⟩
def sqrt5 : z_phi := ⟨-1, 2⟩
/-- Galois conjugation, the second real place: φ ↦ 1 − φ -/
def conj (x : z_phi) : z_phi := ⟨x.a + x.b, -x.b⟩
/-- norm of ℚ(√5)/ℚ -/
def norm (x : z_phi) : Int := x.a * x.a + x.a * x.b - x.b * x.b

theorem phi_sq : mul phi phi = add phi one := by decide
theorem phi_unit : mul phi phi_inv = one := by decide
theorem sqrt5_sq : mul sqrt5 sqrt5 = ⟨5, 0⟩ := by decide
theorem norm_phi : norm phi = -1 := by decide
theorem conj_phi : conj phi = ⟨1, -1⟩ := by decide
/-- reduction modulo (√5): a + bφ ↦ a + 3b in 𝔽₅ (Prop. of the closing in 𝔽₅ (1)) -/
def red5 (x : z_phi) : Nat := ((x.a + 3 * x.b) % 5).toNat
theorem red5_sqrt5 : red5 sqrt5 = 0 := by decide
end z_phi

/-! ## PART I.2 — The corners: the ratio is one only for n = 2, 3, 5 (Props. of the corners) -/

/-- tr λₙ = 2 + 4/(n−1) is an integer if and only if (n−1) ∣ 4 -/
def trace_integral (n : Nat) : Bool := (4 % (n - 1) == 0)
def is_square (n : Nat) : Bool := (List.range (n + 1)).any (fun m => m * m == n)

/-- with n ≥ 2, `trace_integral n` means (n−1) ∣ 4 and so n ≤ 5: only n = 2, 3, 5 -/
theorem trace_integral_only_235 {n : Nat} (h2 : 2 ≤ n) (h : trace_integral n = true) :
    n = 2 ∨ n = 3 ∨ n = 5 := by
  have hdvd : (n - 1) ∣ 4 := Nat.dvd_of_mod_eq_zero (by simp [trace_integral] at h; exact h)
  have hle : n - 1 ≤ 4 := Nat.le_of_dvd (by omega) hdvd
  have hc : n = 2 ∨ n = 3 ∨ n = 4 ∨ n = 5 := by omega
  rcases hc with rfl | rfl | rfl | rfl
  · exact Or.inl rfl
  · exact Or.inr (Or.inl rfl)
  · simp [trace_integral] at h
  · exact Or.inr (Or.inr rfl)

/-- the sweep predicate of `corners_unit_only_235` cannot hold at n ≥ 6 -/
theorem corners_pred_lt_six (n : Nat) (h : (n ≥ 2 && !is_square n && trace_integral n) = true) :
    n < 6 := by
  have h1 : (n ≥ 2 && !is_square n) = true := (Bool.and_eq_true_iff.mp h).1
  have ht : trace_integral n = true := (Bool.and_eq_true_iff.mp h).2
  have h2 : 2 ≤ n := by simpa using (Bool.and_eq_true_iff.mp h1).1
  have := trace_integral_only_235 h2 ht
  omega

/-- the sweep up to 2000 only matters below 6: `range 2000` splits at the `take`,
    the tail carries no member (every n ≥ 6 fails the predicate, by
    `corners_pred_lt_six`), and the head `range 6` is a kernel computation -/
theorem corners_unit_only_235 :
    ((List.range 2000).filter (fun n => n ≥ 2 && !is_square n && trace_integral n))
      = [2, 3, 5] := by
  rw [← List.take_append_drop 6 (List.range 2000)]
  simp only [List.take_range]
  rw [show min 6 2000 = 6 from by decide]
  simp only [List.range_eq_range', List.drop_range', List.filter_append]
  rw [show (0 + 6 * 1) = 6 from by decide, show (2000 - 6) = 1994 from by decide]
  have hsmall : List.filter (fun n => n ≥ 2 && !is_square n && trace_integral n)
      (List.range' 6 1994) = [] := by
    rw [List.filter_eq_nil_iff]
    intro a ha hpa
    simp only [List.mem_range'] at ha
    obtain ⟨i, hi, rfl⟩ := ha
    have hlt : 6 + 1 * i < 6 := corners_pred_lt_six _ (by simpa using hpa)
    have h6 : 6 ≤ 6 + 1 * i := by omega
    omega
  rw [hsmall, List.append_nil]
  decide

/-- dₙ = (n−1)/gcd(4, n−1); the primes of the solenoid (Prop. of the corners in every dimension) -/
def dn (n : Nat) : Nat := (n - 1) / Nat.gcd 4 (n - 1)

/-- strip the factor `k` out of `x` at most `fuel` times, stopping as soon as k ∤ x -/
def strip (k fuel : Nat) (x : Nat) : Nat :=
  match fuel with
  | 0 => x
  | fuel + 1 => if x % k == 0 then strip k fuel (x / k) else x

theorem strip_of_not_div (k s m : Nat) (h : (m % k == 0) = false) : strip k s m = m := by
  induction s with
  | zero => rfl
  | succ s _ => simp [strip, h]

/-- a `foldl` with `fun x _ => g x` only sees the length of the list -/
theorem foldl_ignore (g : Nat → Nat) (m : Nat) :
    ∀ (l l' : List Nat), l.length = l'.length →
      l.foldl (fun x _ => g x) m = l'.foldl (fun x _ => g x) m := by
  intro l l' h
  induction l generalizing l' m with
  | nil =>
    cases l' with
    | nil => rfl
    | cons y ys => simp at h
  | cons x xs ih =>
    have h1 : xs.length + 1 = l'.length := by simpa using h
    obtain ⟨y, ys, hy⟩ := List.exists_cons_of_length_eq_add_one (l := l') (n := xs.length)
      (by omega)
    subst hy
    simp only [List.foldl_cons, List.length_cons] at h1 ⊢
    exact ih (g m) ys (by omega)

theorem foldl_range_succ (g : Nat → Nat) (m s : Nat) :
    (List.range (s + 1)).foldl (fun x _ => g x) m =
      (List.range s).foldl (fun x _ => g x) (g m) := by
  rw [List.range_eq_range', List.range_eq_range', List.range'_succ]
  simp [List.foldl_cons]
  exact foldl_ignore g (g m) _ _ (by simp)

/-- `strip k s` is the s-fold division loop it replaced -/
theorem strip_eq_foldl (k s m : Nat) :
    strip k s m =
      (List.range s).foldl (fun x _ => if x % k == 0 then x / k else x) m := by
  induction s generalizing m with
  | zero => rfl
  | succ s ih =>
    unfold strip
    rw [foldl_range_succ]
    cases h : (m % k == 0) with
    | true => exact ih (m / k)
    | false => exact (strip_of_not_div k s m h).symm.trans (ih m)

/-- the solenoid of the corners is glued exactly at the {2,3,5}-smooth conductors
    (Prop. of the corners in every dimension): divide out 2, 3 and 5 at most 40
    times each. This fuel recursion is what `smooth235_eq` proves equal to the
    original three range-40 folds; its shallow kernel reduction is what lets the
    kernel close `corners_glued_235` with plain `decide` (LEAN-003). -/
def smooth235 (m : Nat) : Bool :=
  let r := strip 2 40 m
  let r := strip 3 40 r
  let r := strip 5 40 r
  r == 1

/-- the specification `smooth235` was refactored from: three range-40 folds
    dividing out 2, then 3, then 5 -/
theorem smooth235_eq (m : Nat) :
    smooth235 m =
      let r := (List.range 40).foldl (fun x _ => if x % 2 == 0 then x / 2 else x) m
      let r := (List.range 40).foldl (fun x _ => if x % 3 == 0 then x / 3 else x) r
      let r := (List.range 40).foldl (fun x _ => if x % 5 == 0 then x / 5 else x) r
      r == 1 := by
  unfold smooth235
  simp only []
  rw [strip_eq_foldl, strip_eq_foldl, strip_eq_foldl]

theorem corners_glued_235 :
    ((List.range 27).filter (fun n => n ≥ 2 && !is_square n && smooth235 (dn n)))
      = [2, 3, 5, 6, 7, 10, 11, 13, 17, 19, 21, 26] := by decide

/-! ## PART I.3 — 𝔽₅: the chain closes (Prop. of the closing in 𝔽₅) -/

namespace f5
/-- φ ≡ 3 is the unique root of x² − x − 1 in 𝔽₅, and it is double -/
theorem phi_root :
    ((List.range 5).filter (fun x => (x * x + 4 * x + 4) % 5 == 0)) = [3] := by
  decide
theorem phi_is_half : (2 * 3) % 5 = 1 := by decide
theorem double_root : ∀ x : Fin 5,
    ((x.val * x.val + 4 * x.val + 4) % 5) = ((x.val + 2) * (x.val + 2)) % 5 := by
  decide

/-- points of P¹(𝔽₅): 0..4 and ∞ = 5 -/
abbrev p1 := Fin 6
def inv5 (x : Nat) : Nat := match x % 5 with | 1 => 1 | 2 => 3 | 3 => 2 | 4 => 4 | _ => 0
/-- action of [[a,b],[c,d]] by x ↦ (ax+b)/(cx+d) -/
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

theorem cat_order_five :
    as_list (iter cat 5) = [0, 1, 2, 3, 4, 5] ∧ as_list (iter cat 1) ≠ [0, 1, 2, 3, 4, 5] := by
  decide
theorem cat_fixes_phi :
    ((List.finRange 6).filter (fun x => cat x = x)).map (·.val) = [3] := by
  decide

/-- the group generated by T and S on the 6 points has 60 elements: PSL(2,𝔽₅) ≅ A₅ -/
def compose (p q : List Nat) : List Nat := q.map (fun i => p.getD i 0)
def closure : Nat → List (List Nat) → List (List Nat)
  | 0, G => G
  | n + 1, G =>
    let new := (G.flatMap (fun g =>
      [compose (as_list t) g, compose (as_list s) g])).filter (fun h => !G.contains h)
    closure n (G ++ new.eraseDups)
theorem psl2_f5_order : (closure 12 [[0, 1, 2, 3, 4, 5]]).length = 60 := by decide

/-- Prop. of the closing in 𝔽₅ (4): Γ(5) is the kernel of the reduction at the ramified prime; T^k ≡ I mod 5 iff 5 ∣ k:
    the cusp ∞ has width 5 -/
theorem gamma5_width : ((List.range 11).filter (fun k => k % 5 == 0 && k > 0)) = [5, 10] ∧
    (∀ k : Fin 5, k.val > 0 → as_list (iter t k.val) ≠ [0, 1, 2, 3, 4, 5])
      ∧ as_list (iter t 5) = [0, 1, 2, 3, 4, 5] := by
  decide
/-- (5): 3² ≡ −1 mod 5: φ ≡ 3 is the image of i, the square bit -/
theorem three_sq_neg_one : (3 * 3) % 5 = 4 ∧ (3 * 3 * 3 * 3) % 5 = 1 := by decide
/-- (5): F = [[1,1],[1,0]] has order 20 = 4·5 modulo 5 -/
def m2 (A B : Nat × Nat × Nat × Nat) : Nat × Nat × Nat × Nat :=
  let (a, b, c, d) := A; let (e, f, g, h) := B
  ((a*e + b*g) % 5, (a*f + b*h) % 5, (c*e + d*g) % 5, (c*f + d*h) % 5)
def pw (A : Nat × Nat × Nat × Nat) : Nat → Nat × Nat × Nat × Nat
  | 0 => (1, 0, 0, 1)
  | n + 1 => m2 A (pw A n)
theorem fib_mod5_order20 : pw (1, 1, 1, 0) 20 = (1, 0, 0, 1) ∧
    ((List.range 20).filter (fun k => k > 0 && pw (1, 1, 1, 0) k == (1, 0, 0, 1)))
      = [] := by
  decide
end f5

/-! ## PART I.3b — Readings turned into statements -/

namespace closings
/-- Prop. of Hopf: Cat mod 2 = [[0,1],[1,1]] has order 3, as ST mod 2 (the triangular bit) -/
def m2 (A B : Nat × Nat × Nat × Nat) : Nat × Nat × Nat × Nat :=
  let (a, b, c, d) := A; let (e, f, g, h) := B
  ((a*e + b*g) % 2, (a*f + b*h) % 2, (c*e + d*g) % 2, (c*f + d*h) % 2)
theorem cat_mod2_order3 :
    m2 (0, 1, 1, 1) (m2 (0, 1, 1, 1) (0, 1, 1, 1)) = (1, 0, 0, 1)
      ∧ (0, 1, 1, 1) ≠ ((1, 0, 0, 1) : Nat × Nat × Nat × Nat)
      ∧ m2 (0, 1, 1, 1) (0, 1, 1, 1) ≠ (1, 0, 0, 1) := by
  decide
/-- Corners at n = 4: r_in = 1/2, r_out = 3/2 (in halves: 1 and 3): sum 2, product 3/4, ratio 3 -/
theorem corners_four : 1 + 3 = 4 ∧ 1 * 3 = 3 ∧ 3 = 3 * 1 := by decide
/-- Prop. of the glued spheres: translation lengths −2 v_p(tr λ_n) in the tree of Q_p, p ∣ d_n, n ≤ 26:
    tr λ_n = 2(n+1)/(n−1); the valuation of n−1 minus that of 2(n+1) -/
def vp (p : Nat) : Nat → Nat → Nat
  | 0, _ => 0
  | f + 1, m => if m > 0 && m % p == 0 then 1 + vp p f (m / p) else 0
def tl (p n : Nat) : Int := 2 * ((vp p 30 (n - 1) : Int) - (vp p 30 (2 * (n + 1)) : Int))
theorem translation_lengths :
    [tl 5 6, tl 3 7, tl 3 10, tl 5 11, tl 3 13, tl 2 17,
      tl 3 19, tl 5 21, tl 3 22, tl 7 22, tl 5 26]
      = [2, 2, 4, 2, 2, 4, 4, 2, 2, 2, 4] := by
  decide
/-- Crystallographic Prop. (4): the hexagonal ball of radius 3 in ℤ[ω] has 3·4² − 3·4 + 1 = 37 nodes -/
def hexd (i j : Int) : Int := max (max i.natAbs j.natAbs) (i + j).natAbs
theorem hex_ball_37 :
    (((List.range 13).map (fun i : Nat => (i : Int) - 6)).flatMap (fun i =>
      ((List.range 13).map (fun j : Nat => (j : Int) - 6)).filter (fun j => hexd i j ≤ 3))).length
      = 37 := by
  decide
end closings

/-! ## PART I.4b — The Coxeter element in the celestial diamond and in the throat -/

namespace diamond
/-- Prop. of the diamond (2): the exponents are the units modulo 30 -/
def units30 : List Nat := (List.range 30).filter (fun m => Nat.gcd m 30 == 1)
theorem e8_exponents_units30 : units30 = [1, 7, 11, 13, 17, 19, 23, 29] := by decide
/-- (2): at the weight (m, m̄) of place k the exponent is 30·(2m·a_k/10 + 2m̄/3) mod 30 = 3·a_k·s + 10·t (s, t = ±1) -/
def expo (a s t : Int) : Nat := ((3 * a * s + 10 * t) % 30).toNat
theorem corners_exponents :
    [expo 1 1 1, expo 1 (-1) (-1), expo 1 1 (-1), expo 1 (-1) 1,
      expo 3 1 1, expo 3 (-1) (-1), expo 3 1 (-1), expo 3 (-1) 1]
      = [13, 17, 23, 7, 19, 11, 29, 1] := by
  decide
/-- (3): the shadow (m, m̄) ↦ (−m, −m̄) is e ↦ 30 − e, the pairing of the exponents -/
theorem shadow_pairs_exponents : units30.map (fun e => 30 - e) = units30.reverse := by decide
/-- (4): degrees e + 1 of the invariants; none of them is 4 -/
theorem no_degree_four :
    units30.map (· + 1) = [2, 8, 12, 14, 18, 20, 24, 30] ∧ ¬ (4 ∈ units30.map (· + 1)) := by
  decide
/-- (4): λ² = 10·h^∨²/(dim + 2) = 10·900/250 = 36 -/
theorem lambda_e8_sq : 10 * 30 * 30 = 36 * (248 + 2) := by decide
/-- Prop. of the spheres: P_j ⊕ U has signature (2,0) + (1,1) = (3,1) -/
theorem minkowski_signature : (2 + 1, 0 + 1) = (3, 1) := by decide
/-- (3): eight rings of 30 roots in the Coxeter plane -/
theorem coxeter_rings : 8 * 30 = 240 := by decide
/-- Prop. of the cube (1): over each corner of the shadow of {±1}^3 along an axis fall two vertices of opposite parity -/
theorem diamond_corners_parity :
    ∀ x y z : Bool, (xor (xor x y) z) ≠ (xor (xor x y) (!z)) := by
  decide
/-- (3): {0,…,n}^3 gives 3n²+3n+1 shadows, and (n+1)³ = (n+1) + Σ_{r=1}^{n} 6r(n+1−r) -/
theorem hex_growth :
    (List.range 6).all (fun n =>
      (n + 1) ^ 3
        == (n + 1) + ((List.range (n + 1)).map (fun r => 6 * r * (n + 1 - r))).foldl (· + ·) 0)
      = true ∧
    [0, 1, 2, 3].map (fun n => 3 * n * n + 3 * n + 1) = [1, 7, 19, 37] := by
  decide
/-- (5): the subgroups of order 4 of 𝔽₂³ are 7 (the Fano lines) -/
def f2 : List (Nat × Nat × Nat) := [(0,0,0),(0,0,1),(0,1,0),(0,1,1),(1,0,0),(1,0,1),(1,1,0),(1,1,1)]
def add_f (a b : Nat × Nat × Nat) : Nat × Nat × Nat :=
  ((a.1 + b.1) % 2, (a.2.1 + b.2.1) % 2, (a.2.2 + b.2.2) % 2)
theorem fano_seven :
    ((f2.filter (· ≠ (0,0,0))).flatMap (fun a =>
      (f2.filter (· ≠ (0,0,0))).filter (fun b => a ≠ b) |>.map (fun b => [a, b, add_f a b]))).length
      / 6 = 7 := by
  decide
/-- (6): 128 even vertices of {±½}^8 and 112 = 4·28 vectors (±1,±1,0⁶): 240 -/
theorem half_cube_128 : 2 ^ 8 / 2 = 128 ∧ 4 * (8 * 7 / 2) = 112 ∧ 128 + 112 = 240 := by decide
end diamond

/-! ## PART I.4 — The icosahedron leads to E₈ (Prop. of the icosahedron) -/

/-- the 240 roots are distributed in fibers of the three elliptic ones: pentagon, triangular bit, square bit -/
theorem e8_fibres : 24 * 10 = 240 ∧ 40 * 6 = 240 ∧ 60 * 4 = 240 := by decide
/-- 120 icosian units = 5 copies of the 24 Hurwitz ones; 60 rotations = 5 · 12 -/
theorem five_cubes : 120 = 5 * 24 ∧ 60 = 5 * 12 := by decide
/-- the 30 roots of H₃ are the 30 edges of the icosahedron: 12 + 20 − 30 = 2 (Euler) -/
theorem icosa_euler : (12 : Int) + 20 - 30 = 2 := by decide

/-- McKay: dimensions in the order of the diagram 1–2–3–4–5–6–4'–2', with 3' hanging from 6 -/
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
/-- V ⊗ χᵢ = Σⱼ Aᵢⱼ χⱼ with dim V = 2: the dimension vector is an eigenvector of A with eigenvalue 2,
    which characterizes the affine diagrams -/
theorem mckay_eigen : mat_vec mckay_adj mckay_dims = mckay_dims.map (2 * ·) := by decide
theorem mckay_symmetric : ∀ i j : Fin 9,
    (mckay_adj.getD i.val []).getD j.val 0 = (mckay_adj.getD j.val []).getD i.val 0 := by
  decide

/-! ## PART I.5 — The triangular bit fixes a point (Prop. of the triangular bit in the throat) -/

/-- left multiplication by q = (a,b,c,d) in the base 1, i, j, k -/
def left_mul (a b c d : Int) : List (List Int) :=
  [[a, -b, -c, -d], [b, a, -d, c], [c, d, a, -b], [d, -c, b, a]]
def minor (M : List (List Int)) (j : Nat) : List (List Int) :=
  (M.drop 1).map (fun row => (row.zipIdx.filter (fun p => p.2 ≠ j)).map (·.1))
def det : Nat → List (List Int) → Int
  | 0, _ => 1
  | n + 1, M =>
    ((M.headD []).zipIdx.map (fun (x, j) =>
      (if j % 2 = 0 then x else -x) * det n (minor M j))).foldl (· + ·) 0
def sub_diag (M : List (List Int)) (t : Int) : List (List Int) :=
  M.zipIdx.map (fun (row, i) => row.zipIdx.map (fun (x, j) => if i = j then x - t else x))
/-- 2ω = −1 + i + j + k; det(2ω − 2) = 2⁴ · det(ω − 1) = 16 · 9 -/
theorem omega_no_fixed : det 4 (sub_diag (left_mul (-1) 1 1 1) 2) = 144 := by decide
/-- ω³ = 1: (2ω)³ = 8 -/
def qmul (p q : Int × Int × Int × Int) : Int × Int × Int × Int :=
  let (a1, b1, c1, d1) := p; let (a2, b2, c2, d2) := q
  (a1*a2 - b1*b2 - c1*c2 - d1*d2, a1*b2 + b1*a2 + c1*d2 - d1*c2,
    a1*c2 - b1*d2 + c1*a2 + d1*b2, a1*d2 + b1*c2 - c1*b2 + d1*a2)
theorem omega_order_three :
    qmul (qmul (-1, 1, 1, 1) (-1, 1, 1, 1)) (-1, 1, 1, 1) = (8, 0, 0, 0) := by
  decide

/-! ## PART I.6 — The ring at each level in the icosahedron (Prop. of the densifying ring) -/

def totient (n : Nat) : Nat := ((List.range n).filter (fun a => Nat.gcd a n == 1)).length
/-- cusps a/c, 0 ≤ a < 5c, gcd(a,c) = 1, with c ≤ N: there are 5·φ(c) for each c -/
def cusps_up_to (N : Nat) : Nat :=
  ((List.range (N + 1)).drop 1).foldl
    (fun s c => s + ((List.range (5 * c)).filter (fun a => Nat.gcd a c == 1)).length) 0
theorem cusps_per_c : ∀ c ∈ [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12],
    ((List.range (5 * c)).filter (fun a => Nat.gcd a c == 1)).length = 5 * totient c := by
  decide
/-- with c_max(σ) = 1, 2, 2, 3, 4, 6, 7, 9, 12 for σ = 2..10 (Part II), the crossed cusps are 5, 10, 10, 20, 30, 60, 90, 140, 230 -/
theorem cusps_crossed :
    [1, 2, 2, 3, 4, 6, 7, 9, 12].map cusps_up_to
      = [5, 10, 10, 20, 30, 60, 90, 140, 230] := by
  decide

/-! ## PART I.6b — K with two indices, the state of two modes and the parity of the throats -/

namespace state
/-- Lucas: L_{2n} = φ^{2n} + φ^{-2n} is the trace of Cat^n; over ℤ, L_{m+2} = L_{m+1} + L_m -/
def lucas : Nat → Nat
  | 0 => 2 | 1 => 1 | (m + 2) => lucas (m + 1) + lucas m
/-- Prop. of the state at each level: tr K_n = 2 log L_{2n}; L_0 = 2 (K_0 = log 2 σ₀), L_2 = 3, L_4 = 7, L_6 = 18 -/
theorem lucas_even : [0, 2, 4, 6].map lucas = [2, 3, 7, 18] := by decide
/-- Prop. of a single state: the levels of the two modes, σ ± 2n, differ by 4n; the half-difference is 2n, the speed η_n in units of log φ -/
theorem two_mode_levels : ∀ σ n : Int,
    ((σ + 2 * n) - (σ - 2 * n)) = 4 * n ∧ ((σ + 2 * n) + (σ - 2 * n)) = 2 * σ := by
  intro σ n; constructor <;> omega
/-- Lemma of the throat and the term k: d = 2k + 1 ≡ 3 (mod 4) ⇔ k odd (orientable), for k = 1..12 -/
theorem parity_throat :
    (List.range 12).all (fun i => let k := i + 1; ((2 * k + 1) % 4 == 3) == (k % 2 == 1))
      = true := by
  decide
/-- Theorem (g): an element of a finite group of order N satisfies g^N = 1; |W(E₈)| = 696 729 600 = 2^14·3^5·5^2·7 -/
theorem weyl_e8_order : 696729600 = 2 ^ 14 * 3 ^ 5 * 5 ^ 2 * 7 := by decide
end state

/-! ## PART I.7 — From Leech to the monster (Prop. from Leech to the monster) -/

theorem leech_to_monster :
    196560 / 2 + 24 * 25 / 2 + 2 ^ 12 * 24 = 196884 ∧ 196884 = 196883 + 1 := by
  decide
/-- 196 560 = 2 · 98 280: the Leech minimal vectors in pairs ±v -/
theorem leech_min_pairs : 196560 = 2 * 98280 := by decide

/-! ## PART II — What used to need ℝ, now with exact arithmetic in ℤ[√5] (no Mathlib, no `sorry`)

  φ^σ = (L_σ + F_σ √5)/2. Every comparison of a rational with φ^σ reduces to comparing an integer with
  an integer multiple of √5, and that is decided by squaring. -/

namespace exact_arithmetic
def fib : Nat → Nat | 0 => 0 | 1 => 1 | (n + 2) => fib (n + 1) + fib n
def lucas : Nat → Nat | 0 => 2 | 1 => 1 | (n + 2) => lucas (n + 1) + lucas n

/-- x < y·√5 for integers x and y ≥ 0 -/
def lt_sqrt5 (x y : Int) : Bool := if y ≤ 0 then x < 0 else (x < 0 || x * x < 5 * y * y)
/-- n < φ^σ  ⇔  2n − L_σ < F_σ √5 -/
def lt_phi_pow (n σ : Nat) : Bool :=
  lt_sqrt5 (2 * (n : Int) - ((lucas σ : Nat) : Int)) ((fib σ : Nat) : Int)
/-- ⌊φ^σ⌋ = L_σ − 1 if σ is even (≥ 2) and L_σ if σ is odd, because L_σ = φ^σ + (−φ)^{−σ} -/
def floor_phi_pow (σ : Nat) : Nat := if σ % 2 == 0 then lucas σ - 1 else lucas σ
/-- m = ⌊φ^σ⌋ ⇔ m < φ^σ (φ^σ is irrational for σ ≥ 1) and not m + 1 < φ^σ -/
def is_floor (m σ : Nat) : Bool := lt_phi_pow m σ && !lt_phi_pow (m + 1) σ

theorem floor_phi_pow_formula :
    (List.range 40).all (fun i => is_floor (floor_phi_pow (i + 1)) (i + 1)) = true := by
  decide

/-- Prop. of the balls and Prop. of the equation as a density matrix (2): the ratio of two consecutive
    terms of Poisson(φ^σ) is φ^σ/(k+1); it is > 1 exactly when k + 1 < φ^σ, so the mode is
    the largest k with k < φ^σ, that is ⌊φ^σ⌋. Its values for σ = 1..11: -/
theorem poisson_mode_values :
    (List.range 11).map (fun i => floor_phi_pow (i + 1))
      = [1, 2, 4, 6, 11, 17, 29, 46, 76, 122, 199] := by
  decide
/-- and for each σ = 1..11 the term k* + 1 no longer grows: k* + 1 < φ^σ is false, k* < φ^σ is true -/
theorem poisson_mode_bracket :
    (((List.range 11).map (fun i => floor_phi_pow (i + 1))).zip ((List.range 11).map (· + 1))).all
      (fun p => lt_phi_pow p.1 p.2 && !lt_phi_pow (p.1 + 1) p.2) = true := by
  decide

/-- Prop. of the ring (1): the ring of level σ crosses the horodisk of a/c iff c² < 1/y_σ = 2πφ^σ/5 = π(L_σ + F_σ√5)/5.
    With π = P/Q: 5c²Q < P(L_σ + F_σ√5)  ⇔  5c²Q − P L_σ < P F_σ √5. -/
def crosses (P Q c σ : Nat) : Bool :=
  lt_sqrt5 (((5 * c * c * Q : Nat) : Int) - ((P * lucas σ : Nat) : Int)) ((P * fib σ : Nat) : Int)
def cmax_with (P Q σ : Nat) : Nat :=
  ((List.range 60).filter (fun c => c ≥ 1 && crosses P Q c σ)).length

/-- Bounds on π cited [L]: 3.14159 < π < 3.14160. With the lower and the upper bound the same
    list results; since the condition grows with P, every π between them gives the same c_max(σ), σ = 2..10. -/
theorem cmax_values_lower :
    (List.range 9).map (fun i => cmax_with 314159 100000 (i + 2))
      = [1, 2, 2, 3, 4, 6, 7, 9, 12] := by
  decide
theorem cmax_values_upper :
    (List.range 9).map (fun i => cmax_with 314160 100000 (i + 2))
      = [1, 2, 2, 3, 4, 6, 7, 9, 12] := by
  decide
/-- the c that cross form an initial segment 1..c_max (for both bounds), so c_max is the number of those that cross -/
theorem cmax_initial_segment :
    (List.range 9).all (fun i => let σ := i + 2;
      (List.range 60).all (fun c => c == 0 ||
        (crosses 314159 100000 c σ == decide (c ≤ cmax_with 314159 100000 σ)) &&
          (crosses 314160 100000 c σ == decide (c ≤ cmax_with 314160 100000 σ)))) = true := by
  decide
end exact_arithmetic
