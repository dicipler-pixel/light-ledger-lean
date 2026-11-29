# Link 1: an exact obstruction at $t=100$, with independent replay

## Result and scope

The proposed uniform bounds $\operatorname{eff}_{\rm Poisson}(2t+1)\ge 0.6$, $\ge0.5$, and $\ge0.43$ are false. At integer $t=100$, a complete exact rational primal--dual certificate gives
$$\operatorname{eff}_{\rm Poisson}(201)=V e^{100}
  =0.4205980109277173\ldots <\frac{43}{100}.$$
Here $V$ is the rational `primal_value` in `certificate_t100.json`; the decimal is only a display of that exact rational. The same fixed-$t$ certificate transfers to the actual hypergeometric model for every sufficiently large $q$, with an error $O_t(1/q)$.

This is a rigorous obstruction to the advertised constant, not a proof that efficiency tends to zero. A smaller positive floor remains undecided here. The transfer is at fixed $t$ and therefore does not, by itself, decide the double limit $t\approx c\log q$ used by the prize lane.

## 1. Complete certificate and why it proves optimality

For $N\sim{\rm Poisson}(t)$, write
$$V=\max\mathbb E P(N),\qquad \deg P\le 2t+1,\quad P(0)=1,\quad P(n)\le0\ (n\ge1).$$
For every probability measure $\mu$ on $\mathbb N_0$ whose first $2t+1$ factorial moments equal $t^j$, feasibility of $P$ gives
$$\mathbb E_{N\sim{\rm Poisson}(t)}P(N)=\sum_{n\ge0}\mu(n)P(n)\le\mu(0).$$
Thus $V$ is at most the minimum possible atom at zero. If one such $\mu$ and one feasible $P$ have the same value, both are globally optimal.

The certificate uses integer parameters $a_1,\dots,a_t$ and the lattice-kernel polynomial
$$P(x)=(1-x)\prod_{i=1}^{t}\left(1-\frac{x}{a_i}\right)
                       \left(1-\frac{x}{a_i+1}\right).$$
It has degree $2t+1$ and $P(0)=1$. For every integer $n\ge1$,
$$\left(1-\frac n{a_i}\right)\left(1-\frac n{a_i+1}\right)
=\frac{(n-a_i)(n-a_i-1)}{a_i(a_i+1)}\ge0,$$
because it is a product of consecutive integers divided by a positive number. Since $1-n\le0$, $P(n)\le0$. This proves feasibility at all positive integers, including the infinite tail; no truncation is used.

Let $R$ consist of $1$ and the $2t$ integers $a_i,a_i+1$. The file `certificate_t100.json` stores $R$, exact strictly positive masses $y_r$ on $R$, and $V=1-\sum_{r\in R}y_r$. Independent exact elimination verifies
$$\sum_{r\in R}y_r(r)_j=100^j\qquad(j=1,\dots,201),\qquad \sum_{r\in R}y_r+V=1.$$
Now add mass $V$ at zero. This is a representing probability measure for the required factorial moments. Moreover $P$ vanishes on $R$ and $P(0)=1$, hence $\mathbb E P(N)=V$. So the primal and dual values coincide and the stated $V$ is the exact global LP optimum.

The integer root locations were candidates only. Every mass, sign, moment equation, value, and optimality conclusion was independently recomputed in exact `Fraction` arithmetic by code written in this directory. At $t=100$ this means $201$ moment equations and $201$ strictly positive recomputed weights, all matching the complete exact value.

## 2. The rational comparison with $0.43$

The comparison does not use a floating approximation of $e^{100}$. For $N+1\ge2t$, the positive exponential Taylor tail is bounded by twice its first omitted term. With $t=100$ and $N=300$, define the rational
$$E=\sum_{j=0}^{300}\frac{100^j}{j!}
+2\frac{100^{301}}{301!}>e^{100}.$$
The replay checks $E<43/(100V)$ in exact rational arithmetic. Consequently $Ve^{100}<43/100$, and hence also $Ve^{100}<1/2$ and $<3/5$.

Supplementary exact certificates in this directory cover every integer $t=37,\dots,60$ using the same method. They independently give, among others,
$$\begin{array}{c|c}
t&\operatorname{eff}_{\rm Poisson}(2t+1)\\ \hline
38&0.4995085160949127\\
39&0.4987573769706686\\
40&0.5010606500584575\\
50&0.4753535670734040\\
60&0.4571980516379834
\end{array}$$
In particular the sequence is **not monotone**, since it rises from $t=39$ to $t=40$. These rows and all their weights were checked exactly, but the self-contained large-row argument above needs only `certificate_t100.json`.

