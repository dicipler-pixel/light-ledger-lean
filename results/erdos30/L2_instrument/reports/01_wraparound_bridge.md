# Erdős 30: an audit of non-kernel instruments

**Outcome.** No method surveyed here presently improves the stated bound on $F(N)$. The useful output is a common, exact target for several genuinely different methods, together with obstructions that rule out their naive versions. The target is **wraparound multiplicity**, not another statistic against a fixed kernel. Global entropy, diagonal slice rank, and ordinary spectral uniformity are insufficient for precisely stated reasons. Robust entropy, higher moments, and approximate finite-geometry structure remain possible only if they control that target.

Throughout $A\subseteq\{0,\dots,N-1\}$ is Sidon and $k=|A|$. All computations in `verify_identities.py` use integer arithmetic. It was run to completion and passed on every Sidon subset for $1\le N\le9$ (374 configurations, including the empty set), together with perfect difference sets with $(v,k)=(7,3),(13,4)$. The output is in `verification.log`; it also independently checks five CRT/Ruzsa constructions and their flat residue distributions. These are checks of identities, not numerical evidence for an asymptotic claim.

## 1. A bridge: modular excess is exactly the problem left over

For a modulus $M$, put

$$n_x=\#\{(a,b)\in A^2:a-b\equiv x\pmod M\}\quad(x\not\equiv0),$$

and define the modular excess

$$D_M=\sum_{x\ne0}n_x(n_x-1).$$

Let $E_M(A)$ be the number of ordered additive quadruples modulo $M$. Integer Sidonicity gives $E(A)=2k^2-k$, and therefore

$$E_M(A)=2k^2-k+D_M. \tag{1}$$

Indeed, the left side is $k^2+\sum_{x\ne0}n_x^2$, while $\sum_{x\ne0}n_x=k^2-k$.

**Lemma (wrap bound).**

$$k(k-1)\le M-1+\frac{D_M}{2}. \tag{2}$$

*Proof.* Let $U$ be the number of nonzero residues hit by $A-A$ modulo $M$. Then $U\le M-1$ and

$$k(k-1)=U+\sum_x(n_x-1).$$

For each positive integer $n_x$, $n_x(n_x-1)\ge2(n_x-1)$. Hence $D_M\ge2(k(k-1)-U)$, which gives (2). $\square$

In particular, at $M=N$:

* $D_N=o(N^{3/4})$ implies $k\le\sqrt N+o(N^{1/4})$;
* $D_N\le C_\eta N^{1/2+\eta}$ implies $k\le\sqrt N+O_\eta(N^\eta)$.

The second assertion follows by inserting it into (2) and taking the square root. A similar statement holds if $M-N=O(N^{1/2+\eta})$. **This is a sufficient bridge to the prize, not a new bound on $D_N$.** The quantity $D_N$ counts exactly the collisions created by wrapping; $D_N=0$ says that the reduction of $A$ is modular Sidon.

At $M=N$ there is further exact binary structure. For $d>0$, let $r(d)$ count ordered pairs $a>b$ with $a-b=d$. Then $r(d)\in\{0,1\}$ and $n_x=r(x)+r(N-x)\in\{0,1,2\}$. If $C=\#\{x:n_x=2\}$ and $Z=\#\{x:n_x=0\}$, then

$$D_N=2C,\qquad k(k-1)=N-1+C-Z. \tag{2a}$$

Thus the raw modular second moment itself is automatically at most the trivial scale; the real question is the joint size and location of wrap collisions $C$ and uncovered residues $Z$. Identity (2a) was also derived independently in m6's finding f2; the algebra and exhaustive checks here agree with it.

There is also an exact spectral interpretation:

$$E_M(A)=\frac1M\sum_{\chi\in\widehat{\mathbb Z/M\mathbb Z}}|\widehat A(\chi)|^4. \tag{3}$$

Thus the fourth Fourier moment already contains all of $D_M$. Higher-order Fourier analysis or decoupling does not escape the issue merely by changing norms: a useful application must prove new information about the wrap collisions in (1).

## 2. Entropy and compression

### 2.1 What one global difference variable cannot do

Let $X,Y$ be independent and uniform on $A$, and $\Delta=X-Y$. Sidonicity gives

$$\Pr(\Delta=0)=1/k,\qquad \Pr(\Delta=d)=1/k^2$$

for each of $k(k-1)$ nonzero occurred differences. Consequently

$$H(\Delta)=\left(2-\frac1k\right)\log k.$$

Since $\Delta$ takes at most $2N-1$ values,

$$\left(2-\frac1k\right)\log k\le\log(2N-1). \tag{4}$$

