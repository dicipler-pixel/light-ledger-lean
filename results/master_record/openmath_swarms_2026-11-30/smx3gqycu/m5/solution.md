# m=5 and m=6: exact certified upper bounds, search evidence, and the obstruction

Member m5, direction d1. Everything numeric below marked "float" is exploratory; every
certified number is an exact rational and was re-checked by an independent script
(`verify.py`) that recomputes the covering constraints in their original form.

## 1. The model actually used, and its validation

Conventions (the only reading consistent with the m=4 rail):

* `N = L*m`; unknowns `w^r_j` for `r < R`, `0 <= j < N`; `w^r_j := 1` for `j >= N`.
* covering rows `q = 0..N`: `sum_r lam_r sum_i p^r_i w^r_{q+i} >= 1`
  (indices `q+i >= N` use the forced value 1; no negative indices occur since `q,i >= 0`).
* `S = min sum_r lam_r sum_{j<N} (w^r_j)^2` over covering-feasible `w`.
* `P = sum_r lam_r sum_i (p^r_i)^2`, `a = mP`, `b = 1 + 2(S-N)/m`, `ab = P(m+2S-2N)`.

Validation: with `m=4, L=1, p=(1/6,1/3,1/3,1/6)` the exact solver returns
`S = 34/9`, `w = (5/9,10/9,10/9,1)`, `P = 5/18`, `a = 10/9`, `b = 8/9`, `ab = 80/81`,
`z = (20/3,0,0,16/3,0) >= 0` — i.e. it reproduces the reflected-lift guard rail exactly,
including the optimal `w` and a dual certificate. A second validation: the float search
at `m=4` reproduces the value `0.9276` quoted in the brief for mixtures.

## 2. Exact certification protocol (no floating point in any decision)

Primal `min sum_r lam_r ||w^r||^2 s.t. A w >= d`, `A[q,(r,j)] = lam_r p^r_{j-q}`,
`d_q = 1 - sum_r lam_r sum_{i: q+i>=N} p^r_i`. Stationarity `2 lam_r w^r_j = (A'z)_{(r,j)}`
gives `w^r_j = (z*p^r)_j / 2`, i.e. `w` depends on `z` only, and

    S = max_{z>=0} g(z),   g(z) = z.d - (1/4) sum_r lam_r || z*p^r ||^2 ,
    grad g(z)_q = d_q - (A w)_q .

A certificate is a rational `w` and a rational `z >= 0` with
(i) every covering row `>= 1` exactly, (ii) `z >= 0`, (iii) `g(z) = sum_r lam_r ||w^r||^2`
exactly. Then `z` is a feasible dual point and `w` a feasible primal point with equal
values, so `S` equals that value: the minimum is pinned, not estimated.
(`z` is found from the active set `{q : (A w)_q = d_q}`; the exact system solved is
`(A W^{-1} A') z = 2 d` on the support, `W = diag(lam_r)` per block. Using `A A'`
instead is a *wrong* system and gives S about twice too large for `R >= 2` — a trap worth
flagging to the swarm.)

## 3. Certified results (all exact; floats shown for reading)

Admissible systems found (kernels are of the form `(a/2, b/2, c, b/2, a/2)` for m=5 and
`(a/2, b/2, c/2, c/2, b/2, a/2)` for m=6, `a+b+c = 1`):

    m=4, L=2: p1=(83/1000,417/1000,417/1000,83/1000), p2=(53/200,47/200,47/200,53/200),
              lam=(27/100,73/100)       -> ab = 0.9273039906
    m=4, L=4: same                                 -> ab = 0.9261144455
    m=4, L=6: same                                 -> ab = 0.9261113619
    m=5, L=3: p1=(673/4000,907/4000,21/100,907/4000,673/4000),
              p2=(51/800,127/800,111/200,127/800,51/800),
              lam=(1497/2000,503/2000)  -> ab = 0.8963051270
    m=5, L=4: same                          -> ab = 0.8962967343
    m=5, L=6: same                          -> ab = 0.8962964637
    m=6, L=3: p1=(241/4000,241/4000,759/2000,759/2000,241/4000,241/4000),
              p2=(317/2000,317/2000,183/1000,183/1000,317/2000,317/2000),
              lam=(1/5,4/5)             -> ab = 0.9074271185
    m=6, L=4: same                          -> ab = 0.9074080504
    m=6, L=6: same                          -> ab = 0.9074074399

Every one has `min covering slack = 0`, `z >= 0`, dual value = primal value; the exact
fractions (`S`, `P`, `a`, `b`, `ab`, full `w` and `z`) are in `certs.json`.

**New m=4 number.** The brief's m=4 mixture value 0.9276 is not the infimum over L:
the same two kernels at L=4 give the certified **0.9261144455**, and the L->infinity
limit is 0.9261111024 (float), matching "the true m=4 infimum looks near 0.926".

**L-behaviour (float, but the exact values above confirm it at each L).** For fixed
kernels and weights `ab` is strictly decreasing in `L` and converges; `S - N` converges
to a constant (a pure boundary-layer quantity):

    m=4 R=2: L=1..6,8,10: .94717 .92730 .92617 .926114 .926111 .926111
    m=5 R=2:              .92043 .89676 .89630 .89630 .89630 .89630
    m=6 R=2:              ----   .90817 .90743 .90741 .90741 .90741

