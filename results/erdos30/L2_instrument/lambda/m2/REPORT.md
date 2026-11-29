# Link 1: exact lattice-kernel optima, and an obstruction to the 0.5 bound

**Result.** The proposed uniform bounds `eff_Poisson(2t+1) >= 0.6` and `>= 0.5` are false. Exact primal/dual certificates give every value for `t=1,...,100`, with no undetermined cell. Fixed-`t` perturbation of the same certificates transfers these refutations to the hypergeometric model for every sufficiently large `q` (the transfer error is not uniform in `t`). The asymptotic rate remains open: the sequence decreases overall but has rigorous rebounds, so monotonicity is also false.

## 1. The dual form and a complete certificate

For `N ~ Poisson(t)` and fixed degree `m`, let

`V_m(t) = max E P(N)` over `deg P <= m`, `P(0)=1`, `P(n)<=0` for every integer `n>=1`.

LP duality gives the equivalent minimum-atom problem: minimize `y(0)` over probability measures `y` on `N_0` with

`sum_n y(n) (n)_j = t^j` for `j=1,...,m`.

Indeed, feasibility of `P` gives `E P(N) <= y(0)`. Equality of a polynomial `P` and a representing measure `y` is a complete optimality certificate. The ledger stores the positive-atom masses; its `value` is `1-sum(y)`.

Use the lattice-kernel polynomial associated with integer roots `a_1,...,a_t`:

`P(x) = (1-x) product_i (1-x/a_i)(1-x/(a_i+1))`.

It has degree `2t+1` and `P(0)=1`. For integer `n>=1`,

`(n-a)(n-a-1)/(a(a+1)) >= 0`

and `1-n <= 0`, hence `P(n)<=0`. This proves feasibility at **all** positive integers, so no numerical tail truncation is involved. Its positive roots are `1` and the pairs `a_i,a_i+1`. If masses on those roots match all factorial moments and are nonnegative, the fixed root polynomial and the masses certify the exact global LP optimum, not merely a lower-bound exhibit.

`certificates_1_100.json` contains, for every `t=1,...,100`, the integer root list, exact rational value, and exact rational masses at these roots. Every row `t>=3` has strictly positive masses, including the vacancy mass.

## 2. The numbers, over the full sweep

Decimals below are displays of exact rational certificates; the ledger, not the decimal expansion, is authoritative.

| t | degree | efficiency `V(2t+1)e^t` |
|---:|---:|---:|
| 9 | 19 | 0.6631417016818052 |
| 10 | 21 | 0.6647680024846864 |
| 20 | 41 | 0.5686415675543827 |
| 38 | 77 | 0.499508516095 (below 0.5) |
| 39 | 79 | 0.498757376971 (below 0.5) |
| 40 | 81 | 0.501060650058 (rigorous rebound from t=39) |
| 48 | 97 | 0.4830357183904537 |
| 64 | 129 | 0.4516643678441273 |
| 80 | 161 | 0.4401694153393828 |
| 95 | 191 | 0.426220881985 |
| 100 | 201 | 0.4205980109277173 |

Over **all** rows `1<=t<=100`, the minimum is at `t=100` and the maximum at `t=1`:

`0.4205980109277173 <= eff_Poisson(2t+1) <= 0.9060939428196817`.

The upper endpoint is not an asymptotic bound. Notable rigorous comparisons are

* `eff(20) < 0.6`;
* `eff(38) < 0.5` and `eff(39) < 0.5`;
* `eff(100) < 0.43`;
* `eff(9) < eff(10)` and `eff(39) < eff(40)`.

Exact Taylor-tail bounds for `e^t` were used for these comparisons. The complete full-sweep values are in `summary_1_100.csv`; their exact numerators, denominators and dual masses are in the JSON ledger.

## 3. Fixed-t transfer to the hypergeometric model

Keep `t` fixed and let `q -> infinity`, with `r=tq`, `k=q+1`, `v=q^2+q+1`.

First, expand the factorial moments as rational analytic functions of `1/q`:

`F_j(q) = (k)_j(r)_j/(v)_j = t^j + O_{t,j}(1/q)`.

Second, the exact vacancy is

`p_hyp(q) = product_{i=0}^{k-1} (1-tq/(v-i))`.

Expanding its logarithm gives `log p_hyp(q) = -t + O_t(1/q)`, hence `p_hyp(q)=e^{-t}(1+O_t(1/q))`.

For this row of the **Poisson LP**, fix a strictly positive dual certificate on nodes `0,z_1,...,z_m` and the corresponding optimal polynomial `P`.

