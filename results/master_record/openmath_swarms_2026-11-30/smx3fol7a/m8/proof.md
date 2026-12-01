# Support second moments: a uniform bound and a sharp ceiling

All finite assertions in `support_route.py` use integer arithmetic or
`fractions.Fraction`.  The proof below does not use the external review as an
authority.

## 1. The exact support criterion

Fix $P\subset\mathbb Z/d$, put $s=|P|$, and let $u$ be a unit modulo $d$.
For $1\le r\le d$ define binary coverage of windows in $uP$ by
$$C_u(a)=\sum_{j=0}^{r-1}\mathbf1_P(u^{-1}(a+j)),\qquad a\in\mathbb Z/d.$$
Thus $F:=\sum_a C_u(a)=rs$ independently of $u$.  Put
$Q_u:=\sum_a C_u(a)^2$.

Since $0\le C_u(a)\le r$ is an integer, if there is no empty $r$-window then
$(C_u(a)-1)(r-C_u(a))\ge0$ for every $a$.  Summing gives the exact criterion
$$\boxed{\quad Q_u>(r+1)rs-rd\quad\Longrightarrow\quad
uP\text{ has an empty }r\text{-window}.\quad}\tag{E}$$
An empty $r$-window implies largest forward gap $G(uP)\ge r+1$.
This is the best conclusion obtainable from $F,Q_u$ and $0\le C\le r$:
on $1\le C\le r$ one has $C^2\le(r+1)C-r$, so masses at the two endpoints
attain the maximum $(r+1)F-rd$ in the real relaxation.

For $1\le h<d$, define the support pair counts
$$R_u(h)=\#\{(x,y)\in P^2:u(y-x)=h\}.$$
Expanding the coverage square gives, exactly,
$$Q_u=rs+2\sum_{h=1}^{r-1}(r-h)R_u(h).\tag{1}$$

## 2. Exact unit average, including composite $d$

For each proper divisor $g\mid d$, let
$$A_g=\#\{(x,y)\in P^2:x\ne y,\ (y-x,d)=g\},$$
$$T_g(r)=\sum_{\substack{1\le h<r\\(h,d)=g}}(r-h).$$
The nonzero residues $\delta$ with $(\delta,d)=g$ form one orbit under unit
multiplication.  Reduction $U(d)\to U(d/g)$ is surjective, so for two residues
$\delta,h$ in that orbit, exactly $\varphi(d)/\varphi(d/g)$ units satisfy
$u\delta=h$.  Consequently
$$\frac1{\varphi(d)}\sum_{u\in U(d)}R_u(h)
 =\frac{A_g}{\varphi(d/g)}\qquad((h,d)=g),$$
and (1) yields the exact identity
$$\boxed{\quad
\overline Q:=\frac1{\varphi(d)}\sum_u Q_u
 =rs+2\sum_{\substack{g\mid d\\g<d}}
 \frac{A_gT_g(r)}{\varphi(d/g)}.\quad}\tag{avg}$$
If $\overline Q>(r+1)rs-rd$, some unit satisfies (E).

## 3. Singer projections with $n=3$

Now suppose $q\equiv1\pmod3$, $v=q^2+q+1$, $d=v/3$, and $D$ is a Singer
$(v,q+1,1)$ difference set.  This is the preferred divisor $d^*$: $v$ is odd and
divisible by $3$.  Let $f$ be the fibre multiset and $P$ its support.

There are exactly two ordered pairs of distinct elements of $D$ whose
difference is $0\bmod d$: the nonzero multiples of $d$ in $\mathbb Z/v$ are
$d,2d$, each occurring once.  Hence
$\sum_x f_x(f_x-1)=2$.  Therefore there is one double fibre, all others have
size at most one, and
$$s=q.\tag{2}$$

For every nonzero residue difference $\delta\in\mathbb Z/d$, fibre-weighted
Singer autocorrelation is exactly $3$, since each of the three lifts of
$\delta$ to a nonzero residue modulo $v$ occurs once.  Thus the fibre-weighted
analogue of $A_g$ is $3\varphi(d/g)$.  Write
$$L_g=3\varphi(d/g)-A_g\ge0.$$
These are precisely the support pairs lost from the fibre-weighted count.
Their total is
$$L:=\sum_gL_g=3(d-1)-q(q-1)=2(q-1).\tag{3}$$

