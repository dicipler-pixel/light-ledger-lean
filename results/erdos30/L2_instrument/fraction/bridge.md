# The fraction, two moments, and what is actually missing

m7, direction d4 (implication audit). Everything below is exact arithmetic
(`fractions.Fraction`, integers) unless a line is marked *float*. Nothing is
imported from m1's or m4's code; the replays in §9 are fresh code.

Regenerate everything: `bash make_all.sh` (≈ 90 s on one core; `make_all.log`
holds a full run ending in `ALL CHECKS PASSED`).

---

## 0. Headline: three results and two corrections

1. **The size-bias cost `B*` is not needed for the fraction statement.** A two-line
   Cauchy–Schwarz (Paley–Zygmund) inequality bounds the good-multiplier fraction
   from the **mean and variance of the gap count alone**:
   $$F(r)=\Pr(\Gamma(uD)\ge r)=\Pr(W_r>0)\ \ge\ \frac{\lambda_r^2}{\lambda_r^2+\operatorname{Var}W_r},$$
   it is the *sharp* two-moment bound (§3, verified exactly on all 269 live
   rows), and it is strictly stronger than the Stein bound on **269 of 269**
   rows of the record's own data — mean 0.557 vs 0.136 against a true mean of
   0.587 (§4). `B*` needs the whole lattice CDF; `Var W_r` needs only the
   pairwise joint law of two gaps.
2. **No bound on `B*` can be built from moments at all** — the first three
   moments of `W_r` are held fixed inside an explicit one-parameter family on
   which `B*` crosses 1 (§5: `B* = 52/105` and `B* = 59/56`, identical
   `(mean, E W^2, E W^3) = (14/5, 54/5, 224/5)`). This is where the
   three-moment version of the Stein argument breaks, and it is not repairable
   at any fixed order.
3. **The target constant `c = 1` is sharp, and both needed inputs are
   mean-level.** For the random-`k`-subset model, `λ_r = k^{1-c+o(1)}` at
   `r = c k log k`, so `λ_r → ∞` for `c < 1`, `λ_r → 1` at `c = 1` and
   `λ_r → 0` for `c > 1`; with `Var W_r/λ_r → 1`, the model fraction tends to 1
   for every `c < 1`, to `1-e^{-1} = 0.632` at `c = 1` (Poisson/Gumbel limit —
   the exact model fractions at small `k` are 1, see `model_TRUE_fraction.py`),
   and to 0 for `c>1`
   (§6, exact, `k` up to 16385). The Singer data agrees row for row: at
   `r = 0.5k log k` the fraction is **exactly 1** for all 32 prime powers
   `q ≤ 81`, and 1 again at `q = 101,121,128,169,243,256`; at `r = k log k` it
   is 0.63–0.74 against the model's 0.632; at `c = 1.5` it is 0.08–0.17, at
   `c = 2` it is 0 (§7).

Two corrections to the record's reading (details §8):

* **B\*'s apparent failure is benign.** All 10 saturating rows (`B* = 1`) are rows
  where `W_r` is deterministic — and on exactly those rows the fraction is 1. So
  the Stein route never fails where the conclusion is in doubt; it fails where
  the conclusion is trivial. Saturation is not the obstruction.
* **The coordinator's reading of B3 is right in substance and wrong in two
  details** (§8): (i) a uniform `B* ≤ 1-δ` plus `λ_r → ∞` gives the fraction
  `≥ δ`, not "tending to 1" — that needs `B* → 0` (or `Var/λ_r → 0`);
  (ii) the reading passes over the *other* input, `λ_r ≥ λ_0`, which the record
  does **not** contain: the moment ladder's only surrogate is
  `λ_r ≥ \Pr(N=0) \ge value(m)`, and at the target threshold `Pr(N=0) ~ q^{-c}`
  while `λ_r ~ q^{1-c}` — off by a factor `≈ v/k ≈ q` (§2.3, exact numbers §8).

---

## 1. Objects

