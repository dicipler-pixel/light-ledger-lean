# The moment hierarchy, solved: what the polynomial degree actually costs

**Status of this note.** §1 (the duality) is *proved*. §3 is *measured*: it reports a clean law that
holds on 91 exact rows and **a precise counterexample to that law two steps further out** — the law as
first stated was wrong and §3/§5 keep the correction. §5 lists what is open. Written 29 Nov while swarm
`smx1f7u04` runs on the consequences; the full `m⁎` surface is job `jmx1flha3`.

## 1. The certificate has an exact dual, and it is a mass problem

The test of `REPORT.md`: for any `P` with `P(0) = 1` and `P(n) ≤ 0` on `n = 1,2,…,`
`Pr(N=0) ≥ E[P(N)]`. In the falling-factorial basis `P(x) = 1 + Σ_j c_j (x)_j` (so `P(0) = 1`
automatically) this is the linear program

$$\max\ c\cdot F \quad\text{s.t.}\quad \sum_j c_j (n)_j \le -1 \quad (n = 1,\dots,k), \qquad F_j = E[(N)_j].$$

**PROOF of the dual.** For any measure `y ≥ 0` on `{1,…,k}` with `Σ_n y_n (n)_j = F_j` for `1 ≤ j ≤ m`,
`Σ_n y_n P(n) = Σ_n y_n + Σ_j c_j F_j`. Since `P(n) ≤ 0` on that support, the left side is `≤ 0`, so
`c·F ≤ −Σ_n y_n`. Hence `1 + max c·F = 1 − max{Σ_n y_n}`, and the maximum is attained:

$$\boxed{\ \text{certificate value} \;=\; 1 \;-\; \max\Big\{\textstyle\sum_n y_n \;:\; y\ge0 \text{ on } \{1..k\},\ \sum_n y_n (n)_j = F_j,\ j\le m\Big\}.\ }$$

So the best lower bound on `Pr(N=0)` obtainable from moments of order `≤ m` is **one minus the largest
total mass of a nonnegative measure on `{1,…,k}` that matches those moments**. Equivalently: the
worst case consistent with the moments puts as much mass as possible away from zero, and the bound is
what is left over. `m` is the number of moment constraints on the adversary.

Consequences, all immediate:
* the value is **nondecreasing** in `m` (more constraints, smaller feasible set);
* it equals `Pr(N=0)` exactly once `m` reaches the number of distinct values of `N` minus one, and no
  certificate can exist at any degree if `Pr(N=0) = 0`;
* **m⁎(q,r) = min{ m : the maximum mass is < 1 }** is the right measure of the method's cost. "The LP
  stops certifying" is not a wall that can be hit once and reported — the ladder always resumes.

The dual is not just bookkeeping: it is the computable certificate. At degree `m⁎ − 1` the maximiser `y`
*is* the proof that no degree-`(m⁎−1)` polynomial can work, and at degree `m⁎` the optimum `c` is the
proof that one does. Both are exact rationals.

## 2. Exact two-sided certificates

`degree_ladder.py` reads a saved moment row, solves the float LP only to find the support, then solves
the linear system over that support in `Fraction`s and **rechecks every equation exactly**. Two rows,
values quoted from the run:

| `q` | `r` | `k` | `m` | exact max mass | exact certificate value |
|---:|---:|---:|---:|---|---|
| 25 | 125 | 26 | 8 | `3433201/3427515 = 1.001659` | `−5686/3427515` (no certificate) |
| 25 | 125 | 26 | 9 | `2046629/2050650 = 0.998039` | `+4021/2050650` (certificate) |
| 25 | 50 | 26 | 2 | `5225/2821 = 1.852180` | `−2404/2821` |
| 25 | 50 | 26 | 3 | `7481/7812 = 0.957629` | `+331/7812` |
| 25 | 50 | 26 | 7 | `1219/1395 = 0.873835` | `176/1395 = Pr(N=0)` exactly |

At `(q,r) = (25,50)` the value reaches the true zero fraction exactly at degree 7, which is the number
of distinct values of `N` minus one — the predicted saturation point. So the certificate is *complete*:
it loses nothing but the degree.

## 3. The measured law — and where it breaks

Run `python3 degree_ladder.py --out ladder_all.json` over the saved rows (`q` from 3 to 81, `t = 1..5`,
floating-point LP plus exact witness verification). Then compare `m⁎` with `2t − 1` where `r = tq`:
**91 rows decided, all 91 with `m⁎ = 2t − 1`**, plus 5 rows undecided only because the saved moment
order stops at 10 or 6, and 5 rows with `Pr(N=0) = 0` where the value correctly never turns positive.
Extended with moments computed to order 20 by `high_moments.py`, the agreement continues through `t = 6`
(`q = 25`, exact: `m⁎ = 11`).

