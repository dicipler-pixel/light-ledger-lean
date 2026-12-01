import Mathlib

open Matrix

/-- Atlas card B66: for a real Gram matrix written in an orthonormal basis,
`det G = (det X)^2`, via `Matrix.gram_eq_conjTranspose_mul`. -/
example {ι : Type*} [Fintype ι] [DecidableEq ι]
    (b : OrthonormalBasis ι ℝ (EuclideanSpace ℝ ι)) (v : ι → EuclideanSpace ℝ ι) :
    (gram ℝ v).det = (of fun i j => b.repr (v j) i : Matrix ι ι ℝ).det ^ 2 := by
  rw [gram_eq_conjTranspose_mul b v, Matrix.det_mul, Matrix.det_conjTranspose]
  simp [sq]

/-- Atlas card B91 states `Q ⪰ 0 ⟺ g₁₁ ≥ 0 and 4 det g ≥ |Ω|²`.
With g = diag(0,-1) and Ω = 0 both conditions on the right hold, but Q = g is not PSD. -/
example : ¬ (Matrix.of ![![(0 : ℝ), 0], ![0, -1]]).PosSemidef := by
  intro h
  have hx := h.dotProduct_mulVec_nonneg ![0, 1]
  simp [dotProduct, Matrix.mulVec, Fin.sum_univ_two] at hx
  norm_num at hx

/-- The two scalar conditions of B91 hold for this g and Ω = 0. -/
example : (0 : ℝ) ≤ (Matrix.of ![![(0 : ℝ), 0], ![0, -1]]) 0 0 ∧
    0 ≤ 4 * (Matrix.of ![![(0 : ℝ), 0], ![0, -1]]).det := by
  constructor <;> simp [Matrix.det_fin_two]
