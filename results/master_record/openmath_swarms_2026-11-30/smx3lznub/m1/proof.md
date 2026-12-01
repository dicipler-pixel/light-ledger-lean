# An explicit diameter bound below 1.88607

## Result

For every integer \(k\ge 20000\),
\[
\boxed{\quad d(k)\ge k^2-\frac{18859}{10000}\,k^{3/2}
      =k^2-1.8859\,k^{3/2}.\quad}
\]
This is strict progress over \(1.88607\), since
\(188607/100000-18859/10000=17/100000\).
The exact certificate actually gives the sharper error form
\[
 d(k)\ge k^2-\frac{1885868}{1000000}k^{3/2}-44
       =k^2-1.885868\,k^{3/2}-44
 \qquad(k\ge1000).
\]
Thus no numerical extrapolation is involved in either bound.

The proof uses a new exact rational certificate for the vector-valued
smoothing framework.  I first prove the transfer inequality in full, so the
result does not depend on any unverified numerical assertion or on an
asymptotic version of that framework.

## 1. The exact certificate

Set \(m=64\), \(L=4\), \(R=8\), and \(n=Lm=256\).  The file
`certificate_data.json` contains integer arrays
`lambda_ints`, `half_ints`, and `w_ints`, together with the numerator and
denominator of one rational number \(\eta\).  These integers define the
certificate, with no floating-point reconstruction:

* \(\lambda_r=\text{lambda_ints}[r]/10^{12}\);
* if the \(r\)-th row of `half_ints` is \(h_0,\ldots,h_{31}\) and
  \(H_r=2\sum_{j=0}^{31}h_j\), then
  \(p_j^{(r)}=h_j/H_r\) for \(j<32\), and
  \(p_{32+j}^{(r)}=h_{31-j}/H_r\) for \(0\le j<32\);
* \(w_j^{(r)}=\text{w_ints}[r][j]/10^9+\eta\) for \(0\le j<256\), and
  \(w_j^{(r)}=1\) for \(j\ge256\).

Put
\[
 a=m\sum_{r=0}^{7}\lambda_r\sum_{i=0}^{m-1}(p_i^{(r)})^2,
 \qquad
 b=1+2\left(\frac1m\sum_{r=0}^{7}\lambda_r
       \sum_{j=0}^{n-1}(w_j^{(r)})^2-L\right).
\]
The standard-library-only script `verify_certificate.py` uses
`fractions.Fraction` for **every** mathematical check.  It verifies the
normalizations, positivity and symmetry, all \(257\) covering inequalities
\[
 \sum_{r=0}^{7}\lambda_r\sum_{i=0}^{m-1}p_i^{(r)}w_{q+i}^{(r)}\ge1
 \qquad(0\le q\le n),
\]
positivity of \(b\), and the exact comparisons
\[
 ab<\left(\frac{943}{1000}\right)^2,\qquad 64b<44,
\]
\[
 G:=\frac{5a}{7}+\frac{7b}{5}
 <\frac{1885868}{1000000}
 <\frac{188587}{100000}.
\]
It also reconstructs the raw coverage and verifies that \(\eta\) is exactly
the rational-repair increment
\[
 \eta=\max\left\{0,\max_{0\le q<n:\rho_q>0}
 \frac{1-M_q}{\rho_q}\right\},
\]
where \(M_q\) is the coverage before adding \(\eta\) and
\(\rho_q=\sum_r\lambda_r\sum_{i:q+i<n}p_i^{(r)}\).  Consequently the common
shift preserves all covering inequalities.  The minimum repaired slack is
exactly zero.  The informational decimal values (not used in any proof step)
are \(a\approx1.3133550945\), \(b\approx0.6769692039\), and
\(G\approx1.8858676672\).  Full exact fractions are printed in
`verification.txt`.  The certificate data have SHA-256
`af8be4bd6313b7ba9f54610b0f32cdd88dacc46597ddb6a631fe4e53aea7cc78`.

## 2. Finite vector-smoothing transfer inequality

I use the notation of Section 1 and prove the following.  If
\(A\subset\{0,\ldots,D\}\) is a \(k\)-element Sidon set of diameter \(D\),
\(N=D+1\), \(H=mh\) for a positive integer \(h\), and \(N\ge2LH\), then
\[
\boxed{\quad k^2\le (D+bH)\left(1+\frac{a(k-1)}H\right).\quad}
\tag{1}
\]

For each \(r\), define a probability kernel on \(\mathbb Z\) by
\[
 K_s^{(r)}=p_i^{(r)}/h\qquad(ih\le s<(i+1)h,\ 0\le i<m),
\]
and zero elsewhere.  Its support has length \(H\), and symmetry of \(p^{(r)}\)
gives \(K_s^{(r)}=K_{H-1-s}^{(r)}\).  Let
\(u_r=\mathbf1_A*K^{(r)}\) and
\(C_r(d)=\sum_sK_s^{(r)}K_{s+d}^{(r)}\).  Then \(C_r\) is nonnegative, even,
and has total mass one.  Also
\[
 C_r(0)=\frac1H\,m\sum_i(p_i^{(r)})^2.
\]
If \(\Delta(A)\) is the set of positive differences, its elements are
pairwise distinct.  Hence
\[
\begin{aligned}
 \|u_r\|_2^2
 &=kC_r(0)+2\sum_{d\in\Delta(A)}C_r(d)\\
 &\le kC_r(0)+2\sum_{d\ge1}C_r(d)
  =1+(k-1)C_r(0).
\end{aligned}
\]
Therefore the vector energy satisfies
\[
 \mathcal E:=\sum_r\lambda_r\|u_r\|_2^2
 \le1+\frac{a(k-1)}H.
\tag{2}
\]

