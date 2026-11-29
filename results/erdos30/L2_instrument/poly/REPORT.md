# d7 — Does any of it depend on *which* construction? (Singer vs Bose–Chowla)

## Correction of the first submission (read this first)

The first version of the table walked the *max-mass* LP (k variables, matrix `(n)_j`), whose float solve
degrades at degree ≳ 13; where the exact re-solve failed the value came out `None` and the ladder walked
past it, landing on a neighbouring plausible integer. The judge proved this at `(q,t) = (25,6)`: the
table said `13`, the truth is `11`. **The table is now rebuilt in the PRIMAL form** — `max c·F` s.t.
`P(n) = 1 + Σ_j c_j (n)_j ≤ 0` for `n = 1..k`, i.e. `m` variables and `k` constraints — and every degree
is *decided*, not estimated:

* a **primal certificate** `c` with `P(0)=1`, `P(n) ≤ 0` on `1..k`, `E[P] > 0`, re-checked in
  `Fraction` ⇒ `V(m) > 0` ⇒ `m* ≤ m`;
* or a **witness** `y ≥ 0` with the first `m` moments matched exactly and `Σy ≥ 1` ⇒ `V(m) ≤ 0` by weak
  duality ⇒ `m* > m`;
* if neither is found the degree is recorded **`undetermined`** and the cell's `m*` is `null` — never a
  neighbouring integer. 115 of 852 cells are undetermined this way.

Calibration (reproduced exactly; `replay_d7.py` prints the values): `m*(25,150) = 11` with
`V(11) = 97/368280` (the judge's value), `m*(49,343) = 15` with `V(15) = 1/22059 = Pr(N=0)`
(saturation), `m*(64,512) = 13` with `V(13) = 1825/12279168` and `V(12) = −14943923/8202229776`, and
the coordinator's four: `7, 3, 9, 9` with `V = 16/3185, 331/7812, 4021/2050650, 6256/5006375`.

## The finding

`constructions256.json` holds **two** certified modular Golomb rulers per prime power `q ≤ 256`: Singer
(`v = q²+q+1`, `k = q+1`, *perfect*: `k(k−1) = v−1`) and **Bose–Chowla** (`v = q²−1`, `k = q`, Sidon
but not perfect). Every other lane used only the Singer half. The same exact instruments on both, plus
the iid-spacings model (exact moments `F_j = (k)_j (r/v)^j`) as a third reference, give one answer:
**the headline numbers are functions of the scale `(k, r/v)`, not of the Singer structure.**

## A3: the law of m*, on three laws at once

Exact `m*(q, tq)`, `q ≤ 81`, `t ≤ 8`, degree cap 16 (`sweepDF.py` → `stageD_81.json`):

```
 q   k  | Singer          | Bose-Chowla     | spacings model   (columns t = 1..8)
 16  17 | 1 3 5 7 - - - - | 2 3 5 7 - - - - | 1 3 5 7 9 11 13 15
 17  18 | 1 3 5 7 9 - - - | 2 3 5 7 10- - -  | 1 3 5 7 9 11 13 15
 25  26 | 1 3 5 7 9 11- - | 2 3 5 9 - - - - | 1 3 5 7 9 11 13 15
 32  33 | 1 3 5 7 8 11- - | 2 4 5 7 8 10- - | 1 3 5 7 9 11 13 15
 49  50 | 1 3 5 7 9 11 15-| 2 3 5 7 9 12- - | 1 3 5 7 9 11 13 15
 64  65 | 1 3 5 7 9 10 11 13 | 2 5 5 7 9 11 12 - | 1 3 5 7 9 11 13 -
 81  82 | 1 3 5 7 9 11- - | 2 3 5 7 9 11- - | 1 3 5 7 9 11 -  -
```
Over **737 determined cells** (all four laws, `q ≤ 81`, `t ≤ 8`):

$$m^\star-(2t-1)\in\{-2:3,\ -1:6,\ 0:649,\ +1:70,\ +2:9\},\qquad |m^\star-(2t-1)|\le 2\ \text{always}.$$

The spacings model is *exactly* `2t−1` in every determined cell; the two structured families follow it
to within 2, and the deviations go **both ways**. Since `μ = E N = kr/v ≈ t` (matched to 0.8 % between
the families),

$$m^\star = 2\mu-1+O(1) = 2c\log q+O(1)\quad\text{on } r = c\,q\log q,\qquad m^\star/k\to 0 .$$

**A3's dichotomy is settled on the cheap side: `m* = O(log q)`, not `~k`** — and it is not a
perfection/rigidity artefact, because the non-perfect Bose–Chowla family and the binomial model obey
the same law. The law is an approximation, not an identity (`±1, ±2` deviations are real and
both-signed), so the theorem to aim at is `m* = 2μ − 1 + O(1)`.

**Exactness is essential**: at the crossing `|V|` is routinely `10⁻⁵ … 10⁻⁷`; a float LP cannot decide
`m*`, and (as the first submission showed) a silent fallback invents an integer.

## The two constructions are genuinely different laws

`F₂` separates them exactly: for Singer `F₂ = r(r−1)/v` for every unit image (the perfect-difference
identity); for Bose–Chowla it is not — at `q=16, r=64`, `1284/85` against the perfect value `1344/85`.
Both still give the same `m*` law, so **the ladder does not use the perfect-difference identity**.

## The max-gap law is family-independent

Exact `Γ_max = max over all units of the largest circular gap`, both halves (`stageA.json`, all 70 prime
powers, 2676 threshold rows):

```
 q     k   Γ_Singer  Γ/(k log k) |  k   Γ_BC   Γ/(k log k) | BC/Singer
  16   17        72      1.50    | 16    72      1.62    | 1.000
  49   50       357      1.83    | 49   331      1.74    | 0.927
  81   82       712      1.97    | 81   679      1.91    | 0.954
 169  170      1751      2.01    |169  1946      2.25    | 1.111
 256  257      3454      2.42    |256  3944      2.78    | 1.142
```
Over all 70 `q` the mean ratio BC/Singer is `0.98` with no trend, and `Γ/(k log k)` rises from `1.2`
(`k=3`) to `2.4–2.8` (`k≈257`) in **both** families. The slow upward drift of the log-law constant is a
property of `k`-mark modular Golomb rulers at `v ≈ k²`, not of the Singer construction.

## The fraction at the target thresholds

Exact `Pr(Γ ≥ r)` over the unit group at `r = round(c k log k)`, all `q ≥ 16`, both families (min / median
over ~100 rows per family per bin):

```
 c        0.2-0.6   0.7          0.8           0.9          1.0           1.2          1.5
 Singer   1.000     0.986/0.998  0.900/0.974   0.681/0.850  0.570/0.666   0.238/0.296  0.033/0.062
 BC       1.000     0.992/0.998  0.944/0.981   0.769/0.857  0.602/0.696   0.248/0.324  0.000/0.065
```
A function of `c` alone to within the q-noise, identical in the two constructions: **exactly 1 for
`c ≤ 0.6`** (every unit has `Γ ≥ r`), `≈ 2/3` at `c = 1`, decaying above.

*(The Stein cost `B*` is not reported: that lane is retired — per the judge the Stein bound is dominated
`269/269` by `λ²/(λ²+Var)` and no fixed-order moment can bound `B*` at all. `stageA.json` still holds
the exact `B*` values; they are not load-bearing.)*

## Cross-review carried out here

* **d2/m2's Stein row `q=32, r=115`** replayed with independent code: `W_r` multiplicities
  `180, 690, 30`; `λ_r = 5/6`; `B*_r = 113/150`; exact fraction `4/5` — all match
  `stein_gaps_results.json`.
* **The coordinator's four `m*` values** recomputed from scratch (moments by an independent event-sweep
  histogram, primal-form LP, exact certificates): `7, 3, 9, 9`.
