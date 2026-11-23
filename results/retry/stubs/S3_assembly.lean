-- NOT IN BUILD — retry stub
import Mathlib
import MatterGas.Boundary
open Matrix
open scoped MatrixOrder ComplexOrder

/-! Join 1 assembly. `SchurInertia.inertia_add_schur` (in `results/formal/Joins.lean`) gives
`sigNeg H = sigNeg E + sigNeg S` for positive-definite `E`. To finish the assembly:

1. prove `sigNeg E.toQuadraticForm' = 0` for `E.PosDef` — this is the missing piece; it should
   follow from `sigPos_add_sigNeg_add_radical` plus `le_sigPos_of_posDef` at `⊤`, with the
   `restrict ⊤` bookkeeping that makes `simpa` fail;
2. then `sigNeg (fromBlocks E Cᵀ C F).toQuadraticForm' = sigNeg S.toQuadraticForm'`, and the
   Yang–Mills count on `S(z)` transfers to the full block.

The statement below is the target; it is `sorry` here on purpose and is excluded from the build. -/
theorem ym_sigNeg_transfer {m n : Type*} [Fintype m] [Fintype n] [DecidableEq m] [DecidableEq n]
    (E : Matrix n n ℝ) (hE : E.PosDef) (C : Matrix m n ℝ) (F : Matrix m m ℝ)
    (hS : sigNeg (F - C * E⁻¹ * Cᵀ).toQuadraticForm' = 1) :
    sigNeg (Matrix.fromBlocks E Cᵀ C F).toQuadraticForm' = 1 := by
  sorry
