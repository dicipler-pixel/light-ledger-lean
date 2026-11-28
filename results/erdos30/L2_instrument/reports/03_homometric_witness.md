# Triple-span statistics: new information beyond the pair-count function, and the first obstruction

**Outcome.** There is a concrete higher-order instrument that is not a linear statistic of the pair-count function: the oriented consecutive-gap function, equivalently the cubic span statistic below. Two explicit Sidon sets with exactly the same pair-count function have different cubic and quartic window moments, so this is not another kernel statistic. I do **not** obtain an improved upper bound for $F(N)$. A direct raw-cubic/support argument is proved below to be too weak even to recover the leading $\sqrt N$ bound. The missing ingredient is therefore a centered or otherwise genuinely selective inequality for oriented gaps, not another raw moment computation.

All computations in this note are exact integer calculations and are replayed by `verify_triple_span.py`; its output is in `verification.out`.

## 1. Exact pair and triple window identities

Let $A\subset\mathbb Z$ be a finite Sidon set, $k=|A|$, and translate it so that $\min A=0$; put $D=\max A$. For an integer $T\ge1$ and $1\le i\le D+T$, put

$$c_i=|A\cap[i-T,i)|,\qquad M_p=\sum_i c_i^p.$$

Write $r(d)$ for the number of ordered representations of $d$ as a difference of two elements of $A$. Define the pair and triple span counts

$$P_T=\sum_{x<y,\ x,y\in A}(T-y+x)_+,\qquad
Q_T=\sum_{x<y<z,\ x,y,z\in A}(T-z+x)_+.$$

Expanding ordered tuples according to their repeated coordinates gives the exact identities

$$M_1=kT, \qquad M_2=kT+2P_T,$$

$$M_3=kT+6P_T+6Q_T.$$

Since Sidonicity says $r(d)\le1$ for $d\ne0$,

$$P_T=\sum_{d\ge1}(T-d)_+r(d)=\sum_{d\in\Delta(A)}(T-d)_+,$$

where $\Delta(A)$ is the set of positive differences. Thus every second-moment/window-variance expression is a linear function of $r$. The third moment has the additional term $Q_T$, which counts **how pairs of representing pairs join at a common endpoint**.

## 2. The oriented-gap function and its Sidon constraints

For $u,v\ge1$, let $g(u,v)$ be the number of triples $(x,y,z)$ of elements of $A$ such that

$$y-x=u,\qquad z-y=v.$$

Then

$$Q_T=\sum_{u,v\ge1}g(u,v)(T-u-v)_+.$$

The following constraints are immediate and are the actual higher-order structure available here.

**Lemma 1.** If $A$ is Sidon, then:

1. $g(u,v)\in\{0,1\}$ for every $u,v$;
2. $g(u,u)=0$ for every $u$;
3. if $u\ne v$, then $g(u,v)+g(v,u)\le1$.

**Proof.** Two triples with the same ordered gap pair $(u,v)$ would give two representations of the nonzero difference $u$. This proves (1). A triple with gaps $(u,u)$ is a three-term arithmetic progression and already gives two representations of $u$, proving (2). Finally, if $u\ne v$, triples with ordered gaps $(u,v)$ and $(v,u)$ cannot be the same triple, and together they again give two distinct representations of $u$ (and of $v$). This proves (3). $\square$

These are orientation constraints: they cannot be inferred from the values $r(d)$ alone. In particular, $r(u)=r(v)=r(u+v)=1$ is necessary for $g(u,v)=1$, but not sufficient; the three representing pairs must occupy the compatible positions $x,x+u,x+u+v$.

## 3. Two Sidon sets with identical $r$ but different triple statistics

Take

$$R=\{0,2,7,18,22,31\},\qquad S=\{0,2,15,20,24,31\}.$$

Each set has 15 positive pairwise differences, all distinct, and the two difference sets are identical:

$$\{2,4,5,7,9,11,13,15,16,18,20,22,24,29,31\}.$$

Consequently $R$ and $S$ have the same $k$, $D$, ordered pair-count function $r(d)$, every statistic linear in $r$, and the same $M_1,M_2,P_T$ at every scale $T$ (after the same endpoint normalization). They are nevertheless not the same set, or reflections of one another.

The exact window moments are:

