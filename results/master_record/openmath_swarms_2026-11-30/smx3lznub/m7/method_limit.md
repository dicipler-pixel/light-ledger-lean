# An exact barrier for weighted short-order sum certificates

Let $A=\{a_1<\cdots<a_k\}$ be a Sidon set of diameter $D=a_k-a_1$.
For an index order $1\le r<k$, put
$$S_r=\sum_{i=1}^{k-r}(a_{i+r}-a_i).$$
Telescoping gives $S_r=\sum_{i=1}^r a_{k-r+i}-\sum_{i=1}^r a_i\le rD$.

## The general first-moment certificate

Choose weights $c_r\ge0$, not all zero, and let $R=\{r:c_r>0\}$.  Write
$n_r=k-r$, $m=\sum_{r\in R}n_r$, and $W=\sum_{r\in R}c_r r$.  The selected
$m$ positive differences are pairwise distinct.  Let $L(c)$ be the minimum
of $\sum c_rS_r$ over assignments of $m$ distinct positive integers to the
selected pairs.  Thus
\begin{equation}\label{cert}
D\ge B(c):=\frac{L(c)}{W}.
\end{equation}
The minimum $L(c)$ is explicit: sort the pair slots in decreasing order of
their weight $c_r$ and assign $1,2,\ldots,m$ in that order.

This class includes arbitrary subsets of orders, arbitrary positive weights,
and arbitrary scale changes of the weights.  It does **not** include quadratic
smoothing inequalities, distribution information, or set-system defects.

## Reduction to unweighted initial segments

For a nonempty set $R$ with $m_R=\sum_{r\in R}(k-r)>0$, define
$$s=|R|,\qquad q=\sum_{r\in R}r,\qquad m_R=ks-q,$$
$$B_R=\frac{m_R(m_R+1)}{2q}.$$
This is (1) with uniform weights on $R$.

**Lemma 1.** Every weighted certificate satisfies $B(c)\le B_{R'}$ for some
nonempty $R'\subseteq R$.

*Proof.* Sort the distinct positive weights in decreasing order.  Between
consecutive levels, the coefficient vector is constant on a prefix $R'$ in
this sorted order.  Write $c$ as a nonnegative combination of the indicator
vectors of these prefixes.  In the rearrangement computation of $L(c)$, the
pairs belonging to a prefix receive its first $m_{R'}$ integers; consequently
$L(c)=\sum_j\lambda_jm_{R_j'}(m_{R_j'}+1)/2$ and
$W(c)=\sum_j\lambda_jq_{R_j'}$ with $\lambda_j\ge0$.  The mediant inequality
proves the claim. $\square$

**Lemma 2.** For fixed $s=|R|$, $B_R$ is largest when
$R=\{1,\ldots,s\}$.

*Proof.* With $s$ fixed, $q$ varies but
$$B_R=\frac{ks(ks+1)}{2q}-ks+\frac{q-1}{2}.$$
If $q<ks$, then $q(q+1)<ks(ks+1)$, so this expression strictly decreases
when $q$ increases by one.  The minimum possible $q$ for $s$ distinct orders
is $1+\cdots+s=s(s+1)/2$. $\square$

## The exact optimum and its asymptotic ceiling

Lemmas 1 and 2 determine the strongest certificate in the whole weighted
class exactly: it is $\max_sB_s$ over integers $1\le s<k$ for which
$ks-q_0>0$, where $B_s$ is the initial-segment value below.  In particular,
arbitrary weights cannot improve on one of the $k-1$ unweighted candidates.

For the initial segment, set $q_0=s(s+1)/2$ and
$$B_s=\frac{(ks-q_0)(ks-q_0+1)}{s(s+1)}.$$
Writing $K_0=k-(s+1)/2$, direct expansion gives both
$$B_s=K_0^2-\frac{K_0^2-K_0}{s+1}\le K_0^2$$
and
$$B_s=k^2-ks-\frac{k^2}{s+1}+\frac{k}{s+1}
 +\frac{s(s+1)}4-\frac12.$$

For $k\ge16$ and $s\le4\sqrt k$, the last three terms are at most $5k$, and
$$ks+\frac{k^2}{s+1}=k(s+1)+\frac{k^2}{s+1}-k\ge2k^{3/2}-k.$$
Hence $B_s\le k^2-2k^{3/2}+6k$.  If $s>4\sqrt k$, then
$$B_s\le\left(k-\frac{s+1}{2}\right)^2
 \le( k-2\sqrt k)^2\le k^2-2k^{3/2}+6k$$
(the first displayed right-hand side is decreasing in $s$ on $s<2k-1$).
Therefore **every** certificate in this class obeys
$$\boxed{B(c)\le k^2-2k^{3/2}+6k\qquad(k\ge16).}$$

Conversely, $R=\{1,\ldots,s\}$ with $s/\sqrt k\to1$ gives
$B_s=k^2-2k^{3/2}+O(k)$.  Thus the asymptotic diameter coefficient attainable
by this entire weighted first-moment method is exactly $\gamma=2$: no choice
of orders or weights proves $\gamma<2$, and the classical unweighted choice
already attains the method's optimum.

## Additional telescoping slack (not a constant improvement)

The telescoping inequality can be made exact.  If
$g_i=a_{i+1}-a_i$, then $S_0=S_k=0$ and
$$S_{r+1}-2S_r+S_{r-1}=-(g_r+g_{k-r}).$$
Consequently, for $1\le\ell<k$,
$$S_r=rD-\sum_{i=1}^{r-1}(r-i)(g_i+g_{k-i}),$$
and with $q_\ell=\ell(\ell+1)/2$,
$$q_\ell D=\sum_{r=1}^\ell S_r+
 \sum_{i=1}^{\ell-1}\frac{(\ell-i)(\ell-i+1)}2(g_i+g_{k-i}).$$
Thus dropping the second sum is the precise first upper-bound loss.  The
adjacent gaps on its right are themselves among the selected distinct
differences, so one can retain their coefficients and apply the integer
rearrangement bound.  For $2\ell<k$, put $c_u=u(u+1)/2$, and give the two gaps
$g_{\ell-u}$ and $g_{k-\ell+u}$ the coefficient $1+c_u$ in the sum of selected
differences; every other selected difference has coefficient $1$.  On the left
of the identity, the $2(\ell-1)$ coefficients $1+c_u$ exceed all the others.
Consequently, if $m=\ell k-q_\ell$, rearrangement gives the exact certified
bound
$$D\ge \frac{m(m+1)/2+E_\ell}{q_\ell},\qquad
 E_\ell:=\sum_{u=1}^{\ell-1}c_u\bigl(4(\ell-u)-1\bigr).$$
Indeed, the two coefficients involving $c_u$ receive consecutive ranks
$2(\ell-u)-1$ and $2(\ell-u)$ when the special coefficients are sorted in
decreasing order.  In closed form,
$E_\ell=\ell(\ell-1)(\ell+1)^2/6$.  Since
$E_\ell=\Theta(\ell^4)$ and $q_\ell=\Theta(\ell^2)$, this strict
finite-$k$ refinement improves the classical diameter certificate by
$\Theta(k)$ when $\ell\asymp\sqrt k$;
it cannot alter the coefficient of $k^{3/2}$.
