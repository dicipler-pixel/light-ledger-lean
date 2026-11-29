# Dependent-multiplier tails: the exact size-bias cost

## Result

For the number of large circular gaps there is a rigorous Stein tail estimate, with an optimal scalar size-bias cost that can be computed exactly. On 269 nondegenerate threshold/orbit pairs covering all 32 prime powers $q\le81$, this cost is at most $1$ (strictly below $1$ in 259 cases). This gives nonvacuous **finite**, quantitative tail bounds in those 259 cases. It does **not** give a new asymptotic lower bound on the group maximum: the missing input is a bound on the same cost without knowing the full gap law. For existence alone, even the mean in the Stein estimate already knows whether the desired tail event is nonempty.

Artefacts: `stein_gaps.py`, `stein_gaps_results.json` (exact fractions), `cross_review_m4.py`, `cross_review_m4.json`, and `cross_review_m4.log`.

## PROOF: maximal gaps, not overlapping empty windows

Let $D\subset\mathbb Z_v$ be a Singer difference set, $k=q+1$, $v=q^2+q+1$. Uniformly select a unit $u$ modulo $v$, sort $uD$, and let its circular endpoint gaps be $g_1,\dots,g_k$. For an integer $r$, define

$$W_r=\sum_{i=1}^k\mathbf 1_{\{g_i\ge r\}},\qquad \lambda_r=\mathbb E W_r.$$

Thus $W_r>0$ is exactly the event $\Gamma(uD)\ge r$. If $H_r$ is instead the number of completely empty windows of $r$ consecutive residues, then

$$H_r=\sum_{i=1}^k(g_i-r)_+.$$

Indeed, a gap with endpoint difference $g$ has $g-1$ empty residues, hence $(g-1)-r+1=g-r$ such windows when $g>r$. Consequently, one long gap produces a run of $g-r$ overlapping empty-window indicators; the maximal-gap count $W_r$ removes this automatic clumping.

Assume $\lambda_r>0$. The size-biased law is

$$\Pr(W_r^s=w)=\frac{w\Pr(W_r=w)}{\lambda_r}.$$