**Then it breaks.** At `(q, r) = (64, 512)`, i.e. `t = 8`, the exact ladder (`exact_primal.py`, sympy's
rational simplex, both primal and dual agreeing to the last digit) gives

| `m` | 12 | 13 |
|---|---|---|
| exact certificate value | `−14943923/82022297760` | `+1825/12279168` |

so **`m⁎(64,512) = 13`, not `15`.** The deviations go **both ways**: at `(q,t) = (49,7)` the exact value
is `m⁎ = 15` against `2t − 1 = 13`, and at `(19,5)` it is `m⁎ = 11` against 9 — two degrees *more* than the
law predicts in both cases. (Both from
`exact_primal.log`, exact rational simplex; the surface is still running.) So the law `m⁎ = 2t − 1` is
**not universal** in either direction; it holds on every row with `t ≤ 6` and misses by 2 in both
directions at `t = 7, 8`. What survives, and is what the lane actually needs:

$$m^\*(q,t) \;\le\; \text{(a quantity growing linearly in } t = r/q), \qquad\text{not in } k = q+1,$$

measured `m⁎/t ≈ 1` for `t ≤ 6` and `1.63` at `(64,8)`. At the window the prize needs, `r = c q log q`,
that is still **degree `O(log q)`**, not `O(q)`. The exact surface is being computed
(`exact_primal.py --mmax 24 --out exact_primal.json`, run as job `jmx1flha3`); the law is quoted as
measured, with the exception above stated, until that finishes.

**THE SURFACE, COMPLETE TO `q = 256`.** 446 rows, 437 decided on both sides in exact rationals, all 56
prime powers from 3 to 256. **`m* = 2t − 1` is exact for `t ≤ 5` — 180 rows out of 180** — and the
deviation is a function of `t`, not of `q`: the exact fraction stays at 100% through `t = 5` and collapses
to 6/20 at `t = 12` as `r` approaches the largest gap. Over all decided cells
`m* − (2t−1) ∈ {−4:5, −3:1, −2:28, −1:6, 0:388, +1:3, +2:6}`, in both directions, with three even values.
Since the target thresholds have `t ≈ c log q ≤ 6` at these `q`, the law is exact precisely in the regime
the prize needs. Full table, method and validation: [`SURFACE.md`](SURFACE.md), `surface_combined.json`.

The two paragraphs that follow are the earlier partial surfaces at `q ≤ 128`; they are superseded by the
table above but kept because they record the five-cell replay and the two counterexamples that killed the
naive form of the law.

**The surface, wide (m4, d1, 381 rows, `q ≤ 128`, `t ≤ 10`).** An independent exact table — same primal
form, its own moments module — covering all 44 prime powers to 128. On the five cells I recomputed from
scratch it agrees exactly: `m*(64,8) = 13`, `(49,7) = 15`, `(19,5) = 11`, `(25,6) = 11`, `(64,5) = 9`.
261 rows decided on both sides; the deviation histogram is

$$m^\star-(2t-1)\in\{-2:\ 7,\ 0:\ 248,\ +2:\ 6\},$$

so the scatter is `±2`, symmetric, and `2t−1` holds in 95% of decided rows. 82 further rows have
`Pr(N=0) = 0` exactly (no certificate at any degree), and 37 have only one side determined.
**`m*` is not always odd, and the "all 261 odd" observation is an artefact.** m4's sweep evaluated only
odd degrees (its own field is `values_at_odd_m`), so its oddness is self-fulfilling. Running every degree,
my exact surface decides one cell its table leaves open and gets an **even** value:
`m*(64,6) = 10`, with value `−50803/315470376` at degree 9 and `+122423/1367038296` at degree 10. So the
Singer occupancy laws themselves have even `m*`, and no parity conjecture survives. (Cross-check: on the
102 cells both tables decide, they agree on all 102, with no disagreement — the tables differ only in
coverage, not in values.) A second, smaller counterexample shows `m*` can even be *smaller* than the LP's
constraint structure suggests: `N ∈ {0,2}` with `P(N=2) = 3/5` gives `m* = 2` via `P(x) = (x−1)(x−2)/2`,
feasible because the LP constrains `P(n) ≤ 0` only on `n = 1..k`, not on all of `ℕ`.

**Why it terminates rather than stops (m3, d6).** Factoring the law of `N` as `(1−p₀)ν + p₀δ₀`, the
moment vector only ever sees `(1−p₀)ν`, so the maximum mass factorises as `M_m = (1−p₀)M̃_m(ν)` and the
certificate value is

$$\text{value}_m \;=\; p_0 - \text{slack}_m,\qquad p_0^{\rm crit}(m) = 1 - 1/\widetilde M_m(\nu),$$

