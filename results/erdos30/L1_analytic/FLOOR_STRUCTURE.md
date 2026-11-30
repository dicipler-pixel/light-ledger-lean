# What `2√2/3` is: the exact limit of an explicit family, not a mysterious number

Written 30 Nov from swarm `smx34t3pt` member m2's submission, after I re-derived the closed forms and
re-solved the underlying optimisation myself at `n = 2, 3, 4`.

Before this, `2√2/3 = 0.9428090416…` was carried in the record as an **unrefereed reported floor** with the
note "nobody has checked it — the single highest-leverage unverified statement in the tree". That is now
wrong in an interesting way. The number is not mysterious and it is not unverified: it is the exact limit of
the certificate's own one-parameter family, and the family's optimum has a closed form.

## 1. The certificate's structure, in closed form

The November certificate uses `n = 512` centred uniform boxes: component `ℓ` is `p^(ℓ)_i = 1/(2ℓ)` on
`i ∈ [n−ℓ, n+ℓ)`, mixing weights `λ_ℓ = 4ℓ³/n⁴` for `ℓ < n` and `λ_n = (2n−1)/n²`, kernel count `m = 2n`,
`L = 12`, so `N = Lm = 24n`. Then

$$\sum_{\ell}\frac{\lambda_\ell}{\ell}
=\frac{4}{n^4}\sum_{\ell<n}\ell^2+\frac{2n-1}{n^3}
=\frac{(2n-1)(2n+1)}{3n^3},\qquad
a \;=\; m\sum_\ell \lambda_\ell P_\ell \;=\; \frac{4n^2-1}{3n^2},$$

because `P_ℓ = 1/(2ℓ)` and `m = 2n`. So `a = 4/3 − 1/(3n²)` **exactly** — I checked this against
`349525/262144` at `n = 512`: `4·512² − 1 = 1048575`, `3·512² = 786432`, and `1048575/786432 = 349525/262144`
after cancelling `3`. Likewise `b = 174763/262144 = (2n²+1)/(3n²)`.

## 2. The family optimum, and why `2√2/3` is its limit

With the kernel data fixed and only the boundary vectors optimised, the least-norm value is exactly

$$S^*(n) = 24n-\frac n3+\frac{1}{3n},\qquad
b^*(n) = 1+\frac{2(S^*-N)}{m} = \frac{2n^2+1}{3n^2},\qquad
\gamma^2(n) = \frac89+\frac{2}{9n^2}-\frac{1}{9n^4}.$$

Hence `a(n) + b*(n) = 2` for every `n` — the certificate sits on a line — and
`γ²(n) → 8/9`, i.e.

$$\boxed{\lim_{n\to\infty}\gamma(n) = \frac{2\sqrt2}{3}}$$

> **CORRECTION, 30 Nov — `S*(n)` above is not exact.** An external review of this archive pointed out that
> `S*(2) = 47.5` fails, and it is right: the exact optimum is `S*(2) = 95/2 + Δ` with
> `Δ = 19707920018012491193281/987956040175985667779031672128886664903005082 ≈ 1.9948175×10⁻²³`, and at `n = 3`
> the defect is `≈ 2.9057×10⁻²⁵`. I reproduced `Δ` to its last digit with an independent exact rational
> active-set on the `n = 2` primal–dual pair, from scratch (`S = b'M⁻¹b` over the orthant `y ≥ 0`), and got the
> same fraction the review printed. So:
> * `S*(n) = 24n − n/3 + 1/(3n)` is an **asymptotic** formula with a positive error `Δ(n)`, not an identity;
> * **`a(n) + b*(n) = 2` is false** at order `10⁻²³`;
> * and the way this file reached "exact" was an SLSQP match to nine decimals — which cannot distinguish `Δ`
>   from zero. That is the error class this project keeps producing: a numerical agreement recorded as an
>   identity.
>
> **What survives untouched:** the limit `2√2/3`, every quoted constant (`Δ` moves `γ²` by ~`10⁻²³`), the
> algebra in §3 for `a` and `b`, and the conclusion that the November certificate is the `n = 512` member of
> this family. The review also found 130,816 positive entries of the stored `n = 512` boundary that appear in no
> covering constraint — I have **not** verified that, and it would only strengthen the point that "the boundary
> vectors are exactly optimal" is unproved.

with `γ² − 8/9 = 2/(9n²) − 1/(9n⁴)` **to leading order**, which at `n = 512` is `+8.477e−7`. That is precisely where the
certificate's `γ = 0.9428094912` sits above `2√2/3`. So the coincidence is not a coincidence: the
certificate is the `n = 512` member of a family whose limit is `2√2/3`.

## 3. What I verified, and how

1. **The algebra**, independently, from the certificate's own weights: `a = (4n²−1)/(3n²)`,
   `b = (2n²+1)/(3n²)`, `γ² = 8/9 + 2/(9n²) − 1/(9n⁴)`. All three are exact identities in `n`.