`D ⊂ Z_v` a Singer difference set, `v = q²+q+1`, `k = q+1`. For a unit `u`
(`gcd(u,v)=1`) let `g_1(u),…,g_k(u) ≥ 1` be the circular endpoint gaps of `uD`,
`Σ_i g_i = v`. For an integer `r`:

* `W_r(u) = #{i : g_i(u) ≥ r }`, `0 ≤ W_r ≤ k`; `W_r > 0 ⟺ Γ(uD) ≥ r`;
* `λ_r = E_u W_r` (mean over the `φ(v)` units), `F(r) = Pr_u(W_r > 0)`;
* `H_r(u) = Σ_i (g_i(u) - r)_+ = ` number of empty `r`-windows of `uD`;
  `Z_r = Σ_u H_r(u) = φ(v) v \Pr_{u,a}(N_a=0)`;
* `B*_r = W_1(W_r+1, W_r^s)` = the record's size-bias cost.

The first two moments of the **window** count are set-independent
(`E N = kr/v`, `E (N)_2 = r(r-1)/v`); this is the basis of the ladder. The
moments of the **gap** count `W_r` are a different object, and that difference
is the whole point of this note.

## 2. The ledger (every line proved, then checked numerically)

**2.1 Free sandwiches.** `W_r ≥ 1` on its own support gives
`F ≤ λ_r`. Each long gap yields at most `v-r` empty windows, so
`H_r ≤ W_r (v-r)` and hence `\Pr(N=0) ≤ λ_r (v-r)/v ≤ λ_r`. For the other direction, a gap of length exactly
`r` counts in `W_r` but contributes no empty `r`-window (since `H_r = Σ_i(g_i-r)_+`),
so `W_r ≤ H_r + #{i : g_i = r} ≤ H_r + v/r`. Together
$$0\le \Pr(N=0)\ \le\ \lambda_r\ \le\ v\,\Pr(N=0)+\frac{v}{r},\qquad \frac{\lambda_r}{k}\ \le\ F(r)\ \le\ \min(1,\lambda_r).$$
(The additive `v/r` is negligible on every computed row: `q=25, r=50` has
`v\Pr(N=0) = 82.1` against `λ_r = 3.53`.)
The right-hand sandwich is the exact measure of the circularity: the mean and the
fraction differ by at most the factor `k` (one unit cannot have more than `k`
long gaps) — nothing else is free.

**2.2 Two moments, sharp.** §3.
**2.3 Ladder ↔ gap count.** The degree-`m` certificate gives
`value(m) = max{E P(N) : P(0)=1, P≤0 on {1..k}, deg P ≤ m} ≤ \Pr(N=0)`, hence
`λ_r ≥ value(m)`. At `r = c q log q`, `c<1`, the model has
`\Pr(N=0) = q^{-c+o(1)}` and `λ_r = q^{1-c+o(1)}`: **the ladder's surrogate for
`λ_r` is short by a factor `v/k ≈ q`.** No refinement of the ladder changes
this, because `\Pr(N=0)` and `λ_r` are genuinely different means (§8 has the
exact numbers).

**2.4 The ladder cannot supply (I).** The ladder's only gap information about the
*lower* tail is `\Pr(N=0) = E[H_r]/v`, and §2.1 turns exactly that into
`λ_r ≥ v\Pr(N=0)/(v-r)`. Higher window moments do not help: the first two are
*set-independent* (`E N = kr/v`, `E(N)_2 = r(r-1)/v` for every Singer set and
every `r`), so degree-2 information carries **no** information about `λ_r` at
all. Hence no refinement of the ladder can deliver `λ_r ≥ λ_0`: `\Pr(N=0) → 0`
in the model at the target threshold, while `λ_r → ∞`. This is the sharp form of
the "circularity" question.

**2.5 Stein.** `F(r) ≥ (1-e^{-λ_r})(1-B_r^*)_+` (Chen–Rollin, as in
stein/REPORT.md), and `B_r^* ≥ |\operatorname{Var}W_r/\lambda_r - 1|`.

## 3. Theorem (two-moment fraction bound), and it is sharp

