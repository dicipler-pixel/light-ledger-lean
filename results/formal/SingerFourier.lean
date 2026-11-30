import Mathlib

open MeasureTheory
open scoped Interval

lemma cos_three_pi_div_two : Real.cos (3 * Real.pi / 2) = 0 := by
  rw [show 3 * Real.pi / 2 = Real.pi + Real.pi / 2 by ring]
  rw [Real.cos_add]
  simp

lemma sin_three_pi_div_two : Real.sin (3 * Real.pi / 2) = -1 := by
  rw [show 3 * Real.pi / 2 = Real.pi + Real.pi / 2 by ring]
  rw [Real.sin_add]
  simp

lemma exp_three_pi_I_half :
    Complex.exp ((3 * (Real.pi : ℂ) * Complex.I) * (1/2 : ℂ)) = -Complex.I := by
  have harg : (3 * (Real.pi : ℂ) * Complex.I) * (1/2 : ℂ) =
      ((3 * Real.pi / 2 : ℝ) : ℂ) * Complex.I := by
    push_cast
    ring
  rw [harg, Complex.exp_mul_I]
  rw [show ((3 * Real.pi / 2 : ℝ) : ℂ) = ↑(3 * Real.pi / 2) by rfl]
  rw [← Complex.ofReal_cos, ← Complex.ofReal_sin, cos_three_pi_div_two,
    sin_three_pi_div_two]
  simp

lemma exp_neg_three_pi_I_half :
    Complex.exp ((3 * (Real.pi : ℂ) * Complex.I) * (-(1/2 : ℂ))) = Complex.I := by
  have harg : (3 * (Real.pi : ℂ) * Complex.I) * (-(1/2 : ℂ)) =
      ((-3 * Real.pi / 2 : ℝ) : ℂ) * Complex.I := by
    push_cast
    ring
  rw [harg, Complex.exp_mul_I]
  rw [show ((-3 * Real.pi / 2 : ℝ) : ℂ) = ↑(-(3 * Real.pi / 2)) by push_cast; ring]
  rw [← Complex.ofReal_cos, ← Complex.ofReal_sin, Real.cos_neg, Real.sin_neg,
    cos_three_pi_div_two, sin_three_pi_div_two]
  simp

