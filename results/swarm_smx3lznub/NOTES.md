# Swarm `smx3lznub` — the diameter constant, 30 Nov 2026

8 members, `moonshotai/kimi-k3.1-pro`, max effort, 150 min, briefed to improve the constant in
`d(k) >= k^2 - gamma k^{3/2}` below `1.88607`. The exact-data target is `gamma` near `1.47`
~~(see `results/erdos30/L1_analytic/SWARM_smx3gqycu.md`, two-branch law)~~ (**Corrected 1 Dec 2026 (housekeeping, see ERDOS30_MASTER_RECORD_v1 §8):** that file contains no 1.47; its law concerns `inf ab(m) → 8/9`, a diameter constant ≥ `1.8856`. The `1.47` is the empirical value `2 × (h(N) − √N)/N^{1/4}` at the exact optima `k ≤ 28` (ratio `0.64–0.86`). Along the best constructions the same ratio falls: `0.74` at `k = 89`, `0.54` at `293`, `0.37` at `2,046`, `0.23` at `3,999` — constructions are lower bounds, so this neither proves nor refutes).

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

**m5 — the best value on this lane: `gamma = 94303/50000 = 1.88606` for every `k >= 483`.** From refining COT's
scalar WT certificate from grid `N=100` to `N=200` and rounding to a six-atom exact rational strong WT-triple
(`certificate.json`; `verify_certificate.py`; 401 step-function convolutions, two L2 energies and the exact
square comparison, all rational). Consequences verified here: `alpha = 0.9448192821856711…`,
`beta = 0.9412383447940332…`, `2 sqrt(alpha beta) = 1.8860542275278593` (matching), `gamma^2 - 4 alpha beta =
2.177e-05 > 0`, `1.88607 - gamma = 1/100000` exactly, and the improvement over COT's published *unrounded*
witness is `1.3492e-05` — so this is a better triple, not a rounding. The ordering, written out rather than
ranked:

```text
1.8856180972  (starred frontier equivalent)
1.8860543     (m5's 2 sqrt(alpha beta))
1.88606       (m5's rational gamma)          <- best produced on this lane
1.8860636456  (this tree's WT-triple)
1.88606965    (m6's exact un-rounding)
1.88607       (COT printed)
```

**m7 — a second sharp no-go, for a different class, also at `gamma = 2`.** For weighted first-moment short-order
certificates with arbitrary `c_r >= 0`, integer rearrangement plus weight-level/mediant decomposition reduces
every certificate to initial order segments, giving the exact envelope

```text
max_s B_s,  B_s = ((k s - q_s)(k s - q_s + 1))/(s(s+1)),  q_s = s(s+1)/2,
```

verified here for `s` in the valid range `q_s <= k s`: `(k^2 - B)/k^{3/2}` runs `1.5495, 1.6484, 1.6938,
1.7461, 1.8680, 1.9416, 1.9597` at `k = 10, 16, 20, 28, 100, 483, 1000`, increasing to `2`, and the envelope
statement `B_s <= k^2 - 2k^{3/2} + 6k` holds at every `k` tested. **This is not a restatement of m3's no-go**:
the envelopes cross (`1.9416` here against `1.9525` for m3 at `k=483`), so neither class contains the other,
while both limit to `gamma = 2`. Two different arguments converging on the same constant. Also recorded as m7's:
the boundary-gap curvature refinement with numerator `E_l = l(l-1)(l+1)^2/6` moves only `Theta(k)` and not
`gamma`, and the optimal `k = 24, 26, 28` rulers cover all differences through `floor(k^{3/2})`, which blocks the
obvious small-difference density idea.

**A trap for anyone rechecking m7's formula.** Allowing `s` with `q_s > ks` makes both factors negative and their
product spuriously large — a first check of mine "broke" the bound at `k=10` for that reason. The constraint
`q_s <= ks` is part of the statement.

**m8 — the third no-go, and a different KIND of obstruction: transmission, not a ceiling.** For the
ordered-gap/contiguous-window method — a ruler's windows `x_{r,i} = a_{i+r} - a_i` are distinct integers, and
discarding all further geometry leaves a rank relaxation — the exact optimum is

