import Mathlib
import MatterGas.Boundary

set_option autoImplicit false
noncomputable section

/-!
# Joins to the outside projects

Join 2 — the element-level bridge between an integral rank-two Coxeter step and a Lorentz boost.
The positive dictionary is `2*cosh(log z / 2) = sqrt z + 1/sqrt z`; the obstruction is that the
ln 5 boost has trace `6/sqrt 5`, irrational, while every integral step has integer trace.
-/

namespace Fit
open scoped Real

/-- Half the logarithm exponentiates to the positive square root. -/
theorem exp_log_div_two (z : ℝ) (hz : 0 < z) :
    Real.exp (Real.log z / 2) = Real.sqrt z := by
  rw [Real.exp_half, Real.exp_log hz]

/-- The Two Trees trace formula for a positive boost parameter. -/
theorem cosh_log_sqrt (z : ℝ) (hz : 0 < z) :
    2 * Real.cosh (Real.log z / 2) = Real.sqrt z + 1 / Real.sqrt z := by
  rw [Real.cosh_eq, Real.exp_neg, exp_log_div_two z hz]
  ring

/-- The specialized trace of the boost of length `log 5`. -/
theorem cosh_log_five : 2 * Real.cosh (Real.log 5 / 2) = 6 / Real.sqrt 5 := by
  rw [cosh_log_sqrt 5 (by norm_num)]
  have hsqrt : Real.sqrt (5 : ℝ) ≠ 0 := ne_of_gt (Real.sqrt_pos.2 (by norm_num))
  have hsq : (Real.sqrt (5 : ℝ)) ^ 2 = 5 := Real.sq_sqrt (by norm_num)
  field_simp
  nlinarith

/-- The square root of five is irrational. -/
theorem irrational_sqrt_five : Irrational (Real.sqrt (5 : ℝ)) := by
  exact_mod_cast (Nat.Prime.irrational_sqrt (p := 5) (by norm_num))

/-- The trace of the `log 5` boost is irrational. -/
theorem irrational_six_div_sqrt_five : Irrational (6 / Real.sqrt (5 : ℝ)) := by
  simpa using irrational_sqrt_five.ratCast_div (q := (6 : ℚ)) (by norm_num)

/-- No integral rank-two Coxeter trace equals the trace of the `log 5` boost. -/
theorem no_integral_step_matches_log_five (a b : ℤ) :
    (a * b - 2 : ℝ) ≠ 6 / Real.sqrt 5 := by
  simpa only [Int.cast_sub, Int.cast_mul, Int.cast_ofNat] using
    (irrational_six_div_sqrt_five.ne_int (a * b - 2)).symm

/-- Unequal traces obstruct conjugacy by any invertible matrix. -/
theorem not_conj_of_trace_ne {n : Type*} [Fintype n] [DecidableEq n]
    {A B M : Matrix n n ℝ} (hM : IsUnit M) (htrace : A.trace ≠ B.trace) :
    A ≠ M * B * M⁻¹ := by
  intro h
  apply htrace
  rw [h, Matrix.trace_conj hM]

/-- An integral Coxeter step cannot be conjugate to a matrix whose trace is that
of the boost of length `log 5`.  The Coxeter trace convention is `a * b - 2`. -/
theorem no_integral_step_conj_log_five_boost {n : Type*} [Fintype n] [DecidableEq n]
    (a b : ℤ) {step boost M : Matrix n n ℝ} (hM : IsUnit M)
    (hstep : step.trace = (a * b - 2 : ℝ))
    (hboost : boost.trace = 2 * Real.cosh (Real.log 5 / 2)) :
    step ≠ M * boost * M⁻¹ := by
  apply not_conj_of_trace_ne hM
  rw [hstep, hboost, cosh_log_five]
  exact no_integral_step_matches_log_five a b

/-! ## Join 2, the positive dictionary — the trace relation -/

/-- The Smith coordinate is the hyperbolic tangent of half the boost parameter. -/
theorem tanh_log_div_two (z : ℝ) (hz : 0 < z) :
    Real.tanh (Real.log z / 2) = (z - 1) / (z + 1) := by
  have hs : 0 < Real.sqrt z := Real.sqrt_pos.2 hz
  have hlog : Real.log (Real.sqrt z) = Real.log z / 2 := Real.log_sqrt hz.le
  have hexp : Real.exp (Real.log z / 2) = Real.sqrt z := by
    rw [← hlog, Real.exp_log hs]
  rw [Real.tanh_eq_sinh_div_cosh, Real.sinh_eq, Real.cosh_eq,
    Real.exp_neg, hexp]
  have hz1 : z + 1 ≠ 0 := by positivity
  have hs0 : Real.sqrt z ≠ 0 := ne_of_gt hs
  have hsum : Real.sqrt z + (Real.sqrt z)⁻¹ ≠ 0 := by positivity
  field_simp
  nlinarith [Real.sq_sqrt hz.le]


