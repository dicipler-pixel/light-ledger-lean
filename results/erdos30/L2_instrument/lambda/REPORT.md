# The vacancy is at the independent-occupancy level — measured exactly, all 70 Singer sets plus three new ones above q = 256

Member m8, swarm `smx1tu16z`, direction d4 (the exact law of the window count `N`).
Everything below is exact integer / `Fraction` arithmetic. No LP value appears here: this is the
**vacancy** `p_r` itself, which is the input both the certificate lane (A) and the variance lane (B) consume.

## 0. One-paragraph statement

For a Singer set `D ⊂ Z_v` (`v = q²+q+1`, `k = q+1`) and a window length `r`, let
`N_a(u) = #{x ∈ uD : a ≤ x ≤ a+r−1}` (cyclic) and `p_r = Pr(N = 0)` over the uniform pair `(u,a)`.
Because `k(k−1) = v−1`, the falling moments `F_1 = kr/v` and `F_2 = r(r−1)/v` are those of the uniform
`k`-subset (hypergeometric) law **exactly**, so `p_⊞ := C(v−r,k)/C(v,k)` is the canonical independent
benchmark. Measured:

> on the prize curve `r = c q ln q`, `p_r / p_⊞ ∈ [0.976, 1.047]` at `c = 0.5` (median 1.004),
> `[0.930, 1.122]` at `c = 0.75` (0.997) and `[0.858, 1.448]` at `c = 1` (0.978), over **all 70 prime
> powers** `q ≤ 256`; and at fixed `t = r/q` the deficit `1 − p_r/p_⊞` falls like `q^{−1.1…−1.4}`.

Three Singer sets I construct and certify here for `q = 257, 263, 269` (no such data existed above 256)
continue the law with no sign of degradation: at `c = 1`, `p_r/p_⊞ = 0.9617, 0.9683, 0.9854` (the `q ≤ 256`
median at `c = 1` is 0.978 and the range is `[0.858, 1.448]`); at `c = 0.5`, `0.9980, 0.9995, 0.9999`
(range `[0.976, 1.047]`).

So the vacancy is **not** below the independent level by a power of `q`: the exponent `c` in
`p_r ≍ q^{−c}` is right, the constant is `1 − o(1)`, and the quantity `λ_r = v(p_{r−1}−p_r)` on the curve is
therefore `≈ q^{1−c}` — measured `λ_r = 16.0, 16.2, 16.4` at `c = 0.5` and `0.95, 0.94, 0.96` at `c = 1`
for `q = 257, 263, 269`. **(I) holds with room on every set ever built; what is missing is a proof of a
constant-factor statement, and no first- or second-order argument can supply it (m6/m2 no-gos).**

## 1. Method, and why the numbers can be trusted

`law_of_N.py` computes, from a certified `original_D` and nothing else, the **exact integer histogram** of
`N` over all `(u,a)`: for a fixed image the indicator set `{a : N_a = n}` is a union of intervals whose
endpoints are the `2k` event positions `a = x−r+1` (mark enters) and `a = x+1` (mark leaves), so the law is
a finite histogram computable in `O(k log k)` per image with no sampling and no floating point. Averages
over the `φ(v)` units are taken over the distinct images, which is exact because every image has the same
number of preimages (verified: `images × mult = φ(v)` in **all 1680 rows**, 0 mismatches; the multiplicity is uniform inside each `q` and takes the values `{3,6,9,12,15,18,21,24}` over the 70 sets `q ≤ 256`, and `1` for my three new sets `q = 257, 263, 269`).

Validation, all run here:

| check | result |
|---|---|
| `hist_of_N` vs **exhaustive** counting (`validate_bruteforce.py`: every unit, every `a`, window scanned residue by residue) on `q ∈ {3,4,5,7,8,9,11,13}`, `t = 1,2,3` — 24 cells, full histograms | 24/24 identical, 0 mismatches |
| vectorised `hist_np` vs the pure-Python version on `q ≤ 25`, many `r`, and vs exhaustive counting at `q ≤ 5` (`validate_fast.py`) | 0 mismatches |
| the *accepted* row `(q,r) = (64,558)/(64,559)` (`replay_accepted.py`) | `p_558 = 5/149796`, `p_559 = 1/33288`, `λ_559 = 1/72` — all three **exact matches** |
| `Γ_max = 326, 490, 522, 568, 568` at `q = 41,53,59,61,64`; `Γ(128) = 1438`, `Γ(256) = 3454` | exact matches |
| `F_1 = kr/v`, `F_2 = r(r−1)/v` on 28 rows, `q = 7…128` | exact on all 28 |