Next define \(Q_r\) on \(J=\{0,\ldots,N+H-2\}\).  On the left \(LH\) points,
give the \(j\)-th consecutive block of length \(h\) the value \(w_j^{(r)}\)
for \(0\le j<n\); reflect the same definition at the right \(LH\) points;
and use the value \(1\) everywhere else.  For every
\(0\le x<N\), the kernel--boundary claim is
\[
 \sum_r\lambda_r\sum_{s=0}^{H-1}K_s^{(r)}Q_r(x+s)\ge1.
\tag{3}
\]
Indeed, in the interior all relevant \(Q_r\) values are \(1\).  On the left,
write \(x=qh+t\), \(0\le t<h\).  The left-hand side is
\((1-t/h)M_q+(t/h)M_{q+1}\), where \(M_q\) is the covering expression in
Section 1.  The right endpoint follows from kernel symmetry.  The hypothesis
\(N\ge2LH\) makes the boundary regions disjoint.

Summing (3) over \(x\in A\) and changing the order of summation gives
\[
 k\le\sum_r\lambda_r\langle Q_r,u_r\rangle.
\]
The support of each \(u_r\) lies in \(J\).  Cauchy--Schwarz in the direct sum
of the eight weighted \(\ell^2(J)\) spaces therefore yields
\[
 k^2\le\left(\sum_r\lambda_r\|Q_r\|_2^2\right)\mathcal E.
\]
A direct count of the two boundary regions gives
\[
\begin{aligned}
 \sum_r\lambda_r\|Q_r\|_2^2
 &=N+H-1+2h\sum_r\lambda_r\sum_{j=0}^{n-1}((w_j^{(r)})^2-1)\\
 &=N+bH-1=D+bH.
\end{aligned}
\]
Combining this with (2) proves (1).  Every step is a finite integer or real
identity/inequality; no asymptotic approximation has yet been made.

## 3. Choice of smoothing scale

Let \(X=k^{3/2}\), \(t=7/5\), and choose
\[
 h=\left\lceil\frac{tX}{m}\right\rceil,\qquad H=mh.
\]
Then \(tX\le H<tX+m\).  Since \(1/(1+x)\ge1-x\) for \(x\ge0\), (1) implies
\[
\begin{aligned}
 D
 &\ge \frac{k^2}{1+a(k-1)/H}-bH\\
 &\ge k^2-\frac{a k^2(k-1)}H-bH\\
 &\ge k^2-\frac{a}{t}\frac{k^2(k-1)}X-btX-bm\\
 &=k^2-GX+\frac{5a}{7}\sqrt{k}-bm,
\end{aligned}
\tag{4}
\]
where \(G=5a/7+7b/5\).  Discarding the positive \(\sqrt{k}\) term and using
the exact certificate comparisons gives, whenever \(N\ge2LH\),
\[
 D>k^2-GX-44.
\tag{5}
\]

### Validity for every \(k\ge1000\)

Distinct positive differences give \(D\ge k(k-1)/2\).  For \(k\ge1000\),
\(k-1\ge999k/1000\), \(\sqrt{k}\ge31\), and \(X=k\sqrt{k}\ge31000\).  Thus
\[
\begin{aligned}
D+1
&\ge \frac{k(k-1)}2+1
 \ge\frac{999}{2000}k^2
 =\frac{999}{2000}\sqrt{k}\,X
 \ge\frac{30969}{2000}X,\\
2LH=8H&<\frac{56}{5}X+512.
\end{aligned}
\]
Moreover,
\[
 \left(\frac{30969}{2000}-\frac{56}{5}\right)X
 =\frac{8569}{2000}X
 \ge\frac{8569}{2000}\cdot31000>512.
\]
Consequently \(N=D+1\ge2LH\), so (4)--(5) hold for every \(k\ge1000\).
The sharper \(O(1)\) statement in the Result follows immediately from
\(G<1885868/1000000\) and minimization over all \(k\)-element Sidon sets.

### Removing the additive error

Put \(g_0=188587/100000\) and \(g=18859/10000\).  Then
\(G<g_0\) and \(g-g_0=3/100000\).  For \(k\ge20000\),
\(\sqrt{k}\ge141\) (because \(141^2=19981\)), hence
\(X\ge141k\ge2820000\).  It follows that
\[
 (g-g_0)X\ge\frac3{100000}\cdot2820000
 =\frac{423}{5}=84.6>44.
\]
Therefore (5) gives
\[
 D>k^2-g_0X-44
  \ge k^2-gX+\left(\frac{423}{5}-44\right)
  >k^2-gX.
\]
Taking the minimum \(D=d(k)\) proves the boxed theorem.

## 4. Reproduction and limitations

Run
```bash
python3 verify_certificate.py
```
in this directory.  It completes in about one second here and exits
successfully only after all exact assertions pass.  `verification.txt` is the
captured output.  The exploratory optimization scripts under `work/` are not
part of the proof.

I did **not** prove that the Hou--Zhao family has the conjectured global
\(2\sqrt2/3\) floor, and the numerical plateaus encountered during discovery
are not used as evidence.  I did not settle values below the explicit
cutoffs, find a refuting Sidon set, or prove a new structural theorem for
optimal rulers.  The certificate is a finite feasible system, not a claim of
global optimality; better reported certificate families may of course give
better constants.