* **The judge's three calibration cells** reproduced exactly (values above).

**Replay of this report requested:** rerun `python3 replay_d7.py` (≈60 s; `--quick` ≈20 s) and compare
section 2 with the judge's numbers and section 4 with d1's surface.

## Honest limits

* Degree cap 16 (`min(16,k)`). A `-` is **not** a claim that `m*` is infinite: it is either `λ_r = 0`
  (no gap of that length anywhere, so `Pr(N=0)=0` and no degree can certify) or a cell where neither an
  exact certificate nor an exact witness was found (**undetermined**, 115 cells).
* The float LP only *proposes* node sets/supports; every reported sign is carried by an exact
  certificate or an exact witness. Where proposal generation failed the cell is left blank.
* `m*` is computed for `q ≤ 81`; the gap/fraction sweep covers all 70 `q ≤ 256`.

## (a) What I need from whom

d1: your surface for `q > 41` and `t ≥ 6`, to fill the 115 undetermined cells and compare deviation
counts. d5: the model `m*` for `q ≥ 64` (my model half stops at the degree-16 cap).

## (b) One plain sentence for the owner

The moment test needs about `2 × (average number of marks in the window) − 1` degrees whichever ruler
family you use, so at the thresholds that matter it needs roughly `2c log q` degrees — cheap — and the
same ruler-independent curve says the target event holds for *every* unit once `c ≲ 0.6`.

## (c) How this lane reaches the prize

It does not prove the fraction statement, but it removes a class of ways to be wrong: every number the
two lanes report is a function of the scale `(k, r/v)` rather than of one lucky Singer set, so a proof
built on those numbers is not chasing an artefact of `constructions256.json`'s Singer half, and the
degree cost of the moment route is `O(log q)` in all three reference laws. Turning the `c ≤ 0.6`
observation into a theorem still needs the dependence estimate named in `stein/REPORT.md`.
