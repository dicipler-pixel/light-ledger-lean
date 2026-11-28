# Erdős 30: generating polynomials, $H^p$ norms, zeros, and Mahler measure

**Status.** No new upper bound on $F(N)$ is claimed. This lane gives an exact limitation theorem for the standard global-$H^p$ instrument and identifies the missing statement for a genuinely different zero/Mahler-measure route. It also corrects an easy overclaim: Singer flatness for fixed positive $p<4$ does **not** settle the logarithmic ($p=0$) case.

Throughout, $A\subset\{0,\ldots,N-1\}$ is Sidon, $k=|A|$, and

$$P(z)=P_A(z)=\sum_{a\in A}z^a,\qquad Q(z)=P(z)P(z^{-1}).$$

On $|z|=1$, $Q=|P|^2$. Normalized circle integrals are denoted by $\int$. Write $I_p=\int |P(e^{i\theta})|^p\,d\theta$ for $p>0$.

## 1. Exact identities: what the analytic norms know

Expanding $Q$ gives

$$Q(z)=k+\sum_{d\in\Delta(A)}(z^d+z^{-d}),$$

where $\Delta(A)=\{a-b:a,b\in A,\ a>b\}$, because Sidon says precisely that every nonzero integer difference has multiplicity at most one. Consequently

$$I_2=k,\qquad I_4=\int Q^2=k^2+2|\Delta(A)|=2k^2-k. \tag{1}$$

This is exact: the fourth moment by itself contains no ambient parameter $N$ once $k$ and Sidonicity are known. For $2<p<4$, Hölder interpolation between (1) supplies bounds depending only on $k$, not on $N$. For $0<p<2$, Jensen gives $I_p\le k^{p/2}$. Thus a global norm estimate cannot obtain diameter information until one adds a degree-sensitive fact (a major arc, a zero-distribution theorem, interpolation, etc.).

More generally, for every positive integer $m$,

$$I_{2m}=\int Q^m=\sum_s r_m(s)^2=:E_m(A),$$

where $r_m(s)=\#\{(a_1,\ldots,a_m)\in A^m:a_1+\cdots+a_m=s\}$. Hence the higher even norms are not an automatic escape from the moment problem: for $m\ge3$ they require control of higher additive configurations. The genuinely new possibilities would instead be non-integer/$p<2$ information, the phase of $P$, or its zeros.

If $\min A=0$, then $P$ is a monic integer polynomial with constant term $1$. Jensen's formula gives

$$1\le M(P):=\exp\biggl(\int\log|P(e^{i\theta})|\,d\theta\biggr)
=\prod_{|\alpha|>1}|\alpha|\le \sqrt k, \tag{2}$$

where the product is over roots, with multiplicity. The upper bound is AM--GM and $I_2=k$. Both bounds in (2) are independent of $N$. Also $M(P)$, like every $I_p$, is a functional of $Q=|P|^2$ on the circle. The outside-root product therefore adds no data beyond $Q$; the inside zeros are the part not determined by $Q$. Any successful root method must either use those inside zeros/phase in a new way or prove a degree-sensitive inequality not implied by (1)--(2).

## 2. An exact Singer threshold for root-sampled moments

Let $D\subset\mathbb Z/q\mathbb Z$ be a perfect difference set, $|D|=k$ and $q-1=k(k-1)$, and let $\zeta$ be a primitive $q$-th root of unity. Every nonzero residue has exactly one ordered modular difference representation. Therefore

$$|P_D(\zeta^j)|^2=P_D(\zeta^j)P_D(\zeta^{-j})
=k+\sum_{t=1}^{q-1}\zeta^{jt}=k-1\qquad(j\not\equiv0\pmod q), \tag{3}$$

while $|P_D(1)|^2=k^2$. For every real $p>0$, the normalized root-sampled moment is exactly

$$\begin{aligned}
T_{q,p}:&=\frac{1}{qk^{p/2}}\sum_{j=0}^{q-1}|P_D(\zeta^j)|^p\\
&=\frac{k^{p/2}}q+\frac{q-1}{q}\left(1-\frac1k\right)^{p/2}. \tag{4}
\end{aligned}$$

In particular, along Singer sequences ($k\to\infty$, $q\sim k^2$),

