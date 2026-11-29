# The Stein bound, taken apart: it is redundant, and it cannot be made uniform

**Status.** Written 29 Nov as the answer to "set a reciprocal cross-review on the Stein bound going
uniform". The cross-review (swarm `smx1f7u04`, member m7, direction d4) came back with a better
instrument, and I verified it. **This note now records that the Stein route should be dropped**, and
what replaces it. §1 is an exact observation on the saved table; §2 and §3 are verified exactly below.

## 1. What the saved table says about `B*`: it is the variance ratio

`B*_r` is the size-bias cost of `W_r` = #{circular gaps ≥ r}, `λ_r = E W_r`, from `REPORT.md` (2).
Comparing the saved exact fractions row by row:

* **259 of the 269 rows with `λ_r > 0` satisfy `B* = 1 − Var(W_r)/λ_r` exactly** (rational equality,
  not a fit). The other 10 have `B* > 1 − Var/λ`; the largest excess is at `(q,r) = (71,72)`,
  `231565/270084` against `231359/270084`. Never `<`, consistent with `B* ≥ |1 − Var/λ|`.
* So on this family the Stein bound `(1−e^{−λ})(1−B*)_+` is a function of `(λ, Var)` alone, i.e. of
  exactly the two statistics that the elementary inequality below uses directly.

## 2. Redundant: two moments beat it on every row

**Paley–Zygmund.** For any `{0,…,k}`-valued `W` with `λ = E W > 0`, `W₁`-free:

$$\Pr(W>0)\;\ge\;\frac{\lambda^2}{E W^2}\;=\;\frac{\lambda^2}{\lambda^2+\operatorname{Var}W}.$$

*Proof.* `λ = Σ_{w≥1} w p_w = Σ_{w≥1}(w√p_w)√p_w ≤ (Σ w²p_w)^{1/2}(Σ_{w≥1}p_w)^{1/2}`. `∎`

Sharp as a function of `(λ, μ₂, k)`: the two-point law `P(W = μ₂/λ) = λ²/μ₂`, `P(W=0) = 1 − λ²/μ₂`
attains equality whenever `μ₂/λ ≤ k`.

**Checked on the record** (all 269 rows with `λ_r > 0`, exact rationals):

| bound | mean over rows | rows `≥ 0.9` |
|---|---|---|
| `λ²/(λ²+Var)` | **0.5571** | **94** |
| `(λ/(1+λ))(1−B*)_+` (Stein, `e^{−λ} ≤ 1/(1+λ)`) | 0.1362 | 0 |
| true `F(r)` | 0.5867 | — |

`CS > Stein` on **269 of 269** rows, `Stein > CS` on none. And `B*` needs the whole lattice CDF to
evaluate, while `Var W_r = λ_r + 2Σ_{i<j}[P(g_i,g_j≥r) − P(g_i≥r)P(g_j≥r)]` needs only the pairwise
joint law of two gaps — double counts over pairs of points of `uD`, the same order of information the
project already computes.

## 3. Not repairable: no fixed number of moments bounds `B*`

An explicit one-parameter family on support `{0,2,3,4,5}`,

$$p_0=\tfrac{3}{20}+\tfrac{t}{4},\quad p_2=\tfrac{7}{10}-\tfrac{5t}{2},\quad p_3=-\tfrac{4}{5}+5t,
\quad p_4=\tfrac{19}{20}-\tfrac{15t}{4},\quad p_5=t,\qquad \tfrac{4}{25}\le t\le\tfrac{7}{25},$$

has `mean = 14/5`, `E W² = 54/5`, `E W³ = 224/5` **for every `t`** (checked exactly, member by member),
while

| `t` | `4/25` | `1/6` | `5/24` | `11/48` | `1/4` |
|---|---|---|---|---|---|
| `B*` | `153/175` | `4/5` | `52/105` | `517/672` | `59/56` |

So `B*` crosses 1 with the first three moments fixed. It is an atom effect (`B* = Var/λ − 1 + 2J` with
`J` the comonotone equality probability; `B* = 1` for every deterministic law), and atoms are exactly
what moments do not see. **No moment argument at any fixed order can make the Stein bound uniform**, so
the target "prove `B* ≤ 1−δ` uniformly in `q`" is not merely open — it is not reachable by the route the
record was on.

## 4. What replaces it, and the one input the record does not have

With §2, a proof of `Pr(Γ ≥ r) ≥ ε` uniformly in `q` needs exactly two inputs:

* **(I) mean:** `λ_r ≥ λ_0 > 0`;
* **(II) spread:** `Var(W_r) ≤ λ_r²(1/ε − 1)`, e.g. any uniform bound `Var(W_r)/λ_r ≤ C` gives
  `ε = 1/(1+C)`.

Both are statements about the first two moments of the gap count. Measured `Var/λ` on the Singer rows:
`0.215–0.280` at `r ≈ 0.5 k log k` (`q = 41…81`, no trend in `q`), rising towards the Poisson value 1 as
`c → 1` — so nothing measured obstructs `C = 1`, and `Pr ≥ 1/2` would follow from `Var ≤ λ`.

**The gap in the record is (I).** The moment ladder cannot supply it: its only `λ`-bound is
`λ_r ≥ Pr(N=0) ≥ value(m)`, and at `r = c q log q` the model has `Pr(N=0) = q^{−c+o(1)}` against
`λ_r = q^{1−c+o(1)}` — short by a factor `v/k ≈ q`. Exact illustration: `q=25, r=50` has
`Pr(N=0) = 176/1395` while `λ_r = 53/15`. So `λ_r ≥ λ_0` has to come from the gap law, not from the
ladder, and it is a one-gap statement rather than a mean-of-a-fraction statement.

**On the circularity objection** (`λ_r > 0` already implies some unit has the gap): it is a circularity
only for a proof of *existence*, because `F ≥ (1−e^{−λ})(1−B)_+` is increasing in `λ`. Assuming
`λ_r ≥ λ_0` is legitimate — `F ≥ ε` implies it anyway (`F ≤ λ_r`). What the objection correctly rules
out is manufacturing `λ_r > 0` out of the Stein machinery. In the two-moment form the mean is a
hypothesis, and the theorem is conditional on it. Stated that way, nothing is circular; the cost is that
(I) must be proved elsewhere.
