# Swarm `smx3gqycu` — the floor at `m = 5, 6` over the whole class

8 members, `deepseek/deepseek-v4.1-flash`, max effort, 150 min, started 30 Nov. The brief: extend the proved
`m ≤ 4` theorem to `m = 5, 6` — either a certified lower bound `ab ≥ c_m > 8/9` over the whole class
(`R ≤ ⌊m/2⌋`, `L ∈ {1,2,3}`, all symmetric kernels, all weights, all covering-feasible `w`), or an exact
rational refutation `ab < 8/9`. Exact rational arithmetic for every number; a search over a grid, a family or
a sampled mixture is an **upper** bound and must be labelled as one.

## Accepted so far

**m8 (d6)** — no refutation; two exact witnesses and the `L` axis settled. Every number below was recomputed
here by an independent exact rational active-set (`verify_m8_clean.py`), not read from the member's log.

| | `L=1` | `L=2` | `L=3` | `L=4` | margin over `8/9` at `L=3` |
|---|---|---|---|---|---|
| `m=5`, `R=2` | 0.919923 | 0.896734 | **0.896314** | 0.896306 | `+0.007425` |
| `m=6`, `R=2` | 0.935731 | 0.908411 | **0.907474** | — | `+0.018585` |

So `inf ab(5) ≤ 0.8963137` and `inf ab(6) ≤ 0.9074742`, against `0.926` at `m=4`. The `m=5` witness:
`λ = (29/32, 3/32)`, `p¹ = (31/200, 11/50, 1/4, 11/50, 31/200)`, `p² = (0, 59/500, 191/250, 59/500, 0)`,
`L = 3`, giving `P = 3923891/16000000`, `R_z = 0.672602341069`, `S = 14.327397658931`, and the primal `w`
rebuilt from the dual has energy exactly `S` with **every** covering inequality exactly tight (verified).

**The reduction, exact and now used twice.** With `w^r = 1 + f^r`, `f^r` supported on `[0,N)`, `N = Lm`,

```text
S = N − R_z,   R_z = (1/4)·min_{y ≥ 0} Σ_r λ_r Σ_{j<N} ((p^r*y)_j − 2)²,
ab = P·(m − 2R_z),   P = Σ_r λ_r ‖p^r‖².
```

The residual is the `λ`-average of the **per-kernel** residuals, not the residual of the averaged kernel —
conflating those inflates `ab`. The same identity `S = b'M⁻¹b` is what reproduced the external review's
`Δ ≈ 1.99×10⁻²³` at `n = 2` for the certificate family, from a different direction; the framework is
cross-validated twice.

**`L` is settled, and it contradicts a live lane.** `ab` is nonincreasing in `L` (both tables), converged by
`L = 3–4`: **large `L` binds, `L = 1` is the safe end**. d2's brief assumed the opposite ("`L = 1` is worst");
that lane is working from a false premise and the board now says so.

**What is still missing, and why.** No whole-class `c_m > 8/9`. The obstruction is exact: no single test
vector suits both components of the extremal mixture (it would need `f₁ ≤ 1.425` and `f₂ ≤ 7.09` while
`4R_z = 2.6904` forces `f₂ ≥ 14.9`), so a proof needs a **piecewise** certificate over the kernel simplex
(5-dimensional at `m=5`, 8-dimensional at `m=6`) — which is exactly what the piecewise-Positivstellensatz lane
was chartered to build.

**Not certified.** The `m = 7` value `25/28 = 8/9 + 1/252` and the scan to `m = 9` are search outputs with no
exact witness or dual in the report; they are upper-bound candidates only. The reflected-lift sanity check
(`R_z = 2k/9`, `ab = 80/81`) was not rechecked here.

**A constraint on any scaling law.** The values are **not monotone in `m`**: `0.926` (`m=4`), `0.8963` (`m=5`),
`0.9075` (`m=6`), `0.8929` (`m=7`). Any claimed `inf ab(m) = 8/9 + c/m²` must explain a rise from `m=5` to
`m=6`, and the earlier `8/(9m²)` conjecture is already dead at `m=4`.

## Second and third accepted: `b > 0` is a theorem, and the infima are pinned to 4 digits

**m6 (d8) — the `b = 0` refutation route is dead.** With `D := N − S`, the single multiplier `y ≡ 1` is dual
feasible and gives `z_j = F_j` (the prefix sums of the kernel), so

```text
D ≤ Σ_r λ_r Σ_{j<m} (1 − F^r_j)²  ≤  max over symmetric-kernel vertices  =  (m−1)/2 (m odd),  (2m−3)/4 (m even),
```