$$\lim T_{q,p}=\begin{cases}
1,&0<p<4,\\
2,&p=4,\\
+\infty,&p>4.
\end{cases} \tag{5}$$

Moreover (4) gives $T_{q,2}=1$ and $T_{q,4}=2-1/k$ exactly. The central sample contributes $k^{p/2}/q$ to (4). Since $q\sim k^2$, this is asymptotic to $q^{p/4-1}$: it vanishes below $p=4$, is constant at $p=4$, and dominates above $p=4$. To see the prize scale explicitly, take samples at $q=N$ and write $k=\sqrt N+\Delta$ with $\Delta=O(N^{1/4})$. The central term (for any $A$, not just a Singer set) is

$$\frac{k^{p/2}}N=N^{p/4-1}\left(1+\frac p2\Delta N^{-1/2}+O(N^{-1/2})\right).$$

If $\Delta=\delta N^{1/4}$, its $\delta$-sensitive part has size $N^{p/4-5/4}$. For fixed $p<4$, therefore, even the leading central contribution disappears, let alone the second-order correction.

**Limitation theorem.** Any argument using only the asymptotic global $H^p$ flatness/deficit for a fixed $0<p<4$, or an estimate with an unspecified $o(1)$ error, has lost this central contribution. At $p=4$ the continuous norm recovers precisely the pair-count energy (1), while Section 3 gives the additional modular wrap information; above $4$ one needs higher-configuration control. A finite-$q$ norm can of course encode information in its $o(1)$ term, so this is not a claim of logical independence. It is a proof that asymptotic flatness alone cannot be the bridge to an $o(N^{1/4})$ second-order bound: a new quantitative, degree-sensitive inequality is indispensable.

The continuous-circle analogue is not merely conjectural. El Abdalaoui constructs flat almost-everywhere normalized $0$--$1$ polynomials from Singer sets (Theorem 2.1 and Section 5.1), proves the uniform positive-exponent bounds used for $p<4$ (Theorem 5.4), and the exact Sidon fourth-moment calculation is (1). I read the primary arXiv text, especially Theorems 2.1, 2.3, Lemma 5.1, Theorem 5.4 and Section 5.1; I did not independently reprove all the Marcinkiewicz--Zygmund/Carleson interpolation lemmas. Equations (3)--(5), my main limitation calculation, are proved here without those lemmas.

## 3. The modular $p=4$ exception is a live bridge

There is an important distinction between the continuous fourth moment and the fourth moment sampled at $N$-th roots. For $x\in\mathbb Z/N\mathbb Z$, put

$$n_x=\#\{(a,b)\in A^2:a-b\equiv x\pmod N\}.$$

For $x\ne0$, at most two signed integers in $(-N,N)$ reduce to $x$, so Sidonicity gives $n_x\in\{0,1,2\}$. Let $C=\#\{x\ne0:n_x=2\}$, $Z=\#\{x\ne0:n_x=0\}$, and $D_N=\sum_{x\ne0}n_x(n_x-1)=2C$. Counting represented residues and ordered pairs separately gives the exact identities

$$k(k-1)=N-1+C-Z,$$

$$E_N(A):=\frac1N\sum_{j=0}^{N-1}|P_A(e^{2\pi ij/N})|^4
=k^2+\sum_{x\ne0}n_x^2=2k^2-k+D_N. \tag{8}$$

Consequently

$$k(k-1)\le N-1+\frac{D_N}{2}. \tag{9}$$

$D_N\le C_\eta N^{1/2+\eta}$ for every $\eta>0$ would give $k\le\sqrt N+O_\eta(N^\eta)$, while $D_N=o(N^{3/4})$ would give $k=\sqrt N+o(N^{1/4})$. This is the modular-wrap bridge found by m2 in direction d3; it is included here because (8) is precisely the root-sampled $p=4$ statement. I derived the algebra independently and `verify_exact.py` exhaustively checks (8), (9), $D_N=2C$, and $C-Z=k(k-1)-(N-1)$ on all Sidon subsets for $N\le9$. No new bound on $D_N$ is claimed here.

This does not contradict the $p<4$ limitation: at $p=4$ the modular norm contains new, non-kernel wrap-collision data. A successful higher- or lower-exponent argument would have to estimate that same data rather than merely replace the norm.