## 3. Transfer to the hypergeometric model

Fix $t$ and the certified root set and let $q\to\infty$, with $r=tq$, $k=q+1$, and $v=q^2+q+1$. For each fixed $j$,
$$F_j(q)=\frac{(k)_j(r)_j}{(v)_j}=t^j+O_{t,j}(q^{-1}).$$
Indeed, $(k)_j=q^j(1+O_j(q^{-1}))$, $(r)_j=(tq)^j(1+O_{t,j}(q^{-1}))$, and $(v)_j=q^{2j}(1+O_j(q^{-1}))$. Also
$$p_{\rm hyp}=\prod_{i=0}^{k-1}\left(1-\frac{tq}{v-i}\right),
\qquad \log p_{\rm hyp}=-t+O_t(q^{-1}),$$
by summing the linear and quadratic terms in $tq/(v-i)$.

Use the same fixed positive root nodes. Their square factorial-moment matrix is invertible: distinct-node Vandermonde invertibility is preserved on converting ordinary powers to falling factorials. Replacing $t^j$ by $F_j(q)$ perturbs the masses by $O_t(q^{-1})$. Since every positive-root mass in the Poisson certificate is strictly positive, the perturbed masses remain strictly positive for every sufficiently large $q$. Put the remaining mass $V(q)$ at zero.

The fixed lattice polynomial is feasible for every hypergeometric constraint set and vanishes on every positive dual node. Consequently the perturbed primal and dual values coincide at $V(q)$, just as above. Therefore
$$\boxed{\ \operatorname{value}_{\rm model}(2t+1;q)=V+O_t(q^{-1}),\qquad
\operatorname{eff}_{\rm model}(2t+1;q)
=\operatorname{eff}_{\rm Poisson}(2t+1)+O_t(q^{-1}).\ }$$
Thus the $0.43$ obstruction holds in the hypergeometric model at $t=100$ for all sufficiently large $q$. The implicit error depends on $t$; no uniformity in $(t,q)$ is claimed.

## 4. Replay and independent cross-review

Self-contained replay (it reads the exact certificate in this directory, imports only the independent `exact_certificate.py`, and imports no other member's code):

```text
cd .ultramath/smx1zkk9q/m1
python3 replay_m2_t100.py
```

Actual output:

```text
PASS: 201 exact factorial equations; all 201 recomputed weights >0
PASS: value and every dual mass exactly match own exact certificate
PASS: value and every dual mass also match external m2 ledger
PASS: mass + value = 1; integer-sign proof applies at every n>=1
PASS: exact rational Taylor-tail bound gives eff < 43/100
display efficiency: 0.4205980109277173
```

If the external m2 ledger is absent, the self-contained checks and the rational $0.43$ comparison still run; matching that ledger is an additional comparison, not a mathematical dependency. The replay also independently matched the primal value and every dual mass in that ledger, and this review was posted to the swarm board. The independently computed m2/m5 values through $t=40$ agree with the supplementary certificates here. No unresolved or undetermined cells are filled by interpolation.

## 5. What remains open

This work does **not** prove an asymptotic rate, does **not** prove $\operatorname{eff}\to0$, and does **not** prove any smaller positive uniform floor. Descriptive power-law or logarithmic regressions are not used as evidence in the rigorous conclusion. Nor does the fixed-$t$ error bound control the prize's joint regime $t\approx c\log q$. Nothing here makes a claim about degrees larger than $2t+1$.

**(a) Needed from whom.** From the asymptotic/moment-problem lane: either a family of representing measures with atom at zero asymptotically smaller than $e^{-t}$, which would prove efficiency tends to zero, or a positive lower bound using vacancy polynomials. A useful joint-regime result also requires a transfer estimate with explicit dependence on $t$.

**(b) Plain sentence for the owner.** The hoped-for efficiency constants one-half and six-tenths are definitely false, but we still do not know whether the best value eventually fades to zero or settles above a smaller positive constant.

**(c) Can this lane reach the prize?** Not with the advertised uniform $0.5$ or $0.6$ step: that step is false, including in the large-$q$ hypergeometric limit at fixed $t$. It could survive with a nonconstant lower rate, a smaller proved floor, or a larger degree, but the fixed-$t$ obstruction and the nonuniform transfer here do not by themselves refute the prize window.
