# A finite, effective form of the five-block contradiction

## Result

The argument summarised in the review does not require compactness or a
stationary limiting process.  It has a finite quantitative version.  In
particular, the five-block argument gives the effective Singer bound

\[
 M_d > (3/2+\delta)d/s,\qquad \delta=10^{-71},
\]
whenever \(q\ge 24n/\delta\), where \(n=v/d\).  Since \(s\le q+1\), this
implies
\[
 M_d > (3/2+5\cdot10^{-72})d/q
\]
in the same range.  Thus, for the preferred divisor \(d^*=v/3\), one may
take \(n=3\), \(q\ge72\cdot10^{71}\), and
\(\epsilon=5\cdot10^{-72}\).  The threshold is absurdly large but completely
explicit.  All numerical decisions behind this statement are replayed by
`verify_effective.py` using only integer and rational arithmetic.

This uses the already established packing lower bound, but not the disputed
compactness step.  It says nothing about optimising the argument for
\(h>5\), and it is not a verification of any part of the external document
beyond the argument summarised in the problem.

## 1. Finite empirical laws and their exact capacity

Let \(p_0,\ldots,p_{s-1}\) be the cyclic support in increasing order, with
indices modulo \(s\), and let \(g_i>0\) be the forward gap from \(p_i\) to
\(p_{i+1}\).  Put
\[
 \mu=d/s,\qquad \alpha=n\mu/s=nd/s^2,\qquad \beta=n/s,
 \qquad L=G/\mu,
\]
where \(G\) is the largest gap.  For \(i\in\mathbb Z/s\mathbb Z\), define
\[
 S_{i,0}=0,\qquad S_{i,r}=\sum_{t=0}^{r-1}g_{i+t}\quad(1\le r\le5),
\]
and let \(\nu_r\) be the empirical probability law of \(S_{i,r}/\mu\) when
\(i\) is uniform.  Cyclic telescoping gives, exactly,
\[
 \int x\,d\nu_r(x)=r.                                      \tag{1}
\]
Also \(\nu_1\) is supported in \([0,L]\).

The pair \((i,r)\), \(1\le r\le5<s\), maps injectively to the ordered support
pair \((p_i,p_{i+r})\).  Indeed, the first coordinate recovers \(i\), and the
second then recovers \(r\).  The forward distance is \(S_{i,r}\).  Therefore a
nonzero residue used as a difference occurs at most \(n\) times in the union
of all these pairs, not \(5n\) times.  For every bounded interval \(I\), the
integer-point count \(|I/\mu\cap\mathbb Z|\le\mu|I|+1\) consequently gives
the exact inequality
\[
 \sum_{r=1}^5\nu_r(I)\le\alpha|I|+\beta.                    \tag{2}
\]
The same statement holds with the sum truncated at any \(r\le5\).

## 2. The six-term moment is already a finite expression

Put
\[
 T=\frac1s\sum_i\left|\sum_{j=0}^5
 \exp\bigl(3\pi i(S_{i,j}/\mu-j)\bigr)\right|^2.
\]
Expanding the square and using
\(S_{i,j}-S_{i,k}=S_{i+k,j-k}\) gives the exact identity
\[
 T=6+2\sum_{r=1}^5(6-r)\operatorname{Re}
 \int e^{3\pi i(x-r)}\,d\nu_r(x).                         \tag{3}
\]
No independence and no compactness appear here.

Let \(U_r\) be uniform on \([r-1/2,r+1/2]\).  Direct integration gives
\[
 \int e^{3\pi i(x-r)}\,dU_r(x)
 =\int_{-1/2}^{1/2}e^{3\pi iy}\,dy=-\frac{2}{3\pi}.         \tag{4}
\]
If \(\eta_r\) is an upper bound for the first Wasserstein distance
\(W_1(\nu_r,U_r)\), the \(3\pi\)-Lipschitz character in (3) yields
\[
 0\le T\le 6-\frac{20}{\pi}+6\pi\mathcal R,
 \qquad \mathcal R=\sum_{r=1}^5(6-r)\eta_r.                  \tag{5}
\]
It thus suffices to bound the \(\eta_r\) explicitly.

## 3. Stability of the top-loaded first law

We use the standard identity, for two distributions \(\nu,\tau\) supported
in a common interval \([0,R]\),
\[
 W_1(\nu,\tau)=\int_0^R|F_\nu-F_\tau|\,dt,
 \qquad m_\tau-m_\nu=\int_0^R(F_\nu-F_\tau)\,dt.             \tag{6}
\]

