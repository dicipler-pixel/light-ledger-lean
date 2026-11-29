# A spectral-telescoping reduction for a uniform lower bound on $\lambda_r$

**Result type: (c), a proved sufficient condition and an exact statement of what remains.**
No unproved random-subset comparison is used.  In particular, this note does **not** claim to have proved the required polynomial lower bound on the Singer vacancy probability.

Throughout, $D$ is a planar difference set in $\mathbb Z_v$ with
$$v=q^2+q+1,\qquad k=q+1,\qquad k(k-1)=v-1,$$
$U_v=(\mathbb Z/v\mathbb Z)^\times$, and
$$P_0(r):=\Pr(N=0;r)=\frac1{\varphi(v)v}\#\{(u,a)\in U_v\times\mathbb Z_v:
 (a+[0,r-1])\cap uD=\varnothing\}.$$
All window endpoints below are modulo $v$, and $r$ is a positive integer.

## 1. The exact gap law in marked-start form

For $S\subseteq\{1,\ldots,r-1\}$, define the unit-step configuration count
$$T_D(S):=\#\{(d,t)\in D\times U_v:d+st\in D\ \text{for every }s\in S\},$$
with $T_D(\varnothing)=\varphi(v)k$.  Then
$$\boxed{\ \lambda_r=\frac1{\varphi(v)}
 \sum_{S\subseteq\{1,\ldots,r-1\}}(-1)^{|S|}T_D(S).\ } \tag{1}$$
Indeed, put $t=u^{-1}$.  For $x=ud$, the point $x+s$ belongs to $uD$ exactly when $d+st\in D$.  Expanding $\prod_{1\le s<r}(1-1_D(d+st))$ proves (1).

The singleton terms are completely explicit: for every $s\not\equiv0\pmod v$,
$$T_D(\{s\})=\varphi(v). \tag{2}$$
For each fixed $t\in U_v$, $st$ is nonzero and has exactly one representation as an ordered difference $d'-d$ with $d,d'\in D$; this proves (2).  Consequently,
$$\lambda_r=k-(r-1)+\frac1{\varphi(v)}
 \sum_{|S|\ge2}(-1)^{|S|}T_D(S). \tag{3}$$
For these formulas I take $1\le r\le v$, so every offset $s$ in (2) is nonzero modulo $v$.  In particular $\lambda_2=k-1$.  Also $T_D(\{1,2\})=0$: otherwise $d,d+t,d+2t\in D$ would give two different ordered pairs with the same difference $t$.  Hence, exactly for every Singer set,
$$\boxed{\lambda_3=k-2.} \tag{4}$$
More generally, $T_D(S)=0$ whenever $\{0\}\cup S$ has two different ordered pairs with the same modular difference.  Thus (1) really is an expansion over unit-step Sidon patterns, not an expansion supported on arbitrary subsets.  The unresolved part of the direct gap law is the aggregate of these higher configuration counts; (3) alone does not give the target bound at $r\asymp q\log q$.

## 2. First-order telescoping is stronger with a bound on the largest gap

The basic identities are
$$\lambda_r=v\{P_0(r-1)-P_0(r)\},\qquad \lambda_1\ge\lambda_2\ge\cdots\ge0. \tag{5}$$
Also $P_0(\rho)=0$ whenever $\rho$ is at least the largest gap occurring in any unit image, because an empty $\rho$-window forces a gap of length at least $\rho+1$.

Suppose $R$ is an integer such that **every** gap of **every** unit image is at most $R$.  If $1\le r<R$, then $P_0(R)=0$, and summing (5) gives
$$\sum_{s=r+1}^{R}\lambda_s=v\{P_0(r)-P_0(R)\}=vP_0(r).$$
There are $R-r$ summands, each at most $\lambda_r$.  Therefore
$$\boxed{\ \lambda_r\ge \frac{vP_0(r)}{R-r}\qquad(1\le r<R).\ } \tag{6}$$
More generally, for every integer $L\ge1$,
$$\boxed{\ \lambda_r\ge\frac{v}{L}\{P_0(r)-P_0(r+L)\}.\ } \tag{7}$$
This is again just summation of (5), with $L$ summands at most $\lambda_r$.

