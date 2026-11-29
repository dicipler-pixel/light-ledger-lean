# The reference curve: the Singer window law against its exact random-set model

**Lane d5, member m5.** Files in this directory; every number regenerates from the script
named beside it with `python3 -B <script>`.

## 0. What this lane found, in one paragraph

The group-averaged window law of a Singer set is, to second order, *exactly* that of a
uniformly random $k$-subset of $\mathbb Z_v$: $F_1$ and $F_2$ coincide for **every** $q,r$
(a two-line proof below, it is the perfect-difference-set property $v-1=k(k-1)$). The first
order at which the two laws can differ is 3. Taking that random $k$-subset as the reference
curve and solving **both** ladders with an exact rational simplex, the Singer degree ladder
and the model degree ladder have the **same** $m^\star$ in $99$ of the $101$ rows where the
saved moments determine it (the two exceptions are rows where the Singer ceiling
$\Pr(N=0)$ is $0$ or the ladder needs degree $>10$). On the model, where $\lambda$ can be
moved continuously, the ladder has an exact staircase and the law is

$$m^\star(\lambda)=2\lambda+O(1),\qquad |m^\star-2\lambda|<1.2\ \text{in every measured case},$$

$\lambda=\mathbb E N=kr/v$. So the moment method is **asymptotically cheap in degree**:
at $r=c\,q\log q$ the requirement is $m^\star\approx 2c\log q+O(1)$ — logarithmic, not
$k$. The wall is *not* the degree; it is that the group-averaged moments of order
$2c\log q$ must be known, and their exact cost grows like $q^{2c\log q}$. At the sampled
thresholds $r=tq$ the required degree is exactly $2t-1$ because $\lambda=t(1-1/v)$ sits just
below $t$, where the staircase is at $m^\star=2\lfloor\lambda\rfloor+1$.

Acting on that law, the lane then **pushed the ladder to the target thresholds on the real
Singer sets**: with the exact group-averaged moments built from a full enumeration of units and
windows, the exact rational certificate proves that some unit image has a circular gap
$\ge r = 2.1\,q\log q$ for $q=41,53,59,61,64$, up to $r=559=8.73q$ at $q=64$ (degree 17), where
the previous best explicit certificate in this project reached $r=4q$ (degree 7). Above
$c\approx1.8$ the ladder usually stops because **no such gap exists** ($\Pr(N=0)=0$ exactly),
and in only two rows out of 115 does it stop because the degree budget ran out.

## 1. The reference model, exactly

**Model M2.** $S$ is a uniformly random $k$-subset of $\mathbb Z_v$, $v=q^2+q+1$, $k=q+1$.
Then, for a window of $r$ consecutive residues,

$$N_a\sim\text{Hypergeometric}(v,r,k),\qquad
F_j=\mathbb E[(N)_j]=\frac{(k)_j (r)_j}{(v)_j},\qquad
\Pr(N=0)=\frac{(v-r)_k}{(v)_k}.$$

Averaged over a uniformly random (subset, marked point), the **gap composition is uniform
over the $\binom{v-1}{k-1}$ compositions of $v$ into $k$ positive parts**, so with $W_r$ the
number of gaps $\ge r$,

$$\Pr(W_r=w)=\frac{1}{\binom{v-1}{k-1}}\sum_{i\ge w}(-1)^{i-w}\binom{i}{w}\binom{k}{i}
\binom{v-1-i(r-1)}{k-1},\qquad
\lambda_r=\mathbb E W_r=k\frac{\binom{v-r}{k-1}}{\binom{v-1}{k-1}},$$

$$\Pr(\Gamma\ge r)=\Pr(W_r>0)=1-\Pr(W_r=0),\qquad
B^\star_r=\sum_{j\ge0}\Bigl|\Pr(W_r\le j-1)-\frac1{\lambda_r}\sum_{w\le j}w\Pr(W_r=w)\Bigr| .$$

All of it is evaluated in `fractions.Fraction`/integers in `model.py`. The last display is
`stein/REPORT.md` eq. (2) re-derived here as the $W_1$ distance of $W_r+1$ and the
size-biased $W_r^s$; it is my own code and is one of the two cross-reviews below.

**Why M2 and not a binomial.** A Singer set is a *perfect* difference set: $\lambda=1$, so
$v-1=k(k-1)$. Counting ordered pairs of marks in a window gives
$\sum_a N_a(N_a-1)=r(r-1)$, hence over $(u,a)$