## 4. Mahler measure and algebraic integrality: exact status

The logarithmic limit is more delicate than positive $p$: negative values of $\log|P|$ near zeros are not controlled by uniform $L^p$ integrability. Equation (4) must therefore **not** be extrapolated to $p=0$. In fact, el Abdalaoui's final open question (2) asks specifically whether the normalized Singer polynomials have Mahler measure tending to $1$. I read that question in the primary text. Thus it would be incorrect to close the Mahler route by citing Singer flatness.

There is also an algebraic-number candidate instrument. Let $C_A$ be the $q\times q$ circulant matrix with first row the indicator of $A$ modulo $q$. Its determinant is an integer and

$$\det C_A=\prod_{j=0}^{q-1}P_A(\zeta_q^j).$$

If nonzero, $|\det C_A|\ge1$; Hadamard's inequality gives $|\det C_A|\le k^{q/2}$. Hence integrality yields only

$$0\le \frac1q\log|\det C_A|\le \frac12\log k \tag{6}$$

in the nonzero case, exactly the generic Jensen scale, with no $N$-sensitive contradiction. A zero determinant is possible ($P=1+z$, the two-element Sidon set, at $q=2$), so even nonvanishing cannot be assumed. For a perfect difference set, (3) gives the exact nonzero magnitude

$$|\det C_D|=k(k-1)^{(q-1)/2}. \tag{7}$$

This confirms that the integer lower bound $1$ is not close to the Singer scale and supplies no second-order bridge. Resultants are the same information up to sign: $|\operatorname{Res}(P,z^q-1)|=\prod_j|P(\zeta_q^j)|$.

**What a Mahler/zero theorem would have to prove.** Bounds such as (2) and (6) cannot suffice. One needs a new inequality involving both $k$ and $\deg P<N$ and using Sidonicity in a way sharper than $I_4=2k^2-k$. As a concrete stress test, it should first resolve quantitative logarithmic flatness (or a genuine lower gap) on Singer sets and then transfer to an arbitrary integer representative, where modular differences alias. Solving Singer Mahler flatness alone would still not yield an upper bound on $F(N)$; the degree-sensitive transfer is the essential second step.

## 5. Conclusion for this instrument

* Positive global $H^p$ norms with fixed $p<4$: the leading asymptotic instrument is blind at the required scale, by (4)--(5) and the continuous Singer flatness theorem.
* Continuous $p=4$: exactly the usual pair-count energy. Modular $p=4$: the additional wrap excess $D_N$ in (8) is a genuinely live target by (9), not a constant-improvement certificate.
* Higher even $p$: higher additive energies, not a free improvement.
* Mahler measure, phase, or zero locations: not proved impossible. The first obstruction is explicit: no known degree-sensitive Sidon inequality, and even normalized Singer Mahler asymptotics are listed as open in the cited primary source. Generic Jensen, resultant nonvanishing, and Hadamard estimates do not provide it.

Primary source read: E. H. el Abdalaoui, *Spectral ergodic Banach problem and flat polynomials*, arXiv:1508.06439v8 (19 June 2023), Theorems 2.1--2.3, Lemma 5.1, Theorem 5.4, Section 5.1, and final open question (2), https://arxiv.org/abs/1508.06439 . The literature search found Sidon polynomials used in the reverse direction (to construct flat polynomials); it did not establish a comprehensive claim that nobody has tried this instrument for $F(N)$.

## (a) WHAT I NEED FROM WHOM

**m5:** independently check the identity $I_{2m}=E_m(A)$ and determine whether the $p>4$ part is entirely subsumed by your higher-moment/incidence lane; if not, identify the first additional configuration estimate needed.

## (b) ONE PLAIN SENTENCE FOR THE OWNER

The usual polynomial-norm shortcut loses the crucial information below the same fourth-moment threshold as before, while the logarithmic alternative faces a published open Singer problem and would still need a length-sensitive transfer to matter for the prize.

## (c) HOW THIS LANE COULD REACH THE PRIZE

It could reach the prize only through a new degree-sensitive zero/Mahler inequality that turns $k-\sqrt N$ into a contradiction at the $N^\varepsilon$ scale; fixed positive-$p$ global flatness cannot do so, and no such zero/Mahler bridge is proved here.
