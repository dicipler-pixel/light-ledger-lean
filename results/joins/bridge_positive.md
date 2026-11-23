# Join 2: positive bridge

## Result

The requested identity and the replacement for the placeholder are proved, with no `sorry`, in `BridgePositive.lean`.

For `z > 0`, put

- `ℓ = Real.log z`,
- `Γ = (z - 1) / (z + 1) = Real.tanh (ℓ / 2)`,
- `t = Real.sqrt z + 1 / Real.sqrt z = 2 * Real.cosh (ℓ / 2)`.

Then the correct relation is `Γ ^ 2 = 1 - 4 / t ^ 2`.

The theorem `gamma_sq_of_trace` states this under the dictionary assumptions `2 < t`, `t = 2 * cosh (ℓ/2)`, and `Γ = tanh (ℓ/2)`. The theorem `gamma_sq_of_z` states the same conclusion directly under the two displayed `z`-coordinate definitions. Thus the placeholder is replaced by `Γ² = 1 - 4/t²`, not by a tautology involving `(t-2)/(t+2)` and its inverse.

## Derivation

The proof uses `Real.log_sqrt` and `Real.exp_log` to obtain `exp (log z / 2) = sqrt z`. Expanding `cosh` then gives the exact target `cosh_log_sqrt`. Expanding `tanh = sinh / cosh` gives `tanh_log_div_two`.

Independently, `Real.cosh_sq_sub_sinh_sq` gives

`tanh² x = sinh² x / cosh² x = 1 - 1 / cosh² x = 1 - 4 / (2 cosh x)²`.

This is `tanh_sq_of_two_cosh`. Substituting `x = ℓ/2` proves `gamma_sq_of_trace`; substituting `x = log z / 2` and the two coordinate formulas proves `gamma_sq_of_z`. Equivalently, direct algebra in the `z` coordinates is `t² = z + 2 + z⁻¹`, so `(t² - 4)/t² = ((z-1)²/z)/((z+1)²/z) = Γ²`.

The proof of the algebraic identity does not need `ht : 2 < t`; `ht` is retained in `gamma_sq_of_trace` to state the hyperbolic regime requested by the task. This file proves the scalar trace/Smith-coordinate bridge. It does not claim to prove the general matrix classification or the integral-Coxeter obstruction (the separate negative direction).

## Verification

The five statements are `Fit.cosh_log_sqrt`, `Fit.tanh_log_div_two`, `Fit.tanh_sq_of_two_cosh`,
`Fit.gamma_sq_of_trace` and `Fit.gamma_sq_of_z` in [`../formal/Joins.lean`](../formal/Joins.lean),
checked by the package build:

```text
cd results/formal && ./build.sh
'cosh_log_sqrt' depends on axioms: [propext, Classical.choice, Quot.sound]
'tanh_log_div_two' depends on axioms: [propext, Classical.choice, Quot.sound]
'tanh_sq_of_two_cosh' depends on axioms: [propext, Classical.choice, Quot.sound]
'gamma_sq_of_trace' depends on axioms: [propext, Classical.choice, Quot.sound]
'gamma_sq_of_z' depends on axioms: [propext, Classical.choice, Quot.sound]
```

Exit status: 0. There are no additional axioms and no partial replacement targets.
