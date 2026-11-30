# A sharp limitation of gap-subword rank bounds for Golomb rulers

This is a negative result.  It does **not** improve the diameter constant.  It
identifies a natural class of arguments based on the ordered gaps and proves
that the whole class leaves the coefficient of $k^{3/2}$ unchanged.

## 1. Window sums and subrulers

Write a ruler as $a_0<\cdots<a_{k-1}$, with $D=a_{k-1}-a_0$, and call
$$
 x_{r,i}=a_{i+r}-a_i\qquad(1\le r\le k-1,\ 0\le i<k-r)
$$
its *windows*.  In terms of gaps $g_i=a_i-a_{i-1}$, a window is precisely a
contiguous sum $g_{i+1}+\cdots+g_{i+r}$.  The Sidon condition is exactly that
all these window sums are distinct positive integers.  Moreover,
$x_{r,i}\ge d(r+1)$, because it is the diameter of an $(r+1)$-mark subruler.

### Tail inequality

For $1\le j\le k-1$, there are $T_j=j(j+1)/2$ windows with
$k-j\le r\le k-1$.  All are at least $d(k-j+1)$ and at most $D$.  Consequently
$$
 D\ge d(k-j+1)+\frac{j(j+1)}2-1. \tag{1}
$$

It is instructive that (1), bootstrapped from nothing but $d(1)=0$ and
$d(2)=1$, gives only the elementary counting bound.  More precisely, put
$R(1)=0$, $R(2)=1$ and
$$
 R(k)=\max_{2\le j\le k-1}\left(R(k-j+1)+\frac{j(j+1)}2-1\right).
$$
Then $R(k)=k(k-1)/2$ for every $k\ge2$.  Indeed, inductively, the candidate
at $j=k-1$ equals $k(k-1)/2$, and for $2\le j\le k-1$ a direct simplification
gives
$$
 \frac{k(k-1)}2-
 \left(\frac{(k-j+1)(k-j)}2+\frac{j(j+1)}2-1\right)
 =(j-1)k-j^2+1\ge0,
$$
because $k\ge j+1$.

## 2. The exact rank-only relaxation

Suppose known lower bounds $b_m\le d(m)$ are available for $2\le m\le k-1$.
Replacing them by their running maxima if necessary, take them to be positive
and nondecreasing.  Keep all the information in the first paragraph except geometry: seek
distinct positive integers $x_{r,i}$ for $1\le r\le k-2$ subject only to
$x_{r,i}\ge b_{r+1}$.  (The full window $r=k-1$ is omitted: its value would be
the unknown $D$ itself.)  Define
$$
 M_k(\mathbf b)=\min_x\ \max_{r,i}x_{r,i}.
$$
An actual ruler of diameter $D$ supplies an assignment with maximum at most
$D-1$, and conversely $D-1\ge M_k(\mathbf b)$.  Thus $M_k(\mathbf b)+1$ is the
strongest diameter bound available in this rank-only class.

The following evaluates it exactly.

### Lemma (greedy evaluation)

For every $k\ge3$,
$$
 M_k(\mathbf b)=\max_{2\le j\le k-1}
 \left(b_{k-j+1}+\frac{j(j+1)}2-2\right). \tag{2}
$$

**Proof.**  For a fixed $j$, the $T_j-1$ non-full windows with
$k-j\le r\le k-2$ all have values at least $b_{k-j+1}$.  Hence any assignment
has maximum at least $b_{k-j+1}+T_j-2$.  This proves the lower bound.

For equality, list the items in nondecreasing order of their releases
$b_{r+1}$ and give each item the least currently unused integer no smaller
than its release.  The exchange argument is immediate: if an earlier-release
item receives a larger value than a later-release item, interchanging values
preserves feasibility; and replacing a value by an unused smaller admissible
value preserves feasibility for all later items.  Track the last item at which the value was set directly by its release
(the initial lower bound $b_2$ counts as such a release).  If that item has
$r=k-j$, then it and all later items number $T_j-1$, and the final value is
at most $b_{k-j+1}+T_j-2$.  If no release ever determines the value, the
items are numbered consecutively from $b_2$, which is the $j=k-1$ case.
Therefore the greedy maximum is at most the right side of (2). $\square$

## 3. Sharp transmission of the $k^{3/2}$ coefficient

Assume that the supplied lower bounds satisfy, uniformly for $2\le m\le k-1$,
$$
 m^2-\gamma m^{3/2}-C_0m\le b_m\le m^2-\gamma m^{3/2}+C_1m, \tag{3}
$$
with fixed $C_0,C_1\ge0$.  Then the relaxation has the sharp asymptotic value
$$
 M_k(\mathbf b)+1=k^2-\gamma k^{3/2}+O(k). \tag{4}
$$
More explicitly, the proofs below give
$$
 -(C_0+2)k\le M_k(\mathbf b)+1-(k^2-\gamma k^{3/2})
 \le(C_1+\tfrac32)k \tag{5}
$$
(the lower bound for $k\ge3$, the upper bound for $k\ge9\gamma^2$).
In particular no improved coefficient $\gamma-\varepsilon$ can be deduced by
this relaxation.

**Proof of the lower bound in (4).** Update the input constants so that
$b_m\ge m^2-\gamma m^{3/2}-C_0m$.  Taking $j=2$ in (2) gives
$$
 M_k(\mathbf b)+1\ge b_{k-1}+2
 \ge (k-1)^2-\gamma(k-1)^{3/2}-C_0(k-1)+2,
$$
This is at least $k^2-\gamma k^{3/2}-(C_0+2)k$: expanding $(k-1)^2$ leaves
only the additional nonnegative terms $C_0+1$ and
$\gamma(k^{3/2}-(k-1)^{3/2})$.

**Proof of the upper bound in (4).** Choose $C_1$ so that
$b_m\le m^2-\gamma m^{3/2}+C_1m$, and put $u=j-1$, so $1\le u\le k-2$ and
$m=k-j+1=k-u$.  The candidate in (2), plus one, is at most
$$
 (k-u)^2-\gamma(k-u)^{3/2}+C_1k+u^2/2+3u/2
 =k^2-\gamma k^{3/2}+C_1k+\Delta,
$$
where
$$
 \Delta=-u\left(2k-\frac32(u+1)\right)
       +\gamma\left(k^{3/2}-(k-u)^{3/2}\right).
$$
Convexity of $x^{3/2}$ (a tangent lies below the graph) gives
$k^{3/2}-(k-u)^{3/2}\le\frac32u\sqrt k$.  Hence
$$
 \Delta\le -2uk+\frac32u(u+1)+\frac32\gamma u\sqrt k
 =\frac32u(u-k)+u\sqrt k\left(\frac32\gamma-\frac12\sqrt k\right)
 +\frac32u.
$$
For $\sqrt k\ge3\gamma$, both first terms are nonpositive, so
$\Delta\le\frac32u<\frac32k$.  Every candidate in (2), plus one, is therefore at most
$k^2-\gamma k^{3/2}+(C_1+\tfrac32)k$.  Since the minimum is attained by the greedy
assignment, this is a genuine upper bound on the relaxation, not merely a
failure of one choice of $j$. $\square$

## 4. Scope

The theorem covers arbitrary numerical subruler bounds, all tail choices, and
all assignments satisfying the distinctness and release constraints.  It
rules out improving the $k^{3/2}$ coefficient by those constraints alone.  A
successful gap argument must use additional positional information--for
example identities involving the actual marks or gap weights--rather than
only distinct contiguous sums and the fact that subrulers are Golomb rulers.
No claim is made about smoothing/vector-certificate methods, and no improved
diameter bound or refutation is claimed here.
