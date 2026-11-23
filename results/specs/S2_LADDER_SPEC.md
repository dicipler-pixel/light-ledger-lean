# S2, and the ladder check

Environment as before: Lean 4.35.0, Mathlib prebuilt, `lean file.lean`; sibling oleans at
`.scratch/build` (Light), `.scratch/mg` (MatterGas), `.scratch/fit/vkfull/votkp-lean-881386a`
(VOTKP). At most two concurrent `lean` runs each. Work in your own directory; do not modify
`results/`, the sibling libraries, or the repo's `.lean` files.

The paper under test: *The Weight Between and the Exit Line* v4, 4 Nov 2026,
DOI 10.5281/zenodo.23969285. Its text is at `.scratch/fit/src/wb_exit_v4.txt`.

## Direction 1 — S2-C: the complex quarter bound

The paper claims `X_A ≤ ¼` for the cross block of a complex correlation matrix. The corpus proves
`MatterGas.boundary_le_local_defect` over `ℂ` and `MatterGas.local_defect_le_quarter` over `ℝ`
only, so the join needs the complex quarter bound:

```lean
theorem local_defect_le_quarter_C {m : Type*} [Fintype m] [DecidableEq m]
    (A : Matrix m m ℂ) (hA : A.IsHermitian) :
    A - A * A ≤ (1/4 : ℝ) • (1 : Matrix m m ℂ)
```

Proof route: `rw [Matrix.le_iff]`, then `¼•1 − (A − A²) = (½•1 − A)ᴴ * (½•1 − A)`, a Gram matrix.
The difficulty is not mathematics but scalar-algebra friction between `(1/4 : ℝ) • 1`,
`(1/2 : ℂ) • 1` and `star (1/2 : ℂ)`. Try `Algebra.smul_def`, `map_ofNat`, `Complex.conj_ofReal`,
`noncomm_ring`. If it resists, record the exact goal.

Then the corollary the paper wants:

```lean
theorem boundary_le_quarter_C {m n} [Fintype m] [Fintype n] [DecidableEq m] [DecidableEq n]
    (C : Matrix (m ⊕ n) (m ⊕ n) ℂ) (h0 : 0 ≤ C) (h1 : C ≤ 1) :
    MatterGas.boundary C ≤ (1/4 : ℝ) • (1 : Matrix m m ℂ)
```

## Direction 2 — S2-SPECTRUM: the two-sided claim

The paper: `X_A = C_AB C_BA` and `X_B = C_BA C_AB` share their positive spectrum. That is the
classical fact that `AB` and `BA` have the same nonzero spectrum. State and prove it in the finite
matrix form you find cleanest — for example that the characteristic polynomials agree up to a power
of `X`, or that the ranks of `AB - λ` and `BA - λ` agree for `λ ≠ 0`, over `ℂ` (or `ℝ`).
Mathlib has `Matrix.det_xy_sub_yx`-style lemmas and `Matrix.charpoly_mul_comm`; check what exists
before proving anything from scratch. Say exactly what you proved and what it does and does not
give (the paper's "same positive spectrum" is about eigenvalues of Hermitian PSD blocks).

## Direction 3 — LADDER-CONSISTENCY: two papers, two spacings

The new paper (p. 1) gives the ladder spacing `Δ = 2π K'(k)/K(k)` with `k = v'/w'` taken from the
Hermitian band hidden in the opened one. `Matter at a Scale`/`Matter, Then On Down` derive a
spacing `Δ = 4π K(ũ)/K'(ũ)` (MTOD §1, citing *The Angle Between the Rails*).

Those differ by a factor 2 and by `K ↔ K'`. Decide whether they are the same formula under the
complementary modulus (`k ↔ √(1−k²)`) or genuinely different. Do it numerically and exactly:
compute both expressions for a grid of moduli, and — more decisively — compute the *actual*
entanglement-ladder spacing for a concrete fermionic chain at several points and compare with both.
If they disagree, say which one the numbers support and with what residual. This is the check the
author most needs: it decides whether the two papers' spacing formulas are one formula or two.

## Direction 4 — LADDER-NUMERIC: do the paper's ladder numbers reproduce?

The paper reports, at 200 sampled gapped parameter points: eigenvector residual below `8e-12`,
spacing accurate to `2e-8`, phase to `4e-7`, and inside/outside verdict correct at 200/200. The
weighted operator is `T_R = ½{X + ½, H}_R` with the half-chain correlation block `X`.
Rebuild the smallest faithful case you can (two-band `H(k)`, lower band filled, half-chain block),
compute the low-index eigenvectors of `T_R`, and check: equal spacing, the value of the spacing
against `2πK'/K`, the phase against `πF(arcsin s | k)/K(k)` with `s = uw/(w² − v'²)`, and the
inside/outside verdict. Report what reproduces and at what residual. If the construction is
under-specified in the paper, say exactly which choice you had to make.

## Rules

Every theorem must compile; paste the command, output and `#print axioms` (only propext,
Classical.choice, Quot.sound). Never weaken a target silently. A failure is a result: exact goal
state, exact error, smallest nearby true statement, and what a retry needs.
