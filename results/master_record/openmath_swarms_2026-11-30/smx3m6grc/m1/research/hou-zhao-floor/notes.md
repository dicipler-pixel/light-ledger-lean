# Working notes: universal floor

The goal is exactly the statement in `problem.md`. Done means either a complete proof for all admissible systems, or one explicitly feasible system with a checked computation giving $ab<8/9$. Otherwise the report must say NOT YET and identify the uncovered kernel/mixture regime.

## 1. Exact quadratic reduction

Let $D=N-S$. Direct expansion gives $ab=P(m-2D)$. For fixed kernels and weights, minimizing $S$ over covering-feasible $w$ minimizes $ab$. Put $f^r=w^r-1$ on $0\le j<N$. Then covering is $\sum_r\lambda_r(p^r*f^r)_q\ge0$. The finite-dimensional convex QP has strong duality (a positive constant $f$ is strictly feasible). With
$$z^r_j=\sum_{q,i:\ q+i=j}p^r_i y_q,\qquad y_q\ge0\quad(0\le q<N),$$
weak duality gives, after optimization,
$$D=\min_{y\ge0}\sum_r\lambda_r\sum_{j=0}^{N-1}(1-z^r_j)^2,\qquad w^r_j=z^r_j$$
at the optimum. Any nonnegative $y$ supplies an upper bound on the minimizing $D$, hence a lower bound on $ab=P(m-2D)$. This formula will be recomputed before it is used as a settled lemma.

The universal floor is therefore equivalent to finding, for every symmetric mixture, $y\ge0$ such that
$$\sum_r\lambda_r\sum_{j<N}(1-z^r_j)^2\le \frac m2-\frac4{9P}.$$

## 2. What the archive establishes and what remains unverified here

The archive reports proofs for $m\le4$, $L$-monotonicity, and an even nested-box family tending to $8/9$; those are claims to recompute, not dependencies of a universal proof. Its proposed moment relaxations at $m=5,6$ are explicitly uncertified. Multiple numerical searches found no counterexample, which is not evidence of a lower bound.

## 3. Current attack

Try a common nonnegative dual multiplier depending on finitely many kernel functionals. The simplest multiplier $y=1$ gives only $D\le\bar B:=\sum_r\lambda_r\sum_{t=1}^{m-1}(F^r_t)^2$, where $F^r_t=\sum_{i<t}p^r_i$; this proves non-vacuity but is far too weak near the even extremal family. The needed new mechanism is a boundary-corrected $y$ reducing this residual enough to meet the $P$-dependent target, or an exact feasible system for which every candidate correction still leaves $ab<8/9$.

## 4. Dual identity, independently derived

Only rows $0\le q<N$ are nontrivial. For $f^r=w^r-1$, the primal is
$$\min N+2\sum_r\lambda_r\mathbf1^Tf^r+\sum_r\lambda_r\|f^r\|^2\quad\text{s.t.}\quad \sum_r\lambda_r A^rf^r\ge0,$$
where $(A^rf)_q=\sum_i p^r_i f_{q+i}$ and $f_j=0$ for $j\ge N$. A sufficiently large positive constant $f$ is strictly feasible, so Slater's condition gives strong duality for this convex quadratic program.

For a dual vector $y\ge0$, put $z^r=(A^r)^Ty$. The Lagrangian minimum over unrestricted $f^r$ occurs at $f^r=(z^r-2\mathbf1)/2$, equivalently $w^r=z^r/2$, and its value is $N-\frac14\sum_r\lambda_r\|z^r-2\mathbf1\|^2$. Thus
$$D:=N-S_* =\min_{y\ge0}\frac14\sum_r\lambda_r\|z^r-2\mathbf1\|^2.$$
After replacing $y$ by $2y$, this is $D=\min_{y\ge0}\sum_r\lambda_r\|\mathbf1-z^r\|^2$, with $w^r=z^r$ at the optimum. No archived calculation is used in this derivation.

## 5. A universal one-impulse dual bound

For one symmetric $p$, define $F_{j+1}=\sum_{i\le j}p_i$ and $u_j=1-F_{j+1}$ for $0\le j<m$. Choose $y_q=1$ for $q>0$ and $y_0=1+c$, where $c\ge0$. Then $z^r_j=F^r_{j+1}+cp^r_j$ for $j<m$ and $z^r_j=1$ for $j\ge m$ (recall $N\ge m$). Consequently
$$D\le \bar B-c(1-P)+c^2P,\qquad \bar B=\sum_r\lambda_r\sum_{j=0}^{m-1}(u^r_j)^2.$$
The only nontrivial identity used here is
$$\sum_{j=0}^{m-1}p_j(1-F_{j+1})
=1-\sum_{0\le i\le j<m}p_jp_i
=1-\frac{1+\|p\|_2^2}{2}=\frac{1-\|p\|_2^2}{2},$$
because symmetry pairs the off-diagonal terms $i<j$ and $i>j$. Taking $c=(1-P)/(2P)\ge0$ proves
$$\boxed{D\le \bar B-\frac{(1-P)^2}{4P}},\qquad
ab\ge P(m-2\bar B)+\frac{(1-P)^2}{2}.$$
This holds for every $m,L$ and every symmetric mixture. It does not prove the floor.

## 6. Recomputation showing the one-impulse bound is too weak

For $m=6$, use the three centred boxes of widths $2,4,6$ with weights $(1,8,27)/36$. Exact evaluation gives $P=7/36$ and $\bar B=13/8$. The one-impulse bound therefore gives
$$D\le \frac{13}{8}-\frac{841}{1008}=\frac{797}{1008}>H:=\frac m2-\frac4{9P}=\frac57.$$
Multiplying this valid upper bound on $D$ by $P$ gives a lower bound below $8/9$, so the missing inequality cannot follow from the pair $(P,\bar B)$ through this ansatz. The actual optimizing multipliers have an oscillating transient followed by an alternating tail; restricting to $y\equiv1$ away from one impulse loses exactly the needed boundary correction.

For even $m$, symmetry gives $\sum_i(-1)^ip_i=0$. Hence $y_q=1+\beta(-1)^q$ has interior response $1$ for every admissible kernel. Adding one impulse and optimizing $\beta\in[-1,1]$ and the impulse still does not prove the floor: at the same $m=6$ system the numerical optimum of this restricted dual is $D\approx0.74206349>H=5/7$, yielding only $ab\gtrsim0.87808642$. This number is a diagnostic of the ansatz, not a counterexample and not a rigorous optimum certificate.
