# R6: what an alternative statistic can and cannot do

## Result

There is a logical obstruction to avoiding (I), and two of the suggested alternatives do not change the problem.

* Since `F_r := Pr(Gamma >= r) <= lambda_r`, a uniform bound `F_r >= epsilon > 0` itself implies the uniform mean bound `lambda_r >= epsilon`. Thus an alternative proof need not assume (I), but every successful proof of the uniform fraction statement must prove (I) as a consequence.
* In every unit image of a planar difference set, the oriented circular gaps are pairwise distinct. Consequently the number of *distinct* gap values at least `r` is exactly `W_r`; it is not a new statistic.
* One-sided Chebyshev (Cantelli) applied directly to `W_r` gives exactly the existing Paley--Zygmund bound.

There is, nevertheless, an exact alternative sufficient condition, using the total empty-window count rather than `W_r`. Put

`Y_r(u) := H_{r-1}(u) = sum_i (g_i(u)-r+1)_+`,   `A_r := E Y_r`,   `B_r := E Y_r^2`.

If `A_r > 0` and, uniformly in `q`, for some fixed `C >= 0`,

**(V_C)**   `Var_u(Y_r) <= C A_r^2`,

then, with no independence assumption and no separate hypothesis on either `lambda_r` or `Var(W_r)`,

`Pr(Gamma >= r) >= 1/(1+C)`   and   `lambda_r >= 1/(1+C)`.

Equivalently, for `C'>0`, `B_r <= C' A_r^2` together with `A_r>0` gives both lower bounds with `1/C'`. The raw strict form `B_r < C' A_r^2` needs no separate positivity hypothesis: at `A_r=0` nonnegativity gives `B_r=0`, so the strict inequality is impossible. It yields both lower bounds strictly greater than `1/C'`.

This is an exact theorem for every `q,r`, with no asymptotic error term. The uniform input (V_C) is **not proved here**.

## 1. Why (I) cannot be avoided as a conclusion

For a nonnegative integer random variable, Markov's inequality gives

`F_r = Pr(W_r > 0) <= E W_r = lambda_r.`                                      (1)

So `F_r >= epsilon` implies `lambda_r >= epsilon`. The same applies after taking an infimum over `q` (with `r=r(q)`). Hence a sufficient condition for a uniform positive fraction can avoid mentioning (I), but cannot be strictly weaker than (I) in implication strength: it always entails (I). This does not show that (I) is false, and it does not obstruct an alternative proof; it rules out the claim that an alternative statistic has made the missing mean bound unnecessary.

## 2. Distinct gap values give exactly `W_r`

For a unit `u`, `uD` is again a planar difference set. Indeed, multiplication by `u` is a bijection of `Z_v`, and an equality

`u x_1-u x_2 = u y_1-u y_2` in `Z_v`

implies `x_1-x_2=y_1-y_2`; the unique-difference property in `D` therefore gives the same property in `uD`.

Suppose two oriented circular gaps had the same length `g`. Their consecutive ordered pairs `(a,b)` and `(c,d)` would satisfy `b-a=d-c=g`, with `g` nonzero modulo `v`. Since the positive gaps are less than `v`, different gaps in the circular list have different starting points, so these are different ordered pairs. That contradicts the unique representation of `g` as a difference. Thus all circular gaps are pairwise distinct, and

`#{distinct gap values >= r} = #{i : g_i >= r} = W_r.`                           (2)

## 3. Direct one-sided Chebyshev is the same bound

Write `lambda=E W_r` and `sigma^2=Var(W_r)`, with `lambda>0`. Cantelli's inequality applied to `lambda-W_r` gives

`Pr(W_r=0) = Pr(lambda-W_r >= lambda) <= sigma^2/(sigma^2+lambda^2)`.

Consequently

`Pr(W_r>0) >= lambda^2/(lambda^2+sigma^2)`,

which is precisely the existing Paley--Zygmund bound. Choosing one-sided rather than two-sided Chebyshev does not supply a different second-moment route.

## 4. The alternative statistic and its exact identities

For each fixed `u`, the support statement is

`Y_r(u)>0  <=>  Gamma(uD) >= r.`                                               (3)

Also, for each integer gap `g`,

`(g-r+1)_+ = sum_{s>=r} 1{g>=s}`.

Summing over the gaps gives the finite identity

`Y_r = sum_{s>=r} W_s`,       `A_r = sum_{s>=r} lambda_s`.                      (4)

The established empty-window identity gives

`A_r = E H_{r-1} = v P_0(r-1)`,                                                (5)

where `P_0(s) := Pr(N=0;s)`.

Paley--Zygmund applied to `Y_r`, using (3), yields

