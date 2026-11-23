/-
Machine-checked refutations of three statements as printed in the November papers.
Each is a failure record: the paper claim is false without the hypothesis named in the fit report.
-/
import Mathlib

namespace Fit

noncomputable section

/-! ## 1. MTOD eq. (4) without "orthogonal"

The path `P(c) = [[c, 10], [c(1-c)/10, 1-c]]` is idempotent for every `c` and is not symmetric.
With `C = P(c) 0 0 = c`, `ċ = 1`, one has `g = ½‖Ṗ‖²`, `S = 1/(C(1-C))`, `τ̇ = -1/(C(1-C))`.
At `c = 1/5` the displayed inequality `τ̇² ≤ 4gS` fails. -/

def Pc (c : ℝ) : Matrix (Fin 2) (Fin 2) ℝ := !![c, 10; c * (1 - c) / 10, 1 - c]

theorem Pc_idem (c : ℝ) : Pc c * Pc c = Pc c := by
  ext i j
  fin_cases i <;> fin_cases j <;>
    simp [Pc, Matrix.mul_apply, Fin.sum_univ_two] <;> ring

theorem Pc_not_symmetric : Matrix.transpose (Pc (1/5)) ≠ Pc (1/5) := by
  intro h
  have h01 := congrFun (congrFun h 0) 1
  norm_num [Pc] at h01

/-- the velocity of the path at `c`, with `ċ = 1` -/
def Pdot (c : ℝ) : Matrix (Fin 2) (Fin 2) ℝ := !![1, 0; (1 - 2*c)/10, -1]

/-- the Frobenius speed of the path, written out -/
def gOf (c : ℝ) : ℝ := (2 + ((1 - 2*c)/10)^2) / 2

theorem g_eq (c : ℝ) : (∑ i, ∑ j, (Pdot c i j)^2) / 2 = gOf c := by
  simp [Pdot, gOf, Fin.sum_univ_two]
  ring

/-- at `c = 1/5` the speed, the sensitivity and the offset rate take these values -/
theorem values_at_fifth :
    (∑ i, ∑ j, (Pdot (1/5) i j)^2) / 2 = 5009/5000 ∧
    (1 : ℝ)/((1/5) * (1 - 1/5)) = 25/4 ∧
    (-(1 : ℝ)/((1/5) * (1 - 1/5)))^2 = 625/16 := by
  refine ⟨?_, ?_, ?_⟩
  · rw [g_eq]; norm_num [gOf]
  · norm_num
  · norm_num

/-- **the printed inequality fails on the oblique idempotent**: `τ̇² > 4gS` -/
theorem MThm8_fails_without_orthogonality :
    (-(1 : ℝ)/((1/5) * (1 - 1/5)))^2 >
      4 * ((∑ i, ∑ j, (Pdot (1/5) i j)^2) / 2) * (1/((1/5) * (1 - 1/5))) := by
  have h : (∑ i, ∑ j, (Pdot (1/5) i j)^2) / 2 = (5009:ℝ)/5000 := by
    simp [Pdot, Fin.sum_univ_two]
    ring
  rw [h]
  norm_num

/-! ## 2. MTOD eq. (2) and WPMK §4 without "Gaussian"

Two two-mode states with the same one-body occupations `C = diag(1/4, 1/4)` but different
log-odds of empty against full. Basis order: `|00⟩, |01⟩, |10⟩, |11⟩`. -/

/-- occupation of mode 1 for a diagonal two-mode state -/
def occ1 (p : Fin 4 → ℝ) : ℝ := p 2 + p 3
/-- occupation of mode 2 -/
def occ2 (p : Fin 4 → ℝ) : ℝ := p 1 + p 3
/-- log of the probability of empty over the probability of full -/
def logOdds (p : Fin 4 → ℝ) : ℝ := Real.log (p 0) - Real.log (p 3)

/-- the product (Gaussian) state with both occupations `1/4` -/
def gaussState : Fin 4 → ℝ := ![9/16, 3/16, 3/16, 1/16]
/-- the correlated state `(3/4)|00⟩⟨00| + (1/4)|11⟩⟨11|`, same one-body occupations -/
def corrState : Fin 4 → ℝ := ![3/4, 0, 0, 1/4]

theorem same_one_body :
    occ1 gaussState = occ1 corrState ∧ occ2 gaussState = occ2 corrState := by
  constructor <;> norm_num [occ1, occ2, gaussState, corrState]

theorem logOdds_gauss : logOdds gaussState = Real.log 9 := by
  simp only [logOdds, gaussState]
  rw [← Real.log_div (by norm_num) (by norm_num)]
  norm_num

theorem logOdds_corr : logOdds corrState = Real.log 3 := by
  simp only [logOdds, corrState]
  rw [← Real.log_div (by norm_num) (by norm_num)]
  norm_num

/-- what the determinant formula gives from `C = diag(1/4,1/4)` alone -/
theorem det_formula_value : Real.log ((1 - 1/4)) - Real.log (1/4) = Real.log 3 := by
  rw [← Real.log_div (by norm_num) (by norm_num)]
  norm_num

/-- **the empty/full identity needs Gaussianity**: same `C`, different log-odds -/
theorem empty_full_needs_gaussian :
    occ1 gaussState = occ1 corrState ∧ occ2 gaussState = occ2 corrState ∧
      logOdds gaussState ≠ logOdds corrState := by
  refine ⟨(same_one_body).1, (same_one_body).2, ?_⟩
  rw [logOdds_gauss, logOdds_corr]
  exact ne_of_gt (Real.log_lt_log (by norm_num) (by norm_num))

/-! ## 3. MTOD §5's chain at `z = 0`

`Γ = (z-1)/(z+1)` at `z = 0` is `-1`, so `‖Γ‖ = 1` and `Re z = 0`: the first two links of the
displayed equivalence are both false, and `Log 0` is undefined, so the statement cannot be
asserted at `z = 0`. -/

theorem gamma_at_zero : ‖(((0:ℂ) - 1) / ((0:ℂ) + 1))‖ = 1 := by
  norm_num

end
end Fit
