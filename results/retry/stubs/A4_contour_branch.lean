-- NOT IN BUILD — retry stub
import Mathlib

open scoped Real

/-- Finite branch-guarded next step for A4 only; this is not the shifted contour theorem. -/
theorem a4_shift_log_branch {n : Type*} [Fintype n]
    (lam : n → ℂ) (c : ℂ) (h : ∀ i, lam i ≠ 0) (h' : ∀ i, lam i + c ≠ 0)
    (hbranch : ∀ i, (lam i).arg + (1 + c / lam i).arg ∈ Set.Ioc (-Real.pi) Real.pi) :
    (∑ i, Complex.log (lam i + c)) =
      (∑ i, Complex.log (lam i)) + ∑ i, Complex.log (1 + c / lam i) := by
  sorry
