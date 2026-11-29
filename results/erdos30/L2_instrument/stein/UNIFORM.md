# The Stein cost is a variance ratio: what "uniform in q" actually has to prove

**Status.** The identity in §1 is an exact observation on the full saved table (`stein_gaps_results.json`,
375 thresholds, all 32 Singer groups `q ≤ 81`) and is *not* proved in general. §3 states the resulting
target exactly. Written 29 Nov, for the second half of the ask "push the polynomial degree until the LP
stops certifying, and set a reciprocal cross-review on the Stein bound going uniform".

## 1. On the saved table, `B*` is exactly `1 − Var(W)/λ`

`B*` is the size-bias cost of `W_r` = #{circular gaps ≥ r}, `λ_r = E W_r`, from `REPORT.md` (2):

$$B_r^\* \;=\; \sum_{j\ge0}\Big|\Pr(W_r\le j-1) - \frac1{\lambda_r}\sum_{w\le j} w\Pr(W_r=w)\Big|.$$

Comparing it with the saved exact fractions row by row:

* **259 of the 269 rows with `λ_r > 0` satisfy `B* = 1 − Var(W_r)/λ_r` exactly** (rational equality, not
  a fit).
* The other 10 satisfy `B* > 1 − Var(W_r)/λ_r`; the largest excess is at `(q,r) = (71,72)`:
  `B* = 231565/270084` against `1 − Var/λ = 231359/270084`, a difference of `103/135042`.
* No row has `B* < 1 − Var/λ`, consistent with `B* ≥ |1 − Var/λ|` (from `|EW^s − E(W+1)| = |1 − Var/λ|`,
  and `W₁ ≥` the mean difference).

So to the accuracy the table can see,

$$\boxed{\ \Pr(\Gamma \ge r) \;\ge\; \big(1-e^{-\lambda_r}\big)\,\frac{\operatorname{Var}(W_r)}{\lambda_r}\ }$$

and **the Stein lane's uniformity question is not about the coupling at all — it is the single question:
is `Var(W_r)/λ_r` bounded below, uniformly in `q`, at the thresholds of interest?**

## 2. What the table says about that ratio

Measured `(λ_r, Var/λ_r, B*)` at the four threshold families `r ≈ c·k log k`:

| family | `λ_r` | `Var/λ` | `B*` |
|---|---|---|---|
| `c = 0.5` | 4.2 → 8.9 across `q = 16…81` | 0.11 → 0.28, **no trend** | 0.72–0.94 |
| `c = 1.0` | 0.67 → 0.99 | 0.33 → 0.63 | 0.37–0.75 |
| `c = 1.5` | 0.05 → 0.20 | 0.83 → 0.95 | 0.05–0.20 |
| `c = 2.0` | 0.001 → 0.014 | 0.99 | 0.002–0.014 |

Two things follow, and they point opposite ways:

* **The bound is nowhere vacuous on the table**: `B* < 1` on all 269 rows and `Var/λ ≥ 0.11`, so
  `Pr(Γ ≥ r) ≥ (1−e^{−λ})·0.11 > 0` everywhere the mean is positive.
* **`Var/λ` does not decay with `q` at fixed `c ≤ 1`** over the two decades of `v` available
  (`0.22, 0.23, 0.21, 0.23, 0.24, 0.24, 0.25, 0.26, 0.28, 0.26, 0.28, 0.24, 0.28` at `c = 0.5`,
  `q = 41…81`). A uniform lower bound is therefore *not* contradicted by anything measured.

## 3. The exact target, and its one weakness

**Target (correct form).** Prove `Var(W_r) ≥ δ λ_r` for all Singer `q` and all `r` with `λ_r ≥ λ_0`,
with `δ > 0` independent of `q`. Then `Pr(Γ ≥ r) ≥ (1−e^{−λ_0})·δ` for every such `q`, and at
`r = c q log q` with `c < 1` the fraction of good multipliers is bounded below by a constant — the
"fraction" form of the log law, with no appeal to the full gap law.

**The weakness.** `Var(W) ≥ λ` is false in general and `Var(W) ≥ δλ` needs the covariances between the
gap indicators not to be too negative. `Var(W_r) = λ_r + Σ_{i≠j} Cov(1_{g_i≥r}, 1_{g_j≥r})`, so this is a
statement about *pairs of long gaps*, which is exactly the pairwise-dependence object already computed for
`K = ⟨p,−1⟩` and found favourable in sign. Note the direction: the previous rounds needed the sign for an
*upper* bound on bad pairs; here the same covariances appear with the opposite sign, so a favourable
(cov ≤ 0) pairwise estimate works *against* this target. That is a real tension, not an oversight:
`Var/λ ≤ 1` (negative dependence) caps the bound, and `Var/λ ≥ δ` floors it, and both have to hold.

**A cheap general floor that is not circular.** From Cauchy–Schwarz on the event `{W ≥ 1}`,
`E[W²] ≥ λ²/\Pr(W≥1)`, hence

$$\frac{\operatorname{Var}(W)}{\lambda} \;\ge\; \lambda\cdot\frac{1-p}{p},\qquad p=\Pr(W\ge1).$$

That is only useful when `p` is bounded away from 1, which is the opposite regime to the one the theorem
wants (`p → 1` at the target thresholds). **So no argument of this shape can give the floor**; the floor
has to come from the gap-indicator covariances themselves, and that is where the lane should be judged.

## 4. The circularity question, answered

`REPORT.md` notes that `λ_r > 0` already implies that some unit has a gap `≥ r`, so the *mean* part of
Stein's input is as strong as the existence conclusion. That is correct and it is why the bound cannot
manufacture a group-maximum statement. It does **not** block the *fraction* statement: with
`Pr ≥ (1−e^{−λ})Var/λ` there are two independent factors, and `λ → ∞` at the target thresholds makes the
first factor 1 while the second is a variance ratio that has nothing to do with the mean. The lane is
therefore alive, but only in the fraction form, and only through §3's floor.