Write \(a=1/\alpha\), and suppose \(a\le L\).  Let \(\tau_1=\alpha\,dt\) on
\([L-a,L]\), a probability measure of mean \(L-a/2\).  Its CDF is zero below
that interval and is \(\alpha(t-L+a)\) inside it.  The tail case of (2)
says
\[
 \nu_1((t,L])\le\alpha(L-t)+\beta.
\]
Consequently \(F_{\nu_1}-F_{\tau_1}\) is nonnegative below the top interval
and is at least \(-\beta\) inside it.  Setting
\(\Delta=L-a/2-1\), equation (6), with means \(m_{\tau_1}=L-a/2\) and
\(m_{\nu_1}=1\), gives
\[
 W_1(\nu_1,\tau_1)\le|\Delta|+2\beta a.                     \tag{7}
\]
The quantile coupling between two uniform laws also gives
\[
 W_1(\tau_1,U_1)\le|\Delta|+|a-1|/4,
\]
because \(E|Z-1/2|=1/4\) for \(Z\) uniform on \([0,1]\).  Hence
\[
 \eta_1:=W_1(\nu_1,U_1)
 \le2|\Delta|+2\beta a+|a-1|/4.                              \tag{8}
\]

Now suppose
\[
 |L-3/2|\le\delta,\quad |\alpha-1|\le\delta,\quad
 \beta\le\delta,\quad 0<\delta\le1/2.                        \tag{9}
\]
Then \(|a-1|\le2\delta\), \(a\le2\), and
\(|\Delta|\le|L-3/2|+|a-1|/2\le2\delta\).  Thus (8) simplifies to
\[
 \eta_1\le(17/2)\delta.                                    \tag{10}
\]

## 4. A recursive CDF stability bound for the higher laws

Fix \(r\ge2\), write \(u=r-1/2\), and assume
\(\eta_j\ge W_1(\nu_j,U_j)\) for \(j<r\).  Put \(H_{r-1}=\sum_{j<r}\eta_j\).
The measure \(\sum_{j<r}U_j\) is precisely Lebesgue measure on
\([1/2,u]\).

Take optimal \(W_1\)-couplings \((X_j,Y_j)\) of \(\nu_j\) and \(U_j\).  For
any interval \(I\) and any \(\zeta>0\), if \(Y_j\) lies in the
\(\zeta\)-erosion of \(I\) and \(|X_j-Y_j|\le\zeta\), then \(X_j\in I\).
Markov's inequality and the unit density of \(\sum_{j<r}U_j\) therefore give
\[
 \sum_{j<r}\nu_j(I)\ge\sum_{j<r}U_j(I)
 -2\zeta-H_{r-1}/\zeta.
\]
Choosing \(\zeta=\sqrt{H_{r-1}/2}\) (and taking a limit if \(H_{r-1}=0\))
gives the interval error
\[
 D_{r-1}:=2\sqrt{2H_{r-1}}.                                 \tag{11}
\]

Next let \(q_r=\nu_r([0,1/2])\).  If \(S_{i,r}/\mu\le1/2\), at least one of
its \(r\) gaps is at most \(1/(2r)\le1/4\).  In an optimal coupling of
\(\nu_1\) and \(U_1\), every point of \(U_1\) is at least \(1/2\), so a gap
at most \(1/4\) must move by at least \(1/4\).  Cyclic stationarity and a
union bound give
\[
 q_r\le4r\eta_1.                                            \tag{12}
\]

For \(1/2<t\le u+1=r+1/2\), apply (2) to \(I=(1/2,t]\), with the sum
truncated at \(r\).  Separating the part of \(\nu_r\) below \(1/2\) and
using the interval error above yields
\[
 F_{\nu_r}(t)\le q_r+\alpha(t-1/2)+\beta
 -\sum_{j<r}U_j(I)+D_{r-1}.
\]
A direct split at \(t=u\) shows
\[
 \alpha(t-1/2)-\sum_{j<r}U_j(I)
 =F_{U_r}(t)+(\alpha-1)(t-1/2).
\]
The same inequality is trivial at \(t\le1/2\), using only \(q_r\).
Therefore, uniformly for \(0\le t\le u+1\),
\[
 F_{\nu_r}(t)\le F_{U_r}(t)+E_r,
 \qquad E_r=q_r+\beta+D_{r-1}+r|\alpha-1|.                   \tag{13}
\]