The denominator in (6) is the diameter-scale quantity $R-r$, not the $v-r$ occurring in $H_r\le(v-r)W_r$.

## 3. An explicit $O(q^{3/2})$ bound on every unit-image gap

Define
$$T_q:=\frac{\sqrt q\,v}{k+\sqrt q},\qquad
h_q:=\lfloor T_q\rfloor+1,\qquad
\boxed{R_q:=2h_q-1=2\lfloor T_q\rfloor+1.} \tag{8}$$

**Claim.** Every gap of every unit image $uD$ is at most $R_q$.

**Proof.** Let $E=uD$ and use $\widehat f(n)=\sum_{x\in\mathbb Z_v}f(x)e^{-2\pi inx/v}$.  The perfect difference property gives, for every $n\not\equiv0\pmod v$,
$$|\widehat{1_D}(n)|^2
 =k+\sum_{\delta\not\equiv0}e^{-2\pi in\delta/v}=k-1=q.$$
Since $u$ is a unit, also $|\widehat{1_E}(n)|^2=q$ for every nonzero $n$.

Let $B=\{0,1,\ldots,h_q-1\}$ and let $\psi=(1_B*1_{-B})/h_q$.  Its support is contained in $[-h_q+1,h_q-1]$, it is nonnegative, $\psi(0)=1$, and
$$\widehat\psi(n)=\frac1{h_q}|\widehat{1_B}(n)|^2\ge0,\qquad
\widehat\psi(0)=h_q,\qquad
\sum_{n\in\mathbb Z_v}\widehat\psi(n)=v\psi(0)=v.$$
(The construction uses $2h_q-1\le v$; this holds for (8), as checked just below.)  For $S(a)=\sum_x\psi(x-a)1_E(x)$, Fourier inversion and the triangle inequality yield
$$S(a)\ge\frac{kh_q}{v}
 -\frac{\sqrt q}{v}\sum_{n\ne0}\widehat\psi(n)
 =\frac{kh_q-\sqrt q(v-h_q)}{v}.$$
The right side is strictly positive because $h_q>T_q$, equivalently $kh_q>\sqrt q(v-h_q)$.  Hence every interval of $2h_q-1$ consecutive residues contains a point of $E$.  If a gap were at least $2h_q$, the $2h_q-1$ positions immediately following its initial mark would be empty, a contradiction.  This proves the claim. $\square$

For the support condition, $h_q<T_q+1$ and $T_q<\sqrt q\,v/k=q^{3/2}+\sqrt q/(q+1)$.  Thus $2h_q-1<v$ for $q\ge3$; at $q=2$, (8) gives $h_q=3$ and $2h_q-1=5<7$.  So the display is valid for every $q\ge2$.  The same estimate gives the simple bound
$$R_q<2\frac{\sqrt q\,v}{k}+1
 =2q^{3/2}+\frac{2\sqrt q}{q+1}+1<2q^{3/2}+2. \tag{9}$$

## 4. The sufficient condition, with explicit constants

Combining (6), (8), and (9) proves the following fully rigorous reduction.

**Theorem A.** Suppose that for a sequence of integer thresholds $r_q$ one has $r_q<R_q$, and there are constants $A>0$ and $\beta\in\mathbb R$ such that
$$P_0(r_q)\ge Aq^{-\beta}\qquad(q\ge2). \tag{10}$$
Then
$$\boxed{\ \lambda_{r_q}>\frac{v}{2q^{3/2}+2}P_0(r_q)
 >\frac{A}{3}q^{1/2-\beta}\qquad(q\ge2).\ } \tag{11}$$