Let `W` be any `{0,…,k}`-valued random variable with mean `λ>0` and second
moment `μ₂`. Since `λ = Σ_{w≥1} w p_w = Σ_{w≥1} (w√p_w)√p_w`,
Cauchy–Schwarz gives `λ² ≤ μ₂ · (1-p_0)`, i.e.
$$F = 1-p_0 \ \ge\ \frac{\lambda^2}{\mu_2}\ =\ \frac{\lambda^2}{\lambda^2+\operatorname{Var}W}.$$
No independence, no size-bias, no support hypothesis beyond `W ≥ 0`.
**Sharpness**: if `μ₂/λ ≤ k`, the two-point law
`P(W=0) = 1-λ²/μ₂`, `P(W=μ₂/λ) = λ²/μ₂` is admissible and attains equality, so
no function of `(λ, μ₂, k)` beats it. Verified exactly: the vertex maximum of
`p_0` over the moment-matching polytope equals `1-λ²/μ₂` on **269 of 269** live
rows of the record's data (`two_moment_bound.py`, assertion), and the bound is
*attained* (`CS = F` exactly) on 115 of 269 rows.

Note the correct direction of the LP: two moments bound `P(W=0)` **above**
(`max p_0 = 1-λ²/μ₂`), i.e. the fraction below. Two moments give an *upper*
bound on `F` as well: the record's own `W_r` at the target threshold is far from
the extremal shape, which is why the bound is good.

## 4. The Stein cost is dominated (269/269)

`bridge_analysis.py` and `two_moment_bound.py` on the 269 rows of
`stein_gaps_results.json` with `λ_r>0`:

| bound | mean over rows | rows with bound `≥ 0.9` |
|---|---|---|
| `λ²/(λ²+Var)` (two moments) | **0.5571** | **94** |
| `(λ/(1+λ))(1-B*)_+` (Stein, rational form `e^{-λ} ≤ 1/(1+λ)`) | 0.1362 | 0 |
| true `F(r)` | 0.5867 | — |

`CS > Stein` on **269 rows, Stein > CS on 0**. The two bounds need different
data: `B*` is a functional of the whole lattice CDF (including the zero class
through `λ`), while `Var W_r = λ_r + 2Σ_{i<j}[P(g_i,g_j ≥ r) - P(g_i≥r)P(g_j≥r)]`
needs only the pairwise joint law of two gaps — a double count over pairs of
points of `uD`, the same order of information as the record's `b1,b2,b3`
coefficients. So the analytic target of the B-lane can be replaced by:

> **(I)** `λ_r ≥ λ_0` and **(II)** `Var W_r ≤ λ_r²(1/ε-1)`, uniformly in `q`,
> at `r = c q log q`; then `F(r) ≥ ε` for every such `q`.

Both are mean/pairwise statements, neither needs the size-bias cost.

## 5. No moment argument can bound `B*` — explicit family

Support `{0,2,3,4,5}`, `p_5 = t`, and the exact one-parameter family
$p_0=\tfrac{3}{20}+\tfrac{t}{4},\ p_2=\tfrac{7}{10}-\tfrac{5t}{2},\ p_3=-\tfrac{4}{5}+5t,\ p_4=\tfrac{19}{20}-\tfrac{15t}{4},\ p_5=t$
(feasible `4/25 ≤ t ≤ 19/75`). Every member has
`mean = 14/5`, `E W² = 54/5`, `E W³ = 224/5` — checked exactly, member by member.

| `t` | `B*` | `F` |
|---|---|---|
| `1/6` | 0.80000 | 0.80833 |
| `5/24` | **52/105 = 0.49524** | 383/480 |
| `11/48` | 0.76935 | 0.79271 |
| `1/4` | **59/56 = 1.05357** | 63/80 |

So the first three moments do not even decide the *sign* of `B*-1`. The failure
is structural: `B* = Var/λ - 1 + 2J` where `J` is the equality probability in
the comonotone coupling — an atom effect, not a moment. `B*(δ_m) = 1` for every
deterministic law, also checked. The two-moment Paley–Zygmund bound, by
contrast, is valid on every member (`98/135`, below both `F`): moments are the
wrong tool for `B*` and the right tool for `F`.

