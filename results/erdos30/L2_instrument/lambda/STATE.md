# (I), the one missing quantity: what is measured, what is proved, what is left

Written 29 Nov during swarm `smx1ia8oo` (8 members, kimi-k3.1-pro, on "(I) uniform in q").

## 1. The quantity, exactly

`W_r(u) = #{circular gaps of uD that are ≥ r}`, `λ_r = E_u W_r`, `Γ(uD) = max gap`. Then
`W_r > 0 ⟺ Γ ≥ r`, and the exact bridge is

$$\lambda_r \;=\; v\big(\Pr(N=0; r-1) - \Pr(N=0; r)\big),$$

`Pr(N=0;s)` being the fraction of `(u,a)` with an empty `s`-window of `uD`. Measured pointwise with the
`r-1` term computed rather than borrowed from the neighbouring block (`lambda_point.json`):

| `c` | `r = c q log q` | `λ_r` over `q = 131…256` |
|---|---|---|
| 0.5 | 2–3 `q` | **7.44 … 18.97**, rising |
| 1.0 | 5–6 `q` | **0.579 … 1.584**, rising at fixed `t` |

So the floor a proof must deliver is `λ_0 ≈ 0.58` at `c = 1` and about `7` at `c = 0.5`, on this range.

**Two errors of mine, both caught by the sanity check `λ_r ≤ k`** (there are only `k` gaps per image), and
both worth recording because they are the kind that look right: the first "λ" table was the **window** mean
`kr/v`, a different object; and the first pointwise run used the tabulated `Pr(N=0)` at `r = (t−1)q`
instead of computing it at `r = tq − 1`, inflating `λ` by a factor `q` (185 instead of 1.4).

## 2. The sharpest sufficient condition (m6, d8, accepted)

For integer-valued `W` with `λ = E W`, `V = Var W`, `F = E[W(W−1)] ≥ 0`, `V = λ + F − λ²` exactly. Then for
`0 < δ < 1`

$$V < (1-\delta)\lambda \iff F < \lambda(\lambda-\delta)
\;\Longrightarrow\; \lambda > \delta \ \text{ and }\ \Pr(W>0) > \delta.$$

The degenerate law `λ = V = 0` is excluded by the strict form, so **no separate existence hypothesis is
needed** — this replaces the pair (I) + (II) by one inequality. Bernoulli shows the constant is sharp.

**Measured margin.** At `r ≈ k log q` the table gives `Var/λ ≤ 0.89`, so `δ = 0.11`; at `c = 0.5`,
`Var/λ ≈ 0.24`, so `δ ≈ 0.76`. **But the margin cannot hold uniformly in `r`**: `Var/λ → 1` as `λ → 0`, and
three rows of the 1240-row table exceed 1 (`q = 167, r = 1549`: `1.0429`; `q = 223, r = 2182`: `1.0273`;
`q = 167, r = 1503`: `1.0246`), all at `λ ≈ 0.01` where `W` is essentially Bernoulli. The margin is a
statement about fixed `c`, not about all `r`.

## 3. What cannot work, now proved (m6, d8)

The gap vector `{1, 2, 4, 6, …, 2k−2}` sums to `1 + k(k−1) = v` exactly and has maximum `2k−2`, so an
ensemble carrying it satisfies the gap-sum identity, gap distinctness, the Lipschitz consequence
`0 ≤ λ_r − λ_{r+1} ≤ 1`, and the whole **one-image** telescoping chain `Σ_r λ_r = v` — yet has `λ_r = 0` for
every `r ≥ 2k−1`, which includes `r = c q log q` for every fixed `c > 0` and large `q`. Checked at
`k = 4, 10, 42, 132, 257` (`13, 91, 1723, 17293, 65793`, all exactly `v`).

**So no single-image argument can produce a logarithmic-scale tail.** Cross-image (multi-multiplier)
information is indispensable. That is a theorem now, not a suspicion.

## 4. What is left

One inequality, at `r = c q log q` for fixed `c ≤ 1`:

$$\operatorname{Var}(W_r) \;<\; (1-\delta)\,\mathbb E W_r \quad \text{uniformly in } q,$$

equivalently the ordered-pair deficit `E[W_r(W_r−1)] < λ_r(λ_r − δ)`. Everything else — existence, the
fraction, the uniform constant — follows from it. Measured `δ = 0.11` at `c = 1` and `0.76` at `c = 0.5`.

## 5. Two proved bounds, and the composition they make possible (m4, d3, accepted)

**A proved gap bound.** For every unit image `E = uD`, `|Ê(n)|² = q` for `n ≠ 0` (the perfect-difference
identity), so with the Fejér kernel `ψ = (1_B * 1_{−B})/h`, `B = {0,…,h−1}`, `h = ⌊T_q⌋+1`,
`T_q = √q·v/(k+√q)`:

$$S(a) = \sum_x ψ(x-a)1_E(x) \;\ge\; \frac{kh-\sqrt q\,(v-h)}{v} > 0,$$

because `ψ̂(n) ≥ 0` and `Σ_n ψ̂(n) = v`. Hence every window of `2h−1` consecutive residues meets `E`, so
**every gap of every unit image is at most**

$$R_q = 2\big\lfloor \tfrac{\sqrt q\,v}{k+\sqrt q}\big\rfloor + 1 < 2q^{3/2}+2 .$$

Verified numerically on 14 values of `q` (e.g. `3454 ≤ 7713` at `q = 256`), and the companion identity
`λ_3 = k − 2` holds exactly (no three-term progression, so `T_D({1,2}) = 0`).

**The telescoping inequality.** Since `λ` is non-increasing and `Σ_{s>r} λ_s = v P₀(r)`,

$$\lambda_r \;\ge\; \frac{v\,P_0(r)}{R_q - r}\qquad (r < R_q),$$

so `(I)` at `r = c q log q` for `c ≤ 1/2` follows from a vacancy bound `P₀(r) ≥ A_c q^{−c}`, giving
`λ_r > (A_c/3)\,q^{1/2−c}`.

**The composition.** That vacancy bound is *almost* what the moment ladder already supplies: the ladder's
certificate at degree `m` is an exact lower bound on this same `P₀`, and the measured efficiency
`value(m⁎)/P₀` over 108 decided cells is **median 0.352, max 0.679, and 0.31–0.41 in the window
`t = 4…8`** that contains the target thresholds for `q ≤ 10⁴`. So

> proving the ladder's certificate at degree `O(r/q)` is `≥ A q^{−c}` closes `(I)` for `c ≤ 1/2`
> with explicit constants,

and the remaining object is an explicit rational LP value rather than a gap distribution. The efficiency is
**not** uniformly bounded — `0.0001` at `t = 1`, `0.03` at `t = 10`, `0.003` at `t = 12`, i.e. it collapses
as `r` approaches the largest gap — so the composition lives in the window where the target actually sits,
and any statement of it must say so.

## 6. The best reduction: concentration of the empty-window count (m1, d4, accepted)

Let `Y = H_{r−1} = Σ_i (g_i − r + 1)_+ = Σ_{s≥r} W_s`, so `Y > 0 ⟺ Γ ≥ r`, and `A := E Y = v P₀(r−1)`.
Then

$$\operatorname{Var}(Y) \le C A^2 \;\Longrightarrow\; \Pr(\Gamma\ge r) \ge \frac{1}{1+C}
\ \text{ and }\ \lambda_r \ge \frac{1}{1+C},$$

the second by Markov (`F ≤ λ_r`). The strict form `Var(Y) < C'A²` forces `A > 0` by itself.

**Why this is the best of the three reductions:** `A > 0` is *free* — it is exactly what the moment ladder
certifies at any degree — so the only missing input is a relative-variance bound on the empty-window count.
The others need a positivity hypothesis (m6) or a vacancy bound (m4).

**And it is true where it matters, measured exactly** (`Y`'s moments are exact over the distinct images,
since `H_{r−1}(u)` is the number of empty `(r−1)`-windows of `uD`):

| `c` | `A` | `C = Var(Y)/A²` over `q = 25…256` |
|---|---|---|
| 0.5 | 85.7 → 3134 | **0.0154 → 0.0940** |
| 1.0 | 28.9 → 324 | **0.617 → 3.343** |

So `Pr(Γ ≥ r) ≥ 1/(1+C) ≥ 0.23` and `λ_r ≥ 0.23` uniformly on that range, with no separate positivity input.

**Caveat to keep.** A Poisson-like regime would give `Var ≈ A` and hence `C ≈ 1/A → 0`, which is stronger
than needed; the measured `C` of 1–3 at `c = 1` is consistent both with genuine concentration and with
near-independence, and the data cannot yet distinguish them. Also the converted form
`Σ_{a,b}(Q(a,b) − p(a)p(b)) ≤ C v² P₀²` must keep `p(a) = Pr_u(uD misses the window at a)` **dependent on
`a`**: it is invariant in `a` only after averaging over `u`, and treating it as constant replaces `C` by a
factor of the number of window classes.

## 7. The no-go hierarchy, and the one statement two members converged on

Three ensembles now exist, each satisfying more of the local structure than the last, each with `λ_r = 0` at
the target scale:

| source | satisfies | fails |
|---|---|---|
| m6 (d8) | gap sum, distinctness, `0 ≤ λ_r − λ_{r+1} ≤ 1`, telescoping `Σλ_r = v` | `λ_r = 0` for `r ≥ 2k−1` |
| m2 (d2) | **plus the random-subset second moment of the gap lengths exactly**, via a rational mixture `(7/15)·63 + (8/15)·57 = 299/5` at `t = 1` | `λ_r = 0` for `r ≥ 3k−5` |
| — | — | so **third-order or cross-image input is necessary** |

m2's two identities, which make that concrete: `E S2 = v(1 + 2Σ_{s≥1} p_s)` and
`Σ_r r λ_r = (v + E S2)/2`, with `S2 = Σ_i g_i² = Σ_r (2r−1)W_r`; and the distinct-gap floor
`S2 ≥ v²/k + k(k²−1)/12`. Verified for every `t = 1..60`, and the `t = 1` mixture checked by hand.

**And two members converged on one missing statement from opposite directions.** m4 (via the Fejér gap cap
and telescoping) and m5 (independently, via `λ_r ≥ v(p_r − p_{r+L})/L`) both reduce `(I)` at `c ≤ 1/2` to

$$p_{r} \ge A\,q^{-c}\quad (r = c q\log q,\ c \le 1/2),$$

giving `λ_r > (A/3) q^{1/2−c}` — a constant at `c = 1/2`, divergence below it. Neither proves it, and both
say so. m5 adds a genuine obstruction to one shortcut: at `q = 4` the pair-pattern sum exceeds the
independent model by `19/6`, so no termwise Bonferroni or negative-association comparison can supply the
vacancy bound — the cancellation is between patterns.

**The honest one-line state of (I):** `c ≤ 1/2` follows from a vacancy bound that is itself unproved, and
`c ≤ 1` follows from a concentration bound whose constant is measured at `≤ 3.4`; neither is a theorem.

## 8. The composition executed: the first unconditional numerical bound, and where the loss is

m7 (d7) plugged the ladder's archived certificate `V ≤ p_r` into the telescoping inequality and evaluated it
exactly, at a third independent derivation of the Fejér cap:

$$\lambda_r \;\ge\; \frac{v\,V}{R_q-r}\qquad (V \le p_r,\ p_{R_q}=0).$$

| `(q,r)` | `R = Γ_max` | `V ≤ p_r` | proved `λ_r ≥` | true `λ_r` | ratio |
|---|---:|---|---:|---:|---:|
| `(64,559)` | 568 | `179365/6554773368` | `179365/14177592 = 0.012651` | `1/72 = 0.013889` | **0.911** |
| `(128,1152)` | 1438 | `3860935891/324582124636224` | `3860935891/5621660972928 = 0.000687` | `1/21` | 0.014 |

I reproduced the first row completely (`Γ_max = 568`, `p_558 = 5/149796`, `p_559 = 1/33288`,
`λ_559 = 1/72` exactly) and confirmed the bound sits just below the truth.

**WITHDRAWN (corrected in §15).** I first wrote here that the certificate contributes `V/p_r = 0.596` against
`0.911` for the telescoping, and concluded the ladder was the lossy step. **Both numbers were wrong**: at
`(64,559)` the certificate is `V/p_559 = 0.9109` and the telescoping is *exact* (`v p_559/(R−r) = 1/72 =
λ_559`). See §15 for the correct statement, which is about the degree, not about the certificate.

**Scoping, which must travel with the numbers.** The amplification is strong at `r = 559` only because
`R − r = 9`. At the target threshold `r = c q log q` the factor is `v/(R−r) ~ q^{1/2}`, i.e. exactly
m4's Theorem A, so this gives no unconditional `(I)` at the target. And the `O(q^{3/2})` cutoff cannot
amplify a `q^{−c}` vacancy for `c > 1/2`; the standing target there is the local-decay alternative
`p_{r+L} ≤ (1−θ)p_r` with `L ≤ Bq`, which gives `λ ≥ (Aθ/B)q^{1−c}` and is strictly weaker than a
`Γ_max = O(q log q)` estimate.

## 9. Where the higher moments live, and a representation trap (m3, d6, accepted)

For prime `v`, the falling moments reduce to **unit-restricted multi-ratio intersections**: for a position
tuple `x` with a unit anchor, `#{u : all x_i ∈ uD}` is an intersection of the sets `x_i/D`. Pairwise returns
are exactly `j = 2` — the same return count the structure lane computes — so **the whole content of `F_j` for
`j ≥ 3` is new information that pairwise data cannot supply**, which is the tensor-level form of m2's
second-order no-go.

**Witness (verified by me).** On `D = [0,1,3,8,12,18] ⊂ Z_31` the position triples `(1,6,17)` and `(1,3,8)`
both have unit pair counts `(1,2,2)` but triple counts `0` and `1`. So the triple intersection is not a
function of the pairwise returns.

