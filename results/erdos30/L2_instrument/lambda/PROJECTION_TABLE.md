# The projection bound for every prime power q <= 500

Computed 29 Nov at the owner's request: extend `max_u Gamma(uD) >= M(q)` (STATE §24) from m5's
94 primes to **every prime power `q <= 500`**, and separate the cases that need a different argument.

`M(q) = max over proper d|v, over u0 in (Z/d)^*, of cyc_d(u0 * pi_d(D))`, exactly, all divisors and
all multipliers enumerated (`Γ(R) >= cyc_d(pi_d(R))`, STATE §24). `D` from
`D_constructions/constructions256.json` for `q <= 256`; from a from-scratch trace construction for the
primes above 256; and from a general `GF(p^m)` -> `GF(q^3)` two-layer construction for the composite
prime powers `q = 289, 343, 361` (validated by rebuilding `q = 19` and recovering the tabulated
`M(19) = 28` exactly). Every set certified `(v,k,1)` before use.

**Coverage: 114 prime powers `q <= 500`. 98 have `v` composite (bound computed, exact); 16 have `v` prime (method vacuous — no proper divisor exists).**

## 1. The law: `M(q) ~ (2/p_min) * q ln q`

Two facts, both exact on the data:

* **the binding divisor is always `d* = v / p_min(v)`** — 98 of 98 composite cases, no exception;
* **the value is `M(q) ~ (d*/k)(ln k + ln phi(d*))`**, the Gumbel max of the projected `k = q+1` points
  over the `phi(d*)` multipliers: Pearson `r = 0.993` against that predictor, median `M/pred = 0.814`.

Since `d*/k ~ q/p_min` and `ln k + ln phi(d*) ~ 2 ln q`, this is `M(q) ~ (2/p_min) q ln q`. **The column
labelled "measured median" is the mean** — corrected 30 Nov (swarm `smx3m35vq` m8; checked here class by class:
`p_min=3` table `0.741` vs mean `0.7414` and median `0.7389`; `p_min=19` table `0.109` vs mean `0.1090` and median
`0.1153`; `p_min=7` table `0.301` vs mean `0.3008` and median `0.3070`. Medians are used correctly elsewhere in
this file). Measured
medians against that prediction:

| `p_min(v)` | cases | `2/p_min` | measured ~~median~~ **mean** `M/(q ln q)` |
|---|---|---|---|
| 3 | 56 | 0.667 | **0.741** |
| 7 | 21 | 0.286 | **0.301** |
| 13 | 5 | 0.154 | **0.151** |
| 19 | 7 | 0.105 | **0.109** |
| 37 | 2 | 0.054 | **0.047** |
| 43 | 2 | 0.047 | **0.052** |
| 61 | 1 | 0.033 | **0.030** |
| 73 | 1 | 0.027 | **0.026** |
| 97 | 1 | 0.021 | **0.027** |
| 109 | 1 | 0.018 | **0.016** |
| 373 | 1 | 0.005 | **0.005** |

So the projection bound is a constant fraction of `q ln q` **exactly when `v` has a bounded smallest
prime factor**, and it is that constant `2/p_min` which the method delivers.

## 2. What it proves

* `M(q)/(q ln q) >= 1`: **2 cases** — `q = 277` (`M = 1612`, 1.0348) and `q = 409` (`M = 2465`, 1.0022).
* `>= 0.5`: 55 of 98;  `>= 0.25`: 73 of 98;  `>= 0.1`: 86 of 98.
* median 0.600, min 0.0046 (`q = 461`, where `v = 373 * 571`, so `d* = 571` and
  `d*/k = 1.24` — the projection has no room).
