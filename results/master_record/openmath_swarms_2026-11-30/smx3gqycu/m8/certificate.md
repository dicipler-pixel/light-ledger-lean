# The floor question at m = 5, 6: exact certified witnesses, the exact dual reduction, and the L-monotone structure

Member m8, swarm smx3gqycu. Every number below is an exact rational, computed in
`fractions.Fraction`; floats appear only as printed diagnostics. Everything is
reproducible with `python3 verify.py` (files: `qp.py`, `certify.py`, `verify.py`,
transcript `verify.log`).

## 0. Result in one paragraph

No refutation. I certify exactly two admissible systems, both inside the task class
(`R <= floor(m/2)`, `L in {1,2,3}`):

    m = 5, R = 2, L = 3 :  ab = 0.896313653412...   (margin over 8/9: 0.00742)
    m = 6, R = 2, L = 3 :  ab = 0.907474192189...   (margin over 8/9: 0.01859)

So `inf_5 <= 0.8963137` and `inf_6 <= 0.9074742`, far below the m=4 level (0.926)
and only 0.8% above the floor at m=5. The extremal shape is a mixture of one
near-uniform kernel with a heavily concentrated one; the mixture's `R_z` is strongly
**superadditive** (at the m=5 witness it exceeds the weight-average of its components'
`R_z` by 0.3828), which is exactly why mixtures, not single kernels, are extremal, and
why every per-component or `P`-only certificate throws away the whole margin. A search
up to m = 9 gives 0.8929 (m=7) as the smallest value seen; nothing dips below 8/9.
The whole-class lower bound `c_m > 8/9` is **not** proved here; §5 states the exact
obstruction.

## 1. The reduction (exact, proved)

Indices `j >= 0`; `w^r = 1 + f^r` with `f^r_j = 0` for `j >= N = Lm`; energy
`sum_{j=0}^{N-1} (w^r_j)^2`; coverage `sum_r lam_r sum_i p^r_i w^r_{q+i} >= 1`,
`q in [0,N]`. Since `sum_i p_i = 1`, coverage is
`sum_r lam_r sum_{i: q+i<N} p^r_i w^r_{q+i} >= 1 - b_q` with
`b_q = sum_r lam_r sum_{i: q+i>=N} p^r_i`.

Lagrange with multipliers `y_q >= 0` (`q in [0,N]`) and minimising over `w^r_j`, `j<N`:

    w^r_j = c^r_j / 2 ,    c^r_j = sum_{q=0..N, 0<=j-q<m} y_q p^r_{j-q},
    S = max_{y>=0} [ sum_q y_q (1-b_q) - (1/4) sum_r lam_r sum_{j<N} (c^r_j)^2 ] .

The identity `sum_q y_q (1-b_q) = sum_r lam_r sum_{j<N} c^r_j` holds because the window
of index `q` inside `[0,N)` carries exactly mass `1-b_q` of every kernel. Hence

    S = max_{y>=0} [ N - (1/4) sum_r lam_r sum_{j<N} ((p^r*y)_j - 2)^2 ] ,

that is, with `R_z := N - S`,

    R_z = (1/4) * min_{ y in R^{N+1}, y >= 0 }  sum_r lam_r sum_{j<N} ((p^r * y)_j - 2)^2 ,
    ab  = P * (m - 2 R_z) ,      P = sum_r lam_r ||p^r||^2 ,   b = 1 + 2(S-N)/m .

Note the residual is the **lam-weighted average of the per-kernel residuals**, not the
residual of the averaged kernel: for a mixture these differ, and conflating them is a
real error mode (it inflates `ab`). Sanity check of the whole setup: the reflected lift
(`m=4k`, `p = 1/(6k)` on `[0,k)` and `[3k,4k)`, `1/(3k)` on `[k,3k)`, `w = 5/9, 10/9, 1`
on the three blocks) gives `R_z = 2k/9`, `S = 34k/9`, `ab = 80/81` **exactly** at `k=1`
(`verify.py` asserts this).

## 2. The two certified witnesses