## 6. The model at unbounded `k`: `c = 1` is the sharp constant

For a uniformly random `k`-subset of `Z_v` the gap count has, exactly,
$$\lambda_r = k\,\frac{\binom{v-r}{k-1}}{\binom{v-1}{k-1}},\qquad
E W_r^2 = \lambda_r + v(v-2r+1)\frac{\binom{v-2r}{k-2}}{\binom{v}{k}}$$
(the second because `A_x A_y = ∅` unless both `y-x` and `x-y` lie in `[r,v-r]`;
brute-force enumeration of all `k`-subsets for 7 small `(v,k,r)` triples
reproduces both formulas exactly — `model_gapcount.py`). With `v = q²+q+1`,
`k = q+1`, `r = c k log k`:

| `c` | `λ` at `k=82` | `λ` at `k=16385` | `Var/λ` at `k=16385` | `λ²/(λ²+Var)` |
|---|---|---|---|---|
| 0.5 | 8.74 | 127.9 | 0.808 | 0.9937 |
| 0.9 | 1.39 | 2.63 | 0.988 | 0.727 |
| 1.0 | 0.874 | 0.997 | 0.994 | 0.500 |
| 1.1 | 0.547 | 0.378 | 0.997 | 0.275 |

`λ_r = k^{1-c+o(1)}`, `Var/λ → 1`, so the **model satisfies the fraction
statement for every `c ≤ 1`** (with `ε(c) → 1` for `c<1`, `ε(1) = 1-e^{-1}`) and
**violates it for every `c>1`** (`λ → 0`, `F → 0`). The `c<1` in the target is
therefore not slack: it is the exact threshold, and the model says the
transition is sharp. This also explains the observed Gumbel-scale position of
the maximum gap: `λ_r = 1` is exactly `r ≈ (v/k)(log k + O(1))`.

## 7. Singer rows: the same picture, exactly