/-- Half-trace and Smith coordinate satisfy the hyperbolic inertia identity. -/
theorem tanh_sq_of_two_cosh (x : ℝ) :
    (Real.tanh x) ^ 2 = 1 - 4 / (2 * Real.cosh x) ^ 2 := by
  have hc : Real.cosh x ≠ 0 := ne_of_gt (Real.cosh_pos x)
  rw [Real.tanh_eq_sinh_div_cosh, div_pow]
  field_simp
  nlinarith [Real.cosh_sq_sub_sinh_sq x]


/-- For a hyperbolic `SL(2,ℝ)` conjugacy class, with `t = 2 cosh (ℓ/2)` and
`Γ = tanh (ℓ/2)`, the trace determines the squared Smith coordinate. -/
theorem gamma_sq_of_trace (t Γ ℓ : ℝ) (ht : 2 < t)
    (ht_eq : t = 2 * Real.cosh (ℓ / 2))
    (hΓ : Γ = Real.tanh (ℓ / 2)) :
    Γ ^ 2 = 1 - 4 / t ^ 2 := by
  subst t
  subst Γ
  exact tanh_sq_of_two_cosh (ℓ / 2)



/-- Eliminating the boost parameter gives the exact `z`-coordinate dictionary:
`Γ = (z-1)/(z+1)`, `t = √z + 1/√z`, and `Γ² = 1-4/t²`. -/
theorem gamma_sq_of_z (z t Γ : ℝ) (hz : 0 < z)
    (ht_eq : t = Real.sqrt z + 1 / Real.sqrt z)
    (hΓ : Γ = (z - 1) / (z + 1)) :
    Γ ^ 2 = 1 - 4 / t ^ 2 := by
  subst t
  subst Γ
  rw [← tanh_log_div_two z hz, ← cosh_log_sqrt z hz]
  exact tanh_sq_of_two_cosh (Real.log z / 2)


/-! ## The Weight Between and the Exit Line (4 Nov 2026, DOI 10.5281/zenodo.23969285)

The paper prints the exit line in a second, eliminated form: `(w²−v²)² = 2u²(w²+v²)`. That is
exactly the condition `E(0)E(π) = u²`, since
`E(0)²E(π)² = ((v+w)²−u²)((v−w)²−u²)` and `(a−u²)(b−u²) = u⁴ ⟺ ab = u²(a+b)`. -/
theorem exit_line_alt_form (u v w : ℝ) :
    ((v + w)^2 - u^2) * ((v - w)^2 - u^2) = u^4 ↔ (v^2 - w^2)^2 = 2 * u^2 * (v^2 + w^2) := by
  constructor <;> intro h <;> nlinarith [h]


/-! ## Join 1 — Haynsworth's inertia additivity (the principal missing theorem)

`sigPos` and `sigNeg` of a Hermitian block matrix split as the sum of those of `A` and of the
Schur complement `S = D − Bᵀ A⁻¹ B`, for `A` positive definite and arbitrary real `B, D`.
Proved from Mathlib's LDU identity plus a weighted-sum-of-squares diagonalisation.
-/
open scoped Matrix
open QuadraticMap

namespace SchurInertia

universe u v

variable {m : Type u} {n : Type v} [Fintype m] [Fintype n]
  [DecidableEq m] [DecidableEq n]