Set $R_d=\max_{\ell\mid d}\ell/\varphi(\ell)$.  We need the elementary bound
$$T_g(r)\le\frac{r(r-1)}{2g}.\tag{4}$$
Indeed, dropping the coprimality condition and writing
$r-1=gL+b$, $0\le b<g$, gives
$$T_g(r)\le\sum_{\ell=1}^L(r-g\ell)
 =\frac{gL(L-1)}2+(b+1)L=:T_0.$$
Multiplying the desired comparison by $2g$ gives the exact identity
$$r(r-1)-2gT_0=gL(g-1)+b(b+1)\ge0,$$
which proves (4).

Using (avg), (4), and $\sum_gT_g(r)=r(r-1)/2$, we obtain
$$\begin{aligned}
\overline Q
&=qr+3r(r-1)-2\sum_gL_g\frac{T_g(r)}{\varphi(d/g)}\\
&\ge qr+3r(r-1)-\frac{r(r-1)L R_d}{d}\\
&=qr+3r(r-1)-\frac{2(q-1)R_d}{d}r(r-1).
\end{aligned}\tag{5}$$

Write $q=3m+1$ and choose $r=m+1$.  Direct division gives
$$d=3m^2+3m+1,\qquad qr-d=m.$$
Combining (5) with (E), a sufficient condition for some unit to have an empty
$r$-window is
$$3m-\frac{2m(q-1)R_d}{d}>m,$$
or simply
$$\boxed{\quad d>(q-1)R_d.\quad}\tag{6}$$
Whenever (6) holds, $G(uP)\ge r+1=m+2$ for some unit.

### The condition holds for every prime power $q\equiv1\pmod3$

`support_route.py` factors $q$ and $d$ and checks (6) with exact rational
arithmetic for all $15$ prime powers $4\le q<97$, $q\equiv1\pmod3$.

For $q\ge97$, use the standard elementary estimate
$$\frac\ell{\varphi(\ell)}\le e\log_2\ell\qquad(\ell\ge2).\tag{7}$$
For a self-contained proof, if $\ell$ has distinct prime divisors
$p_1<\cdots<p_\omega$, then $p_i\ge i+1$, so
$$\log(\ell/\varphi(\ell))
 \le\sum_i\frac1{p_i-1}\le H_\omega\le1+\log\omega,$$
while $\omega\le\log_2\ell$.  Hence $R_d\le e\log_2d$.
It now suffices to prove
$$h(q):=\frac{d}{q-1}-e\log_2d>0.$$
At $q=97$, $d=3169<2^{12}$ and
$3169\cdot25>96\cdot12\cdot68>96\cdot12e$, so $h(97)>0$.  Moreover, for
real $q\ge97$,
$$h'(q)=\frac13-\frac1{(q-1)^2}
 -\frac e{\log2}\frac{2q+1}{q^2+q+1}>0,$$
because $e/\log2<4$, $(2q+1)/(q^2+q+1)\le3/q\le3/97$, and
$1/3-1/96^2-12/97>0$.  This proves (6) for all $q\ge97$.

Therefore, for every prime power $q=3m+1$,
$$\boxed{\quad M(q)\ge M_{d^*}\ge m+2=\frac{q+5}{3}.\quad}\tag{8}$$

## 4. A sharper pointwise root: additive $\sqrt m$ range

The binary bound $C\le r$ can be strengthened using the same Singer pair
capacity.  If a window contains $C$ points, each of its $\binom C2$ unordered
pairs has a positive internal difference in $\{1,\dots,r-1\}$, and at most
three ordered Singer pairs share any given difference.  Thus
$$C(C-1)\le6(r-1).$$
Consequently every coverage is at most
$$B(r):=\min\left\{r,\max\{b\in\mathbb Z_{\ge1}:b(b-1)\le6(r-1)\}\right\}.$$
If there is no empty window, then $(C_u(a)-1)(B(r)-C_u(a))\ge0$.  Thus (E)
improves to
$$Q_u>(B(r)+1)qr-B(r)d.\tag{C}$$

Put
$$\kappa=3-\frac{2(q-1)R_d}{d}.$$
By (5), $\overline Q\ge qr+\kappa r(r-1)$.  It follows that the exact,
individually checkable sufficient condition
$$\boxed{\quad \kappa r(r-1)>B(r)(qr-d)\quad}\tag{D}$$
implies an empty $r$-window for some unit.  Write $r=m+t$ with $t\ge1$; then
$$qr-d=q(t-1)+m.$$
Also $\kappa\to3$, by (7) and $d\asymp q^2$, while
$B(r)\sim\sqrt{6r}$ when $r\to\infty$.