/-- The characteristic value used in all fifteen off-diagonal terms. -/
theorem uniform_character :
    (∫ x in (-1/2 : ℝ)..(1/2 : ℝ),
      Complex.exp ((3 * (Real.pi : ℂ) * Complex.I) * (x : ℂ))) =
      ((-2 / (3 * Real.pi) : ℝ) : ℂ) := by
  let A : ℂ := 3 * (Real.pi : ℂ) * Complex.I
  have hA : A ≠ 0 := by
    dsimp [A]
    exact mul_ne_zero (mul_ne_zero (by norm_num) (by exact_mod_cast Real.pi_ne_zero)) Complex.I_ne_zero
  let F : ℝ → ℂ := fun x => Complex.exp (A * (x : ℂ)) / A
  have hderiv : ∀ x : ℝ, HasDerivAt F (Complex.exp (A * (x : ℂ))) x := by
    intro x
    have hlin : HasDerivAt (fun x : ℝ => A * (x : ℂ)) A x := by
      convert (hasDerivAt_id x).ofReal_comp.const_mul A using 1 <;> simp
    have h := (Complex.hasDerivAt_exp (A * (x : ℂ))).comp x hlin
    have hd := h.div_const A
    convert hd using 1 <;> simp [F, hA]
  have hint : IntervalIntegrable
      (fun x : ℝ => Complex.exp (A * (x : ℂ))) volume (-1/2) (1/2) := by
    apply ContinuousOn.intervalIntegrable
    fun_prop
  have hmain := intervalIntegral.integral_eq_sub_of_hasDerivAt
    (f := F) (f' := fun x : ℝ => Complex.exp (A * (x : ℂ)))
    (a := (-1/2 : ℝ)) (b := (1/2 : ℝ))
    (fun x _ => hderiv x) hint
  change (∫ x in (-1/2 : ℝ)..(1/2 : ℝ), Complex.exp (A * (x : ℂ))) = _
  rw [hmain]
  dsimp [F, A]
  norm_num only [Complex.ofReal_div, Complex.ofReal_ofNat,
    Complex.ofReal_neg, Complex.ofReal_one, neg_div]
  rw [exp_three_pi_I_half, exp_neg_three_pi_I_half]
  field_simp [Real.pi_ne_zero, Complex.I_ne_zero] <;> push_cast <;> ring

/-- Exact sign certificate: no floating point approximation is used. -/
theorem fourier_energy_negative : (6 : ℝ) - 20 / Real.pi < 0 := by
  have hp : Real.pi < 22/7 := by
    calc
      Real.pi < 3.141593 := Real.pi_lt_d6
      _ < 22/7 := by norm_num
  have hmul : (6 : ℝ) * Real.pi < 20 := by nlinarith
  have hdiv : (6 : ℝ) < 20 / Real.pi := (lt_div_iff₀ Real.pi_pos).mpr (by nlinarith)
  linarith

theorem fourier_energy_value :
    (6 : ℝ) + 30 * (-2 / (3 * Real.pi)) = 6 - 20 / Real.pi := by
  field_simp [Real.pi_ne_zero]
  <;> ring


/-- Any positive-semidefinite real bilinear form with this six-by-six Gram
matrix gives the stated energy.  In the application the form is integration
of (the real part of) a product, so no independence assumption is present. -/
theorem six_gram_energy
    {V : Type*} [AddCommGroup V] [Module ℝ V]
    (B : V →ₗ[ℝ] V →ₗ[ℝ] ℝ) (z : Fin 6 → V)
    (hdiag : ∀ j, B (z j) (z j) = 1)
    (hoff : ∀ j k, j ≠ k → B (z j) (z k) = -2 / (3 * Real.pi)) :
    B (∑ j, z j) (∑ k, z k) = 6 - 20 / Real.pi := by
  have hpiece : ∀ j k, B (z j) (z k) =
      if j = k then (1 : ℝ) else -2 / (3 * Real.pi) := by
    intro j k
    by_cases h : j = k
    · subst k
      simp [hdiag]
    · simp [h, hoff j k h]
  calc
    B (∑ j, z j) (∑ k, z k) = ∑ j, ∑ k, B (z j) (z k) := by
      simp only [map_sum, LinearMap.sum_apply]
      rw [Finset.sum_comm]
    _ = ∑ _j : Fin 6, ∑ _k : Fin 6,
        if _j = _k then (1 : ℝ) else -2 / (3 * Real.pi) := by
      apply Finset.sum_congr rfl
      intro j _hj
      apply Finset.sum_congr rfl
      intro k _hk
      exact hpiece j k
    _ = 6 + 30 * (-2 / (3 * Real.pi)) := by
      simp only [Fin.sum_univ_six]
      norm_num
      ring
    _ = 6 - 20 / Real.pi := fourier_energy_value

/-- The h=5 quadratic-form contradiction, in a form independent of any
probability-space API. -/
theorem no_six_gram
    {V : Type*} [AddCommGroup V] [Module ℝ V]
    (B : V →ₗ[ℝ] V →ₗ[ℝ] ℝ) (hpos : ∀ x, 0 ≤ B x x) (z : Fin 6 → V)
    (hdiag : ∀ j, B (z j) (z j) = 1)
    (hoff : ∀ j k, j ≠ k → B (z j) (z k) = -2 / (3 * Real.pi)) : False := by
  have hnonneg : 0 ≤ B (∑ j, z j) (∑ k, z k) := hpos _
  rw [six_gram_energy B z hdiag hoff] at hnonneg
  exact (not_le.mpr fourier_energy_negative) hnonneg

/-- With the same character, h=4 still gives a positive quadratic expression;
h=5 is therefore the first horizon at which this particular test can work. -/
theorem fourier_energy_h4_positive :
    (0 : ℝ) < 5 + 20 * (-2 / (3 * Real.pi)) := by
  have hp : (8 : ℝ) / 3 < Real.pi := by
    calc
      (8 : ℝ) / 3 < 3.14 := by norm_num
      _ < Real.pi := Real.pi_gt_d2
  have hmul : (40 : ℝ) < 15 * Real.pi := by nlinarith
  have hdiv : 40 / (3 * Real.pi) < 5 := by
    apply (div_lt_iff₀ (by positivity : (0 : ℝ) < 3 * Real.pi)).mpr
    nlinarith
  have heq : 5 + 20 * (-2 / (3 * Real.pi)) = 5 - 40 / (3 * Real.pi) := by ring
  rw [heq]
  linarith

-- Manifest exports (appended when this file joined results/formal).
#print axioms uniform_character
#print axioms fourier_energy_negative
#print axioms fourier_energy_value
#print axioms six_gram_energy
#print axioms no_six_gram
#print axioms fourier_energy_h4_positive
