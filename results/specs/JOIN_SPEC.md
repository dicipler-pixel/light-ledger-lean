# Two joins: Schur inertia, and the Coxeter↔boost element bridge

Both are bounded questions with Lean answers. Environment as before: Lean 4.35.0, Mathlib
prebuilt, `lean file.lean`, sibling oleans at `.scratch/build` (Light), `.scratch/mg` (MatterGas),
`.scratch/fit/vkfull/votkp-lean-881386a` (VOTKP). At most two concurrent `lean` runs per member.

## Join 1 — is the Yang–Mills inertia certificate the corpus's Schur lift?

The two sides:

* **Corpus.** `LightBridges/Boundary.lean` proves the Schur *lift*: with `W = [−A⁻¹B; I]`,
  `boundary_lift_identity` gives `Wᴴ L W = Z` where `L = [[A,B],[C,D]]` and `Z` is the boundary
  form. That is the congruence, not an inertia statement.
* **Yang–Mills.** `SchurInertiaComparison.lean` proves the two sign transfers
  (`positive_subspace_mono`, `negative_trial_antitone`) and `SchurInertiaCount.lean` proves
  `one_negative_index_of_opposite_subspaces`: a codimension-one positive subspace plus a
  one-dimensional negative one forces `sigNeg Q = 1` and zero radical.

Nothing on either side states the step that links them. That step is **Haynsworth's inertia
additivity** for a Hermitian block matrix, and it is *not* in Mathlib (no `Matrix.schurComplement`).

Target (adjust hypotheses to whatever is true; do not weaken the conclusion silently):

```lean
/-- Haynsworth, finite: the inertia of a Hermitian block matrix is the inertia of `A` plus the
inertia of its Schur complement. -/
theorem inertia_add_schur {m n : Type*} [Fintype m] [Fintype n] [DecidableEq m] [DecidableEq n]
    (A : Matrix m m ℝ) (B : Matrix m n ℝ) (D : Matrix n n ℝ)
    (hA : A.PosDef) :
    let S := D - Bᵀ * A⁻¹ * B
    let H := Matrix.fromBlocks A B Bᵀ D
    sigPos (H.toQuadraticForm) = sigPos (A.toQuadraticForm) + sigPos (S.toQuadraticForm)
      ∧ sigNeg (H.toQuadraticForm) = sigNeg (A.toQuadraticForm) + sigNeg (S.toQuadraticForm)
```

If the quadratic-form API fights you, an equivalent and acceptable formulation is the congruence
alone plus Sylvester invariance: `H` and `[[A,0],[0,S]]` are congruent, and congruent forms have
equal signature. State whichever you prove, name it for what it is, and say in the report whether
it is the full Haynsworth statement or a step towards it.

Then answer, in words with the Lean behind it: **is the YM certificate the corpus's Schur lift plus
this lemma?** Say SAME, COROLLARY, or INCOMPARABLE and give the dictionary or the missing piece.

## Join 2 — does a reflection word realise a boost? (Coxeter ↔ Two Trees)

The two sides:

* **Coxeter** (`RankTwoClassification.lean`, integral model): the step `s₁ ∘ s₂` satisfies
  `step² = (ab − 2)·step − 1`, i.e. characteristic polynomial `X² − τX + 1` with `τ = ab − 2 ∈ ℤ`.
  Elliptic for `|τ| < 2`, parabolic at `|τ| = 2`, hyperbolic for `|τ| > 2`.
* **Two Trees**: a boost of length `ℓ = ln z` has Smith coordinate `Γ = (z−1)/(z+1)` and
  `tanh(ℓ/2) = Γ`; its trace in `SL(2,ℝ)` is `2cosh(ℓ/2) = √z + 1/√z`.

**The positive dictionary.** A `2×2` real matrix with `|trace| = t > 2` is hyperbolic; its
translation length satisfies `2cosh(ℓ/2) = t`, and its Smith coordinate satisfies
`Γ² = 1 − 4/t²`. Targets:

```lean
theorem cosh_log_sqrt (z : ℝ) (hz : 0 < z) :
    2 * Real.cosh (Real.log z / 2) = Real.sqrt z + 1 / Real.sqrt z

theorem gamma_sq_of_trace (t : ℝ) (ht : 2 < t) :
    (1 - 4 / t ^ 2) = ((t - 2) / (t + 2)) * ((t + 2) / (t - 2))⁻¹ * (1 - 4 / t ^ 2) -- REPLACE
```

(That second statement is a placeholder to show the shape — derive the correct identity yourself
and state it. The relation you want is between `Γ`, `t`, and `z`.)

**The obstruction.** `2cosh(ln 5 / 2) = 6/√5`, which is irrational, while every integral rank-two
Coxeter step has integer trace `ab − 2`. Trace is a conjugacy invariant, so **no integral Coxeter
step is conjugate to the `ln 5` boost**. Targets:

```lean
theorem cosh_log_five : 2 * Real.cosh (Real.log 5 / 2) = 6 / Real.sqrt 5

theorem no_integral_step_matches_log_five (a b : ℤ) :
    (a * b - 2 : ℝ) ≠ 6 / Real.sqrt 5
```

Say clearly whether the answer to "does a reflection word realise a boost?" is yes (give the
dictionary and the word), no (give the obstruction), or yes only after passing to a real
parameter. The honest expected outcome is the third; prove whichever is true.

## Rules

* Every theorem claimed must compile; paste the command, the output, and `#print axioms` (only
  `propext`, `Classical.choice`, `Quot.sound`).
* Never weaken a target silently: a partial result gets its own name and says which target it
  does not replace.
* A failure is a result: exact goal state, exact error, the smallest nearby true statement.