/-- The real block LDU identity, written as a congruence by a lower triangular matrix. -/
theorem schur_congruence (A : Matrix m m ℝ) (B : Matrix m n ℝ) (D : Matrix n n ℝ)
    (hA : A.PosDef) :
    let S := D - Bᵀ * A⁻¹ * B
    let H := Matrix.fromBlocks A B Bᵀ D
    let L := Matrix.fromBlocks 1 0 (Bᵀ * A⁻¹) 1
    H = L * Matrix.fromBlocks A 0 0 S * Lᵀ := by
  letI := hA.isUnit.invertible
  have hAT : Aᵀ = A := by simpa using hA.isHermitian.eq
  have hinvT : A⁻¹ᵀ = A⁻¹ := by rw [Matrix.transpose_nonsing_inv, hAT]
  have hL : (Matrix.fromBlocks (1 : Matrix m m ℝ) (0 : Matrix m n ℝ)
      (Bᵀ * A⁻¹) (1 : Matrix n n ℝ))ᵀ =
      Matrix.fromBlocks 1 (A⁻¹ * B) 0 1 := by
    simp [Matrix.fromBlocks_transpose, Matrix.transpose_mul, hinvT]
  dsimp
  rw [hL]
  simpa only [Matrix.invOf_eq_nonsing_inv] using
    (Matrix.fromBlocks_eq_of_invertible₁₁ A B Bᵀ D)

