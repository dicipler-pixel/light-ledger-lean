# B3 — contour ledger for diagonal $K$

**Status: CLOSED for diagonal `K`; OPEN for general `K` and for the contour shift law.**
The diagonal integral is proved and installed as `Fit.ledger_diagonal` in
`results/formal/Seams.lean`; the branch-repaired shift law is proved; the verbatim unrestricted
shift proposition is refuted. What remains is the general (non-diagonal) `K`, which needs the
spectral theorem, and the branch hypothesis on the contour itself (see A4). Size: L for general
`K`; S for the record-keeping.

- **Exact claim / locator.** WPMK Prop. 10(c), Appendix A.6:
  $Z_\Gamma(K)=\sum_j\log\lambda_j$ on a selected cluster, followed by eq. (7)'s shift and scale
  laws. Target 1's `ledger_shift_log` and its displayed `ledger_diagonal` theorem are retained in
  [`stubs/B3_contour_ledger.lean`](stubs/B3_contour_ledger.lean). The stub is not evidence.
- **Exact obstruction and resolution.** The spec defines `resolventTrace` on `Matrix (Fin n) (Fin n) ℂ`
  but applies it at generic finite `n`; Lean expects `Fin ?m → ℂ` and receives `n → ℂ`.
  `Fit.ledger_diagonal` in [`../formal/Seams.lean`](../formal/Seams.lean) generalizes only this
  helper, leaves the displayed theorem unchanged, and proves `ledger_diagonal` by the diagonal
  resolvent trace, finite-sum circle-integral linearity, and Cauchy's formula.
- **False shift target, formally refuted.** For `n = Fin 1`, `lam _ = -1`, `c = 2`, both nonzero
  hypotheses hold, but the requested identity says `log 1 = log (-1) + log (-1)`, hence `0 = 2πI`.
  The same file's `ledger_shift_log_claim_false` proves the negation of the Type-0 target instance.
  Its `ledger_shift_log_of_arg_mem` proves the nearby true law after adding
  `(lam i).arg + (1 + c / lam i).arg ∈ Set.Ioc (-π) π` for each index. This repaired theorem does
  **not** prove or replace the false verbatim target.
- **Verification (independently rerun on the proof copy).** Command: `lean VerifyContour.lean`;
  exit 0. Output:
  ```text
  'resolventTrace_diagonal_of_ne' depends on axioms: [propext, Classical.choice, Quot.sound]
  'ledger_diagonal' depends on axioms: [propext, Classical.choice, Quot.sound]
  'ledger_shift_log_claim_false' depends on axioms: [propext, Classical.choice, Quot.sound]
  'ledger_shift_log_of_arg_mem' depends on axioms: [propext, Classical.choice, Quot.sound]
  ```
  The theorem now lives in [`../formal/Seams.lean`](../formal/Seams.lean); the original elaboration error is recorded in `results/formal/FAILURES.md` §D5.
- **Finite post-Cauchy laws also checked.** the ledger block of [`../formal/Seams.lean`](../formal/Seams.lean)
  proves `Fit.ledger_shift_log_real` on the paper's positive-real domain,
  `Fit.diagonalLogLedger_shift_of_arg`, and the complex/real scale laws
  `Fit.diagonalLogLedger_scale` / `Fit.realDiagonalLogLedger_scale`. These are finite sums, not
  contour evaluations, and are not presented as replacing `ledger_diagonal`. Independent command
  `lean VerifyLedgerFinite.lean` exited 0; relevant axiom output was:
  ```text
  'Fit.diagonalLogLedger_shift_of_arg' depends on axioms: [propext, Classical.choice, Quot.sound]
  'Fit.ledger_shift_log_real' depends on axioms: [propext, Classical.choice, Quot.sound]
  'Fit.diagonalLogLedger_scale' depends on axioms: [propext, Classical.choice, Quot.sound]
  'Fit.realDiagonalLogLedger_scale' depends on axioms: [propext, Classical.choice, Quot.sound]
  ```
- **Smallest next step (what is left).** Prove the general-`K` statement, which needs the spectral
  theorem and the Riesz projector; the diagonal case is done and installed. Amend the paper's printed
  shift law to the positive-real or argument-sum domain; do not retry the unmodified `ledger_shift_log`. Formulate the contour shift/scale statement with
  cut admissibility under [A4](A4_contour_branch.md). Any other repair needs a new explicit name.
- **Closed when.** The checked diagonal, shift, and scale components are installed with verification,
  the false spec target is marked refuted/superseded, and the paper's contour eq. (7) has its branch
  hypotheses made explicit. The verbatim combined Target 1 cannot be marked proved: its helper does
  not elaborate and its unrestricted shift law is false.