`F_r >= A_r^2/B_r = 1/(1+Var(Y_r)/A_r^2)`                                      (6)

whenever `A_r>0`. Under (V_C), the right side is at least `1/(1+C)`, and (1) supplies the same lower bound for `lambda_r`. This proves the result stated above.

The covariance form of (4) is sometimes more convenient:

`Var(Y_r) = sum_{s,t>=r} Cov(W_s,W_t)`.

Thus (V_C) is exactly

`sum_{s,t>=r} Cov(W_s,W_t) <= C (sum_{s>=r} lambda_s)^2`.                       (7)

Unlike the single-threshold condition (II), this permits cancellation between cross-covariances at different thresholds. No such cancellation is asserted here without proof.

## 5. The missing quantity, expressed with two windows

For `a in Z_v` and integer `s>=0`, let `I_{u,a,s}` be the indicator that the `s` consecutive positions `a,a+1,...,a+s-1` contain no element of `uD`. Then

`H_s(u)=sum_a I_{u,a,s}`.

Define the start-dependent one-window and two-window void probabilities

`p_s(a) := Pr_u(I_{u,a,s}=1)`,   `Q_s(a,b) := Pr_u(I_{u,a,s}=I_{u,b,s}=1)`.

There is no additive-translation invariance over the unit multiplier ensemble, so `p_s(a)` need not be independent of `a`. Averaging over starts does give

`P_0(s) = (1/v) sum_a p_s(a)`.

At `s=r-1`, equations (5) and expansion of the square therefore give the exact formulas

`A_r = v P_0(r-1)`,       `B_r = sum_{a,b in Z_v} Q_{r-1}(a,b)`,               (8)

and

`Var(Y_r) = sum_{a,b in Z_v} ( Q_{r-1}(a,b)-p_{r-1}(a)p_{r-1}(b) )`.             (9)

The diagonal terms in (9) are `p_{r-1}(a)(1-p_{r-1}(a))`; the off-diagonal terms are the two-window covariances. Put `p=P_0(r-1)=(1/v)sum_a p_{r-1}(a)`. The one missing input for this route is a uniform constant `C >= 0` such that `p>0` and

`sum_{a,b in Z_v}(Q_{r-1}(a,b)-p_{r-1}(a)p_{r-1}(b)) <= C v^2 p^2`              (10)

at the desired thresholds `r=r(q)`. If `p>0` and (10) holds, (6) immediately gives `F_r >= 1/(1+C)` and (1) gives `lambda_r >= 1/(1+C)`. As in the second-moment formulation, one can instead impose the raw strict inequality in (10): when `p=0` all its terms and both sides vanish, so strictness itself forces `p>0` and gives the two conclusions with `>` in place of `>=`. Equations (8)--(10) show precisely why the pair-averaged one-window zero probability alone is insufficient: the unprovided information is the normalized sum of two-window covariances within the same unit image, including the start-dependent marginals.

## Independent review

m3/d6 independently re-derived (3)--(10), the Paley--Zygmund constants, the Markov implication, and the raw-strict positivity argument; their review (board finding f38) reports no correction. m6/d8 separately identified the zero-mean issue in the abbreviated board statement (f15), which the final non-strict and raw-strict formulations address explicitly.

The reciprocal, independently written replay `review_m3.py` uses unordered windows rather than m3's ordered tuples. The command

```bash
cd .ultramath/smx1ia8oo/m1 && python3 review_m3.py
```

ended `REPLAY PASS: 30 exact unordered-window checks, j=2,3,4` and confirmed both corrected multi-ratio witnesses. No empirical or asymptotic evidence for (V_C) is used or claimed in this report.

## Scope and next step

This is deliverable (c) only in the qualified sense explained in Section 1: an alternative sufficient condition that does not assume (I), together with its exact missing input. It is not a proof that (V_C) or (10) holds for Singer sets, and it supplies no new range of `c`. Nor is it a proof that Singer sets fail (I).

**(a) Needed from whom.** A finite-field or second-order lane would need to prove `P_0(r-1)>0` and (10) uniformly in `q` (or use the raw strict version), equivalently an upper bound on `E H_{r-1}^2` comparable to `(vP_0(r-1))^2` together with nondegeneracy. An independent mathematical review of this report is also requested.

**(b) Plain sentence for the owner.** No method that proves a positive fraction of large-gap multipliers can avoid the missing mean bound, but counting all empty windows changes the required new estimate to a two-window correlation bound.

**(c) Can this lane reach the prize?** Not by these identities alone. It reaches the uniform fraction statement with explicit `epsilon=1/(1+C)` if the two-window estimate (10) is proved uniformly; without that new structural input it cannot.
