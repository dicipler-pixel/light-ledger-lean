# Floor question (m=5..8): exact certified UPPER bounds on the infimum, and why the m=4 template cannot reach m=5

## 1. The problem as solved here (conventions)

- $m\ge1$, $L\ge1$, $N=Lm$; weights $\lambda_r>0$, $\sum_r\lambda_r=1$; symmetric kernels $p^r$ of length $m$
  ($p_i\ge0$, $\sum_i p_i=1$, $p_i=p_{m-1-i}$).
- $w^r$ indexed by $j\ge0$ with $w^r_j=1$ for $j\ge N$; free entries $w^r_0,\dots,w^r_{N-1}$.
- Covering rows for every $q\in[0,N]$: $\sum_r\lambda_r\sum_{i=0}^{m-1}p^r_i W^r_{q+i}\ge1$ (row $q=N$ is the
  trivial identity $1\ge1$, so it never binds).
- $P=\sum_r\lambda_r\sum_i(p^r_i)^2$, $S=\min\sum_r\lambda_r\sum_{j=0}^{N-1}(w^r_j)^2$ over covering-feasible $w$,
  $ab=P(m+2S-2N)$.

Convention check: at $m=4$, $L=3$, $R=2$ the same code returns $ab=0.926027065$, matching the already-known
"true $m=4$ infimum looks near $0.926$" (and $0.927303970$ at $L=2$, $R=2$).

## 2. Exact certification protocol

For each system below, in exact rational arithmetic (`work/certify.py`):

1. build the covering matrices $A$, $\beta$ and $M=AQ^{-1}A^T$ ($Q$ = diagonal of the block weights $\lambda_r$)
   in Fractions;
2. solve for a rational dual multiplier $\mu\ge0$ by an active-set iteration in Fractions (started from an NNLS
   active set; rows are added when violated and dropped when their multiplier goes negative);
3. form the primal point $w=Q^{-1}A^T\mu'$ and check exactly
   - primal feasibility $Aw\ge\beta$ on every covering row, with no tolerance, and
   - equality of the primal value $w^TQw$ with the Lagrangian value $2\mu'^T\beta-\mu'^TM\mu'$.

A feasible primal value together with a feasible dual multiplier of the same value pins $S=w^TQw$ **exactly**
(strong duality for a convex QP with linear constraints; here the equality is verified in Fractions, it is not an
NNLS log). All six systems pass both checks: `dual_eq` is true and `min_slack` is 0 in `cert_results.json`.

## 3. Results: exact admissible systems inside the task class ($R\le\lfloor m/2\rfloor$, $L\in\{1,2,3\}$)

| m | L | R | ab (12 dp) | ab - 8/9 | verdict |
|---|---|---|---|---|---|
| 5 | 3 | 2 | 0.896305002428 | +7.416e-03 | above the floor |
| 6 | 3 | 3 | 0.907427004683 | +1.854e-02 | above the floor |
| 6 | 4 | 3 | 0.907408045648 | +1.852e-02 | above the floor |
| 7 | 3 | 3 | 0.892863673080 | +3.975e-03 | above the floor |
| 8 | 3 | 4 | 0.900010611239 | +1.112e-02 | above the floor |
| 8 | 2 | 4 | 0.900380788749 | +1.149e-02 | above the floor |

For $m=5,L=3,R=2$ the exact value is $ab=$509302611514879172965879696784361153965386823382074776791615945571841273738708503541896333676188695938424299123001244839569228530858128317385679603117104393/568224666977688061944529421230762355466533353491435798772283478068491981930444195818113381454429622377132303065199346777149039323912094947944035050000000000, with $S=$14.332598156035191, $P=$P532$, $N=15$, and the mixture is
$\lambda_1=$231/2500, $p^1=$['0', '1171/10000', '3829/5000', '1171/10000', '0']; $\lambda_2=$2269/2500, $p^2=$['391/2500', '219/1000', '623/2500', '219/1000', '391/2500'] (exact kernels and weights for every row of the
table are in `cert_results.json`).

**No refutation**: every certified system has $ab>8/9$, so the floor survives at $m=5,6,7,8$ as far as this search
reaches.

## 4. What this means for the lower-bound programme