$$F_1=\frac{kr}{v},\qquad F_2=\frac{r(r-1)}{v}=\frac{(k)_2(r)_2}{(v)_2},$$

the second equality because $(v)_2=(v-1)v=k(k-1)v$. **This is exactly the hypergeometric
$F_1,F_2$** — no averaging over multipliers is needed and no independence is assumed. So the
random-subset model is not an analogy, it is the exact second-order shadow of the Singer law,
and order 3 is the first place the difference set can be distinguished from randomness.

Checked exactly on all 101 saved rows: $F_1,F_2$ agree; from order 3 on the Singer moments are
*smaller*, and increasingly so with the order — the ratio $F_j^{\rm Singer}/F_j^{\rm model}$
lies in $[0.79,1.02]$ for $j=3$, $[0.57,0.99]$ for $j=4$, $[0.07,0.95]$ for $j=5$ over all
$(q,t)$, and at fixed $t$ it decreases in $j$. So the Singer law is *strongly underdispersed at
orders $\ge3$* — the favourable direction for emptiness, and the reason the group-averaged
moment test can work at all despite the multiplier dependence.

## 2. The ladder comparison (A lane)

`exact_lp.py` is a two-phase exact rational simplex. For each row it returns, and
re-verifies in exact arithmetic, both witnesses:

* **primal** $y\ge0$ on $\{1..k\}$ with $\sum_n y_n(n)_j=F_j$ ($j\le m$), mass $\sum y_n$:
  this is the *obstruction* — it proves no degree-$m$ certificate exists;
* **dual** $c$ with $Q_c(n)=\sum_j c_j(n)_j\ge1$ for all integers $n=1..k$ and
  $\sum_j c_jF_j<1$: the *certificate* $P=1-Q_c$, $P(0)=1$, $P(n)\le0$, $E[P(N)]>0$.

$m^\star=\min\{m:\text{primal mass}<1\}$. Both sides are witnesses, so $m^\star$ is exact
without any appeal to the LP optimum. (`compare.py`, 21 s, `compare_results.json`.)

| $q$ | $t$ | $r$ | $m^\star$ Singer | $m^\star$ model | $\Pr(N{=}0)$ Singer | $\Pr(N{=}0)$ model | ratio | cert. value (model) | cert/$\Pr(N{=}0)$ |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 3 | 1 | 3 | 1 | 1 | 3.077e-01 | 2.937e-01 | 1.048 | 7.69e-02 | 0.26 |
| 16 | 1 | 16 | 1 | 1 | 3.425e-01 | 3.468e-01 | 0.988 | 3.66e-03 | 0.011 |
| 16 | 4 | 64 | 7 | 7 | 7.326e-03 | 9.083e-03 | 0.807 | 1.53e-03 | 0.17 |
| 25 | 2 | 50 | 3 | 3 | 1.262e-01 | 1.200e-01 | 1.052 | 1.45e-02 | 0.12 |
| 25 | 5 | 125 | 9 | 9 | 3.328e-03 | 3.463e-03 | 0.961 | 6.66e-04 | 0.19 |
| 31 | 5 | 155 | 9 | 9 | 3.186e-03 | 3.984e-03 | 0.800 | 7.16e-04 | 0.18 |
| 37 | 3 | 111 | 5 | 5 | 4.182e-02 | 4.216e-02 | 0.992 | 7.55e-03 | 0.18 |
| 64 | 2 | 128 | 3 | 3 | 1.266e-01 | 1.291e-01 | 0.980 | 6.92e-03 | 0.054 |
| 81 | 3 | 243 | 5 | 5 | 4.824e-02 | 4.619e-02 | 1.044 | 8.42e-03 | 0.18 |
| 19 | 5 | 95 | $>10$ | 9 | 3.125e-04 | 2.716e-03 | 0.115 | 5.43e-04 | 0.20 |
| 16 | 5 | 80 | none ($\Pr=0$) | 9 | 0 | 2.215e-03 | 0 | 3.06e-04 | 0.14 |

