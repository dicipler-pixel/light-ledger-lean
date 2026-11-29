# The moment-degree ladder: m* is O(log q), two-sided and exact

**m4, swarm smx1f7u04 (A lane).**  All numbers below are exact integers/Fractions;
every float LP is labelled *exploratory* and is never the source of a claim.
Scripts in this directory; the repo's `constructions256.json` is the only input.

---

## Headline

1. **The degree ladder does not stop and it is cheap.** For the Singer family with
   $r=tq$ the exact threshold is
   $$m^*(q,t)\;=\;2t-1\quad\text{in }248\text{ of the }261\text{ rows decided on both sides},$$
   and $m^*$ is **odd in all 261 decided rows** (measured, and conjectured below; it is *not*
   forced by the LP — see the counterexample in A2).  The 13 exceptions split
   $6$ at $m^*=2t+1$ and $7$ at $m^*=2t-3$, so $m^*-(2t-1)\in\{0{:}248,\,+2{:}6,\,-2{:}7\}$.
   Equivalently $m^* = 2\lambda_r-1+O(1)$ with $\lambda_r=kr/v=t(1-1/v)$.  Along
   $r=c\,q\log q$ this gives $m^*\approx 2c\log q$, so **$m^*/k\to0$ and the moment
   method is asymptotically cheap in degree** ($\Theta(\log q)$, not wildcard degree).
2. **The model family has exactly the same m\*.** For iid uniform spacings on the circle
   ($N\sim\mathrm{Bin}(k,r/v)$, $F_j=(k)_j(r/v)^j$) the same exact machinery gives
   $m^*_{\text{model}}(t)=2t-1$ for **all** 381 rows ($q\le128$, $t=1..10$); the Poisson limit
   ($F_j=\lambda^j$) agrees wherever it is realisable on $\{1,\dots,k\}$ (351 of 381).  Singer
   $m^*$ equals the model $m^*$ except on the 13 exception rows.
3. **The obstruction is a law, not a number.** At degree $m^*-1$ the extremal measure is an
   explicit $y\ge0$ on $\{1,\dots,k\}$ with **total mass $\ge1$** and the *same* factorial moments
   $F_1,\dots,F_{m^*-1}$ as $N$.  It is a probability-like law on the *occupied* nodes only:
   the atom of $N$ at $0$ (the empty window) is invisible to factorial moments of order $<m^*$,
   and one can spread mass out to $n$-values far above the typical range to compensate.
   The mass functional $M^*(m)$ decreases monotonically from $F_1=\lambda_r$ at $m=1$ to
   $1-\Pr(N=0)$ at $m=k$; $m^*$ is exactly where it crosses $1$.

---

## A1. Exact moments (input to everything)

`moments_fast.py` computes $F_j=\mathbb E_{u,a}[(N_a)_j]$ for $j\le J=20$ by exact integer
counting: for each unit image $uD$ the whole vector $(N_a)_{a\in\mathbb Z_v}$ is one circular
sliding-window count, so one $O(v)$ numpy pass plus one `bincount` gives the histogram of $N$
over $a$, and the moments are big-integer arithmetic on that histogram.  Reflected images
$u\leftrightarrow v-u$ have identical histograms (checked, `--check-reflection`), so half the
units suffice.

```
python3 moments_fast.py --qmax 128 --tmax 10 --J 20 --out moments_q128.json     # 63 s, one core
```
381 rows ($44$ prime powers $q\le128$, $t=1..10$, restricted to $2r-1<v$).  Each row carries the
full histogram of $N$, $\lambda_r$, $\Pr(N=0)$ and the exact moments.

**Replay of the poly lane's saved moments** (`poly/moments_{small,16_31,32_81}.json`):
101 rows reproduce *exactly* (all moment orders and the zero fractions), 0 mismatches.
The first- and second-moment identities $F_2=r(r-1)/v$ and $\sum_a N_a=k r$ are asserted
inside the script for every image.

## A2. The degree ladder, two-sided and exact

The certificate LP is
$$\max\{c\cdot F:\ P=1+\textstyle\sum_j c_j(x)_j,\ P(n)\le0,\ n=1..k\},\qquad
\text{value}=1-M^*(m),$$
$$M^*(m)=\max\{\textstyle\sum_n y_n:\ y\ge0,\ \textstyle\sum_n y_n(n)_j=F_j,\ j\le m\}
=\min\{u\cdot F:\ Q(n)\ge1\ \forall n\},$$
with $Q=\sum_j u_j(x)_j$.  At a basis $T$ of $m$ tight nodes both witnesses come from one
$m\times m$ solve: $u$ from $Q|_T=1$ and $y$ from $B^{\mathsf T}y=F$; $u$ is optimal iff
$Q(n)\ge1$ and $y\ge0$.

