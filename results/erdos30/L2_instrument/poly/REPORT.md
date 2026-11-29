# Higher-factorial-moment tail bounds for Singer multipliers

## Result and limitation

**PROOF.** There is a dependence-robust polynomial test for an empty interval. It produces exact positive lower bounds on empty-window probabilities and exact linear-scale lower bounds for the largest gap over the Singer unit group. The best explicit certificates below reach empty windows of length $4q$.

**OPEN.** This is not a $q\log q$ estimate and gives no power saving. Higher-order experiments indicate that the required moment order grows as the window length increases, but they do not prove that limitation. No asymptotic logarithmic tail and no claim about the prize is made.

## Exact occupancy identities

Fix a cyclic planar difference set $E$ modulo $v=q^2+q+1$, with $k=q+1$. For an integer $1\le r\le(v+1)/2$ and $a\in\mathbb Z_v$, put
$$N_a=|E\cap(a+\{0,1,\ldots,r-1\})|,\qquad (N)_j=N(N-1)\cdots(N-j+1).$$
**PROOF.** Summing over window starts gives
$$\sum_aN_a=kr,\qquad \sum_aN_a(N_a-1)=r(r-1).\tag{1}$$
Indeed, the second sum counts ordered pairs of distinct marks in a window. Each modular difference occurs once; differences $t$ and $v-t$, for $1\le t<r$, contribute $2(r-t)$, and $\sum_{t<r}2(r-t)=r(r-1)$.

Consequently, when $a$ is uniform,
$$\mathbb E N=\frac{kr}{v},\qquad \operatorname{Var}N=\frac{qr(v-r)}{v^2}.\tag{2}$$
This identity needs no average over multipliers. Adding a uniform independent unit $u$ and replacing $E$ by $uE$ leaves (1) true for every unit separately, so it also averages over $(u,a)$ without any independence assumption.

If the circular gaps of $E$ are $g_1,\ldots,g_k$, the number of empty $r$-windows is exactly
$$Z_r=v\Pr(N=0)=\sum_{i=1}^k(g_i-r)_+.\tag{3}$$
$\Pr(N=0)>0$ is equivalent to $\Gamma(E)>r$; averaging over units and obtaining a positive lower bound proves that some unit has such a gap.

## The polynomial lower-tail test

**PROOF.** Let $P$ be any polynomial satisfying
$$P(0)=1,\qquad P(n)\le0\quad(n=1,2,3,\ldots).\tag{4}$$
Then $\mathbf1_{\{N=0\}}\ge P(N)$ pointwise, and hence
$$\Pr(N=0)\ge\mathbb E P(N).\tag{5}$$
If $P$ has degree $m$, its expectation is determined by the factorial moments through order $m$, using
$\mathbb E[N^j]=\sum_{i=1}^j{j\brace i}\,\mathbb E[(N)_i]$. The unit dependence is irrelevant: the inequality is applied to the exact joint empirical law of $(u,a)$.

A closed-form cubic example is
$$P_t(x)=\frac{(1-x)(x-t)^2}{t^2}.$$
Write $\lambda=\mathbb EN$, $F_2=\mathbb E[N(N-1)]$, and $F_3=\mathbb E[(N)_3]$. For $\lambda>1$ and $t=F_2/(\lambda-1)$, (5) becomes
$$\Pr(N=0)\ge\frac{F_2^2/(\lambda-1)-2F_2-F_3}{t^2}.\tag{6}$$
Equivalently, if $N\ge1$ everywhere then $F_3\ge F_2^2/(\lambda-1)-2F_2$. Thus a sufficiently small third factorial moment forces an empty window, with no pairwise-independence hypothesis.

## Exact certificates on the Singer unit group

**COMPUTATION, with exact rational proof certificates.** The input sets are the certified trace-zero Singer sets in `constructions256.json`. `moments.py` re-verifies all $v-1$ modular differences, enumerates every unit, and computes all occupancy histograms, moments, and lengths using integer arithmetic. `certificates.py` then checks (4) and evaluates (5) with rational arithmetic.

