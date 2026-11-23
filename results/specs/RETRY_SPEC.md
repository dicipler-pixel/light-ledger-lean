# Next formalization round — the two open items, and a retry folder

Same environment as before (Lean 4.35.0, Mathlib prebuilt, `lean file.lean`, `LEAN_PATH` preset;
the three sibling libraries are at `.scratch/build`, `.scratch/mg`, `.scratch/fit/vkfull/votkp-lean-881386a`).
Read `results/formal/README.md` and `results/formal/FAILURES.md` first: this round exists to close
two entries of that register, and to package the rest so they can be retried later.

## Target 1 — the contour ledger for a diagonal K (FAILURES.md §B3, §A4)

WPMK Prop. 10(c) defines

    Z_Γ(K) = (1/2πi) ∮_Γ log z · Tr(z − K)⁻¹ dz

and claims `Z_Γ(K) = Σ_j log λ_j` on a cluster. For a **diagonal** K nothing but Cauchy's formula
is needed, and Mathlib has it. Target statement, verbatim:

```lean
open scoped Real
open Complex

noncomputable def resolventTrace (K : Matrix (Fin n) (Fin n) ℂ) (z : ℂ) : ℂ :=
  (z • (1 : Matrix (Fin n) (Fin n) ℂ) - K)⁻¹.trace

/-- The contour ledger of a diagonal matrix is the sum of `f` over its eigenvalues. -/
theorem ledger_diagonal {n : Type*} [Fintype n] [DecidableEq n]
    (f : ℂ → ℂ) (lam : n → ℂ) (c : ℂ) (R : ℝ)
    (hR : 0 < R) (hlam : ∀ i, lam i ∈ Metric.ball c R)
    (hf : ContinuousOn f (Metric.closedBall c R))
    (hfd : ∀ z ∈ Metric.ball c R, DifferentiableAt ℂ f z) :
    (2 * (Real.pi : ℂ) * Complex.I)⁻¹ *
        ∮ (z : ℂ) in C(c, R), f z * resolventTrace (Matrix.diagonal lam) z
      = ∑ i, f (lam i)
```

Useful Mathlib lemmas (found in this Mathlib):
* `Complex.two_pi_I_inv_smul_circleIntegral_sub_inv_smul_of_differentiable_on_off_countable`
  — Cauchy's formula for a point `w` inside the disc.
* `CircleIntegrable` and its `sum` / `finsum` lemmas for linearity of `∮`.
* `Matrix.diagonal`, `Matrix.trace_diagonal`, `Matrix.inv_diagonal` (or prove the inverse entrywise).

Then, on top of it, the shift and scale laws the paper actually uses:

```lean
/-- WPMK (7), first half: the shift law, as a statement about the ledger. -/
theorem ledger_shift_log {n : Type*} [Fintype n]
    (lam : n → ℂ) (c : ℂ) (h : ∀ i, lam i ≠ 0) (h' : ∀ i, lam i + c ≠ 0) :
    (∑ i, Complex.log (lam i + c)) = (∑ i, Complex.log (lam i)) + ∑ i, Complex.log (1 + c / lam i)
```

If `ledger_diagonal` resists, say exactly where and keep the failure: a worked special case
(`n = Fin 1`, or `f = fun _ => 1` where Cauchy reduces to `∮ (z−w)⁻¹ dz = 2πi`) is a legitimate
partial result, but it does **not** replace the target.

## Target 2 — Atlas B126's positivity under `K = K† > 0` (FAILURES.md §A6)

B126 prints `q_C(b) ≥ 0` with no hypothesis; the counterexample in `Refutations.lean`'s register
(`K = [[2,9],[0,5]]`) shows `K = K† > 0` is needed. Prove the positive form:

```lean
/-- B126's positivity, with the hypothesis the card omits. -/
theorem b126_nonneg {n : Type*} [Fintype n] [DecidableEq n]
    (K : Matrix n n ℂ) (hK : K.PosDef)
    (P : Matrix n n ℂ) (hP : Pᴴ = P) (hP2 : P * P = P) (hcomm : P * K = K * P)
    (b : n → ℂ) :
    0 ≤ (star b ⬝ᵥ (P * K⁻¹ *ᵥ b)).re
```

The proof should be short: `P` commutes with `K⁻¹`, so `P * K⁻¹ = P * K⁻¹ * P` (use
`hP2` and `hcomm`), hence `b† (P K⁻¹) b = (P b)† K⁻¹ (P b)`, and `K⁻¹` is positive definite.
If `Matrix.PosDef` on `ℂ` does not give `K⁻¹` positivity directly, either find the right lemma
(`Matrix.PosDef.inv`, `Matrix.PosDef.inv_mul_posSemidef` …) or state the needed positivity as an
explicit hypothesis and prove the reduction — and say so in the report.

## Target 3 — the retry folder (no Lean required)

Create `results/retry/` with one file per open item drawn from `FAILURES.md`, plus `INDEX.md`:

```
results/retry/
  INDEX.md                     one table: id, claim, why it failed, next step, size (S/M/L)
  A4_contour_branch.md         the ellipse counterexample; what a formal statement would need
  B1_alpha0_general.md         now closed by alpha0_cube_bound — record it as CLOSED with the link
  B2_wall_metric.md            now closed by wallChart_metric_formula — CLOSED
  B3_contour_ledger.md         this round's target 1; write it for whichever outcome eventuated
  B4_central_charge.md
  B5_census_exit.md
  B6_neutrino_ledger.md
  B7_readings.md
  C1_coefficient.md  C2_filter_digits.md  C3_k2.md
  A6_b126_positivity.md        this round's target 2
  stubs/                       one .lean per item that has a Lean statement, with `by sorry`
                               and a header `-- NOT IN BUILD — retry stub`, excluded from build.sh
```

Each `.md` must carry: the exact claim with its paper locator, the exact obstruction, the smallest
next step, and what would count as closed. Keep them short and actionable — this is a work queue,
not prose.

## Rules

* Every theorem claimed must compile; paste the command, the output, and `#print axioms` (only
  `propext, Classical.choice, Quot.sound`).
* Do not weaken a target. A partial result gets its own name and a note saying which target it
  does not replace.
* A target that resists is a result: record the exact goal state and error, and write its retry
  file.