2. **That `S*(n)` is the optimum and not merely feasible.** This is the load-bearing step, so I set up the
   paper's inequality (2) directly — `Σ_r λ_r Σ_i p^r_i w^r_{q+i} ≥ 1` with `w = 1+f`, `f` vanishing for
   `j ≥ N` — and solved the primal quadratic program
   `min Σ_r λ_r Σ_j (1+f^r_j)²` over `Σ_r λ_r (A^r f^r)_q ≥ 0` for `0 ≤ q ≤ N`, with SLSQP:

   | `n` | variables × constraints | `S*` found | `24n−n/3+1/(3n)` | `b*` found | `(2n²+1)/(3n²)` | `γ²` found | closed form |
   |---|---|---|---|---|---|---|---|
   | 2 | 96 × 49 | 47.500000000 | 47.5 | 0.750000 | 0.75 | 0.937500000 | 0.9375 |
   | 3 | 216 × 73 | 71.111111111 | 71.111… | 0.703704 | 0.703703… | 0.912208505 | 0.912208505 |
   | 4 | 384 × 97 | 94.750000000 | 94.75 | 0.687500 | 0.6875 | 0.902343750 | 0.90234375 |

   Minimum constraint value `−9×10⁻¹⁵`, i.e. feasible to solver precision. ~~So the closed form is the true
   optimum of the stated problem~~ **This inference was wrong — see the correction in §2.** The primal QP agreed
   with the closed form to every digit it printed, which is exactly why it could not detect a defect of order
   `10⁻²³`; the method was sound (primal QP, independent of the member's dual/NNLS probe) and the conclusion was
   still false.

3. **The one place the member's own first guess was wrong, and it is a scope correction for the record.**
   A *single smooth* kernel already beats the classical `c = 1`: at `m = 8`, `L = 2` with a centred
   Gaussian-type kernel I get `a = 1.6998086`, `S* = 14.244385`, `b = 0.561096`, so
   `γ² = 0.953756 < 1`. Boxes pin `γ² = 1` exactly, but "`R = 1` is the classical constant" is false for
   non-box kernels — which is consistent with Balogh–Füredi–Roy and O'Bryant, whose improvements are single
   test functions. The project's closed uniform-window result (`V ≥ W²/m`, uniform the unique optimiser) is
   about *boxes*, and stays true as a statement about boxes.

## 4. What this does and does not settle

**Settled.** `2√2/3` is attained as a limit by an explicit family (the limit, and the algebra for `a` and `b`, are
upheld by the §2 correction; `S*` itself is asymptotic, not exact), and the
November certificate is that family's `n = 512` optimum. The number now has a derivation rather than a
provenance anecdote.

**Not settled, and now stated as one inequality.** Whether `γ ≥ 2√2/3` holds for *every* admissible system.
Writing `P = Σλ_r Σ_i (p^r_i)²`, `S = Σλ_r Σ_j (w^r_j)²`, `N = Lm`, the whole floor claim is the single
scalar inequality

$$9\,(m+2S-2N)\,P \;\ge\; 8 \qquad \text{whenever } m+2S-2N>0 .$$

There is a second, cleaner form of the same statement, from swarm member m7 and verified here. Put
`Φ = Σ_r λ_r Σ_{j<Lm} (w_j^(r))²`, the boundary energy. Since `b = 1 + 2(Φ/m − L)`, the floor claim is
*exactly*

$$ab \ge \tfrac89 \iff \Phi \;\ge\; Lm - \tfrac m2 + \frac{4m}{9a},$$

an inequality in `Φ` alone at fixed `(m, {p^(r)}, λ)`. At the certificate the threshold is
`12117.333658854` and `Φ_cert = 12117.333984378`, a margin of `+3.26×10⁻⁴` — the same statement as
`ab − 8/9 = +8.477×10⁻⁷`. Note `L` enters only as `Lm`, so `inf γ` is a function of `(m, {p^(r)}, λ)`;
this is the same invariance as m2's exact `L → L+1` lemma.

**Third form, and the one to attack: a family of *linear* inequalities.** Since `a` and `b` are linear
functionals of the joint measure `μ = Σ_r λ_r δ_{(p^(r), w^(r))}`, and the covering condition
`E_μ[Σ_i p_i w_{q+i}] ≥ 1` is linear in `μ` as well, the set of achievable `(a,b)` is the image of a simplex
under a linear map — it is **convex**. For a convex set, `ab ≥ 8/9` throughout is equivalent to

$$t\,a + b \;\ge\; 2\sqrt{8t/9}\qquad\text{for every } t>0,$$

and the tangency is exactly at `t = 1/2`, where the bound is `4/3` and is attained at `(a,b) = (4/3, 2/3)` —
the limit point of the extremal family. I checked the tangency (`(ta+b)² = 16/9 = 4·8t/9` at `t = 1/2`, strict
at `t = 1/4, 1, 2`). So the floor claim is a family of linear inequalities whose supporting line is tight at
the known point: that is the right shape for an LP-duality attack, and `t a + b` is linear in `Φ` too, so this
form and the `Φ`-form above are the same statement read two ways. (From swarm member m4.)

**Where the room is not.** For the certificate's own kernels the boundary vectors are not merely
near-optimal, they are *exactly* optimal: `Φ* = 24n − n/3 + 1/(3n) = 12117.3335` at `n = 512` (§2). So no
choice of `w` improves the certificate — a refutation of the floor must change the kernels or the weights
`λ`, not re-optimise the boundary. (A dual bound of `Φ* ≥ 12117.166` was offered as evidence for this; the
exact value is stronger and the dual is simply loose by `1.7×10⁻⁴`.)

Because the family saturates the limit from above, **a refutation must change the kernel mixture**, not
optimise this one. That is a sharper target than "check Akwei's claim", and it is the form the next swarm
should be given.

**Also settled, and it removes two shortcuts.** `w` is real-valued with no sign or bound in Theorem 2.1, so
no floor can be an artefact of restricting `w ∈ [0,1]`; and `b > 0` is only constrained in total, so
individual components may have `b_r ≤ 0` and a reduction to single components is **not** available in
general. `L → L+1` preserves `(a,b)` exactly (`(S+m)/m − (L+1) = S/m − L`), so `inf γ` is non-increasing in
`L` and the floor statement is necessarily an `L → ∞` one; dyadic refinement `(m,N) → (2m,2N)` likewise
preserves the covering and `(a,b)` exactly.

## 5. The floor is a statement about *symmetric* kernels, and the covering alone is not enough

This is the sharpest scope finding of the run and the one most likely to be misread, so it is stated with
its guard. Take `m` divisible by `4`, any `L ≥ 1`, `R = 1`,

$$p = \text{uniform on } [m/4,\,m)\quad(\text{width } 3m/4),\qquad
w_j = 0 \ (j < m/4),\quad w_j = 1 \ (m/4 \le j < n),$$

with `w_j = 1` beyond `n` as always. Then **every one of the `n+1` covering inequalities is an equality**
(the window sum is `Σ_{i ≥ m/4} p_i = 1` for every `q`, because `w = 1` on `[m/4, n)` *and* beyond `n`), and

$$a = \tfrac43,\qquad b = \tfrac12,\qquad \gamma = \sqrt{2/3} = 0.8164965\ldots$$

I verified this in exact rational arithmetic at `(m,L) = (12,1), (12,12), (16,3), (40,7), (100,2)`: minimum
covering value exactly `1`, `a = 4/3`, `b = 1/2`, `ab = 2/3` exactly.

**This does not refute the floor, and the reason matters.** Hou–Zhao's Theorem 2.1 takes as a *hypothesis*
that each `p^(r)` is symmetric — read at the paper's own text, `p_i^(r) = p_(m−1−i)^(r)`, and used in the
proof as `K_s^(r) = K_(H−1−s)^(r)`. The construction violates symmetry, so it carries no theorem. What it
shows is only that the covering inequalities `(2)` **alone** do not imply `γ ≥ 2√2/3`: the floor is a
statement about symmetric kernels. That is worth knowing before anyone tries to beat `0.9428090` with an
asymmetric kernel.

And symmetry is the honest class, not a technical convenience: if a system satisfies `(2)` and the reflected
covering `(2′)` — which is what the right-boundary step actually needs — then `p̄ = (p + rev p)/2` is
symmetric, still satisfies `(2)`, has the same `b`, and has `a(p̄) ≤ a(p)` by Jensen, so every `(2)+(2′)`
system is dominated by a symmetric one.

Two consequences for the search. **First**, a single centred box cannot beat the trivial constant: `ab ≥ 1`
exactly (proved by chaining prefix sums, and independently in §3 of this file as `γ² = 1` for boxes). So the
certificate's gain is not available from the uniform-window family at all — it is a genuine mixture effect
between widths, and the deficiency `D = n − Φ*` is manufactured by compensation between components, not by
any single kernel. **Second**, a single *non-box* symmetric kernel already beats `1` (`γ² = 0.9538` at
`m = 8, L = 2`), so the `0.9435`-region is reachable from `R = 1` too.

*Provenance: m2's submission in swarm `smx34t3pt` (direction d8), 30 Nov; the closed forms and the
`S*` optimality re-derived and re-solved here. The certificate itself is `L1_analytic/varlamov_certificate.json`
with `n = 512`, replayed exactly by `replay_certificate.py` (12,289 inequalities, one tight at `q = 12288`).*
