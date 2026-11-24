# The sign wall, exactly

The corpus's wall claims — WPMK Thm 12/13 and Prop 14, Atlas B123/B124 — verified off the orthogonal
locus, with two corrections and one convention fixed. Nothing here is a new claim of the papers'; it
is the exact statement behind them.

## General neutral signature (Atlas B123)

For an idempotent `P` of rank `k` in `M_n(ℂ)`, the real tangent space is `T_P = {D : PD + DP = D}`,
of real dimension `4k(n−k)`. At `P₀ = diag(I_k, 0)` the tangent is `D = [[0,X],[Y,0]]` and

$$q(D)=\tfrac12\,\mathrm{Re}\,\mathrm{Tr}(D^2)=\mathrm{Re}\,\mathrm{Tr}(XY).$$

With `X = A+iB`, `Y = C+iE` this is `Tr(AC) − Tr(BE)`, a sum of `2k(n−k)` hyperbolic planes each of
inertia `(1,1)`. So the **inertia is `(2m, 2m, 0)`** with `m = k(n−k)` — neutral *and* non-degenerate.
Verified by explicit real Gram matrices for `(n,k) = (2,1), (3,1), (4,2), (5,2), (6,3)`: inertia
`(2,2,0), (4,4,0), (8,8,0), (12,12,0), (18,18,0)`, every nonzero eigenvalue exactly `±½`.

On the Hermitian slice `q` is positive semidefinite, which is why positivity of the *Hermitian* form
does not contradict neutrality of the full real tangent space.

## The chart, and the wall is `y = 0` (Atlas B124 / WPMK Thm 13)

`P(x,y) = (1+zw)⁻¹ [[1,w],[z,zw]]` with `z = x+iy`, `w = x+iy²`. Idempotent wherever `1+zw ≠ 0`
(checked to `1.4e-16`); self-adjoint exactly on `y = 0` **within the stated box `|x|, |y| < 1/4`**
(`wallChart_selfAdjoint_iff` in Lean carries that hypothesis). The box is not decoration: `y = −1` gives
`w = x + i = conj(z)`, so the chart is Hermitian there as well, and `P(0,1)` is undefined because
`1 + zw = x² + 2ix` vanishes at `x = 0`. A global "orthogonal iff `y = 0`" is false; the scoped one is
what the paper and Lean state. On
`x = 0`, with the metric `g = ½Tr(∂P∂P)` as `Seams.lean:506` defines it,

$$g(0,y)=\frac{\mathrm{diag}(1,-2y)}{(1-y^3)^2},$$

with inertia `(1,1,0)` for `y > 0`, `(1,0,1)` at `y = 0`, `(2,0,0)` for `y < 0` — positive, null,
indefinite, as the card says. **Convention:** the factor `½` matters; with `Tr(∂P∂P)` instead one gets
exactly twice this matrix.

## "Nilpotent push" is literal here (WPMK Prop 14)

On the wall, `D = P_y(x,0) = i(1+x²)⁻² [[−x, −x²],[1, x]]`, and

$$D\neq0,\quad PD+DP=D,\quad D^2=0,\quad D^\dagger\neq D,\quad q(D)=0,\quad \|D\|_F^2=(1+x^2)^{-2}>0.$$

Rank one, traceless. A tangent to *Hermitian* projectors at a Hermitian base point would be Hermitian;
`D` is not. So the phrase is exact for this null direction.

**But null does not imply nilpotent.** At `P₀ = diag(1,0)` the tangent `D₀ = [[0,1],[i,0]]` has
`q(D₀) = 0` while `D₀² = i·I`. The card's phrase is about this chart's wall velocity, not a general
equivalence, and it should be read that way.

## The ledger passes through, without Hermiticity

With `λ = 2+y/10`, `μ = 5+y/5`, `H = λP + μ(I−P)`: the algebraic resolvent identity
`(ζI−H)⁻¹ = (ζ−λ)⁻¹P + (ζ−μ)⁻¹(I−P)` needs no normality, so
`Tr(ζI−H)⁻¹ = 1/(ζ−λ) + 1/(ζ−μ)`. On the fixed contour `|ζ−2| = 2/5`, `λ` is inside and `μ` outside,
so

$$N=1,\qquad Z=\log(2+y/10),\qquad \frac{dZ}{dy}=\frac1{20+y}\neq0 .$$

Confirmed to 15 digits at `y = 0, ±0.1` and also at `±0.3`, i.e. beyond the paper's open box
`|y| < 1/4` (`|Z − log λ| ≤ 2e-16`). **The box is not needed for the ledger**: the argument requires
only `|λ − 2| < 2/5` and `|μ − 2| > 2/5`, which hold throughout, so the identity is not a
small-`y` statement. The box in the paper is there for the sign-wall discussion, not for this.

**`H` is non-Hermitian off the wall, Hermitian on it** — an earlier version of this note said
"non-Hermitian throughout", which is false: at `y = 0` the chart is `P = (x, x²; x, x²)/(1+x²)`, real
symmetric, so `H = 5I − 3P` is real symmetric there (at `(0,0)`, `H = diag(2,5)`; `‖H − H†‖ = 0`
exactly). The point stands and is stronger stated this way: **the argument never uses normality in
either case**, so the ledger's regularity is not a Hermitian phenomenon — it is a resolvent identity for
any idempotent `P`.

## The correction the record already had

`μ − λ = 3 + y/10 > 119/40` on the box, so the eigenvalues never meet — no exceptional point — but the
separation is **not** the constant `3` that B124's prose claims (`3.01` at `y = 1/10`). This is A5 in
`formal/FAILURES.md`, and it is the right correction.

Reproduce: [`scripts/wall_exact_checks.py`](scripts/wall_exact_checks.py) (exact SymPy plus matrix and
contour checks).
