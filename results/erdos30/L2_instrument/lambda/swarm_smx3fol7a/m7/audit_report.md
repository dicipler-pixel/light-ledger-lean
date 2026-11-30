# Exact audit of the review's repairs

## Verdict

Repairs (i)--(vii) and the Ramanujan correction are correct in their intended Singer/full-difference-capacity setting. There is an important wording omission in the separate headline limit theorem: without the ordered-difference capacity, “any cyclic sets” is false. An exact evenly spaced counterexample is given below; it does not apply to Singer supports.

The script `audit_exact.py` uses only Python integers and `Fraction`. It constructs Singer sets as trace hyperplanes in explicitly verified primitive cubic extensions, and certifies every set by checking that every nonzero residue modulo $v$ occurs exactly once among the $k(k-1)=v-1$ ordered differences. No conclusion below rests on the name assigned to a constructed set: this complete difference property is checked directly.

Replay:

```bash
python3 audit_exact.py > audit_output.txt
```

The complete run passes. The output also records the base-field and cubic moduli, so the construction is reproducible rather than dependent on a primitive polynomial supplied without verification.

## (i) Fibre support formula: confirmed

Singer's difference property gives

$$\sum_x f(x)=k,\qquad \sum_x f(x)(f(x)-1)=n-1.$$

The second sum counts unequal pairs whose nonzero difference is a multiple of $d$; there are $n-1$ such nonzero residues modulo $v=nd$. Hence

$$\sum_x f(x)^2=k+n-1,\qquad 0\le k-s\le {n-1\over2},$$

because $m(m-1)\ge2(m-1)$ for every integer fibre size $m\ge1$. If all fibres have size at most $2$, equality holds throughout and $s=k-(n-1)/2$. Higher fibres invalidate that last equality, but not the inequalities.

The exact reconstructed examples are:

| $q,d,n$ | nontrivial fibres | full histogram | $s$ | $k-(n-1)/2$ |
|---|---|---|---:|---:|
| $32,151,7$ | $\{0:3\}$ | $\{0:120,1:30,3:1\}$ | $31$ | $30$ |
| $243,4561,13$ | $\{0:4\}$ | $\{0:4320,1:240,4:1\}$ | $241$ | $238$ |

In particular $q=243$ has one quadruple fibre, not merely a failure caused by a triple fibre.

## (ii) Autocorrelation belongs to $f$, not $1_P$: confirmed

For $t\not\equiv0\pmod d$, the exact autocorrelation is

$$\Delta_f(t):=\sum_x f(x)f(x+t)=n,$$

whereas $\Delta_f(0)=k+n-1$. For the support indicator there is no such constancy in general. The checker directly compares the two at $q=7,d=19$.

More generally, length-$r$ coverage by the multiset $f_u(x)=f(u^{-1}x)$, $C_u(a)=\sum_{j=0}^{r-1}f_u(a+j)$, has unit-independent moments

$$\sum_a C_u(a)=rk,\qquad \sum_a C_u(a)^2=r(q+nr).$$

Indeed, the second moment is $r\Delta_f(0)+2\sum_{h=1}^{r-1}(r-h)n$. At $(q,n,r)=(7,3,3)$ these are $24$ and $48$, respectively.

For support coverage $C_u^{(1)}(a)=\sum_{j<r}1_{uP}(a+j)$,

$$\sum_a C_u^{(1)}(a)^2
 =rs+2\sum_{h=1}^{r-1}(r-h)\Delta_{1_{uP}}(h),$$

which need not be unit-independent. For the stated support
$P_0=\{0,8,10,12,13,15,18\}\subset\mathbb Z/19$, the checker obtains $\sum N_1^2=18$ and $\sum N_4^2=20$. It also reconstructs $D=\{4,19,24,25,28,36,38,54\}$ in $\mathbb Z/57$, whose projected support $P$ satisfies $2P=P_0$; it verifies both moments from this independently reconstructed Singer set.

## (iii) The $3/2$ ceiling under full pair capacity: confirmed, with a scope caveat

