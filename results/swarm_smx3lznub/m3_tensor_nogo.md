# A sharp tensor no-go theorem for weighted translate packing

## Scope and result

This concerns only the following proof class. Start with a Sidon set
$A\subset[0,D]$ of size $k$, form $B=A^d$, choose nonnegative weights on an
integer box of side lengths $m_1,\ldots,m_d$, bound the second moment of the
weighted sum of translates of $B$ by coordinatewise use of $r_A(v)\le1$
$(v\ne0)$, and apply Cauchy--Schwarz on a containing rectangular box.
Sorting the marks first lets us assume $A\subset[0,D]$ without loss.

For $m\ge1$, put
\[
  \phi(k,m)=\frac{k^2m}{k+m-1}-m,
  \qquad B(k)=\max_{m\in\mathbb Z_{>0}}\phi(k,m).
\]
The maximum exists: $\phi(k,m)\to-\infty$ as $m\to\infty$.

**Theorem.** The analytic lower-bound envelope obtainable in this class is
exactly $B(k)$; after using integrality of a diameter, this is exactly
$\lceil B(k)\rceil$. It is attained by the one-dimensional unweighted grid.
No choice of dimension, shift subset, rectangular box, or nonnegative weights
gives a stronger bound, apart from explicitly invoking that final ceiling.
Moreover
\[
 \lim_{k\to\infty}\frac{k^2-B(k)}{k^{3/2}}=2.
\]
In particular, this proof class cannot certify $\gamma=1.88607$, or any fixed
$\gamma<2$, for all large $k$.

This does **not** assert that other smoothing, signed-certificate, or
higher-moment methods have the same limitation.

## The one-dimensional calculation

For $0\le t<m$ and $A$ as above, put
$f(x)=\#\{t\in[0,m-1]:x-t\in A\}$. Then
\[
 \sum_x f(x)=km,
\]
and $f$ is supported in an interval of $D+m$ integers. Also
\[
 \sum_x f(x)^2
 =km+2\sum_{\delta=1}^{m-1}(m-\delta)r_A(\delta)
 \le km+2\sum_{\delta=1}^{m-1}(m-\delta)
 =m(k+m-1),                 \tag{1}
\]
where $r_A(\delta)\le1$ is Sidon injectivity. Cauchy--Schwarz gives
$(km)^2\le(D+m)m(k+m-1)$, hence
\[
 D\ge\phi(k,m).                         \tag{2}
\]
Maximizing over integer $m$ gives the lower bound $D\ge B(k)$.

## Exact tensor calculation for product grids

This shorter calculation already explains why a naive Cartesian gain is
impossible. For product weights $w(t)=\prod_j w_j(t_j)$ on a product grid,
the translate-counting function factorizes:
\[
 F(x_1,\ldots,x_d)=\prod_j f_j(x_j).
\]
Consequently its total mass, squared $L^2$ norm, and containing-box volume
all factorize. The $d$-dimensional Cauchy--Schwarz inequality is the product
of the one-dimensional inequalities. In particular, equal side lengths give
exactly the $d$-th power of (2), not a new inequality.

Notice that $A^d$ itself is not Sidon when $d\ge2$: horizontal and vertical
differences repeat. The proof does not make that false assumption.

## General nonnegative weights and arbitrary shift subsets

Let $T\subset\prod_{j=1}^d\{0,\ldots,m_j-1\}$ be arbitrary and let
$(w_t)_{t\in T}$ be arbitrary nonnegative weights (zero weights are allowed).
Write $W=\sum_tw_t$, $n=k^d$, and
\[
 F(x)=\sum_{t\in T}w_t\mathbf1_B(x-t),\qquad V=\prod_{j=1}^d(D+m_j).
\]
Then
\[
 \sum_xF(x)=nW,\qquad |\operatorname{supp}F|\le V. \tag{3}
\]

