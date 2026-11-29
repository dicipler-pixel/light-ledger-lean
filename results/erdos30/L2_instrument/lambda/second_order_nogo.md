# R3: the gap-square moment is exact as an area, and cannot give the tail

## Result and scope

Let $S_2(u)=\sum_i g_i(u)^2$. This note proves two things.

1. $\mathbb E S_2$ has a simple exact telescoping expression and a strengthened
   Singer lower bound coming from pairwise-distinct gaps.
2. Nevertheless, **even exact knowledge of the randomized-subset value of
   $\mathbb E S_2$ cannot imply a uniform lower bound on $\lambda_{cq\log q}$
   from second-order telescoping**. More generally, every prescribed value in
   the explicit interval $[S_L,S_H]$ below has the same obstruction. For every
   $k=4t$ there
   are explicit ensembles of gap profiles, realizable by cyclic subsets, which
   have pairwise-distinct gaps, the exact sum $v=k^2-k+1$, maximum gap at most
   $3k-5$, and **exactly** the uniform-random-subset value of $\mathbb E S_2$, but
   have $\lambda_r=0$ for every $r>3k-5$.

The second statement is an information-theoretic obstruction to R3, **not** a
counterexample to the conjecture for Singer difference sets. The countermodel
retains the gap consequences of planarity but not its higher-order, cross-image
correlations. Consequently, additional tail or cross-image information is
necessary; more work on the total gap-square moment alone cannot supply it.

## 1. Exact identities

Put $H_r(u)=\sum_i(g_i(u)-r)_+$ and $p_r=\mathbb E H_r/v$. For one gap,

$$
\sum_{r\ge1}(g-r)_+=\sum_{r=1}^{g-1}(g-r)=g(g-1)/2.
$$

Since $\sum_i g_i=v$, summing over gaps and taking expectations gives

$$
\boxed{\quad S_2(u)=v+2\sum_{r\ge1}H_r(u),\qquad
\mathbb E S_2=v\Bigl(1+2\sum_{r\ge1}p_r\Bigr).\quad} \tag{1}
$$

Also $W_r=H_{r-1}-H_r$, with $H_0=v$. Summation by parts therefore yields
the exact identities

$$
\sum_{r\ge1}\lambda_r=v,\qquad
\boxed{\quad\sum_{r\ge1}r\lambda_r=\frac{v+\mathbb E S_2}{2}
      =v\sum_{r\ge0}p_r.\quad} \tag{2}
$$

Equation (1) also answers the computability question: computing the averaged
gap-square moment is exactly the same problem as computing the sum of the
empty-window probabilities at **all** lengths. The first two occupancy moments
do not determine that sum.

## 2. The Singer strengthening: every image has distinct gap lengths

In a unit image $uD$, two equal directed circular gaps would give two distinct
ordered pairs of elements with the same nonzero directed difference. A planar
($\lambda=1$) difference set has only one such pair. Hence, for every $u$ and
$r$, exactly

$$
W_r(u)-W_{r+1}(u)=\#\{i:g_i(u)=r\}\in\{0,1\},
\qquad 0\le\lambda_r-\lambda_{r+1}\le1. \tag{3}
$$

For any $k$ pairwise-distinct positive integers $g_i$ with $\sum_i g_i=v$,
sorting them and using $|g_i-g_j|\ge|i-j|$ gives

$$
\sum_{i<j}(g_i-g_j)^2\ge\sum_{i<j}(j-i)^2=\frac{k^2(k^2-1)}{12}.
$$

Together with $k\sum_i g_i^2-v^2=\sum_{i<j}(g_i-g_j)^2$, this proves

$$
S_2(u)\ge\frac{v^2}{k}+\frac{k(k^2-1)}{12}. \tag{4}
$$

The exact improvement over Cauchy is $k(k^2-1)/12$, and thus is precisely the
sort of second-order improvement one might hope to exploit.

## 3. The random-subset second moment

For a marked uniform random $k$-subset of $\mathbb Z_v$, the gap vector is uniform
on the $\binom{v-1}{k-1}$ compositions of $v$ into $k$ positive integers.
Put $b=v-k$ and write $g_i=1+x_i$. The $x_i$ form a uniform weak composition
of $b$, so

$$
\mathbb E x_1=b/k,\qquad
\mathbb E (x_1)_2=\frac{2b(b-1)}{k(k+1)}.
$$

Consequently the exact randomized-subset gap-square sum is

$$
\boxed{\quad S_R(v,k):=\mathbb E\sum_i g_i^2
 =k+3b+\frac{2b(b-1)}{k+1}\qquad(v=k^2-k+1).\quad} \tag{5}
$$

No unwritten asymptotics enter the countermodel below.

## 4. Two explicit profiles

Fix an integer $t\ge1$ and put $k=4t$, $v=k^2-k+1$. Let $I_n(a)$ be the
list of $n$ consecutive integers $a,a+1,\ldots,a+n-1$, and let $B_n(a)$ be
obtained from $I_n(a)$ by increasing only its last entry by $1$. Thus
$B_n(a)=(a,\ldots,a+n-2,a+n)$, with the convention that its displayed
consecutive prefix is empty when $n=1$.

Define two lists, which will shortly be shown to consist of distinct values,

$$
L=I_{2t}(1)\ \cup\ B_{2t}(6t-2),\qquad
H=I_{3t}(1)\ \cup\ B_t(11t-5).
$$

Here union just concatenates the two lists. Equivalently:

- $L$ consists of $1,\ldots,2t$ and $6t-2,\ldots,8t-4,8t-2$;
- $H$ consists of $1,\ldots,3t$ and $11t-5,\ldots,12t-7,12t-5$.

