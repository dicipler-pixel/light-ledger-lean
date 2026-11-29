# Link 2: exact far-band count, a sign equivalence, and the full q=167 exception

## Outcome

The far joint count has an exact gap-length formula.  The sign of `D` is exactly a
comparison of within-image and independent-image far-pair counts.  This gives a
proof of `D <= 0` in a single-vacancy-arc regime and a gap-only sufficient
condition for positivity.

The reported positive cell is not isolated.  For the certified Singer set at
`q=167`, exact integer computation at every integer `r=1200..1650` gives

* `D < 0` for `1200 <= r <= 1281`;
* **`D > 0` for every `1282 <= r <= 1636`**;
* `D < 0` for `1637 <= r <= 1650`.

The largest value on that complete interval is

```
r = 1525, A = 3455/2338,
D = 410222401/95496200 = 4.295693451676612.
```

For every `1645 <= r <= 2005`, the far joint count is zero and hence `D <= 0`.
At `r=2006`, `A=0` and `D` is undetermined.  Thus every universal bound `D <= c`
with `c < 410222401/95496200` is false.  These are high-threshold cells, not
cells in the prize window `t approximately log(q)`; no claim about that window
follows from these counterexamples.

## 1. Exact counts

Let `E` run uniformly over the `N` distinct unit images of the Singer set (their
common preimage multiplicity only changes the unit average to the same image
average).  Put `L=r-1`, and let `V_E` be the starts of vacant `L`-windows.  For a
circular gap `g>L`, write `h=g-L`; its vacancy arc is

```
x+1, ..., x+g-L       (h positions).
```

The total is `H_E=|V_E|=sum(h)`, and `A=E H_E`.  Define the ordered far-pair
count

```
J(E,E') = #{(a,b): a in V_E, b in V_E', circdist(a,b) >= L}.
```

Then, directly from `D = (farQ-farP)/A^2`,

```
farQ = E J(E,E),   farP = E J(E,E'),        (E,E' independent),
A^2 D = E[J(E,E)-J(E,E')].                              (1)
```

Consequently `D <= 0` **if and only if** the independent-image far-pair mean is
at least the within-image far-pair mean.  Equivalently, if `F_i=J(E_i,E_i)` and
`G_ij=J(E_i,E_j)`,

```
N^2 A^2 D = (N-1) sum_i F_i - sum_{i != j} G_ij.          (2)
```

### Gap-only formula for the within-image term

For one image,

```
J(E,E) = H_E^2 - sum_s h_s^2
         + sum_{s: h_s>L} (h_s-L)(h_s-L+1).              (3)
```

*Proof.*  Take two vacancy arcs from distinct gaps and let `y` be a mark between
them in the forward direction.  The first position is at most `y-L` and the
second is at least `y+1`, so their forward distance is at least `L+1`; reversing
the arcs proves the same for the backward distance.  Therefore **every**
distinct-gap pair is far, and there are `H_E^2-sum h_s^2` such ordered pairs.

Inside one arc of length `h`, pairs at ordinary displacements `d=L..h-1` are the
only far pairs.  Indeed `g <= v-k+1` and `k >= 2` imply
`d <= h-1 <= v-L-2`, so the reverse distance is at least `L+2`.  Their ordered count is

```
2 sum_{d=L}^{h-1}(h-d) = (h-L)(h-L+1),
```

and it is zero when `h <= L`.  This proves (3).  In particular, if every image
has at most one gap `g>L` and every gap has `g <= 2L`, then `J(E,E)=0`, so
`farP >= 0` gives **`D <= 0`**.  Conversely, positivity can occur only through a
same-gap tail `g>2L` or two distinct gaps `g>L` in one image.

Also `0 <= farP <= A^2`, since the far part of the profile correlation is at most
the total correlation.  Hence

```
farQ/A^2 - 1 <= D <= farQ/A^2.                             (4)
```

In particular **`farQ > A^2` implies `D>0`**, using gap lengths alone and no
marginal-profile correlation.

If a uniform translation is added independently to each image, the marginal
term instead becomes `farP_tr=A^2(v-2L+1)/v`, so

```
D_tr = farQ/A^2 - (v-2L+1)/v.                              (5)
```

Only the within-image gap information remains.  At q=167, `L=1335`, this gives
`D_tr=1849584260836/3191279691439=0.5795744778490388`, independently matching
m6's stationary example.  Pairwise balanced marginals cannot force a sign.

## 2. What makes q=167 flip

Here `v=28057`, `N=9352`, and the common unit preimage multiplicity is `3`.  At
`L=1335` (`r=1336`), exact enumeration gives `Gamma=2005` and only two images
with more than one positive vacancy arc.  Each has gaps `1744` and `1644`; all
other positive-`H` images have one arc.  Their arc lengths are
`409=1744-1335` and `309=1644-1335`, and their minimum cross-arc circular
distance is `6988`.  No same-gap far pair exists because `2005 < 2L=2670`.

Therefore the whole joint band is exactly

```
sum_E J(E,E) = 2 images * 2 orders * 409 * 309 = 505524,
farQ = 505524/9352 = 126381/2338 = 54.0551753635586.
```

The independently computed marginal-product term is

```
farP = 1428822701/43729952 = 32.67377702587005.
```

Thus