Every covering inequality is checked in exact rational arithmetic for all `q in [0,N]`;
`S` is pinned by an exact rational KKT dual `y >= 0` (`y_j >= 0`, `grad_j >= 0`,
`y_j grad_j = 0`), not by an optimiser log; and the primal `w^r = (p^r*y)/2` (with
`w^r_j = 1` for `j>=N`) is rebuilt and its exact energy is checked to equal `S`.

### m = 5, L = 3, N = 15, R = 2

    lam_1 = 29/32          p^1 = (31/200, 11/50, 1/4, 11/50, 31/200)      P_1 = 4147/20000
    lam_2 = 3/32           p^2 = (0, 59/500, 191/250, 59/500, 0)           P_2 = 76443/125000
    P = 3923891/16000000,  R_z = 0.672602341069...,  S = 14.327397658931...,  a = 1.2262159375,
    b = 0.7309590635...,   a + b = 1.9571750011
    ab = 829566069317748039981836302885143676875683534761459426629682295246457056911578316486261724308267489
         / 925530997056147635538087728586999486536247862185735886141101224634111743597700787191670008064000000
       = 0.896313653412...
    all 16 covering values equal 1 exactly (all constraints active), y has 15 positive entries.

### m = 6, L = 3, N = 18, R = 2

    mu_1 = 7/10            p^1 = (23/200, 23/200, 27/100, 27/100, 23/200, 23/200)   P_1 = 1987/10000
    mu_2 = 3/10            p^2 = (1/5, 1/5, 1/10, 1/10, 1/5, 1/5)                   P_2 = 9/50
    P = 19309/100000,  R_z = 0.650126386168...,  S = 17.349873613832...,  a = 1.15854,
    b = 0.7832912046...,  a + b = 1.9418312046
    ab = 32527167034706965095081619335086712896684619
         / 35843627636648124435568026753818821011437500  = 0.907474192189...
    y is supported on the even indices 0,2,4,...,16 (odd entries exactly 0), all 19 covering
    values equal 1 exactly.

Consequences (upper bounds on the class infima, and the only certified statements here):

    inf{ab : m=5, R<=2, L in {1,2,3}, all symmetric kernels, all weights} <= 0.896313653412
    inf{ab : m=6, R<=3, L in {1,2,3}, all symmetric kernels, all weights} <= 0.907474192189

Both exceed 8/9 = 0.888888..., so the floor survives at m=5 and m=6 with margins
0.0074 and 0.0186. `R = 3` at m = 5 gives no improvement (search value 0.8963043), so
the `R <= floor(m/2)` restriction is not what binds.

## 3. Why mixtures are the extremal objects (and a false lemma I discarded)

At the m=5 witness (L=3): component 1 alone has `ab_1 = 0.9782`, component 2 alone
`ab_2 = 0.9459`, the weight-average of the two is 0.9728, yet the mixture scores
0.8963. The mechanism is that `R_z` is superadditive under mixing: the mixture's
`R_z = 0.67260` while the weight-average of the components' own `R_z` is 0.28976,
a gap of +0.38285. So mixtures are strictly necessary for extremality, and per-component
arguments are fatal. (I initially believed the opposite — that for fixed `y` the bound,
being a product of two affine functions of the weights with positive first factor, is
minimised at a weight vertex, so `ab(mixture) >= min_r ab(component)`. The product
inequality is true, but it yields `max_y min_r <= min_r max_y`, which is the wrong
direction; the numerics above killed the lemma. Recorded so nobody rebuilds it.)

## 4. The L axis, settled

**Lemma.** `R_z(L) <= R_z(L+1)`, so `ab(L) = P(m - 2R_z(L))` is nonincreasing in `L`.

*Proof.* Rows `j <= N-1` involve only `y_0..y_N`; enlarging `L` to `L+1` keeps those rows
and their columns unchanged and adds rows `N..N+m-1` (nonnegative cost) plus columns
`y_{N+1}..` that do not occur in rows `< N`. Hence the minimum can only rise. Equivalently
the primal argument: `w = 1` extended past `N` is feasible for larger `L` with the same
energy deficit structure. ∎