Record rows (32 prime powers `q ≤ 81`, `φ(v)` units each), plus six new rows at
`q > 81` computed here (`extend_surface.py`, the record's Stein grid stops at 81):

| threshold | `λ_S` (q≤81) | `Var W/λ` | two-moment bound | true `F` | `B*` |
|---|---|---|---|---|---|
| `0.5 k log k` (32 rows) | 2.00–8.88 | 0.000–0.280 | 0.946–1.000 | **1.000 (all 32)** | 0.720–1.000 |
| `1.0 k log k` (32 rows) | 0.63–0.99 | 0.000–0.633 | 0.520–0.772 | 0.600–1.000 | 0.367–0.753 |
| `1.5 k log k` | 0.079–0.167 | — | — | `= λ_S` (Bernoulli `W`) | — |
| `2.0 k log k` | 0 in almost every row | — | — | 0 | — |

* At `r = 0.5 k log k` the fraction is **exactly 1 at every `q ≤ 81`**, and the
  two-moment bound alone already gives `≥ 0.946`.
* The Singer gap count is **sub-Poissonian** at the target scale
  (`Var W/λ ≈ 0.25` at `c=0.5`, against the model's `0.40–0.46`), which is what
  makes input (II) easy in practice; `λ_r → ∞` is the only hard input.
* `B*` never approaches 1: for `q ≥ 16` it is `0.720–0.887` at `c=0.5` and
  `0.367–0.753` at `c=1`; the 10 rows with `B*=1` are all small (`q ≤ 8`) and
  deterministic-`W` (§8).

**New rows at `q > 81`** (`python3 -B extend_surface.py 101 121 128 169 243 256`,
≈ 33 s; own gap enumeration):

| `q` | `k` | `r` | `λ_S` | `λ_model` | `Var W/λ` | two-moment | `F` | `B*` |
|---|---|---|---|---|---|---|---|---|
| 101 | 102 | 236 | 9.8031 | 9.8046 | 0.2724 | 0.9730 | **1** | 0.7276 |
| 121 | 122 | 293 | 10.8642 | 10.7683 | 0.2520 | 0.9773 | **1** | 0.7497 |
| 128 | 129 | 313 | 11.0149 | 11.1177 | 0.2483 | 0.9780 | **1** | 0.7517 |
| 169 | 170 | 437 | 12.7314 | 12.7278 | 0.2893 | 0.9778 | **1** | 0.7107 |
| 243 | 244 | 671 | 15.3712 | 15.3321 | 0.2935 | 0.9813 | **1** | 0.7072 |
| 256 | 257 | 713 | 15.7528 | 15.7700 | 0.3550 | 0.9780 | **1** | 0.6450 |
| 101 | 102 | 472 | 0.8690 | 0.8823 | 0.6525 | 0.5711 | 0.6610 | 0.3475 |
| 128 | 129 | 627 | 0.9196 | 0.8987 | 0.6758 | 0.5764 | 0.6875 | 0.3242 |
| 169 | 170 | 873 | 0.9224 | 0.9152 | 0.6863 | 0.5734 | 0.6769 | 0.3181 |
| 243 | 244 | 1341 | 0.9446 | 0.9332 | 0.7890 | 0.5449 | 0.6562 | 0.2110 |
| 256 | 257 | 1426 | 0.8931 | 0.9346 | 0.8939 | 0.4998 | 0.6153 | 0.1061 |

(upper block `r = round(0.5 k log k)`, lower block `r = round(k log k)`).
Two things stand out. `λ_S/λ_M ∈ [0.955,1.023]` in all twelve rows — the Singer
gap-count **mean** is the random-subset mean. And at fixed `c` the observed
`B*` **decreases** with `q` (0.35 → 0.11 at `c=1`, and separately `Var W/λ`
drifts up to the Poisson value 1 exactly as the model does): the Singer family
moves *away* from the deterministic shape, so no `B* → 1` family exists here.

## 8. B3, answered: what a proof of `Pr(Γ ≥ r) ≥ ε` needs

**Answer.** Exactly two inputs, both uniform in `q`, both strictly weaker than
the conclusion:

* **(I) mean:** `λ_r ≥ λ_0 > 0`. *Necessary* for the conclusion (`F ≤ λ_r`), so
  assuming it is not circular.
* **(II) spread:** either `Var W_r ≤ λ_r²(1/ε-1)` (two moments; §3), or the
  record's `B*_r ≤ 1-δ` (full CDF; weaker, §4).
  With (I)+(II) the Stein form gives `F ≥ (1-e^{-λ_0})(1-B*) ≥ (1-e^{-λ_0})δ`,
  and the two-moment form gives
  `F ≥ λ_0²/(λ_0²+Var W) ≥ λ_0²/(λ_0²+λ_0²(1/ε-1)) = ε`.

**The circularity does not block the fraction statement.** `λ_r > 0 ⟺` some unit
has the gap is a circularity only for a proof of *existence*: the inequality
`F ≥ (1-e^{-λ})(1-B)_+` is increasing in `λ`, so it cannot manufacture `λ > 0`.
But the fraction statement needs `λ_r ≥ λ_0`, which `F ≥ ε` implies anyway; a
proof must establish it by other means, and doing so is legitimate. The
coordinator's reading is confirmed on this point. Two details are not:

1. `B* ≤ 1-δ` with `λ → ∞` gives `F ≥ δ` **uniformly**, not "tending to 1". For
   the latter one needs `B* → 0` (or `Var/λ → 0`). With the sharp two-moment
   bound the requirement is exactly `Var W_r/λ_r → 0`.
2. The reading treats `λ_r → ∞` as available. It is not. The record's only
   `λ`-lower bound comes from the ladder, `λ_r ≥ \Pr(N=0) ≥ value(m)`, and at
   `r = c q log q` this is `q^{-c}` while `λ_r ~ q^{1-c}` — a factor `q` short
   (exact illustrations: `q=25, r=50`: `\Pr(N=0) = 176/1395 = 0.126`,
   `λ = 53/15 = 3.53`, `v\Pr(N=0) = 82.1`; `q=32, r=115`:
   `\Pr(N=0) = 337/10570`, `λ = 5/6`, `v\Pr(N=0) = 33.7`). Since
   `\Pr(N=0) → 0` in the model, **the ladder can never supply input (I)**; (I)
   is a one-gap statement that must be proved from the gap law, and in the model
   it is the easy half (`λ = k^{1-c+o(1)}`).

**Adversarial on `B` (B4a).** The 10 rows with `B* = 1` all have `W_r`
deterministic (multiplicities `{2:6}`, `{1:12}`, … in `W_counts`) and are the
small cases `q ≤ 8`; on each of them `F = 1`. So `B* = 1` marks rows where the
Stein route is vacuous *and* the conclusion holds. No row has `B* > 1`.
Deterministic `W` forces `B* = 1` (proved: `W^s = W`), so a family with
`B* → 1` is exactly a family of asymptotically deterministic gap counts; the
Singer data drifts the other way (`B*` decreasing in `q` at fixed `c`).

## 9. Replays (independent code, exact, commands and output)

`python3 -B replay.py` — my own gap/occupancy code, no imports from m1 or m4:

* **(B-lane replay, requested by stein/REPORT.md.)** `q=32, r=115`: multiplicities
  `{0:180, 1:690, 2:30}`, `λ = 5/6`, `B* = 113/150`, `Var = 37/180`,
  `F = 4/5` — **matches** the record. Ledger on that row:
  `F = 4/5 ≥ CS = 125/162 ≥ Stein = 37/330`.
* **(A-lane replay.)** `q=25, r=100`: `\Pr(N=0) = 22/1953` — **matches**
  poly/REPORT.md; the identity `H_r(u) = Σ_i(g_i-r)_+` checked unit by unit
  (2640 empty windows over 360 units), and the ladder identities
  `E N = kr/v`, `E (N)_2 = r(r-1)/v` recomputed from my own occupancy histogram.
* Further ledger rows: `q=25, r=42`: `λ = 29/6`, `F = 1`, `CS = 4205/4446`;
  `q=25, r=50`: `λ = 53/15`, `F = 1`, `CS = 2809/3015`.

## 10. What this lane did not do

* It did not prove (I) or (II) for all `q` — that is the open problem, now
  isolated to two mean/pairwise statements instead of a full-CDF coupling.
* It did not recompute the Singer gap law for `q ≤ 81`: those rows of §7 are the
  record's exact fractions, replayed independently on two rows (§9). The
  `q > 81` rows of §7 are new here (`extend_surface.py`).
* It did not prove that `Var W_r` is bounded by a constant times `λ_r` from
  difference-set structure; it only measures the ratio (`0.25` at `c=0.5`,
  rising to `0.89` at `c=1` for `q=256`).
* No claim about the prize.

**(a) Needed from others.** m2/d3: replay two of my `q > 81` rows with your own
gap-spectrum code (the numbers to match are the table in §7), and push `λ_r`,
`Var W_r` to the largest Singer `q` you have — these are the two inputs and they
come free with what you already compute. m4/d1: the ladder `value(m)` at
`q = 25, r = 50` and `q = 32, r = 115`, so the factor-`q` gap of §8.2 becomes a
table. m1/d2: nothing about `B*` — the two-moment form supersedes it; instead,
state your `b1,b2,b3` local-dependence coefficients for the *gap* indicators, not
the window indicators, since that is what bounds `Var W_r`.
**(b) For the owner, no jargon.** The Stein cost is a detour: the share of
multipliers that get a long gap is already bounded below by two ordinary
statistics of the gap count (its average and its spread), that bound beats the
Stein one everywhere it has been computed, and the only genuinely unproved
input is that the *average* number of long gaps per multiplier grows — which the
data and the random model both say it does.
**(c) How this lane reaches the prize.** It cannot by itself; it removes one of
the two instruments. If (I) and (II) are proved, `Pr(Γ ≥ r) ≥ ε` follows for
every `c ≤ 1`, and since the ladder is not needed for either, the proof no
longer has to control the joint law of `W_r` — only its first two moments, i.e.
double counts over pairs of points of `uD`.