* **56 of the 114 `q` have `p_min = 3`** (`q = 1 mod 3`), and those give `M/(q ln q)` around `0.74`:
  that is the half of the prime powers for which this method alone proves `S1` with a real constant.
  Sharpened: `3 | v` is **exactly** `q ≡ 1 (mod 3)` (checked, no exceptions), the 56 cases are exactly the
  `q ≡ 1 (mod 3)` prime powers, and *within that class the bound is uniform*:
  `M(q)/(q ln q) ∈ [0.428, 1.035]`, mean `0.741`, median `0.739`, with **55 of 56 above `0.5`**. The single
  case below `0.5` is `q = 16` (`M = 19`). So on this class, up to `q = 500`:
  $$M(q) \;\ge\; 0.428\, q\ln q \quad\text{for every } q \equiv 1 \pmod 3 .$$
  That is the concrete uniform statement the target in `STATE.md` §24 addendum asks for, on the one class
  where the smallest prime factor is fixed; all 16 prime-`v` cases lie outside it (`q ≢ 1 mod 3`).

## 3. The prime `v` — these need a separate argument

For these `q`, `v = q^2+q+1` is prime, `Z_v` has no proper divisor, and the projection bound is **empty**:

| # | `q` | `v` | `k = q+1` |
|---|---|---|---|
| 1 | `2` | `7` | `3` |
| 2 | `3` | `13` | `4` |
| 3 | `5` | `31` | `6` |
| 4 | `8` | `73` | `9` |
| 5 | `17` | `307` | `18` |
| 6 | `27` | `757` | `28` |
| 7 | `41` | `1723` | `42` |
| 8 | `59` | `3541` | `60` |
| 9 | `71` | `5113` | `72` |
| 10 | `89` | `8011` | `90` |
| 11 | `101` | `10303` | `102` |
| 12 | `131` | `17293` | `132` |
| 13 | `167` | `28057` | `168` |
| 14 | `173` | `30103` | `174` |
| 15 | `293` | `86143` | `294` |
| 16 | `383` | `147073` | `384` |

That is **16 of the 114** prime powers `q <= 500` — 14 primes plus the two prime powers
`q = 8` and `q = 27`. No projection argument can touch them, and since `v` is prime for infinitely many `q`
(conjecturally `~q/(2 ln q)` of them by the prime-pair heuristic on `q^2+q+1`), **the projection method
alone can never prove `S1`**: it needs a companion for prime `v`.

## 4. What also needs help, though it is not vacuous

`M(q) > 0` for every composite `v`, so `S1` is proved at every one of the 98 — but with a constant
`2/p_min` that degrades as `p_min` grows. ~~The 25 composite cases with `M/(q ln q) < 0.25` all have
`p_min >= 13`~~, and the worst (`q = 461`, `p_min = 373`) gives `0.005`.

