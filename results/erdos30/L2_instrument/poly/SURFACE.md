> **CORRECTION (see `../lambda/STATE.md` §12).** These values use the constraint set `n = 1..k`. Since
> `N ≤ maxN ≤ √(2r)`, the constraints at `n > maxN` are vacuous for the objective but restrict the
> polynomial, so they can only shrink the value. **The table below is therefore an upper bound on the sharp
> `m*`.** Truncating to `n ≤ maxN` lowers `m*` by one in about a fifth of cells (verified: `(25,5) → 8`,
> `(49,7) → 14`; unchanged at `(25,4)`, `(31,4)`, `(64,5)`, `(64,6)`, `(128,9)`, `(101,9)`, `(16,4)`).
> The sharp surface is a job, not a correction of a few cells.

# The all-degree m* surface, q ≤ 256

Every value below is decided on **both sides** in exact rational arithmetic: a degree-`m*` polynomial
`P` with `P(0)=1`, `P(n) ≤ 0` on `1..k` and `E[P(N)] > 0`, plus a degree-`(m*−1)` measure `y ≥ 0` with
the same falling moments and mass `≥ 1`. Where neither could be made exact the cell says so and is not
filled in. Data: `surface_combined.json` (446 rows), built from `exact_primal.py` (q ≤ 128, every degree)
and `extend_surface.py` / `ladder_fast.py` (128 < q ≤ 256, reduced-node exact LP with all `k` constraints
rechecked).

## The law, and exactly where it holds

`m*(q, tq)` against `2t − 1`:

| `t` | rows | exact | min dev | max dev |
|---:|---:|---:|---:|---:|
| 1 | 56 | **56/56** | 0 | 0 |
| 2 | 56 | **55/56** | 0 | +1 |
| 3 | 52 | **52/52** | 0 | 0 |
| 4 | 40 | **40/40** | 0 | 0 |
| 5 | 38 | **38/38** | 0 | 0 |
| 6 | 34 | 33/34 | −1 | 0 |
| 7 | 32 | 29/32 | −2 | +2 |
| 8 | 31 | 27/31 | −2 | 0 |
| 9 | 29 | 25/29 | −3 | 0 |
| 10 | 26 | 15/26 | −2 | +2 |
| 11 | 23 | 12/23 | −4 | +2 |
| 12 | 20 | 6/20 | −4 | +2 |

Over all 437 decided cells: `m* − (2t−1) ∈ {−4: 5, −3: 1, −2: 28, −1: 6, 0: 388, +1: 3, +2: 6}`.

**Two things this settles.**

1. **`m* = 2t − 1` is exact in 241 of the 242 decided rows with `t ≤ 5`** (recomputed from
   `surface_combined.json`, 437 decided rows: the single exception is `q = 256, t = 2`, where
   `m* = 4 = 2t`, deviation `+1`). It is not approximately true at small `t`; it is exact in all but
   one row, and the reason is the Poisson model's cost `2λ − O(1)` with `λ = kr/v = t − t/v`.
   *(This paragraph previously said "no exception in 180 rows". Both figures were wrong: the number
   of rows with `t ≤ 5` is 242, and there is one exception. 56 + 56 + 52 + 40 + 38 = 242, and the
   `t = 2` row of the table above already reads 55/56 — the sentence contradicted its own table.)*
2. **The deviation is a function of `t`, not of `q`.** At fixed `t` the exact fraction is flat in `q`
   while it collapses as `t` grows — from 100% at `t ≤ 5` to 6/20 at `t = 12`. Since the target thresholds
   satisfy `t ≈ c log q`, the law is exact precisely in the regime the prize needs at these `q`, and the
   question for large `q` is whether `t ≈ log q` stays inside the exact range as `q` grows.

The deviations go **both ways** and are not a one-sided correction: `+2` occurs at `t = 10, 11, 12` and
`−4` at `t = 11, 12`. Two cells are even (`m*(64,6) = 10`, `m*(128,9) = 14`, and `m*(256,2) = 4`), so no
parity statement survives.

## How the surface was made exact at this size

The exact LP at `k = 257` and degree 20 is not affordable directly (~20 s). The binding constraints are
the small `n` plus `n = k`, because the falling factorials grow too fast in `n` for large-`n` constraints
to bind — so the LP is solved exactly over `{1..2t+12} ∪ {k}` and then **every** constraint `n = 1..k` is
rechecked in rationals; if a recheck fails the node set is enlarged. This is 0.2–3.7 s per cell instead of
~20 s, and it was validated against 140 cells whose values were already established by the full LP
(140 correct, 0 wrong, plus 2 cells it decided that the older run could not).

The moments come from `collapse_moments.py`, which uses the multiplier-orbit collapse (each unit image has
exactly `3m` preimages, verified for all 26 prime powers) to average over `φ(v)/(3m)` distinct images
instead of `φ(v)` units, and builds the window histogram from the `2k` event positions in `O(k log k)`.
It was verified against the unit-by-unit code on every saved value at `q = 16, 25` after an off-by-one in
the leaving event was found and fixed.