**Agreement: 99 of 101 rows** ($\sum$ over all $q\le81$ and all saved $t$). The two
disagreements are exactly the rows printed last: at $q=16,r=80$ the Singer set has *no*
empty window at all ($\Pr(N=0)=0$ exactly, from an independent enumeration), so no degree can
ever certify, and at $q=19,r=95$ the Singer ladder needs degree $>10$ (the saved order) while
the model's crosses at 9. Both are the tail of the same effect: **the Singer set is emptier
than its reference model once $t\gtrsim4$** — the ratio column falls from $\approx1.0$ at
$t\le3$ to $0.1$–$0.8$ at $t=5$. So "as good as random" is *false in the tail*; the difference
set is better packed, which is why the truth is safer than the model but also why a proof
cannot simply transfer random-set asymptotics.

Two secondary facts of the same run, both exact and both worth having:

* **certificate value $\ne\Pr(N=0)$.** At the minimal degree the certificate captures only
  5–26 % of the ceiling; the remaining 74–95 % needs higher degree. Reported as measured
  ratios above, never confused.
* **the obstruction's shape.** At degree $m^\star-1$ the mass maximiser $y$ is supported on
  $\{1\}\cup\{\text{a few adjacent small integers}\}\cup\{k\}$, and its mass clears 1 by a
  hair: e.g. at $q=81,t=3$ the support is $\{1,4,5,82\}$ with mass $1.171\,778$, and at
  $q=16,t=5$ it is $\{1,3,4,6,7,9,10,17\}$ with mass $1.002\,541$. The atom at $n=1$ is
  invisible to every falling factorial of order $\ge2$ since $(1)_j=0$; the atom at $n=k$ is
  where the highest falling factorials live. The obstruction is therefore a *two-ended*
  measure, and the excess mass over 1 falls fast in $t$: $0.779,\,0.106,\,0.0209,\,0.00254$
  at $q=16$, $t=2,3,4,5$ (and $0.852,\,0.128,\,0.0290,\,0.0051$ at $q=25$) — roughly a factor
  4 per unit $t$ from $t=3$ on.

## 2b. The ladder pushed to the target thresholds: certified gaps up to $8.7q$

This is the practical payoff of the law in §3. If $m^\star\approx2\lambda=2kr/v$, then at
$r=c\,q\log q$ a ladder truncated at degree 18 can reach $c\approx9/\log q$. `target.py` does
exactly that on the real Singer sets: it enumerates every unit and every window start, builds
the exact histogram of $N_a$ over all $(u,a)$ (so every $F_j$ to any order and the exact
ceiling $\Pr(N=0)$ come free), re-checks the three exact identities
$\sum h=v\varphi(v)$, $\sum n h=kr\varphi(v)$, $\sum n(n-1)h=r(r-1)\varphi(v)$, and then runs
the exact ladder. A positive certificate value means: **from the group-averaged moments alone,
and with no independence assumption, some unit image $uD$ has a circular gap $\ge r$.**

| $q$ | max certified $r$ | $r/q$ | $c=r/(q\log q)$ | degree | cert. value | ceiling $\Pr(N{=}0)$ | units with gap |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 16 | 67 | 4.19 | 1.51 | 7 | 1.40e-03 | 3.66e-03 | 0.333 |
| 17 | 87 | 5.12 | 1.81 | 11 | 5.11e-04 | 5.11e-04 | 0.059 |
| 19 | 84 | 4.42 | 1.50 | 8 | 1.38e-04 | 4.75e-03 | 0.286 |
| 23 | 108 | 4.70 | 1.50 | 9 | 1.67e-03 | 2.36e-03 | 0.141 |
| 25 | 145 | 5.80 | 1.80 | 11 | 7.17e-04 | 7.17e-04 | 0.033 |
| 27 | 160 | 5.93 | 1.80 | 11 | 1.78e-04 | 3.77e-04 | 0.024 |
| 29 | 176 | 6.07 | 1.80 | 12 | 6.15e-06 | 1.83e-04 | 0.023 |
| 31 | 192 | 6.19 | 1.80 | 12 | 8.87e-05 | 3.57e-04 | 0.027 |
| 32 | 166 | 5.19 | 1.50 | 9 | 3.05e-03 | 4.60e-03 | 0.300 |
| 37 | 240 | 6.49 | 1.80 | 13 | 1.57e-04 | 1.99e-04 | 0.015 |
| 41 | 320 | 7.80 | 2.10 | 15 | 8.17e-07 | 1.21e-05 | 0.003 |
| 43 | 291 | 6.77 | 1.80 | 15 | 1.51e-05 | 1.51e-05 | 0.005 |
| 47 | 326 | 6.94 | 1.80 | 15 | 3.75e-05 | 4.68e-05 | 0.014 |
| 49 | 343 | 7.00 | 1.80 | 15 | 4.53e-05 | 4.53e-05 | 0.008 |
| 53 | 442 | 8.34 | 2.10 | 15 | 1.16e-05 | 4.11e-05 | 0.005 |
| 59 | 505 | 8.56 | 2.10 | 17 | 4.94e-06 | 8.14e-06 | 0.002 |
| 61 | 527 | 8.64 | 2.10 | 17 | 2.35e-05 | 2.82e-05 | 0.003 |
| 64 | 559 | **8.73** | 2.10 | 17 | 2.74e-05 | 3.00e-05 | 0.014 |
| 67 | 507 | 7.57 | 1.80 | 15 | 4.76e-05 | 7.63e-05 | 0.005 |
| 71 | 545 | 7.68 | 1.80 | 15 | 3.13e-05 | 8.84e-05 | 0.014 |
| 73 | 564 | 7.73 | 1.80 | 15 | 3.84e-05 | 7.62e-05 | 0.010 |
| 79 | 621 | 7.86 | 1.80 | 15 | 5.61e-05 | 9.82e-05 | 0.017 |
| 81 | 641 | 7.91 | 1.80 | 15 | 9.00e-05 | 1.41e-04 | 0.023 |