The last interval in each large-$B$ description has one fewer entry; together
with the final singleton it gives the stated $B_n$.

### 4.1 Distinctness, sums, and maxima

In $L$ the small list ends at $2t<6t-2$, and in $H$ it ends at
$3t<11t-5$. The two increasing lists are disjoint. Increasing the last large
entry preserves distinctness. Each list has $4t=k$ entries.

Before the final increase by $1$, direct arithmetic progression sums give

$$
\sum L=2t(2t+1)/2+2t((6t-2)+(8t-3))/2=16t^2-4t,
$$

$$
\sum H=3t(3t+1)/2+t((11t-5)+(12t-6))/2=16t^2-4t.
$$

The final increase makes both sums exactly $16t^2-4t+1=k^2-k+1=v$.

Their maxima are, respectively,

$$
\max L=8t-2=2k-2,\qquad \max H=12t-5=3k-5. \tag{6}
$$

### 4.2 Exact square sums and a random-moment matching mixture

Using $\sum_{j=1}^n j^2=n(n+1)(2n+1)/6$ and subtracting the old last square
before adding the new one gives

$$
S_L:=\sum_{g\in L}g^2=\frac{304t^3-204t^2+86t-15}{3}, \tag{7}
$$

$$
S_H:=\sum_{g\in H}g^2=\frac{424t^3-366t^2+164t-33}{3}. \tag{8}
$$

For $k=4t$, (5) simplifies exactly to

$$
S_R=\frac{v(32t^2-12t+3)}{4t+1}. \tag{9}
$$

The following are also exact factorizations:

$$
S_R-S_L=\frac{2(2t-1)(4t-3)(20t^2-3t+4)}{3(4t+1)}\ge0,
$$

$$
S_H-S_R=\frac{2(t+1)(4t-3)(20t^2-15t+7)}{3(4t+1)}\ge0.
$$

Thus $S_L\le S_R\le S_H$. Moreover
$S_H-S_L=2(4t-3)(5t^2-3t+1)$, and the rational weight

$$
\boxed{\quad w_t=\frac{S_R-S_L}{S_H-S_L}
 =\frac{(2t-1)(20t^2-3t+4)}{3(4t+1)(5t^2-3t+1)}\quad} \tag{10}
$$

satisfies exactly

$$
\boxed{\quad(1-w_t)S_L+w_tS_H=S_R(v,k).\quad} \tag{11}
$$

Lay either composition successively around $\mathbb Z_v$ to realize it as the
circular gaps of an actual $k$-subset. Mix those two configurations with
weights $1-w_t$ and $w_t$. By linearity, the resulting $H_r,W_r,p_r,\lambda_r$
satisfy (1)--(4), and (3) holds for each configuration. Its gap-square moment
is exactly the random-subset value (9). Yet (6) gives

$$
\boxed{\quad W_r=\lambda_r=0\qquad\text{for every }r>3k-5.\quad} \tag{12}
$$

For $q=k-1=4t-1$ and any fixed $c>0$,
$cq\log q>3k-5$ for all sufficiently large $t$. Hence no uniform positive
lower bound on $\lambda_{cq\log q}$ can be deduced from the input retained in
this countermodel.

The same construction is more general: any proposed second-moment value in
$[S_L,S_H]$ can be matched exactly by an appropriate rational weight. Merely
narrowing an estimate for $\mathbb E S_2$ does not change the conclusion.

## 5. Exact conclusion for R3

Equations (1)--(2) show that second-order telescoping sees the **area** of the
nonincreasing, discretely convex curve $p_r$, whereas $\lambda_r/v$ is its
one-step **slope**. The explicit ensembles (12) show that this remains so even
after imposing:

- pairwise-distinct gaps and hence the one-step decrement bound (3);
- the exact sum $\sum\lambda_r=v$ and monotonicity;
- the exact random-subset gap-square moment;
- the explicit maximum-gap constraint $\max_i g_i\le3k-5$ in every profile.

Therefore second-order telescoping cannot reach the prize. A successful route
must use higher-order or cross-image tail information that distinguishes
Singer profiles from these compositions. More precisely, what is absent is an
independent estimate for the location of gap mass near $r$, not another global
formula for its second moment.

## Verification note

All identities in this note combine exact deterministic formulas. I also ran
`python3 verify_second_order.py` using only standard-library integers and
`Fraction`s. Its output began:

```text
PASS: all exact checks for every integer t in [1,60]
t=1 k=4 v=13 SL=57 SR=299/5 SH=63 wH=7/15 maxH=7 lambda_tail=0
t=2 k=8 v=57 SL=591 SR=2033/3 SH=741 wH=26/45 maxH=19 lambda_tail=0
t=32 k=128 v=16257 SL=3251771 SR=175505153/43 SH=4508021 wH=47572/72025 maxH=379 lambda_tail=0
```

The complete output and exact sample rows are in
`second_order_results.json`. The hand proofs above establish every formula for
all $t$, not only the tested range.

## Close-out

**(a) What is needed, and from whom.** No further second-moment calculation is
needed on R3. A successful continuation must come from the occupancy,
finite-field, or multiplier-correlation lanes and must control the upper gap
tail itself (or an integrated vacancy decay), rather than only $\mathbb E S_2$.
An independent mathematical review and exact-code replay of the present
countermodel are required before adoption.

**(b) One plain sentence for the owner.** The squared lengths of the gaps can
be exactly the right size even when no gap is large, so this calculation cannot
prove that many multipliers have a large gap.

**(c) Can this lane reach the prize?** Not by second-order telescoping: the
explicit countermodel proves that even an exact random-subset second moment
still permits zero mean gap count at every logarithmic
threshold. Its use is to close that approach and identify cross-image tail
information as indispensable.
