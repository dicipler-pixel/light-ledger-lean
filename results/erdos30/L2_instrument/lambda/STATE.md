# (I), the one missing quantity: what is measured, what is proved, what is left

Written 29 Nov during swarm `smx1ia8oo` (8 members, kimi-k3.1-pro, on "(I) uniform in q").

## 1. The quantity, exactly

`W_r(u) = #{circular gaps of uD that are ≥ r}`, `λ_r = E_u W_r`, `Γ(uD) = max gap`. Then
`W_r > 0 ⟺ Γ ≥ r`, and the exact bridge is

$$\lambda_r \;=\; v\big(\Pr(N=0; r-1) - \Pr(N=0; r)\big),$$

`Pr(N=0;s)` being the fraction of `(u,a)` with an empty `s`-window of `uD`. Measured pointwise with the
`r-1` term computed rather than borrowed from the neighbouring block (`lambda_point.json`):

| `c` | `r = c q log q` | `λ_r` over `q = 131…256` |
|---|---|---|
| 0.5 | 2–3 `q` | **7.44 … 18.97**, rising |
| 1.0 | 5–6 `q` | **0.579 … 1.584**, rising at fixed `t` |

So the floor a proof must deliver is `λ_0 ≈ 0.58` at `c = 1` and about `7` at `c = 0.5`, on this range.

**Two errors of mine, both caught by the sanity check `λ_r ≤ k`** (there are only `k` gaps per image), and
both worth recording because they are the kind that look right: the first "λ" table was the **window** mean
`kr/v`, a different object; and the first pointwise run used the tabulated `Pr(N=0)` at `r = (t−1)q`
instead of computing it at `r = tq − 1`, inflating `λ` by a factor `q` (185 instead of 1.4).

## 2. The sharpest sufficient condition (m6, d8, accepted)

For integer-valued `W` with `λ = E W`, `V = Var W`, `F = E[W(W−1)] ≥ 0`, `V = λ + F − λ²` exactly. Then for
`0 < δ < 1`

$$V < (1-\delta)\lambda \iff F < \lambda(\lambda-\delta)
\;\Longrightarrow\; \lambda > \delta \ \text{ and }\ \Pr(W>0) > \delta.$$

The degenerate law `λ = V = 0` is excluded by the strict form, so **no separate existence hypothesis is
needed** — this replaces the pair (I) + (II) by one inequality. Bernoulli shows the constant is sharp.

**Measured margin.** At `r ≈ k log q` the table gives `Var/λ ≤ 0.89`, so `δ = 0.11`; at `c = 0.5`,
`Var/λ ≈ 0.24`, so `δ ≈ 0.76`. **But the margin cannot hold uniformly in `r`**: `Var/λ → 1` as `λ → 0`, and
three rows of the 1240-row table exceed 1 (`q = 167, r = 1549`: `1.0429`; `q = 223, r = 2182`: `1.0273`;
`q = 167, r = 1503`: `1.0246`), all at `λ ≈ 0.01` where `W` is essentially Bernoulli. The margin is a
statement about fixed `c`, not about all `r`.

## 3. What cannot work, now proved (m6, d8)

The gap vector `{1, 2, 4, 6, …, 2k−2}` sums to `1 + k(k−1) = v` exactly and has maximum `2k−2`, so an
ensemble carrying it satisfies the gap-sum identity, gap distinctness, the Lipschitz consequence
`0 ≤ λ_r − λ_{r+1} ≤ 1`, and the whole **one-image** telescoping chain `Σ_r λ_r = v` — yet has `λ_r = 0` for
every `r ≥ 2k−1`, which includes `r = c q log q` for every fixed `c > 0` and large `q`. Checked at
`k = 4, 10, 42, 132, 257` (`13, 91, 1723, 17293, 65793`, all exactly `v`).

**So no single-image argument can produce a logarithmic-scale tail.** Cross-image (multi-multiplier)
information is indispensable. That is a theorem now, not a suspicion.

## 4. What is left

One inequality, at `r = c q log q` for fixed `c ≤ 1`:

$$\operatorname{Var}(W_r) \;<\; (1-\delta)\,\mathbb E W_r \quad \text{uniformly in } q,$$

equivalently the ordered-pair deficit `E[W_r(W_r−1)] < λ_r(λ_r − δ)`. Everything else — existence, the
fraction, the uniform constant — follows from it. Measured `δ = 0.11` at `c = 1` and `0.76` at `c = 0.5`.
