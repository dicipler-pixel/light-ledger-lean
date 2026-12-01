# The next concrete step on the floor

Written 30 Nov, after `smx34t3pt` closed (8/8 accepted) and with swarm `smx37s2hz` running on exactly this
question. This is the plan, in the order it should be executed, with what would count as success at each step.

## Where the question stands, in one paragraph

The claim is `√(ab) ≥ 2√2/3` for every admissible Hou–Zhao system — symmetric kernels `p^(r)`, weights `λ`,
real boundary vectors `w^(r)` with `w_j = 1` for `j ≥ Lm`, covering (2), `b > 0`. It is unproved and
unrefuted, and it is now known to be *sharp*: the project's certificate is the `n = 512` member of a family
whose optimum is closed-form, `γ² = 8/9 + 2/(9n²) − 1/(9n⁴)`, so the limit is exactly `2√2/3` and the
certificate's `4.5×10⁻⁷` excess **is** that formula. ~~The certificate's boundary vectors are exactly optimal,~~ (**Corrected 1 Dec 2026 (housekeeping, see ERDOS30_MASTER_RECORD_v1 §8):** exact optimality unproved; `S*` asymptotic, not exact — `FLOOR_STRUCTURE.md`)
so `w` is exhausted in practice; a refutation must move the kernels or the weights. The claim has three equivalent forms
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

* Do not search another box mixture. The certificate's family is ~~exactly optimal~~ beaten inside its own class by the swarm `smx3gqycu` even-`m` family (**Corrected 1 Dec 2026 (housekeeping, see ERDOS30_MASTER_RECORD_v1 §8):** `L1_analytic/SWARM_smx3gqycu.md`), and its limit is `2√2/3`;
  any further box computation will reproduce `8/9 + c/n²` and teach nothing.
* Do not re-optimise `w`. ~~It is exactly optimal for the certificate's kernels.~~ Any gain is below `10⁻²⁴` (**Corrected 1 Dec 2026 (housekeeping, see ERDOS30_MASTER_RECORD_v1 §8):** exact optimality unproved).
* Do not report the asymmetric `0.8165` construction as a refutation. Symmetry is a hypothesis of the
  theorem; without it that system proves nothing. It is a scope fact, already recorded.
* Do not treat a dual bound as a certificate, or an infeasible primal as a witness. This has already cost one
  member at `m = 2048`.

## Addendum, same day: my own probe corrects Step 1's framing

I ran a quick version of Step 1 myself, with an NNLS implementation validated against a known value
(the `m = 32` box family returns `ab = 0.889755278` against the expected `0.8897553`). Two results, one of
which changes how Step 1 should be stated.

**The clean numbers.** Single uniform kernel and the certificate's own box profile, `L = 4`:

| `m` | uniform kernel | box family, `λ ∝ ℓ³` | `ab − 8/9` |
|---|---|---|---|
| 8 | `a=1, Φ*=32, b=1`, `ab = 1.000000` | `ab = 0.902344` | `+1.345×10⁻²` |
| 16 | `ab = 1.000000` | `ab = 0.892334` | `+3.445×10⁻³` |
| 32 | `ab = 1.000000` | `ab = 0.889755` | `+8.664×10⁻⁴` |

The uniform kernel gives exactly `ab = 1` with `Φ* = n` and `b = 1`, as it must. The box excess falls by
factors `3.90, 3.98` per doubling of `m` — i.e. `Θ(1/m²)`, consistent with the closed form's `2/(9n²)`.

**What my naive grid did.** Before that, I swept the symmetric simplex on a grid (`m = 4, 6, 8`,
denominator `12` or `20`) and got a minimum `ab ≈ 3.68` at `m = 8` — while the box mixture at the same `m`
gives `0.9023`. My grid was not merely coarse, it was *uninformative*: with denominator `12` and `m = 8` it
did not even contain the uniform kernel. **A minimum over a grid is an upper bound on the infimum and is
worthless for this question.** Step 1 must therefore produce a *certified lower bound over the whole
simplex* (interval or Lipschitz arguments on `ab` as a function of the kernels), never a grid minimum. This
is the mirror image of this project's recurring error: searching a favourable family overstates what one
has found; searching a poor grid understates it. Both are answers about the search, not about the floor.

**The correction to Step 1's purpose.** Because `ab − 8/9` is `Θ(1/m²)` and comfortably positive at small
`m` (`1.3×10⁻²` at `m = 8`), a certified small-`m` lower bound is *not* decisive evidence for the floor —
small `m` is nowhere near the binding regime. What small-`m` certification does buy is narrower and
sharper:

1. it excludes small-`m` counterexamples outright, and
2. it lets one ask the question that actually decides the matter: **is `inf ab − 8/9` of the form
   `c/m²` with a universal `c > 0`?** If some `m` (or some family in `m`) drives the excess negative, the
   floor is false. If the excess is uniformly `Θ(1/m²)` with `c > 0` independent of the family, the floor
   reduces to a one-parameter scaling statement, which is a far better target than the product inequality.

So the operative question for the search is not "what is the minimum at `m = 8`" but "**what is the largest
`c` with `inf ab ≥ 8/9 + c/m²` for all `m`, and does the certificate's family saturate it?**" The
certificate's family has `c = 8/9`: its excess is `2/(9n²) − 1/(9n⁴)` with `n = m/2`, i.e.
`8/(9m²) − 16/(9m⁴)`, and the measured values bear that out (`1.345, 3.445, 8.664 ×10⁻²` against the
formula's `1.389, 3.472, 8.681 ×10⁻²` at `m = 8, 16, 32` — the gap is the `1/m⁴` term). If `8/(9m²)` is the
true universal constant, the floor follows for every `m` at once.

## Step 3, first blood: the per-component route is dead (with a scope caveat)

Swarm `smx37s2hz` member m2 produced an exact rational admissible system at `m = 4`, `L = 2`, `R = 2` where
the mixture satisfies every covering inequality (`min_q C(q) = 1`), has `b = 13283/17496 > 0` and
`ab = 66415/69984 = 0.949003`, and yet:

* neither component satisfies the covering on its own (component 1 fails at `q = 2, 3`; component 2 at
  `q = 0, 1, 4, 5`), so no admissible mixture can be reduced to an admissible component;
* component 2 alone has `a₂b₂ = 4141/6561 = 0.6312 < 8/9`, and violates the tangent form at `t = 1/2`
  (`a₂/2 + b₂ − 4/3 = −2653/13122 < 0`);
* and — the sharp part — `ab − Σ_r λ_r a_r b_r = −6721/69984 < 0`. Since `ab = (Σλa_r)(Σλb_r)` and
  `Σλ a_r b_r = ab + Cov_λ(a_r, b_r)`, this exhibits **positive covariance** between the components'
  `a` and `b`, which is exactly what makes "prove it componentwise, then average" invalid.

I verified every number independently, in exact rationals, from the raw witness. The obstruction is real:
per-component product or tangent certificates plus a product-averaging step cannot prove the floor, and the
mixed covering slack is essential.

**The caveat that keeps this honest.** The witness is `7%` above the floor (`ab − 8/9 = +0.060`) at `L = 2`,
not near the boundary. A procedure that fails `7%` away is not yet known to fail at `ab → 8/9`; the strong
version of this no-go would carry positive covariance along a family with `ab → 8/9`. Until that exists, the
per-component route is dead *as a general strategy* but not proved dead *near the boundary*. And the scope
m2 states is the right one: joint dual and cross-term arguments are untouched, and nothing here bears on
whether the floor is true — the witness satisfies it comfortably.

## Step 2, first instance: the floor is proved for `R = 1`, `m = 4`, every `L`

Swarm `smx37s2hz` member m4 proved, with a machine-checked certificate: for one symmetric kernel, `m = 4`,
**every** integer `L ≥ 1` and every real feasible `w`, `ab ≥ 8/9` (and hence `b ≥ 8/(9a) > 0`). This is the
first `(B)`-type theorem of the run.

**The argument, in the shape worth reusing.** Write `p = (x, s, s, x)` with `s = 1/2 − x`, `x ∈ [0, 1/2]`
(all symmetric probability vectors of length 4), and fold the `w_j = 1` tail into the right-hand side:
`Aw ≥ g` with `A_{q,j} = p_{j−q}` and `g_q = 1 − Σ_{i: q+i ≥ N} p_i`. Weak duality gives, for every `y ≥ 0`,

$$\Phi \ \ge\ 2g^{\mathsf T}y - \|A^{\mathsf T}y\|^2 =: D_y,
\qquad\text{so}\qquad
F_y(x) := a(x)\Big(1 + \tfrac{D_y}{2} - 2L\Big) - \tfrac89 \ \le\ ab - \tfrac89 .$$

`F_y` is quartic in `x`, so `F_y ≥ 0` on `[0,1/2]` is certified by rational Bernstein coefficients — 39
intervals for `L = 1…5`. For `L ≥ 6` a periodic dual with multipliers `(α, β)`, `α + β = 2` and
`(Aᵀy)_j = 1` gives `D_{L+1} = D_L + 4`, which cancels the `−2L` in `b` exactly; five more intervals then
cover every `L ≥ 6`.

**What I verified.** The statement, numerically and independently (my own NNLS inner solver): over `x` on a
grid of step `0.01` and `L ∈ {1,2,3,4,5,6,8,10,12,16,24}` the minimum of `ab` is `0.959219`, attained near
`x = 0.11`, i.e. `0.070` above `8/9`. The structural crux: `b` is constant at `0.730221` for `L ≥ 5`, which
forces `Φ* = 4L − 0.539558` and hence `D_{L+1} − D_L = 4` — the periodicity claim, confirmed from my own
numbers. The reduction and the dual bound, algebraically. Both of the member's checkers pass, the second in
SymPy. **Not done by me:** re-deriving the Bernstein certificates from `F_y` myself.

**Scope, so this is not over-read.** `m = 4`, `R = 1`, margin `7%`. The floor's content lives at large `m`
where the excess is `8/(9m²)` and the binding systems are mixtures. So this is a worked *template* —
dual bound, quartic Bernstein in the kernel parameter, periodicity in `L` to kill the size parameter — on the
smallest non-trivial class, not progress on the floor itself. The next question it raises: does the same
three-step shape survive at `m = 6`, and does the periodicity slope stay equal to the coefficient of `2L`?

## Two construction routes closed, with exact numbers (swarm m7)

**Proportional lifts give `ab ≥ 1`.** If every boundary is proportional to its own kernel on the first block,
`w_j^(r) = s_r p_j^(r)/P_r` for `j < m` and `w = 1` thereafter, then `ab ≥ 1` for arbitrary symmetric mixtures
and arbitrary real scales. At `L = 1`, `ab = 2PΦ − mP` and `Φ ≥ (m+1)²/(√m+√P)²` gives
`ab ≥ 2s²(m+1)²/(√m+s)² − ms²` with `s = √P`, which is identically `1` at `s = 1/√m` (the uniform kernel) and
increases with `s`; I scanned `m = 2…100` and the minimum is exactly `1`. So this family is stuck at the
classical constant and can approach the floor from neither side.

**The reflected lift has an exact optimum.** Take `m = 4k`, kernel `p = 1/(6k)` on `[0,k) ∪ [3k,4k)` and
`1/(3k)` on `[k,3k)`, boundary `w = (5/9, 10/9, 1)` on the three blocks. Then the covering minimum is exactly
`1`, the energy is exactly `17m/18`, `a = 10/9`, `b = 8/9`, and

$$ab = \tfrac{80}{81} = 0.987654\ldots$$

with a two-row nonnegative dual certificate proving global optimality — corroborated independently here: my
own NNLS solver returns `17m/18` as the true minimum to 8+ digits for `m = 4, 8, 12, 20, 40, 80`. **And the
`L > 1` case, which the member left open, is flat:** `ab = 0.986928` at `L = 2` and `0.986920` for every
`L ≥ 3`, independent of `k` (checked `k = 1,2,3,5,10` against `L = 1,2,3,4,6,8,12,16`). So the reflected lift
sits `11%` above the floor for every `L`.

Both are guard-rails with exact numbers rather than progress: `0.9877` and `1` are far from `8/9`, whose
content is the `8/(9m²)` regime. Their value is that any future general theorem must reproduce these two
values on these two families, which is a cheap and sharp test of any candidate proof.

## The floor is now proved for `m ≤ 4`, every `R` and every `L`

Swarm member m1 closed the small-`m` end: for every admissible system with `m ≤ 4` — **all** `R`, **all**
`L`, all symmetric kernels, weights and real covering-feasible `w` — `ab ≥ 8/9`. Certified uniform bounds:

| `m` | certified lower bound on `ab` | cells (dual / outside) |
|---|---|---|
| 3 | `13947616362764942801163/15625000000000000000000 = 0.8926474472169563` | 325 / 970 |
| 4 | `223172787906983286973293/250000000000000000000000 = 0.8926911516279331` | 296 / 957 |

`m = 1, 2` are elementary with `ab ≥ 1`. This subsumes the earlier `R = 1`, `m = 4` theorem.

**The mechanism, and the identity that makes it work.** All symmetric `4`-kernels are `p(s) = (s, 1/2−s,
1/2−s, s)`, so

$$P(s) = 2s^2 + 2(\tfrac12 - s)^2 = 4s^2 - 2s + \tfrac12
\quad\Longrightarrow\quad P = 4\nu - 2\mu + \tfrac12,$$

**affine in the moments** `μ = E s`, `ν = E s²`. A *common* nonnegative convolution multiplier therefore
gives a bound `ab ≥ mP − 2P·R_z(μ, ν)` depending on the mixture only through `(μ, ν)`, and the achievable
moment domain is a two-dimensional curved region which the certificate covers by exact rectangles, minimising
the resulting quadratic exactly on each. I verified the affine identity myself; `verify_all.py` passes with
the cell counts and least bounds above.

**Independent check of the statement, and a note on tightness.** My own random search over mixtures at
`m = 4` (400 draws per `R`, `R ≤ 6`, `L ∈ {1,2,4,8}`, my own NNLS inner solve) finds nothing below
`0.925949`. So the certified `0.89269` is valid and about **3.6% loose** — the true `m = 4` infimum looks
near `0.926`. Not a defect (only `> 8/9` is needed), but do not read `0.8927` as the infimum.

**Why it matters for what comes next.** This is a base case, not the floor: the content of the floor is at
large `m`, where mixtures drive the excess toward `8/(9m²)`. But an induction or a scaling argument in `m`
now has an honest starting point, and `m ≤ 4` is settled in the strongest available sense — every system, not
a family.

## Correction, same day: my `8/(9m²)` target was wrong, and it was wrong at `m = 4`

The addendum above proposed the sharpened target "`inf ab ≥ 8/9 + (8/9)/m²` for every `m`, saturated by the
certificate's family". **That is false, and one of my own earlier numbers already refuted it.** At `m = 4` a
random search over mixtures finds `ab = 0.9276`, while the proposal demands `≥ 8/9 + 8/(9·16) = 0.9444`. So
`0.9276 < 0.9444`: general mixtures beat the box family's law at small `m`, the universal constant is **not**
`8/9`, and the certificate's family does **not** saturate the optimum in `m`.

Measured, random search over general symmetric mixtures (Dirichlet on the mirrored half, `R ≤ m/2` weights, my
own NNLS inner solve; these are *upper* bounds on the infimum, not lower):

| `m` | `L` | best `ab` found | excess over `8/9` | `excess·m²` |
|---|---|---|---|---|
| 4 | 4 | `0.927594` | `+0.038705` | `0.619` |
| 6 | 4 | `0.908515` | `+0.019626` | `0.707` |
| 8 | 4 | `0.907710` | `+0.018822` | `1.205` |
| 10 | 4 | `0.914305` | `+0.025416` | `2.542` |
| 12 | 2 | `0.922601` | `+0.033712` | `4.855` |
| 16 | 2 | `0.920406` | `+0.031517` | `8.068` |

Two things to read off, and one to refuse to read off.

1. **`excess·m²` is not constant.** It rises from `0.62` to `8.07`, so there is no clean `c/m²` law with a
   universal `c` visible from this data.
2. **The excess is non-monotone in `m`** (`0.0387, 0.0196, 0.0188, 0.0254, 0.0337, 0.0315`). The tidy
   `Θ(1/m²)` story came from looking at **boxes only**; the box family does obey it, but boxes are not optimal
   at small `m`.
3. **Refuse to read a trend here.** For `m ≥ 8` the random search is dimension-limited: at `m = 8` it finds
   `0.9077` while the plain box mixture already gives `0.9023`, and at `m = 16` it finds `0.9204` while boxes
   give `0.8923`. So above `m = 6` these numbers say more about the sampler than about the infimum. Only the
   `m = 4` and `m = 6` rows are anywhere near informative, and `m = 4` is the one that already decides against
   my conjecture.

**What this changes.** The only statement that survives is the one I wrote before the conjecture: the true
`inf ab` at fixed `m` over all symmetric mixtures is **unknown for every `m ≥ 5`**, the box law is not the
truth, and a search cannot settle it because search quality dominates. That is precisely why Step 1 must
produce a *certified lower bound over the whole simplex* rather than any minimum, and it is now the clearest
open item in the lane. The correct target is not "`8/(9m²)` with a universal constant" but
"**is `inf ab(m)` bounded below by `8/9`, and if so with what uniformity in `m`**" — and the answer at `m = 4`
(0.9276) is compatible with the floor while being incompatible with every clean scaling law tried so far.