**The trap, which changes the statement.** These counts are **not translation-invariant**, while the moments
`F_j` and the gaps are. On the *certified* Singer representation at the same `v = 31`,
`D = [1,5,17,22,23,25]`, I enumerated all 4495 position triples and found **zero** classes with differing
triple returns — the triple *is* determined by the pairwise returns there. So the correct claim is

> no formula depending only on the pairwise returns computes `F_3` **uniformly in the representation of `D`**,

not "no termwise pairwise-return formula exists", which is false at `v = 31` in the certified representation.
Any multi-ratio argument must name its `D` and carry an explicit translation; that is exactly the kind of
silent assumption that would break a written proof.

## 10. The efficiency is the crux, and the model makes it non-circular

The telescoping diagnostic said the certificate is the lossy step (`V/p_r = 0.596` against `0.911` for the
summation). Measuring the efficiency `eff(m) = value(m)/p_r` against `m` explains it and, more importantly,
shows how to use it without circularity.

**The efficiency jumps to ≈1 after two extra degrees.** For every cell with `t = 4` (`q = 16…81`):

| `eff(m*)` | `eff(m*+1)` | `eff(m*+2)` | `eff(m*+3)` |
|---|---|---|---|
| 0.29–0.69 | 0.33–0.76 | **0.86–1.00** | 0.87–0.97 |

so `m(eff ≥ 0.9) = m*+2 = 2t+1` and the saturation degree is `m_c = m*+2…+6`. **Two degrees above the
crossing, the ladder knows essentially the whole vacancy probability.**

**But `value ≤ p_r` always, so "eff is large" cannot by itself bound `p_r`.** The non-circular version
compares against the **model**, whose moments are explicit: for a uniform `k`-subset, `F_j = (k)_j(r)_j/(v)_j`
and `p_model = C(v−r,k)/C(v,k)`. Both LP values are then computable exactly with no image enumeration.

| quantity | measured, `t = 4…8`, `q = 49…256` |
|---|---|
| `eff_model(2t−1)` | 0.18–0.24 |
| **`eff_model(2t+1)`** | **0.699 – 0.816** |
| **`value_Singer(2t+1)/value_model(2t+1)`** | **0.12 – 4.31** over 171 cells (minima at small `q`, no decay in `q`) |
| `p_model / q^{−c}` | 0.79 – 0.92 |

**So the chain is**

$$\underbrace{p_r \ge \text{value}_\text{Singer}(2t+1)}_{\text{ladder}}
\;\ge\; c_2\,\underbrace{\text{value}_\text{model}(2t+1)}_{\text{explicit}}
\;\ge\; c_2\,c_1\,p_\text{model}(r)
\;\ge\; c_2 c_1 c_3\, q^{-c},$$

with `c₁ = 0.69`, `c₂ = 0.12`, `c₃ = 0.79` measured; and then m4's Fejér route gives

$$\lambda_r \;>\; \tfrac13 c_1c_2c_3\, q^{1/2-c},
\qquad\text{i.e. } (I)\ \text{at}\ c\le\tfrac12\ \text{with a constant } \lambda_0 = \tfrac13 c_1c_2c_3.$$

**CONSTANTS CORRECTED (m6, d5, accepted).** I first published `c₂ = 0.12`, `c₁ = 0.69`, `λ_0 = 0.019`. Both
constants were measured in the wrong regime. My cells had `t = 4…8` at `q ≤ 256`, and at small `q` with large
`t` that puts `r` next to the *largest* gap (`r/Γ` up to `0.96`), whereas the prize's window `r = c q log q`
sits at `r/Γ ≈ c/2`. Recomputed at fixed `c` with `m = 2t+1`, `t = round(c log q)`:

| `c` | `value_Singer/value_model` | `r/Γ_max` |
|---|---|---|
| 0.5 | **0.8626 – 1.1112** | 0.18 – 0.31 |
| 0.75 | **0.8824 – 1.2344** | 0.28 – 0.44 |
| 1.0 | **0.9673 – 1.5776** | 0.40 – 0.67 |

So in the regime that matters `c₂ ≥ 0.86`, and the `0.12` came from the `r/Γ ≥ 0.9` corner. And `c₁` is not
`0.699` but about `0.6`: `eff_model(2t+1)` falls from `0.788` to `0.684` as `t` runs 4 to 10 at `q = 256`,
with the Poisson limit reaching `0.608` at `t = 16`. **The corrected chain constant is `λ_0 ≈ 0.14`, not
`0.019`** — seven times better, and the burden has moved: the model side now carries it (`0.6` and *falling*,
so a uniform version needs the rate of decrease), while the Singer-to-model comparison is essentially free
(`0.86` and up).

**What is and is not proved.** Nothing in the chain is proved yet, but both unproved links are now
statements about **explicit rational LP values** whose moments are closed-form — no gap distribution, no
cross-image structure:

1. `eff_model(2t+1) ≥ 0.69` for the hypergeometric moment sequence;
2. `value_Singer(2t+1) ≥ 0.12 · value_model(2t+1)`, a comparison of two LP values at the same degree.

Either one is a finite, checkable analytic problem about the sequence `F_j = (k)_j(r)_j/(v)_j`. The second
is the harder and the one that carries the difference-set content.

## 11. The concentration route: the variance is local, and the far lags cancel

The object is `Var(H_{r−1})`. Exact lag decomposition (verified against a direct `O(v²)` sum at `q=16`):
with `B(d) = Σ_u Σ_a I_u(a)I_u(a+d)` and `p̄ = Pr(N=0;r)`,

$$\operatorname{Var}(H) \;=\; v\sum_{d} C(d),\qquad C(d) = \frac{B(d)}{n v} - \bar p^{\,2},$$

and splitting at the overlap threshold `min(d, v−d) < r`:

| `(q,t)` | `Var(H)` | `Σ_{|d|<r} C(d)` | `Σ_{|d|≥r} C(d)` |
|---|---:|---:|---:|
| 64, 4 | 5514 | **+1.9** | **−0.6** |
| 64, 6 | 1074 | +0.3 | −0.0 |
| 128, 4 | 63837 | **+5.4** | **−1.5** |
| 256, 4 | 480752 | **+8.4** | **−1.1** |

(values in units of `Var/v`; the two columns sum to `Var(H)/v` exactly)

**Two things follow, and the second is the useful one.**

1. **The variance is entirely local.** Lags with `|d| ≥ r` — windows far enough apart to be disjoint —
   contribute a *negative* covariance. So any "disjoint windows are nearly independent" approximation
   underestimates the variance, and it addresses the wrong regime.
2. **`Var(H) ≤ Σ_{|d|<r} C(d)`, because the far part cancels.** So it suffices to bound the **overlap
   covariance**: the covariance of two void windows whose starts are within `r` of each other. That is a
   *local* object — both windows lie in a span of `2r`, so the event is determined by the configuration of
   `D` inside `2r` consecutive positions, not by the whole circle.

**CORRECTED (m4, d2, accepted) — the attribution was wrong.** For `0 < e < L` the two `L`-windows at `a` and
`a+e` overlap and their **union is exactly the `(L+e)`-window**, so `{a : both void} = {a : the (L+e)-window
is void}` as sets. Verified exactly at `(q,L) = (25,50)` for `e = 1,2,5,20,49` (78.7667, 75.5333, 66.5333,
34.5667, 7.7000 on both sides). Hence

$$\sum_a I_L(a)I_L(a+e) = H_{L+e}(u)\ \text{exactly},$$

so the **overlap band is purely single-window marginal and contains no four-point information**. All
four-point input is confined to `|d| ≥ L` — which is exactly the band whose contribution is *negative*
(measured: `D < 0` in **484 of 485** cells, 171/171 at `q ≥ 25`, sole exception `(167,1336)` at `+0.587`,
negative out of sample at `q = 257` too). So the local band is *free*, not the hard part; the hard part is the
far band, and it happens to help.

The exact bookkeeping is `C = (1+2B)/A − P + D` with `B = Σ_{e<L} p_{L+e}/p_L`, `P ≥ 2(L−1)/v`, `D` the
disjoint part (residual `7×10⁻¹⁶` over 171 cells). Measured `max (1+2B)/A = 3.774380` at `(256,1536)`, so

$$\operatorname{Var}(H) \le 3.78\,A^2 \ \text{ given } D \le 0,$$

and the measured total `3.3434` differs from it by exactly `D = −0.171 A²`. Either way `Pr ≥ 1/(1+C) ≥ 0.209`.
**Unproved: `D ≤ 0`, `B ≤ C'q`, `A ≥ c q`** — and the constant is not the difficulty, uniformity is.

*Original (superseded) statement of the target:*

$$\sum_{|d| < r} C(d) \;\le\; \frac{C}{v}\,A^2 \quad\text{with } A = v\,p_{r-1},$$

i.e. a bound on the local two-window covariance. The negative, non-local part comes for free and needs no
argument — which is also why the termwise negative-dependence counterexample at `q = 4` (ratio `19/6`) does
not block this route: the failure was termwise, while what is used here is a signed *sum* over far lags.

## 12. A correction to the surface, and a theorem about saturation (m7, d7, accepted)

**The LP I was solving is not the sharp one.** `N ≤ maxN`, so the constraints `P(n) ≤ 0` for
`n > maxN` are vacuous *for the objective* but not for the feasible set — dropping them can only raise the
value. Verified exactly at `(q,t) = (25,5)`, degree 8: with `n = 1..k` the value is `−5686/3427515`
(what my surface reports), with `n = 1..maxN = 11` it is `+1919/5524200 > 0`. So **`m*(25,5) = 8`, not 9**.
Across nine cells checked, truncation leaves `m*` unchanged in seven and drops it by one at `(25,5) → 8`
and `(49,7) → 14`.

> **Therefore the published `m* = 2t − 1` for `t ≤ 5`, 180 of 180, is an upper bound attached to the
> `n ≤ k` LP, and the sharp surface is strictly smaller in roughly a fifth of cells.** The sharp table has
> to be recomputed before that sentence is used again.

**And a theorem about saturation.** Two proved facts: (a) if a window of length `L` holds `j` points then
all `C(j,2)` pairwise circular distances are distinct integers in `1..L−1`, so `j ≤ √(2L)` and hence
`maxN ≤ √(2r)`; (b) the polynomial