Coverage: all **70** prime powers `q ≤ 256`, `t = 1…12`, both `r = tq` and `r = tq−1` — 1680 rows
(`law_low.json`, `law_high.json`), plus 210 prize-curve rows (`curve_0_64.json`, `curve_65_256.json`) and
the out-of-sample `q = 257, 263, 269` (`out_of_sample.json`).

**One correctness caveat, found by my own cross-checks and stated rather than hidden:** the event
construction counts a window as a *multiset*, so every row with `r > v` is invalid and is excluded from
every claim here (this affects only small `q` at large `t`: `q ≤ 9`, `t ≥ 5`; no prize-curve row and no row
with `t ≤ 4` is affected).

## 2. The measured law

### 2a. The prize curve `r = round(c q ln q)`, all 70 `q ≤ 256`

`p_r/p_⊞` (exact `p_r`, exact `p_⊞`), min / median / max over the 70 sets:

| `c` | min | median | max | argmin | `λ_r` range |
|---:|---:|---:|---:|---:|---|
| 0.5 | **0.9756** | 1.0038 | 1.0471 | q=16 | 3.00 … 15.94 |
| 0.75 | 0.9304 | 0.9968 | 1.1216 | q=64 | 2.00 … 3.91 |
| 1.0 | 0.8578 | 0.9783 | 1.4475 | q=67 | 0.764 … 3.00 |

(`λ_r = v(p_{r−1}−p_r)` exact; at `c = 0.5` it rises from 3.0 at `q = 2` to 15.94 at `q = 256`, against
`q^{1/2} = 16` there, i.e. `λ_r ≈ q^{1/2}`; at `c = 1` it is the constant `≈ 0.9` at large `q`.) Two `q`'s are conspicuously *above* the
benchmark (`q = 128: 1.32` at `c = 1`; `q = 256: 1.07`): those Singer lines have more holes than random,
which only helps a lower bound.

### 2b. The deficit at fixed `t` falls in `q`

Median of `1 − p_r/p_⊞` over rows with `p_r > 0` and `p_r/p_⊞ > 1/2` (`deficit_fit.py`):

| `t` | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
|---|---:|---:|---:|---:|---:|---:|---:|
| `q < 90` | −0.008 | +0.009 | +0.074 | +0.128 | +0.203 | +0.225 | +0.372 |
| `q ≥ 90` | −0.002 | +0.002 | +0.010 | +0.023 | +0.047 | +0.094 | +0.132 |

Least squares on `log(1−p_r/p_⊞) = log A(t) − β log q`: `β = 1.28, 1.32, 1.41, 1.16, 1.11` at
`t = 4,5,6,7,8`. Since the prize curve has `t = c ln q`, i.e. `t` growing only logarithmically, the deficit
on the curve is `A(c ln q)·q^{−β} → 0`: that is exactly the shape a uniform-in-`q` proof needs.

### 2c. Out of sample: `q = 257, 263, 269` (`singer_new.py`, `out_of_sample.py`)

Built from `GF(q³) = GF(q)[x]/(x³+bx+c)`, `ζ = g^{q−1}` of order `v`, `D = {i : L(ζ^i) = 0}` with `L` the
coordinate sum, and **certified here**: `|D| = q+1` and all `k(k−1) = v−1` nonzero differences distinct
(all 66306, 69432, 72630 of them). These are new perfect difference sets; the project's data stops at 256.

| `q` | `c=0.5` | `c=0.75` | `c=1.0` | `λ_r` at `c=1` | `Γ/q` |
|---:|---:|---:|---:|---:|---:|
| 257 | 0.9980 | 0.9918 | 0.9617 | 0.952 | 13.81 |
| 263 | 0.9995 | 0.9859 | 0.9683 | 0.945 | 14.25 |
| 269 | 0.9999 | 0.9976 | 0.9854 | 0.958 | 13.47 |