1. **The margins are tiny.** At $m=5$ an admissible system has $ab=0.896305002$, only $7.4\times10^{-3}$ above
   $8/9$. Any certificate "$ab\ge c_5>8/9$" must therefore be accurate to $0.83\%$; at $m=6$ to $2.1\%$; at $m=7$
   to $0.45\%$.
2. **The $m=4$ template cannot extend to $m=5$.** The certified $m=4$ bound
   $223172787906983286973293/250000000000000000000000=0.8926911516$ is $3.6\%$ below the true $m=4$ infimum
   ($0.926$). The same architecture with a finer moment box would land near $0.893$ at $m=5$, below $8/9$ and hence
   worthless. $m=5$ needs a different multiplier, not a finer box.
3. **The guard-rail family (v) is far from optimal.** Its law $8/9+2/(9n^2)-1/(9n^4)$ ($m=2n$) gives $0.912208$ at
   $m=6$ against a true value $\le0.907408$, and $0.902089$ at $m=8$ against $\le0.900011$.
4. **Empirical law.** Odd $m$ fits $\inf ab(m)=8/9+c/m^2$ with $c\approx0.19$: $m=5$ predicts a gap
   $7.6\times10^{-3}$ (actual $7.4\times10^{-3}$), $m=7$ predicts $3.9\times10^{-3}$ (actual $4.0\times10^{-3}$).
   That is about $4.7$ times the family-(v) rate $8/(9m^2)=0.889/m^2$. Even $m$ sits higher ($m=6$: $1.85\times10^{-2}$,
   $m=8$: $1.11\times10^{-2}$), so odd $m$ is the dangerous parity. On this law the floor is never violated and
   $8/9$ is approached from above like $0.19/m^2$; the $m=4$ point (gap $3.7\times10^{-2}$ against a predicted
   $1.2\times10^{-2}$) shows the law is only asymptotic.
5. **$L$ saturates.** $m=5$: $L=2\to0.896677$, $L=3\to0.896305$, $L=4\to0.896297$; $m=7$: $L=3\to0.892864$,
   $L=4\to0.892857$; $m=6$: $L=3\to0.907427$, $L=4\to0.907408$. The optimum fills a boundary layer of width about
   $m$ at $j\approx0$ and leaves $w\approx1$ in the bulk, so $L\ge3$ is already the limit and larger $L$ buys nothing.
6. **The mechanism is spectral zeros.** Every optimal component found has a zero on the kernel diagonal (edge
   $p_0=0$ or a centre zero); for $m=7$ one component is $(0,1/2,0,0,0,1/2,0)$, whose symbol is $\cos2\theta$ and
   vanishes at $\theta=\pi/4$. A mixture buys its gain by covering different frequency bands with kernels whose
   symbols vanish there: at $m=5$, $R=1$ gives $0.921192$ while $R=2$ gives $0.896305$ with the same $L$.

## 5. What I did NOT settle

- **No lower bound is proved here for $m=5$ or $m=6$ over the whole class.** My registered plan was to prove the
  tangent/linear form (vi) by a per-kernel certificate: a multiplier $z_u$ depending only on the tangent parameter
  $u$ makes the mixture drop out of the bound by linearity and leaves a quadratic nonnegativity on the kernel
  simplex. The numbers above show the required accuracy is $0.83\%$ while the known certificate machinery is $3.6\%$
  loose; I did not close that gap, and I make no claim that it can be closed at this precision.
- The table gives **upper** bounds on the infima (exact admissible systems), not the infima themselves. The search
  is a local multistart (Powell) over mixture parameters, so a global optimum could be lower; this matters most for
  the even-$m$ rows, where the search was least stable.
- Nothing is claimed for $m\ge9$: §4.4 is a fit, not a theorem.

## 6. Files

- `cert_results.json` --- exact rational data per system: weights, kernels (Fractions), $P$, $S$, $ab$, the dual-equality flag and the minimum covering slack.
- `work/certify.py` --- exact (Fraction) certification of $S$ for a rational mixture: builds $A,\beta,M$, runs the active-set iteration, checks $Aw\ge\beta$ and primal $=$ dual.
- `work/run_cert2.py` --- driver producing §3. `work/floor.py`, `work/kernels.py`, `work/search.py`, `work/hunt.py` --- the numerical search, used only to find candidates.
