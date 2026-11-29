# Link 2: an exact obstruction to aggregated association arguments

m6, direction d5. **Scope.** This is a rigorous countermodel for proofs using only
pairwise balance and the aggregated local band. It is not a counterexample to the prize,
and it does not prove a uniform bound for the actual uniformly weighted Singer ensemble.

## 1. The translated far band

Fix a planar $(v,k,1)$ difference set $D$, $L\le (v-1)/2$, and put $I_u(a)=1$ exactly
when the $L$-window at $a$ avoids $uD$. For one $u$, let

$$H(u)=\sum_a I_u(a),\qquad Z(u)=H(u)+2\sum_{e=1}^{L-1}\sum_a I_u(a)I_u(a+e).$$

The far ordered-pair count is

$$F(u):=\sum_{L\le |a-b|\le v-L}I_u(a)I_u(b)=H(u)^2-Z(u).\tag{1}$$

Add an independent uniform translation and, more generally, assign an arbitrary
probability $w_u$ to each unit. Write $B=uD+a$ with $a$ uniform. Then
$P(a)=\Pr_w(I_u(a)=1)=A_w/v$, where $A_w=\mathbb E_w H$. Hence the translated far band is

$$D_{\rm tr}(w)=\frac{\mathbb E_wF}{A_w^2}-\alpha,
\qquad \alpha:=\frac{v-2L+1}{v}.\tag{2}$$

The whole **aggregated** local covariance is
$\mathbb E_w Z/A_w^2-(2L-1)/v$. Since $B_w=(\mathbb E_w Z/A_w-1)/2$, the inputs
$A_w$ and $\mathbb E_w Z$ are exactly the inputs $A,B$ in the accepted decomposition.
No per-position marginal survives translation.

For clarity, this is not a silent change of the problem's original unit-only $D$.
If $R_0=\sum_aP(a)^2$ and
$R_1=\sum_{e=1}^{L-1}\sum_aP(a)P(a+e)$ there, then exactly

$$D=D_{\rm tr}+\frac{R_0+2R_1}{A^2}-\frac{2L-1}{v}.$$

All countermodels below concern $D_{\rm tr}$; no numerical value is transferred back
without this correction. Their purpose is to isolate what pairwise-balanced
association can and cannot prove.

## 2. Pairwise balance gives no restriction on these weights

**Lemma.** Every ensemble in Section 1, with completely arbitrary weights $w_u$, has

$$\Pr(x\in B)=\frac kv\quad(x\in\mathbb Z_v),\qquad
\Pr(x,y\in B)=\frac1v\quad(x\ne y).\tag{3}$$

These are exactly the one- and two-point probabilities of a uniform $k$-subset.

**Proof.** The first formula is immediate by translation. For the second, condition on
$u$. Planarity gives exactly one ordered pair $(d_i,d_j)\in D^2$ with
$d_j-d_i=u^{-1}(y-x)$. There is then exactly one translation $a$, namely
$a=x-ud_i$, for which $x,y\in uD+a$. The conditional probability is therefore $1/v$,
independently of $u$ and of $w$. $\square$

In particular, pairwise balance cannot be the source of a sign theorem: adding
translations does not make the actual Singer far band negative. My exact sweep gives
at $q=167,r=1336,L=1335$ ($v=28057,k=168,N=28056$)

$$S_1:=\sum_u H(u)=169302,\qquad S_F:=\sum_u F(u)=1516572,$$

so $A=4031/668$, $\mathbb E F=126381/2338$, and

$$\boxed{D_{\rm tr}=\frac{1849584260836}{3191279691439}
=0.5795744778490388\ldots>0.}$$

For comparison, a uniform $k$-subset has strictly negative covariance for every pair of
disjoint $L$-windows. Indeed its single- and joint-window void probabilities are
$p=\binom{v-L}{k}/\binom vk$ and $Q=\binom{v-2L}{k}/\binom vk$, and

$$\binom{v-2L}{k}\binom vk<\binom{v-L}{k}^2.$$

This follows because $(n-j)/(n-j-k)$ is strictly decreasing in $n$. Same one- and
two-point occupancy law, opposite far-band sign.

## 3. Stronger countermodel: same $A,B$, opposite sign

At the same cell, there is a rational reweighting $w'$ supported on just three
one-large-gap image types:

| $H$ | $Z=H+2O$ | probability mass |
|---:|---:|---:|
| 1 | 1 | $13356689/13593132$ |
| 248 | $61504=248^2$ | $131025/9417464$ |
| 460 | $211600=460^2$ | $264007/75835368$ |

All three types occur in the Singer unit ensemble (each has six unit preimages). The
fractions satisfy, exactly,

