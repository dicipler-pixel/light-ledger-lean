-- NOT IN BUILD — retry stub
import Mathlib

open scoped Real
open Complex

/-- Target 1's resolvent helper, generalized from the spec's accidental `Fin n`
specialization so that it accepts the theorem's arbitrary finite index type. -/
noncomputable def resolventTrace {n : Type*} [Fintype n] [DecidableEq n]
    (K : Matrix n n ℂ) (z : ℂ) : ℂ :=
  (z • (1 : Matrix n n ℂ) - K)⁻¹.trace

/-- Verbatim Target 1 integral statement. -/
theorem ledger_diagonal {n : Type*} [Fintype n] [DecidableEq n]
    (f : ℂ → ℂ) (lam : n → ℂ) (c : ℂ) (R : ℝ)
    (hR : 0 < R) (hlam : ∀ i, lam i ∈ Metric.ball c R)
    (hf : ContinuousOn f (Metric.closedBall c R))
    (hfd : ∀ z ∈ Metric.ball c R, DifferentiableAt ℂ f z) :
    (2 * (Real.pi : ℂ) * Complex.I)⁻¹ *
        ∮ (z : ℂ) in C(c, R), f z * resolventTrace (Matrix.diagonal lam) z
      = ∑ i, f (lam i) := by
  sorry

/-- Verbatim Target 1 shift statement. WARNING: false for principal complex log;
see `../B3_contour_ledger.md` for the exact one-index counterexample. Retained only
as the specification record, not as a valid mathematical target to prove unchanged. -/
theorem ledger_shift_log {n : Type*} [Fintype n]
    (lam : n → ℂ) (c : ℂ) (h : ∀ i, lam i ≠ 0) (h' : ∀ i, lam i + c ≠ 0) :
    (∑ i, Complex.log (lam i + c)) =
      (∑ i, Complex.log (lam i)) + ∑ i, Complex.log (1 + c / lam i) := by
  sorry