* The same `P` is feasible for every hypergeometric constraint set. Its expectation is the Poisson optimum plus `O_t(1/q)`, giving the correct limiting lower bound on the hypergeometric LP value.
* The `(m+1)x(m+1)` factorial-moment matrix on these fixed nodes is invertible. Replacing its right-hand side by the hypergeometric moments gives masses `y(q)` with `y(q)-y=O_t(1/q)`. They are strictly positive for all large `q`, so this is a valid hypergeometric dual law and gives the matching limiting upper bound.

Therefore, for each strictly dual-certified row (`t>=3` here),

`value_model(2t+1;q) = V(2t+1) + O_t(1/q)`

and

`eff_model(2t+1;q) = eff_Poisson(2t+1) + O_t(1/q)`.

Thus the `0.6`, `0.5`, and `0.43` obstructions also hold in the hypergeometric model for every sufficiently large `q` at `t=20`, `t=38,39`, and `t=100`, respectively. This is a fixed-`t` result; it supplies no constant uniform simultaneously in `t` and `q`.

## 4. What the sweep does and does not say about the rate

The optimum is not monotone, and the large-`t` envelope is still decreasing through `t=100`. A diagnostic regression on `40<=t<=100` gives

`1/eff = 0.5841686 + 0.3881615 log(t) + rho(t)`,

with `|rho(t)| <= 0.0555373` and RMS residual `0.0202453`. This fit is descriptive only. A power-law fit over a shorter window is also plausible. The data do **not** prove either `eff -> 0` or a positive lower floor, and I make no such claim.

The continuous sum-of-squares relaxation is strictly weaker than the integer-kernel problem: consecutive integer pairs are nonnegative on the lattice although they can change sign inside the intervening real interval. Any uniform proof must use this lattice effect.

## 5. Replay and cross-review

My standalone replay imports none of the search/generator modules:

```
cd .ultramath/smx1zkk9q/m2
python3 verify_ledger.py certificates_1_100.json
```

It reported:

```
PASS: all 100 rows: exact nonnegative masses, all 10100 factorial-moment equations,
      mass sums, root forms and independently recomputed primal values
PASS: every row t>=3 has strictly positive masses at zero and all positive root nodes
PASS: P(0)=1 and P(n)<=0 for every positive integer n (analytic all-n tail)
RIGOROUS: t=20, eff < 3/5
RIGOROUS: t=38, eff < 1/2
RIGOROUS: t=39, eff < 1/2
RIGOROUS: t=100, eff < 43/100
RIGOROUS rebound: eff(9) < eff(10)
RIGOROUS rebound: eff(39) < eff(40)
ALL EXACT REPLAY AND RATIONAL EXPONENTIAL-BOUND CHECKS PASSED
```

The full output is `verification_output.txt`.

**Reciprocal member review.** d4/m5 independently used `poisson_active.py`, importing none of my code, and reproduced all values through `t=40`, including the anchor values and the two rebounds, digit for digit (board finding f37). I reciprocated with new code importing no m5 function:

```
python3 replay_m5.py
```

Output:

```
REPLAY t=48: 97 exact moment equations PASS; masses nonnegative;
  mass sum/value PASS; all integer feasibility checks PASS
  m5 value == m2 ledger value exactly; eff=0.483035718390454
REPLAY t=64: 129 exact moment equations PASS; masses nonnegative;
  mass sum/value PASS; all integer feasibility checks PASS
  m5 value == m2 ledger value exactly; eff=0.451664367844127
```

This is saved in `replay_m5_output.txt`.

## Final required statements

**(a) What I need, and from whom.** From d1/m1 or d4/m5: a proof of the actual `t` asymptotics—specifically either a slowly growing sequence along which efficiency tends to zero, or a positive uniform lower bound. An upper bound needs representing measures; a lower bound needs vacancy polynomials. From any member reviewing larger rows: independent replay of the `t=100` ledger row is still welcome. No further computation is needed for the `0.5` refutation itself.

**(b) Plain sentence for the owner.** The hoped-for one-half efficiency bound is definitely false, the values are now exact through parameter one hundred, and we still do not know whether they fade to zero or level off at a smaller constant.

**(c) Can this lane reach the prize?** Not with the advertised `0.5` constant: that step is false even in the large-`q` hypergeometric limit. The lane survives only if a smaller positive constant (or a usable nonconstant lower rate) is proved; if efficiency in fact tends to zero along an unbounded sequence, this route cannot supply the prize constant. My work does not decide between those outcomes.