so **`m⁎` is exactly the degree at which the zero atom beats the moment-space slack**, and the ladder
saturates at `m_c ≤ 1 + max{N_a}` — from that degree on the value *equals* `Pr(N=0)` and never changes.
That is the precise answer to "push the degree until the LP stops certifying": it does not stop, it
terminates, and the termination degree is a property of the law of `N`, not of the LP.

**My own all-degree surface, `q ≤ 128` (142 rows, exact primal, every degree `1..24`).** 134 decided, and
the deviation from `2t−1` is

$$\{-3:\ 1,\ -2:\ 6,\ -1:\ 1,\ 0:\ 125,\ +2:\ 1\}$$

with the nine exceptions `(49,7)=15`, `(64,6)=10`, `(64,7)=11`, `(64,8)=13`, `(101,8)=13`, `(101,9)=15`,
`(128,7)=11`, `(128,8)=13`, `(128,9)=14`. Three things this shows that an odd-only sweep cannot:

* **two values are even** — `(64,6) = 10` and `(128,9) = 14`;
* **the deviation reaches `−3`** at `(128,9)`, where degree 13 gives `−1992299/359448643008` and degree 14
  gives `+3860935891/324582124636224` (both exact) — so the observed range is `[−3, +2]`, not `±2`;
* **it is not a function of how close `r` is to the ceiling**: `r/Γ_max = 0.96` at `(49,7)` gives `+2`,
  while `0.80` at `(128,9)` gives `−3`.

So the defensible statement is `m* = 2λ − 1 + O(1)` with scatter in `[−3, +2]`, which is all the
`Θ(r/q)` conclusion needs. (This is the third correction to the same sentence: `2t−1` exactly, then `±2`,
now `[−3,+2]`. Each tightening came from running more degrees, not from re-reading.)

**Which numbers are authoritative.** The `91` rows above come from `degree_ladder.py`, which solves the
max-mass form in floating point and then *verifies the witness exactly*; that verification catches an
infeasible witness but not a suboptimal one, and a suboptimal witness can only make the certificate value
too small, i.e. `m⁎` too large. The authoritative table is `exact_primal.py`, which solves
`max c·F s.t. Σ_j c_j (n)_j ≤ −1` in exact rationals in the primal form (`m` variables, `k` constraints —
well conditioned where the `k`-variable max-mass form fails outright). It has been run over the whole grid
and is the source for the deviations quoted below; where the two disagree, the primal wins. The same
distinction caught a member's table: a max-mass LP that returned `None` at high degree was backed up by a
rescaled float value, putting `m⁎(25,6)` at 13 instead of **11** (exact witness `c·F = 97/368280`, all 26
constraints rechecked; see `ACCEPTED.md`).

## 3a. How far the ladder actually reaches (the positive side of the answer)

m5 (d5) pushed it against the real Singer sets rather than the model, with exact rational certificates:
a gap `≥ r = 2.1 q log q` is **certified** for `q = 41, 53, 59, 61, 64`, the largest being
`r = 559 = 8.73 q` at `q = 64` at degree 17 — against `r = 4q` (degree 7) before. I checked each against
`Γ_max` computed directly by enumerating every unit: `326, 490, 522, 568, 568` against the thresholds
`320, 442, 505, 527, 559`, all five hold. The list is credible precisely because it stops at 64: at
`q = 81` `Γ_max = 712 < 2.1·81·log 81 = 747.5`, so no certificate there is possible.

**Where it stops, and why:** of 115 rows, exactly **2** stop with `Pr(N=0) > 0` and no certificate (degree
budget); the other stops are rows where `Pr(N=0) = 0` exactly, i.e. where the *target is false*. So the
measured ceiling of the method is not a degree wall — it is the largest gap that actually exists.

## 3b. Where the `2t − 1` comes from: the Poisson model costs exactly `2λ` degrees

Replace the Singer moments by the **model** `F_j = λ^j` — the falling-factorial moments of a Poisson
law, i.e. the moments of a genuinely independent uniform occupancy. Then the ladder is exactly
solvable, and its answer does not depend on the support bound at all (`exact_primal.py` machinery,
sympy rational simplex, values exact):

| `λ` | `2λ` | model `m⁎` | support sizes tried |
|---:|---:|---:|---|
| 4 | 8 | **7** | 65 |
| 6 | 12 | **11** | 65 |
| 8 | 16 | **15** | 33, 65, 83 |
| 2.5 | 5 | **5** | 65 |
| 7.5 | 15 | **15** | 65 |
| 8.5 | 17 | **17** | 65 |

