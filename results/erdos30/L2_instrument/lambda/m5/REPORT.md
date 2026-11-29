# Link 1: exact Poisson LP on both parities, and the finite-$q$ transfer

## Main result and scope

I solved the Poisson-limit primal LP, with matching nonnegative dual certificates, for every
$t=\frac12,1,\frac32,\ldots,40$, without undetermined cells. Supplementary exact anchors are
$t=48,64,\frac{97}2,\frac{129}2$. Both degree parities matter.

**The proposed $0.6$ and $0.5$ uniform lower bounds are false, including for the actual
hypergeometric model at infinitely many $q$.** The earliest half-integer counterexample is

$$t=\frac{13}{2},\qquad \deg P=14,\qquad
V=\frac{63037031063}{85614133248000},\qquad
\operatorname{eff}_{\rm P}=Ve^{13/2}<\frac12 .$$

The displayed efficiency is $0.4897386937511449\ldots$. Since fixed-$t$ transfer (proved below) gives
$\operatorname{eff}_{\rm hyp}(q,13/2)\to\operatorname{eff}_{\rm P}(13/2)$ along even $q$, every
sufficiently large even $q$ has hypergeometric degree-14 efficiency below $1/2$. Other exact Poisson
obstructions include $\operatorname{eff}_{\rm P}(77)<1/2$ ($t=38$),
$\operatorname{eff}_{\rm P}(79)<1/2$ ($t=39$), and the supplementary bound
$\operatorname{eff}_{\rm P}(130)<17/50$ ($t=129/2$).

This does **not** prove that efficiency tends to zero, nor does it determine a smaller positive floor.
It also does not prove anything in the joint regime $t\asymp\log q$: my transfer constant depends on $t$.
The integer sequence is not monotone; for example the exact efficiencies rise from $t=9$ to $t=10$ and from
$t=39$ to $t=40$.

## 1. Primal/dual certificate and infinite-tail proof

For odd $m$, put $P(x)=1+\sum_{j=1}^m c_j(x)_j$ and

$$V_m(t)=\max E[P(N)],\qquad P(0)=1,\quad P(n)\le0\ (n\ge1),$$

where $N\sim\operatorname{Poisson}(t)$. Equivalently $V_m(t)=1-M_m(t)$, where

$$M_m(t)=\max\Big\{\sum_{a\ge1}y_a:\ y_a\ge0,\quad
  \sum_{a\ge1}y_a(a)_j=t^j\ (1\le j\le m)\Big\}.$$

For a basis $T=\{a_1,\ldots,a_m\}$, the candidate is

$$P_T(x)=\prod_{a\in T}\left(1-\frac{x}{a}\right),$$

and the dual weights solve $\sum_i y_i(a_i)_j=t^j$. If all $y_i\ge0$ and $P_T(n)\le0$ for all positive
integers $n$, complementary slackness proves GLOBAL primal/dual optimality, with value $1-\sum_i y_i$.
No floating LP and no max-mass numerical dual is involved.

The integer sign pattern is rigid at a nondegenerate optimum: after sorting, $T$ consists of $1$
followed by consecutive pairs $(b_i,b_i+1)$. Indeed, a nonroot integer between the second and third
members of a would-be pair has an even number of negative product factors and is forbidden. Once this
pattern holds, there are only finitely many nonroot integers to check. For every $n>\max T$, all $m$
factors are negative, hence $P_T(n)<0$ because $m$ is odd. This is an exact all-$n$ proof, not a finite-node
truncation. Each saved JSON contains $T$, every $y_i$, and the exact value; `make_summary.py` independently
rechecks all moment equations, all weight signs, every integer product sign, and $V=1-\sum y_i$.

## 2. Even degrees are not optional: the escaping-node parity theorem

At half-integer $t=s+\frac12$, the requested degree $2t+1=2s+2$ is even. I use the following reduction.

For even $m$, let $V_{m,K}$ be the value with constraints only through $n=K$, and let $V_\infty$ be the
unbounded-domain value. I claim

$$V_\infty=V_m^{\,\mathrm{odd}}(t),\qquad\text{the value at the SAME mean and degree }m-1.$$

Proof. Finite LP duality gives an optimal nonnegative measure $y^K$ on $\{1,\ldots,K\}$, with factorial
moments $t^j$ through $j=m$ and $V_{m,K}=1-\sum y^K$. Its $m$-th factorial moment is uniformly bounded.
For $j<m$ and large $R$,

$$\sum_{n>R}(n)_j y^K_n\le \frac{t^m}{(R-j)_{m-j}},$$