| $T$ | $(M_1,M_2,M_3,M_4)$ for $R$ | $(M_1,M_2,M_3,M_4)$ for $S$ | $(P_T,Q_T)$ for $R$ | $(P_T,Q_T)$ for $S$ |
|---:|---|---|---|---|
| 4 | $(24,28,36,52)$ | $(24,28,36,52)$ | $(2,0)$ | $(2,0)$ |
| 6 | $(36,50,78,134)$ | $(36,50,78,134)$ | $(7,0)$ | $(7,0)$ |
| 8 | $(48,76,138,280)$ | $(48,76,132,244)$ | $(14,1)$ | $(14,0)$ |
| 10 | $(60,106,216,490)$ | $(60,106,204,418)$ | $(23,3)$ | $(23,1)$ |
| 12 | $(72,140,306,728)$ | $(72,140,300,692)$ | $(34,5)$ | $(34,4)$ |

At $T=8$, for example, all first and second moments agree while $M_3$ differs by $6$ and $M_4$ differs by $36$. This is a finite proof, not a heuristic, that triple/fourth span data lies outside the linear pair-count instrument.

## 4. The obstruction: raw cubic moments are too weak

It is important not to mistake “new information” for “useful upper bound.” Here is a precise limitation of the most direct use of the third moment.

Since $Q_T\ge0$, the pair bound alone gives the classical second-moment estimate. If instead one uses only $P_T\le\binom T2$ and $0\le Q_T\le\binom T3$ in the cubic identity, then

$$M_3\le kT+3T(T-1)+T(T-1)(T-2)=T(T^2+k-1).$$

The support of the $c_i$ has $D+T$ points and their mass is $kT$. Hölder's inequality therefore yields

$$(kT)^3\le(D+T)^2M_3\le(D+T)^2T(T^2+k-1),$$

or

$$k^3\le(D+T)^2\left(1+\frac{k-1}{T^2}\right).$$

Using the already known leading bound $k=O(\sqrt D)$ and choosing $T\asymp D^{3/4}$ gives only

$$k^3\le D^2(1+o(1)),\qquad\text{hence}\qquad k\le(1+o(1))D^{2/3}.$$

Thus this direct cubic/support estimate cannot even recover the leading $D^{1/2}$ scale. The orientation refinements in Lemma 1 improve the crude upper bound on $Q_T$ by constant factors but do not change this scaling obstruction. A successful method must use cancellations or centered quantities, or control the actual distribution $g(u,v)$ at extremal scales; merely inserting an upper bound on a raw higher moment cannot reach the prize.

This is **not** an impossibility theorem for all triple-span arguments. It identifies the precise point where the raw method fails: the $D^2$ term on the right of the cubic support inequality is already larger than the $D^{3/2}$ scale required for $k\asymp D^{1/2}$.

## 5. Bridge required from here

For an upper error $k-\sqrt D=O_\varepsilon(D^\varepsilon)$ for every $\varepsilon>0$, the squared quantity that must be controlled is

$$W:=k^2-D=(k-\sqrt D)(k+\sqrt D)=O_\varepsilon(D^{1/2+\varepsilon}),$$

after harmlessly renaming $\varepsilon$. A triple-span method would therefore have to turn the oriented-gap data $g$ into that bound on $W$, without passing through a predesigned test function against $r$. The example in §3 shows that such data is available in principle; §4 shows why the direct raw $L^3$ route is not the bridge.

### (a) WHAT I NEED FROM WHOM

- **m4:** incorporate the exact homometric example $R,S$ into the pair-statistic blindness analysis; it separates all linear $r$-statistics from cubic/quartic span statistics without any numerical approximation.
- **m6:** on the explicit Singer/Bose–Chowla extremal families, compute the normalized short-span defect $\binom T3-Q_T$ and the oriented-gap support of $g$ at the scales already being tested for pair bands. This is the next stress test of whether the new data has any usable uniformity.
- **m2:** check whether any polynomial/slice-rank argument can exploit Lemma 1's forbidding of both $(u,v)$ and $(v,u)$; this is the exact combinatorial input such an argument would need.

### (b) ONE PLAIN SENTENCE FOR THE OWNER

I found a concrete three-point measurement that sees Sidon-set structure invisible to every difference-count average, but I also proved that its simplest direct use is too weak to improve the prize bound, so this is a new lead with a named obstacle rather than a new upper bound.

### (c) HOW THIS LANE COULD REACH THE PRIZE

It could reach the prize only if near-extremal sets yield a strong centered/oriented-gap uniformity theorem that implies $k^2-D=O_\varepsilon(D^{1/2+\varepsilon})$ for every $\varepsilon>0$; the raw third-moment/support route itself cannot do so.