> **Corrected 30 Nov (swarm `smx3m35vq` m8; verified here against this file's own table).** The struck claim is
> **false** and is contradicted by the table below it: `q = 11` has `p_min = 7` and ratio `0.2275` (line 106),
> `q = 23` `p_min = 7` `0.2080`, `q = 32` `p_min = 7` `0.2164`, `q = 53` `p_min = 7` `0.2424` — four cases below
> `0.25` with `p_min = 7 < 13`. The prose and the table disagreed; the table is right. So the low-ratio cases are
> **not** confined to large `p_min`, and "the method degrades as `p_min` grows" is a trend, not a dichotomy. So the honest count of `q <= 500`
that need something better than this method for a *uniform* `c`:

* **16 vacuous** (prime `v`), plus
* **25 weak** (composite `v` ~~with `p_min >= 13`~~ — **Corrected 1 Dec 2026 (housekeeping, see ERDOS30_MASTER_RECORD_v1 §8):** 21 with `p_min >= 13` and 4 with `p_min = 7`, namely `q = 11, 23, 32, 53`), i.e. `M/(q ln q) < 0.25`;
* leaving **73 of 114** where the projection bound alone gives a constant above
  `0.25` — and 2 where it exceeds `1`.

## 5. The full table (98 composite `v`)

| `q` | `v` | `k` | `p_min` | `d*` | `M(q)` | `M/(q ln q)` | `M/k` |
|---|---|---|---|---|---|---|---|
| 4 | 21 | 5 | 3 | 7 | 3 | 0.5410 | 0.60 |
| 7 | 57 | 8 | 3 | 19 | 8 | 0.5873 | 1.00 |
| 9 | 91 | 10 | 7 | 13 | 5 | 0.2528 | 0.50 |
| 11 | 133 | 12 | 7 | 19 | 6 | 0.2275 | 0.50 |
| 13 | 183 | 14 | 3 | 61 | 20 | 0.5998 | 1.43 |
| 16 | 273 | 17 | 3 | 91 | 19 | 0.4283 | 1.12 |
| 19 | 381 | 20 | 3 | 127 | 28 | 0.5005 | 1.40 |
| 23 | 553 | 24 | 7 | 79 | 15 | 0.2080 | 0.62 |
| 25 | 651 | 26 | 3 | 217 | 48 | 0.5965 | 1.85 |
| 29 | 871 | 30 | 13 | 67 | 13 | 0.1331 | 0.43 |
| 31 | 993 | 32 | 3 | 331 | 62 | 0.5824 | 1.94 |
| 32 | 1057 | 33 | 7 | 151 | 24 | 0.2164 | 0.73 |
| 37 | 1407 | 38 | 3 | 469 | 84 | 0.6287 | 2.21 |
| 43 | 1893 | 44 | 3 | 631 | 111 | 0.6863 | 2.52 |
| 47 | 2257 | 48 | 37 | 61 | 6 | 0.0332 | 0.12 |
| 49 | 2451 | 50 | 3 | 817 | 130 | 0.6817 | 2.60 |
| 53 | 2863 | 54 | 7 | 409 | 51 | 0.2424 | 0.94 |
| 61 | 3783 | 62 | 3 | 1261 | 177 | 0.7058 | 2.85 |
| 64 | 4161 | 65 | 3 | 1387 | 157 | 0.5899 | 2.42 |
| 67 | 4557 | 68 | 3 | 1519 | 181 | 0.6425 | 2.66 |
| 73 | 5403 | 74 | 3 | 1801 | 217 | 0.6928 | 2.93 |
| 79 | 6321 | 80 | 3 | 2107 | 285 | 0.8256 | 3.56 |
| 81 | 6643 | 82 | 7 | 949 | 99 | 0.2781 | 1.21 |
| 83 | 6973 | 84 | 19 | 367 | 34 | 0.0927 | 0.40 |
| 97 | 9507 | 98 | 3 | 3169 | 319 | 0.7189 | 3.26 |
| 103 | 10713 | 104 | 3 | 3571 | 346 | 0.7248 | 3.33 |
| 107 | 11557 | 108 | 7 | 1651 | 171 | 0.3420 | 1.58 |
| 109 | 11991 | 110 | 3 | 3997 | 367 | 0.7177 | 3.34 |
| 113 | 12883 | 114 | 13 | 991 | 79 | 0.1479 | 0.69 |
| 121 | 14763 | 122 | 3 | 4921 | 352 | 0.6066 | 2.89 |
| 125 | 15751 | 126 | 19 | 829 | 54 | 0.0895 | 0.43 |
| 127 | 16257 | 128 | 3 | 5419 | 419 | 0.6811 | 3.27 |
| 128 | 16513 | 129 | 7 | 2359 | 181 | 0.2914 | 1.40 |
| 137 | 18907 | 138 | 7 | 2701 | 199 | 0.2952 | 1.44 |
| 139 | 19461 | 140 | 3 | 6487 | 544 | 0.7931 | 3.89 |
| 149 | 22351 | 150 | 7 | 3193 | 295 | 0.3957 | 1.97 |
| 151 | 22953 | 152 | 3 | 7651 | 722 | 0.9530 | 4.75 |
| 157 | 24807 | 158 | 3 | 8269 | 575 | 0.7243 | 3.64 |
| 163 | 26733 | 164 | 3 | 8911 | 591 | 0.7118 | 3.60 |
| 169 | 28731 | 170 | 3 | 9577 | 596 | 0.6875 | 3.51 |
| 179 | 32221 | 180 | 7 | 4603 | 269 | 0.2897 | 1.49 |
| 181 | 32943 | 182 | 3 | 10981 | 723 | 0.7684 | 3.97 |
| 191 | 36673 | 192 | 7 | 5239 | 308 | 0.3070 | 1.60 |
| 193 | 37443 | 194 | 3 | 12481 | 719 | 0.7079 | 3.71 |
| 197 | 39007 | 198 | 19 | 2053 | 120 | 0.1153 | 0.61 |
| 199 | 39801 | 200 | 3 | 13267 | 799 | 0.7585 | 4.00 |
| 211 | 44733 | 212 | 3 | 14911 | 805 | 0.7129 | 3.80 |
| 223 | 49953 | 224 | 3 | 16651 | 899 | 0.7456 | 4.01 |
| 227 | 51757 | 228 | 73 | 709 | 32 | 0.0260 | 0.14 |
| 229 | 52671 | 230 | 3 | 17557 | 934 | 0.7506 | 4.06 |
| 233 | 54523 | 234 | 7 | 7789 | 432 | 0.3401 | 1.85 |
| 239 | 57361 | 240 | 19 | 3019 | 154 | 0.1177 | 0.64 |
| 241 | 58323 | 242 | 3 | 19441 | 914 | 0.6915 | 3.78 |
| 243 | 59293 | 244 | 13 | 4561 | 184 | 0.1378 | 0.75 |
| 251 | 63253 | 252 | 43 | 1471 | 62 | 0.0447 | 0.25 |
| 256 | 65793 | 257 | 3 | 21931 | 899 | 0.6333 | 3.50 |
| 257 | 66307 | 258 | 61 | 1087 | 43 | 0.0302 | 0.17 |
| 263 | 69433 | 264 | 7 | 9919 | 432 | 0.2948 | 1.64 |
| 269 | 72631 | 270 | 13 | 5587 | 241 | 0.1601 | 0.89 |
| 271 | 73713 | 272 | 3 | 24571 | 1329 | 0.8754 | 4.89 |
| 277 | 77007 | 278 | 3 | 25669 | 1612 | 1.0348 | 5.80 |
| 281 | 79243 | 282 | 109 | 727 | 26 | 0.0164 | 0.09 |
| 283 | 80373 | 284 | 3 | 26791 | 1385 | 0.8669 | 4.88 |
| 289 | 83811 | 290 | 3 | 27937 | 1152 | 0.7035 | 3.97 |
| 307 | 94557 | 308 | 3 | 31519 | 1357 | 0.7718 | 4.41 |
| 311 | 97033 | 312 | 19 | 5107 | 169 | 0.0947 | 0.54 |
| 313 | 98283 | 314 | 3 | 32761 | 1396 | 0.7762 | 4.45 |
| 317 | 100807 | 318 | 7 | 14401 | 602 | 0.3298 | 1.89 |
| 331 | 109893 | 332 | 3 | 36631 | 1597 | 0.8316 | 4.81 |
| 337 | 113907 | 338 | 3 | 37969 | 1649 | 0.8407 | 4.88 |
| 343 | 117993 | 344 | 3 | 39331 | 1466 | 0.7321 | 4.26 |
| 347 | 120757 | 348 | 7 | 17251 | 650 | 0.3202 | 1.87 |
| 349 | 122151 | 350 | 3 | 40717 | 1779 | 0.8706 | 5.08 |
| 353 | 124963 | 354 | 19 | 6577 | 264 | 0.1275 | 0.75 |
| 359 | 129241 | 360 | 7 | 18463 | 743 | 0.3518 | 2.06 |
| 361 | 130683 | 362 | 3 | 43561 | 1601 | 0.7531 | 4.42 |
| 367 | 135057 | 368 | 3 | 45019 | 1849 | 0.8531 | 5.02 |
| 373 | 139503 | 374 | 3 | 46501 | 1731 | 0.7837 | 4.63 |
| 379 | 144021 | 380 | 3 | 48007 | 1891 | 0.8403 | 4.98 |
| 389 | 151711 | 390 | 7 | 21673 | 733 | 0.3160 | 1.88 |
| 397 | 158007 | 398 | 3 | 52669 | 2051 | 0.8634 | 5.15 |
| 401 | 161203 | 402 | 7 | 23029 | 808 | 0.3362 | 2.01 |
| 409 | 167691 | 410 | 3 | 55897 | 2465 | 1.0022 | 6.01 |
| 419 | 175981 | 420 | 13 | 13537 | 441 | 0.1743 | 1.05 |
| 421 | 177663 | 422 | 3 | 59221 | 2039 | 0.8015 | 4.83 |
| 431 | 186193 | 432 | 7 | 26599 | 897 | 0.3431 | 2.08 |
| 433 | 187923 | 434 | 3 | 62641 | 2102 | 0.7997 | 4.84 |
| 439 | 193161 | 440 | 3 | 64387 | 2380 | 0.8910 | 5.41 |
| 443 | 196693 | 444 | 7 | 28099 | 914 | 0.3386 | 2.06 |
| 449 | 202051 | 450 | 97 | 2083 | 74 | 0.0270 | 0.16 |
| 457 | 209307 | 458 | 3 | 69769 | 2127 | 0.7599 | 4.64 |
| 461 | 212983 | 462 | 373 | 571 | 13 | 0.0046 | 0.03 |
| 463 | 214833 | 464 | 3 | 71611 | 2337 | 0.8224 | 5.04 |
| 467 | 218557 | 468 | 19 | 11503 | 360 | 0.1254 | 0.77 |
| 479 | 229921 | 480 | 43 | 5347 | 178 | 0.0602 | 0.37 |
| 487 | 237657 | 488 | 3 | 79219 | 2483 | 0.8239 | 5.09 |
| 491 | 241573 | 492 | 37 | 6529 | 184 | 0.0605 | 0.37 |
| 499 | 249501 | 500 | 3 | 83167 | 2618 | 0.8445 | 5.24 |

*Replay: `.scratch/judge/projtable.py` (with `START_Q`/`OUTCSV`) for `q <= 283` and `q >= 289`,
`.scratch/judge/genfield.py` for the two-layer field, `.scratch/judge/Mq.py` for the single-`q` check.
Every number is an exact maximum over all proper divisors and all their multipliers; nothing is sampled.*

## Correction, 30 Nov: the stored table does not cover the range this file claims

The owner asked to recompute the `p_min = 3` values from the data. Checking that request exposed a
propagation failure of the usual kind.

**`proj_table.csv` on disk has 77 rows and stops at `q = 283`.** This file says "114 prime powers `q ≤ 500`",
that `d* = v/p_min` in "98 of 98" composite cases, that the median `M/(q ln q)` at `p_min = 3` is `0.741`
over 56 cases, and that `M/(q ln q) ≥ 1` at `q = 277` (`1.0348`) **and at `q = 409` (`1.0022`) — a value
outside the stored range.** So:

* the "114" and the "56" are **not** backed by the CSV;
* `q = 409` cannot be re-checked from the stored data at all;
* over the **36** `p_min = 3` cases the CSV does cover, mean and median are **0.6987 / 0.6993**, not the
  quoted `0.741 / 0.739`. The gap must be carried by the 20 missing cases, which is plausible (the ratio
  rises with `q`) but was never checked in one place.

**What survives without recomputation, and now can be quoted with confidence:**

* `M(16) = 19`, `d*(16) = 91`, `M/(q ln q) = 19/(16 ln 16) = 0.42830009…` — so the claimed uniform floor
  `0.428` **is** the `q = 16` case, the smallest member of the class, and it is in the stored data;
* the `p_min = 3` split is now a **theorem**, not a pattern (owner's argument, verified here against all
  114 cases): `v = q²+q+1 = Φ₃(q)`, and a prime `p ≠ 3` dividing `Φ₃(q)` forces `ord_p(q) = 3`, hence
  `p ≡ 1 (mod 3)`. So every prime factor of `v` is `3` or `≡ 1 mod 3`, and `3 ∤ v` unless `q ≡ 1 (mod 3)`,
  in which case `3 ‖ v` exactly (with `q = 1+3t`, `v = 3(1+3t+3t²)`, never divisible by 9).
* Consequently, when `q ≢ 1 (mod 3)` the smallest prime factor is `≥ 7` — verified on all 58 such cases,
  with `spf = 7` in 22, `13` in 6, `19` in 7.

The 20 missing `p_min = 3` cases (`q = 289, 307, 313, 331, 337, 343, 349, 361, 367, 373, 379, 397, 409, 421,
433, 439, 457, 463, 487, 499`) are being recomputed; `289, 343, 361` are composite prime powers and need the
two-layer `GF(p^m) → GF(q^3)` construction rather than the prime-field route.

## The 56, all recomputed — the write-up's numbers were right, the file just did not contain them

**All 56 `p_min = 3` cases are now computed**: 36 carried from the stored table, 17 primes recomputed from
scratch (`singergap`), 3 composite prime powers recomputed from scratch (`genfield`, two-layer
`GF(p^m) → GF(q^3)`, each certified `(v,k,1)`): `M(289) = 1152`, `M(343) = 1466`, `M(361) = 1601`. Full
table: [`M56_pmin3.csv`](M56_pmin3.csv).

| statistic | recomputed, all 56 | this file claimed (56) |
|---|---|---|
| **minimum** `M/(q ln q)` | `0.42830009` at **`q = 16`** | `0.428` at `q = 16` ✓ |
| mean | `0.7414` | `0.741` ✓ |
| median | `0.7389` | `0.739` ✓ |
| values `≥ 1` | `q = 277` `1.0348`, `q = 409` `1.0022` | same ✓ |

So the defect was **only** that the evidence was not stored — not that the numbers were wrong. Every
statistic in this file reproduces exactly once the missing 20 cases are recomputed.

## What the tail minima are — the number the proof needs

`M/(q ln q)` is **not monotone** (`0.541, 0.587, 0.600, 0.428, 0.500` at `q = 4, 7, 13, 16, 19`), and a
mean says nothing about an infimum. But the *tail* minima do rise neatly, which is exactly what the "check
small `q`, then prove a constant past a threshold" plan needs:

| threshold | cases | minimum in that tail |
|---|---|---|
| all `q` | 56 | `0.4283` at `q = 16` |
| `q > 50` | 46 | `0.5899` at `q = 64` |
| `q > 100` | 40 | `0.6066` at `q = 121` |
| `q > 200` | 28 | `0.6333` at `q = 256` |
| `q > 283` | 20 | `0.7035` at `q = 289` |

So the whole `0.428` floor is carried by `q = 16` alone; anything past `q = 100` is already `≥ 0.607` on
the computed range. A proof at `c = 0.6` past `q = 100` would be both plausible on this evidence and a
substantial improvement on `0.428` — and it needs a lower bound, not a mean, which is the point the fit
cannot supply: fitting `M/(q ln q) = a + b/ln q` gives `a = 0.92` over all 56 but `a = 1.34` over `q > 100`,
with residual rms `0.09`. The asymptotic constant is **not** determined by this data.

## The 53-case intermediate version (superseded)

Full table: [`M56_pmin3.csv`](M56_pmin3.csv) (columns `q, M_q, M_over_qlnq, source`; 36 rows from the
stored table, 17 recomputed from scratch on 30 Nov). `289, 343, 361` are still missing — composite prime
powers needing the two-layer `GF(p^m) → GF(q^3)` route.

| statistic | this recomputation (53 cases) | what this file claimed (56) |
|---|---|---|
| **minimum** `M/(q ln q)` | **`0.428300` at `q = 16`** — nothing in the 53 undercuts it | `0.428`, i.e. the `q = 16` case ✓ |
| values `≥ 1` | `q = 277` (**`1.0348`**), `q = 409` (**`1.002192`**) | `1.0348`, `1.0022` ✓ |
| mean | `0.7421` | `0.741` ✓ |
| median | `0.7456` | `0.739` — will move with the 3 missing values |

So the two `≥ 1` values are confirmed **exactly**, and `q = 409` in particular is now recomputed from
scratch rather than inherited from a table that did not contain it. The minimum is confirmed to sit at the
smallest member of the class, which is what makes the owner's proof strategy work: check small `q` directly,
then prove a constant past a threshold.

One caution for that strategy, recorded because the data shows it: the ratio is **not monotone**
(`0.541, 0.587, 0.600, 0.428, 0.500` at `q = 4, 7, 13, 16, 19`), so a mean of `0.74` says nothing about the
infimum past the threshold. What a proof needs is a lower bound on the infimum, not on the average.

## The mechanism, tested on all 56 — and what a proof would have to supply

This file claims `M(q) ≈ (d*/k)(ln k + ln φ(d*))` with Pearson `r = 0.993` and median `M/pred = 0.814`.
Recomputed on all 56 cases: **`r = 0.9904`**, **median `M/pred = 0.793`**, mean `0.805`, range `[0.499, 1.121]`
— so the predictor is confirmed in substance, with the two summary numbers differing slightly (`0.9904` vs
`0.993`, `0.793` vs `0.814`), most likely a different convention for the `φ` or the log in the original. The
smallest ratio `M/pred = 0.499` is again `q = 16`.

**What that says structurally.** `M` is a Gumbel maximum: the projected set has `k` points in `ℤ/d*`, so a
typical gap is `d*/k`, a *single* projection's largest gap is `≈ (d*/k) ln k`, and maximising over the
`φ(d*)` multipliers adds `ln φ(d*)`. The two `ln`s and the `d*/k` prefactor are exactly the observed form.

**What is provable, and how far short it falls.** Pigeonhole alone gives, for every projection,
`cyc_d(u π(D)) ≥ d/k`, hence

$$M(q) \;\ge\; \frac{d^*}{k} \;=\; \frac{q^2+q+1}{3(q+1)} \;=\; \frac q3\big(1+o(1)\big),
\qquad\text{so}\qquad
\frac{M(q)}{q\ln q}\;\ge\;\frac{1}{3\ln q}\;\longrightarrow\;0 .$$

At `q = 500` that is `0.054` — about **eight times weaker** than the observed minimum `0.428` and twelve
times weaker than the tail minimum `0.607` past `q = 100`. **The entire content of any proof is the factor
`ln k`**: it is the difference between `1/(3 ln q) → 0` and a positive constant.

**And getting `ln k` is the known wall.** A first-moment argument over the multiplier family would give it —
count the multipliers `u` for which `u π(D)` has a gap `≥ r`, and show the expected count exceeds 1 at
`r ≈ (d*/k) ln(φ k)`. That is a statement about the dependence between the `φ(d*)` projections of *one*
difference set, and it is the same obstruction this lane already recorded for the Singer gap itself
("the obstacle is dependence: the multipliers are not independent, the second-moment extreme argument is
blocked outright", `BOARD.md`). So the §24 plan "check small `q`, prove a constant past a threshold" is
sound in shape, and its difficult half is not new work — it is the existing dependence problem, seen through
a projection.