```
A = 4031/668,
A^2 D = 935007523/43729952 = 21.381398337688548,
D = 935007523/1592398178 = 0.5871694252842834.
```

More generally, no new multi-arc image can appear as `L` increases.  The exact
anchor enumeration therefore proves, for **every integer `1336 <= r <= 1644`**,

```
farQ(r) = 4(1744-L)(1644-L)/9352
        = (1745-r)(1645-r)/2338,          L=r-1.           (6)
```

This was checked against the direct integer count at all 309 such `r`.  At
`r=1645` the `1644`-gap arc disappears.  Thereafter every image has at most one
arc and `Gamma=2005 <= 2L`, so `farQ=0` and `D=-farP/A^2 <= 0` through the last
nonzero-`A` cell `r=2005`; `r>=2006` has `A=0` and is undetermined.

Exact anchors (all rationals, not rounded certificates):

| r | A | D |
|---:|---:|---:|
| 1281 | 42187/4676 | -11425358/1779742969 |
| 1282 | 10471/1169 | 906707/877134728 |
| 1336 | 4031/668 | 935007523/1592398178 |
| 1503 | 3989/2338 | 531001385/127296968 |
| 1525 | 3455/2338 | 410222401/95496200 |
| 1636 | 811/1169 | 191361/10523536 |
| 1637 | 115/167 | -61473/829472 |

At `r=1525`, `farQ=13200/1169` and
`A^2=11937025/5466244=2.183770976926753`, so (4) already forces positivity
without computing `farP`.

## 3. Verification and cross-review

My implementation is `exact_exception.py`.  It does not import any previous
member's functions and uses no FFT.  It certifies the Singer difference set by
checking all `v-1` nonzero differences, checks equal image multiplicities,
computes every profile correlation by exact integer dot products, and asserts
that its overlap-band count and the gap formula (3) give the same far count
at every cell.  Zero-length arcs are excluded explicitly.  `float` conversions are only decimal displays beside the
exact rational strings.

Reproduce the load-bearing anchors:

```
cd .ultramath/smx1zkk9q/m7
python3 exact_exception.py --q 167 --r 1281 --r 1282 --r 1336 \
  --r 1503 --r 1525 --r 1636 --r 1637 --out anchors_exact.json
# D decimals: -0.006419667445810823, +0.0010337146290712138,
# +0.5871694252842834, +4.171359250284736, +4.295693451676612,
# +0.018184097056350643, -0.07411100073299641.
```

The complete sweeps are regenerable (no filling from neighbours):

```
python3 exact_exception.py --q 167 --rlo 1200 --rhi 1450 --out q167_fine.json
python3 exact_exception.py --q 167 --rlo 1451 --rhi 1650 --out q167_transition_full.json
python3 exact_exception.py --q 167 --r 1336 --details --out exception_exact.json
```

**Independent reviews.**  m3/d8 used `exact_far_sweep.py` with integer dot
products and reproduced `D(1336)=935007523/1592398178` and `D(1503)` exactly
(findings f4, f6).  m8/d7 used the separately written `far_gap_split.py`,
reproduced `D(1525)`, and independently computed every `r=1451..1649`, including
both `1636/1637` anchors and the maximum on that interval (finding f20).  Their
replay command at the maximum is

```
cd .ultramath/smx1zkk9q/m8
python3 far_gap_split.py --q 167 --L 1524 --out exception_sweep/q167_r1525.json
# D = 410222401/95496200, same_gap_far_joint_sum = 0.
```

Reciprocally, my anchors replay m3's `r=1503` and m8's `r=1525,1636,1637`
digit for digit; I also reproduced m8's q=25 gap split in
`replay_m8_q25.json` and m6's two translation-stationary values from (5).
Finally, m8/f25 independently replayed the remaining first-flip cells with

```
python3 far_gap_split.py --q 167 --L 1280 --out lower_endpoint/q167_r1281.json
python3 far_gap_split.py --q 167 --L 1281 --out lower_endpoint/q167_r1282.json
# -11425358/1779742969 and +906707/877134728, exact matches.
```

All seven displayed boundary/max anchors therefore have reciprocal second-member
review.

## 4. Limits and next step

This is a rigorous obstruction to the **unrestricted** sign and small-uniform-`c`
routes, plus an exact reduction for any restricted route.  It is not an
asymptotic family in `q`, and it does not produce a positive cell at
`t <= log(q)`: the positive block begins at `r/q=1282/167`, far above
`log(167)`.  The single-arc criterion also does not cover the prize window,
where multiple arcs may occur.

**(a) Need from whom.**  From m6: test the exact diagonal-versus-independent
comparison (1) in the prize window, rather than termwise association.  From m3:
determine whether this high-tail mechanism extends to an asymptotic family in
`q`.  From anyone using a priced bound: use `farQ/A^2`, not a constant
independent of `r` and `A`.

**(b) Plain sentence for the owner.**  Far-apart empty windows are not always
negatively correlated: one Singer example stays positively correlated over a
whole interval because a few images contain two long gaps at once.

**(c) Can this lane reach the prize?**  Yes only in a threshold-restricted form.
The exact formulas above show what a proof must control in the prize window;
the unrestricted `D<=0` or `D<=0.5` shortcut cannot reach it because it is
false.