Verified numerically for L = 1..5 on both witnesses (`verify.log`): m=5 gives
`ab = 0.91992, 0.89673, 0.89631, 0.89631, 0.89631`; the L-limit is reached by L=3 to 1e-5.

**L-free cap.** Taking `y = 2.1` in the dual gives, for every `L`,
`R_z(L) <= T := sum_r lam_r sum_{j=0}^{m-2} (1 - cum^r_j)^2` with `cum^r_j = sum_{i<=j} p^r_i`
(the rows `j >= m-1` are matched exactly by `y = 2`). So `R_z` is monotone and bounded, and
`ab(L) >= P(m - 2T)` for **all** `L`, which is what makes the L-direction harmless in
principle; the cap is numerically crude (it is attained only at `y = 2`), so it does not
by itself give a competitive bound.

## 5. What is NOT settled, and the precise obstruction

I did **not** prove `ab >= c_m` with `c_m > 8/9` over the whole m=5 or m=6 class. The
obstruction is quantitative, not technical:

* `ab = P(m - 2R_z)` and `R_z` is a minimum over `y`, so any certificate is a choice of
  test vectors `y`. Since the exact infimum at m=5 is `<= 0.89631`, a certificate of
  `8/9` must be within 0.8% of optimal at the extremal configuration, i.e. its `y` must
  nearly be the exact minimiser there.
* At the extremal mixture there is no `y` that is simultaneously good for both
  components. At the m=5 witness the two components have `P_1 = 0.20735`, `P_2 = 0.61154`;
  a *single* `y` certifying `8/9` through the sufficient condition
  `P_r(m - f_r(y)/2) >= 8/9` for every `r` would need `f_1(y) <= 1.425` and `f_2(y) <= 7.09`,
  while the optimal compromise satisfies `lam_1 f_1 + lam_2 f_2 = 4R_z = 2.6904`; any `y`
  with `f_1 <= 1.425` has `f_2 >= (2.6904 - 0.9062*1.425)/0.0938 = 14.9 > 7.09`. So the
  "one `y` good for all components" family of certificates **cannot** reach 8/9 anywhere
  near the extremal configuration. Consequently a rigorous whole-class bound must be
  piecewise (a cell decomposition of the 5-dimensional m=5 parameter space
  `(s_1,t_1,s_2,t_2,lam)`, 8-dimensional at m=6, times L), with the test vector tuned per
  cell so that `f` collapses the variance term. I did not complete that; the best
  certified statements I have are the exact upper bounds of §2.

## 6. Search record (upper bounds only — not proofs)

All values are float search minima of `ab` over the stated class (exact rational
arithmetic used to certify only the witnesses above); `R = 2` was never beaten by
`R = 3` at m = 6, nor `R = 3` by `R = 2` at m = 5.

    m=4: 0.92603 (R=2,L=3)   [reproduces the swarm's ~0.926 estimate]
    m=5: 0.89631 (R=2,L=3)   <- certified, §2
    m=6: 0.90741 (R=2,L=4)   <- certified at L=3, §2
    m=7: 0.89286 (R=2,L=5)   [= 25/28 to 8 digits; margin over 8/9 = 1/252]
    m=8: 0.90053 (R=2,L=2)
So the class infimum decreases with m towards 8/9 from above, is non-monotone in m
(parity), and nothing seen up to m = 9 dips below 8/9. The floor remains intact, but at
m=7 the margin is 0.4%, so a refutation at larger m cannot be excluded from this data.

## 7. Files

    qp.py         exact QP machinery: A matrices, exact nonneg least squares with KKT verification,
                  R_z, ab, symmetric-kernel constructors
    certify.py    certifies one admissible system end to end (dual KKT + primal rebuild +
                  every covering inequality in Fractions + energy = S)
    verify.py     runs the reflected-lift sanity check, both witnesses, L-monotonicity and
                  the mixture diagnostics; asserts everything
    verify.log    transcript of verify.py
