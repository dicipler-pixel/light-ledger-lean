# A sharp one-condition bootstrap, and the limit of distinct-gap telescoping

## 1. The variance–mean margin is sufficient by itself

Fix a universe of units and a threshold $r$, put $W=W_r$, $\lambda=\mathbb EW$,
and $V=\operatorname{Var}W$. Because $W$ is a nonnegative integer,

$$\mathbb EW^2=\mathbb EW+\mathbb E[W(W-1)],$$
so, exactly,
$$V=\lambda+F-\lambda^2,\qquad F:=\mathbb E[W(W-1)]\ge0. \tag{1}$$

**Theorem (the raw strict margin).** Let $0<\delta<1$. If
$$\boxed{V<(1-\delta)\lambda}, \tag{2}$$
then automatically $\lambda>0$, and in fact
$$\boxed{\lambda>\delta\quad\text{and}\quad \Pr(W>0)>\delta.}$$
In particular, for $W=W_r$ this gives $\Pr(\Gamma\ge r)>\delta$.

**Proof.** If $\lambda=0$, then $W=0$ almost surely, so $V=0$ and (2) says
$0<0$, impossible. Thus $\lambda>0$. Substitution of (1) into (2) gives
$$F+\delta\lambda<\lambda^2.$$
Since $F\ge0$, we get $\delta\lambda<\lambda^2$ and then $\lambda>\delta$.
Also $\mathbb EW^2=\lambda^2+V<\lambda(\lambda+1-\delta)$, so Paley--Zygmund
and monotonicity of $x\mapsto x/(x+1-\delta)$ for $x>\delta$ yield
$$\Pr(W>0)\ge\frac{\lambda^2}{\mathbb EW^2}
 >\frac{\lambda}{\lambda+1-\delta}>\delta.$$
Equivalently, (2) is exactly the ordered-pair deficit
$$\boxed{F<\lambda(\lambda-\delta)}. \tag{3}$$
The Bernoulli law $W\sim\mathrm{Bernoulli}(p)$ has $\lambda=p$, $V=p(1-p)$,
and $F=0$. For this law (2) is equivalent to $p>\delta$, so the conclusion and
its constant are sharp.

The strict raw form is important. The non-strict ratio inequality
$V\le(1-\delta)\lambda$ by itself admits the degenerate law
$\lambda=V=0$, so a ratio-only formulation silently needs an extra
nondegeneracy hypothesis; the raw strict inequality (2) does not.

### Uniform statement and the one missing quantity

Let $r_q$ be any integer rounding of $c q\log q$. If, for a fixed $c$ and some
fixed $0<\delta<1$, the raw strict margin (2) holds for $W_{r_q}$ at every
sufficiently large $q$, then uniformly in $q$
$$\lambda_{r_q}>\delta,\qquad \Pr(\Gamma(uD)\ge r_q)>\delta.$$
One does **not** need to prove (I) and (II) separately, nor does one need a
separate lower bound on $\Pr(N=0)$. The single remaining estimate is a uniform
**Fano-factor margin**
$$\operatorname{Var}W_{r_q}<(1-\delta)\,\mathbb EW_{r_q},$$
or, identically, the uniform ordered-pair deficit (3). No asymptotic error term
has been introduced: this is an exact finite-$q$ equivalence.

This report does not prove that margin for Singer sets. In particular, measured
small values of $V/\lambda$ are evidence for the input, not a proof of it.

## 2. Why the local gap identities cannot supply the missing margin

For completeness, here is the exact limitation of the distinct-gap route.

Every unit image $uD$ is again a planar difference set. Its circular gaps are
pairwise distinct: two equal directed gaps would give two ordered pairs of
points having the same nonzero difference, contrary to planarity. Consequently
$$W_s-W_{s+1}\in\{0,1\}\quad\text{eventwise},\qquad
0\le\lambda_s-\lambda_{s+1}\le1. \tag{4}$$

Nevertheless, for every $k\ge3$, the $k$ distinct positive integers
$$\{1,2,4,6,\ldots,2k-2\}$$
have sum
$$1+2\sum_{j=1}^{k-1}j=1+k(k-1)=v$$
and maximum $2k-2$. Take an abstract ensemble in which every unit has this
cyclic gap vector. It satisfies the sum-of-gaps identity, all the resulting
telescoping identities, (4), and $W_1=k$, but
$$W_r=\lambda_r=0\qquad(r\ge2k-1).$$
Since $k=q+1$, this includes $r=cq\log q$ for every fixed $c>0$ and all large
$q$. The raw strict margin (2) also fails, as it must, because it becomes
$0<0$.

This is **not** an actual Singer construction and does not claim that the full
planar or finite-field structure is irrelevant. It proves a precise no-go:
distinct gaps, the Lipschitz consequence (4), and identities depending on only
one gap vector at a time cannot prove a uniform tail at logarithmic scale.
Cross-image information is indispensable; the variance--mean margin above is
one exact pairwise form of that missing information.

## 3. Closing

**(a) What is needed, and from whom.** The R4/R6 lanes should prove or refute
the uniform raw strict margin, equivalently (3), for an explicit range of $c$.
No numerical input from this report needs replay: all claims are symbolic
proofs or the displayed integer sum. The proof should still be independently
read before adoption.

**(b) One plain sentence for the owner.** If the number of large gaps has a
fixed, strict variance deficit below its mean, that single fact automatically
forces both a constant mean and a constant fraction of good multipliers; the
elementary distinct-gap identities alone cannot reach the required scale.

**(c) How this lane can reach the prize.** It supplies an exact finite-$q$
reduction: prove the displayed uniform variance--mean margin at the target
thresholds and the desired fraction statement follows with an explicit
constant. Without that new cross-image estimate, this lane cannot reach the
prize, and the abstract construction shows why further one-image telescoping
will not close the gap.