Fix any $0<c<1/\sqrt6$ and take $t=\lfloor c\sqrt m\rfloor$.  The ratio of the
two sides of (D) has limit
$$\lim_{m\to\infty}
 \frac{\kappa r(r-1)}{B(r)(qr-d)}
 =\frac1{c\sqrt6}>1.$$
Therefore (D) holds for all sufficiently large $m$, and
$$M(q)\ge m+1+\lfloor c\sqrt m\rfloor.$$
Equivalently, along prime powers $q\equiv1\pmod3$,
$$\boxed{\quad M(q)\ge \frac q3+
 (1-o(1))\sqrt{\frac q{18}}.\quad}\tag{F}$$
The integer statement immediately above is the precise, rounded version.
The checker also searches every $1\le t\le m$ in (D): the largest certified
$t$ is $2$ at $q=25$, $3$ at $q=97$, and $5$ at $q=343$.

The scale $\sqrt m$ is also the ceiling of this **capacity-only** quadratic.
Indeed $Q_u\le qr+3r(r-1)$ by (9) below.  If $t/\sqrt m\to c>1/\sqrt6$, then
$$3r(r-1)-B(r)(qr-d)\sim3(1-c\sqrt6)m^2<0,$$
so even the absolute upper bound on $Q_u$ is below the threshold in (C).
A smaller actual maximum coverage than $B(r)$ would be extra input and is not
ruled out.

## 5. Ceiling for the basic binary quadratic when $q\ge7$

The same Singer pair capacity gives $R_u(h)\le3$ for **every** unit and every
$h\ne0$.  Thus (1) gives the absolute bound
$$Q_u\le qr+3r(r-1).\tag{9}$$
Try to certify one window longer, namely $r=m+2$.  Here
$$qr-d=(3m+1)(m+2)-(3m^2+3m+1)=4m+1,$$
so the right side of (9) minus the threshold in (E) is
$$r\bigl(3(r-1)-(qr-d)\bigr)
 =r\bigl(3(m+1)-(4m+1)\bigr)=r(2-m).$$
For $m\ge2$ this is nonpositive.  Hence **no unit-specific or averaged support
second-moment argument based on (E) can certify an empty $(m+2)$-window**.
In particular it cannot prove $G\ge m+3$.  At $q=7$ ($m=2$), the absolute
upper bound and threshold are both $64$; the actual maximum over units is $58$.

Thus (8) is sharp, for $q\ge7$, within the **basic binary quadratic** (E).
Its certified window is asymptotically only $d/s+1/3+o(1)$, and its absolute
information ceiling is $d/s+1+o(1)$.  Section 4 improves the additive term
by using a nontrivial pointwise root, but still gives no fixed multiplicative
improvement toward $3/2$.

## 6. Exact $q=7$ replay

The file verifies that
$$D=\{8,15,19,38,48,50,51,56\}\subset\mathbb Z/57$$
is a Singer difference set and that its support modulo $19$ is exactly
$$P=\{0,8,10,12,13,15,18\}.$$
For length-two support coverage, the first/second moments are
$$(F,Q_1)=(14,18),\qquad(F,Q_4)=(14,20),$$
so support second moments are genuinely unit-dependent.  For $r=3$,
$F=21$, $Q_1=35$, $Q_4=37$, the unit average is $35$, and every unit has
$Q_u>27$, the threshold in (E).  Every unit also has a directly checked empty
$3$-window.

For the fibre multiset instead, every unit has $(F,Q)=(24,48)$ and
$C\le4$, and
$$\sum_a(C(a)-1)(4-C(a))=-48+5\cdot24-4\cdot19=-4.$$
The file checks the multiset moment and empty-window claims directly for all
18 units.  (In this particular example the stronger bound $C\le3$ also holds
for all units.)

## What is not claimed

This does not audit the continuum/stationarity argument, does not determine an
$\varepsilon$ beyond $3/2$, and does not improve the already established
asymptotic $3/2$ lower bound: $(q+5)/3\sim q/3$, whereas the established scale
is asymptotic to $q/2$ for $n=3$.  The optimality statements are limited to
(E), or to (C) with the capacity root $B(r)$; a smaller geometric maximum
coverage, third moments, or additional structure could go further.  No uniform
statement for fixed $n>3$ is claimed.

## Replay

```sh
python3 support_route.py
```

Expected final line: `ALL EXACT CHECKS PASSED`.