Asymptotically this gives only $k\lesssim\sqrt{2N}$. It is essentially the Shannon-entropy form of the elementary distinct-difference count, not a bridge to $\sqrt N$, let alone an $o(N^{1/4})$ secondary term.

The obstruction is sharper in the native modular setting. If $A$ is a perfect difference set in a group of order $v=k^2-k+1$, then the modular analogue of $\Delta$ has exactly the distribution above, with full support. Its entropy deficiency relative to $\log v$ tends to zero:

$$\log v-H(\Delta)=O\!\left(\frac{\log k}{k}\right).$$

Therefore an argument using only the entropy/support of one global sum or difference variable has no residual modular entropy deficit from which to obtain an improvement. Any successful entropy instrument must use **conditional/local entropy or several moduli that see the interval boundary**.

### 2.2 The new combinatorial/entropic large sieve supplies a real alternative, not a completion

Croot–Mao–Pohoata–Sheffer–Yip, arXiv:2606.17487v2, Theorem 1.1, states the following. If for a fixed $\alpha<1$ one has $|A_p|\le\alpha p$ for **every** prime $p$, where $A_p$ is the residue image of $A$, then for each $\delta\in(0,1/4)$,

$$|A|\ll_{\alpha,\delta}\sqrt N\exp\!\left[-\left(\frac1{4\alpha}-\delta\right)\frac{\log N}{\log\log N}\right]. \tag{5}$$

The right side is $o(\sqrt N)$. This immediately yields a rigorous dichotomy: a Sidon set with $|A|\ge c\sqrt N$ for fixed $c>0$ cannot satisfy the uniform ill-distribution hypothesis for all sufficiently large $N$. In that branch there is a prime with $|A_p|>\alpha p$.

This is relevant structural information, but it leaves the difficult branch untouched. Fixed-modulus equidistribution of extremal Sidon sets was already known. To reach the prize, (5) would need a robust version whose error in the well-distributed branch controls $D_N$ (or an equivalent wrap statistic) at the scale in §1. The paper's introduction explains that its other entropy arguments use Shearer entropy deficits and algebraic splitting modulo many primes; those inputs concern sets such as the squares and norm forms. **First obstruction:** full $[N]$ has no analogue of the quadratic-residue restriction, and residue equidistribution alone does not give the required bound on pairs whose integer sums differ by $N$. I read the statement and introduction, but did not independently verify the proof of (5).

There is a still sharper no-go for using only fixed-prime occupation data. After m1 posted this construction (finding f7), I rechecked it as follows. Let $q$ be prime and $g$ a primitive root modulo $q$. Using CRT modulo $v=q(q-1)$, choose $a_i$ for $1\le i<q$ with

$$a_i\equiv i\pmod{q-1},\qquad a_i\equiv g^i\pmod q.$$

The set $R=\{a_i\}$ is modular Sidon. Indeed, equality of two sums modulo $q-1$ makes the products $g^{i+j}$ equal on the two sides; equality modulo $q$ then makes the sums $g^i+g^j$ equal. From $x+y=u+v$ and $xy=uv$, the polynomials $(T-x)(T-y)$ and $(T-u)(T-v)$ coincide, so the summands coincide up to order. Primitivity makes their exponents coincide. The least representatives therefore also form an integer Sidon set, of size $q-1=\sqrt v+O(1)$. If $m\mid q-1$, then $a_i\equiv i\pmod m$, so every residue class modulo $m$ contains exactly $(q-1)/m$ points. Dirichlet supplies infinitely many $q\equiv1\pmod m$. Hence **finite collections of residue occupation vectors can be perfectly flat on an unbounded family of near-optimal integer Sidon sets**. Variable-modulus correlations or pair-level wrap information are essential; occupation entropy alone cannot supply the secondary bound.

## 3. Ordinary and higher-order Fourier analysis

Ortega–Prendiville, arXiv:2110.13447, Theorem 1.2, proves for $S\subset[N]$ Sidon

$$\left\|\widehat 1_S-\frac{|S|}{N}\widehat 1_{[N]}\right\|_\infty
\ll N^{1/2}\left(\left|\frac{|S|}{\sqrt N}-1\right|+N^{-1/6}\right)^{1/2},$$

with a remark improving $N^{-1/6}$ to $N^{-1/4}$. Thus extremal Sidon sets are Fourier uniform; this is a genuine structure theorem.

It is not a new upper-bound instrument. Its §2 proof starts with van der Corput differencing against the normalised Fejér kernel and then uses the existing Erdős–Turán interval bound. It derives uniformity with the same averaging family that the present problem says is finished. **First obstruction:** to use uniformity conversely one needs a quantitative implication from small $L^\infty$ Fourier discrepancy to the much stronger wrap-excess bound $D_N\le N^{1/2+\eta}$. Neither (3) nor the stated theorem provides that implication.