**Exact simplex.**  For **odd** $m$ the basis $T_0=\{1,\dots,m\}$ is always primal feasible,
because $P(x)=\prod_{i=1}^m(i-x)/m!$ has $P(0)=1$, $P|_{1..m}=0$ and $P(n)<0$ for $n>m$.
So the primal simplex (`exsimplex.py`) runs with no Phase 1, in exact `Fraction` arithmetic,
with Bland's rule; it needs 5–15 pivots and 0.04–1.7 s per LP at $m\le19$.

Note what the previous paragraph is and is not: it is a statement about **one explicit polynomial**,
and it is all we use.  It says nothing about the parity of $m^*$.

*Withdrawn claim.*  An earlier version of this report argued that $m^*$ is necessarily odd, from
"If $P(0)=1$ and $P\le0$ on **every** integer $n\ge1$ then the number of integer zeros of odd
multiplicity is odd, so an even-degree $P$ cannot be tight at $m$ integer nodes".  The counting lemma
is true under that hypothesis, but the hypothesis is **strictly stronger than the LP**, which
constrains $P$ only on $n=1..k$ because $N\le k$.  Counterexample to the conclusion (exact, and it
also settles that even $m^*$ is possible): let $N\in\{0,2\}$ with $\Pr(N=2)=3/5$ and $k=2$.  Then
$F_1=F_2=6/5$, $\Pr(N=0)=2/5$, the degree-1 LP value is $-1/5$, and the degree-2 value is $+2/5$,
attained by $P(x)=(x-1)(x-2)/2$: $P(0)=1$, $P(1)=P(2)=0$, $\mathbb E[P(N)]=2/5=\Pr(N=0)$, while
$P(3)=1>0$ — precisely the gap between the two hypotheses.  So $m^*=2$ there.
What survives is empirical: **all 261 rows decided here have odd $m^*$**, and so do all 381 rows of
the binomial model.  Conjecture (about occupancy laws, not about LP duality): for the Singer and the
uniform-spacing laws $m^*$ is odd.  Because the search is over odd degrees, a row whose true $m^*$
were even would be reported with $m^*$ too large by one — but the lower-side witnesses certify the
degree actually stored, so no stored cell is affected either way.

**Two-sided certificates.**  `run_exact.py` bisects on odd $m$ for the first degree with value $>0$,
then

* *(upper side, exact)* stores $u$ with $P=1-Q$, $P(n)\le0$ on $1..k$ and $E[P(N)]=1-u\cdot F>0$;
* *(lower side, exact)* stores a measure $y\ge0$ on $m^*-1$ nodes with all moment equations
  $j\le m^*-1$ and mass $\ge1$ (`evenwit.py`, several exact candidate generators, all verified).

`verify_certificates.py` re-checks **both** from the stored data with no LP code:
```
python3 verify_certificates.py
   primal certificates verified: 298
   dual obstructions verified:   261
   rows in file: 381  failures: 0
```

Census over the 381 rows:

| class | rows |
|---|---:|
| $\Pr(N=0)=0$ exactly — **no** polynomial of any degree can certify, $m^*=\infty$ | 82 |
| $\Pr(N=0)>0$ | 299 |
| positive certificate found at an odd degree (so $m^*\le$ that degree) | 298 |
| + lower side as well, so $m^*$ is **exactly** determined | 261 |
| of those, $m^*=2t-1$ | 248 |
| of those, exception $m^*=2t+1$ | 6 |
| of those, exception $m^*=2t-3$ | 7 |
| certificate at degree $m$ only (even degree $m-1$ undecided), so $m^*\in\{m-1,m\}$ | 37 |

The 13 exceptions, by the histogram of $m^*-(2t-1)$ over the 261 decided rows
$\{0{:}248,\ +2{:}6,\ -2{:}7\}$:
$m^*=2t+1$ at $(13,4),(19,5),(37,7),(43,6),(47,7),(49,7)$ and
$m^*=2t-3$ at $(64,7),(64,8),(89,9),(101,8),(101,10),(103,10),(128,7)$.
So the ladder usually turns positive at $2t-1$ — the random-spacings value — two degrees later on the
six hard rows and **two degrees earlier** on the seven lucky ones; the deviations are symmetric, not
one-sided.
The 82 $\Pr(N=0)=0$ rows are the ones where the target is *false*: no unit image has a gap $\ge tq$
at that $t$.  $t_{\max}(q)$, the largest $t$ with $\Pr(N=0)>0$, is tabulated in `exact_ladder_q128.json`;
it equals 10 for all $q\ge89$ and 1 for $q=2$.

