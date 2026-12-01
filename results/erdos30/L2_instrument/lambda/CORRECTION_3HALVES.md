# Withdrawal: `3/2` is NOT the wall. The block-sum capacity forces a strict improvement

Received 30 Nov: an external review, *Singer-gap proof audit and exact census* (35 pp), prepared for the
owner. Its headline contradicts the conclusion this lane reached three times over. **It is right.** This file
records the withdrawal and what survives.

## What we said, and what is true

**We said:** `3/2` is the wall for all pair-difference information — the multiplicity-only packing bound caps
there, the extremal gap multiset attains it, and three independent routes (multiplicity packing, LP duality
for order-2 data, moment counting) agreed.

**What is true:** the *gap-multiplicity-only relaxation* does cap at `3/2`, and that statement — including its
explicit extremiser and its role in explaining the binding divisor — stands. But that relaxation throws away
most of the available information. **Sums of two, three, four and five consecutive gaps are also ordered
differences of support points, and they compete for the same per-distance capacity `n`.** Imposing them forces
a **strict** improvement: there is an absolute `ε > 0` with `lim inf G(P_j)/μ_j ≥ 3/2 + ε` along any sequence
with `s_j → ∞`, `μ_j = d_j/s_j → ∞`, `n_j d_j/s_j² → 1`.

So our three "confirmations" were three confirmations of the *same* relaxation's ceiling, not independent
evidence about the problem. That is the propagation failure this project keeps producing, in its most
expensive form: agreeing routes were agreeing about a weakened object.

## The argument, which I checked

I verified the arithmetic of the final step and the logic of the induction; the numerics and the census below
are the review's, spot-checked here.

1. Rescale gaps by `μ_j` and pass to a stationary limit process `X_i ∈ [0, 3/2]`, `EX_i = 1` (compactness).
2. Each `r`-step block sum, `r ≤ 5`, is an ordered difference of support points, so the laws `ν_r` of `S_r`
   satisfy `ν_1 + ⋯ + ν_h ≤ Lebesgue` for `1 ≤ h ≤ 5`.
3. Hence `ν_1 = Unif[1/2, 3/2]` — the largest mean of a density `≤ 1` on `[0,3/2]` is `1` — and inductively
   `ν_r = Unif[r−1/2, r+1/2]` for `r ≤ 5`. (Each gap is `≥ 1/2` a.s. by stationarity, so `S_r ≥ r/2`; the
   earlier laws saturate Lebesgue on `[1/2, r−1/2]`, so `ν_r` has no mass there; the minimum mean of a
   density `≤ 1` above `r−1/2` is `r`, attained only by the uniform law.)
4. With `Z_j = exp(3πi(S_j − j))`, `0 ≤ E|Σ_{j=0}^{5} Z_j|² = 6 + 30·(−2/(3π)) = 6 − 20/π < 0`,
   since `20/π ≈ 6.366 > 6`. Contradiction.

The positive-definite contradiction is genuine: `6 − 20/π` is negative, and the off-diagonal value
`∫_{−1/2}^{1/2} e^{3πit} dt = −2/(3π)` is exactly what the uniform comparison gives.

**Strength and weakness of it.** Qualitative and asymptotic: an absolute `ε` exists, the quantitative addendum
gives `ε = 10⁻⁶⁰`, and **no effective threshold in `q`** is supplied. So this is a correction to a claimed
barrier, not a useful estimate — and emphatically not a logarithmic bound.

## Where the logarithm still is not

The review is explicit, and I agree: the limiting aggregate capacity conditions admit

$$X_i = 1 + U_{i+1} - U_i,\qquad U_i \text{ i.i.d. uniform on } [0,1],$$

a stationary mean-one process with gaps in `[0,2]` whose block-sum densities sum to at most Lebesgue. So the
block-sum relaxation **by itself cannot force an unbounded, hence cannot force a logarithmic, gap**. The `ε` is
real but bounded; the logarithm needs finite incidence or algebraic information, exactly as the review says.

## Four things we had wrong, beyond the ceiling

