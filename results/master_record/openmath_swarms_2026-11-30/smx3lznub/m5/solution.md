# An exact WT certificate below 1.88607

## Result

Let $d(k)$ be the minimum diameter of a $k$-element Sidon set.  This directory
contains an exact strong WT-triple which proves

$$\boxed{\qquad d(k)\ge k^2-\gamma k^{3/2}\quad\text{for every integer }k\ge483,
\qquad \gamma=\frac{94303}{50000}=1.88606.\qquad}$$

In particular $\gamma<1.88607$.  More precisely, with the two exact rational
numbers $\alpha,\beta$ below, the same argument gives
$d(k)\ge k^2-2\sqrt{\alpha\beta}\,k^{3/2}$ for $k\ge483$, and

$$1.886054227527859492\le 2\sqrt{\alpha\beta}
 <1.886054227527859493.$$

This is a new finite-resolution WT witness, not merely a restatement of the
published rounded constant.  The published exact witness has
$2\sqrt{\alpha\beta}=1.886067719637\ldots$; the witness here has a smaller
exact value.

The supporting files are:

* `certificate.json`: every entry of the six-atom rational witness;
* `verify_certificate.py`: an independent checker using only exact
  `fractions.Fraction` arithmetic;
* `verification_output.txt`: the checker's output.

Run `python3 verify_certificate.py` in this directory.  It recomputes all
norms and convolutions from the witness rather than trusting any computed
value stored in the JSON file.

## WT-triples and the discrete certificate

We use the WT ("window and table") framework of Carter, O'Bryant, and Tao,
*On the diameter and distribution of Sidon sets*, arXiv:2610.36207, Definitions
2.3 and Theorem 2.6.  For completeness, the required diameter inequality is
derived below from the definition.

For positive $\upsilon,\alpha,\beta$, a strong WT-triple has a $\sigma\ge2\upsilon$
and jointly random bounded compactly supported functions $w,t$ such that:

1. $w$ is supported in $[0,\upsilon]$, $t$ in $[-\upsilon,\sigma]$, and both are
   nonnegative;
2. $t=1$ on $(0,\sigma-\upsilon)$ and $\int w=1$ for every atom;
3. $\mathbb E\|t\|_2^2\le\sigma+\alpha$ and
   $\mathbb E\|w\|_2^2\le\beta$;
4. $\mathbb E[w*t](x)\ge1$ throughout $(0,\sigma)$.

(Nonnegativity of $w$ also gives the autocorrelation condition in the general,
not necessarily strong, definition.)  Scaling $(w(x),t(x))$ to
$(\tau w(\tau x),t(\tau x))$ shows that
$(\upsilon/\tau,\alpha/\tau,\beta\tau)$ is again a WT-triple.  The flat
middle of a table can also be stretched, without changing the excess energy
$\alpha$; this is Lemma 2.5 of the cited paper.

The witness in `certificate.json` has

$$\upsilon=10,\qquad \sigma=20,\qquad \delta=\frac1{20},\qquad N=200,
\qquad K=6.$$

For atom $i$, with probability $p_i$, put

$$w_i(x)=\sum_{m=0}^{199}G_{i,m}\mathbf 1_{[m\delta,(m+1)\delta)}(x)$$

and

$$t_i(x)=\sum_{\ell=0}^{599}H_{i,599-\ell}
 \mathbf 1_{[\ell\delta,(\ell+1)\delta)}(x+10).$$

Thus $w_i$ is supported in $[0,10]$ and $t_i$ in $[-10,20]$.  The checker
verifies in exact arithmetic that every $G_{i,m},H_{i,q},p_i$ is nonnegative,
that $\sum p_i=1$, that $\delta\sum_mG_{i,m}=1$ for every atom, and that
$H_{i,q}=1$ for $200\le q\le399$.  The last condition is exactly $t_i=1$ on
$(0,10)$.

At the knots, direct convolution of these step functions gives

$$Q_j:=\mathbb E[w*t((400-j)\delta)]
 =\delta\sum_{i=0}^5p_i\sum_{m=0}^{199}G_{i,m}H_{i,j+m},
 \qquad0\le j\le400.$$

The convolution is piecewise linear with these knots, so checking
$Q_j\ge1$ for all $401$ integers $j$ proves the continuous convolution
condition.  The checker performs precisely these rational sums; their minimum
is $1$.

It next recomputes

$$\beta=\delta\sum_i p_i\sum_mG_{i,m}^2,
 \qquad
 \alpha=\delta\sum_i p_i\sum_qH_{i,q}^2-20,$$

obtaining

$$\alpha=
\frac{26969822810472006735169250754947574896256189861}
{28544953854119197621165719388989902727654932480},$$

$$\beta=
\frac{3358450639734151630055878867090286022641095749}
{3568119231764899702645714923623737840956866560}.$$

Consequently this is a strong WT-triple $(10,\alpha,\beta)$.

## Diameter inequality from a WT-triple

