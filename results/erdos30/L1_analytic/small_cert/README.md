# The small certificate: `γ = 0.9432684` at `m = 32`, `L = 4`, `R = 16`

Swarm `smx34t3pt` member m8, 30 Nov. Verified here independently, from the stored boundary matrix alone.

**Why it matters.** The `0.9428095` certificate has **12,289 covering inequalities** and was *supplied
upstream* — the project replayed it but did not build it. This one is built here, has **129 covering
inequalities**, 16 kernels, and is small enough to check by hand. It beats Hou–Zhao's certified
`0.9434925907` by `2.2×10⁻⁴`. It does **not** beat the project's own `0.9428095`, so it is a *witness that
the machinery works end to end at a size one can audit*, not a new best.

## Statement

Kernels: `ℓ = 1…16`, `p^(ℓ) = 1/(2ℓ)` on `[16−ℓ, 16+ℓ) ⊂ Z_32`; weights `λ_ℓ = 4ℓ³/16⁴` (`ℓ < 16`),
`λ_16 = 31/256`; `m = 32`, `L = 4`, `n = Lm = 128`; boundary vectors `w^(ℓ) ∈ (1/10⁹)Z^128` with `w_j = 1`
for `j ≥ 128` (the integer matrix is `W_m32L4.npy`). Then

$$a = \frac{341}{256},\qquad
b = \frac{87552004813694239499941}{131072000000000000000000} = 0.6679687867255725,\qquad
\gamma^2 = ab = 0.8897552979430478,$$

$$\gamma \le 0.9432684124590666 \;<\; 0.9434925907 \ (\text{Hou–Zhao}), \qquad \gamma^2 - \tfrac89 = +8.664\times10^{-4}.$$

All 129 covering inequalities `Σ_r λ_r Σ_i p_i^(r) w^(r)_{q+i} ≥ 1` hold, with minimum exactly `1`, attained
only at `q = 128`; `λ` sums to `1` exactly; `b > 0`. So Hou–Zhao's Theorem 2.1 applies.

## Reproduce

```sh
python3 check_m32_independent.py    # my independent check: reads W_m32L4.npy only
python3 cert_m32.py                 # the member's construction (rounds the QP optimum, repairs, prints all)
```

`check_m32_independent.py` uses none of the member's functions: it rebuilds `p`, `λ`, the covering, `a`, `b`
and the enclosure of `γ` from `W_m32L4.npy` in `Fraction` arithmetic. Output: min covering `= 1` at
`q = 128`, `a = 341/256`, `b = 0.6679687867255725`, `γ ≤ 0.9432684124590666`, `γ < 0.9434925907`.

## One caution, from a correction to the report

m8's write-up states the family's closed forms as `b = (2n²−1)/(3(n²−1))` and
`γ² − 8/9 = (2n²+1)/(9n²(n²−1))`. **Those are not exact.** The correct forms — consistent with the
certificate's own `b = 524289/786432`, with m8's own `ν = (n²−1)/(3n)`, and with m2's independently
re-solved QP — are

$$b = \frac{2n^2+1}{3n^2},\qquad \gamma^2 - \frac89 = \frac{2}{9n^2} - \frac{1}{9n^4}.$$

They agree with m8's to about twelve digits, which is why the difference was missed; do not quote any
difference "of order `10⁻¹²`" from m8's formula, e.g. its claim that the project certificate sits
`1.6×10⁻¹²` above the family optimum, since the formula's own error is `4.8×10⁻¹²` at `n = 512`.