```text
B = max_{2 <= j <= k-1} ( b_{k-j+1} + j(j+1)/2 - 2 ),
```

attained by release-sorted greedy assignment. For any nondecreasing integer lower bounds `b_m <= d(m)` of the
form `m² − γm^{3/2} ± O(m)`, the resulting diameter bound differs from `k² − γk^{3/2}` by `O(k)` — so **the
class transmits γ unchanged and cannot improve it**. Verified here numerically: with
`b_m = round(m² − γm^{3/2})`, `(Z − target)/k` runs `−1.256, −1.538, −1.680, −1.819, −1.903, −1.944` at
`k = 20, 50, 100, 300, 1000, 3000` for `γ = 2`, and stays bounded for `γ = 1.88607` and `1.5` likewise. m8's
verifier passes (exact symbolic identities; integer checks through `k=28`; exhaustive monotone-release tests
through `k=12`).

**The three no-gos together, stated so the difference is not lost.**

| result | class | what it says |
|---|---|---|
| m3 | Cartesian packing, `B = A^d`, nonneg weights | **ceiling** at `γ = 2` |
| m7 | weighted first-moment short-order certificates | **ceiling** at `γ = 2`, envelopes crossing m3's |
| m8 | ordered-gap / contiguous-window | **transmits** any γ it is given — no gain, no ceiling |

Ceilings and transmissions are different obstructions, and the combined statement is stronger than any one of
them: every counting/structural class in this family either caps at 2 or passes γ through unchanged. So a
successful gap argument has to use **genuine positional information** about the ruler — which is the same place
the exact data pointed, since optimal rulers at `k = 24, 26, 28` cover all differences up to `⌊k^{3/2}⌋` and are
therefore nowhere near "random".

**m1 — the largest improvement of the session ~~:~~ among certificates with an explicit diameter threshold: gamma = 1.885868 for k >= 1000, from a NEW certificate.** (**Corrected 1 Dec 2026 (housekeeping, see ERDOS30_MASTER_RECORD_v1 §8):** the replayed `n = 512` certificate is `2 × 0.9428094912 = 1.8856190` in diameter form, better than `1.885868` but with no stated diameter threshold.)
Not a refinement of COT's: m = 64, L = 4, R = 8, **257 covering inequalities**, stored as integer arrays plus one
exact repair. I ran the verifier: 257 inequalities with **minimum slack exactly 0**, ab = 0.8891009527400958,
G = (5a/7)+(7b/5) = 1.8858676672225143, G < 1885868/1000000 asserted exactly, 64b < 44, and the margin at
k = 20000 at least 84.6.

    gamma = 1.8859     for k >= 20000
    gamma = 1.885868   for k >= 1000   (with the explicit -44)

Two observations the record carries. (i) **It respects the floor**: sqrt(ab) = 0.9429215 > 2 sqrt(2)/3 =
0.9428090, as any feasible Hou-Zhao certificate must be — a sanity check that the construction is inside the
admissible class. (ii) **The 7/5 split is not the optimal lambda**: minimising lambda*a + b/lambda gives
2 sqrt(ab) = 1.8858430, which is 2.5e-5 better than the 7/5 choice; presumably 7/5 was taken to align with the
H = 64*ceil((7/5)k^{3/2}/64) grid, so the same certificate may yield 1.885843 if any lambda is admissible. Worth
one check by whoever picks this up.

**The ordering after this lane closed, written out rather than ranked:**

    1.8856180972  starred frontier equivalent
    1.8856190     this tree's replayed n = 512 certificate, doubled (no explicit k threshold) [added 1 Dec]
    1.8858430     m1's certificate at optimal lambda (not proved)
    1.885868      m1's certificate as proved, k >= 1000
    1.88606       m5's WT refinement, k >= 483
    1.8860636456  this tree's WT-triple
    1.88606965    m6's exact un-rounding of COT
    1.88607       COT printed
