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

## The fit, done and verified (28 Nov)

Two members fitted both laws to the 40,079 published orders `k ≥ 100`, and **I reproduced their numbers to the
last digit** from my own parse of the 41 official zips:

| model | fit | log-SSE |
|---|---|---|
| power | `log s = 2.0847 + 1.14347 log k` | **237.3631** |
| log | `log(s/k) = 0.6394 + 1.25119 log log k` | **217.3380** |

`ΔSSE = 20.03`, `ΔAIC = 3532.44` in favour of the **log law**, which also wins every forward-validation cutoff,
every next-octave split and the 10-fold block CV. **On the published data the logarithmic law predicts better
than any fixed power, by a wide margin.** The qualification stands: on `k ≥ 20,000` alone the two are tied, so
this is an empirical verdict, not an asymptotic one, and it says the constructions are *consistent* with
`s_k = k^{1+o(1)}` — which is what the prize needs.

**Data caveat worth knowing before anyone builds on it:** the published savings are not smooth. The worst
residuals sit at `k = 31,399–31,403` where `s` jumps `209,164 → 360,232` in four orders, and a cluster at
`k = 32,755–32,758` where `s` is ~29× the model's prediction — artefacts of how the table was assembled, not
mathematics. The fit survives them; the reader should know they are there.

## The mechanism: the largest gap is the maximum of random spacings (28 Nov)

The multiplier search on the Ruzsa family behaves like random spacing, and the statistics say so exactly. Over
4096 candidates at `k = 1,000,002`: mean `Γ/p = 14.39601` against the harmonic number `H_k = 14.39273` (0.02%
above it), spread `1.26244` against the Gumbel scale `π/√6 = 1.28255`, Kolmogorov–Smirnov `0.01088`. So the
saving is `s ≈ c·k log k` **mechanically**: the gap is the maximum of `k` near-uniform spacings, its mean is
`H_k`, its fluctuations are Gumbel, and the best witness over 4096 candidates sits in the upper tail
(`Γ/(v/k) = 21.17` against `H_k = 14.39`, roughly `H_k + ln 4096`).

**The family constant differs and that is not a discrepancy.** The published envelope at `k = 40,000` has
`s/k = 39.8` against `log k = 10.6` (≈ `3.75 log k`); the Ruzsa family at `k = 10⁶` gives `s/k = 20.2` against
`log k = 13.8` (≈ `1.5 log k`). Both are `c·k log k` with different `c` — the log law is about the **exponent**,
not the constant, and no family examined has polynomial saving.

## The range extended, and what it does and does not say (28 Nov)

**Witnessed range.** A fresh exact Singer construction at `q = 65,521` gives a **65,522-mark** ruler with
`L = 4,291,420,410`, `s = 1,712,074` (checked: `k² = L + s` exactly), all 4,293,066,962 nonzero ordered modular
differences verified — but after a **200,000-sample** multiplier search, not an exhaustive one. Its `s/k = 26.1`,
against `39.8` for the published sets at `k = 40,000`: **it extends the witnessed range and does not advance the
envelope.** Both fitted laws predict 38–40 there, so the construction is below what the envelope would give.

**Published selected records through `k = 2,097,125`** (cube20 page 2, unwitnessed). On the 17 usable rows — three
excluded as internally inconsistent — the log law still wins: SSE `0.0754` against `0.1177`, `ΔAIC 7.56`,
leave-one-generating-`q`-out `0.0978` against `0.1718`. Weaker than the 3,532 margin on the full table, same
direction, at four times the largest `k` fitted before. **This is the strongest empirical support the log law has,
and it is evidence, not proof.**

## The structural bounds are too loose to decide (28 Nov)

For every **planar cyclic difference set** — hence every Singer affine cut — `Γ ≥ ⌊3(k−1)/2⌋ + 1` and
`Γ² − 1 ≤ 4qv²/k²`, so with `s = k − 1 + Γ`:

$$k + \lfloor 3q/2\rfloor \;\le\; s_k \;=\; O(k^{1.5}).$$

That range **cannot separate log growth from a fixed power** — it contains both. So the structural route does
not decide the law, and the empirical fit remains the only evidence. A separate exact computation built a
**1,000,002-mark** Ruzsa ruler from the CRT conditions (`Γ = 21,166,253`, `L = 999,983,833,753`,
`s = 20,166,251`, which I checked equals `k² − L` exactly, with a primitive-root legality proof) — and its
`s/k = 20.2` is markedly *worse* than the multiplier-searched Singer sets at `k = 40,000` (`39.8`), so the
Ruzsa family is the weaker one at scale, as it was at `p ≤ 499`.

## One construction-side route closed (28 Nov)

**Products do not amplify.** A nontrivial Cartesian product of modular Sidon sets repeats directed differences
as soon as a factor has two elements in a row — the differences `(d, 0)` recur — and the row/column count
inequalities `Σ r(r−1) ≤ b(b−1)`, `Σ c(c−1) ≤ a(a−1)` make that quantitative: a balanced product retains only
`O(t^{3/2})` of `t²` points. Exhaustive checks agree (`BC(2)×BC(3)` maximum `4`, `BC(3)×BC(4)` maximum `7`, both
at the bound). So **near-dense product-and-prune lifting is impossible**, and if the log law is wrong and the
truth is a power, the counterexample will not come from products of known constructions.

## What is missing for a proof, named (28 Nov)

The mechanism is not the difficulty; the **tail under dependence** is. An exact scan of all 938,886 Singer unit
images over the 70 prime powers `q ≤ 256` gives `E N = kr/v` and `Var N = q·r(v−r)/v²` (624 exact checks), and
those moments **cannot** produce the `k^{−c}` empty tail a proof would need. The off-diagonal multiplier
dependence blocks the second-moment extreme argument outright. So:

> the maximum-gap problem for these families is an extreme-tail problem for a **dependent** family of
> multipliers, and dependence is exactly what a second-moment calculation throws away.

That is the sharpest statement of what stands between the numerical law and a theorem, and it is the right
target for the next worker: a tail estimate for the maximum gap over the multiplier group, not another fit.

## The CRT/covering route closed, with its limitation proved (29 Nov)

If pairwise coprime `b_i` have product dividing `v`, aligning independent support gaps by CRT gives
`Γ*_v(D) ≥ 1 + Σ(Γ_i − 1)` with total empty length `≤ ∏b_i − 1 ≤ v − 1`. For Singer `v = k²−k+1` the
density-only application is at most `k`, so this cannot reach `k log k` without nonuniform projection input.
At `q = 29` (`v = 871 = 13·67`) the CRT bound is `15`, while the actual multiplier image has gap **141** with all
870 differences present.

**So the large gaps are not a CRT alignment phenomenon** — they are genuine fluctuation, consistent with the
Gumbel picture and inconsistent with any structure-decomposition explanation.

## The dependence, exact at pairwise order (29 Nov)

For Singer `D` with `q = p^m`: Frobenius gives `pD = D` and reflection gives `Γ(−u) = Γ(u)`, so `K = ⟨p,−1⟩`
has order `s = 6m` and the gap search collapses to `M/s` cosets. For any `K`-invariant `f`:

$$\sum_t C_f(t) = 0,\qquad C_f = \operatorname{Var}(f)\ \text{on } K,\qquad
\text{mean } C_f \text{ off } K = -\frac{s\,\operatorname{Var}(f)}{M-s},$$

so a random off-`K` pair is bad with probability `β² − sβ(1−β)/(M−s)` — **below** the independent value `β²`.
The pairwise correction therefore points in the **favourable** direction: no persistent positive dependence,
which is what the Gumbel picture needs and what a crude second-moment argument could not have told us.
63,312 images over 30 Singer sets, reduced to 10,519 `K`-cosets; nearby-unit correlations show no persistent
positive dependence either. **Fixed ratios and higher-order coset dependence remain open** — that is the next
rung of the tail estimate, and it is now the only one left standing between the structure and the law.

## Spectral and moment routes: no-gos, both quantitative (29 Nov)

Every nonzero Fourier coefficient of **every unit image** has squared magnitude exactly `q`. So all unit images
have identical spectra, identical global second-order statistics, and no power-spectrum method can separate
them. Quantitatively, a uniform Erdős–Turán argument gives `|N − kr/v| ≤ √q(2 + log r)`, hence only
`Γ = O(q^{3/2} log q)` — already weaker than the structural bound, and **vacuous at the scale `r = Θ(q log q)`**
that matters.

Stronger, and the sharpest statement of insufficiency here: there is an **exact zero-free moment-space
construction** — a set with the stated mean and variance containing not one empty interval of the required
length. So the moments **provably cannot** imply even a single empty interval. «Second moments are
insufficient» is now a theorem, not an observation.

**What is left as a lever: higher-order phase information, or explicit covering.** Together with the exact
pairwise dependence (favourable sign), the lane's position is precise — pairwise known, moments and spectra
provably insufficient, higher order the only lever.

## The first positive result: a dependence-free polynomial certificate (29 Nov)

**The trick.** For any polynomial `P` with `P(0) = 1` and `P(n) ≤ 0` on positive integers,
`Pr(N = 0) ≥ E[P(N)]` — a two-line proof, and it converts a polynomial inequality into a probability bound
**with no independence assumption at all**. This is the first technique in the project that walks around the
dependence obstacle instead of into it; it applies to the joint multiplier/window law directly.

**The numbers** (exact root-product certificates on all Singer units):

| `q` | `v` | `k` | `r` | certificate | conclusion |
|---|---|---|---|---|---|
| 25 | 651 | 26 | 100 | deg 5, `P₀ ≥ 4751/878850` | **some unit has `Γ ≥ 101`** |
| 31 | 993 | 32 | 124 | deg 7, `P₀ ≥ 10712/2457675` | **some unit has `Γ ≥ 125`** |

**The limit, measured:** this reaches `r = 3q` and `4q`, not `q log q`, and the exploratory higher-order LP
tests locate the obstruction at growing order. So the lane has a positive technique with a *measured ceiling*,
not a hope. **The question a proof would have to answer is whether the degree can be pushed to the order at
which the LP stops certifying.**

## The second positive technique: a priced dependence bound (29 Nov)

With `W_r` = number of circular gaps `≥ r` and `λ_r` its mean, **Stein size-biasing** gives

$$\Pr(\Gamma(uD)\ge r)\ \ge\ (1-e^{-\lambda_r})\,(1-B)_+,$$

where `B` is the **size-bias cost** of the family. So a dependent family still yields a tail bound, and the
dependence is *priced exactly*: `B*` is an integer-CDF/Wasserstein sum, and counterexamples show it can exceed 1
while `Var(W)/E W` stays small — so the cost is not a variance effect and the obvious moment ratio does not
control it.

**The measured domain** (all 32 Singer unit groups `q ≤ 81`, 375 thresholds, exact fractions): of 269
nonzero-mean rows, `B* < 1` in **259**, `= 1` in 10, `> 1` in none. So the method applies to ~96% of tested
rows and fails exactly where the cost saturates.

**The exact analytic target this gives:** prove `B* < 1 − δ` uniformly in `q` for the thresholds of interest.
That is the most concrete analytic task the lane has produced.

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