with **no dependence on `L`**. `Σ_j (1−F_j)²` is convex in the kernel, so its maximum over the symmetric
simplex is at a vertex; the vertices are the centre delta (odd `m`, value `(m−1)/2`) and the two-point vectors
`(e_t + e_{m−1−t})/2` (value `(m−1)/4 + t/2`, maximised at the two central points, giving `(2m−3)/4`). I
verified the vertex maximum exactly for `m = 2..9` and derived the general formula; both agree with m6.

Hence `D < m/2` **strictly**, `b = 1 − 2D/m ≥ 1/m`, and `m + 2S − 2N ≥ 1` for every system at every `m`.
Consequence, and it is the point: **m2's refutation strategy cannot work.** That lane was trying to exhibit one
admissible system with `D ≥ m/2` and then cross `b = 0` by continuity to get `ab < 8/9`; the set
`{D = m/2}` is empty. Second consequence: `ab ≥ P` (odd `m`) or `≥ 3P/2` (even `m`), so **every system with
`P ≥ 8/9` meets the floor** — the dangerous region is small `P` only.

**m1 (d7) — better witnesses, and the L-axis confirmed a third time.** Verified bit-for-bit with my own exact
solver: `inf_5 ≤ 0.8963115813392961` (`L=8`), `inf_6 ≤ 0.9074275562065741` (`L=3`), `inf_4 ≤ 0.9259277863150434`
(`L=6`, matching the known `m=4` value). Also: `ab` nonincreasing in `L` (third independent confirmation, after
its own proof, m8's tables and my own runs), and the identity

```text
Σ_r λ_r |1 − z^r(y)|²  =  |1 − z^{p̄}(y)|² + Σ_j v_j' Cov v_j
```

i.e. **mixture = mean kernel + a covariance surcharge**, which is the law of total variance in this notation and
is the clean reason a single common multiplier cannot be sharp for a mixture.

**The one number that would settle `m = 5, 6`.** m1's numerical minimum of the *order-2 moment relaxation* is
`0.8963043` at `m=5` and `49/54` at `m=6`. That relaxation contains every measure on the kernel simplex, so its
minimum is a **lower** bound; a *certified* relaxation optimum would give

```text
inf_5 ∈ [0.8963043, 0.8963116],    inf_6 ∈ [0.9074074, 0.9074276],
```

both above `8/9`, and would therefore **prove the floor at `m = 5` and `m = 6`**. That is now the single most
valuable step on this board; witnesses alone cannot get there.

## A checker bug of mine, recorded because the checkers are stored here

My first test of m6's Theorem A said it failed at even `m`, `D = m/2` exactly at `m = 4, 6, 8`. That was my
tool: the greedy active-set dropped coordinates with negative multipliers but never re-checked the KKT condition
at the dropped ones, so it could return an `S` that was too small. Two independent `scipy` solves (primal SLSQP
on the covering QP, dual L-BFGS-B on `D`) gave `D = 1.0` at `m=4` for the two-central delta against my
tool's `2.0`. `verify_m8_clean.py` and `verify_m1_m6.py` are correct for *positive* matches (an exact rational
agreement cannot be produced by a wrong optimum), and m8's witness was additionally checked primal-side
(feasible `w`, energy exactly `S`, covering tight); but for **new** claims use `dcheck.py`'s two-solver
agreement, not my active-set alone.

## Fourth accepted (m3, d4): a fifth witness family check, and a trap worth naming

* **`m=5, R=2, L=1` witness**, exact: `ab = 0.9036085356321245` (my exact solver; all six covering rows exactly
  `1`, energy exactly `S = 4.0703974323`). Not the best `m=5` value — `L=1` is the easy end — but it is the best
  `L=1` value in the run, which is a useful point on the `L` axis.
* **The reflected lift is confirmed optimal**: `S = 34k/9` at `L=1`, `ab = 80/81` exactly for `k = 1,2,3`, then
  `0.9869281` at `L=2` and `0.9869203` for `L ≥ 3` — the record's guard rail, reproduced, and another clean
  instance of `ab` falling in `L`.
* **The method warning, which I hit myself the same day.** A *non-optimal* dual multiplier gives a `w` that does
  not cover, so `|w|²` is not an upper bound on `S`; one float run of this kind reported `0.8736 < 8/9` at `m=5`,
  i.e. a false refutation. The matrix must be the **truncated Gram** `A D⁻¹ Aᵀ` (`j < N`), not the
  autocorrelation `c_{q'−q}`. My own version of this mistake — rebuilding `w` from `M⁻¹b` instead of the
  maximiser `2M⁻¹b` — put the coverage at exactly `0.5` and looked like a gap. **Any claimed value below `8/9`
  from this lane must come with a primal `w` exhibited and every covering row checked; a dual value alone
  cannot refute the floor.**

