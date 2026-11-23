import LightBridges
import LightBridges.ScalarOptics
import MatterGas
import VOTKP.Smith

set_option autoImplicit false
noncomputable section

/-!
# The seam theorems, formalized

Every statement here is one of the joins found in the fit audit. Each carries the paper claim it
formalizes. Compiled with Lean 4.35.0 against Mathlib, and against the three prebuilt sibling
libraries (Light, MatterGas, VOTKP) by LEAN_PATH; see build.sh.
-/

namespace Fit
/-- Light's Smith-chart power is the squared complex norm of the Möbius response. -/
theorem smithPower_eq_normSq (x y : ℝ) :
    LightBridges.smithPower x y
      = Complex.normSq (((x : ℂ) + Complex.I * y - 1) / ((x : ℂ) + Complex.I * y + 1)) := by
  rw [Complex.normSq_div]
  simp only [LightBridges.smithPower, Complex.normSq_apply, Complex.sub_re,
    Complex.add_re, Complex.ofReal_re, Complex.mul_re, Complex.I_re, Complex.I_im,
    Complex.one_re, Complex.one_im, Complex.ofReal_im, zero_mul, one_mul, sub_zero,
    Complex.sub_im, Complex.add_im,
    Complex.mul_im, zero_add, add_zero]
  ring

/-- Away from the pole, the response has norm below one exactly in the open right half-plane. -/
theorem gamma_norm_lt_one_iff (z : ℂ) (hz : z ≠ -1) :
    ‖(z - 1) / (z + 1)‖ < 1 ↔ 0 < z.re := by
  have hden : z + 1 ≠ 0 := by
    intro h
    exact hz (add_eq_zero_iff_eq_neg.mp h)
  rw [Complex.norm_div, div_lt_one (norm_pos_iff.mpr hden)]
  rw [← (sq_lt_sq₀ (norm_nonneg (z - 1)) (norm_nonneg (z + 1)))]
  simp only [Complex.sq_norm, Complex.normSq_apply, Complex.sub_re, Complex.add_re,
    Complex.one_re, Complex.sub_im, Complex.add_im, Complex.one_im, sub_zero, add_zero]
  constructor <;> intro h <;> nlinarith

/-- Away from the pole, the response lies on the unit circle exactly on the imaginary axis. -/
theorem gamma_norm_eq_one_iff (z : ℂ) (hz : z ≠ -1) :
    ‖(z - 1) / (z + 1)‖ = 1 ↔ z.re = 0 := by
  have hden : z + 1 ≠ 0 := by
    intro h
    exact hz (add_eq_zero_iff_eq_neg.mp h)
  rw [Complex.norm_div, div_eq_one_iff_eq (norm_ne_zero_iff.mpr hden)]
  rw [← (sq_eq_sq₀ (norm_nonneg (z - 1)) (norm_nonneg (z + 1)))]
  simp only [Complex.sq_norm, Complex.normSq_apply, Complex.sub_re, Complex.add_re,
    Complex.one_re, Complex.sub_im, Complex.add_im, Complex.one_im, sub_zero, add_zero]
  constructor <;> intro h <;> nlinarith



/-- The MatterGas Cayley coordinate, squared, is Light's zero-imaginary-part
Smith power.  No positivity of `b` is needed; when `b = -a`, both divisions
have denominator zero and hence both sides vanish. -/
theorem gamma_sq_eq_smithPower (a b : ℝ) (ha : 0 < a) :
    MatterGas.gamma a b ^ 2 = LightBridges.smithPower (b / a) 0 := by
  have ha0 : a ≠ 0 := ne_of_gt ha
  by_cases hba : b + a = 0
  · have hb : b = -a := by linarith
    subst b
    simp [MatterGas.gamma, LightBridges.smithPower, ha0]
  · unfold MatterGas.gamma LightBridges.smithPower
    field_simp [ha0, hba]
    ring

/-- On the common strict-threshold domain, the Light and MatterGas census
characters literally prove the same proposition, with the two sides reversed. -/
theorem census_threshold_dictionary (nu eps : ℝ) (he : eps < (1 : ℝ) / 2) :
    LightBridges.transition_window_iff_weight eps nu he.le =
      (MatterGas.census_threshold_iff nu eps he).symm := by
  rfl

/-- MatterGas's strict hypothesis can consequently be relaxed to Light's
non-strict one, including `eps = 1/2`.  This is an extension under a new name,
not a change to either source theorem. -/
theorem census_threshold_iff_of_le (nu eps : ℝ) (he : eps ≤ (1 : ℝ) / 2) :
    eps * (1 - eps) ≤ nu * (1 - nu) ↔ eps ≤ nu ∧ nu ≤ 1 - eps :=
  (LightBridges.transition_window_iff_weight eps nu he).symm






/-! ## Batch B — the exit line (MTOD §6.2, Prop. 3) -/

/-- The quadratic obtained by expanding the opened-chain exit condition. -/
theorem exit_quadratic (u v : ℝ) :
    (v^2 + 1 - u^2)^2 - 4*v^2 = u^4 ↔
      v^4 - 2*(1+u^2)*v^2 + (1 - 2*u^2) = 0 := by
  constructor <;> intro h <;> nlinarith [h]