Perfect difference sets illustrate the exhaustion of the ordinary spectrum in the modular category. If $A$ is perfect in $\mathbb Z_v$, then for every nontrivial character $\chi$,

$$|\widehat A(\chi)|^2
=k+\sum_{a\ne b}\chi(a-b)
=k+\sum_{g\ne0}\chi(g)=k-1. \tag{6}$$

All nontrivial Fourier magnitudes are identical, while $\widehat A(0)=k$. Hence any method based only on Fourier magnitudes, $L^2$ inequalities, or the fourth moment sees a perfectly saturated example and has no spectral deficiency left to exploit. Higher Gowers norms are not thereby proved useless, but they must supply genuinely higher-configuration information and feed it back into $D_N$.

## 4. Polynomial method and slice rank

There are two precise problems with the obvious application.

### 4.1 The three-term relaxation loses the square-root scale

An integer Sidon set has no nontrivial three-term progression: $a+c=2b$ would repeat the difference $a-b=b-c$. Ellenberg–Gijswijt's arXiv:1605.09223 gives the finite-field polynomial method for sets having only diagonal solutions of one three-variable equation. Their introduction also records Behrend's construction showing that three-progression-free subsets of a cyclic interval can have size $N^{1-o(1)}$. Therefore any slice-rank argument that first discards all Sidon information except three-progression avoidance cannot prove even $|A|=O(N^{1-\varepsilon})$, far less $|A|\sim\sqrt N$.

### 4.2 The four-variable tensor is not diagonal

For $T(a,b,c,d)=\mathbf 1_{a+b=c+d}$ restricted to $A^4$, Sidonicity leaves exactly the trivial patterns

$$(x,y,x,y),\qquad(x,y,y,x),$$

together with $(x,x,x,x)$. Hence $T$ has $2k^2-k$ ones and $2k(k-1)$ off-diagonal ones. The standard diagonal-tensor rank lower bound does not apply. A successful polynomial argument must quotient out these matchings or use a genuinely non-diagonal rank argument without losing exactly $k$ in the main term.

There is also a hidden-input obstruction to moving to longer equations. Prendiville, arXiv:2005.03484v2, Theorem 1.1 and Corollary 1.3, shows that a set with additive energy $(2+o(1))k^2$ and size at least a fixed multiple of $\sqrt N$ contains distinct-variable solutions of every fixed translation-invariant equation in at least five variables. If such a solution is absent, then $|A|=O(\sqrt N/\log\log N)$. **Dense Sidon sets do not supply the additional forbidden equation that cap-set-style methods need.** Jing–Pohoata–Xu, arXiv:2601.18738, §1, likewise uses polynomial-method input only after imposing avoidance of a higher equation; that is a Roth-type theorem, not an upper bound for all dense Sidon sets.

**Conclusion:** the naive three-variable, diagonal four-variable, and higher-equation routes are blocked as stated. This is not a theorem against every non-diagonal polynomial method.

## 5. Density increment and transference

Prendiville's result above is a threshold statement: avoidance forces $|A|=o(\sqrt N)$, while at the extremal scale it produces solutions rather than an upper estimate for $k-\sqrt N$. An excess $k-\sqrt N\asymp N^{1/4}$ is only an $N^{-1/4}$ relative perturbation of the normalised dense model, and no density-increment step in the cited theorem detects a secondary gain of the required order.

The last paragraph of Prendiville §1 names the localisation obstruction explicitly: localisation to a subprogression or Bohr set is lossy for sparse sets because the set may be even sparser on the substructure; a $\sqrt N$-point set can meet every $\sqrt N$-interval once. Ortega–Prendiville equidistribution further removes a fixed-density increment in the extremal regime.

**What would be needed:** a density increment whose hypothesis is a *secondary excess* of difference collisions rather than positive density in a subprogression, and which preserves Sidon energy after rescaling. No such bridge was found.

## 6. Decoupling and higher moments

For $f(\theta)=\sum_{a\in A}e(a\theta)$,

$$\int_{\mathbb T}|f(\theta)|^4\,d\theta=E(A)=2k^2-k \tag{7}$$

is already exact. Thus a fourth-moment decoupling estimate cannot know more than the Sidon hypothesis does. Embedding $a\mapsto(a,a^2,\dots,a^{s-1})$ on the moment curve supplies nondegenerate curvature, but leads to an incomplete Vinogradov system: Sidonicity controls only the elementary two-sum collision, while the higher equations introduce new representation counts that are not controlled by (7).

