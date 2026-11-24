# Finding — the mutual-information constant is not sharp on pure states

Theorem 3.7 of *The Weight Between and the Exit Line*:

> with `h(x) = −x log x − (1−x) log(1−x)` and `I_G = Tr h(C_A) + Tr h(C_B) − Tr h(C)`,
> `4 Tr X_A ≤ I_G`, **and the constant is sharp**.

The theorem is right and the proof is right — Trace Jensen with `f = h + 2x²`, whose `f'' = 4 −
1/(x(1−x)) ≤ 0` because `x(1−x) ≤ ¼`. The sharpness example, `C = ½I + rσ_x` with `I_G = 4r² + O(r⁴)`
and `Tr X_A = r²`, is also right. But it is a **mixed** state.

## On pure Slater states the constant is better, and exactly so

For a pure Gaussian state the global entropy vanishes, `S(A) = S(B)`, and `X_A` has eigenvalues
`ν(1−ν)`, so

$$I_G = 2\sum_i h(\nu_i),\qquad \operatorname{Tr}X_A = \sum_i \nu_i(1-\nu_i).$$

The scalar inequality

$$h(\nu)\ \ge\ 4\ln 2\;\nu(1-\nu),\qquad \text{equality exactly at } \nu = \tfrac12,$$

**is an inequality with a one-line argument, not a numerical finding.** Put `φ(ν) = h(ν)/(ν(1−ν))` on
`(0,1)`. Substituting `ν = (1+x)/2` gives

$$\phi=\frac{2\ln 2-g(x)}{x^{2}/2},\qquad g(x)=(1+x)\ln(1+x)+(1-x)\ln(1-x)=\sum_{k\ge1}\frac{x^{2k}}{2k(2k-1)},$$

so `φ ≥ 4 ln 2` is exactly `g(x) ≤ 2x² ln 2`, and since `g(x)/x²` increases in `|x|` (its series has
non-negative coefficients) the supremum is at `|x| = 1`, i.e. `2 ln 2`. Equality at `x = 0` only,
`ν = ½`; at the endpoints the inequality holds trivially with both sides zero while `φ → ∞`, so `½` is
the only interior equality case. The numerical check over `2·10⁵` points confirms the minimum value
`2.772589` but is not the argument. Hence

$$I_G\ \ge\ 8\ln 2\;\operatorname{Tr}X_A\ =\ 5.5452\,\operatorname{Tr}X_A ,$$

with equality for a region whose occupations are all `½` — a maximally mixed block, e.g. a maximally
entangled cut, or concretely `C(A) = ½[[I, I],[I, I]]` for any block size. The ratio `I_G/Tr X_A` at
`ν = ½` is exactly `8 ln 2 = 5.545177`, and it rises to `∞` as any `ν → 0` or `1`. So `8 ln 2` is
attained and sharp, and strictly better than the mixed-state `4`.

Independent check: 3,000 random pure Slater states on `6` modes with a `3|3` cut gave
`min I_G/Tr X_A = 5.6476`, never below `8 ln 2 = 5.5452`, and far above `4`.

## What to change

Print the constant with its class:

> `4 Tr X_A ≤ I_G`, sharp in the mixed class (`C = ½I + rσ_x` attains it as `r → 0`). For pure
> Slater states the sharper bound `8 ln 2 · Tr X_A ≤ I_G` holds, with equality on a maximally mixed
> block, so `4` is not sharp there.

This matters in practice because the paper's own use of the bound is on Slater states (§3, the PT
chain), where the constant `4` throws away a factor `2 ln 2 ≈ 1.39`.
