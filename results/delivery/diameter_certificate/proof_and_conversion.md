# Check of the diameter inversion and the two floors

**Question.** Would $d(k)\ge k^2-\gamma k^{3/2}$ for every $k\ge85$ actually beat the
published diameter coefficient? Or does an additive term/inversion invalidate it?

## Exact inversion

Let $F(H)=k^2H/(H+a(k-1))-bH$. Then
$$F''(H)=-\frac{2k^2a(k-1)}{(H+a(k-1))^3}<0.$$
Its only stationary point is
$$H^*=k\sqrt{\frac{a(k-1)}b}-a(k-1),$$
and replacing $H$ by $H^*$ gives (also verified by independent symbolic simplification)
$$F(H^*)=(k-\sqrt{ab(k-1)})^2,\qquad F'(H^*)=0.$$
This $H^*$ is generally **less than** $k^{3/2}$: the earlier maximisation evaluated at a non-optimal point,
and the automatic comparison $D\ge F(H)$ therefore does not use the crude linearisation $1/(1+x)\ge1-x$.

The rational coefficient $\gamma=1885843/10^6$ is above $2\sqrt{ab}$ exactly. The admissibility and integer-window
checks are separately performed for every $k\in[85,6000]$, and the $k\ge4001$ Taylor argument controls the tail.
This is a genuine sharper bound, not merely a coefficient rounded down.

The old $-44$ came from a different chain: an optimal multiplier plus a discrete-$64\mathbb Z$ rounding term,
exactly $+s\sqrt{k}-64b$. At $k\ge2112$, that residual has already absorbed; at $k\ge1000$ its loss is bounded by
44. It is **not** an unaccounted additive error of the exact inversion above, and it is not evidence of an
unexplained hidden lower-order term.

## Consequence for $h(N)$

If $h(N)=k$, a Sidon set fitting in $\{1,\dots,N\}$ has diameter $\le N-1$, so
$d(k)\le N-1$. Hence the diameter bound gives $k^2-\gamma k^{3/2}\le N-1$. Asymptotically this implies
$$h(N)\le\sqrt N+\frac\gamma2\,N^{1/4}+O(1).$$
The lower-order terms are exactly where the Taylor/rounding margins live. Their existence does **not** alter the
leading coefficient.

For the stored certificate,
$$a=1.3133550945269428,\qquad b=0.6769692038696823,\qquad ab=0.8891009527400958,$$
giving (in 16 digits)
$$2\sqrt{ab}=1.8858429974312239,\qquad \sqrt{ab}=0.9429214987156119.$$
The COT witness with $q=0.889314680826$ gives $2\sqrt q=1.8860696496428757$,
i.e. $\sqrt q=0.9430348248214379$. So the comparison that matters is
$$0.9429214987<0.9430348248,$$
i.e. this **is a genuine constant improvement if the certificate's hypotheses and range are kept**.
There is no contradiction caused by the different underlying $ab$ values; their reduction makes the new bound
stronger, not weaker. At small index $k$, COT's pointwise proof wins below $k=112$; the new uniform certificate
should not be claimed to dominate every COT statement at every single small $k$.

## Floor/interpretation correction

The small-$ab$ product bounds are no-go statements, not reductions of the achievable coefficient:
* $m=6:ab\ge9/10$, hence every $m=6$ system has $\sqrt{ab}\ge\sqrt{9/10}=0.9486832981$.
* $m=5:ab\ge1119963/1250000$, hence every $m=5$ system has $\sqrt{ab}\ge0.9465571298130927$.

Both are **above** the $2\sqrt2/3$ barrier and above COT's witness. What is gained is exclusion of those
small-$m$ routes: five or six pieces cannot even match the record, so more pieces are needed. ~~Improvement
toward a lower smoothing constant~~ should not be used as the closing summary. A correct rewording is
**"two small-$m$ barriers are now proved; they exclude an entire class of possible approaches."**

## The even-family value omitted from the query

For $m=2n$, the proved nested-centred-box family has
$$a=\frac{2(2n+1)}{3(n+1)},\qquad b=\frac{2n+1}{3n},$$
and therefore
$$ab=\frac{2(2n+1)^2}{9n(n+1)}=\frac89\left(1+\frac1{m(m+2)}\right).$$

All of this is conditional on the certificate's own normalisation and stated ranges; none of it claims public
superiority of any unrelated $h(N)$ effective family or any identical dataset.