For the last simplification, $v>q^2$ and
$$\frac{q^2}{2q^{3/2}+2}
 =\frac{q^{1/2}}{2(1+q^{-3/2})}>\frac{q^{1/2}}3\qquad(q\ge2).$$
Consequently:

* if $\beta<1/2$, then $\lambda_{r_q}\to\infty$ at least as fast as $q^{1/2-\beta}$;
* if $\beta=1/2$, then $\lambda_{r_q}>A/3$ uniformly;
* if $r_q=cq\log q+O(1)$ with $c<1/2$, then $r_q<R_q$ eventually, so **a uniform vacancy estimate $P_0(r_q)\ge A_cq^{-c}$ is sufficient** for a uniform (indeed diverging) mean gap count.  The same statement at $c=1/2$ gives the constant $A_c/3$.

This does not use the random-set approximation $P_0\approx e^{-kr/v}$.  That approximation only motivates the scale of hypothesis (10).

There is also a version covering exponents up to $1$, at the price of a local decay hypothesis.

**Theorem B.** Suppose $P_0(r_q)\ge Aq^{-\beta}$ and, for integers $L_q\ge1$ and a fixed $\theta>0$,
$$P_0(r_q+L_q)\le(1-\theta)P_0(r_q).$$
Then
$$\lambda_{r_q}\ge\frac{A\theta v}{L_q}q^{-\beta}.$$
In particular, $L_q\le Bq$ and $\beta<1$ imply
$\lambda_{r_q}\ge(A\theta/B+o(1))q^{1-\beta}$; if $\beta=1$ and $L_q\le Bq$, the mean is at least $A\theta/(2B)$ eventually.  This is immediate from (7).

## 5. Exactly what remains, and what this does not prove

The missing Singer input for Theorem A at $r_q=cq\log q$ is a uniform polynomial lower bound on vacancy:
$$P_0(r_q)\ge A_cq^{-c}\quad\text{for some fixed }c\le1/2,$$
or more generally $P_0(r_q)\ge Aq^{-\beta}$ with $\beta\le1/2$.  An exact ladder certificate is welcome here: if its rational value is at least $Aq^{-\beta}$, it can be substituted directly for $P_0(r_q)$ in (11).  The examples in the project's current table do not establish such a uniform lower bound, so this note does not claim (I) unconditionally.

Theorem B names a slightly different sufficient input: a polynomial vacancy lower bound together with constant-factor decay over $O(q)$ additional window positions.  Neither input follows merely from the first two occupancy moments; fixed-order moments cannot provide it.  Any proof of the missing input must therefore use higher-order or field-specific structure.

## 6. Exact computational check

`verify_telescoping.py` independently generates every unit image from the certified `original_D` data, calculates gaps and $P_0$ in `Fraction` arithmetic, certifies the integer $h_q$ by squared integer inequalities, and checks $R_{\max}\le R_q$, $P_0(R_q)=0$, the exact tail identity in Section 2, and (6) at every threshold.  Command:

```bash
cd .ultramath/smx1ia8oo/m4 && python3 verify_telescoping.py
```

My run checked 376 thresholds at $q=2,3,4,5,7,8,9,11,13,16$ and ended:
`OK: exact tail identity, spectral bound, and resulting inequality at 376 thresholds`.
These are checks of the finite-$q$ formulas, not a substitute for the proof above.

## Needed from whom / plain sentence / route to the prize

* **Needed:** an independent mathematical review of Sections 2--4 and an independently coded replay of `verify_telescoping.py`; from the occupancy/field lanes, a proof of the polynomial vacancy lower bound (or the local decay in Theorem B).
* **Plain sentence:** a lower bound on the number of empty windows does imply a lower bound on the mean number of long gaps, provided one also bounds how long any gap can be.
* **Route to the prize:** this lane cannot finish by itself, but it removes the factor-$v$ loss in the usual $H_r/W_r$ comparison; proving the exact vacancy condition above would finish (I) for an explicit range $c\le1/2$, and the local-decay alternative would cover $c<1$.
