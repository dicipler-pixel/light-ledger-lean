# The multiplier wall as a phase-winding loop: what the frame gives, and what it does not

Written 30 Nov at the owner's suggestion: treat the multiplier dependence as a *loop* in the sense of a
functional calculus — the orbit of the projected set under the unit group — where the magnitudes are pinned
and only phases move, so the loop either winds freely or resonates. Then test the resonance idea.

## The frame, and it is exactly right about one thing

For `P = π_d(D) ⊂ ℤ/d` and a unit `u`, the dilation `P ↦ uP` permutes the Fourier magnitudes:

$$\big|\widehat{uP}(\xi)\big| \;=\; \big|\widehat P(u^{-1}\xi)\big| .$$

So **along the whole multiplier orbit the power spectrum is fixed as a multiset and only the phases wind.**
Two consequences, both real:

* every argument that uses only `|P̂|` — which is every Fejér/Delsarte-type bound this lane has used — is
  **constant on the orbit**, so no such bound can ever prove that `max_u` is large. That is why the spectral
  instruments in this lane stalled, and it is the owner's "the invariant cannot see the phase".
* the difference-set condition `λ = 1` is what *pins* the magnitudes (`|D̂(ξ)|² = q` exactly), so the sweep
  over multipliers moves the set through a fixed-magnitude family. The exclusion fixes the amplitudes and
  forces all the variation into the phases.

The isotypic decomposition is also explicit and needs no computation: the orbits of `ℤ/d` under
`(ℤ/d)^*` are indexed by the divisors `m | d`, with orbit `m` having **`φ(m)` elements** (total
`Σ_{m|d} φ(m) = d`). So "resonance" in the strict sense — a stabiliser, a phase that cannot wind — is
exactly a **proper divisor `m | d`**, and the resonant fraction of `ℤ/d` is `1 − φ(d)/d`.

## The resonance idea, tested, and it fails

If the loop's obstruction were resonance, the ratio `M(q)/(q ln q)` should drop when the orbit structure is
resonant, i.e. when `1 − φ(d)/d` is large or `d` has many divisors. Over all 56 `p_min = 3` cases:

| resonant measure | `r` against `M/(q ln q)` | `r` against `M/pred` |
|---|---|---|
| resonant fraction `1 − φ(d)/d` | **−0.13** | −0.09 |
| number of divisors of `d` | +0.14 | +0.15 |
| `ln(largest proper divisor)/ln d` | +0.27 | +0.28 |
| `ln d / ln k` | +0.63 | +0.58 |

There is **no resonance signal**. The extremes make it plain: the lowest ratio (`q = 16`, `0.428`) has
resonant fraction `0.209`, but so does one of the highest (`q = 277`, `1.035`, `0.192`); and the second
lowest (`q = 19`, `0.500`) has resonant fraction `0.008`, as does the second highest (`q = 409`, `1.002`,
`0.000`). Both ends contain both values. The phases wind freely enough that stabilisers do not matter.

So the specific picture "it hits the wall and, unable to go round, resonates" is **not** what the data
shows. What the data shows is a **free Gumbel maximum**: `M ≈ (d*/k)(ln k + ln φ(d*))` with `r = 0.99` over
all 56, i.e. the multipliers behave as if independent, and the wall is not a resonance but the *absence of a
proof that they do*.

## The cheapest concrete attack that survives the frame

Since magnitudes are pinned and phases wind freely, the only usable information is the *phase distribution
over the orbit*, and the cheapest way to get it is to average over the orbit rather than argue about
dependence. Concretely, for the count of empty `r`-windows `W_r(P) = #{a : [a, a+r) ∩ P = ∅}`:

$$\sum_{u \in U} W_r(uP) \;=\; \sum_a \#\{u : uP \cap [a,a+r) = \varnothing\},$$