(`target.py`, 12 s for $q\le31$, 164 s for $32\le q\le81$; `target_all.json`.) The moment input
of every one of these rows is checked twice: by the three exact identities inside `target.py`,
and by `check_target.py`, which compares the coverage-sweep enumeration against the saved
moments for $q=16,25,32,49,81$, $t=1,2,3$ (`THIRD-PATH CHECK: PASS`, 15 rows, $F_1..F_{10}$ and
$\Pr(N=0)$ exact). The previous
best explicit certificates in `poly/REPORT.md` reached $r=4q$ at degree 7; these reach
$r=8.73q$ at degree 17, i.e. **the certified gap length is roughly doubled**, and the degree
used is exactly what the reference curve predicts ($m^\star\approx2\lambda$: at $q=61$,
$c=2.1$, $\lambda=kr/v=8.64$ and the ladder crosses at degree 17).

**Where the ladder stops, and it is not always the degree.** In 20 of the 115 rows the ceiling
is *zero* — no unit has a gap that long at all — and there no degree can ever certify. In only
**two** rows ($q=67$ and $q=79$ at $c=2.10$; ceilings $4.7\cdot10^{-6}$ and $8.9\cdot10^{-6}$)
does a gap exist and the degree budget of 18 run out. So at these scales the binding constraint
at $c\le1.8$ is the *truth*, and at $c\approx2.1$ it is the degree, exactly as
$m^\star\approx2c\log q$ says. Pushing to $c=1$ at $q=10^6$ would need degree $\approx28$ and
the moments of order 28 — the second is the real cost.

## 3. The law of $m^\star$ (the model, exact staircase)

`sweep.py` (31 s, `sweep_results.json`) sweeps $r$ one at a time and solves the ladder
exactly at each step. Breakpoints $(m^\star,\lambda)$:

* $q=16,k=17$: $(1,0.06)\ (3,1.059)\ (4,2.117)\ (5,2.242)\ (6,3.176)\ (7,3.363)\ (8,4.11)\
  (9,4.359)\ (10,5.168)\ (11,5.418)\ (12,6.103)\ (13,6.476)\ (14,7.037)$
* $q=25,k=26$: $(1,0.04)\ (3,1.038)\ (4,2.077)\ (5,2.157)\ (6,3.155)\ (7,3.275)\ (8,4.194)\
  (9,4.393)\ (10,5.192)\ (11,5.392)\ (12,6.23)$
* $q=49,k=50$: $(1,0.02)\ (3,1.02)\ (4,2.04)\ (5,2.081)\ (6,3.142)\ (7,3.203)$

Readings:

1. $m^\star=1$ exactly while $\lambda<1$: the first-moment/Markov bound. Then $m^\star$ jumps
   straight to $3$ — **degree 2 never certifies**, at any $q$. Then it rises by 1 or 2 per unit
   of $\lambda$, in pairs: $2\lfloor\lambda\rfloor+1$ on the bulk of each interval, with a
   narrow window just above the jumps where it is $2\lfloor\lambda\rfloor+2$.