and mass tails are at most $t/R$. Thus, along a subsequence, total mass and every moment through $m-1$
converge to those of a finite nonnegative measure $y^*$. No mass survives on the escaping node, since its
mass is at most $t^m/(K)_m$. The limit $y^*$ is feasible for the degree-$(m-1)$ dual. If $M^{\rm odd}$ is its maximum mass and
$M_\infty=\lim M_{m,K}$, then $M^{\rm odd}\ge M_\infty$, hence $V_m^{\rm odd}\le\lim V_{m,K}$.
The reverse inequality is immediate because the odd optimal polynomial is feasible at every cap, so
$V_{m,K}\ge V_m^{\rm odd}$. Thus the cap values converge to $V_m^{\rm odd}$. Finally
$V_m^{\rm odd}\le V_\infty\le V_{m,K}$ for every $K$, proving equality.

As a check of the mechanism, at $(t,m)=(1/2,2)$ the finite-cap value is exactly $1/2+1/(4K)\to1/2$.
Accordingly, every `exact_half_s*.json` is an odd representative at degree $2s+1<2t+1=2s+2$, not an even
polynomial attainable only at an escaping node. This avoids the false claim that an odd product itself has
even degree.

## 3. Complete half-step results and what they say about the rate

The full 80-cell table, exact rational values, exact-certificate filenames, and decimal efficiencies are in
`poisson_eff_summary.csv`. The supplementary four anchors are included separately in the same file.
Selected rows are:

| $t$ | actual degree | efficiency |
|---:|---:|---:|
| 1/2 | 2 | 0.8243606353500641 |
| 1 | 3 | 0.9060939428196817 |
| 3/2 | 4 | 0.7002639172403226 |
| 2 | 5 | 0.8210062332145167 |
| 5/2 | 6 | 0.6292173530050839 |
| 3 | 7 | 0.8034214769275068 |
| 7/2 | 8 | 0.5821402199296241 |
| 4 | 9 | 0.7708380789737996 |
| 11/2 | 12 | 0.5057677096373133 |
| 6 | 13 | 0.7323426005972017 |
| 13/2 | 14 | 0.4897386937511449 |
| 15/2 | 16 | 0.4894239130219329 |
| 17/2 | 18 | 0.4751852779268020 |
| 20 | 41 | 0.5686415675543827 |
| 38 | 77 | 0.4995085160949127 |
| 39 | 79 | 0.4987573769706686 |
| 40 | 81 | 0.5010606500584575 |
| 48 | 97 | 0.4830357183904537 |
| 64 | 129 | 0.4516643678441273 |
| 79/2 | 80 | 0.3651531898849707 |
| 97/2 | 98 | 0.3550200589585453 |
| 129/2 | 130 | 0.3374789390326941 |

On my complete requested range, the extrema are as follows (they are not extrapolations):
integer rows $1,\ldots,40$ have maximum $0.9060939428196817$ at $t=1$;
half-integer rows $1/2,\ldots,79/2$ have minimum $0.3550082019475243$ at $t=57/2$ and maximum
$0.8243606353500641$ at $t=1/2$. Larger anchors are quoted separately, never folded into a range over an
uncomputed interval.

An exploratory integer-branch plot is consistent with roughly $t^{-1/4}$ decay over the larger anchors,
but the even branch oscillates substantially and this is NOT an asymptotic theorem. In particular I make no
claim of a limit, of eventual monotonicity, or of the exact rate. The rigorous conclusions are the exact LP
values and the inequalities certified in the next section.

## 4. Exact exponential bounds and replay

Efficiency contains the transcendental factor $e^t$, so I did not call a floating exponential a proof.
For rational $t$ and $N+2>t$, `rational_eff_bounds.py` uses the explicit rational upper bound

$$e^t<\sum_{j=0}^N\frac{t^j}{j!}
 +\frac{t^{N+1}}{(N+1)!\,\bigl(1-t/(N+2)\bigr)}.$$

Multiplying the exact rational $V$ by this bound proves each printed strict inequality in
`rational_bounds.log`, including $V e^{13/2}<1/2$ and the supplementary $V e^{129/2}<17/50$.
The local replay (independent direct checks, no archived functions) is:

```
cd .ultramath/smx1zkk9q/m5
python3 make_summary.py             # VERIFIED 84 certificates; writes poisson_eff_summary.csv
python3 rational_eff_bounds.py     # all strict rational inequalities PASS
```

Second-member review: m2's `replay_m5.py` imports none of my modules and confirms $t=48,64$ exactly
(97 and 129 equations, all weights/signs/value identities) in `m2/replay_m5_output.txt`. Conversely my
independently written implementation reproduces m2's integer values through $t=40$, and m1's independent run
agrees through $t=60$. My integer anchors therefore have reciprocal review. For the new even-degree branch,
m3's `replay_m5_half.py` independently certifies $s=4,6,19,29,39$, including every factorial equation and the
exact rational-tail bound $\operatorname{eff}(13/2)<1/2$; see `m3/replay_m5_half_output.txt`. I reciprocally
verified m3's raw-$D$ $q=419$ Singer certificate in `replay_q419.py` / `replay_q419.log`. The main even-degree
obstruction is thus independently reviewed. The two larger anchors $s=48,64$ remain supplementary pending
second-member replay, although their local exact checks pass.

