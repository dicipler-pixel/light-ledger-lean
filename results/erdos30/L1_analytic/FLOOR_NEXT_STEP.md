# The next concrete step on the floor

Written 30 Nov, after `smx34t3pt` closed (8/8 accepted) and with swarm `smx37s2hz` running on exactly this
question. This is the plan, in the order it should be executed, with what would count as success at each step.

## Where the question stands, in one paragraph

The claim is `√(ab) ≥ 2√2/3` for every admissible Hou–Zhao system — symmetric kernels `p^(r)`, weights `λ`,
real boundary vectors `w^(r)` with `w_j = 1` for `j ≥ Lm`, covering (2), `b > 0`. It is unproved and
unrefuted, and it is now known to be *sharp*: the project's certificate is the `n = 512` member of a family
whose optimum is closed-form, `γ² = 8/9 + 2/(9n²) − 1/(9n⁴)`, so the limit is exactly `2√2/3` and the
certificate's `4.5×10⁻⁷` excess **is** that formula. The certificate's boundary vectors are exactly optimal,
so `w` is exhausted; a refutation must move the kernels or the weights. The claim has three equivalent forms
(`9(m+2S−2N)P ≥ 8`; `Φ ≥ Lm − m/2 + 4m/(9a)`; and the linear family `t·a + b ≥ 2√(8t/9) ∀t`, tangent at
`(a,b) = (4/3, 2/3)`), the third being the one an LP-duality proof would use. Nothing anywhere has ever gone
below `8/9`; the excess falls like `c/m²` from above along every family tried.

## Step 1 (do this first): settle small `m` by certified global search

**Question.** For `m = 4, 6, 8, 10, 12, 16` and `R ≤ m/2`, what is the true infimum of `ab` over **all**
symmetric kernels and weights, not just boxes?

**Why this is the right first step.** It is a finite, well-posed problem; it is decisive in one direction
(a certified system at any `m` with `ab < 8/9` refutes the floor outright); and the answer tells us the shape
of the truth. Every previous computation in this lane searched a *chosen* family — boxes with `λ ∝ ℓ³`, or
free kernels at one `m` — and reported the result as if it characterised the floor. That is the exact error
this project has made four times (`D` generator-indexed, `X_REFERENCE`'s `T` column, `L(q)`, the
pooled-versus-per-fibre collapse). Searching the *whole* kernel simplex at small `m` is the first time the
floor question itself, rather than a family, is being asked.

**How, so that the answer is certified rather than sampled.** For fixed kernels the inner problem over `w` is
an NNLS whose value is the `Φ`-form; that is exact and cheap. The outer problem in `(p^(1),…,p^(R), λ)` is
nonconvex, so:
* branch-and-bound on the outer variables with a certified lower bound on the inner NNLS value at each box
  (a rational lower bound on a quadratic programme over a box), subdividing to a target gap;
* or an exact rational grid of kernels of mesh `1/N` with a Lipschitz bound on `ab` in the kernel variables,
  so the grid plus bound is a proof.

**What counts as success.** Either (i) an explicit rational system with `ab < 8/9` and every covering
inequality verified exactly — a refutation, the highest-value outcome available in this lane; or (ii) a
certified per-`m` lower bound, plus the measured law of `inf ab(m)` — if it is `8/9 + c/m²` for a *universal*
`c > 0` then the floor reduces to a scaling statement, and if `inf ab(m) − 8/9` can be made negative the floor
is false. (iii) A negative-but-not-decisive outcome is still useful: `inf ab(m) > 8/9` certified for
`m ≤ 16` would rule out every small-`m` refutation and redirect effort to the limit.

## Step 2: the `R = 1` theorem

For a **single** symmetric kernel, `a = m Σp_i²` and `b = 1 + 2(Φ*/m − L)` with `Φ*` the NNLS optimum — one
kernel, one boundary vector, no mixture bookkeeping. Boxes give exactly `γ² = 1`; free kernels reach
`γ = 0.94615`; a Gaussian-type kernel at `m = 8, L = 2` gives `0.9538`. So the `R = 1` infimum is somewhere
in `[0.8889, 0.8952]` and it is a genuine two-variable problem.

**Why it is worth a theorem.** It is the largest subclass on which a proof looks reachable, and it would be
the first statement of the form "this method cannot go below `c`" that is not a statement about a single
kernel shape. If `R = 1` provably floors at some `c > 8/9`, then the whole floor claim's difficulty is
located precisely in the mixture, which is what the certificate exploits.

## Step 3 (the negative that makes the rest honest): can any local certificate prove the floor?

The certificate's gain is manufactured by *compensation between components* — m5's analysis of the deficiency
`D = n − Φ*` showed the box argument only reaches `D ≤ min supp p`, while the certificate needs `D = m/6`.
Conjecture, held by two members independently: **no inequality that decomposes over the components `ℓ` can
prove `ab ≥ 8/9`; the joint mixture constraint is essential.**

Proving this would be a `no-go` of the kind this project values more than a near-miss, because it would stop
every future attempt to prove the floor by a componentwise argument — and there have already been several.
The shape of a proof: exhibit, for any candidate componentwise inequality, an admissible system satisfying it
with `ab < 8/9`; or show that the convex set in form (iii) is not contained in any half-space certified by a
sum of per-component terms.

## Step 4: the linear form, if a dual certificate exists

Form (iii) says the floor is `t·a + b ≥ 2√(8t/9)` for every `t > 0`. For fixed `t` that is a linear
functional of the joint measure `μ`, so a proof is a dual object: a nonnegative combination of the covering
rows plus a pointwise bound on `t·a(p) + b(w)`. If such a certificate exists for every `t`, the floor
follows; if it provably fails for one `t`, that is Step 3's no-go. This is the only route in the list that
could yield a *complete* proof of the floor, and Step 3 is what tells us whether to attempt it.

## The order, stated plainly

1. Certified global search at small `m` — decisive one way, cheap, and it asks the real question.
2. `R = 1` as a theorem — the largest tractable subclass.
3. The local no-go — protects every later attempt.
4. The linear-form dual — only if (3) leaves it open.

## What not to do

* Do not search another box mixture. The certificate's family is exactly optimal and its limit is `2√2/3`;
  any further box computation will reproduce `8/9 + c/n²` and teach nothing.
* Do not re-optimise `w`. It is exactly optimal for the certificate's kernels.
* Do not report the asymmetric `0.8165` construction as a refutation. Symmetry is a hypothesis of the
  theorem; without it that system proves nothing. It is a scope fact, already recorded.
* Do not treat a dual bound as a certificate, or an infeasible primal as a witness. This has already cost one
  member at `m = 2048`.