Two scope corrections applied to m3's report: its "a whole-class `m=5` proof must be sharp to 1.6%" uses its own
`0.9036` rather than the run's best `0.8963116`, so the real window is `[8/9, 0.8963116]` = 0.8% relative; and its
centred-box profile comparison does not name its `L`, while family (v)'s values are at `L=12` with an *optimised*
boundary — so that negative result is recorded about box profiles at the stated `L`, not about family (v).

## Fifth accepted (m7, d2) — the extremal family, and it beats family (v)

All three certified values reproduced exactly by my solver, and the closed-form family checked at four sizes.

**The `L` axis, settled a third time and now with a proof of the direction.** `d(N) := S_N − N` is
nonincreasing in `N = Lm` (extend `w` by ones past `N`: rows `q ≤ N` unchanged, rows `q > N` read `1 ≥ 1`,
cost `S_N + N′ − N`), so `ab` is nonincreasing in `L`, `L = 1` is the **easy** end, and

> **the floor over all `L` is equivalent to its statement at `L = ∞`.**

d2's original Lemma A had this backwards; m8, m1 and now m7 all give the same direction, and I confirmed it by
exact computation at two witnesses and on the reflected lift. A certificate proved at `L ≤ 3` does not cover
`L ≥ 4`.

**The extremal family.** For `m = 2n`, take the `n` nested centred boxes with weights `∝ ℓ³` (normalised over
all `n`, including the widest). Then, as `L → ∞`,

```text
ab → (8/9)·(1 + 1/(m(m+2))):   m=4: 25/27,  m=6: 49/54,  m=8: 9/10,  m=10: 121/135.
```

Verified exactly at `n = 2,3,4,5` (my own solver), with the `L = 3, 6, 12` values converging from above as
monotonicity requires. **It beats family (v) at every `m`** — `25/27` against `15/16` at `m=4`, `49/54` against
`665/729 = 0.9122` at `m=6` — so the certificate's own weighting was not optimal even inside the nested-box
class, and the true excess over `8/9` is

```text
8/(9m²) − O(1/m³),
```

not `8/(9m²)`. The constraint `R ≤ ⌊m/2⌋` also stops being an empirical observation: it is `n = m/2` nested
boxes.

**The target this creates.** m1's numerical order-2 relaxation minimum at `m=6` is `49/54`, and m7's family
**attains** it as `L → ∞`. If that relaxation lower bound is certified, `inf_6 = 49/54` exactly and the floor at
`m = 6` is proved — a finite SDP/LP, not a search. At `m=4` the exact value for the box class is `25/27 =
0.925926`, better than the record's random-search `0.9276`.

**Certified upper bounds from this lane** (all reproduced here): `m=5, L=6`: `0.9055139907338292`;
`m=6, L=6`: `0.9074074091178163`; `m=4, L=6`: `0.9259259523920224`.

## Sixth accepted (m5, d1) — the best certified bounds, and a correction to something I reported

Seven values verified exactly by my solver (energy `= S`, every covering row `≥ 1` with minimum exactly `1`):

| | `L=3` | `L=4` | `L=6` | conjectured `L→∞` limit |
|---|---|---|---|---|
| `m=5` | 0.8963051270 | 0.8962967343 | **0.8962964637** | `121/135 = 8/9 + 1/135` |
| `m=6` | 0.9074271185 | 0.9074080504 | **0.9074074399** | `49/54 = 8/9 + 1/54` |

So the best certified upper bounds in the run are now **`inf_5 ≤ 0.8962964637`** and **`inf_6 ≤ 0.9074074399`**.
`ab` decreases in `L` and saturates (a boundary-layer constant in `S − N`) — the fourth independent confirmation
of the `L` direction. For `m=6` the conjectured limit is no longer a numerical guess: m7's explicit family
attains exactly `49/54` as `L → ∞`, and the two lanes agree to seven digits at finite `L`. For `m=5` there is no
closed form yet, so `121/135` rests on m5's limit alone and stays marked as a conjecture.

### Correction: the "pin" I reported from m1's relaxation was void

