-- NOT IN BUILD — retry stub
import Mathlib

open scoped ComplexOrder Matrix

/-- Archival statement placeholder for A6. The actual proof is now linked from
`../A6_b126_positivity.md`. `ComplexOrder` and `Matrix` scopes and the parentheses around
`P * K⁻¹` are required notation repairs; no logical hypothesis has changed. -/
theorem b126_nonneg {n : Type*} [Fintype n] [DecidableEq n]
    (K : Matrix n n ℂ) (hK : K.PosDef)
    (P : Matrix n n ℂ) (hP : Pᴴ = P) (hP2 : P * P = P) (hcomm : P * K = K * P)
    (b : n → ℂ) :
    0 ≤ (star b ⬝ᵥ ((P * K⁻¹) *ᵥ b)).re := by
  sorry
