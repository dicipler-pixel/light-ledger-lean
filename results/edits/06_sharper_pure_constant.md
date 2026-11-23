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

follows by minimising `h(ν)/(ν(1−ν))`; the minimum is `4 ln 2 = 2.772589` at `ν = ½` (checked on
`2·10⁵` points). Hence

$$I_G\ \ge\ 8\ln 2\;\operatorname{Tr}X_A\ =\ 5.5452\,\operatorname{Tr}X_A ,$$

with equality for a region whose occupations are all `½` — a maximally mixed block, e.g. a maximally
entangled cut. So `8 ln 2` is attained and sharp, and it is strictly better than `4`.

Independent check: 3,000 random pure Slater states on `6` modes with a `3|3` cut gave
`min I_G/Tr X_A = 5.6476`, never below `8 ln 2 = 5.5452`, and far above `4`.

## What to change

Print the constant with its class:

> `4 Tr X_A ≤ I_G`, sharp in the mixed class (`C = ½I + rσ_x` attains it as `r → 0`). For pure
> Slater states the sharper bound `8 ln 2 · Tr X_A ≤ I_G` holds, with equality on a maximally mixed
> block, so `4` is not sharp there.

This matters in practice because the paper's own use of the bound is on Slater states (§3, the PT
chain), where the constant `4` throws away a factor `2 ln 2 ≈ 1.39`.