Under the intended hypothesis that every nonzero ordered support difference occurs at most $n$ times, the strict-improvement mechanism is valid. I checked the following steps, rather than treating the review's conclusion as authority.

1. Uniform random choice of a cyclic root, followed by periodic extension, gives a genuinely stationary $\mathbb Z$-indexed gap process. Bounded block sums have means preserved under compact subsequential limits.
2. For $h<s$, $(i,r)\mapsto(p_i,p_{i+r})$, $1\le r\le h$, is injective. Indeed, the first support coordinate determines $i$, and the second then determines $r\bmod s$. Thus the capacity applies jointly across block lengths, with no extra factor $h$. After rescaling this yields $\nu_1+\cdots+\nu_h\le\mathrm{Lebesgue}$.
3. At limiting maximum-gap ratio $3/2$, density at most $1$ on $[0,3/2]$ and mean $1$ force $\nu_1=U[1/2,3/2]$. Inductively, the preceding uniforms occupy $[1/2,r-1/2]$ at full capacity, and $S_r\ge r/2$. The minimum possible mean of a subprobability density of mass $1$ and height at most $1$ on $[r-1/2,3r/2]$ is $r$, attained only by $U[r-1/2,r+1/2]$. Stationarity supplies exactly this mean.
4. With $Z_j=e^{3\pi i(S_j-j)}$ and $S_0=0$, all $15$ nontrivial correlations therefore equal
   $$\int_{-1/2}^{1/2}e^{3\pi ix}\,dx=-{2\over3\pi}.$$
   Consequently
   $$0\le\mathbb E\Bigl|\sum_{j=0}^5Z_j\Bigr|^2=6-{20\over\pi}<0.$$

The script certifies the last inequality without numerical constants:
$$x^4(1-x)^4/(1+x^2)=x^6-4x^5+5x^4-4x^2+4-4/(1+x^2).$$
Integrating the polynomial part gives $22/7$, while positivity of the original integrand gives $22/7-\pi>0$. Hence $6-20/\pi<6-20/(22/7)=-4/11$.

For fixed-index Singer projections, the inequalities in (i) give $s=q+O_n(1)$, hence $s\to\infty$, $d/s\to\infty$, and $nd/s^2=v/s^2\to1$; no fibre-size-at-most-two assumption is needed. Thus the repair applies to the intended Singer objects.

**Literal wording warning.** If “any cyclic sets” is read without the ordered-difference capacity, the theorem is false. For every $s\ge2$, take

$$d=s^2,\quad n=1,\quad P=\{0,s,2s,\ldots,(s-1)s\}\subset\mathbb Z/d.$$

Then $|P|=s$, $\mu=d/s=s\to\infty$, $nd/s^2=1$, but every cyclic gap is $s$, so $G/\mu=1$ for every $s$. The capacity at $n=1$ fails: $P$ is a subgroup, so each nonzero residue in $P$, including $s$, has exactly $s$ ordered representations (including wraparound). The script checks the counterexample for all $s\le1000$ (and its difference multiplicities explicitly through $s=40$). This is a counterexample to the unrestricted sentence, not to the full-capacity theorem.

## (iv) Orders and stabilisers: confirmed

Because $q^3-1=(q-1)v$ and $d\mid v$, one has $q^3\equiv1\pmod d$. Since $q$ is a unit modulo $d$, $\operatorname{ord}_d(q)\mid3$. There is no basis in this identity for an order $3m$ assertion.

Exact support stabilisers $\{u:uP=P\}$ from the reconstructed sets are:

- $q=4,d=7$: $P=\{0,1,2,4\}$, stabiliser $\{1,2,4\}$, and $\operatorname{ord}_7(4)=3$.
- $q=9,d=13$: $P=\{0,1,3,4,9,10,12\}$, stabiliser $\{1,3,4,9,10,12\}$ of order $6$, while $\operatorname{ord}_{13}(3)=3$.

The first example fixes the erroneous $3m=6$ count; the second gives a stabiliser strictly larger than the subgroup generated by $q$.

## (v) Empty-window indicators: confirmed