private lemma exit_two_mul_sq_lt_one (u : ℝ) (hu0 : 0 < u)
    (hu : u < 1 / Real.sqrt 2) : 2 * u^2 < 1 := by
  have hs : 0 < Real.sqrt 2 := Real.sqrt_pos.2 (by norm_num)
  have hu' : u * Real.sqrt 2 < 1 := (lt_div_iff₀ hs).mp hu
  have hp : 0 < 1 + u * Real.sqrt 2 := by
    have h : 0 < u * Real.sqrt 2 := mul_pos hu0 hs
    linarith
  have hprod := mul_pos (sub_pos.mpr hu') hp
  have hsquare : (Real.sqrt 2)^2 = 2 := Real.sq_sqrt (by norm_num)
  have hid : (1 - u * Real.sqrt 2) * (1 + u * Real.sqrt 2) =
      1 - 2 * u^2 := by
    calc
      (1 - u * Real.sqrt 2) * (1 + u * Real.sqrt 2) =
          1 - u^2 * (Real.sqrt 2)^2 := by ring
      _ = 1 - 2 * u^2 := by rw [hsquare]; ring
  rw [hid] at hprod
  linarith

private lemma exit_radicand_pos (u : ℝ) (hu0 : 0 < u)
    (hu : u < 1 / Real.sqrt 2) :
    0 < 1 + u^2 - u * Real.sqrt (u^2 + 4) := by
  let s : ℝ := Real.sqrt (u^2 + 4)
  have hs : s^2 = u^2 + 4 := by
    dsimp [s]
    exact Real.sq_sqrt (by positivity)
  have hs0 : 0 ≤ s := Real.sqrt_nonneg _
  have htwo : 2 * u^2 < 1 := exit_two_mul_sq_lt_one u hu0 hu
  have hfactor : (1 + u^2 - u * s) * (1 + u^2 + u * s) = 1 - 2 * u^2 := by
    calc
      (1 + u^2 - u * s) * (1 + u^2 + u * s) =
          (1 + u^2)^2 - u^2 * s^2 := by ring
      _ = 1 - 2 * u^2 := by rw [hs]; ring
  have hprod : 0 < (1 + u^2 - u * s) * (1 + u^2 + u * s) := by
    rw [hfactor]
    linarith
  have hp : 0 ≤ 1 + u^2 + u * s := by
    have h : 0 ≤ u * s := mul_nonneg hu0.le hs0
    nlinarith [sq_nonneg u]
  have hA : 0 < 1 + u^2 - u * s := pos_of_mul_pos_left hprod hp
  simpa [s] using hA

/-- The smaller closed-form root satisfies the exit equation. -/
theorem exit_closed_form (u : ℝ) (hu0 : 0 < u) (hu : u < 1 / Real.sqrt 2) :
    let v := Real.sqrt (1 + u^2 - u * Real.sqrt (u^2 + 4))
    (v^2 + 1 - u^2)^2 - 4*v^2 = u^4 := by
  dsimp only
  let s : ℝ := Real.sqrt (u^2 + 4)
  let A : ℝ := 1 + u^2 - u * s
  change ((Real.sqrt A)^2 + 1 - u^2)^2 - 4 * (Real.sqrt A)^2 = u^4
  have hs : s^2 = u^2 + 4 := by
    dsimp [s]
    exact Real.sq_sqrt (by positivity)
  have hA : 0 ≤ A := by
    have h := exit_radicand_pos u hu0 hu
    dsimp [A, s]
    exact h.le
  have hv : (Real.sqrt A)^2 = A := Real.sq_sqrt hA
  rw [hv]
  calc
    (A + 1 - u^2)^2 - 4 * A = u^2 * (s^2 - 4) := by
      dsimp [A]
      ring
    _ = u^4 := by rw [hs]; ring

/-- The closed-form exit is strictly below the critical value `1 - u`. -/
theorem exit_lt_critical (u : ℝ) (hu0 : 0 < u) (hu : u < 1 / Real.sqrt 2) :
    Real.sqrt (1 + u^2 - u * Real.sqrt (u^2 + 4)) < 1 - u := by
  let s : ℝ := Real.sqrt (u^2 + 4)
  let A : ℝ := 1 + u^2 - u * s
  change Real.sqrt A < 1 - u
  have hs : 0 < Real.sqrt 2 := Real.sqrt_pos.2 (by norm_num)
  have hs' : 1 < Real.sqrt 2 :=
    (Real.lt_sqrt (by norm_num : (0 : ℝ) ≤ 1)).2 (by norm_num)
  have hbound : 1 / Real.sqrt 2 < 1 :=
    (div_lt_iff₀ hs).2 (by simpa using hs')
  have h1u : 0 < 1 - u := by linarith
  apply (Real.sqrt_lt' h1u).2
  have hs_gt : 2 < s := by
    have h4 : (4 : ℝ) < u^2 + 4 := by nlinarith [sq_pos_of_pos hu0]
    have hlt := Real.sqrt_lt_sqrt (by norm_num : (0 : ℝ) ≤ 4) h4
    have hsqrt4 : Real.sqrt (4 : ℝ) = 2 := by
      rw [show (4 : ℝ) = 2^2 by norm_num]
      exact Real.sqrt_sq (by norm_num)
    rw [hsqrt4] at hlt
    exact hlt
  have hprod : 0 < u * (s - 2) := mul_pos hu0 (sub_pos.mpr hs_gt)
  dsimp [A]
  nlinarith [hprod]


/-! ## Batch E — the finite ladder inequalities (WPMK Prop. 5, Cor. 7; Light Cor. 4.8) -/

open scoped BigOperators

/-- The `(-2, 0)` Cauchy--Schwarz rung. -/
theorem ladder_cauchy {ι : Type*} [Fintype ι] (w t : ι → ℝ)
    (ht : ∀ i, 0 < t i) (hw : ∀ i, 0 ≤ w i) :
    (∑ i, w i / t i)^2 ≤ (∑ i, w i / t i^2) * (∑ i, w i) := by
  classical
  apply Finset.sum_sq_le_sum_mul_sum_of_sq_le_mul Finset.univ
  · intro i _
    exact div_nonneg (hw i) (sq_nonneg (t i))
  · intro i _
    exact hw i
  · intro i _
    have hti : t i ≠ 0 := (ht i).ne'
    field_simp
    rfl

/-- Algebraic combination of two Cauchy inequalities. -/
private theorem cube_of_two_cauchy {A B C S : ℝ}
    (hA : 0 < A) (h₁ : A^2 ≤ B * S) (h₂ : S^2 ≤ A * C) :
    A^3 ≤ B^2 * C := by
  have h₁' := pow_le_pow_left₀ (sq_nonneg A) h₁ 2
  have h₂' := mul_le_mul_of_nonneg_left h₂ (sq_nonneg B)
  nlinarith

/-- The finite-ground-row cube-root bound. -/
theorem alpha0_cube_bound {ι : Type*} [Fintype ι] (w t : ι → ℝ)
    (ht : ∀ i, 0 < t i) (hw : ∀ i, 0 ≤ w i) (hne : ∃ i, 0 < w i) :
    2 * (∑ i, w i / t i)
      ≤ 2 * (((∑ i, w i / t i^2)^2 * (∑ i, w i * t i)) ^ ((1:ℝ)/3)) := by
  classical
  let A : ℝ := ∑ i, w i / t i
  let B : ℝ := ∑ i, w i / t i^2
  let C : ℝ := ∑ i, w i * t i
  let S : ℝ := ∑ i, w i
  have hA : 0 < A := by
    obtain ⟨j, hj⟩ := hne
    exact Finset.sum_pos'
      (fun i _ => div_nonneg (hw i) (ht i).le)
      ⟨j, Finset.mem_univ j, div_pos hj (ht j)⟩
  have hB : 0 ≤ B := by
    exact Finset.sum_nonneg fun i _ => div_nonneg (hw i) (sq_nonneg (t i))
  have hC : 0 ≤ C := by
    exact Finset.sum_nonneg fun i _ => mul_nonneg (hw i) (ht i).le
  have h₁ : A^2 ≤ B * S := ladder_cauchy w t ht hw
  have h₂raw := ladder_cauchy (fun i => w i * t i) t ht
    (fun i => mul_nonneg (hw i) (ht i).le)
  have hsum₁ : (∑ i, w i * t i / t i) = S := by
    apply Finset.sum_congr rfl
    intro i _
    field_simp [(ht i).ne']
  have hsum₂ : (∑ i, w i * t i / t i^2) = A := by
    apply Finset.sum_congr rfl
    intro i _
    field_simp [(ht i).ne']
  have h₂ : S^2 ≤ A * C := by
    rw [hsum₁, hsum₂] at h₂raw
    exact h₂raw
  have hcube : A^3 ≤ B^2 * C := cube_of_two_cauchy hA h₁ h₂
  change 2 * A ≤ 2 * ((B^2 * C) ^ ((1 : ℝ) / 3))
  have hroot : A ≤ (B^2 * C) ^ ((1 : ℝ) / 3) := by
    rw [show (1 : ℝ) / 3 = (3 : ℝ)⁻¹ by norm_num,
      Real.le_rpow_inv_iff_of_pos hA.le (mul_nonneg (sq_nonneg B) hC)
        (by norm_num : (0 : ℝ) < 3)]
    norm_num [Real.rpow_natCast]
    exact hcube
  exact mul_le_mul_of_nonneg_left hroot (by norm_num : (0 : ℝ) ≤ 2)


/-! ## Batch C — the two books and the wall form (Atlas B189, B199) -/


/-!
Batch C: the two books and the wall form.

The specification states the three targets but omits its promised auxiliary
definitions.  The book definitions below are the finite real-entry forms of
E₋ = (1/8) ‖[H,H†]‖²_F and E₊ = (1/8) ‖H²-(H†)²‖²_F from the corpus.
For real matrices, transpose is the adjoint.  The definition of `q` is
one-half the trace form, equal on real matrices to one-half of the difference
of the Frobenius squares of the symmetric and skew-symmetric parts.
-/

/-- A real scalar edge, with its diagonal levels and skew coupling. -/
def edge (d1 d2 a : ℝ) : Matrix (Fin 2) (Fin 2) ℝ := !![d1, a; -a, d2]

/-- The connection book, written without a matrix-norm API. -/
def bookMinus (H : Matrix (Fin 2) (Fin 2) ℝ) : ℝ :=
  (1 / 8 : ℝ) * ∑ i, ∑ j, ((H * H.transpose - H.transpose * H) i j)^2

/-- The opposite book, written without a matrix-norm API. -/
def bookPlus (H : Matrix (Fin 2) (Fin 2) ℝ) : ℝ :=
  (1 / 8 : ℝ) * ∑ i, ∑ j, ((H * H - H.transpose * H.transpose) i j)^2

/-- The trace form on real two-by-two matrices. -/
def q (T : Matrix (Fin 2) (Fin 2) ℝ) : ℝ :=
  (1 / 2 : ℝ) * (T * T).trace

/-- C1. E⁻/E⁺ = Γ² on a scalar edge. -/
theorem books_ratio_scalar_edge (d1 d2 a : ℝ) (hsum : d1 + d2 ≠ 0) (ha : a ≠ 0) :
    bookMinus (edge d1 d2 a) / bookPlus (edge d1 d2 a) = ((d1 - d2) / (d1 + d2))^2 := by
  have hminus : bookMinus (edge d1 d2 a) = a^2 * (d1 - d2)^2 := by
    simp [bookMinus, edge, Matrix.mul_apply, Matrix.transpose_apply,
      Matrix.vecMul, dotProduct, Fin.sum_univ_two]
    ring
  have hplus : bookPlus (edge d1 d2 a) = a^2 * (d1 + d2)^2 := by
    simp [bookPlus, edge, Matrix.mul_apply, Matrix.transpose_apply, Fin.sum_univ_two]
    ring
  rw [hminus, hplus]
  field_simp

/-- C2. A traceless real two-by-two matrix satisfies T² = q(T)I. -/
theorem traceless_sq_eq_q_smul_one (T : Matrix (Fin 2) (Fin 2) ℝ)
    (htr : T 0 0 + T 1 1 = 0) : T * T = q T • (1 : Matrix (Fin 2) (Fin 2) ℝ) := by
  have h11 : T 1 1 = -T 0 0 := by linarith
  ext i j
  fin_cases i <;> fin_cases j <;>
    simp [q, Matrix.mul_apply, Matrix.trace, Fin.sum_univ_two, h11] <;> ring

/-- C3. On the traceless real two-by-two matrices, the wall is nilpotence. -/
theorem q_eq_zero_iff_sq_eq_zero (T : Matrix (Fin 2) (Fin 2) ℝ)
    (htr : T 0 0 + T 1 1 = 0) : q T = 0 ↔ T * T = 0 := by
  constructor
  · intro hq
    rw [traceless_sq_eq_q_smul_one T htr, hq, zero_smul]
  · intro hsq
    simp [q, hsq]

/-- Encoding check: the trace form is the symmetric/skew Frobenius-square difference. -/
theorem q_eq_half_symmetric_sub_skew (T : Matrix (Fin 2) (Fin 2) ℝ) :
    q T = (1 / 2 : ℝ) *
      ((∑ i, ∑ j, ((T i j + T j i) / 2)^2) -
        ∑ i, ∑ j, ((T i j - T j i) / 2)^2) := by
  simp [q, Matrix.mul_apply, Matrix.trace, Fin.sum_univ_two]
  ring


/-! ## Batch D — the explicit sign-wall chart (WPMK Thm 13 / Prop. 14, Atlas B124) -/

open scoped Matrix ComplexConjugate

/-- The explicit rank-one wall chart from WPMK Theorem 13 / Proposition 14. -/
noncomputable def wallChart (z w : ℂ) : Matrix (Fin 2) (Fin 2) ℂ :=
  (1 + z * w)⁻¹ • !![1, w; z, z * w]

/-- D1: the wall chart is idempotent wherever its denominator is nonzero. -/
theorem wallChart_idem (z w : ℂ) (h : 1 + z * w ≠ 0) :
    wallChart z w * wallChart z w = wallChart z w := by
  rw [wallChart, Matrix.smul_mul, Matrix.mul_smul, smul_smul]
  have hmat : (!![1, w; z, z * w] : Matrix (Fin 2) (Fin 2) ℂ) *
      !![1, w; z, z * w] = (1 + z * w) • !![1, w; z, z * w] := by
    ext i j
    fin_cases i <;> fin_cases j <;> simp [Matrix.mul_apply, Fin.sum_univ_two] <;> ring
  rw [hmat, smul_smul]
  field_simp

/-- D2: the wall chart has trace one wherever its denominator is nonzero. -/
theorem wallChart_trace (z w : ℂ) (h : 1 + z * w ≠ 0) :
    (wallChart z w).trace = 1 := by
  simp [wallChart, Matrix.trace, Fin.sum_univ_two]
  field_simp

/-- D3: self-adjointness on the stated parameter curve is equivalent to `y = 0`. -/
theorem wallChart_selfAdjoint_iff (x y : ℝ) (hy : |y| < 1/4) :
    (wallChart ((x:ℂ) + Complex.I*y) ((x:ℂ) + Complex.I*y^2))ᴴ
      = wallChart ((x:ℂ) + Complex.I*y) ((x:ℂ) + Complex.I*y^2) ↔ y = 0 := by
  constructor
  · intro hm
    -- The (0,0) entry says that `z*w` is real.
    have h00 := congrArg (fun M : Matrix (Fin 2) (Fin 2) ℂ => M 0 0) hm
    simp [wallChart, Matrix.conjTranspose_apply] at h00
    have h01 := congrArg (fun M : Matrix (Fin 2) (Fin 2) ℂ => M 0 1) hm
    simp [wallChart, Matrix.conjTranspose_apply] at h01
    have h00im := congrArg Complex.im h00
    simp [Complex.mul_im] at h00im
    simp only [← Complex.ofReal_pow, Complex.ofReal_re, Complex.ofReal_im] at h00im
    have hy' := abs_lt.mp hy
    have hy1 : (1 : ℝ) + y ≠ 0 := by linarith [hy'.1]
    have hxy : x * y * (1 + y) = 0 := by nlinarith [h00im]
    have hxy0 : x * y = 0 := (mul_eq_zero.mp hxy).resolve_right hy1
    by_cases hy0 : y = 0
    · exact hy0
    have hx : x = 0 := (mul_eq_zero.mp hxy0).resolve_right hy0
    subst x
    -- When `x = 0`, positivity of the real denominator lets us cancel it.
    have hquad : 0 < 1 + y + y^2 := by nlinarith [sq_nonneg (y + 1 / 2 : ℝ)]
    have hcubed : 0 < 1 - y^3 := by
      have hpos := mul_pos (show 0 < 1 - y by linarith [hy'.2]) hquad
      nlinarith
    have hd_ne : (1 : ℂ) + (((0 : ℝ) : ℂ) + Complex.I * (y : ℂ)) *
        (((0 : ℝ) : ℂ) + Complex.I * (y : ℂ)^2) ≠ 0 := by
      intro hd
      have hre := congrArg Complex.re hd
      simp [Complex.mul_re, ← Complex.ofReal_pow] at hre
      nlinarith
    have hd := congrArg (fun c : ℂ => 1 + c) h00
    rw [hd] at h01
    have hentries := mul_left_cancel₀ (inv_ne_zero hd_ne) h01
    have him := congrArg Complex.im hentries
    simp [← Complex.ofReal_pow] at him
    have hyprod : y * (1 + y) = 0 := by nlinarith
    exact (mul_eq_zero.mp hyprod).resolve_right hy1
  · rintro rfl
    ext i j
    fin_cases i <;> fin_cases j <;>
      simp [wallChart, Matrix.conjTranspose_apply]


/-- The derivative of `wallChart` along curves with `z' = u` and `w' = v`. -/
noncomputable def wallTangent (z w u v : ℂ) : Matrix (Fin 2) (Fin 2) ℂ :=
  ((1 + z * w)⁻¹)^2 • !![-(u*w + z*v), v - u*w^2; u - z^2*v, u*w + z*v]

lemma wallTangent_hasDerivAt {z w : ℝ → ℂ} {u v : ℂ} {x : ℝ}
    (hz : HasDerivAt z u x) (hw : HasDerivAt w v x)
    (h : 1 + z x * w x ≠ 0) :
    HasDerivAt (fun t => wallChart (z t) (w t))
      (wallTangent (z x) (w x) u v) x := by
  have hzw : HasDerivAt (fun t => z t * w t) (u * w x + z x * v) x := hz.mul hw
  have hd : HasDerivAt (fun t => 1 + z t * w t) (u * w x + z x * v) x := by
    convert (hasDerivAt_const x (1 : ℂ)).add hzw using 1 <;> simp
  have hdi := hd.inv h
  change HasDerivAt (fun t => (1 + z t * w t)⁻¹)
    (-(u * w x + z x * v) / (1 + z x * w x)^2) x at hdi
  change HasDerivAt (fun t i j => wallChart (z t) (w t) i j)
    (fun i j => wallTangent (z x) (w x) u v i j) x
  rw [hasDerivAt_pi]
  intro i
  rw [hasDerivAt_pi]
  intro j
  fin_cases i <;> fin_cases j
  · simp [wallChart, wallTangent]
    convert hdi using 1 <;> ring
  · simp [wallChart, wallTangent]
    convert hdi.mul hw using 1 <;> field_simp [h] <;> ring
  · simp [wallChart, wallTangent]
    convert hdi.mul hz using 1 <;> field_simp [h] <;> ring
  · simp [wallChart, wallTangent]
    convert hdi.mul hzw using 1 <;> field_simp [h] <;> ring

lemma wallTangent_trace_pair (z w u v u' v' : ℂ) (h : 1 + z*w ≠ 0) :
    (wallTangent z w u v * wallTangent z w u' v').trace =
      (u*v' + u'*v) / (1+z*w)^2 := by
  simp [wallTangent, Matrix.trace, Fin.sum_univ_two]
  field_simp [h]
  ring

lemma wall_hasDerivAt_z_x (y : ℝ) :
    HasDerivAt (fun x : ℝ => (x : ℂ) + Complex.I*y) 1 0 := by
  convert (Complex.ofRealCLM.hasDerivAt (x := (0 : ℝ))).add_const
    (Complex.I * (y : ℂ)) using 1 <;> simp

lemma wall_hasDerivAt_w_x (y : ℝ) :
    HasDerivAt (fun x : ℝ => (x : ℂ) + Complex.I*y^2) 1 0 := by
  convert (Complex.ofRealCLM.hasDerivAt (x := (0 : ℝ))).add_const
    (Complex.I * (y : ℂ)^2) using 1 <;> simp

lemma wall_hasDerivAt_z_y (y : ℝ) :
    HasDerivAt (fun t : ℝ => ((0 : ℝ) : ℂ) + Complex.I*t) Complex.I y := by
  convert (Complex.ofRealCLM.hasDerivAt (x := y)).const_mul Complex.I using 1 <;> simp

lemma wall_hasDerivAt_w_y (y : ℝ) :
    HasDerivAt (fun t : ℝ => ((0 : ℝ) : ℂ) + Complex.I*t^2)
      (2*Complex.I*(y : ℂ)) y := by
  convert ((Complex.ofRealCLM.hasDerivAt (x := y)).pow 2).const_mul Complex.I using 1 <;>
    simp [pow_two] <;> ring

noncomputable def wallDx (y : ℝ) : Matrix (Fin 2) (Fin 2) ℂ := fun i j =>
  deriv (fun x : ℝ => wallChart ((x : ℂ) + Complex.I*y)
    ((x : ℂ) + Complex.I*y^2) i j) 0

noncomputable def wallDy (y : ℝ) : Matrix (Fin 2) (Fin 2) ℂ := fun i j =>
  deriv (fun t : ℝ => wallChart (((0 : ℝ) : ℂ) + Complex.I*t)
    (((0 : ℝ) : ℂ) + Complex.I*t^2) i j) y

lemma wallDx_eq (y : ℝ)
    (hd : (1 : ℂ) + Complex.I*(y : ℂ) * (Complex.I*(y : ℂ)^2) ≠ 0) :
    wallDx y = wallTangent (Complex.I*y) (Complex.I*(y : ℂ)^2) 1 1 := by
  ext i j
  change deriv (fun x : ℝ => wallChart ((x : ℂ) + Complex.I*y)
    ((x : ℂ) + Complex.I*y^2) i j) 0 = _
  have hder := wallTangent_hasDerivAt (wall_hasDerivAt_z_x y) (wall_hasDerivAt_w_x y)
    (by simpa using hd)
  change HasDerivAt (fun (t : ℝ) i j => wallChart ((t : ℂ) + Complex.I*y)
    ((t : ℂ) + Complex.I*y^2) i j)
    (fun i j => wallTangent ((0 : ℂ) + Complex.I*y)
      ((0 : ℂ) + Complex.I*y^2) 1 1 i j) 0 at hder
  have heq := ((hasDerivAt_pi.mp (hasDerivAt_pi.mp hder i) j)).deriv
  convert heq using 1 <;> simp

lemma wallDy_eq (y : ℝ)
    (hd : (1 : ℂ) + Complex.I*(y : ℂ) * (Complex.I*(y : ℂ)^2) ≠ 0) :
    wallDy y = wallTangent (Complex.I*y) (Complex.I*(y : ℂ)^2)
      Complex.I (2*Complex.I*(y : ℂ)) := by
  ext i j
  change deriv (fun t : ℝ => wallChart (((0 : ℝ) : ℂ) + Complex.I*t)
    (((0 : ℝ) : ℂ) + Complex.I*t^2) i j) y = _
  have hder := wallTangent_hasDerivAt (wall_hasDerivAt_z_y y) (wall_hasDerivAt_w_y y)
    (by simpa using hd)
  simp only [Complex.ofReal_zero, zero_add] at hder
  change HasDerivAt (fun (t : ℝ) i j => wallChart (Complex.I*t) (Complex.I*t^2) i j)
    (fun i j => wallTangent (Complex.I*(y : ℂ)) (Complex.I*(y : ℂ)^2)
      Complex.I (2*Complex.I*(y : ℂ)) i j) y at hder
  simpa only [Complex.ofReal_zero, zero_add] using
    ((hasDerivAt_pi.mp (hasDerivAt_pi.mp hder i) j)).deriv

lemma wall_re_div_ofReal_sq (c : ℂ) (a : ℝ) :
    (c / (a : ℂ)^2).re = c.re / a^2 := by
  have h : c / (a : ℂ)^2 = c * (((a^2)⁻¹ : ℝ) : ℂ) := by
    simp [div_eq_mul_inv]
  rw [h]
  simp only [Complex.mul_re, Complex.ofReal_re, Complex.ofReal_im, mul_zero, sub_zero,
    div_eq_mul_inv]

noncomputable def wallMetric (y : ℝ) : Matrix (Fin 2) (Fin 2) ℝ :=
  !![(1/2 : ℝ) * (wallDx y * wallDx y).trace.re,
     (1/2 : ℝ) * (wallDx y * wallDy y).trace.re;
     (1/2 : ℝ) * (wallDy y * wallDx y).trace.re,
     (1/2 : ℝ) * (wallDy y * wallDy y).trace.re]

/-- D4: at `x = 0`, the real tangent trace form is the claimed diagonal metric. -/
theorem wallChart_metric_formula (y : ℝ) (hy : 1 - y^3 ≠ 0) :
    wallMetric y = ((1 - y^3)^2)⁻¹ • !![1, 0; 0, -2*y] := by
  have hdval : (1 : ℂ) + Complex.I*(y : ℂ) * (Complex.I*(y : ℂ)^2) =
      ((1 - y^3 : ℝ) : ℂ) := by
    apply Complex.ext <;> simp [← Complex.ofReal_pow] <;> ring
  have hd : (1 : ℂ) + Complex.I*(y : ℂ) * (Complex.I*(y : ℂ)^2) ≠ 0 := by
    rw [hdval]
    exact Complex.ofReal_ne_zero.mpr hy
  rw [wallMetric, wallDx_eq y hd, wallDy_eq y hd]
  have hxx := wallTangent_trace_pair (Complex.I*(y : ℂ)) (Complex.I*(y : ℂ)^2)
    1 1 1 1 hd
  have hxy := wallTangent_trace_pair (Complex.I*(y : ℂ)) (Complex.I*(y : ℂ)^2)
    1 1 Complex.I (2*Complex.I*(y : ℂ)) hd
  have hyx := wallTangent_trace_pair (Complex.I*(y : ℂ)) (Complex.I*(y : ℂ)^2)
    Complex.I (2*Complex.I*(y : ℂ)) 1 1 hd
  have hyy := wallTangent_trace_pair (Complex.I*(y : ℂ)) (Complex.I*(y : ℂ)^2)
    Complex.I (2*Complex.I*(y : ℂ)) Complex.I (2*Complex.I*(y : ℂ)) hd
  rw [hdval] at hxx hxy hyx hyy
  have hxx_re : (((1*1 + 1*1 : ℂ) / ((1-y^3 : ℝ) : ℂ)^2).re) = 2/(1-y^3)^2 := by
    rw [wall_re_div_ofReal_sq]
    norm_num
  have hxy_re : (((1*(2*Complex.I*(y : ℂ)) + Complex.I*1 : ℂ) /
      ((1-y^3 : ℝ) : ℂ)^2).re) = 0 := by
    rw [wall_re_div_ofReal_sq]
    simp [Complex.mul_re]
  have hyx_re : (((Complex.I*1 + 1*(2*Complex.I*(y : ℂ)) : ℂ) /
      ((1-y^3 : ℝ) : ℂ)^2).re) = 0 := by
    rw [wall_re_div_ofReal_sq]
    simp [Complex.mul_re]
  have hyy_re : (((Complex.I*(2*Complex.I*(y : ℂ)) + Complex.I*(2*Complex.I*(y : ℂ)) : ℂ) /
      ((1-y^3 : ℝ) : ℂ)^2).re) = -4*y/(1-y^3)^2 := by
    rw [wall_re_div_ofReal_sq]
    simp [Complex.mul_re]
    ring
  rw [hxx, hxy, hyx, hyy]
  rw [hxx_re, hxy_re, hyx_re, hyy_re]
  ext i j
  fin_cases i <;> fin_cases j <;> simp <;> field_simp [hy] <;> ring


/-! ## Atlas B126 — the positivity with the hypotheses the card omits -/

open scoped ComplexOrder Matrix

/-- B126's positivity, with the hypothesis the card omits. -/
theorem b126_nonneg {n : Type*} [Fintype n] [DecidableEq n]
    (K : Matrix n n ℂ) (hK : K.PosDef)
    (P : Matrix n n ℂ) (hP : Pᴴ = P) (hP2 : P * P = P) (hcomm : P * K = K * P)
    (b : n → ℂ) :
    0 ≤ (star b ⬝ᵥ ((P * K⁻¹) *ᵥ b)).re := by
  let _ := hK.isUnit.invertible
  have hcommInv : P * K⁻¹ = K⁻¹ * P := by
    calc
      P * K⁻¹ = (K⁻¹ * K) * P * K⁻¹ := by
        rw [Matrix.inv_mul_of_invertible, Matrix.one_mul]
      _ = K⁻¹ * (K * P) * K⁻¹ := by simp only [Matrix.mul_assoc]
      _ = K⁻¹ * (P * K) * K⁻¹ := by rw [hcomm]
      _ = K⁻¹ * P * (K * K⁻¹) := by simp only [Matrix.mul_assoc]
      _ = K⁻¹ * P := by rw [Matrix.mul_inv_of_invertible, Matrix.mul_one]
  have hform : P * K⁻¹ = Pᴴ * K⁻¹ * P := by
    rw [hP]
    calc
      P * K⁻¹ = (P * P) * K⁻¹ := by rw [hP2]
      _ = P * (P * K⁻¹) := Matrix.mul_assoc _ _ _
      _ = P * (K⁻¹ * P) := by rw [hcommInv]
      _ = (P * K⁻¹) * P := (Matrix.mul_assoc _ _ _).symm
  have hpos := (hK.inv.posSemidef.conjTranspose_mul_mul_same P).re_dotProduct_nonneg b
  simpa only [← hform, RCLike.re_to_complex] using hpos


/-! ## The diagonal ledger and its laws (WPMK Prop. 10(c), MTOD eq. (2)) -/

/-!
# Finite diagonal ledgers, after Cauchy

This file concerns only finite sums of eigenvalues.  It does not define or evaluate a
circle integral and does not replace `ledger_diagonal`.

The verbatim complex `ledger_shift_log` statement in `RETRY_SPEC.md` is false because
principal logarithms do not obey `log (xy) = log x + log y` at every nonzero `x,y`.
We retain a compiling counterexample and prove both the positive-real law used by the
paper and the general complex law with the argument-window hypothesis required by
`Complex.log_mul`.
-/


open scoped BigOperators

/-- The post-Cauchy logarithmic ledger of a diagonal matrix with entries `lam`.
This is an eigenvalue sum, not a contour integral. -/
noncomputable def diagonalLogLedger {n : Type*} [Fintype n] (lam : n → ℂ) : ℂ :=
  ∑ i, Complex.log (lam i)

/-- Real-valued specialization of `diagonalLogLedger`. -/
noncomputable def realDiagonalLogLedger {n : Type*} [Fintype n] (lam : n → ℝ) : ℝ :=
  ∑ i, Real.log (lam i)

/-- The one-mode entanglement energy, or empty/full log-odds. -/
noncomputable def modeOffset (nu : ℝ) : ℝ :=
  Real.log ((1 - nu) / nu)

/-- The finite offset `Σ log ((1 - νᵢ) / νᵢ)`. -/
noncomputable def offset {n : Type*} [Fintype n] (nu : n → ℝ) : ℝ :=
  ∑ i, modeOffset (nu i)

/-- The same offset, regarded as the sum of a supplied entanglement spectrum. -/
def energyOffset {n : Type*} [Fintype n] (eps : n → ℝ) : ℝ :=
  ∑ i, eps i

/-- General complex shift law.  The argument window is exactly what is needed to
apply `Complex.log_mul` to `lam * (1 + c / lam) = lam + c`. -/
theorem diagonalLogLedger_shift_of_arg {n : Type*} [Fintype n]
    (lam : n → ℂ) (c : ℂ)
    (hlam : ∀ i, lam i ≠ 0)
    (hq : ∀ i, 1 + c / lam i ≠ 0)
    (harg : ∀ i, (lam i).arg + (1 + c / lam i).arg ∈ Set.Ioc (-Real.pi) Real.pi) :
    diagonalLogLedger (fun i => lam i + c) =
      diagonalLogLedger lam + ∑ i, Complex.log (1 + c / lam i) := by
  unfold diagonalLogLedger
  rw [← Finset.sum_add_distrib]
  apply Finset.sum_congr rfl
  intro i _
  dsimp only
  have hfactor : lam i * (1 + c / lam i) = lam i + c := by
    field_simp [hlam i]
  rw [← hfactor, Complex.log_mul (hlam i) (hq i) (harg i)]

/-- WPMK Proposition 10(c), finite positive-real shift law.  This proves the paper's
actual scalar hypotheses; it does not prove the spec's unrestricted complex target. -/
theorem ledger_shift_log_real {n : Type*} [Fintype n]
    (lam : n → ℝ) (c : ℝ)
    (hlam : ∀ i, 0 < lam i) (hshift : ∀ i, 0 < lam i + c) :
    realDiagonalLogLedger (fun i => lam i + c) =
      realDiagonalLogLedger lam + ∑ i, Real.log (1 + c / lam i) := by
  unfold realDiagonalLogLedger
  rw [← Finset.sum_add_distrib]
  apply Finset.sum_congr rfl
  intro i _
  dsimp only
  have hq : 0 < 1 + c / lam i := by
    have hfactor : 1 + c / lam i = (lam i + c) / lam i := by
      field_simp [ne_of_gt (hlam i)]
    rw [hfactor]
    exact div_pos (hshift i) (hlam i)
  rw [← Real.log_mul (ne_of_gt (hlam i)) (ne_of_gt hq)]
  congr 1
  field_simp [ne_of_gt (hlam i)]

/-- Positive-real scaling is valid for arbitrary nonzero complex eigenvalues:
`Complex.log_ofReal_mul` supplies the scalar logarithm identity. -/
theorem diagonalLogLedger_scale {n : Type*} [Fintype n]
    (a : ℝ) (ha : 0 < a) (lam : n → ℂ) (hlam : ∀ i, lam i ≠ 0) :
    diagonalLogLedger (fun i => (a : ℂ) * lam i) =
      diagonalLogLedger lam + (Fintype.card n : ℂ) * Complex.log (a : ℂ) := by
  unfold diagonalLogLedger
  simp_rw [Complex.log_ofReal_mul ha (hlam _)]
  rw [Finset.sum_add_distrib]
  simp [← Complex.ofReal_log ha.le, nsmul_eq_mul, add_comm]

/-- The corresponding real scale law, with the paper's `a > 0`, `lamᵢ > 0`. -/
theorem realDiagonalLogLedger_scale {n : Type*} [Fintype n]
    (a : ℝ) (ha : 0 < a) (lam : n → ℝ) (hlam : ∀ i, 0 < lam i) :
    realDiagonalLogLedger (fun i => a * lam i) =
      realDiagonalLogLedger lam + (Fintype.card n : ℝ) * Real.log a := by
  unfold realDiagonalLogLedger
  simp_rw [Real.log_mul (ne_of_gt ha) (ne_of_gt (hlam _))]
  rw [Finset.sum_add_distrib]
  simp [nsmul_eq_mul, add_comm]

/-- Atlas B151 / WPMK (4): the offset is the post-Cauchy diagonal log-ledger of the
empty/full eigenvalue ratios. -/
theorem offset_eq_realDiagonalLogLedger {n : Type*} [Fintype n] (nu : n → ℝ) :
    offset nu = realDiagonalLogLedger (fun i => (1 - nu i) / nu i) := by
  rfl

/-- WPMK (4): `Σ log ((1-νᵢ)/νᵢ) = Σ log (1-νᵢ) - Σ log νᵢ`.
Nonzero hypotheses are sufficient; in the paper `0 < νᵢ < 1` supplies them. -/
theorem offset_eq_logdet_sub_logdet {n : Type*} [Fintype n]
    (nu : n → ℝ) (hnu : ∀ i, nu i ≠ 0) (hcomp : ∀ i, 1 - nu i ≠ 0) :
    offset nu =
      realDiagonalLogLedger (fun i => 1 - nu i) - realDiagonalLogLedger nu := by
  unfold offset modeOffset realDiagonalLogLedger
  rw [← Finset.sum_sub_distrib]
  apply Finset.sum_congr rfl
  intro i _
  exact Real.log_div (hcomp i) (hnu i)

/-- The occupation/log-odds description and the entanglement-spectrum description of
the offset are definitionally equal. -/
theorem energyOffset_eq_offset {n : Type*} [Fintype n] (nu : n → ℝ) :
    energyOffset (fun i => modeOffset (nu i)) = offset nu := by
  rfl

/-- Atlas B151: shifting every entanglement energy by `k` shifts the offset by `k`
times the finite mode count. -/
theorem energyOffset_shift {n : Type*} [Fintype n] (eps : n → ℝ) (k : ℝ) :
    energyOffset (fun i => eps i + k) =
      energyOffset eps + (Fintype.card n : ℝ) * k := by
  unfold energyOffset
  rw [Finset.sum_add_distrib]
  simp [nsmul_eq_mul]

/-- The singleton data satisfying the spec's hypotheses but falsifying its unrestricted
complex `ledger_shift_log`: `λ = -1`, `c = 2`. -/
theorem ledger_shift_log_fin1_counterexample :
    let lam : Fin 1 → ℂ := fun _ => -1
    let c : ℂ := 2
    (∀ i, lam i ≠ 0) ∧ (∀ i, lam i + c ≠ 0) ∧
      (∑ i, Complex.log (lam i + c)) ≠
        (∑ i, Complex.log (lam i)) + ∑ i, Complex.log (1 + c / lam i) := by
  dsimp
  refine ⟨?_, ?_, ?_⟩
  · intro i
    norm_num
  · intro i
    norm_num
  · norm_num [Complex.log_neg_one]
    intro h
    have hi := congrArg Complex.im h
    norm_num at hi
    linarith [Real.pi_pos]

/-- Negation of the spec's verbatim universally quantified complex shift statement.
The additional hypotheses in the corrected theorems above are therefore not cosmetic. -/
theorem ledger_shift_log_as_stated_false :
    ¬ (∀ {n : Type*} [Fintype n]
        (lam : n → ℂ) (c : ℂ) (_h : ∀ i, lam i ≠ 0) (_h' : ∀ i, lam i + c ≠ 0),
        (∑ i, Complex.log (lam i + c)) =
          (∑ i, Complex.log (lam i)) + ∑ i, Complex.log (1 + c / lam i)) := by
  intro H
  have hbad := H (n := ULift (Fin 1)) (fun _ => -1) 2
    (by intro i; norm_num) (by intro i; norm_num)
  have hi := congrArg Complex.im hbad
  norm_num [Complex.log_neg_one] at hi
  linarith [Real.pi_pos]





/-! ## The contour ledger as an integral (WPMK Prop. 10(c), f = log) -/

open scoped Real BigOperators
open Complex
open Matrix

/-- Repaired generic-index form: the spec defined this on `Matrix (Fin n)` but
applied it to `Matrix n n` for an arbitrary finite type `n`. -/
noncomputable def resolventTrace {n : Type*} [Fintype n] [DecidableEq n]
    (K : Matrix n n ℂ) (z : ℂ) : ℂ :=
  (z • (1 : Matrix n n ℂ) - K)⁻¹.trace

lemma resolventTrace_diagonal_of_ne {n : Type*} [Fintype n] [DecidableEq n]
    (lam : n → ℂ) (z : ℂ) (hz : ∀ i, z - lam i ≠ 0) :
    resolventTrace (Matrix.diagonal lam) z = ∑ i, (z - lam i)⁻¹ := by
  have hinv : (z • (1 : Matrix n n ℂ) - Matrix.diagonal lam)⁻¹ =
      Matrix.diagonal (fun i => (z - lam i)⁻¹) := by
    rw [Matrix.smul_one_eq_diagonal, Matrix.diagonal_sub]
    apply Matrix.inv_eq_right_inv
    rw [Matrix.diagonal_mul_diagonal, ← Matrix.diagonal_one]
    congr 1
    funext i
    exact mul_inv_cancel₀ (hz i)
  rw [resolventTrace, hinv, Matrix.trace_diagonal]

/-- The contour ledger of a diagonal matrix is the sum of `f` over its eigenvalues. -/
theorem ledger_diagonal {n : Type*} [Fintype n] [DecidableEq n]
    (f : ℂ → ℂ) (lam : n → ℂ) (c : ℂ) (R : ℝ)
    (hR : 0 < R) (hlam : ∀ i, lam i ∈ Metric.ball c R)
    (hf : ContinuousOn f (Metric.closedBall c R))
    (hfd : ∀ z ∈ Metric.ball c R, DifferentiableAt ℂ f z) :
    (2 * (Real.pi : ℂ) * Complex.I)⁻¹ *
        ∮ (z : ℂ) in C(c, R), f z * resolventTrace (Matrix.diagonal lam) z
      = ∑ i, f (lam i) := by
  have hne (i : n) {z : ℂ} (hz : z ∈ Metric.sphere c R) : z - lam i ≠ 0 := by
    apply sub_ne_zero.mpr
    intro hzi
    subst z
    exact (ne_of_lt (Metric.mem_ball.mp (hlam i))) (Metric.mem_sphere.mp hz)
  have hfint : CircleIntegrable f c R :=
    (hf.mono Metric.sphere_subset_closedBall).circleIntegrable hR.le
  have hterm (i : n) : CircleIntegrable (fun z => (z - lam i)⁻¹ • f z) c R := by
    have hw : lam i ∉ Metric.sphere c |R| := by
      rw [abs_of_pos hR]
      intro hi
      exact (ne_of_lt (Metric.mem_ball.mp (hlam i))) (Metric.mem_sphere.mp hi)
    simpa only [_root_.zpow_neg_one] using hfint.sub_zpow_smul (-1) hw
  have hcauchy (i : n) :
      (2 * (Real.pi : ℂ) * Complex.I)⁻¹ *
          (∮ (z : ℂ) in C(c, R), (z - lam i)⁻¹ • f z) = f (lam i) := by
    exact Complex.two_pi_I_inv_smul_circleIntegral_sub_inv_smul_of_differentiable_on_off_countable
      Set.countable_empty (hlam i) hf (by simpa only [Set.sdiff_empty] using hfd)
  calc
    (2 * (Real.pi : ℂ) * Complex.I)⁻¹ *
        ∮ (z : ℂ) in C(c, R), f z * resolventTrace (Matrix.diagonal lam) z =
      (2 * (Real.pi : ℂ) * Complex.I)⁻¹ *
        ∮ (z : ℂ) in C(c, R), ∑ i, (z - lam i)⁻¹ • f z := by
          congr 1
          apply circleIntegral.integral_congr hR.le
          intro z hz
          change f z * resolventTrace (Matrix.diagonal lam) z = _
          rw [resolventTrace_diagonal_of_ne lam z (fun i => hne i hz), Finset.mul_sum]
          apply Finset.sum_congr rfl
          intro i hi
          simp only [smul_eq_mul, mul_comm]
    _ = (2 * (Real.pi : ℂ) * Complex.I)⁻¹ *
        ∑ i, ∮ (z : ℂ) in C(c, R), (z - lam i)⁻¹ • f z := by
          rw [circleIntegral.integral_fun_sum]
          intro i hi
          exact hterm i
    _ = ∑ i, f (lam i) := by
          rw [Finset.mul_sum]
          exact Finset.sum_congr rfl (fun i hi => hcauchy i)

/-- The Type 0 instance of the proposition requested as `ledger_shift_log` in the
retry spec. Refuting this instance refutes the universe-polymorphic target. -/
def LedgerShiftLogClaim : Prop :=
  ∀ {n : Type} [Fintype n] (lam : n → ℂ) (c : ℂ),
    (∀ i, lam i ≠ 0) → (∀ i, lam i + c ≠ 0) →
      (∑ i, Complex.log (lam i + c)) =
        (∑ i, Complex.log (lam i)) + ∑ i, Complex.log (1 + c / lam i)

/-- The requested shift law is false for principal complex logarithms. -/
theorem ledger_shift_log_claim_false : ¬ LedgerShiftLogClaim := by
  intro hclaim
  have hbad := hclaim (n := Fin 1) (fun _ => (-1 : ℂ)) (2 : ℂ)
    (by norm_num) (by norm_num)
  simp only [Fin.sum_univ_one] at hbad
  have him := congrArg Complex.im hbad
  norm_num [Complex.log_neg_one] at him
  linarith [Real.pi_pos]

/-- A nearby true shift law, with the principal-branch hypothesis missing from
`ledger_shift_log`. This theorem does not replace that target: the unmodified target is
refuted by `ledger_shift_log_claim_false`. -/
theorem ledger_shift_log_of_arg_mem {n : Type*} [Fintype n]
    (lam : n → ℂ) (c : ℂ) (h : ∀ i, lam i ≠ 0) (h' : ∀ i, lam i + c ≠ 0)
    (hbranch : ∀ i, (lam i).arg + (1 + c / lam i).arg ∈ Set.Ioc (-Real.pi) Real.pi) :
    (∑ i, Complex.log (lam i + c)) = (∑ i, Complex.log (lam i)) +
      ∑ i, Complex.log (1 + c / lam i) := by
  have halg (i : n) : lam i * (1 + c / lam i) = lam i + c := by
    field_simp [h i]
  have hfac (i : n) : 1 + c / lam i ≠ 0 := by
    intro hi
    apply h' i
    rw [← halg i, hi, mul_zero]
  calc
    (∑ i, Complex.log (lam i + c)) =
        ∑ i, Complex.log (lam i * (1 + c / lam i)) := by
      apply Finset.sum_congr rfl
      intro i hi
      rw [halg]
    _ = ∑ i, (Complex.log (lam i) + Complex.log (1 + c / lam i)) := by
      apply Finset.sum_congr rfl
      intro i hi
      exact Complex.log_mul (h i) (hfac i) (hbranch i)
    _ = (∑ i, Complex.log (lam i)) + ∑ i, Complex.log (1 + c / lam i) :=
      Finset.sum_add_distrib

end Fit

/-! ## Axiom audit -/
#print axioms Fit.smithPower_eq_normSq
#print axioms Fit.gamma_norm_lt_one_iff
#print axioms Fit.gamma_norm_eq_one_iff
#print axioms Fit.gamma_sq_eq_smithPower
#print axioms Fit.census_threshold_dictionary
#print axioms Fit.census_threshold_iff_of_le
#print axioms Fit.exit_quadratic
#print axioms Fit.exit_closed_form
#print axioms Fit.exit_lt_critical
#print axioms Fit.ladder_cauchy
#print axioms Fit.alpha0_cube_bound
#print axioms Fit.books_ratio_scalar_edge
#print axioms Fit.traceless_sq_eq_q_smul_one
#print axioms Fit.q_eq_zero_iff_sq_eq_zero
#print axioms Fit.wallChart_idem
#print axioms Fit.wallChart_trace
#print axioms Fit.wallChart_selfAdjoint_iff
#print axioms Fit.wallChart_metric_formula
#print axioms Fit.b126_nonneg
#print axioms Fit.ledger_shift_log_real
#print axioms Fit.diagonalLogLedger_shift_of_arg
#print axioms Fit.offset_eq_logdet_sub_logdet
#print axioms Fit.energyOffset_shift
#print axioms Fit.ledger_shift_log_as_stated_false
#print axioms Fit.ledger_diagonal
#print axioms Fit.ledger_shift_log_of_arg_mem