and the `u`-sum is a **Ramanujan sum** `c_d(n) = Σ_{u∈U} e(nu/d)` whenever the inner count is written in
Fourier form — an object that is *exactly* computable, with
`c_d(n) = μ(d/(d,n))φ(d)/φ(d/(d,n))`. ~~and bounded by `τ(d)` (`|c_d(n)| ≤ τ(d)` always)~~ **That bound was
wrong: the truth is `|c_d(n)| ≤ (d,n)`, and `c_91(13) = −12` against `τ(91) = 4` refutes the old form
outright — see [`CORRECTION_3HALVES.md`](CORRECTION_3HALVES.md) item 3.** So the dependence between multipliers,
which is blocked for the Singer gap itself, becomes an **exact character-orthogonality computation** the
moment the statistic is written spectrally. That is the cheapest attack: it costs one Ramanujan-sum
identity, not a dependence hypothesis.

**What it would have to deliver:** `Σ_u W_r(uP) ≥ 1` at `r ≈ c(d/k) ln k` for some absolute `c > 0`. The
pigeonhole bound gives only `M ≥ d/k`, hence `M/(q ln q) ≥ 1/(3 ln q) → 0`; the observed truth is
`≥ 0.428` on the whole class and `≥ 0.607` past `q = 100`. The entire gap is the `ln k` factor.

**Not yet done, and not claimed:** the Ramanujan average has not been evaluated here. It is the concrete
next object, and it is a finite computation per `(q,d,r)` plus a uniform bound in `r`.

## Correction from the swarm: the orbit is not needed, and the phase frame answers the wrong question

Swarm `smx3b57om` member m3 checked the reduction the frame above assumes, and it is wrong.

**A single image already carries the `ln k`.** Computing `cyc_d(π_d(D))` for the identity multiplier `u = 1`
only, from the certified sets, at `q = 7, 13, 16, 19, 25, 31, 49, 61, 64, 121, 169, 256`, the ratio to
`(d/k)ln k` is `1.417, 1.044, 1.121, 1.157, 0.919, 0.893, 1.173, 0.989, 1.168, 0.919, 1.497, 1.083` —
minimum `0.893`, no image below `0.64` in m3's 28-case sweep. So

$$M(q) \;\ge\; \operatorname{cyc}_d(\pi_d(D)) \;\ge\; c'\,\frac dk\ln k \quad (c' \approx 0.9\ \text{measured})$$

needs **no orbit at all**: proving a bound for one projection suffices, and gives `M/(q ln q) ≥ c'/3 ≈ 0.30`,
a positive constant, which is the whole target.