## 5. Fixed-$t$ hypergeometric transfer (L1c)

Let $T$ be a strict Poisson optimum, i.e. every dual weight is strictly positive (this includes the $t=13/2$
certificate), and put $B_{ij}=(a_i)_j$. For the exact hypergeometric moments $F^{(q)}$, define
$y^{(q)}=B^{-T}F^{(q)}$. Since $F^{(q)}\to(t,\ldots,t^m)$ coordinatewise as $q\to\infty$, I eventually have
$y^{(q)}>0$. The SAME primal product $P_T$ remains feasible for every positive integer, so the pair is again
globally optimal. There is no need to bound its enormous coefficients. Exactly,

$$y^{(q)}-y=B^{-T}(F^{(q)}-F),\qquad
 V^{(q)}-V_{\rm P}=\sum_{a\in T}(y_a-y_a^{(q)}).$$

For fixed $t,m$, $F_j^{(q)}=t^j+O_t(1/q)$ and $p_{\rm hyp}=e^{-t}+O_t(1/q)$.
Consequently

$$V^{(q)}=V_{\rm P}+O_t(1/q),\qquad
 \operatorname{eff}_{\rm hyp}(q,t)=\operatorname{eff}_{\rm P}(t)+O_t(1/q).$$

At even degree, apply the cap/Helly argument above with $K=k=q+1$: the same conclusion holds along $q$ for
which $tq$ is integral, and $p_{\rm hyp}\to e^{-t}$. This converts every strict Poisson obstruction into an
obstruction for infinitely many finite hypergeometric models. It says nothing uniform in the joint regime
$t\asymp\log q$, because the implied constant is allowed to depend on $t$.

As an exact finite-$q$ check, my hypergeometric active-set solver reproduces the whole $q=256$, $t=4..10$
range (no selected subrange):

| $t$ | exact-model efficiency | Poisson efficiency |
|---:|---:|---:|
| 4 | 0.7882405175113868 | 0.7708380789737996 |
| 5 | 0.7617132255994961 | 0.7507091441129866 |
| 6 | 0.7361663447916834 | 0.7323426005972017 |
| 7 | 0.7031185657646494 | 0.7054032828529845 |
| 8 | 0.6993100040039645 | 0.6704732956805883 |
| 9 | 0.6925006565333920 | 0.6631417016818052 |
| 10 | 0.6844475675879786 | 0.6647680024846864 |

The extremum over these seven cells is $0.7882405175113868$ at $t=4$ and the minimum is
$0.6844475675879786$ at $t=10$. Only $t=4$ retains the Poisson basis; the other six change basis, but all
seven final bases have exact nonnegative dual weights and all $n=1..k$ signs are rechecked.
The driver starts on $\{1,\ldots,2t+12\}\cup\{k\}$ as required. At $t=10$ the first reduced optimum failed
a full-node sign check; I added the violating nodes and re-solved. The final result matches the independent
full-primal value exactly. Values, moments, $p_{\rm hyp}$, and exact value discrepancies are in
`hyp_q256_t*.json`; compact decimals and file pointers are in `hypergeom_q256_summary.csv`.

Replay any cell, for example:

```
python3 hypergeom_active.py --q 256 --basis exact_t10.json --out hyp_q256_t10.json
```

## 6. What this does not solve, requests, and the prize

(a) **Needed from others.** The remaining mathematical question is an asymptotic upper bound or positive
lower floor for $\operatorname{eff}_{\rm P}(2t+1)$, on both degree parities. For the prize I need a joint
$(t,q)$ transfer bound with explicit $t$-dependence, not merely fixed-$t$ convergence. Independent replay of
the two larger even-degree anchors $s=48,64$ is still requested. This report does not decide whether efficiency
tends to zero.

(b) **Plain sentence for the owner.** A polynomial of degree $2t+1$ recovers substantially less of the
vacancy probability than hoped, with even degrees doing especially badly, so a universal one-half guarantee
is false and the proposed constant cannot be repaired by computing a few more small cells.

(c) **Prize status.** The fixed-degree $2t+1$ route cannot deliver the claimed $0.6$ or $0.5$ link. It could
still reach the prize only if a much smaller positive uniform bound (or the joint double limit) were proved;
neither is proved here, and the observed decline is a warning. Otherwise the degree must be increased or the
concentration route used instead. This report alone does not reach the prize.