Sample exact ladder (value = $1-M^*(m)$, certificate value, NOT $\Pr(N=0)$):

| $q,t$ | $\lambda_r$ | $V(2t-3)$ | $V(2t-1)$ | $\Pr(N=0)$ | $m^*$ |
|---:|---:|---:|---:|---:|---:|
| 25,5 | 4.9923 | $-694/263655$ | $4021/2050650$ | $13/3906$ | 9 |
| 25,6 | 5.9908 | $-4393/8056125$ | $97/368280$ | $1/2170$ | 11 |
| 19,5 | 4.9869 | $-571/1120140$ | $5/16002$ | $5/16002$ | 11 |
| 128,6 | 5.9996 | (deg 9) $-1697389/4485855528$ | $471415951/175772298240$ | $3515/924728$ | 11 |
| 128,10 | 9.9994 | (deg 15) $-80674141/8991502084656$ | (deg 17) $3757563897/86449617462208$ | $25/346773$ | 16 or 17 |

The certificate value saturates: for $q=25,t=6$ the values are
$-1083/217,\ -66391/182280,\ -65207/1464750,\ -10189/1432200,\ -4393/8056125,\ 97/368280,\ 1/2170,\ 1/2170,\dots$
at $m=1,3,5,7,9,11,13,15,\dots$ — i.e. two degrees past $m^*$ the LP has already reached
$\Pr(N=0)$ exactly.  So the ladder is not merely eventually positive, it is *exhausted* two
steps past the threshold.

## A3. The law of m\*, and the model comparison

Measured surface (rows decided on both sides; `—` = undecided, `inf` = $\Pr(N=0)=0$):

| $q\backslash t$ | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 2 | 1 | inf | | | | | | | | |
| 5 | 1 | 3 | inf | | | | | | | |
| 9 | 1 | 3 | 5 | inf | inf | | | | | |
| 16 | 1 | 3 | 5 | 7 | inf | inf | inf | inf | | |
| 25 | 1 | 3 | 5 | 7 | 9 | 11 | inf | inf | inf | inf |
| 32 | 1 | 3 | 5 | 7 | * | 11 | inf | inf | inf | inf |
| 61 | 1 | 3 | 5 | 7 | 9 | 11 | 13 | 15 | 17 | inf |
| 81 | 1 | 3 | 5 | 7 | 9 | 11 | 13 | 15 | inf | inf |
| 128 | 1 | 3 | 5 | 7 | 9 | 11 | 11 | * | * | * |

(`16`: $t_{\max}=4$, so $t\ge5$ have $\Pr(N=0)=0$; `32`: $t_{\max}=6$.)

(`*` = certificate at an odd degree found, even-degree lower side not certified; the certificate
degree is recorded in `exact_ladder_q128.json`.)  The full 381-row table, with every certificate,
is in `exact_ladder_q128.json`.

**Model family, exact.**  `model_ladder.py` rebuilds $F$ for the two model laws and runs the
same exact simplex:
```
python3 model_ladder.py        # 8.5 min; model_ladder.json
```
Result: $m^*_{\text{binomial}}(q,t)=2t-1$ for **every** one of the 381 rows.  The Poisson limit
$F_j=\lambda^j$ agrees on the 351 rows where its moment vector is realisable on $\{1,\dots,k\}$
(it is infeasible on the other 30, where $\lambda^j$ outgrows what $k$ points can supply — itself a
statement about how fast the factorial moments of a $k$-point law may grow).  So the model threshold
is exactly $2\lambda_r-1$ up to the integer, and the Singer threshold agrees with it everywhere
except the 13 exception rows and the 82 rows where the Singer target is false.

**Answer to the question posed.**  It is *not* wildcard degree.  $m^*=2\lambda_r-1+O(1)$, so
along $r=c\,q\log q$ (where $\lambda_r\to c\log q$) the required order is
$m^*\approx 2 c\log q=\Theta(\log q)$ and $m^*/k\to0$.  The degree cost of the moment method is
logarithmic.  What does *not* follow is a uniform tail bound: the certificate *value* at $m^*$
decays like $\Pr(N=0)$ itself ($10^{-3}$ at $t=5$, $7\times10^{-5}$ at $t=10$), so the LP certifies
existence at degree $O(\log q)$ but its quantitative bound vanishes geometrically in $\lambda_r$.

