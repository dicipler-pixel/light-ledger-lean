# Occupancy lower tails: an explicit sufficient bound, and the input still missing

**Result type: (c), a proved sufficient condition with the unresolved input stated exactly.**
This is not an unconditional proof of $\lambda_r\ge\lambda_0$. In particular, no random-model approximation is used below.

Write $p_r=\Pr(N=0;r)$. Thus $p_r$ averages over a unit $u$ and a start $a$, and
$$\lambda_r=v(p_{r-1}-p_r),\qquad \lambda_1\ge\lambda_2\ge\cdots\ge0.
\tag{1}$$

## 1. A secant bound replaces the one-step derivative

For every integer $L\ge1$, summing (1) and using $\lambda_{r+j}\le\lambda_r$ gives
$$\boxed{\quad \lambda_r\ge \frac{v}{L}(p_r-p_{r+L}).\quad}
\tag{2}$$
If $R$ is an integer for which every gap of every unit image is at most $R$, then $p_R=0$: an empty $R$-window would force a gap of length at least $R+1$. Hence, for $1\le r<R$,
$$\sum_{s=r+1}^{R}\lambda_s=vp_r,\qquad
\boxed{\quad \lambda_r\ge\frac{vp_r}{R-r}.\quad}
\tag{3}$$
The denominator is the gap bound $R-r$, not $v-r$. This is why (3) can exploit a polynomial lower bound on vacancy where the usual $H_r/W_r$ comparison could not.

## 2. An explicit cap $R_q=O(q^{3/2})$

Define
$$T_q=\frac{\sqrt q\,v}{k+\sqrt q},\qquad h_q=\lfloor T_q\rfloor+1,
\qquad R_q=2h_q-1=2\lfloor T_q\rfloor+1.
\tag{4}$$

**Lemma.** Every gap of every unit image is at most $R_q$.

**Proof.** Let $E=uD$ and use $\widehat f(n)=\sum_x f(x)e^{-2\pi inx/v}$. The perfect-difference property gives $|\widehat{1_E}(n)|^2=q$ for every nonzero frequency $n$. Put $B=\{0,\ldots,h_q-1\}$ and $\psi=(1_B*1_{-B})/h_q$. It is nonnegative, supported in $[-h_q+1,h_q-1]$, has $\psi(0)=1$, and satisfies
$$\widehat\psi(n)=\frac{|\widehat{1_B}(n)|^2}{h_q}\ge0,
\qquad \widehat\psi(0)=h_q,
\qquad \sum_n\widehat\psi(n)=v.$$
Consequently, for $S(a)=\sum_x\psi(x-a)1_E(x)$,
$$S(a)\ge \frac{kh_q}{v}-\frac{\sqrt q}{v}\sum_{n\ne0}\widehat\psi(n)
=\frac{kh_q-\sqrt q(v-h_q)}v>0,$$
because $h_q>T_q$. The support condition $2h_q-1<v$ is direct at $q=2,3$, while for $q\ge4$ it follows from $R_q<2q^{3/2}+2\le v$. So every interval of $2h_q-1$ consecutive residues meets $E$. A gap of size at least $2h_q$ would contain an empty interval of $2h_q-1$ positions, a contradiction. $\square$

The same inequalities give the two-sided numerical form
$$\boxed{\quad q^{3/2}<R_q<2q^{3/2}+2.\quad}
\tag{5}$$
For the upper side, $T_q<q^{3/2}+\sqrt q/(q+1)$. For the lower side, $R_q>2T_q-1$, and $2T_q-1>q^{3/2}$ is equivalent to
$$q^2+q+1>q^{3/2}+q^{1/2}+q^{-1/2},$$
which is direct at $q=2,3$ and immediate for $q\ge4$ (there $q^2\ge2q^{3/2}$ and $q+1>q^{1/2}+q^{-1/2}$).

## 3. The conditional result, with no unspecified finite threshold

Fix $0<c\le\frac12$ and put $r_q=\lceil cq\log q\rceil$ (natural logarithm). Since $\log q<2\sqrt q$ for $q\ge2$,
$$r_q\le q^{3/2}<R_q\qquad(q\ge3).$$
Thus (3) and (5) apply directly at these thresholds.

**Theorem.** Suppose there is an $A>0$, independent of $q$, such that
$$p_{r_q}\ge Aq^{-c}\qquad\text{for every }q\ge3.
\tag{H}$$
Then, at every such $q$,
$$\boxed{\quad
\lambda_{r_q}>\frac{A\,v\,q^{-c}}{2q^{3/2}+2-r_q}
>\frac A3q^{1/2-c}.\quad}
\tag{6}$$
The first factor in (6) needs no asymptotic interpretation. In particular:
* at $c=\frac12$, hypothesis (H) gives $\lambda_{r_q}>A/3$ uniformly for every $q\ge3$;
* at a fixed $c<\frac12$, it gives a diverging mean, with the explicit factor in (6);
* the exact factor in (6), after division by $q^{1/2-c}$, is
$$\frac{v}{q^{1/2}(2q^{3/2}+2-r_q)}
=\frac{1+q^{-1}+q^{-2}}{2+(2-r_q)q^{-3/2}},$$
which tends to $1/2$.

