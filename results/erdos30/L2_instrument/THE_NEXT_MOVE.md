# The one honest next move: decide the law of the saving

## The equivalence

`h(N) = max{k : G(k) ≤ N−1}`. Write `G(k) = k² − s_k`, so `s_k` is the **saving** of the best `k`-mark
ruler over the trivial `k²` scale.

* **Lower side.** An explicit ruler of `k` marks with saving `s` gives `h(G(k)) ≥ k`, so
  `h − √N ≳ s/(2k)`. Hence **a construction with `s_k ≥ k^{1+δ}` for some `δ > 0` refutes the prize.**
* **Upper side.** The prize (`h(N) ≤ √N + N^ε` for every `ε`) is exactly `s_k = O_ε(k^{1+2ε})`, i.e.
  `s_k = k^{1+o(1)}`.

So the conjecture is the statement that the *optimal* saving is `k^{1+o(1)}`, and the only route to it
that a computer can decide is the negative one.

## What the published data says

Rokicki–Dogon metadata, all 40,174 orders `k = 5…40,178`, fetched from `cube20.org/golomb/` and parsed here:

| `k` | 100 | 1,000 | 10,000 | 20,000 | 30,000 | 40,000 |
|---|---|---|---|---|---|---|
| `s_k/k` | 11.69 | 21.21 | 30.10 | 33.80 | 34.57 | 39.83 |
| `(s_k/k)/(2√k)` | 0.585 | 0.335 | 0.150 | 0.120 | 0.100 | 0.100 |

`s_k/k` **grows monotonically** across the whole range and has not flattened. Fitting all 40,079 orders:

* **log law** `s_k = c·k (log k)^a`, `a = 1.251` → `s_k = k^{1+o(1)}` → **prize consistent**;
* **power law** `s_k = c·k^{1+δ}`, `δ = 0.1435` → `h − √N ≳ N^{0.072}` → **prize false**.

Both fit the range; the range cannot separate them. That is the whole question, and it is a question about
*constructions*, not about upper bounds.

## Why it is the honest move

1. It is **one-sided and decisive**: it can refute the conjecture outright, and it needs no analytic theory.
2. It is **computable now**: the constructions are explicit, and the data to `k = 40,178` already exists.
3. It is **not being done**: this project has spent two days on upper bounds that cannot reach the prize,
   while the lower side — where a disproof would come from — has been sitting in a public table.
4. If the log law is right, the prize survives and the target becomes `G(k) ≥ k² − k^{1+o(1)}`, which is a
   statement about the *optimality* of rulers and is exactly what the OGR programme computes.

## What would count as progress

* Extend the construction search past `k = 40,178` and fit again: a flattening supports the log law, a
  continuing rise supports the power law.
* Or prove one law from the structure of the constructions (Singer/Bose–Chowla + multiplier search).
* Or exhibit a single family with `s_k ≥ k^{1+δ}` provably — **that would answer Erdős 30 in the negative.**