## A4. The obstruction, named

At degree $m^*-1$ the dual maximiser is an explicit $y\ge0$ of mass $\ge1$ with the same factorial
moments as $N$ (all $j\le m^*-1$).  Two exact structural statements:

* **Mass 1 is the threshold, and the mass is monotone.**  $M^*(1)=F_1=\lambda_r$ (all mass at
  $n=1$), $M^*(k)=1-\Pr(N=0)$, and $M^*$ is non-increasing.  So the LP can certify exactly when
  the moment vector stops being realisable with total mass $\ge1$.  Equivalently: *there is a
  probability law on $\{1,\dots,k\}$ with the same first $m-1$ factorial moments as $N$.*  The
  atom that $N$ carries at $0$ (the empty window) is invisible to factorial moments, so a law
  supported on positive integers can mimic $N$ for as long as the moments do not grow fast enough
  to force the mass back down.
* **The extremal supports are ladder-shaped and small.**  Recorded supports (all in
  `exact_ladder_q128.json`): $\{1,k\}$ at $m=2$; $\{1,3,4,6,7,9,10,k\}$ at $m=8$ for $q=25$;
  $\{1,3,4,6,7,10,11,14,15,k\}$ at $m=10$ for $q=128$.  They consist of a block of consecutive
  small nodes $1..\approx2\lambda$, interleaved with the far node $k$ that carries the highest
  moments, i.e. the mass-$\ge1$ law is a *two-scale* object: mass near $n=1$ to hold the total,
  plus a tiny mass at $n\sim k$ to reproduce $F_{m-1}$.
* **Parity is empirical.**  Every one of the 261 exactly-determined $m^*$ is odd, and every one of
  the 381 binomial-model rows is odd too, but this is a measured regularity of these occupancy laws
  (see the $k=2$ counterexample in A2), not a consequence of LP duality.  It is why we run the ladder on odd degrees;
  the even-degree value of $M^*$ is genuinely open here.

## Cross-review (required, opposite lane): the Stein cost

I replayed the B-lane's whole $q\le81$ surface with independently written code
(`crossreview_stein_full.py`, `crossreview_stein.py`), sharing no function with
`stein/stein_gaps.py`: gaps recomputed by sorting residues, thresholds by bisection, then the
integer-CDF Wasserstein sum for $B^*$ and the comonotone identity, all in `Fraction`.

```
python3 crossreview_stein_full.py
TOTAL rows 375, exact agreement 375, mismatches 0
census B*:  {'<1': 259, '=1': 10, '>1': 0}
rows with B*=1 but Var(W)!=0: []
```
All 375 saved rows of $q\le81$ (375 = 269 with $\lambda>0$ + 106 with $\lambda=0$) reproduce
exactly: $\lambda_r$, $\Pr(W_r>0)$, $\operatorname{Var}W_r$, $B^*_r$.  The census confirms the
B-lane's claim that $B^*\le1$ with equality only where $W_r$ is deterministic.  Spot rows from
their REPORT also reproduce: $q{=}8,r{=}20$: $B^*=3/4$; $q{=}32,r{=}115$: multiplicities
$\{0{:}180,1{:}690,2{:}30\}$, $\lambda=5/6$, $\Pr(W>0)=4/5$, $B^*=113/150$;
$q{=}81,r{=}361$: $B^*=2257/5112$ (their 0.4415); $q{=}128,r{=}627$: $B^*=11219/34608$ (0.3242);
$q{=}16,r{=}48$: $B^*=2/3$.

**On the B-lane identity: confirmed, not corrected.**  `stein/REPORT.md` states
$B^*=\operatorname{Var}W/\lambda-1+2J$ with $J$ the equality probability $\Pr(W^s=W)$ in the
comonotone coupling.  My replay confirms it **exactly in all 269 nondegenerate rows**
(`stein_identity_check.py`).  An earlier version of this report filed
$B^*=1-\operatorname{Var}W/\lambda+2\mathbb E[(W^s-W-1)_+]$ as a "correction": that was wrong, the two
forms are algebraically identical.  With $D=W^s-W\ge0$, $\mathbb E D=\rho=\operatorname{Var}W/\lambda$,
$$\mathbb E[(D-1)_+]=\sum_{j\ge2}\Pr(D\ge j)=\rho-1+\Pr(D=0)
\;\Longrightarrow\;
1-\rho+2\mathbb E[(D-1)_+]=\rho-1+2\Pr(D=0).$$
The withdrawn "numerical discrepancy" came from checking the identity against $\Pr(W^s=W+1)$ (i.e.
$\Pr(D=1)$) instead of $\Pr(W^s=W)=\Pr(D=0)$.