Both laws in (13) have mean \(r\).  Their CDF difference has integral zero
on a common supporting interval.  It is at most \(E_r\) up to \(u+1\), and
is nonpositive afterwards because \(F_{U_r}=1\) there.  Equality of the
positive and negative areas in (6) thus gives
\[
 \eta_r:=W_1(\nu_r,U_r)\le2(u+1)E_r=(2r+1)E_r.               \tag{14}
\]
Under (9), equations (10)--(14) reduce to the entirely explicit recursion
\[
 E_1=0,\qquad
 E_r\le(35r+1)\delta+2\sqrt{2\sum_{j<r}\eta_j},
 \qquad \eta_r\le(2r+1)E_r\quad(r=2,\dots,5).                 \tag{15}
\]
The square-root losses are crude, but they make effectiveness transparent.

## 5. Exact negativity certificate

For \(\delta=10^{-71}\), `verify_effective.py` starts with
\(\eta_1=17\delta/2\), rounds every square root **upwards** to a rational,
and computes rational upper bounds satisfying (15).  It proves by integer
comparisons that the resulting value satisfies
\[
 \mathcal R=\sum_{r=1}^5(6-r)\eta_r<7/363.                     \tag{16}
\]
Using \(3<\pi<22/7\), (5) then gives
\[
 0\le T<-\frac4{11}+\frac{132}{7}\mathcal R<0,
\]
a contradiction.  No floating-point comparison is involved in (16).
The script also certifies the slightly safer value \(\delta=10^{-72}\).

## 6. Making the Singer threshold explicit

Let \(k=q+1\), \(v=q^2+q+1=nd\), and let \(f\) be the fibre multiplicity
function.  Counting ordered same-fibre pairs through their nonzero
differences \(td\), \(1\le t<n\), gives the exact identity
\[
 \sum_x f(x)(f(x)-1)=n-1.
\]
Since \(0\le f(x)-1\le f(x)(f(x)-1)\) on the support, \(e:=k-s\) satisfies
\[
 0\le e\le n-1,\qquad k-n+1\le s\le k.                       \tag{17}
\]
In particular, for fixed \(n\), \(s=q+O_n(1)\), so the hypotheses
\(s\to\infty\), \(\mu\to\infty\), and \(\alpha\to1\) really do hold for
Singer projections.

We next use only substitution into the established packing bound.  Write
\(s=na_0+b_0\), \(0\le b_0<n\).  It gives
\[
 L\ge1+\frac{na_0(a_0-1)+2b_0a_0}{2d}
 =1+\frac{a_0(s+b_0-n)}{2d}
 \ge\Lambda_*:=1+\frac{(s-n+1)(s-n)}{2v}.                    \tag{18}
\]
Thus \(L\ge3/2-\rho\), where
\(\rho=\max(0,3/2-\Lambda_*)\).

By (17), \(|\alpha-1|\le A\), where
\[
 A=\frac{q+2k(n-1)+(n-1)^2}{(k-n+1)^2}.
\]
For \(q\ge2n\), direct algebra gives
\[
 A\le24n/q,\qquad \beta=n/s\le2n/q,\qquad \rho\le2n/q.        \tag{19}
\]
For example, the last inequality follows by replacing \((s-n+1)(s-n)\)
with its lower bound \((q-2n+2)(q-2n+1)\) whenever \(\rho>0\).
`verify_effective.py` exhaustively checks all three inequalities over a
nontrivial exact grid; the algebra above is the uniform proof.

Now suppose \(q\ge24n/\delta\), with \(\delta=10^{-71}\).  This implies
\(q\ge2n\), and (19) makes \(A,\beta,\rho\) all at most \(\delta\).  If
\(L\le3/2+\delta\), then (18) also gives \(L\ge3/2-\delta\), so (9) holds
and Section 5 is contradictory.  Hence \(L>3/2+\delta\), proving the first
displayed result.

Finally \(s\le q+1\), and the already much smaller condition \(q\ge3/\delta+1\)
implies \((3/2+\delta)q/s\ge3/2+\delta/2\).  Multiplication by \(d/q\)
converts the bound into the stated \(\epsilon=\delta/2=5\cdot10^{-72}\)
form.

## What is not claimed

* The extremely small explicit epsilon is not optimal; no higher-block
  optimisation is performed here.
* The proof addresses the five-block argument as stated in the problem, not
  the unseen 35-page audit or its other six repairs.
* The packing bound in (18) is used as an established premise, as requested;
  it is not reproved here.
* No general characterisation of when the multiplicity relaxation has a sharp
  stationary optimiser is claimed: no tight optimiser is deduced from these
  estimates.  The contradiction only concerns it.