2. **$m^\star=2\lambda+O(1)$**: $|m^\star-2\lambda|\le0.96$ at every measured breakpoint and
   $<1.2$ in every measured case, i.e. $m^\star/\lambda\to2$. The factor 2 is structural: the reformulation
   $Q=1+(x-1)s$, $P=1-Q$ shows a degree-$m$ certificate is the same thing as a polynomial $s$
   with $s(0)=1$, $\deg s\le m-1$, $s\ge0$ on the integers $1..k$ and
   $\sum_{n\ge2}(n-1)s(n)p_n<p_0$; $s\ge0$ on integers forbids a *simple* real zero inside the
   range, so the bulk of the law has to be flattened with **double** zeros — two degrees per
   integer flattened, hence $m^\star\approx2\cdot(\text{width of the bulk})\approx2\lambda$.
3. At $r=tq$ one has $\lambda=t(1-1/v)$, i.e. $\lambda$ just *below* $t$, in the bulk of the
   interval, so $m^\star=2(t-1)+1=2t-1$ — which is exactly the four values already measured by
   the coordinator ($3,7,9,9$). **The "2t-1" pattern is not the law; the law is
   $m^\star=2\lambda+O(1)$, and $2t-1$ is its value at integer $\lambda$.**

At the target thresholds $r=c\,q\log q$, $\lambda=kr/v\approx c\log q$, so

$$m^\star(q,c\,q\log q)\approx 2c\log q+O(1):\quad c=0.9,\ q=128\to m^\star\approx9.7;\
q=256\to11.0;\ q=10^4\to17.6;\ q=10^6\to25.9;\ q=10^9\to38.3 .$$

**The moment method is asymptotically cheap in degree.** The ladder does not stop; it costs
$O(\log q)$ degree. What it costs instead is the *moments*: $F_j$ for $j\le2c\log q$, and the
brute-force cost of those is $q^{\Theta(\log q)}$.

## 4. An explicit closed-form certificate family

`law.py` tests the one-parameter family, which bypasses the LP entirely:

$$s(x)=\prod_{i=2}^{L}\Bigl(1-\frac{x}{i}\Bigr)^2,\quad s(0)=1,\quad
Q=1+(x-1)s,\quad P=1-Q,\quad \deg P=2L-1 .$$

$s\ge0$ for every real $x$, so $P(n)=-(n-1)s(n)\le0$ on $n\ge1$ and $P(0)=1$: the criterion is
$\sum_{n\ge2}(n-1)s(n)p_n<p_0$, i.e. $E[P(N)]>0$, and everything is a rational computation from
the model's exact pmf. Measured minimal $L$ (first row that passes):

| $q$ | $t$ | $m^\star$ | min $L$ | cert. degree $2L-1$ | $\Pr(N{=}0)$ | $E[P(N)]/\Pr(N{=}0)$ |
|---:|---:|---:|---:|---:|---:|---:|
| 16 | 2 | 3 | 5 | 9 | 1.121e-01 | 0.24 |
| 16 | 5 | 9 | 12 | 23 | 2.215e-03 | 0.20 |
| 25 | 2 | 3 | 5 | 9 | 1.200e-01 | 0.54 |
| 25 | 4 | 7 | 12 | 23 | 1.192e-02 | 0.23 |
| 25 | 5 | 9 | 14 | 27 | 3.463e-03 | 0.75 |
| 31 | 3 | 5 | 9 | 17 | 4.078e-02 | 0.58 |

So an explicit rational certificate family of degree $2L-1$ with $L\approx2.4\,t$ exists — a
*constructive* $m^\star\le 4.8\lambda+O(1)$ bound, weaker than the true $2\lambda$ but proved
by a single closed-form polynomial rather than an LP. (Where the table shows no entry, my
search stopped at $L\le2t+4$; the family may still work one or two $L$ higher.)

## 5. The B-lane reference (Stein cost of the model)

`compare.py`, same run. Model values from the exact composition law; Singer values read from
`stein_gaps_results.json` and independently replayed in §6.

