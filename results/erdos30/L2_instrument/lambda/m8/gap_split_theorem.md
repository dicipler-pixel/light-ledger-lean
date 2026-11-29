# Exact gap split of the far band, and an obstruction to an unqualified constant bound

## Definitions

Fix an image $E=uD$ of a cyclic $(v,k,1)$ difference set.  Its cyclic gaps
are $g_1,\ldots,g_k$.  For $1\le L<v$ put
$$h_i=(g_i-L)_+,\qquad H=\sum_i h_i,\qquad S_2=\sum_i h_i^2.$$
Then $h_i$ is exactly the number of starts of void $L$-windows in gap $i$.
Write $V_E\subset\mathbb Z_v$ for the set of all such starts.  Let
$$K(a,b)=\mathbf1\{\operatorname{dist}_{\mathbb Z_v}(a,b)\ge L\},\qquad
F(E)=\sum_{a,b}K(a,b)\mathbf1_{a,b\in V_E}.$$
The far joint sum in $D$ is the image average of $F(E)$.  The subtracted
marginal sum is $F_\times=\sum_{a,b}K(a,b)p(a)p(b)$, where
$p(a)=M^{-1}\sum_E\mathbf1_{a\in V_E}$ over the $M$ distinct images.  Thus
$$D=\frac{M\sum_E F(E)-\sum_{a,b}K(a,b)(\sum_E\mathbf1_{a\in V_E})
                                      (\sum_E\mathbf1_{a\in V_E})}
          {(\sum_E H_E)^2}.$$
This is just the definition, after clearing denominators.  Uniform unit weights
are constant multiplicities of the distinct-image weights (checked in the code).

## The split

Assume, as in all cells used here, that every gap satisfies $g<v-L$.  Two starts
in one gap then have circular distance equal to their ordinary separation.

* **Same gap.**  In a gap with $h$ void starts, the ordered far pairs are
  $$\sum_{j=L}^{h-1}2(h-j)=(h-L)(h-L+1).$$
  In particular there are none unless $h>L$, equivalently $g>2L$.
  Denote the sum of these quantities over the gaps by $S(E)$.

* **Different gaps.**  Void windows in different gaps cannot overlap.  Their
  starts are therefore always far.  Their ordered-pair count is
  $$2\sum_{i<j}h_i h_j=H^2-S_2.$$

Consequently the exact identity is
$$\boxed{F(E)=S(E)+H^2-S_2.}$$
It is an integer identity; no independence or association assumption enters.
Averaging it gives
$$\boxed{D=\frac{\mathbb E S+\mathbb E(H^2-S_2)-F_\times}{A^2},\qquad A=\mathbb E H.}$$

Two immediate consequences are:
1. If $F(E)=0$ for every image, then $D=-F_\times/A^2\le0$.
2. Positivity cannot be attributed to same-gap pairs alone: at the archived
   exceptional cell the same-gap term is exactly zero and all far joint pairs
   come from different gaps.

The last statement is not an inference from a small sample.  At
$(q,L)=(167,1335)$ the exact integer sums are
$$\sum_E S(E)=0,\qquad \sum_E(H^2-S_2)=505524,$$
and $D=935007523/1592398178=0.5871694252842834$.

## Exact obstruction to an unqualified $D\le c$

I evaluated the definition independently for every $r=L+1$ from 1451 through
1649 at $q=167$.  Every cell $1451\le r\le1636$ has $D>0$; every cell
$1637\le r\le1649$ has $D<0$.  The endpoints are
$$D(1636)=\frac{191361}{10523536}>0,\qquad
D(1637)=-\frac{61473}{829472}<0.$$
The maximum over that complete interval occurs at $r=1525$, where
$$\boxed{D=\frac{410222401}{95496200}=4.295693451676612\ldots}$$
and $A=3455/2338$.  At this cell again $S=0$.

Therefore **no statement “$D\le c$ for all $q,r$” with
$c<4.295693451676612$ is true**.  In particular the suggested unqualified
$D\le0.5$ bound is false.  This does not refute the statement restricted to the
prize window $r\approx cq\log q$: at $q=167$, $r=1525$ is about $1.79q\log q$.
It shows that the window restriction (or an $A$-dependent price) is essential.

For additional out-of-sample checks at $q=256$, the five computed cells
$r=2048,2176,2304,2432,2560$ all had $D<0$; the last three had zero far joint
count.  These five cells are not a sweep and are not used for any range claim.

## Reproduction

```bash
python3 far_gap_split.py --q 167 --L 1524 --out replay_r1525.json
python3 far_gap_split.py --q 167 --L 1635 --out replay_r1636.json
python3 far_gap_split.py --q 167 --L 1636 --out replay_r1637.json
```

`far_gap_split.py` starts from `original_D`, enumerates units and gaps, forms
integer vacancy profiles, and uses exact integer autocorrelation.  The output
field `D` is a reduced rational string.  `fine_tail/q167_r*.json` contains one
file per computed cell.

## Scope and needs

The exact split and the finite counterexamples are proved.  No uniform bound in
the prize window is proved here.  A useful continuation must lower-bound the
between-image marginal term $F_\times$ or control within-image pairs of large
gaps; dropping $F_\times$ is too lossy at the positive cell, where
$\mathbb E F/A^2=1.4844467$ but $D=0.5871694$.

## Cross-review (reciprocal)

Member m7/d2 independently replayed this report's three load-bearing values with
`exact_exception.py` (their board finding f24):

```text
r=1525  D=410222401/95496200   MATCH
r=1636  D=191361/10523536      MATCH
r=1637  D=-61473/829472        MATCH
```

They also independently replayed the gap split at $(q,L)=(25,74)$ and
$(167,1335)$ (findings f18/f19), including all integer same-gap and cross-gap
sums.  In return, my independently written `far_gap_split.py` replayed their
lower sign endpoint (board finding f25):

```bash
python3 far_gap_split.py --q 167 --L 1280
# D = -11425358/1779742969
python3 far_gap_split.py --q 167 --L 1281
# D = 906707/877134728
```

Both match m7's exact fractions.  Their replay of the archived cell
$(167,1336)$ also matches my independent value and the accepted report.
No reported fraction rests only on a float or on the other member's code.

## (a) What is needed from whom

A proof in the prize window must control within-image pairs of large gaps, or
else lower-bound the between-image term $F_\times$.  The exact identity above
is the target for the association and two-interval routes.  In particular,
merely dropping $F_\times$ changes the required constant: at $r=1525$,
$Q/A^2=5.170735589478953$ while $D=4.295693451676612$.

## (b) One plain sentence for the owner

The sign failure is caused by rare images containing two separate long empty
arcs, and at one exact cell their excess is more than four times the mean
square, so no window-free small-constant law can work.

## (c) How this lane could reach the prize

It can still do so only with a restriction to the prize window or a priced
bound in terms of $A$ and the within-image two-gap excess; an unqualified
uniform small bound is ruled out.  The new exact counterexamples do not close
that restricted inequality, and this report does not claim that they do.
