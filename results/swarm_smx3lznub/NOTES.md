# Swarm `smx3lznub` — the diameter constant, 30 Nov 2026

8 members, `moonshotai/kimi-k3.1-pro`, max effort, 150 min, briefed to improve the constant in
`d(k) >= k^2 - gamma k^{3/2}` below `1.88607`. The exact-data target is `gamma` near `1.47`
(see `results/erdos30/L1_analytic/SWARM_smx3gqycu.md`, two-branch law).

## Accepted

**m6 — the printed constant un-rounds, exactly.** COT's `1.88607` is a rounding of the exact coefficient of
their own displayed parameters. With `alpha = 944814/10^6`, `beta = 941259/10^6`,
`q = alpha*beta = 444657340413/500000000000`, one gets `d(k) >= k^2 - gamma k^{3/2}` for every `k >= 483` with

```text
gamma = 37721393/20000000 = 1.88606965,
gamma^2 - 4q = 538849/400000000000000 > 0,     1.88607 - gamma = 7/20000000,
2 sqrt(q) = 1.8860696496428757.
```

All verified exactly here. m6 also proves `2 sqrt(q)` is the best uniform coefficient extractable from that
fixed inequality (its remainder divided by `k^{3/2}` tends to `0`). This is precision recovery, **not** a new
certificate: it improves COT's printed value and nothing else. The ordering to quote is
`1.8856180972` (starred frontier equivalent) `<` tree WT `1.8860636456` `<` **m6's `1.88606965`** `<` COT
printed `1.88607` — an ordering, not a rank.

**m3 — a sharp no-go for the Cartesian-packing class.** The proof class is: form `B = A^d`, take nonnegative
weights on an integer box `m_1 × … × m_d`, bound the second moment coordinatewise by `r_A(v) <= 1`, and apply
Cauchy–Schwarz on a containing rectangular box. Its envelope is exactly

```text
B(k) = max_{m >= 1} (k^2 m/(k+m-1) - m) = k^2 + k - 1 - 2k sqrt(k-1)   (real relaxation),
```

attained by the one-dimensional unweighted grid, and `lim_{k} (k^2 - B(k))/k^{3/2} = 2`. So **no choice of
dimension, shift subset, box or nonnegative weights beats `gamma = 2`** in this class.

*Verified here:* (i) the closed form — maximising `phi(k,m)` over real `m` gives `m* = k sqrt(k-1) - k + 1` and
`phi(m*) = (k - sqrt(k-1))^2`, exactly the stated formula; (ii) the one-dimensional engine — with
`f(x) = #{t < m : x - t ∈ A}`, `sum f = km`, support size `D+m`, and `sum f^2 <= km + m(m-1)`, Cauchy–Schwarz
gives `(km)^2 <= (km+m(m-1))(D+m)`, i.e. `D >= phi(k,m)`, which is the stated bound *verbatim*, so the envelope
is the classical Erdős–Turán chain and `B(k)` is its exact maximum over window lengths; (iii) the limit —
`(k^2 - B(k))/k^{3/2}` is `1.78` at `k=28`, `1.95` at `k=483`, tending to `2`.
*Not verified here:* the multi-dimensional reduction that no dimension/box/weighting improves on the 1-D value.
That is m3's proof and the load-bearing step, so it is **attributed, not asserted**.

**Why it matters.** It closes a route: lifting a product set into higher dimensions with nonnegative weights
cannot reach `1.886`, however the box and weights are chosen. That is consistent with the literature — every
improvement below `2` is non-Cartesian — so effort on this lane belongs in signed smoothing and higher moments.

## Files

`m3_tensor_nogo.md`, `m3_tensor_nogo_verify.py`, `m6_unround_bound.md`, `m6_verify_unrounding.py`.