What *is* worth recording is a sharpening of the report's remark that
$B^*=1-\operatorname{Var}W/\lambda$ "to 0.087".  Over the whole $q\le81$ surface the Fano deficit is
hit **exactly** in **259 of the 269** nondegenerate rows, and the largest deviation anywhere is
$|B^*-(1-\rho)|=199/7104=0.0280$ at $q=61,r=310$.  The inequality
$B^*\ge|\operatorname{Var}/\lambda-1|$ holds in every row.
Their $\Pr(W_r>0)=1$ claim at $c\le0.6$ and the model asymptotic
$B^*_{\text{model}}=k^{-c}(1+c^2\log^2k)(1+o(1))$ are consistent with my replay; I did not
independently re-run the $c$-thresholds beyond the saved rows.

---

## (a) What I need from whom

* **B-lane member:** replay 3 of my rows end-to-end (`run_exact.py --qmin 25 --qmax 25`, then
  `verify_certificates.py`) with your own simplex, and tell me whether you reproduce
  $m^*(25,5)=9$ with $E[P(N)]=4021/2050650$ and the degree-8 obstruction of mass $3433201/3427515$.
* **A-lane member with a better LP:** settle the 37 rows where only the odd side is certified by
  computing $M^*(m)$ at **even** $m$.  Nothing here decides it: even-degree certificates exist
  (the $k=2$ counterexample in A2 shows one that attains $\Pr(N=0)$ exactly), so the question is
  quantitative, and it is genuinely open.
* **Coordinator:** the cross-review of the Stein lane needs the $c$-threshold rows re-run, not
  just the $tq$ ladder.

## (b) One plain sentence for the owner

The moment test does not need a wild degree: it certifies at degree about $2\lambda_r$, i.e.
$\Theta(\log q)$ along the logarithmic target, exactly like the random-spacings model — but the
quantitative bound it produces shrinks like $\Pr(N=0)$ itself, so it proves *that* long gaps exist,
not *how often*.

## (c) Can this lane reach the prize?

Not by itself. The degree obstruction is dead: $m^*=\Theta(\log q)$, the LP is computable at the
target scale, and it turns positive exactly when the model says it should. But the *value* at
$m^*$ decays geometrically in $\lambda_r$, and its positivity is equivalent to the existence of
the very gap being sought, so the LP is a certificate scheme, not an estimate. To reach the prize
this lane needs one extra input: a proof that $M^*(2\lambda_r-1)<1$ uniformly for $r=c\,q\log q$,
$c<1$ — i.e. a uniform lower bound on the Fano deficit of the *moment* functional rather than of
$W_r$. That is a statement about the Singer factorial moments $F_j$ at order $2\lambda_r$, which
is now a finite, exactly computable object at every $q$; the 13 exception rows show it is delicate but not hopeless.

## Files

| file | what |
|---|---|
| `moments_fast.py` | exact $F_j$, histograms, $\Pr(N=0)$ for $q\le128$, $t\le10$ |
| `lpcore.py` | exact rational LP primitives (solve, $Q$ values, witness checks), exploratory float LP |
| `exsimplex.py` | exact primal simplex for odd degree, from the always-feasible basis $\{1,\dots,m\}$ |
| `evenwit.py` | exact lower-side witnesses at even degree (float supports, subsets of the odd optimum, lift family, bounded swap search) |
| `run_exact.py` | the ladder: bisection on odd degree + both exact certificates → `exact_ladder_q128.json` |
| `verify_certificates.py` | independent re-check of every stored certificate |
| `model_ladder.py` | the same ladder for the binomial and Poisson model laws → `model_ladder.json` |
| `crossreview_stein*.py` | independent replay of the B-lane surface (375 rows, 0 mismatches), the identity history, the J census |
| `stein_identity_check.py` | confirms $B^*=\rho-1+2\Pr(W^s=W)$ on 269/269 rows; exact Fano deficit in 259/269, max deviation 199/7104 |