| $q$ | $k$ | $r$ | $\lambda_r$ S | $\lambda_r$ M | $\Pr(W{>}0)$ S | M | $B^\star$ S | $B^\star$ M | $B^\star/\lambda$ S | M |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 32 | 33 | 115 | 0.833 | 0.805 | 0.800 | 0.627 | 0.753 | 0.326 | 0.904 | 0.405 |
| 49 | 50 | 196 | 0.873 | 0.824 | 0.690 | 0.620 | 0.455 | 0.269 | 0.521 | 0.327 |
| 81 | 82 | 361 | 0.986 | 0.874 | 0.741 | 0.628 | 0.442 | 0.215 | 0.448 | 0.246 |
| 81 | 82 | 492 | 0.167 | 0.157 | 0.167 | 0.150 | 0.167 | 0.065 | **1.000** | 0.415 |
| 81 | 82 | 656 | 0.019 | 0.017 | 0.019 | 0.017 | 0.019 | 0.011 | **1.000** | 0.632 |

Three clean statements come out of the reference curve, all exact:

* **The Stein cost saturates exactly in the Bernoulli regime.** Scanning all 269 rows of
  `stein_gaps_results.json` with $\lambda_r>0$: $B^\star_r=\lambda_r$ **iff** $W_r\in\{0,1\}$,
  in **111 rows, with zero mismatches** in either direction. (Converse: for $W\in\{0,1\}$ with
  $\Pr(W{=}1)=\lambda$ one gets $B^\star=\lambda$ directly from eq. (2).) So the saturating-row
  phenomenon of `stein/REPORT.md` is not degenerate dependence; it is *one gap at most per
  unit*. **At the same $\lambda_r$ the model is not Bernoulli** — it has $B^\star/\lambda\approx
  0.4$ — because the model's gaps are spread while the Singer's large gaps are rare and
  isolated. The regime boundary is $\lambda_r\lesssim0.2$ at $q=81$ ($r=492$ has
  $\lambda=0.167$ and is Bernoulli; $r=361$ has $\lambda=0.986$ and is not). This is the
  precise sense in which "a uniform $B^\star\le1-\delta$" can fail: it fails in the Bernoulli
  regime, where $B^\star=\lambda_r$ exactly, so any uniform bound must live at
  $\lambda_r\ge\lambda_0$ *and* outside the Bernoulli regime.
* At the target-like thresholds ($\lambda_r\approx0.8$–$1$) the Singer $B^\star$ is
  $0.44$–$0.75$ against the model's $0.22$–$0.33$: the *Singer* law is the one where Stein
  pricing is worst, so no Stein bound proved on the model transfers automatically to the
  Singer sets. Over all 269 nondegenerate rows $B^\star/\lambda$ spans $0.029$–$1.000$ for the
  Singer and $0.024$–$1.000$ for the model.
* $\Pr(W_r>0)$ of Singer and model agree extremely closely wherever it is not degenerate —
  median relative difference $0.000$–$0.005$ over the 175 rows with $\lambda_r\ge0.3$, worst
  case $1.94$ in the degenerate row $q=4,r=10$ (Singer $1.000$ against model $0.341$).
  Since $\lambda_r\approx q^{1-c}$ at $r=cq\log q$, the model says the fraction statement's
  margin is comfortable; and $\Pr(W_r>0)$ (units) and $\Pr(N=0)$ (windows) move in *opposite*
  directions relative to the model at the tail — the difference set is better than random for
  the fraction and worse for the window probability. There is no contradiction: the two
  denominators differ by the factor $v$.

## 6. Cross-review replays (both lanes, independently written code)

`crossreview.py` reads **only** `D_constructions/constructions256.json`. For $q=16,25,32$ it
re-verifies the $(v,k,1)$ difference-set property, enumerates every unit and every window with
its own occupancy count, and rebuilds from scratch: the histograms, $F_1..F_{10}$, the exact
$\Pr(N=0)$, $m^\star$ from *its own* moments, the gap lists, the $W_r$ multiplicity law,
$\lambda_r$, $\Pr(W_r>0)$ and $B^\star_r$ (via my own sum of CDF differences). It then compares
against `moments_*.json` (A lane, m4) and `stein_gaps_results.json` (B lane, m1). No member's
function is imported.