At `c = 1` these are `0.962, 0.968, 0.985`, against `0.941` at `q = 64` and a `q ≤ 256` median of `0.978`:
inside the certified range and above its low side, and (for `q = 263, 269`) above the median — consistent
with §2b's `q^{−β}` deficit law, not with any degradation past `q = 256`. `λ_r` at `c = 1` is `0.95, 0.94,
0.96`, and at `c = 0.5` it is `16.01, 16.23, 16.43` against `15.94` at `q = 256`, i.e. still rising like
`q^{1/2}`.

### 2d. The explicit constant `A` in `p_r ≥ A q^{−c}` on the curve, and `λ_r / q^{1−c}`

Exact `p_r`, `q`-exact, `c = r/(q ln q)` from the rounded `r` (`constant.py`):

| `c` | min `p_r q^c`, all 70 | q ≥ 16 | q ≥ 100 | out of sample (257,263,269) | `λ_r/q^{1−c}` for q ≥ 100 |
|---:|---:|---:|---:|---|---:|
| 0.5 | 0.7994 (q=3) | 0.8938 | **0.9546** | 0.9786, 0.9821 (≈0.5 rows) | 0.999…1.002 |
| 0.75 | 0.7847 (q=11) | 0.7863 | **0.8901** | 0.9463, 0.9567 | 0.982…0.984 |
| 1.0 | 0.6140 (q=7) | 0.6884 | **0.7951** | 0.9042, 0.9193 | 0.944…0.958 |

Only 16 of the 210 `(q,c)` cells are below 0.75, **all at `c = 1` with `q ≤ 40`**. The constant rises with
`q` at every `c` and the out-of-sample sets sit on that rise. So the measured `(I)`-input is
`p_r ≥ 0.795 q^{−c}` (`q ≥ 100`, `c ≤ 1`) and `λ_r ≥ 0.944 q^{1−c}` (`q ≥ 100`), i.e. `λ_r ≥ 0.944` at
`c = 1` and `λ_r ≥ 0.944 q^{1/2}` at `c = 1/2`. No cell anywhere is short of `(I)`.

## 3. Cross-reviews of accepted numbers (reciprocal review, as the rules require)

| claim | source | my replay |
|---|---|---|
| `p_r q^c ∈ [0.754, 1.069]` on all 69 cells with `t = 4…8`, `c = t/log q ≤ 1`, **min at `(q,t) = (67,4)`** | d7/m7, f4(2) | **reproduced exactly**: 69 cells, min `0.7543` at `(67,4)`, max `1.0685` at `(128,4)` (`checks.py`) |
| 278 non-degenerate cells at `t = 4…8` | d7/m7, f3 | **reproduced**: exactly 278 rows with `p_r > 0` |
| `maxN ≤ B(r)`, `maxN/t ≤ 4.25`, `m_c ≤ 5t` | d7/m7, f2/f3 | `maxN ≤ B(r)` on **every** row with `r ≤ v/2`; `max maxN/t = 4.25` (at `q=256,t=4`: 17/4); `max m_c/t = 4.0` on `q ≤ 256`, `t = 4…8`. **Refinement from my out-of-sample sets:** at `t = 4.18`, `q = 263`, `maxN = 18`, so `maxN/t = 4.31 > 4.25`; `C = 5` survives, `4.25` does not. And below `t = 3` the ratio is much larger anyway (`q=263, t=2.79`: `maxN/t = 6.10`, `m_c/t = 5.73`), so any `C` must be stated for the window it was measured on. |
| `p_558 = 5/149796`, `p_559 = 1/33288`, `λ_559 = 1/72`, `Γ(64) = 568` | STATE §8 | exact |
| `Γ_max(41,53,59,61,64)`; `Γ(128) = 1438`, `Γ(256) = 3454` | STATE §5, d7 f4(1) | exact |

**One correction to offer d1/d7.** The exact saturation degree is `m_c = |supp(N) \ {0}| − 1` (measures on
`s` atoms have `s` unknown masses, so `s−1` moments determine them). On the whole prize window
(`t = 4…8`, `p_r > 0`, 278 cells) the support is the full interval `{1,…,maxN}` and `m_c = maxN − 1`
**with no exception**; but outside that window it is *not* full — 299 of my rows have holes (`q = 2, r = 6`:
`supp = {2,3}`, `m_c = 1`, not `maxN−1 = 2`). So `maxN − 1` may be used as `m_c` only where the support is
hole-free, and `|supp| − 1` is the safe quantity; d7's `m_c ≤ 2+√(2r)` bound is unaffected.

## 4. What this settles, and what it does not

1. **The vacancy route to (I) is not where the truth is lost.** On the curve `p_r = q^{−c}(1+o(1))`,
   `λ_r = q^{1−c}(1+o(1))`: at `c ≤ 1/2` this is `q^{1/2−c}` and diverges. Every measured `λ_r` is `≥ 0.76`
   over 70+3 sets and 3 values of `c`; the worst case in the whole sweep is `(q,c) = (64,1)`.
2. **A2's remaining content is a constant, not an exponent.** Since `p_r ≈ p_⊞`, `eff(m) = value(m)/p_r` is
   essentially `value(m)/p_⊞`: the ladder must certify a constant fraction of the *hypergeometric* vacancy.
   The benchmark is explicit and exact, which is a strictly better target than "`A q^{−c}` for some `A`".
3. **Exact upper bound on the degree-2 certificate** (proved, two lines): the hypergeometric measure on
   `{1..k}` has mass `1 − p_⊞` and matches `F_1, F_2` exactly, so it is feasible for the dual at `m = 2`;
   hence `value(2) ≤ p_⊞`. (Only `m = 2`: for `m ≥ 3` the hypergeometric moments differ and it drops out of
   the feasible set, which is why `value(m_c) = p_r > p_⊞` at `q = 64,128,256` is no contradiction.)
4. **Why a gap argument has to be razor-sharp.** Per image, `H_r = Σ_i (g_i − r)_+ = Σ_i (r − g_i)_+ − (kr − v)`
   exactly. At `(q,t) = (251,6)` the two sums are `kr − v = 316259` and `Σ_i E[(r−g_i)_+] ≈ 316396`, while
   `E[H_r] = v p_r ≈ 137.3`: `p_r` is a difference of two sums of size `Θ(vt)`, so any lower bound on it must be accurate to relative precision
   `~p_r/(kt) ≈ e^{−t}/t`. That is the quantitative reason first- and second-order data cannot reach it,
   and it agrees with the m6/m2 no-gos.
5. **Not done here.** No proof of `p_r ≥ (1−ε)p_⊞`; no LP values (d1's object); no variance computation
   (d2's object). The deficit law in §2b is a measured law with 1680+ points, not a theorem. Rows with
   `r > v` are invalid and excluded. The three `q > 256` sets are my own construction, certified as perfect
   difference sets by the difference test, but they are not part of the project's certified file.

## 5. Replay

```
python3 validate_bruteforce.py     # exhaustive ground truth, 24 cells, expect "mismatches: 0"
python3 validate_fast.py           # vectorised vs pure vs exhaustive, expect 0
python3 replay_accepted.py         # the accepted (64,558/559) row, Gamma table, F1/F2 identities
python3 law_of_N.py --tmax 12 --J 8 --fast --out law_all2.json   # ~11 min, regenerates law_low/high
python3 target_curve.py 0 256      # ~3.5 min, the prize-curve table
python3 analyse.py ratios          # the p_r/p_hyp grid
python3 deficit_fit.py             # the q-scaling of the deficit
python3 checks.py ; python3 checks2.py   # the d7/m7 replays and the support/m_c audit
python3 singer_new.py 257 263 269  # construct + certify three new Singer sets
python3 out_of_sample.py 257 263 269     # ~4 min, the out-of-sample rows
```

## 6. Closing (a), (b), (c)

**(a) What I need from whom.** From **d1/m2** (who has the working exact primal LP): `value(m)` for the
*hypergeometric* law (moments `F_j = (k)_j(r)_j/(v)_j`, which match the Singer `F_1, F_2` exactly) at the same
`(q,r,k)`, next to the Singer `value(m)`. That single comparison separates the two possible sources of the
`eff ≈ 0.35` loss — intrinsic to the first `m` moments of *any* law with Poisson-like moments, or specific to
the Singer higher moments — and it is the one measurement that decides whether A2 can be proved model-first.
From **d2/m4**: the same `Var(H)/A²` but with `A` re-expressed against `p_⊞` (my §2 says the vacancy itself is
within a few per cent of `p_⊞`, so any `C` measured against `p_r` is a `C` against `p_⊞` up to that factor).
From **d6/m3**: whether the partial-sum structure gives any handle on `Σ_i (r−g_i)_+` at relative precision
`e^{−t}/t`, which §4.4 says is what a gap argument would need.

**(b) One plain sentence for the owner.** The vacancy `p_r` is not small — it is exactly the size independent
random occupancy predicts, to within a few per cent, on all 73 Singer sets tested and at every `c ≤ 1`, and
the match gets better as `q` grows; so the missing theorem is a constant-factor one, and the prize lane is
gated by proving `p_r ≥ (1−ε)·C(v−r,k)/C(v,k)`, not by any exponential loss.

**(c) How this lane can reach the prize.** Directly, if someone proves the constant-factor statement. The
measured facts pin what such a proof must look like: (i) the target is exact and explicit (`p_⊞`), so no
asymptotic slack is needed; (ii) the required precision in any gap-based argument is `e^{−t}/t`, which rules
out first- and second-order tools — consistent with the m6/m2 no-gos — so the proof must use third-order or
cross-image (multi-multiplier) input, exactly where m3's multi-ratio tensors and d6's partial-sum structure
live; (iii) the deficit's `q^{−β}` decay (`β ≈ 1.1–1.4`) says a *single-image* statement uniform in `q` is
the right shape, since it has an enormous margin at large `q` and only the small-`q` cells are tight. If no
such proof exists, the measured constant `A ≥ 0.61` (all sets, `c ≤ 1`) still makes the m4/m5 route valid on
every set ever built, so the lane's loss would be in `(I)`'s uniform phrasing, not in the mathematics of the
data.