**Consequence for the frame above, stated plainly.** The phase-blindness argument ("`|P̂|` is constant on the
orbit, so spectral instruments are blind") is correct *but it answers the wrong question*: it constrains only
proofs of the **orbit maximum**. For a **single** projection there is no orbit, magnitudes are fully usable,
and the Fejér/Delsarte machinery applies exactly as it does for the un-projected Singer set. So the wall is
not "multiplier dependence" — it is the original single-set gap question, seen in a quotient. That also means
lanes 1, 2 and 4 of the running swarm attack more than the target needs.

**Two structural results that survive.**

1. **The Gumbel sample size is `φ(d)/(3m)`, not `φ(d)`** (`|Stab(P)| = 3m` for `q = p^m`). Recomputing the
   predictor over all 56 with the effective sample size raises the median `M/pred` from `0.793` to **`0.875`**
   and, decisively, moves the outlier `q = 16` from `0.499` to **`0.767`** — into line with the rest. The
   mechanism was right; the predictor was mis-specified.
2. **Moment arguments are provably empty.** With `λ = 3` and `d = (q²+q+1)/3`, "all gaps `< r`" forces
   `λ(1−1/r) + q/r ≥ q²/d`, whose slack is
   `3(q+1)/(q²+q+1) + (q−3)/r > 0` for every `r > 0` and `q ≥ 3`. So the moment constraints are consistent
   with "all gaps `< r`" for every `r`, and no energy / Paley–Zygmund / fixed-order-moment argument can bound
   the gap. (Arithmetic checked here; the underlying proof is m3's.)

**Not verified here:** m3's hard-core estimate that `Σ_u W_r` needs every order `j ≤ ln k` to relative
accuracy `√(ln k)/k²`, because the largest term `dk/√(2π ln k)` dwarfs the answer `d/k`. Recorded as m3's
claim.

## Where the lane now stands after three reports (m3, m2, m1)

The question has moved twice and is now a single inequality. State, each item checked here unless marked:

**Proved.**
* `M(q) ≥ √2·(d*/k)(1+o(1))` — m1's Thm 2, from `(√(1+8d*/p_min) − 1)/2`. Beats the pigeonhole `d*/k` by
  `√2` and is **optimal for order-2 data**, which is exactly why the residual factor is `ln k`.
* **Order-2 invariance is exact** (m1 Lemma 1): the projected *multiset* correlation is `v/d` off zero and
  `v/d − 1` at zero, so every functional of `uP` of order ≤ 2 is `u`-invariant. Order-2 methods cannot see
  the multiplier at all.
* **Moment arguments are empty** (m3; m1 Thm 4 independently): the constraints from order ≤ m collision data
  cannot bound the gap; reaching `λ ~ ln k` needs order `(1.6–2.5) ln k` (Bonferroni thresholds
  `1, 1.596, 2.181, 2.759, 3.334, 3.905`; LP values `1, 2.000, 3.117`).
* The **single image suffices** (m3): `cyc_d(π_d(D))` alone is `[0.893, 1.497]·(d/k)ln k` on 12 certified
  cases, so **the multiplier orbit is not needed** for a positive constant, and the phase-blindness argument
  answers the wrong question.

**Certified on a finite range.** m2's Thm E: for **all 98** prime powers `q ≤ 500` with `v` composite,
`T_{d*}(⌈(d*/k)ln k⌉) ≥ φ(d*)`, hence `M(q) ≥ ⌈(d*/k)ln k⌉`. I re-verified the mechanism at
`q = 7, 13, 16, 19, 25, 31, 49`, where `T/φ = 2.67, 3.40, 2.67, 2.71, 5.40, 8.76, 16.44`. The true crossing
is at `r* ≈ 1.6 (d*/k)ln k`, i.e. `M ≥ 1.22 (d*/k)ln k`.

**The remaining target, in one line.** A coarse Poisson bound

$$T_d(r) \;\ge\; \phi(d)\, d\,\Big(1-\frac kd\Big)^{r}, \qquad\text{with}\qquad (1+\varepsilon) \le \frac{\ln d}{\ln k},$$

would give the `ln k` and hence `M(q)/(q ln q) ≥ c > 0`. Equivalently (m2's Thm D) the Ramanujan expansion
needs every order `s ≤ ln k` because the largest term `≈ dk/√(2π ln k)` dwarfs the answer `d/k`; the `ln k`
lives in the tail of an alternating sum, not in a leading term. **That is the wall, stated exactly.**

**Standing check, from m1's trap report.** An implementation that produced `|D| = 243` instead of `272` at
`q = 271`, i.e. exactly in the `q ≡ 1 (mod 3)` class this lane lives on, would contaminate every `M(q)`
computed from it without ever failing loudly. Every script must assert `|D| = q+1` **and** the `λ = 1`
certificate before using a set. (`singergap.singer_set` passes both at `q = 271`; the table's values are
safe.)

**Correction to this file's own earlier claim.** The paragraph above that derived the wall from "the phases
wind freely, so average over the orbit" is superseded: the orbit average is unnecessary (m3), order-2
arguments are exhausted (m1), and the difficulty is a tail-of-an-alternating-sum problem (m2, Thm D), not a
dependence problem.

## Two more, and the lane has a real theorem now: `3/2` is the wall for `λ = 1`

**m5 proved, for every prime power `q`:** `M(q) ≥ (3/2 − O(1/k))·d*/k`. The argument is elementary and
needs no characters, no orbit average, and no maximum over units — it holds for every single `u`, so `u = 1`
suffices.

* `λ = 1` in `ℤ/v` makes the fold correlation exactly `n = v/d` off zero, so every nonzero difference of `P`
  is realised **at most `n` times**, and a repeated *gap value* is a repeated difference. So no gap value
  occurs more than `n` times.
* Packing: `q'` positive integers summing to `d`, each value used at most `n` times, have sum at most
  `n(mR − m(m−1)/2)` with `m = ⌈q'/n⌉`. Inverting gives
  `cyc_d(uP) ≥ (d + n·m(m−1)/2)/(n·m)`, i.e. `≈ d/q' + q'd/(2v) ≈ q/3 + q/6 = q/2`, which is `(3/2)(d/k)`.

I verified it on the certified sets: `n = 3` and the **maximum gap multiplicity is exactly `3 = n`** in every
case checked (`q = 7, 13, 16, 19, 25, 31, 49, 64, 121, 169, 256`), so the lemma is exactly tight; the bound
evaluates to `3.11, 6.07, 7.56, 9.05, 12.04, 15.03, 24.02, 31.52, 60.01, 84.01, 127.50` against actual
single-image gaps `8, 20, 19, 28, 48, 62, 130, 157, 352, 596, 899` — valid, and weak by a factor `2.5–7.1`
because it is a per-unit bound while `M` maximises over units.

**And the route ends there.** `λ = 1` alone caps at `3/2`: the extremal gap multiset (`n` copies of every
integer in `[q/6, q/2]`) attains max `q/2` and sum `d`, so no use of order-2 data can beat `3/2`. Three
independent routes now say the same thing — m5 constructively, m1 by LP duality (order-2 optimal), m3 by the
moment count. **`3/2` is the wall for `λ = 1`; the `ln k` lives strictly above order 2.**

> **CORRECTION, 30 Nov — the conclusion drawn from this sentence was wrong.** `3/2` is the wall of the
> *gap-multiplicity-only* relaxation, not of the problem. Sums of 2–5 consecutive gaps are also ordered
> differences competing for the same capacity `n`, and imposing them forces `lim inf G/μ ≥ 3/2 + ε`. The
> withdrawal, the argument and its effective version are in [`CORRECTION_3HALVES.md`](CORRECTION_3HALVES.md).
> The three "independent confirmations" listed in this paragraph were three confirmations of one weakened
> object. `λ = 1` remains exhausted *at* `3/2`; it is the conclusion "no more is available" that was false.

The same formula also *explains*
the binding-divisor law: it is `~(1/n)(v/k + k/2)`, decreasing in `n`, hence maximal at `d* = v/p_min` — so
the 98-of-98 argmax is a consequence, not a coincidence.

**m8's audit** corrected a false claim in a sibling lane (`q·π_d(D) = π_d(D) + 1` is false for every `d > 1`;
the truth is `q·D = D` by the Frobenius, `Tr(θ^{qi}) = Tr(θ^i)^q = Tr(θ^i)`). It then claimed this is *why*
`|Stab| = 3m` — **that part is also wrong: the stabiliser is not `3m`.** `q·D = D` gives `ord_d(q) | 3` only,
and at `q = 4, d* = 7` the support stabiliser is `{1,2,4}`, order 3, against `3m = 6` (see
[`CORRECTION_3HALVES.md`](CORRECTION_3HALVES.md) item 4). And its `n_eff = φ(d*)/|Stab|` predictor gives
`M/((d*/k)(ln k + ln n_eff)) ∈ [0.655, 1.006]`, mean `0.84`, **with no drift** — the first drift-free version,
which is what licenses quoting a constant.

## The lane's state, one paragraph

Order-2 data (equivalently `λ = 1`, equivalently the projected correlation) is **exhausted at `3/2`** — proved,
sharp, with an extremiser, from three directions. **But `3/2` is not the wall of the problem** (see the
correction above and [`CORRECTION_3HALVES.md`](CORRECTION_3HALVES.md)): the block-sum capacity forces
`3/2 + ε`, effective at `δ = 10⁻⁷¹` for `q ≥ 24n/δ`. The `ln k` needs order `(1.6–2.5)ln k`, and the object that
would supply it is the single inequality `T_d(r) ≥ φ(d)d(1−k/d)^r` with `(1+ε) ≤ ln d/ln k`, which m2
certified for all 98 composite `q ≤ 500` (`M ≥ ⌈(d*/k)ln k⌉` there) and which remains unproved. The best
*safe* empirical constant for a future proof to aim at is `c = 0.6` (tail minimum `0.607` past `q = 100`;
drift-free predictor mean `0.84`).

## The order-2 wall, now exact: every dilate has the same coverage second moment

m7's identity, verified here cell by cell: with `P = π_d(D)` as a multiset, `C_u(a) = #(uP ∩ [a,a+r))`,
`λ = v/d` and `c_d = #{(x,y) ∈ D² : x ≠ y, x ≡ y (mod d)} = n−1`,

$$\sum_a C_u(a) \;=\; k\,r, \qquad
\sum_a C_u(a)^2 \;=\; (k + c_d)\,r + \lambda\, r(r-1) \qquad\text{for EVERY unit } u.$$

I checked it at `q = 7, 13, 16, 19, 25`, for `r = 1, 2, 3, 5, d/4, d/2` and six units each: exact in every
cell, with `c_d = 2`, `λ = 3`. The `c_d` term is necessary — without it the identity fails, and with it the
formula is consistent at `r = d` where it must give `d·k²`.

**This is the strongest form of the level-2 barrier.** It is not merely that the difference correlation is
`u`-invariant (m1's Lemma 1): *every coverage second moment of every dilate is identical*. So no functional of
`{C_u(a)}` at second order can distinguish the multipliers at all, and a zero-free coverage `C ≥ 1` is
consistent with both moments at every `r`. Four independent confirmations of this wall now exist — m7 here,
m1 (Lemma 1 + Thm 4, LP duality), m3 (moment count), m5 (the `3/2` bound with an explicit extremiser).

**What the level-3 information would have to be, stated exactly:** the 3-point structure of `P` at
multiplicative ratios — for the dual route, the overlaps of the sets `S_p(t) = {u : up = t}` at ratios
`(a+i)/(a+i′)`. That is precisely what `λ = 1` does not determine.

**Calibration of the first-moment target.** With `r* = max{r : Σ_u W_r(uP) ≥ 1}` (m7, 15 values of `q`):
`r* ≥ M−1` and `r*/((d*/k)ln k) ∈ [0.89, 2.03]`. So proving `Σ_u W_r ≥ 1` at `r = (d*/k)ln k` would settle
`c = 1`, and the orbit average is not at a tight scale. That is the cleanest statement of what a successful
first-moment proof buys.

**One route left unverified and worth one more attempt.** The multiplicative-covering dual: `M(q) ≥ r` iff `r`
consecutive integer translates of `P^{-1}` fail to cover `(ℤ/d)^*`. The union bound gives only `r < φ(d)/k`,
weaker than `d/k`, so this lives or dies on overlap control — but it is the only lane in the run that attacks
the problem multiplicatively rather than additively.

## The swarm closed: 7 of 8 accepted, the target is not proved, and it now sits in finite geometry

`smx3b57om` (8 members, deepseek-v4.1-flash, 180 min) ended solved with seven accepted lanes and one
abandoned. What it settled:

| | |
|---|---|
| **proved** | `M(q) ≥ (3/2 − O(1/k))·d*/k` for every prime power `q`, by `λ=1` multiplicity packing (m5), **and independently** `M(q) ≥ β(q)/p_min` with `β = 3(q+1)/2` (prime `q`) or `q+√q+1`, by the line-free blocking-set bound (m4). Two unrelated mechanisms agreeing at exactly `3/2`. |
| **proved** | `M(q) ≥ √2·d*/k` from a second-moment refinement (m1), now superseded by `3/2` but historically the first bound past pigeonhole. |
| **the `λ=1` ceiling, exact** | `Σ_a C_u(a)² = (k+c_d)r + λr(r−1)` for **every** unit `u` (m7, verified cell-by-cell here), so every coverage second moment of the **fibre multiset** is dilate-invariant. Four independent confirmations that order-2 *multiset* data is exhausted. **Not** true of the support `1_P`: at `q=7, d=19` the support moments are `18` and `20` across units — and that route is now closed in the negative too, see [`SWARM_smx3fol7a.md`](SWARM_smx3fol7a.md). |
| **the `λ=1` ceiling, sharp** | `λ=1` alone caps at `3/2`, with an explicit extremal gap multiset (m5). This is a ceiling of one relaxation, not of the problem. |
| **certified finite** | `M(q) ≥ ⌈(d*/k)ln k⌉` for all 98 composite `q ≤ 500` (m2), the crossing at `≈1.6(d*/k)ln k`. |
| **the target, relocated — and it is the same target** | `cyc_d(uπ_d(D)) ≥ r+1` ⟺ `S_u` (an `m`-fold thickening of an AP) is **not a blocking set** of `PG(2,q)` (m4). Residual: "the `m`-arc unions `u[0,r)+H_m` cannot all block `PG(2,q)` at `r = c(d*/k)ln k`". **As of 30 Nov this is an identity, not a reduction:** with `E_u(r) = Σ_i(g_i − r)_+` over the cyclic forward gaps of `uP`, the number of lines disjoint from `S_u(r)` is exactly `n·E_u(r)` and `b(S_u(r)) = nr(q+1) − v + n·E_u(r)`, so `b > nr(q+1) − v` is *exactly* "some gap exceeds `r`". Geometry can only enter through coarse size or blocking bounds ([`SWARM_smx3fol7a.md`](SWARM_smx3fol7a.md), m3). |
| **why truncation fails** | the empty-window count is `χ_A(q)/((q−1)m)` for the arrangement `A = {Tr(g^{sd+uj}x)=0}` (m4) — a matroid characteristic polynomial whose `|S| ≥ 3` terms *are* collinearity data. |
| **first-moment calibration** | proving `Σ_u W_r ≥ 1` at `r = (d*/k)ln k` would give `c = 1`; measured `r*/((d*/k)ln k) ∈ [0.89, 2.03]`, so that route has slack (m7). |
| **predictor** | `M ≈ (d*/k)(ln k + ln n_eff)` with `n_eff = φ(d*)/|Stab|`, `Stab = ⟨q⟩` of order `3m`; ratio `[0.655, 1.006]`, mean `0.84`, **drift-free** (m8, m3). Safe empirical constant `c = 0.6`. |

**Not proved, and now precisely located:** the `ln k`. It cannot come from `λ = 1` (caps at `3/2`), nor from
any second-order statistic (dilate-invariant), nor from a truncated Ramanujan/moment expansion (`|S| ≥ 3`
terms are collinearity). It needs the three-point structure at multiplicative ratios — `Sing(l)` data in
`PG(2,q)`, or the multiplicative correlations at ratios `(a+i)/(a+i')`.

**One unverified route worth one attempt:** the multiplicative-covering dual, `M(q) ≥ r` ⟺ `r` consecutive
integer translates of `P^{-1}` fail to cover `(ℤ/d)^*` (m7, posted with an off-by-one). The union bound gives
only `r < φ(d)/k`, so it needs overlap control — but it is the only *multiplicative* attack in the run.

**Citations to keep unverified:** Bruen 1971 (`q+√q+1` for line-free blocking sets) and Blokhuis 1984
(`3(p+1)/2` in `PG(2,p)`) are classical and were used as stated; neither m4 nor I opened the papers.
Quoting them with attribution is fine; treating them as checked is not.