For $v\in\mathbb Z$, let
$r_A(v)=\#\{(a,b)\in A^2:a-b=v\}$. Thus $r_A(0)=k$ and
$0\le r_A(v)\le1$ for $v\ne0$. Expanding the second moment gives
\[
 \sum_xF(x)^2
 =\sum_{t,t'\in T}w_tw_{t'}\prod_{j=1}^d r_A(t_j-t'_j)
 \le \overline Q:=\sum_{t,t'\in T}w_tw_{t'}\,k^{z(t,t')}, \tag{4}
\]
where $z(t,t')$ is the number of coordinates in which $t=t'$.

### A sharp lower bound for the worst-case second moment

Extend $w$ by zero to the whole box. For each coordinate $j$, its
one-coordinate intersection kernel has entries $k$ on the diagonal and $1$ off
the diagonal, so it is
\[
 K_j=(k-1)I_{m_j}+J_{m_j},
\]
where every entry of $J$ is $1$. Therefore
$\overline Q=w^{\mathsf T}(\bigotimes_jK_j)w$.

Expanding the tensor product over subsets $S\subset[d]$ gives
\[
 \overline Q=\sum_{S\subset[d]}(k-1)^{|S|}E_S, \tag{5}
\]
where $E_S$ is the sum of $w_tw_{t'}$ over pairs agreeing in every coordinate
in $S$. For fixed $S$, group the weights according to their coordinates in
$S$. If the group masses are $U_g$, then
\[
 \sum_gU_g=W,\qquad E_S=\sum_gU_g^2\ge\frac{W^2}{m_S},
 \qquad m_S:=\prod_{j\in S}m_j,                 \tag{6}
\]
because there are at most $m_S$ groups. Inserting (6) into (5) yields
\[
 \overline Q\ge W^2\prod_{j=1}^d\left(1+\frac{k-1}{m_j}\right). \tag{7}
\]
For a full one-dimensional grid with uniform weights, equality holds in (7).
More generally, equality holds for independent uniform weights on a product
box.

### Why no stronger diameter certificate is possible

Cauchy--Schwarz and (3)--(4) give
\[
 n^2W^2\le V\sum_xF(x)^2\le V\overline Q. \tag{8}
\]
A certificate in this class proves a lower bound by making the two ends of
(8) contradict each other for a hypothetical smaller $D$.

Take $D=B(k)$ and fix $d,m_1,\ldots,m_d,w$ arbitrarily. By the definition of
$B(k)$, for every integer $m_j\ge1$,
\[
 B(k)+m_j\ge \frac{k^2m_j}{k+m_j-1},
\]
which rearranges to
\[
 (B(k)+m_j)\left(1+\frac{k-1}{m_j}\right)\ge k^2.
\]
Multiplying over $j=1,\ldots,d$, using (7), and recalling $n=k^d$ gives
\[
 V\overline Q
 \ge W^2\prod_j(D+m_j)\prod_j\left(1+\frac{k-1}{m_j}\right)
 \ge W^2k^{2d}=n^2W^2.
\]
So the two ends of (8) do not contradict one another, for **any** allowed
parameters. The same applies at every $D\ge B(k)$ because $V$ is increasing
in $D$. Thus no analytic lower bound above $B(k)$ can be certified. If
$D$ is required to be an integer, then $D\ge\lceil B(k)\rceil$ follows; the
same no-contradiction argument at $D=\lceil B(k)\rceil$ rules out any further
gain. The one-dimensional calculation attains both statements.

All the inequalities used in this no-go argument are exact; no numerical
optimization or large-$k$ extrapolation is involved.

## Exact optimization and the limiting constant

Over real $m>0$, write $q=k-1$. Then
\[
 k^2-\phi(k,m)=m+\frac{k^2q}{m+q}.
\]
By AM--GM (or differentiation),
\[
 m+\frac{k^2q}{m+q}\ge2k\sqrt q-q,
\]
with equality at
\[
 m_*=k\sqrt{k-1}-(k-1).
\]
Thus the real relaxation of the best lower bound is
\[
 \max_{m>0}\phi(k,m)=k^2+k-1-2k\sqrt{k-1}. \tag{9}
\]
Integer rounding changes this by an amount tending to zero. One direct way
to see the required asymptotic is to use $m=\lfloor k\sqrt k\rfloor$ for an
upper estimate and (9) for a lower estimate. Both give
$k^2-B(k)=2k^{3/2}+O(k)$. Consequently
\[
 \frac{k^2-B(k)}{k^{3/2}}\longrightarrow2. \tag{10}
\]
Hence $2$ is the exact limiting diameter constant of this entire weighted
Cartesian second-moment class.

## What this does not settle

It gives no improvement over $1.88607$. It also does not bound methods that
use extra information beyond $r_A(v)\le1$, such as the finite support of
$r_A$, interval correlations, signed test functions, higher moments, or the
Carter--O'Bryant--Tao and Hou--Zhao certificate families. Those require
separate analyses.
