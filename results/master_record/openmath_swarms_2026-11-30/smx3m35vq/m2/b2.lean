import Mathlib

open Matrix

variable {n : Type*} [Fintype n] [DecidableEq n]

/-- Atlas card B2, form as printed: `HHᵀ - HᵀH = -2[S,K]`. -/
theorem b2_identity (S K : Matrix n n ℝ) (hS : Sᵀ = S) (hK : Kᵀ = -K) :
    (S + K) * (S + K)ᵀ - (S + K)ᵀ * (S + K) = -2 * (S * K - K * S) := by
  rw [transpose_add, hS, hK, ← sub_eq_add_neg]
  noncomm_ring

/-- The same identity with the scalar absorbed, used for the equivalence. -/
theorem b2_identity' (S K : Matrix n n ℝ) (hS : Sᵀ = S) (hK : Kᵀ = -K) :
    (S + K) * (S + K)ᵀ - (S + K)ᵀ * (S + K)
      = -(S * K - K * S) - (S * K - K * S) := by
  rw [transpose_add, hS, hK, ← sub_eq_add_neg]
  noncomm_ring

/-- Atlas card B2, second half: the commutator vanishes exactly when H is normal. -/
theorem b2_normal_iff (S K : Matrix n n ℝ) (hS : Sᵀ = S) (hK : Kᵀ = -K) :
    (S + K) * (S + K)ᵀ = (S + K)ᵀ * (S + K) ↔ S * K = K * S := by
  constructor
  · intro h
    have hexp := b2_identity' S K hS hK
    rw [sub_eq_zero.mpr h] at hexp
    have hsum : (S * K - K * S) + (S * K - K * S) = 0 := by
      have h' : -((S * K - K * S) + (S * K - K * S)) = 0 := by
        rw [neg_add]; exact hexp.symm
      exact neg_eq_zero.mp h'
    have hX : S * K - K * S = 0 := by
      calc S * K - K * S
          = (1/2 : ℝ) • ((S * K - K * S) + (S * K - K * S)) := by module
        _ = 0 := by rw [hsum, smul_zero]
    exact sub_eq_zero.mp hX
  · intro h
    have hexp := b2_identity' S K hS hK
    rw [sub_eq_zero.mpr h, neg_zero, sub_self] at hexp
    exact sub_eq_zero.mp hexp

/-- Atlas card B51, the algebraic content: the reciprocal quartic collapses under u = t + 1/t. -/
theorem b51_reciprocal (a b c t : ℝ) (ht : t ≠ 0) :
    a * t ^ 4 + b * t ^ 3 + c * t ^ 2 + b * t + a
      = t ^ 2 * (a * (t + 1 / t) ^ 2 + b * (t + 1 / t) + (c - 2 * a)) := by
  field_simp
  ring

/-- Atlas card B48 is `Matrix.det_fromBlocks₂₂` verbatim at block size 2. -/
example (A B C D : Matrix (Fin 2) (Fin 2) ℝ) [Invertible D] :
    (Matrix.fromBlocks A B C D).det = D.det * (A - B * ⅟D * C).det :=
  Matrix.det_fromBlocks₂₂ A B C D

/-- B48's hypothesis is not decorative: the card states the identity with no invertibility
condition on D.  For M = !![1,1;1,0] (so D = 0) the determinant is -1 while
det D * anything = 0, so no value of the Schur complement makes the card's formula true. -/
example : (Matrix.fromBlocks (1 : Matrix (Fin 1) (Fin 1) ℝ) (1 : Matrix (Fin 1) (Fin 1) ℝ)
    (1 : Matrix (Fin 1) (Fin 1) ℝ) (0 : Matrix (Fin 1) (Fin 1) ℝ)).det = -1 := by
  simp [Matrix.det_unique]