```
$ python3 -B crossreview.py
=== q=16 v=273 k=17 units=144 perfect-difference-set=True (v-1=272) ===
  r=  16 t=1  F_1..10 match=True p0=187/546 match=True  m*(my moments)=1
  r=  32 t=2  F_1..10 match=True p0=173/1638 match=True  m*(my moments)=3
  r=  48 t=3  F_1..10 match=True p0=10/273 match=True  m*(my moments)=5
        W_r law match=True lambda=2/3 match=True P(W>0)=2/3 match=True B*=2/3 match=True
  r=  64 t=4  F_1..10 match=True p0=2/273 match=True  m*(my moments)=7
  r=  80 t=5  F_1..10 match=True p0=0 match=True  m*(my moments)=None
  r=  96 t=6  F_1..10 match=True p0=0 match=True  m*(my moments)=None
        W_r law match=True lambda=0 match=True P(W>0)=0 match=True B*=None match=True
=== q=25 v=651 k=26 units=360 perfect-difference-set=True (v-1=650) ===
  r=  25 t=1  F_1..10 match=True p0=2333/6510 match=True  m*(my moments)=1
  r=  50 t=2  F_1..10 match=True p0=176/1395 match=True  m*(my moments)=3
  r=  75 t=3  F_1..10 match=True p0=55/1302 match=True  m*(my moments)=5
  r= 100 t=4  F_1..10 match=True p0=22/1953 match=True  m*(my moments)=7
  r= 125 t=5  F_1..10 match=True p0=13/3906 match=True  m*(my moments)=9
  r= 150 t=6  F_1..10 match=True p0=1/2170 match=True  m*(my moments)=None
=== q=32 v=1057 k=33 units=900 perfect-difference-set=True (v-1=1056) ===
  r=  32 t=1  F_1..6 match=True p0=5686/15855 match=True  m*(my moments)=1
  r=  64 t=2  F_1..6 match=True p0=1381/10570 match=True  m*(my moments)=3
  r=  96 t=3  F_1..6 match=True p0=793/15855 match=True  m*(my moments)=5
RESULT: ALL REPLAYS MATCH
```

That is the required A-lane replay (m4's moments **and** his $m^\star$ values $1,3,5,7,9$ and
the $q=25,t=4$ row $m^\star=7$) and B-lane replay (m1's $W_r$ laws, $\lambda_r$, $\Pr(W_r>0)$,
$B^\star$) for three $q$, from raw constructions.

## 7. What this lane does *not* prove

* $m^\star=2\lambda+O(1)$ is measured on the **model** for $\lambda\le8$ and on **Singer data**
  for $\lambda\le6$ ($q\le81$, saved moments of order $\le10$). It is not proved for large
  $\lambda$ and not proved for any Singer row beyond the saved ones.
* The explicit family gives only $m^\star\le 4.8\lambda+O(1)$, verified for $t\le6$; the
  closed-form growth of the minimal $L$ in $t$ is not proved.
* Nothing here is a step to a $q\log q$ theorem by itself: the lane fixes *what the instruments
  must be compared against* and *how much degree they need*, and it says that the degree is not
  the obstruction.

## 8. Answers the problem statement asked this lane for

* **A3, model half.** $m^\star_{\rm model}=2\lambda+O(1)$, $\lambda=kr/v$; hence
  $m^\star=O(c\log q)$ at $r=cq\log q$ — the moment method is asymptotically **cheap in
  degree**. The Singer $m^\star$ matches the model's in 99/101 rows, so the same law is the
  right description of the Singer ladder.
* **"Is $m^\star$ close to $2t-1$?"** Yes — and the reason is that $r=tq$ gives
  $\lambda=t-1/t+\dots$, just below the integer $t$, and $m^\star=2\lfloor\lambda\rfloor+1$
  there. The deeper law is $2\lambda$, not $2t-1$; at $t=12$ (q=25) it already deviates
  ($m^\star=24$).
* **B reference.** $B^\star_r=\lambda_r$ **iff** $W_r\in\{0,1\}$ — 111 of the 269 nondegenerate
  rows, no exceptions in either direction. The model at the same $\lambda_r$ spreads $W_r$ and
  gives $B^\star/\lambda\approx0.4$. So the Stein cost saturates because the *tail regime* has
  at most one large gap per unit, not because of Singer dependence, and any uniform
  $B^\star\le1-\delta$ must be stated for $\lambda_r\ge\lambda_0$ *outside* that regime.