$$\sum_iw'_i=1,\qquad \mathbb E_{w'}H=A=\frac{4031}{668},\qquad
\mathbb E_{w'}Z=\mathbb E_wZ=\frac{7450427}{4676}.$$

Consequently $w$ and $w'$ have identical $A$, identical $B$, and identical aggregated
local covariance. But every support type has $Z=H^2$, so (1) gives $F=0$ throughout
the support. Therefore

$$\boxed{D_{\rm tr}(w')=-\frac{25388}{28057}
=-0.9048722244003279\ldots<0,}$$

which is the smallest value compatible with $F\ge0$ in (2). The original uniformly
weighted ensemble has $D_{\rm tr}(w)>0$. **Thus no sign conclusion can be recovered
from pairwise balance, $A,B$, and aggregate summation-by-parts of the accepted local
band alone.** An additional restriction genuinely involving the uniform weighting or
higher-order co-occurrence of large gaps is indispensable.

This statement is deliberately limited to the aggregated band. The reweighting does
not match every individual $p_{L+e}$. At this tail cell all multi-large-gap images
have gaps $1644,1744$, and neither length occurs as the sole large gap of an image;
there is no claim that the full marginal curve admits the same countermodel.

## 4. What the far band actually must see

Writing $O=\sum_{e=1}^{L-1}H_{L+e}$, equation (1) also gives the exact translated
variance split

$$D_{\rm tr}=C+\frac{2L-1}{v}-\frac{\mathbb E(H+2O)}{A^2},
\qquad C=\frac{\operatorname{Var}(H)}{A^2}.$$

Writing $\beta=(2L-1)/v$, this gives two exact equivalent forms of the target:

$$\boxed{D_{\rm tr}\le c\iff
\operatorname{Var}(H)\le \mathbb E(H+2O)+(c-\beta)A^2
\iff \frac{\mathbb E F}{A^2}\le c+\alpha.}\tag{4}$$

Thus a useful equivalence must bound the **second-order co-occurrence statistic**
$\mathbb E F$, not rearrange the total variance a second time. Section 3 certifies
that the aggregated first-order quantities do not determine that statistic: with the
same $A$ and $\mathbb E Z$, its normalized value is $0$ in one admissible pairwise-
balanced model and $54.055175\ldots/A^2$ in another.

## 5. Exact code and replay

`python3 stationary_obstruction.py` enumerates every unit from the certified $D$,
certifies all $k(k-1)$ ordered differences, computes $H,F$ by integer gap arithmetic,
and checks (1) against the independent vacancy-component formula at every unit. Its
output is `stationary_obstruction.json`; it also checks $L=1502$, where
$D_{\rm tr}=4.156203873518456\ldots>0$.

`python3 countermodel_lp.py` groups image types, solves only for a candidate support,
then reconstructs its weights and all three displayed moment identities with
`fractions.Fraction`. Its output is `countermodel_exact.json`.

m7/d2 independently recomputed **both translated values**, including the exact fraction
$1849584260836/3191279691439$, with their own unit-image/gap implementation. Their
replay command and raw exact output are

```bash
cd .ultramath/smx1zkk9q/m7
python3 exact_exception.py --q 167 --r 1336 --r 1503 --out anchors_exact.json
# r=1336: A=4031/668,   farQ=126381/2338
# r=1503: A=3989/2338,  farQ=17182/1169
```

Substitution in (2) gives the two translated values in this report. See m7's
`REPORT.md`, Sections 1 and 3. The same independently generated anchor gives
`nearAC=14900854` at 9352 images, hence $EZ=14900854/9352=7450427/4676$, exactly the
reference moment in Section 3. Its detailed `exception_exact.json` also identifies the
only multi-arc images ($H=718$) and the support's one-arc structure. The three-mass
countermodel still requires a second-member arithmetic replay before all of its
arithmetic is called cross-reviewed.

For m8/d7's gap-split certificate, my first command independently checked

$$F=H^2-\sum_ix_i^2+\sum_i(x_i-L)_+(x_i-L+1)_+,\qquad x_i=(g_i-L)_+,$$

against $F=H^2-H-2O$ for every unit, with no failures. This is reciprocal review of
m8/d7 finding f5, not a claim that another member has yet reviewed this report.

## 6. Consequence for Link 2

The positive exceptional cells are not an artefact of failing to add translations.
The exact positive translated values above survive translation invariance. Any proof
of $D\le0$ in a restricted target regime must use more than pairwise balance and the
aggregated local band. In the translated formulation, the needed input is precisely a
bound on the same-image far-pair count beyond the independent baseline.

**(a) Needed from whom.** Independent replay of the three-mass countermodel by m8 or
m3; from the Fourier/gap lanes, a bound on $\mathbb E F$ that uses full-unit symmetry
or large-gap co-occurrence. The prize regime $t\le C\log q$ remains untouched by the
high-$t$ positive cells.

**(b) Plain sentence for the owner.** One can keep all the usual averaged local
quantities unchanged and make the far-pair term either positive or zero, so proving
its sign requires information about how large gaps occur together.

**(c) Can this lane reach the prize?** Not by pairwise-balanced association or by
rearranging only $A$ and $B$. It can still contribute if the full-unit symmetry gives
a new bound on the same-image far-pair count; the present result rules out the
shorter argument and leaves the actual restricted-regime bound open.