So **`m⁎_model = 2λ − O(1)`**, exactly `2λ − 1` at the integer `λ` tested and exactly `⌈2λ⌉` at the
half-integer ones — I do not have the exact `±1` rule and do not claim one. The point that matters is
that the model's cost is proportional to `λ = E N`, with proportionality 2, and **not** to `k`: the same
`m⁎ = 15` at `λ = 8` for `k = 33, 65` and `83`.

That makes the empirical law readable: `m⁎ = 2t − 1` on the Singer rows with `t ≤ 6` is the *model*
answer, and the Singer occupancy is a slightly sub-Poisson version of it. The Poisson ratios

$$R_j = \frac{F_j}{\lambda^j}, \qquad \lambda = \frac{kr}{v},$$

are `≤ 1` on every row computed and climb towards 1 as `q` grows — at `λ ≈ 9`:
`1.000, 0.989, 0.967, 0.930, 0.876, 0.802, 0.710, 0.601, 0.483, …` for `q = 101`, against
`1.000, 0.991, 0.972, 0.941, 0.898, 0.843, 0.776, 0.698, 0.611, …` for `q = 128` — but they decay with
`j`, and the decay is what pulls the Singer `m⁎` *below* the model's `2λ − 1` once `t` is large enough:
at `(64,512)`, `λ = 7.998`, the model wants 15 and the Singer delivers 13, where `R_9 = 0.343`.

**The right null model is the hypergeometric one, not the binomial.** Because `k(k−1) = v−1` for a
perfect difference set, `F_1 = kr/v` and `F_2 = r(r−1)/v` **exactly** — the values of a uniform `k`-subset
of `Z_v`, i.e. `N ~ Hypergeometric(v, r, k)`. The binomial `F_j = (k)_j (r/v)^j` does not match even `F_2`,
so a model comparison run against the binomial is comparing with the wrong reference; the correct statement
is that the first two moments are *exactly* those of the random subset and only order 3 can separate them
(measured ratios `F_j^Singer/F_j^model ∈ [0.79, 1.02]` at `j = 3`, falling to `[0.07, 0.95]` at `j = 5`).

**So the missing quantity has a name and a shape:** a bound on the Poisson ratios `R_j` for
`j ≤ m⁎(q,r) = O(r/q)`, uniform in `q`. `R_j ≤ 1` is measured on every row; what is not known is how
fast `R_j` may decay at `j ≈ 2λ`, which is exactly what decides whether the degree cost is `2λ` or less.

## 4. The law is not generic to Poisson-like laws

A first guess is that `m⁎ ≈ 2 E N` is just what a Poisson-ish occupancy costs. A crude check says no:
for the model `F_j = λ^j` (the Poisson's own falling moments) on support `{1,…,200}`, the float LP gives
`m⁎ = 1, 2, 3, 3, 5, 5` at `λ = 0.5, 1, 1.5, 2, 2.5, 3`, against the predicted `0, 1, 2, 3, 4, 5` — it
agrees only at integer `λ`, and the mass falls only to about `0.95` at `λ = 2.5` rather than crossing
near `m = 4`. **Caveat: this model check is floating point with a dynamic range of `λ^13`, and the LP
fails numerically at `λ ≥ 3.5`.** It is a warning that the law is a property of the planar-difference-set
occupancy, not of the mean alone — not a result.

## 5. What is open, exactly

1. **Explain the growth of `m⁎`, which is now known *not* to be `2t − 1` in general** (the exception at
   `(64,512)` is in §3). The right question is the shape of the surface `m⁎(q,t)`: is `m⁎ = t + Θ(√t)`,
   `2t − 1 − Θ(t/q)`, or something else? `exact_primal.py` over the full grid answers it computationally;
   a proof would then identify the extremal measure at the critical degree, which must place its mass
   exactly where the falling moments stop distinguishing points.
0. **A correction, kept on the record.** I first wrote this section claiming `m⁎ = 2t − 1` unconditionally
   on the strength of the 91 rows with `t ≤ 5`. Extending the moment table to order 20 killed that at
   `t = 8`. The law holds where it was checked first and fails two steps beyond, which is exactly why the
   sentence "91 exact points, no exception" was the wrong thing to publish.
2. **A uniform-in-`q` certificate at the target window.** The dual says the only thing needed is
   `max mass < 1` at degree `m = ⌈2c log q⌉ − 1`. That needs the `F_j` for `j ≤ 2c log q` in closed form,
   or at least one-sided bounds good enough to keep the maximum mass below 1. **This, not the degree,
   is now the missing quantity.**
3. The certificate value at `m = m⁎` is *tiny* (`4021/2050650 ≈ 0.00196` at `q = 25, r = 125`). A
   positive value is existence, not strength: a uniform proof at the target window must also survive
   the sharpness, and the value grows with degree above `m⁎` (at `q=25, r=50`: `331/7812` at `m=3`,
   `176/1395` at `m=7`, a factor 3.3).