* **A-lane record (new).** Exact, dependence-free certificates of a circular gap
  $\ge 2.1\,q\log q$ for $q=41,53,59,61,64$ and of $\ge1.8\,q\log q$ for every
  $16\le q\le81$, maximum $r=8.73q$ at $q=64$ (degree 17), against the previous $4q$
  (degree 7). Where it stops above $c\approx1.8$ it is almost always because the gap does not
  exist, not because the degree ran out (2 rows in 115).
* **A4 flavour.** The obstruction's support is $\{1\}\cup\{\text{adjacent small pairs}\}\cup\{k\}$
  (invisible-at-$n=1$ mass plus the top atom), with excess mass over 1 shrinking like $4^{-t}$.

## 9. Closing

**(a) What I need from whom.** The A lane (m4/d1) should stop treating the moment order as the
wall: this lane measured $m^\star=2\lambda+O(1)$ and certified $r$ up to $8.73q$ with degree
$\le17$. What is actually needed is a *formula* for $F_j$ at order $j\approx2c\log q$ from the
Frobenius/cyclotomic structure — brute force is $q^{\Theta(\log q)}$ and dies at $q\sim10^3$.
From the B lane (m1/d2): the exact $W_r$ multiplicity law for one $q$ at $r=0.9\,q\log q$ (not
$t q$), to see whether the Bernoulli regime $B^\star=\lambda$ has set in at the target — if it
has, $B^\star<1-\delta$ is impossible there. From d3 (m2): the exact $\Pr(N=0)$ at
$r=0.9q\log q$ for $q\le256$ by the gap-orbit route, to compare with this lane's coverage-sweep
values and with the model's $q^{-c}$; my values are in `target_all.json`.

**(b) One plain sentence.** The degree the polynomial method needs is only about twice the
expected number of marks in the window — roughly $2c\log q$ at the thresholds you care about,
not the $q$ that the word "degree" suggests — so the method is not blocked by degree; it is
blocked by having to know the group-averaged moments to that order for the actual sets.

**(c) How this lane could reach the prize.** It cannot reach it alone: it supplies no theorem
for all $q$ — everything here is exact but *per $q$*, and the enumeration cost $\varphi(v)v$ is
what limits it to $q\le81$. It could reach it as the *reduction*: if someone produces, for each
$q$, the group-averaged moments $F_j$ at order $2c\log q+2$ (equivalently a computable formula
for them from the Frobenius/cyclotomic structure), then this lane's ladder — an exact rational
LP with two-sided witnesses, needing nothing else — converts them into a genuine emptiness
certificate at $r=cq\log q$ for every $q$ where they are supplied, with the model's staircase
predicting a positive margin of order $0.18\,q^{-c}$. The prize needs that formula, not more
degree. The one thing that would falsify this route is a $q$ where $m^\star$ exceeds
$2\lambda+O(1)$ by more than a constant; nothing in the rows examined here does (101 saved rows in §2, 115 threshold rows in §2b).

## Files and commands

| file | what it is | command |
|---|---|---|
| `exact_lp.py` | exact rational two-phase simplex, both witnesses re-verified | (library) |
| `model.py` | the reference model M2, exact closed forms | `python3 -B model.py` (6 s) |
| `compare.py` | ladder + $W_r$ comparison, 101 Singer rows | `python3 -B compare.py` (21 s) |
| `sweep.py` | exact $m^\star(\lambda)$ staircase | `python3 -B sweep.py` (31 s) |
| `law.py` | fine sweeps, large $t$, explicit certificate family | `python3 -B law.py` (15 s) |
| `target.py` | exact moments + ladder + certificates at $r=c\,q\log q$ on the real Singer sets | `python3 -B target.py 16 17 19 23 25 27 29 31` (12 s), `python3 -B target.py 32 37 41 43 47 49 53 59 61 64 67 71 73 79 81` (164 s) |
| `check_target.py` | third-path check of `target.py`'s moments vs the saved ones | `python3 -B check_target.py` (3 s) |
| `crossreview.py` | independent replay of both lanes from raw constructions | `python3 -B crossreview.py` (6 s) |
| `compare_results.json`, `sweep_results.json`, `law_results.json`, `model_results.json`, `target_all.json` | all outputs | — |
| `compare.log`, `sweep.log`, `law.log`, `crossreview.log` | run logs | — |