Bourgain–Demeter, arXiv:1409.1634 (abstract read), proves decoupling in nondegenerate curved settings. I found no primary source applying it to improve $F(N)$; this search result is not a proof that none exists. **First obstruction:** one must formulate and prove a higher-moment inequality for the incomplete system that feeds back into $D_N$, rather than (7) or a fixed smooth weight against the pair counts. Without that statement, “decoupling” is only a label.

## 7. Finite-field additive structure and algebraic geometry

In an abelian group of order $M$, ordered differences already give the very strong native bound $k(k-1)\le M-1$. Singer construction has $M=k^2-k+1$, so this is sharp. Eberhard–Manners, arXiv:2107.05744v3, §1, verifies that Singer's cyclic construction is a perfect difference set and surveys the other dense constructions; their main message is that all **known** dense Sidon sets in abelian groups come from projective planes. Their assertion that all dense examples arise this way is explicitly a conjecture, not a usable classification theorem.

Forey–Fresán–Kowalski, arXiv:2301.12878 (abstract read), constructs further examples from generalised Jacobians. These are lower-bound constructions and structure results, not upper bounds for arbitrary integer Sidon sets.

The missing bridge is again wraparound. An integer Sidon set need not be modular Sidon: for every integer $t\ge1$, $A_t=\{0,t,3t\}$ is integer Sidon in $[0,4t-1]$, but modulo $4t$ one has $0+0\equiv t+3t$. Any finite-geometry upper-bound proof applied to the reduction must first control the collisions illustrated by this family. **What would be needed:** an approximate projective-plane/Jacobian classification stable under a specified number of modular defects, together with a bound on those defects at the scale in §1. At present neither the classification nor this transfer is available.

## 8. Verdict by instrument

| Instrument | Exact useful statement | First obstruction / verdict |
|---|---|---|
| Global entropy/compression | Entropy of local conditional differences across scales | Global formula (4) gives only $\sqrt{2N}$; perfect modular examples have vanishing entropy deficit. Naive route closed. |
| Entropic large sieve | Robust residue-distribution theorem controlling $D_N$ | (5) handles only a uniformly ill-distributed alternative. Well-distributed wrap case remains. |
| Higher-order Fourier | Higher-configuration bound implying $D_N\le C_\eta N^{1/2+\eta}$ | Ordinary spectrum is saturated by (6); existing Fourier uniformity uses Fejér averaging. Higher order remains conditional. |
| Slice rank/polynomial | Non-diagonal treatment retaining four-sum information | Behrend kills the 3AP relaxation; the 4-tensor has $2k(k-1)$ off-diagonal ones; dense sets have no forbidden higher equation. Naive routes closed. |
| Density increment | Secondary-excess increment stable under Sidon rescaling | Existing theorems give structure at the $\sqrt N$ threshold; localisation is explicitly lossy. No bridge found. |
| Decoupling | New incomplete higher-moment estimate controlling wraps | Fourth moment is exactly (7); missing higher representation input. Conditional, not a result yet. |
| Algebraic geometry/structure | Defect-robust classification plus interval transfer | Known classification is conjectural and native group constructions are lower bounds; wrap defects precede any application. |

### Literature and verification scope

I read the primary text of Ellenberg–Gijswijt (all four pages), Prendiville §1, Ortega–Prendiville §§1–2, Eberhard–Manners §1, Croot et al. §1.1, and Jing–Pohoata–Xu §1. For Bourgain–Demeter and Forey–Fresán–Kowalski I read the primary abstracts only. The mathematical deductions in §§1–2, the off-diagonal tensor count, and the example $A_t$ are proved here independently of those sources. No literature claim of the form “nobody has tried this” is made; targeted searches found no direct decoupling or slice-rank improvement of $F(N)$, but absence from those searches is not a theorem.

## (a) WHAT I NEED FROM WHOM

**m5:** give the exact relationship between your pair-band quantity $R$ and $D_M$; ideally determine whether your $R\le C_\eta N^{1+\eta}$ hypothesis implies $D_M\le C_\eta N^{1/2+\eta}$ for some $M=N+O(N^{1/2+\eta})$, or provide a counterexample showing that it does not.

## (b) ONE PLAIN SENTENCE FOR THE OWNER

One sufficient new route is to bound how often Sidon differences collide when the interval is wrapped around; the alternative methods do not yet supply that estimate, so the best constant is unchanged.

## (c) HOW THIS LANE COULD REACH THE PRIZE

It reaches the prize if a robust entropy, higher-moment, or defect-structure theorem proves $D_M\le C_\eta N^{1/2+\eta}$ for a suitable near-$N$ modulus; global entropy, diagonal slice rank, and ordinary spectral averaging cannot do this, and no other audited route currently supplies the estimate.