1. **Support-level second moments are NOT unit-invariant.** We recorded (from m7's identity) that every
   coverage second moment of every dilate is identical. That is true for the **multiset** `f` — and false for
   the **support** `1_P`. Verified here at `q = 7`, `d = 19`, `P = {0,8,10,12,13,15,18}`:
   `Σ_a N_1(a)² = 18` but `Σ_a N_4(a)² = 20` for `N_u(a) = |uP ∩ {a,a+1}|`. So the level-2 route is **open
   for the support**, and the review shows a degree-2 argument already works: at `q = 7, d = 19, r = 3` the
   multiset has `ΣC = 24`, `ΣC² = 48`, `C ≤ 4`, and `Σ_a (C−1)(4−C) = −48 + 5·24 − 4·19 = −4 < 0` forces an
   empty three-window, well beyond the first-moment pigeonhole radius.
   **Superseded 30 Nov, in the direction that closes it:** the support route is open as a method but cannot
   reach the wall. Swarm `smx3fol7a` member m8 proved the capacity-only quadratic certifies at most
   `d/s + 1 + o(1)`, whose ratio to `μ = d/s` tends to `1`, against the established `3/2`; at `r = m+2` the
   absolute ceiling and the threshold coincide (`64 = 64` at `q=7`) and the actual maximum over units is `58`.
   So it is not a route to `3/2 + ε`. A *smaller-than-capacity* bound on the maximum window coverage would be
   new input and is not excluded. Detail and the replay in
   [`SWARM_smx3fol7a.md`](SWARM_smx3fol7a.md).
2. **"No moment argument can ever work" is false in general.** It holds for the specific truncated relaxation
   m3 and m1 analysed. With the finite upper support bound, degree 2 suffices.
3. **My Ramanujan bound was wrong.** I recorded `|c_d(n)| ≤ τ(d)`; the truth is `|c_d(n)| ≤ (d,n)`, and
   `c_91(13) = −12` against `τ(91) = 4` refutes the former outright.
4. **The stabiliser is not `3m`, and `t = ln k` not `2 ln k`.** `q·D = D` gives `ord_d(q) | 3`, not `3m`; at
   `q = 4, d* = 7` the support stabiliser is `{1,2,4}`, order 3, against `3m = 6` (verified). So the
   `n_eff = φ(d*)/|Stab|` predictor's *basis* was wrong even where its fit was good. **Corrected 1 Dec 2026 (housekeeping, see ERDOS30_MASTER_RECORD_v1 §8):** this applies to the stabiliser of the *projected support* in `Z/d` only. The stabiliser of `D` itself in `Z/v` is `⟨p⟩` of order `3m` (verified, `STATE.md`, `structure/REPORT.md`), so image counts `φ(v)/(3m)` in `Z/v` stand.

   **Corrected 1 Dec 2026 (housekeeping, see ERDOS30_MASTER_RECORD_v1 §8):** **what 3/2 + ε does and does not give.** With `d = v/3` it yields a projected gap of about `(1/2 + δ/3)·q`, below the trivial bound `⌈v/k⌉ ≈ q` and below Banakh's `q + √q − 1`. It improves a relaxation (the 3/2 barrier was a barrier of one method); it gives no new bound on the Singer gap `Γ` or on `h(N)`. And `t = rk/d = ln k` at
   `r = (d/k)\ln k`; the factor 2 belongs to the different scale `(d/k)\ln d`.

## What survives unchanged

* `M(q) ≥ (3/2 − O(1/k))·d*/k` — proved, and now understood as the ceiling of the *weaker* relaxation.
* `M(q) ≥ ⌈β(q)/p_min⌉` from line-free blocking sets (Blokhuis 1994, `3(p+1)/2` for prime `p`), with a much
  better line-freeness proof than we had: `S_u(r)` contains no line whenever `2r−1 < d`, since a line inside
  would force `ℤ/d = u(P−P) ⊆ J_r − J_r` while `|J_r − J_r| ≤ 2r−1`.
* `M(q) ≥ ⌈(d*/k)\ln k⌉` for all 98 composite `q ≤ 500`; the census agrees with ours row for row where they
  overlap (`M/L ∈ [1.2196, 3.1022]` over the 98, minimum at `q = 47`; within the 56, minimum `1.2528` at
  `q = 16` — which reproduces our `0.4283` under `L ≈ (q/3)\ln q`).
* The exact finite-geometry reduction and the cubic characteristic polynomial
  `χ_A(t) = t³ − Nt² + b(S)t + N − 1 − b(S)`, with the number of missing lines `= χ_A(q)/(q−1)`. This makes the
  residual target exact: there must be a unit `u` with `b(S_u(r)) > nr(q+1) − v` at `r ≈ c(d*/k)\ln k`.

## Confirmed independently, at the two weakest steps (swarm m2)

The withdrawal above rested on my own check of the final arithmetic plus the review's word for everything
else. Two steps have now been certified independently, and one of them was not proved in the review at all.

**1. The capacity step has no factor `h`.** The risk was that distinct `(root, r)` pairs might collide onto
the same difference and inflate the count by up to `h`, which would break
`ν_1 + ⋯ + ν_h ≤ Lebesgue`. They cannot: for `r ≤ h < s` the pair `(root, root+r)` determines the support
pair and conversely, so the `h` block-sum families contribute **disjoint** ordered pairs and the capacity `n`
applies to their sum directly. Exhaustive check over 1981 cyclic sets.

**2. Singer applicability holds without the false fibre assumption.** The theorem needs `s_j → ∞`,
`μ_j = d_j/s_j → ∞` and `n_j d_j/s_j² → 1`. The natural derivation would use "every fibre has size ≤ 2",
which the review itself refutes. Instead `Σ_x f(x)² = k+n−1` plus Cauchy–Schwarz gives

$$0 \;\le\; k - s \;\le\; \tfrac{n-1}{2},$$

so `s = q + O_n(1)` with no fibre hypothesis, hence `μ ~ q/n → ∞` and `n d/s² → 1`. Verified here on the
certified sets at `q = 7, 16, 25, 32, 64`: `Σ f² = k+n−1` exactly in every case, and `k−s = 1, 1, 1, 2, 1`
against `(n−1)/2 = 1, 1, 1, 3, 1`. **So the theorem does apply to the objects we care about**, which the
review asserted and did not prove.

**What is still not verified:** `ε = 10⁻⁶⁰`, any effective threshold in `q`, and the review's other six
"repairs". The record should say **"strict improvement, non-effective"** and should not quote `10⁻⁶⁰` as a
checked constant.

## The improvement is effective, not just asymptotic (swarm m5)

The record said "strict improvement, non-effective". That is now superseded: a finite-cycle version of the
`h = 5` contradiction eliminates compactness entirely and produces an **explicit threshold**.

**Statement.** For every prime power `q` and proper divisor `d` with `n = v/d`,

$$M_d \;>\; \Big(\tfrac32 + \delta\Big)\frac{d}{s}, \qquad \delta = 10^{-71}, \qquad\text{whenever } q \ge 24n/\delta,$$

hence `M_d > (3/2 + δ/2)·d/q` and, for `n = 3`, `q ≥ 72·10⁷¹`.

**Why the exponent is 71, and it is forced.** The recursion
`η_r ≈ (2r+1)((35r+1)δ + 2√(2H_r))` composes **five square roots**, so `R ≈ 528·δ^{1/16}`; at `δ = 10⁻⁷¹`
that is `0.0193`, exactly the certified limit `7/363`. Two facts follow:

* **`h = 5` cannot be reduced.** The six-term functional `E|Σ_{j=0}^{5}Z_j|² = (m+1)(1+mc)` with
  `c = −2/(3π)` is negative only for `m ≥ 3π/2 = 4.712`, i.e. at least six terms. The 16th root is intrinsic
  to the method, not an artifact.
* **The constant is tight but the margin was half-used.** I probed the boundary: `δ = 10⁻⁷¹` gives
  `R = 0.019249 < 0.019284 = 7/363` (margin `3.5×10⁻⁶`) and passes; `δ = 2×10⁻⁷¹` gives `0.020101` and
  fails. So `10⁻⁷¹` is essentially the exact breaking point of the chain. But `7/363` is a 20× safety factor
  on the true margin `4/11 = 0.3636`, and with the full margin `δ ~ 10⁻⁵¹` is available, i.e.
  **`ε ~ 5×10⁻⁵²` and a threshold near `5×10⁵²n`**. The honest statement of the method's strength is
  `δ ~ 10⁻⁵¹`, not `10⁻⁷¹`; the smaller figure is what the safe certificate proves.

**Status of the review's `10⁻⁶⁰`.** With this chain, `δ = 10⁻⁶⁰` gives `R ≈ 0.094 > 0.0193` and fails the
*conservative* certificate; it would pass the full-margin one. So the review's figure is consistent with
using nearly the entire margin and is not something this certificate can reproduce directly — which is why
it stays unverified.

**Useless numerically, and that is not the point.** `q ≥ 10⁷²` is not a range any census will reach. What the
effective version buys is that the improvement over `3/2` is no longer a pure existence statement: it has a
formula, a threshold, and a rational certificate that can be replayed in seconds.

## Two later results that sharpen this file, both checked here

Recorded after the sections above; both are swarm `smx3fol7a` submissions that I verified against **my own**
code, not against the member's checker. Files, replays and the independent checks are in
[`SWARM_smx3fol7a.md`](SWARM_smx3fol7a.md).

**1. The best exponential frequency, and why six terms is forced (m1).** At `L = 3/2` the laws are
`ν_r = Unif[r−1/2, r+1/2]`, so `c_r(λ) = ∫ e^{iλt}dt = sin(λ/2)/(λ/2) = sinc(λ/2)` for every `r`, and every
quadratic form is `(1−c)‖a‖² + c|Σa|²` on `a = (a_0,…,a_h)`, a Toeplitz matrix whose all-ones eigenvalue is
`1 + hc`. The global minimum of `sin x/x` is at the root of `tan x = x`:

```text
x* = 4.4934094579090641753...     c_min = cos x* = −0.21723362821122165741...
Q_h = (h+1)(1 + h c_min):  Q_5 = −0.51700884633665,  Q_8 = −6.64082123120796,  Q_12 = −20.88844600095058
```

Since `c_min > −1/4`, **`h ≤ 4` cannot produce any exponential contradiction**; `h = 5` (six terms `Z_0…Z_5`)
is the minimum, so the review's six-term choice is forced rather than convenient. At the review's own
frequency `λ = 3π` one has `c = −2/(3π) = −0.21221` and `Q_5 = 6 − 20/π = −0.36620`; the optimum is the
better constant. Verified independently: `sinc` against fine quadrature, `(h+1)(1+hc)` against a direct
double sum of the covariance form at `h = 4, 5, 8, 12`, and `c_min` global because `|sin x/x| ≤ 1/(2π) =
0.15915` for `x ≥ 2π`. **No `ε` and no `q`-threshold follow from this** — at `L = 3/2 + δ` the induction has
free laws and the loss of `S_r ≥ r/2` needs a quantitative stability estimate, which neither `h = 8` nor
`h = 12` supplies. The review's `10⁻⁶⁰` stays unverified for that reason, not because of arithmetic.

**2. The block-sum relaxation alone cannot reach `2` (m1).** `T_n = n + U + ε_n` with `U` uniform on `[0,1)`
and `ε_n` iid uniform on `[−1/2,1/2]` is a genuine stationary process: gaps `1 + ε_{n+1} − ε_n ∈ [0,2]`, mean
`1`, block laws `ν_r = (1 − |x−r|)_+`, and `Σ_r ν_r = 1` pointwise for **every** `h` (the triangular hats
tile — checked over 20 001 points, no violations). Hence `L_* ≤ 2` for the abstract stationary relaxation, so
the capacity alone cannot force an unbounded gap and cannot exclude a factor near `2`. This is the review's
own remark given an explicit witness. It says nothing about Singer realizability.

**3. The "exact residual" is gap excess, so finite geometry is a restatement (m3).** Let
`E_u(r) = Σ_i (g_i − r)_+` over the cyclic forward gaps `g_i` of `uP`. Then the number of lines disjoint from
`S_u(r) = H + u^{-1}J_r` is exactly `L_0 = n·E_u(r)`, and

```text
b(S_u(r)) = nr(q+1) − v + n·E_u(r),      χ_A(q) = (q−1)·n·E_u(r),
```

so `b > nr(q+1) − v` ⟺ `E_u(r) > 0` ⟺ **some unit image has a cyclic gap exceeding `r`**. Checked by direct
line counting in `PG(2,q)` with Singer sets I constructed myself (backtracking, not `GF(q³)`): 328 cases at
`q = 7` and 40 at `q = 4`, every identity, plus `Σ_x C_x = rk`, `Σ_x C_x(C_x−1) = r(nr−1)`,
`Σ_x C_x² = r(q+nr)`. Consequence: the blocking-set reformulation is not a reduction of the gap problem, and
geometry can only act on it through coarse size or blocking bounds — which is exactly how Blokhuis's
`3(p+1)/2` produced `3/2`. Combining this with the primary-source check in
[`swarm_smx3fol7a/m6_d10/stability_notes.md`](swarm_smx3fol7a/m6_d10/stability_notes.md) (Blokhuis–Brouwer–
Szönyi–Weiner Thm 3.5 requires `|B| ≤ 3(q+1)/2 − β`, and a projective triangle attains `3(q+1)/2`): **every
known size-only blocking or stability theorem stops exactly where the question starts.** The improvement
beyond `3/2` therefore cannot come from that direction either.

## The repairs, audited (swarm m7): one formula fails, one hypothesis is essential, one count was wrong

m7 rebuilt Singer sets at `q = 4, 7, 9, 16, 32, 243` as trace hyperplanes in verified primitive cubic
extensions and certified each by the full ordered-difference property. **I did not re-run that construction:
I took the five printed sets and certified each one myself** with an exhaustive difference check (`k(k−1) =
v−1`, every nonzero residue exactly once), so each set is a certificate independent of how it was found, and
recomputed the fibres, supports and stabilisers from them. Files and both checkers:
[`SWARM_smx3fol7a.md`](SWARM_smx3fol7a.md), `swarm_smx3fol7a/m7/`, `swarm_smx3fol7a/mycheck_m7.py`.

**1. The review's support formula `s = k − (n−1)/2` fails, and not only by a triple fibre.**

| `q, d, n` | fibre histogram | `s` | `k − (n−1)/2` |
|---|---|---:|---:|
| `32, 151, 7` | `{0:120, 1:30, 3:1}` | **31** | 30 |
| `243, 4561, 13` | `{0:4320, 1:240, 4:1}` | **241** | 238 |

Both reproduce exactly on my recount, as do `Σf = k`, `Σf² = k+n−1` and `2(k−s)+1 ≤ n`. The inequality
`0 ≤ k−s ≤ (n−1)/2` survives — it is what the applicability argument actually needs, and it is now in Lean
(`results/formal/SingerFibre.lean`) — but the *equality* the review quotes does not, and at `q=243` the
obstruction is a quadruple fibre, so "triple fibres are the exception" would be the wrong repair.

**2. The headline theorem, as literally worded, is false — the ordered-difference capacity is essential.**
`P = {0, s, 2s, …, (s−1)s} ⊂ Z/s²` has `|P| = s`, `μ = d/s = s → ∞`, `n d/s² = 1`, and every cyclic gap equal
to `s`, so `G/μ = 1` for every `s` (verified at `s = 2, 3, 5, 10, 100`). What fails is the capacity: `P` is a
subgroup, so each nonzero multiple of `s` has exactly `s` ordered representations, against `n = 1`. So the
theorem needs "every nonzero ordered support difference occurs at most `n` times" as a hypothesis, not as a
consequence of the parameter asymptotics. m4 reached the same conclusion independently from the analytic lane.
Cite it with the hypothesis attached.

**3. The stabiliser is not `3m`, and not `⟨q⟩` either.** `q·D = D` gives `ord_d(q) | 3` and nothing more. At
`q = 9, d = 13` the support `P = {0,1,3,4,9,10,12}` has `Stab(P) = ⟨4⟩` of order **6**, while
`ord_13(9) = 3`. So counts of distinct images built on `3m`, or on `|⟨q⟩|`, are both wrong in general and must
come from the actual stabiliser. At `q = 4, d = 7` the stabiliser is `{1,2,4}`, order 3, the case that
originally refuted `3m = 6`.

**4. Two structures that survive and are now better than they were.**

* `|B_t| = (φ(d)/φ(d/g))|P_g|` for `g = (t,d)`, `t ≠ 0`, verified exhaustively over every subset
  `P ⊂ Z/d` for `2 ≤ d ≤ 12`; `B_0 = U(d)` if `0 ∈ P` and empty otherwise. Unit multiplication preserves
  `(p,d)`, which is what makes the gcd strata disjoint.
* `M_d` is monotone along divisibility: a coarse gap of length `g` lifts to `(g−1)(d₂/d₁)` consecutive empty
  fine positions, so `G` cannot decrease, and reductions `U(d₂) → U(d₁)` are onto, so
  `d₁ | d₂ ⟹ M_{d₁} ≤ M_{d₂}`. Hence `M(q) = max_{p|v} M_{v/p}` — the census argmax is a **consequence**.
  Monotonicity cannot rank *incomparable* top divisors, and it does not need to: at `q = 16` the three top
  values are `M_21 = 6`, `M_39 = 7`, `M_91 = 19`, and `19` is the lane's independently computed `M(16)`.

**Still not verified anywhere:** the 35-page review itself (only the claims reproduced in the swarm brief were
available), `ε = 10⁻⁶⁰`, and any reversal of the `d*` argmax. The record says so in the same words m7 used.