I told the person that m1's order-2 relaxation minimum (`0.8963043` at `m=5`) pinned
`inf_5 ∈ [0.8963043, 0.8963116]`. **That was wrong.** m5's *certified* system at `m=5` gives `0.8962964637`,
which is **below** m1's relaxation number; since the relaxation contains every system, its minimum must be at
most m5's value. So m1's number was an unconverged search output, not a lower bound, and the interval is void.
The general lesson is the one this project keeps relearning: a relaxation is only a lower bound once its own
optimum is certified, and a numerical minimisation of it is a guess like any other.

**What survives, and the target.** The relaxation route is still the only route to a lower bound, and it needs
a *correct* solve — its true minimum at `m=5` is at most `0.8962965` and at `m=6` at most `0.90740744`. If it can
be computed and **certified** above `8/9 = 0.8888889`, the floor is proved at `m = 5` and `m = 6`; the room is
0.83% at `m=5` and 1.85% at `m=6`. m5's obstruction analysis — per-cell multipliers give a convex–concave
quartic in the kernel coordinates, interval bounding loses `O(h)` and needs ~`10^9` cells in
`(a₁,b₁,a₂,b₂,λ)`, `P` is quadratic at `m=5,6` so the `m=4` moment trick needs second moments and `S` is still
not a moment function — is the clearest statement of why a whole-class certificate is not a search problem.

## Eighth accepted (m4, d3) — and the run's numbers collapse into one two-branch law

Six systems verified exactly (energy `= S`, every covering row `≥ 1` with minimum exactly `1`, all twelve digits
matched): `m=5, L=3` 0.896305002428; `m=6, L=3` 0.907427004683; `m=6, L=4` 0.907408045648;
**`m=7, L=3` 0.892863673080**; **`m=8, L=2` 0.900380788749**; **`m=8, L=3` 0.900010611239**.
`m = 7` and `m = 8` are new sizes in this run, and they land within `6.5×10⁻⁶` and `1.1×10⁻⁵` of two limits other
lanes had conjectured (`25/28` and `9/10`) — from certified systems, not from search.

### The law the whole run fits

Writing the excess over `8/9` in closed form, every value produced by every lane in this swarm — six `m` across
both parities — satisfies **one** statement with two branches:

```text
inf ab(m)  =  8/9 + 8/(9m(m+2))    (m even),        8/9 + 2/(9m(m+1))    (m odd).
```

| `m` | law | equals | who |
|---:|---|---|---|
| 4 | `8/9+8/(9·4·6) = 8/9+1/27` | `25/27` | m7's family (verified exactly) |
| 5 | `8/9+2/(9·5·6) = 8/9+1/135` | `121/135` | m5, m2 limits; m4/m5 certified systems to `1e-6` |
| 6 | `8/9+8/(9·6·8) = 8/9+1/54` | `49/54` | m7's family **and** m5, m4 |
| 7 | `8/9+2/(9·7·8) = 8/9+1/252` | `25/28` | m2 limit; m4's certified system to `6.5e-6` |
| 8 | `8/9+8/(9·8·10) = 8/9+1/90` | `9/10` | m7's family; m4's certified system to `1.1e-5` |
| 10 | `8/9+8/(9·10·12) = 8/9+1/135` | `121/135` | m7's family |

It also dissolves the coincidence flagged last round: `121/135` at both `m=5` and `m=10` is the identity
`2/(9·5·6) = 8/(9·10·12)`, not an error.

**Status, branch by branch — do not merge these.** The **even** branch is the `L → ∞` limit of an explicit
family for every even `m` (m7's nested centred boxes with weights `∝ ℓ³`; verified exactly at `n = 2..5`), so it
is an upper bound for all even `m` and an equality conjecture. The **odd** branch is supported by two numerical
limits (`m=5,7`) plus certified systems approaching them to `10⁻⁵`, and has **no closed-form family**. Odd `m`
sits roughly four times closer to the floor than even `m` of the same size. A closed-form odd-`m` family is now
the sharpest open question on this lane; m2's evidence says its extremal is a near-flat plus spike mixture
(`λ ≈ 0.907`), not boxes.

### The run in one line

8 members, 8 accepted, 0 rejected. Certified: `m ≤ 4` for all `R`, `L` (earlier work, reproduced here);
`b > 0` and `D < m/2` for every system at every `m`; `ab` nonincreasing in `L` with `L = ∞` the binding end;
`inf_5 ≤ 0.8962964637`, `inf_6 ≤ 0.9074074399`, `inf_7 ≤ 0.8928636731`, `inf_8 ≤ 0.9000106112`; the even-`m`
closed-form family; and the two-branch law above. **Nothing has ever dipped below `8/9` by any certified route**,
and every apparent dip in the run was a non-optimal dual.
