import LightBridges.Census
import MatterGas.Boundary

set_option autoImplicit false

/-- The two shipped scalar census theorems need no new mathematics:
the new statement is the old one with the two sides exchanged. -/
theorem census_threshold_translation (nu eps : ℝ) (he : eps < (1:ℝ)/2) :
    eps*(1-eps) ≤ nu*(1-nu) ↔ eps ≤ nu ∧ nu ≤ 1-eps :=
  (LightBridges.transition_window_iff_weight eps nu (le_of_lt he)).symm

namespace MatterGas
open Matrix
open scoped ComplexOrder
variable {m n : Type*} [Fintype m] [Fintype n] [DecidableEq m] [DecidableEq n]

/-- Translation from the old fromBlocks formulation to the new toBlocks one.
No matrix analytic or spectral-mapping theorem is being supplied here. -/
theorem boundary_projector_via_light (C : Matrix (m ⊕ n) (m ⊕ n) ℂ)
    (hC : C.IsHermitian) (hp : C*C=C) :
    boundary C = localBlock C - localBlock C * localBlock C := by
  have h21 : C.toBlocks₂₁ = C.toBlocks₁₂ᴴ := by
    ext i j
    change C (Sum.inr i) (Sum.inl j) = star (C (Sum.inl j) (Sum.inr i))
    have hh := congrFun (congrFun hC.eq (Sum.inr i)) (Sum.inl j)
    exact hh.symm
  have hP : Matrix.fromBlocks C.toBlocks₁₁ C.toBlocks₁₂ C.toBlocks₁₂ᴴ C.toBlocks₂₂ *
      Matrix.fromBlocks C.toBlocks₁₁ C.toBlocks₁₂ C.toBlocks₁₂ᴴ C.toBlocks₂₂ =
      Matrix.fromBlocks C.toBlocks₁₁ C.toBlocks₁₂ C.toBlocks₁₂ᴴ C.toBlocks₂₂ := by
    rw [← h21, Matrix.fromBlocks_toBlocks]
    exact hp
  have h := LightBridges.projector_block_coupling
    C.toBlocks₁₁ C.toBlocks₁₂ C.toBlocks₂₂ hP
  exact h.symm
end MatterGas
#print axioms census_threshold_translation
#print axioms MatterGas.boundary_projector_via_light