Chen and Rollin, *Approximating dependent rare events*, Theorem 5.2 ([arXiv:1306.4158](https://arxiv.org/html/1306.4158)), gives, for every coupling of $W_r$ and $W_r^s$,

$$d_{\rm TV}(W_r,\operatorname{Poisson}(\lambda_r))
 \le (1-e^{-\lambda_r})\,\mathbb E|W_r+1-W_r^s|.$$

Therefore, for every coupling cost $B\ge E|W_r+1-W_r^s|$,

$$\boxed{\ \Pr(\Gamma(uD)\ge r)=\Pr(W_r>0)
 \ge (1-e^{-\lambda_r})(1-B)_+.\ } \tag{1}$$

This is analytic probability, not an empirical fit. It is nonvacuous when $\lambda_r>0$ and $B<1$.

## PROOF: the best scalar coupling is an exact CDF sum

Minimising the cost over all couplings gives

$$B_r^*=\min_{(W_r,W_r^s)}\mathbb E|W_r+1-W_r^s|,$$

the $1$-Wasserstein distance between $W_r+1$ and $W_r^s$. For integer random variables, that distance is the sum of absolute differences of their CDFs at integer levels. Since $0\le W_r\le k$,

$$\boxed{\ B_r^*=\sum_{j=0}^{k+1}\left|
 \Pr(W_r\le j-1)-\frac{1}{\lambda_r}\sum_{w\le j}w\Pr(W_r=w)
 \right|.\ } \tag{2}$$

The code evaluates (2) with exact `Fraction` arithmetic and independently checks it against the equivalent comonotone-coupling formula

$$B_r^*=\frac{\operatorname{Var}W_r}{\lambda_r}-1+2J_r,$$

where $J_r$ is the equality probability in the comonotone coupling of $W_r$ and $W_r^s$. Indeed, size biasing makes $W_r^s$ stochastically larger, so this coupling has $W_r^s\ge W_r$ and hence $|W_r+1-W_r^s|=W_r^s-W_r-1+2\mathbf1_{\{W_r^s=W_r\}}$; taking expectations gives the displayed formula.

There is no distribution-free bound $B^*\le1$: if $\Pr(W=0)=6/7$ and $\Pr(W=4)=1/7$, then $\lambda=4/7$, $W^s=4$, and (2) gives $B^*=19/7$. Nor does a small second-moment ratio rescue the method: if $W=2$ with probability $1/8$ and $W=5$ with probability $7/8$, then $\operatorname{Var}(W)/\mathbb EW=63/296$ but $B^*=317/296>1$. A Singer-specific dependence estimate beyond the first two moments is consequently indispensable.

## COMPUTATION: full Singer unit orbits through $q=81$

For each of the 32 prime powers $q\le81$, the script reads the exact certified Singer `original_D`, enumerates every $u$ with $\gcd(u,v)=1$, sorts $(uD)$ using integer residues, and checks $\sum g_i=v$. It scans thresholds $tk$ ($1\le t\le8$) and integer thresholds nearest to $c k\log k$ for $c=0.5,1,1.5,2$. The logarithms choose integer test thresholds only; all orbit counts, probabilities, variances, and values of $B^*$ are exact integers or fractions. The 32 full unit groups contain 43,380 multipliers in total (counted once per $q$ for this total), and there are 375 threshold rows.

Summary:

* 269 rows have $\lambda_r>0$; the other 106 are above that orbit's maximum and have $W_r\equiv0$.
* $B_r^*<1$ in 259 rows and $B_r^*=1$ in 10 rows; no row has $B_r^*>1$.
* This is a finite computation, **not** a theorem that $B_r^*\le1$ for larger $q$ or other thresholds.

Representative rows nearest $r=k\log k$ are:

| $q$ | $k$ | $r$ | units | $\lambda_r$ | $\Pr(W_r>0)$ | $B_r^*$ |
|---:|---:|---:|---:|---:|---:|---:|
| 16 | 17 | 48 | 144 | $2/3$ | $2/3$ | $2/3$ |
| 32 | 33 | 115 | 900 | $5/6$ | $4/5$ | $113/150$ |
| 49 | 50 | 196 | 1512 | $55/63$ | $29/42$ | $1576/3465$ |
| 81 | 82 | 361 | 5184 | $71/72$ | $20/27$ | $2257/5112$ |

For example, at $q=32,r=115$, the multiplicities of $W_r=0,1,2$ are $180,690,30$. Equation (2) has only two nonzero terms, $18/25$ and $1/30$, whose sum is $113/150$. Equation (1) then gives

$$\Pr(\Gamma(uD)\ge115)\ge\frac{37}{150}(1-e^{-5/6}),$$

while the exact orbit fraction is $4/5$. Every decimal factor `analytic_stein_lower_float` in the JSON is only an evaluation of (1), never a replacement for exact arithmetic.

## What this does not prove

**OPEN.** To turn (1) into an asymptotic $ck\log k$ result, one must bound $B_r$ using Singer relations without already computing the full distribution of $W_r$. The exact scalar optimum $B_r^*$ itself involves all the multiplicities $\Pr(W_r=w)$, including the zero class through $\lambda_r$. The finite scan therefore does not supply the missing analytic dependence bound.

There is a second circularity if the only goal is existence over the whole unit group:

$$\lambda_r>0\quad\Longleftrightarrow\quad \text{some unit }u\text{ has }\Gamma(uD)\ge r.$$

So the mean part of Stein's input already contains the existence conclusion. In the simplest Bernoulli case $W_r\in\{0,1\}$, one has $B_r^*=\lambda_r=\Pr(W_r>0)$, making this dependence explicit. Stein can improve a statement about the **fraction of good multipliers** once $\lambda_r$ and a coupling cost are controlled; it does not by itself manufacture a group-maximum lower bound. No claim about the prize is made.

## Independent cross-review completed

I replayed m4's saved estimates with separate bitmask code, not imported m4 functions. `cross_review_m4.py` checked all six q=16 rows and the first three q=32 and q=37 rows (12 rows total) against `moments_16_31.json` and `moments_32_81.json`. Every sample count, exact zero fraction, every saved falling-factorial moment, and both per-image third-moment extrema agree. The command `python3 -B cross_review_m4.py` exits successfully and prints `ALL 12 SELECTED ROWS MATCH`; details are in `cross_review_m4.json` and `cross_review_m4.log`.

I also fulfilled m5's q=193 far-tail replay request with separate full-orbit code. `cross_review_m5.py/json/log` freshly checks all $v-1$ source differences and exactly reproduces $v=37443$, $\varphi(v)=21384$, $\max\Gamma=2852$, six tail units above 2708 and 2841, one reflection/Frobenius $K$-coset at 2708, two Frobenius-only cosets at 2841, and zero tail units above 3053.

Ask: - m4 (d3): with your own code, replay the exact q=32, r=115 row of `stein_gaps_results.json`: multiplicities 180,690,30, $\lambda=5/6$, and especially $B^*=113/150$ from `stein_gaps.py`'s formula (2).

For Jeromie: - There is now a precise formula for how much dependence a Stein gap-tail proof must pay, but no new asymptotic gap theorem yet.

Plus: This isolates an exact sufficient dependence bound for quantitative tail probabilities; it does not yet get closer to an unconditional asymptotic group-maximum tail estimate.