For convenience, here is the short COT reduction for a Sidon set $A$ of size
$k$ and diameter $D$.  Put $c=\sqrt{\alpha\beta}$.  Scaling by
$\tau=\sqrt{\alpha/\beta}$ changes the auxiliary triple to one with excess
energies $\alpha'=\beta'=c$ and window length
$\upsilon'=\upsilon\sqrt{\beta/\alpha}$.  Suppose

$$k\ge4\left(1+\upsilon\sqrt{\beta/\alpha}\right)^2. \tag{1}$$

The classical Erdős--Turán bound $D\ge k^2-2k^{3/2}$ and (1) ensure
$\sigma':=(D+1)k^{-3/2}\ge2\upsilon'$.  Stretch the table to length
$\sigma'$ and define the fattened, scaled indicator

$$f(x)=k^{3/2}\sum_{a\in A}
 \mathbf1_{[a/k^{3/2},(a+1)/k^{3/2})}(x).$$

Then $\int f=k$ and the Sidon condition gives

$$f*\widetilde f(x)\le k^{3/2}+(k-1)k^{3/2}\Lambda(xk^{3/2}),
 \qquad\Lambda(x)=\max(0,1-|x|).$$

Using adjointness, nonnegativity of $\mathbb E[w*\widetilde w]$, its
pointwise bound by $\mathbb E[w*\widetilde w](0)\le c$, and
$\int\mathbb E[w*\widetilde w]=1$, yields

$$\mathbb E\|f*\widetilde w\|_2^2\le k^{3/2}+(k-1)c.$$

Also $\mathbb E\|t\|_2^2\le(D+1)k^{-3/2}+c$, while
$\mathbb E\langle f*\widetilde w,t\rangle
 =\langle f,\mathbb E[t*w]\rangle\ge k$.
Cauchy--Schwarz, first pointwise and then over the finite random ensemble,
therefore gives

$$k^2\le\bigl(k^{3/2}+(k-1)c\bigr)
       \bigl((D+1)k^{-3/2}+c\bigr),$$

or, equivalently,

$$D+1\ge k^2\left(\frac1B-\frac{c}{\sqrt k}\right),
 \qquad B:=1+\frac{c(k-1)}{k^{3/2}}. \tag{2}$$

This is the Sidon case of COT Theorem 2.6.

## Exact square and threshold checks

All comparisons below were also checked by the program as integer
numerator/denominator comparisons.  First,

$$4\alpha\beta<\left(\frac{94303}{50000}\right)^2,
 \qquad 4\alpha\beta>\frac{81}{25}. \tag{3}$$

In decimal form, the positive difference in the first inequality is printed in
`verification_output.txt`.  Thus $9/10<c<94303/100000<1$.

For the threshold, set $r=124763/125000$.  The exact checks give

$$\beta\le\alpha r^2,
 \qquad
 4(1+10r)^2=\frac{18841131169}{39062500}<483.$$

Hence (1) holds for every integer $k\ge483$.

It remains to remove the harmless-looking $-1$ in (2), without discarding any
lower-order terms.  Direct algebra gives

$$\begin{aligned}
D+1
&\ge k^2-\gamma_0k^{3/2}+X,\qquad \gamma_0:=2c,\\
X:&=k^2\left(\frac1B-1+\frac{c}{\sqrt k}\right)
 =\frac{c\sqrt k\left(1+c(k-1)/\sqrt k\right)}{B}.
\end{aligned}$$

Since $0<c<1$ and $(k-1)/k^{3/2}\le1/\sqrt k\le1$, we have $B\le2$.
Also $1+c(k-1)/\sqrt k\ge c(k-1)/\sqrt k$.  Therefore

$$X\ge\frac{c^2(k-1)}2.$$

For $k\ge483$ and $c>9/10$, this is greater than $195$, certainly at least $1$.
Accordingly

$$D\ge k^2-2c\,k^{3/2}+X-1
 \ge k^2-2c\,k^{3/2}
 \ge k^2-\frac{94303}{50000}k^{3/2},$$

where the last step uses (3).  This proves the boxed result.

## How the witness was obtained and what remains open

The COT search program uses grid resolution $N=100$.  I refined its six-atom
witness at $N=200$ by alternating the same convex window/table steps.  I then
rounded all data to dyadic rationals and repaired the few sub-$10^{-9}$
convolution deficits by exact, nonnegative, targeted table-entry increases.
Three such cell increases sufficed.  None of these numerical search steps is
part of the proof: the rational witness and the independent exact checker are
the entire certificate.

I did **not** prove that $1.8860542\ldots$ is optimal for the WT class, nor a
sharp lower bound for all COT or Hou--Zhao certificates.  I did not improve
the range $k<483$, reach $\gamma=1.88$, or address explicit constructions or
structural properties of optimal rulers.  The result improves the published
COT cutoff $1.88607$, but it does not surpass the stronger unrefereed
Hou--Zhao certificates described in the problem statement.