For an $r$-window $W$, the exact indicator is
$$\prod_{a\in W}(1-1_P(a)),$$
not the same product with $f$. In the reconstructed $q=7$ example, $f(0)=2$ and $0\in P$. Even the one-point window gives $1-1_P(0)=0$ but $1-f(0)=-1$. Thus the $f$ product need not vanish on an occupied window.

## (vi) Unit-covering gcd strata: confirmed and derived

Let $B_t=\{u\in U(d):t\in uP\}$ and $g=(t,d)$. For $t\ne0$, only $p\in P$ with $(p,d)=g$ can contribute, because multiplication by a unit preserves $(p,d)$. Writing $p=gp'$, $t=gt'$, $d=gd'$, the equation $up\equiv t\pmod d$ becomes the single residue
$$u\equiv t'(p')^{-1}\pmod{d'}.$$
Reduction $U(d)\to U(d')$ is onto, with kernel size $\phi(d)/\phi(d')$, so each such $p$ contributes exactly that many units. Distinct $p$ give disjoint residue classes. Therefore
$$|B_t|={\phi(d)\over\phi(d/g)}|P_g|.$$
For $t=0$, $B_0=U(d)$ if $0\in P$ and is empty otherwise. The script verifies the formula directly from the definition for every subset $P\subset\mathbb Z/d$, every $t$, and every $2\le d\le12$, including empty and zero-containing supports.

## (vii) What refinement monotonicity actually proves

The monotonicity itself is correct. If $d_1\mid d_2$, $Q_2\subset\mathbb Z/d_2$, and $Q_1=Q_2\bmod d_1$, a coarse gap of length $g$ lifts to at least $g-1$ consecutive empty fine positions after any fine preimage of its initial point; hence $G(Q_2)\ge G(Q_1)$. Reduction on units is onto, so taking maxima gives $M_{d_1}\le M_{d_2}$.

The precise consequence is
$$M(q)=\max_{p\mid v,\ p\ {\rm prime}}M_{v/p}.$$
Indeed, for any proper divisor $d$, choose a prime $p\mid(v/d)$; then $d\mid(v/p)$. Monotonicity does not rank distinct incomparable top-layer divisors $v/p$ and $v/\ell$, and therefore does not by itself select a preferred $d^*$.

As an exact illustration, the reconstructed $q=16$ Singer set has three incomparable maximal proper divisors with
$$M_{21}=6,\qquad M_{39}=7,\qquad M_{91}=19.$$
These values were computed by exhaustive maximisation over units. They are not a counterexample in which $d^*=91$ fails; no such reversal is claimed here. They illustrate that comparisons among the top layer require data beyond monotonicity.

## Ramanujan sums: correction confirmed

Using
$$c_d(t)=\sum_{e\mid(d,t)}e\,\mu(d/e),$$
write $g=(d,t)$ and, at a prime $p$, $d=p^aD$, $g=p^bG$ locally. The factors of the sum are $\phi(p^a)$ when $b=a$, $-p^{a-1}$ when $b=a-1$, and $0$ when $b\le a-2$. Consequently, when nonzero,
$$|c_d(t)|=g\prod_{b=a}(1-1/p)\le g=(d,t).$$
At $(d,t)=(91,13)$ the two prime factors give $-1$ and $\phi(13)=12$, so
$$c_{91}(13)=-12,\qquad |c_{91}(13)|=12>\tau(91)=4,\qquad 12\le(91,13)=13.$$
The checker also compares the divisor and closed formulas and the gcd bound for every $d\le150$ and every $t$.

## Scope not verified

- I was not given the 35-page review or its separate quantitative addendum, so I did not inspect any arguments beyond the claims reproduced in the task.
- I did not verify a numerical $\epsilon=10^{-60}$ or the review's claimed lack of an effective threshold. My work on (iii) concerns correctness at the limiting $3/2$ boundary, not optimisation of $\epsilon$.
- I did not redo the settled $M(q)$ census or the established $3/2$ packing derivation.
- I did not search for or claim an example where top-layer refinement reverses the preferred $d^*$ argmax; the conclusion is only that monotonicity cannot supply that comparison by itself.