/-- The Schur change of variables is an isometry onto the orthogonal sum of the two forms. -/
noncomputable def schurIsometryEquiv (A : Matrix m m ℝ) (B : Matrix m n ℝ)
    (D : Matrix n n ℝ) (hA : A.PosDef) :
    (Matrix.fromBlocks A B Bᵀ D).toQuadraticForm'.IsometryEquiv
      (A.toQuadraticForm'.prod (D - Bᵀ * A⁻¹ * B).toQuadraticForm') := by
  letI := hA.isUnit.invertible
  let P : Matrix (m ⊕ n) (m ⊕ n) ℝ := Matrix.fromBlocks 1 (A⁻¹ * B) 0 1
  letI : Invertible (1 : Matrix m m ℝ) := invertibleOne
  letI : Invertible (1 : Matrix n n ℝ) := invertibleOne
  letI : Invertible P := Matrix.fromBlocksZero₂₁Invertible 1 (A⁻¹ * B) 1
  let eP := P.toLinearEquiv' (inferInstance : Invertible P)
  let e := eP.trans (LinearEquiv.sumArrowLequivProdArrow m n ℝ ℝ)
  refine { toLinearEquiv := e, map_app' := ?_ }
  intro x
  have heP (y : m ⊕ n → ℝ) : eP y = P *ᵥ y := by
    change (P.toLinearEquiv' (inferInstance : Invertible P) :
      Module.End ℝ (m ⊕ n → ℝ)) y = P *ᵥ y
    rw [Matrix.toLinearEquiv'_apply]
    rfl
  have he1 : (e x).1 = x ∘ Sum.inl + (A⁻¹ * B) *ᵥ (x ∘ Sum.inr) := by
    change (LinearEquiv.sumArrowLequivProdArrow m n ℝ ℝ (eP x)).1 = _
    rw [heP]
    simp [P, Matrix.fromBlocks_mulVec]
    rfl
  have he2 : (e x).2 = x ∘ Sum.inr := by
    change (LinearEquiv.sumArrowLequivProdArrow m n ℝ ℝ (eP x)).2 = _
    rw [heP]
    simp [P, Matrix.fromBlocks_mulVec]
    rfl
  change A.toQuadraticForm' (e x).1 +
    (D - Bᵀ * A⁻¹ * B).toQuadraticForm' (e x).2 =
      (Matrix.fromBlocks A B Bᵀ D).toQuadraticForm' x
  rw [he1, he2]
  have h := Matrix.schur_complement_eq₁₁ B D (x ∘ Sum.inl) (x ∘ Sum.inr)
    hA.isHermitian
  simp only [Matrix.conjTranspose_eq_transpose_of_trivial, star_trivial,
    Sum.elim_comp_inl_inr, ← Matrix.dotProduct_mulVec] at h
  have hS (y : n → ℝ) :
      y ⬝ᵥ (D - Bᵀ * A⁻¹ * B) *ᵥ y =
        y ⬝ᵥ D *ᵥ y - y ⬝ᵥ (Bᵀ * A⁻¹ * B) *ᵥ y := by
    rw [Matrix.sub_mulVec, dotProduct_sub]
  simpa [Matrix.toQuadraticForm', Matrix.toLinearMap₂'_apply',
    Matrix.fromBlocks_mulVec, hS] using h.symm

/-- A weighted sum of squares on a sum type is the orthogonal sum of its two restrictions. -/
noncomputable def weightedSumSquaresSumIsometryEquiv {r s : Type*} [Fintype r] [Fintype s]
    (u : r → ℝ) (w : s → ℝ) :
    (weightedSumSquares ℝ (Sum.elim u w)).IsometryEquiv
      ((weightedSumSquares ℝ u).prod (weightedSumSquares ℝ w)) where
  toLinearEquiv := LinearEquiv.sumArrowLequivProdArrow r s ℝ ℝ
  map_app' x := by
    simp [weightedSumSquares_apply, Fintype.sum_sum_type, smul_eq_mul]

/-- Cardinalities of predicates on a sum type add. -/
lemma ncard_sumElim {r s : Type*} [Fintype r] [Fintype s]
    (p : r → Prop) (q : s → Prop) :
    {i : r ⊕ s | Sum.elim p q i}.ncard = {i | p i}.ncard + {i | q i}.ncard := by
  classical
  let U : Set r := {i | p i}
  let W : Set s := {i | q i}
  have hset : {i : r ⊕ s | Sum.elim p q i} = Sum.inl '' U ∪ Sum.inr '' W := by
    ext i
    cases i <;> simp [U, W]
  rw [hset, Set.ncard_union_eq Set.disjoint_image_inl_image_inr,
    Set.ncard_image_of_injective _ Sum.inl_injective,
    Set.ncard_image_of_injective _ Sum.inr_injective]

/-- Haynsworth additivity, finite and real: both entries of the inertia of a block matrix
are the sums of those of the positive-definite leading block and its Schur complement. -/
theorem inertia_add_schur (A : Matrix m m ℝ) (B : Matrix m n ℝ) (D : Matrix n n ℝ)
    (hA : A.PosDef) :
    let S := D - Bᵀ * A⁻¹ * B
    let H := Matrix.fromBlocks A B Bᵀ D
    sigPos H.toQuadraticForm' = sigPos A.toQuadraticForm' + sigPos S.toQuadraticForm' ∧
      sigNeg H.toQuadraticForm' = sigNeg A.toQuadraticForm' + sigNeg S.toQuadraticForm' := by
  dsimp only
  obtain ⟨u, hu⟩ := A.toQuadraticForm'.equivalent_weightedSumSquares
  obtain ⟨w, hw⟩ := (D - Bᵀ * A⁻¹ * B).toQuadraticForm'.equivalent_weightedSumSquares
  let eSchur : Equivalent (Matrix.fromBlocks A B Bᵀ D).toQuadraticForm'
      (A.toQuadraticForm'.prod (D - Bᵀ * A⁻¹ * B).toQuadraticForm') :=
    ⟨schurIsometryEquiv A B D hA⟩
  let eWeights : Equivalent
      ((weightedSumSquares ℝ u).prod (weightedSumSquares ℝ w))
      (weightedSumSquares ℝ (Sum.elim u w)) :=
    ⟨(weightedSumSquaresSumIsometryEquiv u w).symm⟩
  have e : Equivalent (Matrix.fromBlocks A B Bᵀ D).toQuadraticForm'
      (weightedSumSquares ℝ (Sum.elim u w)) :=
    eSchur.trans ((hu.prod hw).trans eWeights)
  constructor
  · calc
      sigPos (Matrix.fromBlocks A B Bᵀ D).toQuadraticForm' =
          {i | 0 < Sum.elim u w i}.ncard :=
        QuadraticForm.sigPos_of_equiv_weightedSumSquares e
      _ = {i | 0 < u i}.ncard + {i | 0 < w i}.ncard := by
        rw [← ncard_sumElim (fun i => 0 < u i) (fun i => 0 < w i)]
        congr 1
        ext i
        cases i <;> rfl
      _ = sigPos A.toQuadraticForm' +
          sigPos (D - Bᵀ * A⁻¹ * B).toQuadraticForm' := by
        rw [QuadraticForm.sigPos_of_equiv_weightedSumSquares hu,
          QuadraticForm.sigPos_of_equiv_weightedSumSquares hw]
  · calc
      sigNeg (Matrix.fromBlocks A B Bᵀ D).toQuadraticForm' =
          {i | Sum.elim u w i < 0}.ncard :=
        QuadraticForm.sigNeg_of_equiv_weightedSumSquares e
      _ = {i | u i < 0}.ncard + {i | w i < 0}.ncard := by
        rw [← ncard_sumElim (fun i => u i < 0) (fun i => w i < 0)]
        congr 1
        ext i
        cases i <;> rfl
      _ = sigNeg A.toQuadraticForm' +
          sigNeg (D - Bᵀ * A⁻¹ * B).toQuadraticForm' := by
        rw [QuadraticForm.sigNeg_of_equiv_weightedSumSquares hu,
          QuadraticForm.sigNeg_of_equiv_weightedSumSquares hw]

end SchurInertia


/-! ## S2 — the paper's `X_A ≤ ¼`, which is two lines over what was already there

`MatterGas.local_defect_le_quarter` is a **complex** theorem (the shipped package's manifest and
source agree); the spec for this round wrongly said it was real-only. So the paper's bound needs no
new mathematics: the quarter bound is the library's, and the boundary bound is that plus
`boundary_le_local_defect`. -/
open Matrix
open scoped MatrixOrder Matrix.Norms.L2Operator ComplexOrder

/-- The complex quarter bound, with the exact target statement. -/
theorem local_defect_le_quarter_C {m : Type*} [Fintype m] [DecidableEq m]
    (A : Matrix m m ℂ) (hA : A.IsHermitian) :
    A - A * A ≤ (1 / 4 : ℝ) • (1 : Matrix m m ℂ) := by
  exact MatterGas.local_defect_le_quarter A hA

/-- The complex boundary bound follows by joining the two existing bounds. -/
theorem boundary_le_quarter_C {m n : Type*} [Fintype m] [Fintype n]
    [DecidableEq m] [DecidableEq n]
    (C : Matrix (m ⊕ n) (m ⊕ n) ℂ) (h0 : 0 ≤ C) (h1 : C ≤ 1) :
    MatterGas.boundary C ≤ (1 / 4 : ℝ) • (1 : Matrix m m ℂ) := by
  exact (MatterGas.boundary_le_local_defect C h0 h1).trans
    (local_defect_le_quarter_C (MatterGas.localBlock C)
      (h0.posSemidef.isHermitian.submatrix Sum.inl))


/-! ## S2-SPECTRUM — `X_A` and `X_B` share their nonzero spectrum

The paper's "X_A and X_B share their positive spectrum", as a theorem with multiplicity:
for rectangular real matrices, the characteristic polynomials satisfy
`X^n χ_(AB) = X^m χ_(BA)`, so the nonzero spectrum and its algebraic multiplicities agree. -/
open Polynomial
open scoped Matrix

namespace S2Spectrum

variable {m n : Type*} [Fintype m] [Fintype n] [DecidableEq m] [DecidableEq n]

section Charpoly
variable {R : Type*} [CommRing R]

/-- The nonzero characteristic roots, with multiplicity, of two rectangular
products in opposite orders agree. The powers of `X` account precisely for the
extra zero roots caused by unequal dimensions. -/
theorem charpoly_mul_comm_scaled (A : Matrix m n R) (B : Matrix n m R) :
    X ^ Fintype.card n * (A * B).charpoly =
      X ^ Fintype.card m * (B * A).charpoly :=
  Matrix.charpoly_mul_comm' A B

end Charpoly

section Field
variable {K : Type*} [Field K]

/-- At a nonzero scalar, evaluating the two characteristic polynomials gives
zero in one order exactly when it does in the other. -/
theorem eval_charpoly_mul_comm_iff (A : Matrix m n K) (B : Matrix n m K)
    {lam : K} (hlam : lam ≠ 0) :
    (A * B).charpoly.eval lam = 0 ↔ (B * A).charpoly.eval lam = 0 := by
  have h := congrArg (Polynomial.eval lam) (charpoly_mul_comm_scaled A B)
  simp only [eval_mul, eval_pow, eval_X] at h
  constructor <;> intro hz
  · have hr : lam ^ Fintype.card m * (B * A).charpoly.eval lam = 0 := by
      rw [← h, hz, mul_zero]
    exact (mul_eq_zero.mp hr).resolve_left (pow_ne_zero _ hlam)
  · have hl : lam ^ Fintype.card n * (A * B).charpoly.eval lam = 0 := by
      rw [h, hz, mul_zero]
    exact (mul_eq_zero.mp hl).resolve_left (pow_ne_zero _ hlam)

/-- The ordinary finite-matrix algebra spectra of `AB` and `BA` agree away
from zero. No diagonalizability or Hermitian hypothesis is needed. -/
theorem mem_spectrum_mul_comm_iff (A : Matrix m n K) (B : Matrix n m K)
    {lam : K} (hlam : lam ≠ 0) :
    lam ∈ spectrum K (A * B) ↔ lam ∈ spectrum K (B * A) := by
  rw [Matrix.mem_spectrum_iff_isRoot_charpoly,
    Matrix.mem_spectrum_iff_isRoot_charpoly, IsRoot.def, IsRoot.def]
  exact eval_charpoly_mul_comm_iff A B hlam

/-- Nonzero roots have the same algebraic multiplicity in the two orders. -/
theorem rootMultiplicity_charpoly_mul_comm (A : Matrix m n K) (B : Matrix n m K)
    {lam : K} (hlam : lam ≠ 0) :
    (A * B).charpoly.rootMultiplicity lam = (B * A).charpoly.rootMultiplicity lam := by
  have h := congrArg (Polynomial.rootMultiplicity lam) (charpoly_mul_comm_scaled A B)
  have hn : (X : K[X]) ^ Fintype.card n * (A * B).charpoly ≠ 0 :=
    mul_ne_zero (pow_ne_zero _ X_ne_zero) (Matrix.charpoly_monic _).ne_zero
  have hm : (X : K[X]) ^ Fintype.card m * (B * A).charpoly ≠ 0 :=
    mul_ne_zero (pow_ne_zero _ X_ne_zero) (Matrix.charpoly_monic _).ne_zero
  rw [rootMultiplicity_mul hn, rootMultiplicity_mul hm] at h
  have hXn : ((X : K[X]) ^ Fintype.card n).rootMultiplicity lam = 0 :=
    rootMultiplicity_eq_zero (by simp [IsRoot.def, hlam])
  have hXm : ((X : K[X]) ^ Fintype.card m).rootMultiplicity lam = 0 :=
    rootMultiplicity_eq_zero (by simp [IsRoot.def, hlam])
  simpa [hXn, hXm] using h

end Field

/-- The two-sided boundary spectra differ only by zero roots. -/
theorem boundary_charpoly_mul_comm_scaled (B : Matrix m n ℂ) :
    X ^ Fintype.card n * (B * Bᴴ).charpoly =
      X ^ Fintype.card m * (Bᴴ * B).charpoly :=
  charpoly_mul_comm_scaled B Bᴴ

/-- In particular `BBᴴ` and `BᴴB` have the same nonzero complex spectrum. -/
theorem boundary_mem_spectrum_iff (B : Matrix m n ℂ) {lam : ℂ} (hlam : lam ≠ 0) :
    lam ∈ spectrum ℂ (B * Bᴴ) ↔ lam ∈ spectrum ℂ (Bᴴ * B) :=
  mem_spectrum_mul_comm_iff B Bᴴ hlam

/-- The nonzero algebraic multiplicities of the two boundary matrices agree. -/
theorem boundary_rootMultiplicity (B : Matrix m n ℂ) {lam : ℂ} (hlam : lam ≠ 0) :
    (B * Bᴴ).charpoly.rootMultiplicity lam = (Bᴴ * B).charpoly.rootMultiplicity lam :=
  rootMultiplicity_charpoly_mul_comm B Bᴴ hlam

/-- Literal positive-real form of the paper's two-sided spectrum assertion. -/
theorem boundary_mem_spectrum_ofReal_iff (B : Matrix m n ℂ) {lam : ℝ} (hlam : 0 < lam) :
    (lam : ℂ) ∈ spectrum ℂ (B * Bᴴ) ↔ (lam : ℂ) ∈ spectrum ℂ (Bᴴ * B) :=
  boundary_mem_spectrum_iff B (Complex.ofReal_ne_zero.mpr hlam.ne')


end S2Spectrum

end Fit

#print axioms Fit.cosh_log_sqrt
#print axioms Fit.cosh_log_five
#print axioms Fit.irrational_six_div_sqrt_five
#print axioms Fit.no_integral_step_matches_log_five
#print axioms Fit.no_integral_step_conj_log_five_boost
#print axioms Fit.tanh_log_div_two
#print axioms Fit.tanh_sq_of_two_cosh
#print axioms Fit.gamma_sq_of_trace
#print axioms Fit.gamma_sq_of_z
#print axioms Fit.exit_line_alt_form
#print axioms Fit.SchurInertia.inertia_add_schur
#print axioms Fit.SchurInertia.schur_congruence
#print axioms Fit.SchurInertia.schurIsometryEquiv
#print axioms Fit.local_defect_le_quarter_C
#print axioms Fit.boundary_le_quarter_C