$$P(x) = \prod_{j=1}^{M'}\Big(1-\frac{x}{j}\Big),\qquad M' = \text{the odd number } \max N \text{ or } \max N + 1,$$

has `P(0) = 1`, vanishes at every `n = 1..M'`, and for `n > M'` every factor is negative so
`P(n)` has sign `(−1)^{M'} = −1`. Hence `P` is feasible, `E[P(N)] = p_r` **exactly**, and

$$m_c \;\le\; \sqrt{2r}+2 \qquad\text{for every } (v,k,1)\text{ difference set, every image, every } r.$$

That replaces the earlier `m_c ≤ 1 + max{N_a}` observation with a theorem, and it explains the measured
efficiency: `eff = 1` at `m_c`, so the ladder's efficiency is exactly 1 from degree `√(2r)+2` on.
Measured: `maxN ≤ 4.25t` and `m_c ≤ 5t` over 350 cells, with `m_c = maxN + [maxN even]` matching the
surface's saturation column in 38 of 38 cases.

**The limit, stated by the author and correct:** `eff = 1` at saturation does **not** bound `p_r` below,
because saturation is an identity *at* `p_r`, not an estimate of it. The remaining input on this route is
`(LD)`: `max_I #(uD ∩ I_{tq}) ≤ Ct`, which would give `m_c = O(t)` uniformly — the degree-cheap half, not
`(I)`.

## 13. A certificate for `λ_r` that wastes almost nothing (m1, d3, accepted)

**The identity.** With `A = 1{a ∈ uD}` and `B = #(uD ∩ [a−r+1, a−1])` — a mark and the occupancy of the
`r−1` slots before it —

$$\Pr(A=1,\,B=0) \;=\; \frac{\lambda_r}{v}$$

exactly, because `{A=1, B=0}` says `a` is a mark whose preceding gap is at least `r`, and there is exactly
one such mark per gap of length `≥ r`. Verified independently at three cells
(`53/9765`, `41/19530`, `55/154413`).

**The certificate.** For polynomials `P0, R` of degree `≤ m` with `P0(B) ≤ 0` on `B = 0..k`,
`P0(B)+R(B) ≤ 0` on `B = 1..k`, and `P0(0)+R(0) = 1`,

$$\lambda_r \;\ge\; v\big(\mathbb E[P_0(B)] + \mathbb E[A\,R(B)]\big),$$

by the pointwise chain `1{A=1,B=0} ≥ P0(B) + A·R(B)` (three cases: `A=0` uses `P0 ≤ 0`; `A=1,B=0` is an
equality; `A=1,B≥1` uses the second constraint). Both expectations are functionals of the joint moments
`E[(B)_j]` and `E[A(B)_j]` — **local** objects, involving one mark and the `r−1` slots before it, not the
whole gap law.

**It is nearly tight.** Reproduced to the digit by my own joint-moment code and LP:

| cell | true `λ_r` | certified at degree `t+3` | efficiency |
|---|---:|---:|---:|
| (25,2) | `53/15 = 3.533` | `3.4667` | **98.1%** |
| (25,3) | `41/30 = 1.367` | `0.791` | 57.9% |
| (49,4) | `55/63 = 0.873` | `0.469` | 53.7% |

against roughly **14%** for the best ladder-plus-telescoping bound at the same cell. So the certificate is
no longer where the loss is: `λ_r ≥ λ_0` reduces to estimating the two joint-moment families, with a
certificate that wastes at most a factor 2 on these cells (and 2% at the best one).

**Two corrections recorded.** `λ_r = v·Pr(N_r = 1)` is **false** (the slot weight is not uniform), and the
following-slot version is false because the `a`-average is not reflection-invariant.

**And the ceiling of the Fejér route, now explicit.** Even with a *perfect* ladder the composition gives only
`v p_r/(R_q−r) ~ q^{1/2}p_r/2 ~ q^{1/2−c}/2`, which tends to `0` for every `c > 1/2`, equals `1/2` at
`c = 1/2` and diverges below it. (At `(64,4)` it would need `eff ≥ 1.10`, which is impossible.) So **target A
is confined to `c ≤ 1/2` by the route itself, not by the certificate.** The joint certificate is the way past
that confinement, because it bounds `λ_r` directly rather than through `p_r`.

## 14. The fast instrument, and the constants the vacancy bound actually has (m3, d6, accepted)

**An instrument worth having.** Hash the gap histogram `T[s] = #{gaps of size s}` over the
`M = φ(v)/(3m)` distinct images. Then for **every** `r` at once,

$$\lambda_r = \frac{1}{M}\sum_{s\ge r}T[s],\qquad
p_r = \frac{1}{vM}\sum_s (s-r)_+\,T[s],$$

exactly, in one pass — 21 s for all 70 prime powers to 256. This replaces the moment pipeline whenever
`p_r` or `λ_r` is wanted at many thresholds. Spot-checked against my own values at `q = 64`:
`p_558 = 5/149796`, `p_559 = 1/33288`, `λ_559 = 1/72`, `Γ_max = 568`, all exact.

**A crisp two-moment fact.** `Σ_a N_a² = kr + r(r−1)` is immediate, and with `k(k−1) = v−1` it gives
`F_2 = r(r−1)/v = (k)_2(r)_2/(v)_2` — the window count has **exactly the hypergeometric model's first two
falling moments**. So no second-order argument can prove the vacancy bound. That is the same boundary m2
reached from the other side with an explicit mixture matching `S_2`; two independent proofs.

**The constants, measured** (`q = 16…256`, `r = round(c q ln q)`):

| quantity | `c = 0.5` | `c = 1` |
|---|---|---|
| `p_r·q^c` | **0.894 – 0.992** | 0.688 – 1.183 |
| `λ_r` | 4.67 – 15.94 | 0.764 – 1.233 |

so the vacancy bound `p_r ≥ A q^{−c}` is true with **`A = 0.894` at `c = 0.5`**. With the exact `p_r` and
`R_q < 2q^{3/2}+2` the telescoping then gives `λ_r ≥ 0.563` at `c = 0.5` but only `0.037` at `c = 1`: **for
`c > 1/2` the whole loss is the Fejér cap, not the vacancy.** m1 reached the same verdict independently
from the joint certificate. Also: `max{r : λ_r ≥ 1} = q ln q` to within 6% for every `q ≥ 11`, and
`p_r/p_model ∈ [0.87, 1.36]`.

**The strongest finite statement in the project so far — with its constant corrected (see §21).** The
**minimum over distinct images** of `Γ(uD)` is at least `0.626 q ln q` on the computed range, and no
larger constant is available: `0.635` is **false**. Verified first on nine values of `q` (`44 ≥ 28.2` at
`q=16`, `185 ≥ 169.0` at `q=64`, `990 ≥ 901.4` at `q=256`), then refuted: the full sweep over `q ≤ 256`
gives `0.6347` at `q = 163` (already below `0.635`), and whole images above `q = 256` give `0.6315` at
`q = 431` and `0.6262` at `q = 433`, global minimum `0.6261818` over 188 prime powers `q ≤ 2003` and
15.6 M images. Since *every* image has a gap that large, `W_r(u) ≥ 1` for every `u` and hence `λ_r ≥ 1`
**with no averaging and no Fejér cap**, at `c ≤ 0.626`. It is a finite verification, not a theorem — and
it is a verification of a *decreasing* ratio, so even `0.626` is a statement about a range, not a limit.

*(Wording to keep straight: the implication needs EVERY image. For a single image `W_r > 0` gives only
`λ_r ≥ 1/φ(v)`, which tends to 0.)*

*(Wording to keep straight: the implication needs EVERY image. For a single image `W_r > 0` gives only
`λ_r ≥ 1/φ(v)`, which tends to 0.)*

## 15. Correction: the loss is the degree, not the certificate (m2, d1, accepted)

**My §8 diagnostic was wrong.** At `(64,559)` the degree-17 certificate is `V/p_559 = 0.9109` — not `0.596`
— and `v p_559/(R_q−r) = 1/72 = λ_559` **exactly**, so the telescoping loses nothing at that cell. Both
factors are near-perfect there and the composition is essentially exact.

**The correct statement is degree-dependent.** `eff(m*)` has median **0.389** over 349 exact cells
(`t = 4..12`, `q ≤ 256`, none undetermined), and `value(2t+3) ≥ 0.9555 p_r` — so the ladder loses 60% only
if you insist on the minimal degree, and 4% two to three degrees higher. Bounded cost: `m(eff ≥ 1/2) − m* ∈
{0:73, 1:41, 2:234}`, **bounded at 2 and flat in `t` and `q`**; `m(3/4) − m* ≤ 4`, `m(9/10) − m* ≤ 6`.

**The mechanism, exact.** `slack(m) = p_0 − value(m) = Σ_{n≥1} p_n|P_m(n)|` — the loss is exactly the mass
sitting where the optimal polynomial's zeros are *not*. At `(256,2048)` degree 13 the polynomial is `−4.487`
at `n = 24` where `p_24 = 3×10⁻⁸`, i.e. it spends its negativity where there is no mass; at degree 15 the
efficiency moves `0.088 → 0.683` once it relocates.

**A sharper theorem.** `m_c = N_max + [N_max even]` **exactly** (not merely `≤ √(2r)+2`), verified on 22
cells and consistent with 37/37 and 38/38 saturation matches.

**Three cells my surface was missing**, all confirmed from scratch: `(11,4) = 8`, `(13,4) = 9`,
`(32,5) = 8` — deviations `+1, +2, −1` against `2t−1`, in `q` values (11, 13) that had no row at all.

**And the sentence that replaces my wrong one:** *the ladder already carries ≥ 95% of the true empty-window
probability by degree `2t+3`, so what is missing is a tail bound, not a better certificate.*

## 16. The right benchmark, and the first data past `q = 256` (m8, d4, accepted)

**The benchmark.** Since `k(k−1) = v−1` forces `F_1` and `F_2` to match the uniform `k`-subset exactly,

$$p_\text{hyp} = \binom{v-r}{k}\Big/\binom{v}{k}$$

is the **exact** vacancy probability of the random model — not the exponential approximation I had been
using. It is the canonical reference and the only meaningful constant in the problem.

**Measured over all 70 sets** (`r = round(c q ln q)`), `p_r/p_hyp`:

| `c` | min | median | max |
|---|---|---|---|
| 0.5 | 0.9756 | 1.0038 | 1.0471 |
| 0.75 | 0.9304 | 0.9968 | 1.1216 |
| 1.0 | 0.8578 | 0.9783 | 1.4475 |

So the Singer vacancy is within a factor 1.45 of the random one everywhere and within 5% typically, and
`p_r ≥ 0.799 q^{−c}` overall (`≥ 0.955 q^{−c}` for `q ≥ 100`), `λ_r ≥ 0.764` everywhere. **A2's residual
content is a constant against an explicit benchmark, not an exponent** — that framing is the right one.

**Out of sample, and this is the first evidence not drawn from the 70-set file.** Three new Singer sets
(`q = 257, 263, 269`) built and certified here. I rebuilt `q = 263` myself, certified all **69432**
nonzero differences distinct, enumerated the 54432 distinct images, and reproduced `p_r =
2165617/629896176 = 0.003438` against `p_hyp = 0.003550` — **ratio 0.9683**, the reported value to the
digit. No degradation past `q = 256`.

**Two corrections taken.** `(LD)` needs `C = 5`, not 4.25: `maxN/t` reaches `4.31` at `(263, 4.18)`, which
only shows up out of sample. And the `m_c` question is the truncation subtlety for the third time:
`m_c = |supp| − 1` in the **support-restricted** LP, `m_c = maxN + [maxN even]` in the **unrestricted**
one — I verified at `(25,5)` (`maxN = 11`, `|supp| = 12`, parity inactive) that both give 11, with
`value(10) = 61661/26658450 ≠ p_r` and `value(11) = 13/3906 = p_r`. Both formulas are right; the
convention must be stated.

## 17. The remaining link, named (m6, d5, accepted)

The cross-review harness replayed the whole ledger from scratch (70/70 sets, `p_558`, `p_559`,
`λ_559 = 1/72`, eight `m*` values against the archive's exact rationals, `C = Var(H)/A² ∈ [0.617, 3.343]`,
`eff_model(2t+1) ∈ [0.6993, 0.8163]`, and d6's and d7's numbers digit for digit). With the two constant
corrections in §10, the composition now has one hard link left:

> **`eff_model(2t+1) ≥ 0.6` for the hypergeometric moment sequence**, uniformly, with the rate at which it
> decreases in `t` made explicit.

That statement contains **no difference-set content at all** — it is about `F_j = (k)_j(r)_j/(v)_j` and an
explicit rational LP. The Singer-to-model comparison is `≥ 0.86` and rising, so it is not where the
difficulty is. That asymmetry is the clearest division of labour this lane has produced.

## 18. Link 1 resolved: the constant is not 0.6, it is 1 — at degree `3t`

**The question as posed has a negative answer.** `eff_model(2t+1)` does *not* stay above `0.6`. In the
Poisson limit (fixed `t`, `q → ∞`, where `F_j → t^j` and `p_hyp → e^{−t}`) I computed the LP exactly for
`t = 2…20`:

| `t` | 2 | 3 | 4 | 5 | 6 | 8 | 10 | 12 | 14 | 15 | 16 | 18 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `eff` | .821 | .803 | .771 | .751 | .732 | .671 | .665 | .648 | .617 | .608 | .608 | .595 | **.569** |

It crosses `0.6` near `t = 17` and keeps falling (≈ `0.821 − 0.109 log t` over this range). My earlier
`c₁ = 0.6` was therefore a value at `t ≈ 10…16`, not a uniform constant.

**EXTENDED TO `t = 100`, AND THE TARGET IS REFUTED (m2, d6, accepted).** With exact lattice-kernel
polynomials plus exact representing measures — which certify the global LP optimum without running a simplex
— the sweep runs over every `t = 1…100` with no undetermined cells:

| `t` | 20 | 38 | 39 | 100 |
|---|---|---|---|---|
| `eff(2t+1)` | .5686 | **.49951** | **.49876** | **.42060** |

So `eff(2t+1) ≥ 0.6` is **false** for every large `q` at `t ≥ 38`, and no uniform constant above `0.43`
survives to `t = 100`. The sequence is **not monotone**: I verified a rebound at `9 → 10` myself
(`eff(9) = 0.663142 < eff(10) = 0.664768`), so no monotonicity proof is available either. And the transfer
is proved: `eff_hyp(q,t) = eff_Poisson(t) + O_t(1/q)` with strict dual certificates, so the refutations hold
for all large `q` **at fixed `t`** — with the constant allowed to depend on `t`, so nothing is claimed about
the double limit `t = c log q`, which is the prize's regime.

**None of this is a statement about the model, only about stopping at `2t+1`** — at degree `3t` the
efficiency is `1.000`. The open question at `2t+1` is whether it decays to zero or to a positive floor below
`0.43`.

**And the `t = 100` value is certified twice, independently, and rational.** A second worker rebuilt the whole
certificate from scratch — 201 factorial equations, 201 strictly positive dual weights, exact mass/value
duality, analytic feasibility at every positive integer, and a rational exponential-tail argument — giving
`eff_Poisson(201) < 43/100` in exact arithmetic, with the same value `.4205980109277173`. The fixed-`t`
transfer was proved a second time by a different method (perturbing the strict dual masses), and
`eff(39) < eff(40)` was confirmed, so both non-monotonicity points (`9→10` and `39→40`) now have two
independent confirmations each. I verified the values up to `t = 20` myself; the `t = 100` value is accepted
on two independent exact implementations plus a third replay of the intermediate range.

**The four questions left on link 1, in order:** does `eff(2t+1)` tend to zero or to a positive floor below
`0.43`; does degree `3t` keep its efficiency as `t` grows; and — the only one the prize touches — the double
limit `t = c log q`, which neither result addresses.

**But one extra `t` of degree removes the link entirely.** At degree `3t`:

| `t` | `eff_poisson(3t)` |
|---|---|
| 6 | **0.9989** |
| 10 | **0.9999** |
| 14 | **1.0000** |

and on the real sets, at the same degree, `eff_Singer(3t) ∈ [0.958, 1.000]` and
`value_Singer(3t)/value_model(3t) ∈ [0.830, 1.411]` over ten cells (`q = 25…256`, `t = 4…8`).

**Why `3t`, structurally.** `m_c = maxN + [maxN even]` (the accepted saturation theorem, §15) and `maxN` is
about `2t…3t` in these cells — so degree `3t` is *at or past saturation*, where both ladders equal `p_r`
exactly. The efficiency question was an artefact of stopping at `m*`.

**So the chain is now**

$$p_r \;\ge\; \text{value}_S(3t) \;\ge\; 0.83\,\text{value}_M(3t) \;\ge\; 0.83\,p_\text{hyp}
\;\ge\; 0.83 \times 0.79\, q^{-c},$$

with **no `c₁` at all** (it is 1), and the Fejér route gives

$$\lambda_r > \tfrac13 (0.83)(0.79)\, q^{1/2-c} = 0.22\, q^{1/2-c},
\qquad \text{i.e. } (I)\ \text{at}\ c\le\tfrac12\ \text{with}\ \lambda_0 \approx 0.22.$$

The remaining unproved statement is now `value_Singer(3t) ≥ c₂ value_model(3t)` with `c₂ ≈ 0.83`, plus the
model side's saturation `eff_model(3t) ≥ 0.999` — both about explicit rational LP values, and neither with a
decaying constant.

*(Negative results worth keeping from this: `eff_poisson(2t+1)` crosses 0.6 at `t ≈ 17`; the product
polynomial `Π_{j≤m}(1−x/j)` is a **bad** choice at `m = 2t+1` because `|P(m+1)| = 1` exactly, so it only
works once `m ≥ maxN`. I made that error once and it produced a spurious "eff ≈ 1" that the exact
computation refuted.)*

## 19. Link 2: `D ≤ 0` is false as stated; it survives only in the prize window

Four reports this round (d7, d2, d9, d5), all on the far band, all mutually cross-replayed. The headline is a
**refutation of the unconditional sign**.

**`D > 0` on a contiguous range of `r` at `q = 167`.** Over `r = 1282…1636`, `D > 0` throughout, with
maximum

$$D(167, 1525) = \frac{410222401}{95496200} = 4.295693451676612,$$

and `D < 0` again from `r = 1637`. So every unrestricted bound `D ≤ c` with `c < 4.29569` is false — including
`c = 0` and `c = 0.5`. **My "`D < 0` in 484 of 485 cells" was an artefact of sweeping at `r = tq`**, which
samples only the *edge* of this interval; the exceptions are a contiguous range in `r`, not isolated cells.
Those cells sit at `r/(q log q) ∈ [1.50, 1.92]`, i.e. **beyond the prize window** `c ≤ 1`, so the
prize-window statement is untouched and remains open.

**Three structural results, one mechanism.**

1. **Exact gap decomposition** (d7, d2). For a vacancy arc of excess `h = (g−L)_+`: same-arc ordered far pairs
   number `(h−L)(h−L+1)`, all distinct-arc pairs are far, and the total is `H² − Σh²`. Hence
   `D = [E S + E(H² − S₂) − F_cross]/A²` — an identity, not an estimate.
2. **Cross-image domination** (d2). With `E, E'` independent images, `A²D = E[J(E,E)] − E[J(E,E')]`, so
   `D ≤ 0` says *a typical image has at most as many far void pairs as an independent pair of images* — a
   diagonal-versus-product statement, which is where a genuine association argument could start.
3. **The multi-arc reduction** (d9). `farQ = T + X` with `T = 2v Σ_{s≥2L} p_s` purely first order and
   `X = E[H² − Σ h_i²]`, which **vanishes unless some image has more than one vacancy arc**. Then
   `D ≤ c ⟺ X ≤ Π_far − T + c A²`. So the four-point content lives on multi-arc images — a much smaller class
   than all images — and the `q = 167` positivity is exactly `X > 0` there, driven by two images with arcs
   1744 and 1644 (closed form `farQ = (1745−r)(1645−r)/2338` for `r = 1336…1644`).

**And a no-go on the aggregated route** (d5). Every reweighted ensemble of unit images with independent
translations is pairwise balanced with the uniform `k`-subset's one- and two-point probabilities, so `A`, `B`
and the whole local band are identical across such reweightings. A three-mass rational reweighting matches
`A` and `EZ` (hence `A` and `B`) but has `F = 0`, giving `D_tr = −25388/28057` against the original
`+0.579574477849`. **Pairwise balance plus `(A,B)` cannot determine the sign**; what is needed is input
specific to the uniform measure on units, or higher-order large-gap co-occurrence.

**Convention, which cost two attempts:** void windows have length `r−1` and the far band is
`distance ≥ r−1`. With that, my own implementation reproduces `−589/1369` at `(7,14)` and
`−648615/1499912` at `(25,75)` exactly.

### The parity collapse, and the constant 0.5 falling at `t = 13/2` (m5, d4, accepted)

**A parity theorem for unbounded support.** On the unbounded integers (the Poisson model's support) an
even-degree LP equals the odd-degree problem one below it at the same mean: `value(m even) = value(m−1)`,
proved by an escaping-node cap compactness argument. The heuristic is clear — for unbounded support a
negative leading coefficient is already feasible at large `n`, and a negative `c_m` only subtracts from the
objective, so the optimum sets it to zero — and the work is in showing it cannot help at small `n`.

**I tried to refute it and could not, which is the best evidence available.** At `t = 13/2`, degree 14, with
the constraint set truncated at `n = 66`, I get a strictly larger value
`60944795994377/74587032885657600` (`eff 0.5435 > 0.5`) — a counterexample if valid. But that optimizer
**violates the constraint by `+6.8 × 10²²`** at some `n` in 67…399, so it is an artefact of truncation. The
odd-degree optimizer satisfies the constraint at every `n` in 67…399 with worst value `−1.4 × 10¹¹`, so the
quoted value is valid for the untruncated problem. That is precisely the escaping node the theorem has to
control.

**And the constant `0.5` falls at `t = 13/2`, not at `t = 38`.** Exact:
`value(13) = 63037031063/85614133248000`, `eff = 0.489739 < 0.5`, reproduced by my own LP. The reason is the
parity collapse: at half-integer `t` the degree `2t+1` is even and costs one degree.

**Link 1's constants, as they now stand:** `0.6` false from `t = 17`; `0.5` false from `t = 13/2`; `0.43`
false at `t = 100`; the floor question open; and the asked-for question dissolves at degree `3t` where the
efficiency is `1.000`. Note that a prize window has `t = c log q`, so whether `t` lands on an integer or a
half-integer is irrelevant asymptotically — the parity collapse is small-`q` bookkeeping, not structure.

## 20. The X swarm, judged: what is verified, the one sentence that must not be repeated, and the
## prize-facing status of this whole lane

Swarm `smx21cn3l` closed with 7 accepted reports (d1, d8, d7, d3, d4, plus d5 and d2 from the round
before) and one rejection (d6, returned for repair). `smx1zkk9q` closed solved with 8 accepted.

**A fourth independent implementation (mine) reproduces the lane exactly.** Written from the
definitions with a different algorithm — vacancy runs accumulated into one difference array and
prefix-summed once, no gap loop — it returns, to the fraction:

| `(q, L)` | `A` | `X/A²` | `Π_far/A²` | `D` |
|---|---|---|---|---|
| (4, 1) | 16 | 77/128 | 483/512 | **−3/512** |
| (7, 13) | 37/6 | 72/1369 | 661/1369 | **−589/1369** |
| (7, 14) | 5 | — | 803/72 (as `Π_far`) | **−151/360** |
| (13, 5) | 2451/20 | — | — | **−66194/6007401** |
| (25, 19) | 898/3 | 0.84515 | 0.94131 | **−860767/32256160** |
| (25, 39) | 129.4 | 0.67594 | 0.87237 | **−479553/3348872** |
| (167, 1335) | 4031/668 | 1.484447 | 0.897277 | **+935007523/1592398178** |
| (256, 355) | 651699/40 | 3716098746560/3822404279409 | 136101398624185/137606554058724 | **−1270697202265/137606554058724** |

1440 distinct images of multiplicity 24 at `q = 256`. So `D < 0` in the prize window is now a
four-implementation fact on the tightest cell and a two-implementation fact on the sweep extremum.
`C(167,1335) = 5031987525/113742727 = 44.24` — the out-of-window cell has a genuine variance blow-up.

**The convention that must travel with every `D` number.** Two are in use and they differ by a whole
window: `L = r − 1` (m2, §2 above) and `L = r` (m4, m5, m7, m8). Both give `D < 0` everywhere in the
window. A table without its `L` is not comparable to any other table.

**THE CORRECTION — `X/A²` does not tend to 1.** Exactly,
`X/A² = 1 + C − C₁ − T/A²` with `C₁ = (1+2B)/A`, and `B ≈ q(1 − q^{−c})`, so **`C₁ ≈ 2q^{c−1}`**
(0.0310 at `(256, 0.25)`, i.e. `2·256^{−0.75} = 0.03125`). Hence at fixed `c < 1`

$$X/A^2 \;=\; 1 + C - O(q^{c-1}) \;\longrightarrow\; 1 + C_\infty ,$$

**not 1** — the limit is 1 only if `C → 0`, which is the statement the lane is trying to prove, and
`C` shows no visible decay (0.0032, 0.0661, 0.4633, 2.1204 at `q = 256` for `c = 0.25, 0.5, 0.75, 1`
against 0.00083, 0.0147, 0.130, 0.638 at `q = 16` on m2's `L = r−1` curve). At `c = 1`, `C₁ → 2`
and `X/A² → C_∞ − 1`.
The sentences "`X/A² → 1`" in m2 §2, m4 §2, m5 §3 and m7 §4d are extrapolations that set `C = 0`
silently; m2's own caveat ("if `C → c_∞ > 0` then `X/A² → 1 + c_∞`") is the correct reading and is
the operative one. **No claim in this project may use "`X ≍ A²`" as proved.** m5's rate
"`1 − X/A² = b(c) ln q/q`, `b` bounded" is also wrong in the exponent: the deficit is `≍ q^{c−1}`
(`q^{c−1}` at `c = 1` is a constant), and its `b(c)` would have to grow like `q^c/ln q`.

**The rigorous version is weak and must be quoted that way.** `C₁ = E[Σh²]/A² ≤ Γ_r/A` (since
`Σh_i² ≤ Γ_r H`), and the proved Fejér cap (§5) gives `Γ ≤ 2q^{3/2}+2`, so `C₁ = O(q^{c−1/2})` and

$$X/A^2 \;\ge\; 1 - O(q^{c-1/2}).$$

That is a real inequality only for `c < 1/2`, and even there it needs a *lower* bound on `A = v p_r`
— the vacancy bound, i.e. the lane's own unproved link. Bounding `X` above is not where this lane
can be won.

**m6's crack, reproduced on the invariant side.** At `(q, L) = (7, 14)`, translating the generator
of the image family by `t = 0, 1, 3` leaves `A = 5`, `C = 11/75`, `X = 2/3`, `T = 0` unchanged and
moves `Π_far` (`803/72 → 709/54 → 7135/540`) and `D` (`−151/360 → −673/1350 → −271/540`). So `D` is
generator-indexed and `A`, `C` are not. Every `D < 0` statement in `STATE.md` and in §19 is at `t = 0`.
The canonical form is the variance one: `C ≤ C₁ − P + c`, or `Var(H) ≤ (1+2B)A − PA² + cA²`.

**The sharp form, from m5, and it is the best statement of the target.**
`X ≤ A² ⟺ Var(H) ≤ E[Σh_i²]`, exactly. Measured `max Var(H)/E[Σh_i²] = 0.8718` at `(256, L=1420)`:
the target holds in every window cell with ≥ 12.8 % room and nowhere more.

**Two no-gos, both rigorous, both about *per-realisation* arguments.** m4's Theorem C: over all
partitions of `v` into `k` distinct positive parts — the whole admissible class for a `(v,k,1)` set —
the maximum of `X` exceeds the budget `(Π_far − T)/A²` by a factor 1.70 at `c = 0.25` and 5.6e3 at
`c = 1`. Together with §3's gap-vector counterexample, this says no argument built on the
difference-set axioms, gap distinctness and first-order data can work. m5's separation profile is flat
to a few percent in the median (`mean(m)/(k/4) = 1.016`), so `X` is not carried by adjacent long gaps
either: the object is global.

**The measured-vs-proved distance, printed.** m7's `hiD` certificate (Cauchy–Schwarz over arcs +
AM–GM on the `2L−1` near lags) has `hiD ≥ 0` in **all 67** cells at `c = 0.25` while `D < 0` in all of
them; the loss `(2L−1)R2/A²` is 0.2393 at `(256, c=1)` against 0.0444 at the prime `q = 251`. That
single term is the whole distance between "proved" and "measured" in this lane.

**The uniform benchmark is exact and is the only meaningful constant.**
`X_model = k(k−1) C(v−2L+1, k+1)/C(v−1, k−1) = (k−1)v C(v−2L+1,k+1)/C(v,k)` (m5 and m8 independently;
I checked it by hand at `(v,k,L) = (7,3,1)`: brute force gives `X = 6`, the formula gives `6`),
`T_model = 2X_model/(k−1)`, `Π_far,model = A²(1 − (2L−1)/v)`, `D_model = ((k+1)/2)T/A² − 1 + (2L−1)/v`.
`p_hyp = C(v−r,k)/C(v,k)` is the exact vacancy of that model and the measured Singer ratio is
`p_r/p_hyp ∈ [0.9756, 1.0471]` at `c = 0.5`.

**And the surface arithmetic that was wrong.** `SURFACE.md` claimed "`m* = 2t−1` exact for `t ≤ 5`,
no exception in 180 rows". Recomputed from `surface_combined.json`: 242 decided rows with `t ≤ 5`,
**241 exact, one exception** (`q = 256, t = 2` → `m* = 4`), and the `t = 2` row of its own table
already read 55/56. Corrected in place.

### The prize-facing status of this lane, stated once

With `h(N) = max{k : G(k) ≤ N−1}` and `G(k) = k² − s_k`, cutting `Z_v` at a gap of length `Γ` leaves
`k` marks of diameter `v − Γ`, so `s_k ≥ Γ + k − 1`. Therefore:

* `Γ ≥ c q ln q` gives `s_k ≥ c k ln k` — a **lower** bound on the saving, which is the
  prize-*consistent* side (`k ln k = k^{1+o(1)}`);
* only `s_k ≥ k^{1+δ}` would **refute** Erdős 30;
* the conjecture itself needs the **upper** bound `s_k ≤ k^{1+o(1)}`, i.e. `G(k) ≥ k² − k^{1+o(1)}`,
  and nothing in this lane is an upper bound on `k`. The known upper bound is `s_k = O(k^{3/2})`
  (Erdős–Turán/Lindström `k ≤ √L + L^{1/4} + 1`, CHO25's 0.98183 improving the constant), and every
  instrument the project has tried lands on that `L^{1/4}` ceiling (BOARD.md, "interval-side is
  necessary and not sufficient").

So: **this lane cannot prove Erdős 30, and no report should be worded as if it approaches that.** What
it can produce is a theorem about a classical object — that a Singer ruler has a gap of length
`≥ c q ln q`, hence saving `≥ c k ln k` — which is the log law from below and is the reason the
constructions do not refute the prize.

**A hypothesis that must be checked before the joint certificate is reused.** §13's certificate is
stated as: for `A = 1{a ∈ uD}` and `B = #{uD ∩ [a−r+1, a−1]}`, and any `P₀, R` with
`P₀(B) ≤ 0`, `P₀(B)+R(B) ≤ 0` and `P₀(0)+R(0) = 1`,
`λ_r ≥ v(E[P₀(B)] + E[A·R(B)])`. **That does not follow from those hypotheses.** Writing
`p_b = Pr(B=b)` and `q_b = Pr(A=1 | B=b)`, the right-hand side is `Σ_b p_b(P₀(b) + q_b R(b))`; the
`b ≥ 1` terms are `≤ 0` as claimed, but the `b = 0` term is `p₀(P₀(0) + q₀R(0))` and
`P₀(0)+R(0)=1` only gives it `≤ p₀`, not `≤ p₀q₀ = λ_r/v`, unless `q₀ = 1`. Here
`q₀ = Pr(A=1 | B=0) = (λ_r/v)/Pr(B=0)`, which is small (both are vacancy probabilities), so the
hypothesis fails badly. The correct hypothesis replacing `P₀(0)+R(0)=1` is
`P₀(0) ≤ q₀(1 − R(0))`, which depends on the ensemble.
The *numbers* in §13 (3.4667 against the true `λ₅₀ = 53/15 = 3.5333` at `(25,2)`, 98.1 %) are below
the truth, so the reported bound is presumably valid for whatever polynomial pair was used — but the
derivation as recorded does not establish it. **Re-derive before using this instrument, and state the
`b = 0` constraint with `q₀` in it.**

### §20 addendum, after the d6 repair (29 Nov)

m7's rejected report came back corrected and is accepted; three things from it are worth carrying.

1. **The Fejér cap is now verified on all 70 orbits, not 14.** `Γ(uD) ≤ 2q^{3/2}+2` for every unit `u`,
   every `q ≤ 256`; the largest ratio `Γ/(2q^{3/2}+2)` over the whole sweep is `0.6429`, at `q = 9`
   (`36/56`). So §5's cap is a finite verification on the full family, and it is the explicit
   counterpart of the published `O(n^{3/4} log n)` for this problem
   ([SINGER_GAP_LITERATURE.md](SINGER_GAP_LITERATURE.md)).
2. **`X` is genuinely *not* bounded below by a constant times `A²` — the exact witness.** At
   `(q, L) = (32, 111)` (`qlnq = 110.9`, so `c = 1.001`): `A = 1111/30`, `C = 780209/1234321`,
   `X/A² = 7740/112211 = 0.068977`, `Π_far/A² = 1380315/2468642 = 0.559139`,
   `D = −1210035/2468642 = −0.490162`, over 60 distinct images of multiplicity 15. Computed by me,
   matching m7's `0.0690`. This is the cell that makes "`X ≍ A²`" false as a two-sided statement:
   the correct exact range is `0 ≤ X/A² ≤ 1 + C`.
3. **`X_REFERENCE.md`'s `T/A²` column was wrong** (7 of 8 rows, contradicting the file's own formula:
   it read 0.3099/0.1352/0.1093/0.0812/0/2.6982/0.8102/0.8439, correct values
   0.0519/0.0310/0.0232/0.0102/0/0.0075/0.0084/0.0166, exact forms in the file). Its `X/A²`,
   `images` and `multi-arc` columns are all correct — verified exactly. Fixed in place with a note;
   no other file quoted those numbers or cited that file, so nothing propagated. The pin that
   identified the bug: at `(1.0, 25, 80)`, `2r = 160 > Γ(25) = 159`, so `T = 0` and both versions
   agree — a column that is right only where it is zero.

**Where `smx21cn3l` ended:** 8 accepted (d1, d2, d3, d4, d5, d7, d8, and d6 after repair), 0 open.
**`smx1zkk9q`:** 8 accepted, ended solved, the second positive-`D` order at `q = 419` included — with
the caveat, which its own report states, that both positive cells sit at `r/(q ln q) = 1.78` and
`1.69`, beyond the prize window.

## 21. The 0.635 floor is false: the constant is 0.6262 and it is still falling (`smx22zblu` m8, verified)

**What was claimed.** §14 above: "the minimum over distinct images of `Γ(uD)` is at least `0.635 q ln q`,
verified on nine values of `q`", hence `λ_r ≥ 1` with no averaging at `c ≤ 0.635`. That claim propagated to
`results.md` (L5, V3, §5), `ACCEPTED_3.md`, `BOARD.md` and `SINGER_GAP_LITERATURE.md`.

**It is false, and it was already false inside the record's own range.** The nine `q` quoted in §14 were
not the extremum. The full sweep over `q ≤ 256` (m7's accepted table) gives `Γ_min/(q ln q) = 0.6347` at
`q = 163` — below `0.635` — and above `256` it keeps falling.

**Verified counterexamples, from a from-scratch construction of my own.** I built the Singer set as
`D = {i : Tr_{F_q^3/F_q}(θ^i) = 0}` with `θ` primitive of order `q³−1`, certifying `|D| = q+1` and that the
`k(k−1)` ordered differences are exactly `{1,…,v−1}`, then enumerated **every** distinct image and took the
minimum largest gap. The irreducible cubics and primitive elements differ from m8's, and the values agree to
the digit — as they must, since every hyperplane gives a translate of `D` and the gap multiset is
translation-invariant:

| `q` | `v` | `k` | `M = φ(v)/|Stab|` | `Γ_min` | `Γ_min/(q ln q)` |
|---|---|---|---|---|---|
| 163 | 26733 | 164 | 4752 (=14256/3) | 527 | **0.634725** |
| 431 | 186193 | 432 | 52272 (=156816/3) | 1651 | **0.631480** |
| 433 | 187923 | 434 | 40608 (=121824/3) | 1646 | **0.626182** |

m8's global minimum over 188 prime powers `q ≤ 2003` (15,559,316 images) is `0.6261818`, at `q = 433`, and
it reports the Singer-to-benchmark ratio `obs/model = 1.046…1.076` and falling. **The shape is a dip, not a
decay** — see the correction below.

**What survives.** `S1` — *some* image has a gap `≥ c q ln q` — is untouched: `Γ_max/(q ln q)` is
`1.79…2.81` and `E_u Γ/(q ln q)` tracks `1 + γ/ln q` (Gumbel). And `λ_r ≥ 1` with no averaging survives
at `c ≤ 0.626` **on the computed range only**. The correct statement of the strong form is the benchmark
comparison, not a constant.

**And `S2` is much sharper than the chain knew.** m8 reports `λ_r = √k` at `r = ⌊½q ln q⌋` to within 1.5 %
up to `q = 2003`. I checked it at two cells: `λ = 15299/1188 = 12.8779` against `√164 = 12.806` at
`q = 163` (ratio 1.0056), and `λ = 211163/10152 = 20.8001` against `√434 = 20.833` at `q = 433`
(ratio 0.9984); at `c = 1`, `λ = 743/792 = 0.9381` and `4865/5076 = 0.9584`, inside its
`[0.8804, 0.9841]`. So the truth at `c = ½` is `λ ≈ q^{1/2} ≈ 21` at `q = 433`, while the whole
ladder-plus-Fejér chain delivers `0.22 q^{1/2−c} = 0.22`. **The chain is two orders of magnitude below the
truth at the one `c` where it is supposed to match it** — which is the argument for aiming the swarm at
`Γ` directly rather than at the certificate.

**A correction to the paragraph above (same day, `smx22zblu` m7, verified by me).** I wrote that the ratio is
*decreasing* and that there is no positive floor. That is wrong: the ratio **dips and then recovers**.
m7 enumerated all 660,960 units at `q = 1009` and got `Γ_min = 4723`, i.e. `0.676748` — and I reproduced it
from my own construction of `D` (`v = 1019091 = 3·37·9181`, `k = 1010`, certified, all units):
`Γ_min = 4723` at `u = 71380`, ratio `0.676748`, and `mean/(q ln q) = 1.0859` against `1 + γ/ln q = 1.0835`.
Sampled to `q = 8192`, m7 gets `min ≥ 0.7038 q ln q`. So:

* **`0.635` is still false** — `0.6347` at `q = 163` and `0.6262` at `q = 433` both stand;
* the infimum on the computed range is `0.6262`, **at `q = 433`**, and the ratio *rises* above it;
* so a positive floor near `0.62` is not excluded at all — it is what the data now suggest. What is false is
  the *specific* constant `0.635` and the reading that the quantity is drifting to nothing.

The honest one-liner: the per-image statement "every image has a gap `≥ c q ln q`" is *refuted* for
`c = 0.635` and *supported* for `c ≤ 0.626` on everything computed, with a dip near `q ≈ 430` that nothing
in the record explains. Whether the infimum is attained or drifts is open.

### §21 addendum: the union foothold I proposed in `smx22zblu`'s brief is closed, and here is by how much

The brief for `smx22zblu` offered this as a foothold: for fixed `x ∈ D`, a unit `u` is *bad* (the mark `ux`
followed by a void window of length `r`) iff `u ∈ ∪_{d∈D}∪_{1≤j<r}(d−x)/j`, an union of `kr` values against
`φ(v) ≈ v` units, lossy by a factor `ln q` — so proving (S1) "is equivalent" to finding an overlap of
factor `c ln q` in that union. m8's §7 does the exact computation, and the conclusion is **no**:

1. **Only unit marks can serve.** A unit witness `u` requires `d` a unit and `j` a unit, so only
   `u(D) = #{d ∈ D : (d,v) = 1}` of the `k` marks take part: `75` of `164` at `q = 163`, `279` of `434` at
   `q = 433`. About 36 % of the marks are invisible to a multiplicative window, and they need a
   non-multiplicative argument. My `kr`-versus-`v` count silently assumed all `k`.
2. **The union bound's reach is `O(q)`, not `O(q ln q)`.** With `n_{set}(r) = #{j < r : (j,v)=1}` and
   `u(D)` unit marks, `|U_r| ≤ n_{set}(r)u(D) ~ rk(φ(v)/v)²`, which is `< φ(v)` only for
   `r < v²/(kφ(v))` = `1.54 q` at `q = 433` and `= q` at `q = 773` (there `v` is prime, `u(D) = k`). That is
   `c → 0` on the `cq ln q` scale. The overlap factor actually required is `~ c ln q · (φ(v)/v)²`, and it
   must be **multiplicative** in `ln q`.
3. **The Frobenius stabiliser supplies an additive `O(ln q)`, not a multiplicative one.** The only exact
   coincidences in the union are `jD^{-1} = j'D^{-1} ⟺ j'/j ∈ Stab(D) = ⟨q⟩` (order 3); for `j < r/q` the
   partner `jq` is also `< r`, so there are `⌊(r−1)/q⌋` duplicate sets and the union-bound reach is
   multiplied by `(1 + 2/q)`. That is additive in `r`. So the "use the multiplier collapse" instinct —
   which §14's instrument uses to speed up averages — buys **nothing** here. Independently: the "ones"
   linear form, whose difference set has trivial stabiliser, has the same `Γ_min/(q ln q)` as the trace
   family.

**Consequence.** The obstruction is now localised, and it is not a counting deficit: the needed statement
is a small-denominator ratio-set bound,
`#{(d,d',j,j') : d,d' ∈ D, 1 ≤ j,j' < r, (a+j)d' = (a+j')d} ≳ q² ln q` for some `a`, i.e. that typical
ratios `d/d'` have `~ ln q` representations as `j/j'` with both below `r`. With `(r−1)² ~ q² ln² q` pairs
available and only `~0.64 k² ~ q²` ratio hits, this is a near-equidistribution statement about `D/D` in
short intervals — not something the `(v,k,1)` axioms control (§3's no-go) and not something the stabiliser
supplies. That is a cleaner description of the remaining hard core than the brief had, and it is the shape
any future direction has to attack.

## 22. Three exact identities that are now theorems, not observations (`smx22zblu` m4, verified)

**A planar difference set is 3-term-AP-free, and this is one line.** If `a, a+w, a+2w ∈ D` with `w ≠ 0`
then `(a+w) − a = w` and `(a+2w) − (a+w) = w`, the same nonzero residue realised by two distinct ordered
pairs, contra `λ = 1`. Nothing about Singer, finite fields or primitivity is used — it holds for every
`(v,k,1)` set and every image, since multiplying by a unit preserves differences.

m4 proved the same statement by a finite-field argument (`1, y, y²` inside a 2-dimensional `F_q`-space
forces `y ∈ F_q`, as `[\mathbb{F}_{q³}:\mathbb{F}_q] = 3` is prime). That proof is correct and it is a
*third* independent route to a special case of m4's own Lemma A from the `d7` round ("a repeated gap gives
two different ordered pairs with the same difference"). It was submitted as "new here"; **it is not new,
and the record should not say so.** What follows from it *is* new to the record:

**Theorem.** For every `(v,k,1)` cyclic difference set with `v = q²+q+1`, `k = q+1`, and every unit image:

$$H_3 \;=\; \sum_i (g_i - 3)_+ \;=\; (q-1)^2 , \qquad \lambda_3 \;=\; k - 2 .$$

*Proof.* `H_3 = Σ_i (g_i − 3)_+ = (v − 3k) + Σ_{g_i<3}(3 − g_i) = (v − 3k) + 2n₁ + n₂`, where
`n_j = #{i : g_i = j}`. Difference `j` is realised by exactly one ordered pair (`λ = 1`), so `n₁, n₂ ∈ {0,1}`;
`n₁ = 1` because a pair at distance 1 is necessarily consecutive; `n₂ = 1` because the unique pair at
distance 2 is consecutive **unless** a mark lies between, which is a 3-term AP and is excluded. So
`2n₁ + n₂ = 3` and `H_3 = q² − 2q − 2 + 3 = (q−1)²`. Then `W_3(u) = k − n₁ − n₂ = k − 2` for every image,
so `λ_3 = k − 2`. ∎

**Verified** in every image of all 70 certified prime powers — 273,728 distinct images — and at `q = 433`
from my own construction (`H_3 = 186624 = 432²`, `n₁ = n₂ = 1`, differences 1 and 2 realised by
`(62641, 62642)` and `(18907, 18909)`, both consecutive). So §5's "`λ_3 = k − 2` holds exactly", which was
recorded as a numerical coincidence on 14 values of `q`, is now a theorem for every `q` — and `H_3` is an
exact vacancy count, which the ladder could previously only bound.

**What it does not give.** `H_3` is the cheapest member of the family `H_r`; the identities above are the
`r = 3` end of the ladder and nothing here says anything about `H_r` at `r = cq ln q`. m4's order-count is
the reason: Bonferroni over the `r`-window needs order `Θ(c ln q)` at the prize scale, and the exact
diagonal treatment alone reaches only `r ≲ 1.7q`. The inclusion–exclusion route therefore dies at
`r ≍ q`, one factor `ln q` short, which is the same shortfall as everywhere else in this lane.

### §22 addendum: the concentration constant past `q = 256`, and the overlap table (`smx22zblu` m1)

Two measurements worth carrying, both from an independently built instrument (order-3 recurrence from
Newton's identities instead of discrete logs; 57 certified sets, the 46 primes in `[257,521]` plus twelve
prime powers with `m ≥ 2`).

**The concentration constant does not grow.** `C_r = Var(V_r)/A_r²` over distinct images, at
`r = round(c q ln q)`, on `q ≥ 257`: `C ∈ [1.6377, 1.8503]` at `c = 1` and `[0.0333, 0.0380]` at `c = 0.5`,
with the `m ≥ 2` rows (`q = 289, 343, 361, 529`) sitting inside the prime band. So §6's reduction holds
with `C = 1.86` at `c = 1` — not the `3.343` the earlier table topped out at — on nine sets beyond its
range. It is still a measured constant, not a bound.

**The multiplicity trap is settled by computation.** `|Stab(D)| = 3m` for all 57 sets including `m ≥ 2`
(`18` at `q = 64`, `24` at `q = 256`), `M·|Stab| = φ(v)` in every row. That is what makes "average over
units = average over distinct images" legitimate everywhere in this lane, and it is now verified beyond the
26 prime powers it rested on.

**The overlap, in exact numbers.** For the single window `[0,r)`: `GOOD(r) = φ(v) − |D^*·(B^*)^{-1}|` where
`D^* = D ∩ ℤ_v^*` and `B^* = {1 ≤ j ≤ r−1 : (j,v) = 1}`, and `GOOD(r) ≥ 1` already gives (S1) at `r` from
that one window. The required overlap `(pairs − φ(v))/pairs` runs `0.117` at `(q,c) = (49,1)`, `0.566` at
`(64,1)`, `0.953` at `(128,1)`, `0.995` at `(125,1)` — the union bound has essentially no slack left at the
window, which is the quantitative form of m8's `O(q)` ceiling. What a proof owes is an **upper** bound on
`|D^*·(B^*)^{-1}|`, equivalently a lower bound on the multiplicative autocorrelation
`Σ_{b ≠ b' ≤ r−1} #{d ∈ D^* : d b'/b ∈ D}` — the small-denominator ratio-set statement again.

*(Finite verification worth recording: at `q = 128, c = 1` the single window `[0,621)` already has
`GOOD = 1554` good units, so (S1) at `c = 1` is verified exactly for `q ≤ 128` from that window alone.)*

## 23. The whole lane is one variance inequality with an absolute constant — stated with its constants

Everything in §§5–22 is a route to `(I)`: `λ_r ≥ λ_0 > 0` at `r = c q ln q`. Reduce them to what each
actually needs, and only one of them is not carrying a second unproved input.

| route | what it needs | what it avoids | what it delivers at `r = c q ln q` |
|---|---|---|---|
| Fejér cap + telescoping (§5) | vacancy bound `p_r ≥ β q^{−c}` **and** `Γ ≤ 2q^{3/2}+2` | — | `λ_r > (β/3) q^{1/2−c}` |
| ladder / LP certificate (§§8, 15, 18) | `value_Singer(3t) ≥ 0.83 value_model(3t)` | — | same order, constant `0.22` |
| **concentration (§6)** | **`Var(H_{r−1}) ≤ C A²`** | Fejér cap, vacancy bound, LP comparison, stabiliser | `λ_r ≥ 1/(1+C)` |
| joint certificate (§13) | its `b = 0` constraint with `q_0` (see the note in §20) | — | `≈98 %` of `λ_r` at `(25,2)` only |

So the concentration route is the only one whose *entire* unproved input is a single inequality with an
absolute constant, and the measurements now pin that constant on a wide range:

| `c` | measured `max C` | where | `1/(1+C)` |
|---|---|---|---|
| 0.25 | 0.0032 | (256, L=355), my own computation | **0.9968** |
| 0.5 | 0.066 at `q = 256`; **0.094** over all cells | (256, L=710) mine; §6 sweep | **0.914** |
| 1.0 | **2.1204** at (256, L=1420) | my own computation | **0.320** |

(`smx22zblu` m1, on 57 sets including nine above `q = 256` and four with `m ≥ 2`: `C ∈ [1.6377, 1.8503]`
at `c = 1` for `q ≥ 257` and `[0.0333, 0.0380]` at `c = 0.5` — no growth in `q`. Its 57 sets do not
include `q = 256`, which is why its maximum is `1.85` and the all-cells maximum is `2.13`.)

**Therefore the sharpest statement of the target the project can make is:**

> Prove `Var(H_{q ln q − 1}) ≤ 2.13 A²` for every prime power `q`. Then `Pr(Γ ≥ q ln q) ≥ 0.319` for every
> `q`, hence `max_u Γ(uD) ≥ q ln q`, hence `s_k ≥ k ln k` — the log law with constant 1 — for the Singer
> family. Nothing else is needed: no Fejér cap, no vacancy bound, no LP comparison, no stabiliser.

and the cheaper version, if a smaller `c` will do: `Var(H_{½q ln q − 1}) ≤ 0.094 A²` gives
`Pr(Γ ≥ ½q ln q) ≥ 0.914`, hence `s_k ≥ ½ k ln k`.

**Two cautions, both of which have burned this lane before.** (i) `C` is *measured*, and a measured
constant is not a bound: what is needed is a proof that it does not drift, and the previous round's
`0.635` is the standing reminder of what happens to a constant that is only measured (§21). (ii) The
`c = 1` constant `2.13` looks worse than the `c = 0.5` constant `0.094` by a factor 23, but the quantity
that matters is not `C`, it is the pair `(c, 1/(1+C))`: `c = 1` with `0.32` delivers twice the saving of
`c = ½` with `0.91`. If a swarm is aimed at this, it should be aimed at the `c = 1` inequality.

**And a correction to the framing just given, before someone builds on it.** The concentration inequality is
not a route *around* the far band — it **is** the far band. Expanding
`Var(H) = Σ_{a,b} Cov(1_a, 1_b)` splits into the near band `|a−b| < r`, which is computable from the
single-window probabilities `p_s` (the overlap of two windows at distance `d < r` is an interval of length
`r + d`, so those terms are `p_{r+d} − p²`), and the far band `|d| ≥ r`, which is exactly `A²D`. Through
the accepted decomposition (§2) `C = C₁ − P + D`, so

$$C \le 2.13 \iff D \le 2.13 - C_1 + P ,$$

i.e. the same far-band statement with the computable terms moved to the right. So §23's merit is *not* that
it makes the problem easier; it is that it states the one unproved thing with no second unproved input
attached — and it makes explicit that the far band cannot be avoided, only bounded. Anyone who reads §23 as
"we no longer need the far band" has read it wrong.

### §23 addendum: the projection route is real but linear, and needs stating per image (`smx22zblu` m5)

**The two lemmas hold.** For `d | v` let `n_a = #{x ∈ D : x ≡ a mod d}`. Then `Σ_a n_a² = k + v/d − 1`
exactly: the sum counts pairs at a difference divisible by `d`, the nonzero multiples of `d` number
`v/d − 1`, and each nonzero residue is realised once by `λ = 1` — so `π_d(D)` is a relative difference set
with its second moment pinned. And a void interval of `π_d(D)` inside `[0,d)` **is** a void interval of `D`,
since `π_d` is the identity there; hence `Γ(E) ≥ L_d(E)`. Verified: Lemma A holds for every proper divisor
at `q = 151, 163, 181, 193, 199`.

**It beats the trivial bounds, and it stays linear.** Largest cyclic gap of `π_{v/3}(D)` for the
`constructions256.json` set: `270` at `q = 151`, `340` at `163`, `328` at `181`, `355` at `193`, `493` at
`199` — against trivial `v/k = q` and `1.5k` (`228, 246, 273, 291, 300`), so it exceeds *both* at all five.
Maximised over all images it is `722` at `q = 151` and `799` at `q = 199`; but divided by `q ln q` that is
`0.95` at `151` falling to `0.60` at `199`, so the growth is linear in `q`, not `q ln q`. The route cannot
reach the log scale without the same statement one level down.

**The quantity must be indexed by the image, and that is the third time this has bitten the lane.**
`π_d` does not commute with multiplication, so `L_d(uD)` depends on `u`; and translating `E` moves the
non-wrapping interval inside `[0,d)`. Only the **cyclic** version is translation-invariant, and since
`Γ(E+t) = Γ(E)` one is entitled to translate freely — so the canonical bound is the largest **cyclic** gap
of `π_d(E)`, and the canonical table is `max over images E and proper divisors d | v`. m5's published
`L(q)` values (`341` at `q = 151`, `312` at `q = 199`) are none of `L(D)`, `max_E L(E)` or the mean, i.e.
they are θ-indexed; the lemmas are unaffected, the table is not canonical.

*The count of times this lane has confused a generator-indexed quantity with a canonical one: `D` itself
(§20), the `X_REFERENCE` `T` column (§20 addendum), and now `L(q)`. The rule that would have caught all
three: any quantity defined from a chosen `D`, a chosen translate, or a chosen window is a function of
that choice, and the record must say which.*

## 24. The projection theorem: the project's best *rigorous* lower bound, and it reaches `c > 1` at one `q`

`smx22zblu` closed solved with 6 of 8 directions accepted. The durable result is m5's, in its corrected
(canonical) form, and it is the first rigorous object in this lane that beats the trivial bounds by a real
factor.

**Theorem.** Let `D` be a cyclic `(v,k,1)` difference set with `v = q²+q+1`, `k = q+1`, and let
`π_d : ℤ_v → ℤ_d` be reduction mod `d`, `cyc_d(S)` the largest gap of `S` round `ℤ_d`. Then for every proper
divisor `d | v`

$$\Gamma(R) \;\ge\; \mathrm{cyc}_d(\pi_d(R)) \quad\text{for every } R \subset \mathbb{Z}_v,
\qquad\text{hence}\qquad \max_u \Gamma(uD) \;\ge\; M(q) := \max_{d \mid v,\, u_0 \in (\mathbb{Z}/d)^*}
\mathrm{cyc}_d\big(u_0\,\pi_d(D)\big).$$

*Proof.* `Γ(R+t) = Γ(R)`, so translate so that the void cyclic interval of `π_d(R)` becomes `[0,g)` inside
`[0,d)`; there `π_d` is the identity, so `[0,g)` is void for `R` itself, giving `Γ(R) ≥ g`. Then
`π_d(uD) = (u mod d)·π_d(D)` and `u mod d` runs over `(ℤ/d)^*`, so the max over `u₀` is the max over
distinct images. ∎ (Also `Σ_a n_a² = k + v/d − 1` for `n_a = #{x ∈ D : x ≡ a mod d}`, exact, from `λ = 1`.)

**Verified exactly by me** from my own constructions (`q = 277` built from scratch): `M(151) = 722` at
`d* = v/3` (`5.80k`... `4.75k`), `M(199) = 799` at `d* = v/3` (`4.00k`), `M(277) = 1612` at `d* = v/3`
(`5.80k`), i.e. `M/(q ln q) = 0.953, 0.759, 1.035`.

$$\textbf{At } q = 277:\quad M(277) = 1612 \;>\; 277\ln 277 = 1557.5,$$

so `max_u Γ(uD) > q ln q` **is proved** for that `q` — the only rigorous `c ≥ 1` the project has at any `q`,
and hence a proved saving `s_k ≥ k ln k` at `q = 277`.

**What limits it, stated correctly.** m5 called the route "still linear (`cyc_d ≤ d`)"; that is the wrong cap
to reason from. `cyc_d ≤ d ≈ q²/3` is far above `q ln q`, and heuristically, for `d ~ q²/3` and `k = q`
points, the best of `~d` multipliers gives `(d/k)(ln k + ln d) ~ q ln q` — the log scale, not linear. The
real limitation is structural: **the method is empty when `v` is prime** (no proper divisor; 13 of the 94
primes in m5's table) and weak when `v` has no large divisor (its smallest value is `0.005 q ln q` at
`q = 461`). So it cannot be uniform in `q` *as stated*, and the honest target it sets is:

> prove `cyc_d(u₀ π_d(D)) ≥ c q ln q` for some proper `d | v` and some `u₀`, uniformly over `q` with `v`
> composite — and find a separate argument for `v` prime.

That is a better-posed target than anything else in this file, and it is the one place where the ensemble is
two-dimensional (`u₀` as well as the gaps), which is why a counting argument has somewhere to stand.

**Two gates closed, both against footholds in the swarm brief.** (i) *Union bound*: only unit marks can serve
(279 of 434 at `q = 433`), the union's reach is `O(q)`, and the Frobenius stabiliser gives `(1+2/q)` — additive,
not multiplicative (§21 addendum). (ii) *Frobenius/stabiliser*: m3 enumerated the `p`-invariant class for
`q = 9, 11, 13, 16, 25, 27, 32` and found it **equals** the Singer class — every such set is a translate of a
multiplier image — so `pD = D` plus `|Stab| = 3m` has zero leverage. And (iii) *non-Singer escape*: for
`q ≤ 11` there is exactly one cyclic `(v,k,1)` set up to translation and multiplier (m3's counts `12` and `36`
are exactly `M(q)`), so the §3 ghost is not realisable in the enumerable range.

**The swarm's ledger, for the record.** m8: `0.635` false, 188 prime powers `≤ 2003`, 15.6 M images, and the
union obstruction. m4: `H₃ = (q−1)²` and `λ₃ = k−2` as theorems for every planar difference set, plus the
`Θ(c ln q)` order barrier. m1: independent confirmation, `C_r` past `q = 256` (`1.86` at `c = 1`), `|Stab| = 3m`
for 57 sets, the overlap table. m7: all 660,960 units at `q = 1009` giving `Γ_min = 4723` (`0.6767`) — the
dip-and-recovery that corrected §21 — and the exact diagonal identity. m5: the theorem above. m3: the two
gates. m2 and m6 abandoned their directions with their findings on the board.

### §24 addendum: the projection bound for every `q ≤ 500`, and the target it really sets

Full table and analysis: [PROJECTION_TABLE.md](PROJECTION_TABLE.md). 114 prime powers `q ≤ 500`; **98 composite
`v` computed exactly, 16 with `v` prime where the method is empty** (no proper divisor exists). Computed by
enumerating every proper divisor and every multiplier — nothing sampled — with `D` rebuilt from scratch for
`q > 256` and via a two-layer `GF(p^m) → GF(q³)` construction for `q = 289, 343, 361` (validated by recovering
`M(19) = 28` exactly from the general construction).

**Two exact structural facts.** The binding divisor is **`d* = v/p_min(v)` in 98 of 98 composite cases**, and
the value obeys the Gumbel law `M(q) ≈ (d*/k)(ln k + ln φ(d*))` with Pearson `r = 0.993` and median
`M/pred = 0.814`. Since `d*/k ≈ q/p_min` and `ln k + ln φ(d*) ≈ 2 ln q`:

$$M(q) \;\approx\; \frac{2}{p_{\min}(v)}\, q\ln q ,$$

and the measured medians track `2/p_min` from `p_min = 3` to `373` (`0.741` vs `0.667`, `0.301` vs `0.286`,
`0.151` vs `0.154`, `0.109` vs `0.105`, `0.047` vs `0.054`, `0.005` vs `0.005`).

**This corrects the target I set in §24.** I wrote "prove the projection bound uniformly over `q` with `v`
composite". That is impossible: the constant the method can give is `2/p_min(v)`, and `p_min` is unbounded
along composite `v` as well as being `v` itself when `v` is prime. The correct target is

> prove `M(q) ≥ c q ln q` uniformly over the `q` with `p_min(v) ≤ P` for some fixed `P` (the case `p_min = 3`,
> i.e. `q ≡ 1 mod 3`, is **56 of the 114** primes powers below 500 and gives `≈ 0.74`), with a separate
> argument for large `p_min` — in particular for prime `v`, where this method is empty and always will be.

That also fixes the standing picture: the projection route proves `S1` at **73 of 114** `q ≤ 500` with a
constant above `0.25`, at **2** with a constant above `1` (`q = 277, 409`), and at **none** of the 16 prime-`v`
cases. It is a real theorem with a real and now exactly quantified domain.

**Sharpened, and this is the useful half of the extension.** `3 | v ⟺ q ≡ 1 (mod 3)` (checked on all 114, no
exceptions), the 56 cases with `p_min = 3` are exactly the 56 prime powers `q ≡ 1 (mod 3)` below 500, and on
that class the projection bound is **uniform**:

$$M(q) \ge 0.428\, q\ln q \qquad (q \equiv 1 \bmod 3,\ q \le 500),$$

with mean `0.741`, median `0.739`, 55 of 56 above `0.5`, and the single case below `0.5` at `q = 16`
(`M = 19`). All 16 prime-`v` cases lie outside the class (`q ≢ 1 mod 3`), so the two obstructions are disjoint:
on the `p_min = 3` half the method is already uniform with a real constant, and the residue classes
`q ≡ 0, 2 (mod 3)` are where a different argument is owed.

### §24 addendum: the prime-`v` companion, reduced exactly (`smx33c7rz` m4, verified)

The companion argument for prime `v` is no longer a wish. Put `h = u^{-1} mod v`, `U = θ^h`, and

$$F_{h,r}(z) \;=\; \prod_{0 \le j < r} \operatorname{Tr}(zU^{j}) \qquad (z \in \mathbb{F}_{q^3},\ \operatorname{Tr} = \operatorname{Tr}_{\mathbb{F}_{q^3}/\mathbb{F}_q}).$$

Then a window at `a` of `uD` is void **iff** `Tr(U^{a+j}) ≠ 0` for all `j < r`, and at `z = U^a` that is
exactly `F_{h,r}(z) ≠ 0`. Conversely, if `F_{h,r}` is not identically zero as a **function** on
`F_{q³}` then some witness `z` exists, and scaling by `λ ∈ F_q^*` (which multiplies every `Tr(zU^j)` by `λ`)
brings a projective witness into `μ_v = ⟨U⟩` — this is where `gcd(v, q−1) = 1` is needed, and for prime
`v > 3` it holds because then `q ≢ 1 mod 3`. Hence

$$\max_u \Gamma(uD) \ge r+1 \iff F_{h,r} \not\equiv 0 \text{ on } \mathbb{F}_{q^3}
\iff F_{h,r} \not\equiv 0 \bmod (X^q-X,\;Y^q-Y,\;Z^q-Z).$$

So the prime-`v` companion becomes: **for some unit `h`, the `r` trace-linear forms `Tr(·U^j)`, `j < r`,
have no common projective zero** — dually, the `r` lines `{[w] : Tr(wU^j) = 0}` fail to cover `PG(2,q)`.

**Verified.** The equivalence (both directions, against **all** of `F_{q³}`, not just `μ_v`) holds with
0 mismatches at `q = 5` (`v = 31` prime) and `q = 17` (`v = 307` prime), over several images and several `r`.
`max_u Γ(uD) = 14` at `q = 5` and `91` at `q = 17`, matching the recorded tables, and `M(19) = 28` at
`d* = 127` with all 380 differences and the one-collision law `Σ n_a(n_a−1) = 2` re-derived.

**The obstruction, as m4 states it and as the record supports.** The first two incidence moments and generic
pencils give only `O(q)`; the `O(q)` wall in this route is the *same* wall the void-count routes hit, and
secant/third-order data is what a proof must consume. What has changed is that the missing ingredient is now
a specific finite computation — the reduction of those products using the order-3 recurrence with scalars
tracked — rather than an undefined "use the finite-field structure".

*A wording caution for the write-up: "the anchored projective arc is not line-blocking" is only correct when
read as "quantified over some anchor", i.e. "some projective point lies on none of the `r` trace-lines".
Stated without that, it looks dilation-invariant and therefore `a`-independent, which is false.*

### §24 addendum: the second prime-`v` companion — interval folds (`smx33c7rz` m7, verified)

A route that uses no divisor and no polynomial: fold the **integer representatives** modulo an arbitrary
`n` (not necessarily dividing `v`). `F_n(A) = {x mod n : x ∈ ρ(A)}` with `ρ(A) ⊂ [0,v)`.

**Fold certificate (proved, two lines).** If `b < c` are consecutive residues of `F_n(A)` in sorted order
on `[0,n)`, then `Γ(A) ≥ c−b`: any integer `x ∈ (b,c)` is below `n`, so it folds to itself, and a mark
there would be a residue strictly between `b` and `c`. A *wrapping* folded void interval of length `L`
leaves two empty pieces at the cut whose lengths add to `L`, so `Γ(A) ≥ ⌈L/2⌉`. Hence folding is a
certificate, not a new source of trials: a folded void interval forces avoidance of *every* lift `I + ℓn`.

**Exact identities (verified by brute force at `q = 17`).** With `N = |A_t ∩ B_{n,I_a}|` over cuts `t` and
folded starts `a`:

$$\mathbb{E}N = \frac{kL}{n}, \qquad
\mathbb{E}(N)_2 = \frac{2}{n}\sum_{h=1}^{v-1}\Big(1-\frac hv\Big)K_{n,L}(h),
\quad K_{n,L}(h) = \big(L - \operatorname{dist}_n(h)\big)_+ ,$$

both reproduced **exactly as fractions** (`9/5`, `22877/7675` at `(n,L) = (100,10)`; `306/103`,
`259282/31621` at `(103,17)`). The second moment has no Singer-dependent term — the same
"order two is exhausted" wall as everywhere else, appearing here because each modular difference has a
unique ordered pair. The collision count `C₂(A,n) = Σ_a m_a(m_a−1) = Σ_{1≤|j|≤m} ε_{jn} ≤ 2m` is also exact
(verified on two different images), but it is **representative-dependent** — it counts *ordinary*
differences divisible by `n` — so it is not a function of the image alone.

**The conditional, with its constant.** FVE(η): some unit `u` and some `n ∈ [v/4, v/3]` have `Pr(N=0)>0`
at `L = ⌈η n log q / k⌉`. That gives `Γ ≥ ⌈L/2⌉ ≈ (η/8) q log q`, so `c = η/16` conservatively.
**No `η` is claimed.** And FVE is a *reformulation* of the target with an explicit constant, not a
weakening — `Pr(N=0) > 0` is exactly "a gap exists".

**The calibration, which is why this is worth recording.** At `q = 17` (`v = 307` prime, `Γ_max = 91` at
`u = 15`), with the cut fixed and no start averaging, the best fold certificate over `90 ≤ n ≤ 115` is
**36** — a factor 2.5 short at the first prime period where the route can be tested at all.

**The obstruction, reached independently of m4's.** Order three: the `(v,k,1)` axiom gives each difference
one pair (so order two closes), while `(N)_3` needs the joint folded spans and cut signs of *triangles*,
which neither the axiom nor the flat Fourier magnitudes `|D̂(s)|² = q` can see. Same wall, different door.

### §24 addendum: the third prime-`v` companion, and S1 at `c = 1` for every prime `v < 500` (`smx33c7rz` m3, verified)

**The reduction (elementary, exact).** For `uD` to miss the *initial* window `J_R = {1,…,R−1}` we need
`u ∉ J_R·(D*)^{-1}`, since `ud = j ⟺ u = j d^{-1}`. So a good multiplier exists exactly when
`J_R(D^*)^{-1} ≠ F_v^*` — criterion (NC) — and because `HD^* = D^*` for `H = ⟨p⟩` of order `3m`, the whole
test lives in `G = F_v^*/H` of order `(v−1)/(3m)`, whose `N` elements are exactly the distinct unit images.
(NC) is *sufficient*, not necessary: its failure would not exclude voids in other translated windows.

**The prime-`q` orbit count.** If `q` is prime and `v` is prime, then `q ≡ 2 mod 3`, and
`v − (q−1)(q+2) = 3` gives `gcd(q−1, v) = gcd(q−1, 3) = 1`, so no nonzero point is fixed by `q`; and
`0 ∉ D` because `D*` would otherwise be `q` points split into 3-orbits with `3 ∤ q`. Hence `D` is exactly
`(q+1)/3` free `H`-orbits. Verified at `q = 293`: `{3: 98}`, and `q = 383`: `{3: 128}`.

**The finite result worth keeping.** At `R = q ln q` exactly, the *initial* window is already void for a
positive number of distinct images at every prime-`v` case below 500:

| `q` | `v` | images | `R/(q ln q)` | void initial-window cosets | `Γ_max` |
|---:|---:|---:|---:|---:|---:|
| 293 | 86143 | 28714 | 1.000 | **96** | 4648 |
| 383 | 147073 | 49024 | 1.000 | **112** | 5627 |

and the same pattern down the list (6 at `q = 17`, 14 at 41, 25 at 89, 59 at 167, 70 at 173). So **`S1` at
`c ≈ 1` is now verified for every prime-`v` `q < 500` using the simplest possible window** — no translation
search, no averaging over images. That is a stronger finite statement than "some window works", and it is
what the prime-`v` class actually rests on empirically. `Γ_max/(q ln q)` is 2.79 at `q = 293` and 2.47 at
`q = 383`, so the per-image maximum sits far above the per-image minimum (`0.6262`), as it must.

**Three routes, one wall.** m4 (polynomial/Nullstellensatz), m7 (interval folds) and m3 (cyclotomic
quotient, Bonferroni to order `O(log q)`) each reduce the prime-`v` companion to the same missing input:
**joint third-order (triangle) data at logarithmic order**. No route supplies it, and the `(v,k,1)` axiom
plus the flat Fourier magnitudes `|D̂(s)|² = q` provably cannot. That three-way agreement is now the
strongest statement in the record about what is missing, and it should be quoted instead of the older,
vaguer "the finite-field structure must be used".

### §25. What is actually missing, named five times over (`smx33c7rz`, judged)

Five accepted directions reached the same missing input by five different routes. This is the most
informative thing the lane has produced, and it should replace the older vague "the finite-field structure
must be used".

| route | member | the missing input, in its own language |
|---|---|---|
| trace products / Nullstellensatz | m4 | `∏_{j<r} Tr(zU^j) ≢ 0` mod `(X^q−X, Y^q−Y, Z^q−Z)`: a nonvanishing witness |
| interval folds | m7 | `Pr(N=0) > 0` at `L ≈ η n log q/k`: the third factorial moment |
| cyclotomic quotient | m3 | `π(J_R)A⁻¹ ≠ G`, i.e. Bonferroni `B_T > 0` at odd `T = O(log q)`: joint moments to order `log q` |
| projected autocorrelation | m8 | **`A_n(t) = 3` for all `t ≠ 0`** (equivalently `|n̂(b)|² = q`), and whether it *suffices* |
| discriminants / degree | m6 | log-discriminant is exactly `log v` for every unit image, so no discriminant argument can see gaps |

**The sharpest of the five is m8's**, because it is stated as an identity that the real Singer projections
satisfy unconditionally and that a counterexample can fail:

$$\sum_a n_a^2 = q+3, \qquad A_n(t) = \sum_a n_a n_{a+t} = 3 \quad\text{for every } t \ne 0 \bmod d .$$

Both verified by me on six real Singer cases (`q = 4, 7, 16, 19, 25, 37`): the off-diagonal value set is
literally `{3}`, and Fourier inversion gives `A_n(t) = ((q+1)² − q)/d = v/d = 3` ✓. So condition (1) is a
*consequence* of the Singer property, available to any proof, and the question is whether it suffices.

**m8's no-go shows the axioms do not suffice.** Rebuilt from its layer definition
(`S = {0} ∪ ⋃_f {d/f · y : gcd(y,f) = 1}`) and verified exactly:

| `q` | `d` | `Σφ(f)` | `|S|` | `Σn²` | `cyc_d(S)` | vs `q/2` |
|---|---|---|---|---|---|---|
| 1369 | 625177 | 1368 = q−1 | 1369 = q | 1372 = q+3 | 938 | above |
| 2557 | 2180269 | 2556 = q−1 | 2557 = q | 2560 = q+3 | **1261** | **below** (1278.5) |

Both have the correct support size, one double class, the correct Lemma A moment, and are invariant under
*every* unit — a strictly stronger hypothesis than the Singer projections satisfy — yet have max gap `O(q)`.
They fail only `A_n(t) = 3`. So the axioms plus Frobenius invariance cannot give a logarithmic gap, and
**the open question of this lane is now exactly: does `A_n(t) = 3` for `t ≠ 0`, together with the occupancy
data, force a gap `≥ c q ln q`?** That is a clean, self-contained question about a set `S ⊂ Z_d` with `|S| = q`,
one double class, and flat off-diagonal autocorrelation — no difference sets, no primes, no prime powers.

**m6's exact qualifications, verified.** At `q = 19`, `d = 127`, the good starts (starts `a ∈ Z_d` whose
projected `L`-window some unit image misses) are exactly `{20, 81}` at `L = 27` and **none** at `L = 28` — the
gcd criterion reproduces the `27 → 28` transition exactly. At `q = 16`, `d = 91`, window class `{78}`: exactly
**36** multipliers in `(Z/91)^*` are bad, against the naive union bound `|I||S| = 16` — the nonunit-kernel
correction, and a genuine failure of the union-bound intuition. *(Convention: m6 calls these "bad units"; they
are multipliers in `(Z/d)^*`, and the count over units mod `v` is `72` because the kernel of
`(Z/273)^* → (Z/91)^*` has order 2. `π_d(uD) = (u mod d)·π_d(D)` depends only on `u mod d`, so the reduced
count is the right one for a projected question.)*

### §25 addendum: the 3-AP development unifies the projection, and gives the prime case a divisor-free handle

`smx33c7rz` m2, verified on every unit.

**The identity.** For `E = uD` and `U = E ∪ (E+d) ∪ (E+2d)` with `d = v/3`:

$$\Gamma(U) \;=\; \operatorname{cyc}_d\big(\pi_d(E)\big), \qquad |U| = 3q .$$

Verified for **all 252 units** at `q = 19` (`v = 381`, `d = 127`), no exceptions. `U` is `π_d`-saturated —
`Z_v` splits into `d` blocks of 3, each a copy of `π_d(E)` — so its gaps *are* the projected gaps. This
recovers the projection quantity of §24 from a different direction, and it explains why that quantity is
what it is: the projection bound is the gap bound for a 3-AP-developed set.

**The prime-`v` handle, which needs no divisor.** For prime `v` take `t = ⌊v/3⌋` and
`U = E ∪ (E+t) ∪ (E+2t)`. Containment `E ⊂ U` gives `Γ(E) ≥ Γ(U)` for free, so a bound on the *structured*
union transfers to `E` — with no divisor, which is exactly what the prime case lacked. The essential
separation is also proved: a small offset collapses, `Γ(E ∪ (E+1)) ≥ Γ(E) − 1`, so `{0, t, 2t}` with
`t ≈ v/3` is the right shape and a unit shift is not.

**Its price, measured, and it must be quoted with the device.** At `q = 17` (`v = 307` prime, `t = 102`):

| quantity | value | as `× q ln q` |
|---|---|---|
| `max_u Γ(E)` | **91** (at `u = 15`) | 1.89 |
| `max_u Γ(U)` | **31** | **0.644** |
| median `Γ(U)/Γ(E)` over all 306 units | 0.362 | — |

So STG would give a companion constant near `0.6`, not near `1.9`. That is still better than the `0.428`
the composite half delivers, so it is worth attacking — but anyone aiming at it should aim at `0.6`, and
should know the device throws away two thirds of the object it certifies.

*Wording to keep: `ESTG_c` **suffices** for Target 1 (`Γ(U) ≤ Γ(E)`), and it is *exactly* the projection
bound when `d | v` — it is not an equivalent reformulation of Target 1.*

## 26. `smx33c7rz` closed: 7 accepted, 1 abandoned, 0 rejected — and the answer to the two questions asked

Asked for: (Target 1) prove `M(q) ≥ c q ln q` uniformly on `q ≡ 1 mod 3`; (Target 2) sketch a companion for
prime `v`.

**Target 1 was not proved. Nothing came close to a uniform constant, and the reason is now documented
rather than suspected.** What was produced instead:

* **m8 proved the axioms are insufficient.** With the correct support size, one double class, the exact
  Lemma A moment `Σn² = q+3`, and invariance under *every* unit — strictly more than a Singer projection
  satisfies — a support can still have `cyc_d = O(q)`. Verified at `q = 1369` (gap 938) and `q = 2557`
  (gap 1261 < q/2). Only the flat off-diagonal autocorrelation fails.
* **m8 also isolated the input that does the work**: `A_n(t) = 3` for every `t ≠ 0 mod d`, equivalently
  `|n̂(b)|² = q`, which the real Singer projections satisfy unconditionally (verified on six cases, off-
  diagonal value set literally `{3}`). This makes the lane's open problem self-contained — a `q`-element
  subset of `Z_d` with one double class and flat autocorrelation: must it have a gap `≥ c q ln q`? No
  difference sets, no prime powers, no fields.
* **m2 explained why the projection quantity is the right one**: for `U = E ∪ (E+d) ∪ (E+2d)`,
  `Γ(U) = cyc_d(π_d(E))` exactly, verified on all 252 units at `q = 19`. `U` is `π_d`-saturated.
* **Three lanes were abandoned with quantitative reasons**, which is worth as much: m5 found that the
  Rédei/polynomial-method certificate is the general Shakan linear-gap argument and that at
  `L = Θ(q log q)` its remainder degrees lose all leverage; m1 (d6) found a concrete counterexample at
  `q = 19, L = 27` to the inference "small variance ratio implies vacancy"; m2 (d1) found no distributional
  bound from the multiplicative energies.

**Target 2 was delivered four times over, by four different devices.** All are sketches with named
sub-problems and proved first obstructions, none claims a bound:

| member | device | reduction | obstruction |
|---|---|---|---|
| m4 | trace products | `∏_{j<r} Tr(zU^j) ≢ 0` mod the Nullstellensatz ideal | generic pencils and the first two incidence moments give `O(q)` |
| m7 | interval folds, `n ∤ v` | `Pr(N=0) > 0` at `L ≈ η n log q/k` | third factorial moment; measured price 36 vs 91 at `q = 17` |
| m3 | cyclotomic quotient `F_v*/⟨p⟩` | `π(J_R)A⁻¹ ≠ G` / Bonferroni at odd `T = O(log q)` | joint moments to order `log q` |
| m2 | 3-AP development | `Γ(E) ≥ Γ(U)` with `t = ⌊v/3⌋`, **no divisor needed** | measured price 0.644 vs 1.89 `q ln q` at `q = 17` |
| m1 | blocking sets / Bézout | covering number `τ = O(log q)` | **proved**: blocking sets of size `mq − C(m,2)` exist (12 points block all 31 lines of `PG(2,5)`) |

**And the prime-`v` class is now empirically settled at `c = 1` even though it is not proved:** the initial
window `[0, q ln q)` is void for a positive number of images at **every** prime-`v` `q < 500` (6 at `q = 17`,
96 at `293`, 112 at `383`), verified by me at the two largest. So for exactly the class the divisor method
cannot reach, the statement holds at constant 1 with the crudest possible witness.

**The honest total.** No uniform `c`; five independent routes agreeing on one missing input (third-order
joint data at logarithmic order); one clean self-contained open question; the prime case verified but not
proved; and a measured price on every device that does work. That is a map, not a theorem — and it is a
better map than the lane had.

## 27. `smx3fol7a` closed: **the `3/2` ceiling is withdrawn**, and three routes are closed (`smx3fol7a`, 5 accepted)

**This section supersedes every statement in §1–26 that treats `3/2` as the wall.** The sections stand as
statements about the multiplicity-only relaxation; the conclusion drawn from them does not.

**The withdrawal.** An external 35-page review, attached by the owner, proves a strict improvement
`lim inf G/μ ≥ 3/2 + ε`. It is right. Sums of 2–5 consecutive gaps are also ordered differences of support
points and compete for the same per-distance capacity `n`, so imposing them forces the improvement. The chain:
rescale by `μ` and take a stationary limit `X_i ∈ [0,3/2]`, `EX = 1`; block capacity `ν_1+⋯+ν_h ≤ Leb` for
`h ≤ 5`; induction gives `ν_r = Unif[r−1/2,r+1/2]`; then `0 ≤ E|Σ_{j=0}^{5}Z_j|² = 6 − 20/π < 0`. Record and
the independent certification of its two weakest steps: [`CORRECTION_3HALVES.md`](CORRECTION_3HALVES.md).

**Why the lane did not see it, in one line.** Every route in §1–26 used the same relaxation — gap
multiplicities, equivalently `λ = 1`, equivalently the projected correlation — so the agreement of five
routes was agreement about a weakened object. Saying it again because it is the sixth instance in this
project: **agreement between methods counts for nothing if the methods are all looking at the same weakened
object.**

**New, and each checked against my own code rather than the member's:**

| | |
|---|---|
| effective | `M_d > (3/2+δ)d/s`, `δ = 10⁻⁷¹`, for `q ≥ 24n/δ` (`q ≥ 72×10⁷¹` at `n=3`); probed: `2×10⁻⁷¹` fails. `δ ~ 10⁻⁵¹` available with the full margin |
| six terms forced | optimal `λ = 2x*`, `tan x* = x*`, `c_min = cos x* = −0.2172336`; energies `(h+1)(1+h c_min)`; `h ≤ 4` cannot contradict; no `ε` from longer `h` without quantitative stability |
| tops out at 2 | `T_n = n + U + ε_n`: stationary, mean `1`, gaps in `[0,2]`, block laws tiling Lebesgue for every `h`; so capacity alone cannot force an unbounded gap |
| residual = gap excess | lines disjoint from `S_u(r)`: `n·E_u(r)`; `b(S_u(r)) = nr(q+1) − v + n·E_u(r)`; `χ_A(q) = (q−1)nE_u(r)` — the blocking-set target **is** "some gap exceeds `r`" |
| support moments closed | unit-dependent (`18` vs `20`, `q=7,d=19`) but capacity-only quadratics certify at most `d/s + 1 + o(1)`, ratio `→ 1 < 3/2` |
| size-only geometry stops at the question | BB Szönyi–Weiner Thm 3.5 needs `|B| ≤ 3(q+1)/2 − β`; a projective triangle attains `3(q+1)/2` |

**Closed in the negative, so do not reopen:** the support-level second moment as a route to `3/2`+ (m8);
finite geometry as a *reduction* of the residual (m3 — it is an identity); size/stability theorems above
`3(q+1)/2` (m6, d10); direct counterexample sequences to the `3/2+ε` theorem under its capacity hypothesis
(d6, d7 — no such sequence exists, by the accepted capacity audit); a longer exponential horizon as a source
of `ε` (m1).

**Still open, and now the whole of it:** a quantitative stability estimate at `L = 3/2 + δ`; the `ln k`
(third-order joint data at multiplicative ratios); the multiplicative-covering dual with overlap control; and
the floor `√(ab) ≥ 2√2/3` in the other lane, untouched by all of this.

Files and replays: [`SWARM_smx3fol7a.md`](SWARM_smx3fol7a.md).
