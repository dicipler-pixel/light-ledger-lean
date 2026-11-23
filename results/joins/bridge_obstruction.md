# Join 2, obstruction side

## Result

All requested targets are proved in `BridgeObstruction.lean`, without changing their statements:

- `cosh_log_five` is exactly
  `2 * Real.cosh (Real.log 5 / 2) = 6 / Real.sqrt 5`.
- `irrational_six_div_sqrt_five` proves `Irrational (6 / Real.sqrt (5 : ℝ))`.
- `no_integral_step_matches_log_five` is exactly the requested statement
  `(a * b - 2 : ℝ) ≠ 6 / Real.sqrt 5` for all `a b : ℤ`.
- `no_integral_step_conj_log_five_boost` turns the numerical obstruction into a
  conjugacy obstruction.  For matrices of any finite size, if `step.trace` is the
  integer Coxeter trace and `boost.trace = 2 * Real.cosh (Real.log 5 / 2)`, then
  `step ≠ M * boost * M⁻¹` for every invertible `M`.

The auxiliary general identity `cosh_log_sqrt` also proves the Two Trees formula
for every `z > 0`; this is an extra result, not a replacement for either target.

## Proofs

For `z > 0`, Mathlib's `Real.exp_half` and `Real.exp_log` give
`exp (log z / 2) = sqrt z`.  Expanding `Real.cosh_eq` and using `Real.exp_neg`
then yields

`2 cosh (log z / 2) = sqrt z + 1 / sqrt z`.

At `z = 5`, clearing the nonzero denominator and using `(sqrt 5)^2 = 5` proves
that the right side is `6 / sqrt 5`.

`Nat.Prime.irrational_sqrt` shows that `sqrt 5` is irrational.  Since `6` is a
nonzero rational, `Irrational.ratCast_div` shows that `6 / sqrt 5` is irrational.
An integer is rational, so it cannot equal `ab - 2` after casting to `ℝ`.
Finally, `Matrix.trace_conj` proves invariance of trace under conjugation by an
invertible matrix, which gives the explicit matrix corollary.

## Scope of the conclusion

This rules out conjugacy between an **integral** rank-two Coxeter step, whose
trace has the stipulated form `ab - 2` with `a b : ℤ`, and a boost of the exact
length `log 5` (in a representation where that boost has the stated trace).
The obstruction is trace irrationality, not a failure of hyperbolicity.

It does **not** rule out a real-parameter Coxeter dictionary, and it does not
show that other boosts fail to have integral Coxeter realizations.  In particular,
the positive Smith-coordinate/trace/Gamma bridge is unaffected.  For this exact
`log 5` boost any realization using the same Coxeter trace formula must therefore
leave the integral parameter regime; this file does not construct that
real-parameter realization, which belongs to the positive direction.

## Verification

The statement is now `Fit.no_integral_step_conj_log_five_boost` in
[`../formal/Joins.lean`](../formal/Joins.lean). Check it with the package build, which prints the
axiom list for every theorem:

```text
cd results/formal && ./build.sh
```

(The original verification ran in a worker directory under `.ultramath/`, which is transient and no
longer exists; the axioms below are the ones that run printed, and `build.sh` reproduces them.)

Exit status: `0`.  Output (also saved in `verification.txt`):

```text
'exp_log_div_two' depends on axioms: [propext, Classical.choice, Quot.sound]
'cosh_log_sqrt' depends on axioms: [propext, Classical.choice, Quot.sound]
'cosh_log_five' depends on axioms: [propext, Classical.choice, Quot.sound]
'irrational_sqrt_five' depends on axioms: [propext, Classical.choice, Quot.sound]
'irrational_six_div_sqrt_five' depends on axioms: [propext, Classical.choice, Quot.sound]
'no_integral_step_matches_log_five' depends on axioms: [propext, Classical.choice, Quot.sound]
'not_conj_of_trace_ne' depends on axioms: [propext, Classical.choice, Quot.sound]
'no_integral_step_conj_log_five_boost' depends on axioms: [propext, Classical.choice, Quot.sound]
```

No target was weakened and no placeholder remains.