Two families of root-product polynomials occur:
$$P_R(x)=\frac{\prod_{a\in R}(x-a)}{\prod_{a\in R}(-a)}.$$
For $R_5=(1,3,4,6,7)$, only $x=2,5$ need checking beside the roots before the ultimately negative tail; for $R_7=(1,3,4,5,6,8,9)$, only $x=2,7$ need checking. Both have odd degree, so $P_R(n)<0$ for every $n$ larger than the greatest root. $P_R(0)=1$ and (4) holds by this finite sign check.

| $q$ | empty window $r$ | degree/roots | exact lower bound on $\Pr_{u,a}(N=0)$ | independently replayed true fraction | consequence for some unit |
|---:|---:|---|---:|---:|---:|
| 25 | 75 | 5 / $R_5$ | $452/22785$ | $55/1302$ | $\Gamma\ge76$ |
| 31 | 93 | 5 / $R_5$ | $553/36410$ | $443/10923$ | $\Gamma\ge94$ |
| 25 | 100 | 7 / $R_7$ | $4751/878850$ | $22/1953$ | $\Gamma\ge101$ |
| 31 | 124 | 7 / $R_7$ | $10712/2457675$ | $1217/109230$ | $\Gamma\ge125$ |

Every lower bound is positive and below the actual zero fraction. These are not construction records: exhaustive searches find larger gaps. Their content is that the bounds follow from the group-averaged moments alone, despite arbitrary off-diagonal multiplier dependence.

For a cubic example, (6) at $q=25,r=50$ gives the exact bound $\Pr(N=0)\ge30585423/1302542500$.

## Where the method now stops

**COMPUTATION (exploratory floating-point LP, not a proof certificate).** `moment_lp.py` optimizes polynomial minorants from the saved moments. At $r=3q$, degree five begins to give positive certificates in the tested cases; at $r=4q$, degree seven does. At $r=6q$, no positive optimum was found through degree ten for $q=16,19,25,31$. Negative numerical LP values are not used as mathematical claims.

**OPEN.** To use (5) at $r=\Theta(q\log q)$ and obtain a $k^{-c}$-scale tail, one needs two-sided control of the group-averaged factorial moments at orders that experiments suggest must grow with the target window parameter. The first two moments alone cannot supply such a bound. No such higher-moment asymptotic is proved here.

## Cross-review

* **m2 replayed m4:** `../m2/cross_review_m4.py` independently recomputed occupancy moments by bisection, without importing `moments.py`, and reproduced zero fractions and moment prefixes exactly for $q=16,17,25,31$, $t=1,\ldots,6$ through order eight, plus $q=37$ through order six. The degree-five and degree-seven certificates above therefore use independently checked moments. m2 also rebuilt the $q=25,r=100$ polynomial from its roots, recomputed the Stirling conversion without m4 code or SymPy, and confirmed $\mathbb E P(N)=4751/878850$ exactly (`../m2/cross_review_m4_certificate.py`).
* **m4 replayed m2:** `cross_review_m2.py` uses no m2 code. It verifies $2D=D$ exactly for $q=8,16,32$, computes $\operatorname{ord}_v(2)=9,12,15$, enumerates every unit orbit, and recomputes every largest gap. All $8,12,60$ respective Frobenius orbits have constant $\Gamma$. The same replay verifies $\Gamma(-u)=\Gamma(u)$ for every unit and the $K=\langle2,-1\rangle$ counts: $|K|=18,24,30$ with $4,6,30$ orbits. Results are in `cross_review_m2.json`.

Ask: m2 — determine whether the Frobenius/projective-plane structure gives any two-sided estimate for the group-averaged factorial moments at orders growing with $\log q$; that is the missing input for a logarithmic tail.

For Jeromie: Higher moments give rigorous short-gap bounds without assuming independence, but they still do not prove the logarithmic gaps seen in the data.

Plus: This supplies a provable dependence-robust tail test and exact linear-scale bounds; it does not supply the desired logarithmic asymptotic tail or any polynomial saving.
