# A6 — B126 positivity with positive Hermitian $K$

**Status: CLOSED for the intended Target 2, with two notation repairs and no added logical hypothesis.
Size: S to install the checked proof.**

- **Exact claim / locator.** WPMK source-insertion theorem (Appendix A.9) / Atlas B126: for positive
  definite `K`, Hermitian idempotent `P`, `[P,K]=0`, and every `b`,
  $0\le\operatorname{Re}(b^\dagger(PK^{-1})b)$. On the positive spectral hypothesis this is
  $\sum_{\lambda\in\Gamma}\lambda^{-1}\lVert P_\lambda b\rVert^2\ge0$. The unqualified Atlas headline
  is false: `K = [[2,9],[0,5]]`, `P = [[1,-3],[0,0]]`, and `b = (1,1)` give `q = -1`.
- **Exact obstruction (syntax, now resolved).** The snippet needs `open scoped ComplexOrder Matrix`
  and parentheses `((P * K⁻¹) *ᵥ b)`. `ComplexOrder` supplies the partial order used by
  `Matrix.PosDef` over `ℂ`; `Matrix` supplies `Pᴴ`. Without the parentheses Lean tries to multiply
  a matrix by the vector `K⁻¹ *ᵥ b` and reports a missing `HMul`. **Correction to FAILURES §D4:**
  a custom `PosDefC` predicate is not needed. The previous “no `PartialOrder ℂ`” error was obtained
  without opening `ComplexOrder`, not a Mathlib limitation.
- **Closing proof.** [`Fit.b126_nonneg`](../formal/Seams.lean) uses exactly `hK`,
  `hP`, `hP2`, and `hcomm`: it derives commutation with `K⁻¹`, rewrites
  `P * K⁻¹ = Pᴴ * K⁻¹ * P`, and applies `hK.inv.posSemidef.conjTranspose_mul_mul_same` followed by
  `Matrix.PosSemidef.re_dotProduct_nonneg`. No spectral theorem, inverse-positivity hypothesis, or
  `sorry` is added. Proof details and the axiom audit are in `results/formal/Seams.lean`.
- **Verification (independently rerun on the proof copy).** Command: `lean VerifyB126.lean`;
  exit 0, no warnings/errors. Output from `#print axioms b126_nonneg`:
  ```text
  'b126_nonneg' depends on axioms: [propext, Classical.choice, Quot.sound]
  ```
- **Smallest next step.** Install this proof and the two syntax repairs, and correct D4's outdated
  `PosDefC` advice in the source register when its owner updates `results/formal/`. The non-build
  [`statement stub`](stubs/A6_b126_positivity.lean) is archival only, not an open proof obligation.
- **Closed when (met for the intended target).** The theorem above compiles with unchanged logical
  hypotheses, standard three axioms, and explicit notation repairs. The unqualified Atlas statement
  remains refuted; it is not what this theorem proves.