So **L=1 is the safest case, and any proof must control the L->infinity limit**; a
reduction that only handles L=1 proves nothing about the class.

**Conjecture (float, 1e-9 evidence).** The class infima are the L->infinity limits

    inf_5 = 121/135 = 8/9 + 1/135 = 0.8962962963   (found: 0.8962962967)
    inf_6 =  49/54  = 8/9 + 1/54  = 0.9074074074   (found: 0.9074074092)

unattained (every finite L is strictly larger). Under the conjecture the best possible
constant for m=5 is `c_5 = 121/135` and for m=6 `c_6 = 49/54`; both exceed 8/9, so **the
floor is not refuted at m=5 or m=6**, and the floor at these m has only 0.83% of room.

## 4. Scope of the search (what was covered)

* `R = 1` at m=5,6: the whole 2-parameter kernel simplex on a grid of step 1/50 (m=5,6)
  or 1/20 (m=4), L=1..6; global scan, no restriction.
* `R = 2` at m=4,5,6: global scan of the whole space (both kernels on a simplex grid of
  step 1/10 = 66x66 points, weights on step 1/10 = 9 values), L=2,3,4. This is a full
  product scan, not a sampled mixture; no basin below the values reported was found.
* `R = 3` (m=4,5,6), `R = 4` (m=4,5,6), `R = 5` (m=5,6): multistart local optimisation
  (L-BFGS-B + Nelder-Mead, hundreds of random starts in total). All of them reach the same
  L-limits as R=2, so **R=2 appears to saturate**, while R=1 is strictly worse
  (m=5: 0.90729 vs 0.89630; m=4: 0.95962 vs 0.92611). Mixing helps; two components suffice.
* Every local optimum is certified exactly at the end (section 3), so the upper bounds are
  rigorous; the search itself is only evidence that they are the truth.

## 5. What is NOT settled, and the precise obstruction

**No refutation was found** at m=5 or m=6, in the sense of section 4: every admissible
system examined has `ab > 0.89629` (m=5) resp. `> 0.90740` (m=6). Conversely **no
certified lower bound `c_m > 8/9` valid on the whole class is obtained here**. The
obstruction is concrete:

The natural exact route is a per-cell dual multiplier. On a cell (a box in the kernel
coordinates, an interval of weights) fix a rational `z >= 0`. Then
`S >= phi_z(p,lam) = z.d - (1/4) sum_r lam_r ||z*p^r||^2`, which is **concave** in each
`p^r` (so its minimum over a cell sits at a cell vertex, exactly computable), while
`P` is **convex** in each `p^r` (minimum exactly computable by clamping / 1-D edges).
The quantity to bound is the **product** `P * (m + 2 phi_z - 2N)`, a quartic, and:

1. interval/product bounding loses `O(h)` per cell, so beating 8/9 with the 0.83% margin
   at m=5 needs cell width `h ~ 1e-3`, i.e. ~1e9 cells in the 5 parameters
   `(a1,b1,a2,b2,lam)`; a Taylor-with-remainder bound improves this to `O(h^2)` but still
   needs ~1e4-1e5 cells in 2 dimensions and far more in 5.
2. the runtime `z` is not a fixed function: the optimal `z` is the flattening multiplier
   of the *mixture* and varies over the class (it is the gradient of the QP value), so a
   single global multiplier is far too lossy, and `z` must be re-chosen per cell.
3. the `m=4` "moment" trick does not lift directly: for m=5,6, `P` is a **quadratic**
   form in the kernel coordinates (`P = 6s^2+6t^2+8st-4s-4t+1` at m=5), so one needs the
   second-moment matrix `E[(s,t)(s,t)']` — five moments, not two — *and* `phi_z` is
   quadratic in each kernel rather than linear in the mixture, so `S` is not a function of
   the mixture moments alone. A moment-only reduction therefore needs a bound of the form
   `sum_r lam_r (quadratic) >= F(moments)`, which is exactly the per-cell inequality above.

Suggestions for a cheaper whole-class proof, from what the numbers show:
(i) the worst case is at `L -> infinity` with `R = 2` and the limit is a boundary-layer
quantity independent of L, so it may be provable by a translation-invariant argument plus
an explicit two-layer boundary computation (both boundary layers are of width `m`);
(ii) the conjectured exact values `121/135` and `49/54` are "8/9 + 1/(27*(m-3))-like"
rationals, so there is probably a one-parameter family of extremal systems whose `ab` is
rational in closed form — worth searching for directly.

## 6. Files

* `certs.json` — nine admissible systems (m=4,5,6 at L=2..6) with full rational kernels,
  weights, `w`, `z`, `S`, `P`, `a`, `b`, `ab`.
* `verify.py` — independent exact re-verification of a certificate (covering in the
  original form, `z >= 0`, dual = primal, `ab` recomputed).
* `exact.py`, `active.py` — exact rational QP solver for `S` (KKT/active set, Fractions).
* `qp.py`, `core.py` — float QP (`S` as a bound-constrained dual QP), used only for search.
* `scan_r1.py`, `scan_r2.py`, `search_mix.py`, `search_quick.py` — the scans of section 4.