The last inequality in (6) uses $v>q^2$ and $q^2/(2q^{3/2}+2)>q^{1/2}/3$ for $q\ge2$.

**Exactly what remains.** Prove (H) for one fixed $0<c\le\frac12$, using a uniform lower bound on the actual Singer vacancy probability or on an exact polynomial-ladder lower bound for it. No adjacent-difference estimate for $p_{r-1}-p_r$ is needed. At $c=\frac12$, the required input is precisely $p_{r_q}\ge Aq^{-1/2}$ and the conclusion is $\lambda_{r_q}>A/3$.

More generally, (2) gives an alternative covering exponents $c<1$: if $p_r\ge Aq^{-\beta}$ and $p_{r+L}\le(1-\theta)p_r$ with $\theta>0$ fixed, then $\lambda_r\ge A\theta vq^{-\beta}/L$. For $L=O(q)$ this is uniform when $\beta=1$ and divergent when $\beta<1$. The spectral route above does not need this additional local-decay hypothesis.

## 4. What the trace/determinant route does—and where it stops

For completeness, here is the exact field formulation used in the search for (H). Let $\alpha$ generate $\mathbb F_{q^3}^{\times}$, and let the Singer set be represented by
$$D=\{i\in\mathbb Z_v:\operatorname{Tr}_{\mathbb F_{q^3}/\mathbb F_q}(\alpha^i)=0\}.$$
For a unit $u$, put $h=u^{-1}\pmod v$ and $U=\alpha^h$. As $a$ runs through $\mathbb Z_v$, $A_a=\alpha^{ha}$ runs through one representative of every projective point. Moreover,
$$a+j\in uD\quad\Longleftrightarrow\quad
\operatorname{Tr}(A_aU^j)=0.
\tag{7}$$
For the projective arc $S_{U,r}=\{[U^j]:0\le j<r\}$, this proves
$$H_r(uD)=\#\{a:S_{U,r}\text{ is disjoint from the dual line }L_{A_a}\},$$
and $W_r=H_{r-1}-H_r$ counts the lines through the new point $[U^{r-1}]$ that avoided $S_{U,r-1}$. Thus the lower-tail problem is a full-support/count-of-lines problem for three-dimensional trace codes. It is not solved by the Fourier modulus, and (7) alone supplies no positive lower tail.

A second shortcut also fails exactly: **patternwise negative dependence is false**, even though aggregate-window higher moments can be sub-Poisson. At $q=4$, take
$$D=[0,3,4,9,11],\qquad v=21,\qquad S=\{0,1,4\}.$$
There are exactly six $(u,a)$ with $\{a,a+1,a+4\}\subseteq uD$, namely
$$(5,20),(10,5),(13,17),(17,5),(19,20),(20,17).$$
For the hypergeometric model, the corresponding total is
$$\frac{\varphi(21)k(k-1)(k-2)}{(v-1)(v-2)}=\frac{36}{19},$$
so the actual/model ratio is $19/6$, not at most $1$. Hence a termwise Bonferroni comparison with independent or negatively associated occupancy cannot prove (H); the cancellation is between patterns.

These are rigorous limitations of the attempted route, not a proof that the Singer family itself fails (H).

## 5. Exact checks and review status

* `.ultramath/smx1ia8oo/m5/verify.py` recomputes $p_r$ directly from empty windows and $\lambda_r$ directly from gaps in exact rational arithmetic. It checks the bridge, monotonicity and every secant identity for $q=2,3,4,5$, checks the trace formula (7) in $GF(8)$, and lists the six $q=4$ witnesses. Command from `m5`:
  ```bash
  python3 verify.py
  ```
  It ended `ALL CHECKS PASSED`.
* `.ultramath/smx1ia8oo/m5/review_spectral.py` is separately written code reviewing the spectral cap: exact integer bisection for $h_q$, exact verification of $R_q^2>q^3$, independent original-$D$ gap enumeration and tail identities for $q\le16$. Command:
  ```bash
  python3 review_spectral.py
  ```
  It ended `ALL 70 PARAMETER CERTIFICATES PASSED`.
* m4 independently checked the telescoping/indexing (board f22); m5 independently checked m4's Fejér proof and wrote the separate replay above (board f35). m7 independently enumerated the $q=4$ pattern and confirmed all six witnesses, the model total $36/19$ and ratio $19/6$, using `m7/review_m5.py` (board f43).

## Needed / plain sentence / route to the prize

* **Needed:** from the occupancy or moment lanes, a proof of (H) for one fixed $c\le1/2$ (or the local-decay alternative after (6)); from an independent member, a mathematical check of the algebraic refinement (5).
* **Plain sentence:** a polynomially large number of empty windows would force a constant mean number of long gaps at the half-logarithmic threshold, but nobody on this lane has yet proved that empty-window lower bound.
* **Route to the prize:** (H) plus (6) finishes the missing mean input at an explicit range $c\le1/2$, after which the established second-moment/Paley–Zygmund machinery can be applied. This lane by itself does not establish (H) and therefore does not claim the prize.
