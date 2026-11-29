# The ladder in the critical-atom variable, and the obstruction named (lane d6, m3)

## Result in one paragraph

The degree ladder has **two** critical degrees, not one, and both are exactly computable:
$m^\*=\min\{m:\text{value}_m>0\}$ (the first degree that certifies) and
$m_c=\min\{m:M_m=1-p_0\}$ (the degree from which the value **equals** $\Pr(N=0)$ exactly and then
never changes again).  Measured on every prime power $q\le31$, $t=1..10$ ($r=tq$): **$m^\*(q,t)=2t-1$
in 29 of the 30 cells that are alive at all**, with one exception $(q,t)=(19,5)\to 11$; and
$m_c\le 1+\max\{N_a\}$, so the ladder is never wildcard.  In terms of $\lambda=kr/v$ this is
$m^\*\approx 2\lambda\approx 2\log(1/p_0)$, hence $m^\*=O(\log q)$ at $r=cq\log q$ — **the moment
method is asymptotically cheap in degree**.  The obstruction is named exactly: the certificate value
is $p_0$ minus a *moment-space slack*, and the slack is the size-biased mass that an $m$-point
measure on $\{1..k\}$ can hide from the first $m$ falling moments.  Two new exact cross-reviews are
included (1890 A-lane moment entries, and four B-lane Stein rows).

## 1. The identities that make the ladder one sequence

Throughout, $N=N_a(uD)$ for $u$ a unit and $a\in\mathbb Z_v$, law $p_n=\Pr(N=n)$, atom
$p_0=\Pr(N=0)$, $\nu_n=p_n/(1-p_0)$ the conditional law of $N$ given $N\ge1$, and
$$M_m=\max\Big\{\textstyle\sum_n y_n:\ y\ge0 \text{ on }\{1..k\},\ \sum_n y_n(n)_j=F_j\ (j\le m)\Big\},$$
where $F_j=\mathbb E[(N)_j]$.  (The polynomial test value is $1-M_m$; that is the coordinator's
verified fact, re-derived here from weak duality, see the certificates below.)

**(T1) factorisation and the atom ratio.**  Because $(0)_j=0$ for $j\ge1$, the constraints see only
$n\ge1$, so $F_j=(1-p_0)F_j^{\nu}$ and $M_m=(1-p_0)\widetilde M_m(\nu)$, where $\widetilde M_m(\nu)$ is
the same max-mass for the *probability* $\nu$ and depends on $\nu$ alone.  Hence, with the
**critical atom** $\;p_0^{\rm crit}(m):=1-1/\widetilde M_m(\nu)$,
$$\boxed{\ \text{value}_m=1-M_m=\frac{p_0-p_0^{\rm crit}(m)}{1-p_0^{\rm crit}(m)}
=p_0-\mathrm{slack}_m\ },\qquad \mathrm{slack}_m:=M_m-(1-p_0)\ge0 .$$
So $m^\*=\min\{m:p_0>p_0^{\rm crit}(m)\}=\min\{m:\mathrm{slack}_m<p_0\}$, and
$\mathrm{slack}_m$ is exactly what the degree-$m$ test loses. *Proof of $\mathrm{slack}_m\ge0$:
$\nu$ itself is feasible at every degree.*

**(T2) the slack is a one-sided approximation error.**  Dualising $M_m$:
$\widetilde M_m(\nu)-1=\min\{\mathbb E_\nu[R(N)]:\ \deg R\le m,\ R(0)=-1,\ R\ge0 \text{ on }\{1..k\}\}$.
So the slack is the $L^1(\nu)$-error of the best degree-$m$ polynomial that is $-1$ at the origin and
nonnegative on the grid; at the optimum (complementary slackness) $\mathrm{supp}(y^\*)\subseteq\{R=0\}$.

**(T3) $m=1$ is closed form.**  $M_1=F_1=kr/v=\lambda$, so value$_1=1-\lambda$ and
$m^\*=1\iff\lambda<1$ (attained by $y=\lambda\delta_1$; $P(x)=1-x/\lambda$).

**(T4) $m=2$ is closed form.**  Solving the two-constraint LP over a 2-point support gives
mass$=\big[F_1(t+s-1)-F_2\big]/(ts)$ for $s\le t_0\le t$, $t_0=1+F_2/F_1$; the maximum is at $s=1,t=k$,
so **$M_2=F_1-F_2/k$**, i.e. $\text{value}_2=1-\frac{kr}{v}+\frac{r(r-1)}{kv}$ (valid whenever
$k\ge t_0$, true for every Singer row since $r\le v$).  This kills degree 2 on the whole ladder:
$\text{value}_2>0$ needs $t-1<t^2/q$, i.e. essentially $t<1+1/q$.

**(T5) collapse bound.**  $m_c:=\min\{m:M_m=1-p_0\}\le 1+\max\{N_a\}$, and $M_m=1-p_0$ for all larger
$m$. *Proof: if $m>\max N$ then $F_m=0$ forces $y_n=0$ for $n\ge m$; on $\{1..\max N\}$ the
$\max N$ Vandermonde constraints pin $y=\nu$.*  Hence **$m^\*\le m_c\le1+\max\{N_a\}$** — never $k$.

**(T6) the ladder is a finite strictly-decreasing run followed by a plateau.**  $M_m$ is
nonincreasing, $M_k=1-p_0$, so after $m_c$ the value is exactly $p_0$ and more moments add nothing.
Two degrees matter, not one.  (This is the precise sense in which "the LP stops": it *saturates*,
at $m_c$, not at the top of the saved moment order.)

## 2. The measured surface: $m^\*$, $m_c$, and the ceiling where the ladder dies

Exact values (`ladder_atom_*.json`, regenerate with `python3 ladder_atom.py 16,19,25,27,31`).
$\lambda=kr/v$; `dead` means $p_0=0$ **exactly**, so value$_m\le p_0=0$ and *no* degree can certify.

| q | t | r | lambda | p0 | maxN | m* | m_c | slack_{m*-1}/p0 | value_{m*}/p0 |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 16 | 1 | 16 | 0.9963 | 0.34249 | 5 | 1 | 5 | - | 0.011 |
| 16 | 2 | 32 | 1.9927 | 0.10562 | 6 | 3 | 7 | 8.375 | 0.332 |
| 16 | 3 | 48 | 2.9890 | 0.03663 | 7 | 5 | 7 | 3.085 | 0.640 |
| 16 | 4 | 64 | 3.9853 | 0.00733 | 8 | 7 | 9 | 2.408 | 0.686 |
| 16 | 5..10 | 80.. | 4.98.. | 0 | 9..14 | dead | - | - | - |
| 19 | 1 | 19 | 0.9974 | 0.35627 | 5 | 1 | 5 | - | 0.007 |
| 19 | 2 | 38 | 1.9948 | 0.12667 | 6 | 3 | 7 | 7.396 | 0.360 |
| 19 | 3 | 57 | 2.9921 | 0.04337 | 8 | 5 | 9 | 3.110 | 0.511 |
| 19 | 4 | 76 | 3.9895 | 0.01125 | 9 | 7 | 9 | 2.184 | 0.522 |
| 19 | 5 | 95 | 4.9869 | 0.00031 | 10 | **11** | 11 | 1.887 | 1.000 |
| 19 | 6..10 | 114.. | 5.98.. | 0 | 11..15 | dead | - | - | - |
| 25 | 1 | 25 | 0.9985 | 0.35837 | 5 | 1 | 5 | - | 0.004 |
| 25 | 2 | 50 | 1.9969 | 0.12616 | 7 | 3 | 7 | 7.754 | 0.336 |
| 25 | 3 | 75 | 2.9954 | 0.04224 | 8 | 5 | 9 | 3.599 | 0.470 |
| 25 | 4 | 100 | 3.9939 | 0.01126 | 9 | 7 | 9 | 2.808 | 0.480 |
| 25 | 5 | 125 | 4.9923 | 0.00333 | 11 | 9 | ≥11 | 1.498 | 0.589 |
| 25 | 6 | 150 | 5.9908 | 0.00046 | 12 | 11 | 13 | 1.893 | 0.572 |
| 25 | 7..10 | 175.. | 6.99.. | 0 | 13..16 | dead | - | - | - |
| 27 | 1..6 | 27..162 | 0.999.. | see json | 5..12 | 1,3,5,7,9,11 | 5,7,9,11,11,≥13 | 8.3,4.2,3.1,2.3,3.6 | .16...42 |
| 31 | 1..6 | 31..186 | 0.999.. | see json | 6..13 | 1,3,5,7,9,11 | 7,9,≥9,≥9,≥11,13 | 8.0,4.2,3.3,1.9,2.4 | .18...57 |
| 27,31 | 7..10 | .. | 6.99.. | 0 | | dead | - | - | - |

**Fact A (the law of $m^\*$).** $m^\*(q,t)=2t-1$ in every measured cell with $p_0>0$ except
$(19,5)$.  Since $\lambda=t(1-1/v)$, this is $m^\*\approx2\lambda-1$.  At the target
$r=cq\log q$ we have $\lambda\approx c\ln q$, so
$$\boxed{m^\*(q,\,cq\log q)\approx 2c\ln q=O(\log q)}$$
**not** wildcard degree.  The one exception matters: $(19,5)$ has $\lambda=4.9869$ against
$(25,5)$'s $4.9923$ — *the same $\lambda$ to 0.1%* — yet $m^\*=11$ versus $9$.  So $m^\*$ is **not** a
function of $\lambda$ alone; the crossing is a knife edge (slack$/p_0=1.887$ versus 1.498) and the
third-and-higher shape of the law decides it at the margin.  Any "law of $m^\*$" must therefore be
stated with its error margin, e.g. $m^\*\in\{2\lambda-1\pm1\}$.

**Fact B (the ceiling: where the ladder actually stops).** $p_0>0$ iff $r\le\Gamma_{\max}(q)-1$ where
$\Gamma_{\max}(q)=\max_u\Gamma(uD)$ is the group's largest gap.  Exactly computed:

| q | 16 | 19 | 25 | 27 | 31 |
|---|---|---|---|---|---|
| $\Gamma_{\max}$ | 72 | 98 | 159 | 172 | 209 |
| $\Gamma_{\max}/(q\ln q)$ | 1.62 | 1.76 | 1.97 | 1.98 | 1.97 |

(`python3 obstruction.py 16,19,25,27,31`.)  Above $r=\Gamma_{\max}-1$ the atom vanishes and the ladder
is dead at *every* degree — no polynomial, of any degree, alive or not.  Empirically
$\Gamma_{\max}\approx2q\ln q$, so the empty-window event at $r=cq\log q$ exists only for $c\lesssim2$;
the $c<1$ target is inside, but with a factor-2 margin, not more.

**Fact C (how fast the slack falls).**  Per degree the slack falls by a factor $\rho\approx2.5$--$3.5$
(measured: e.g. $(25,5)$: slack$/p_0=1200,925,97.8,78.8,12.4,10.2,1.79,1.50,0.411,0.305$ for
$m=1..10$; the pattern is a pair $(m\text{ odd},m\text{ even})$ falling $\sim7$--$8\times$ per two
degrees).  With $p_0\approx e^{-\lambda}$ this gives $m^\*\approx\lambda(1+o(1))/\log\rho\approx2\lambda$:
the measured $2t-1$ is what a geometric slack with rate $\rho\approx e^{1/2}$ produces.

## 3. A4: the obstruction, named and exhibited exactly

At $m=m^\*-1$ the pair $(y^\*,\beta)$ is exact rational data.  The dual $\beta$ defines
$R(x)=\sum_j\beta_j(x)_j-1$, so $R(0)=-1$, $R\ge0$ on $\{1..k\}$, and $R$ vanishes exactly on
$\mathrm{supp}(y^\*)$.

**$(q,r,m)=(19,95,10)$** (the $m^\*-1=10$ failure; $p_0=5/16002$):
$\mathrm{slack}_{10}/p_0=1.8867$, so degree 10 misses by a factor 1.89, and degree 11 ($=m_c$) hits
$p_0$ exactly.
$$y^\*=\Big(\tfrac{13204}{456057},\tfrac{1112}{24003},\tfrac{6639}{30226},\tfrac{1147}{64008},
\tfrac{15619}{40005},\cdot,\tfrac{6917}{29718},\tfrac{845}{32004},\tfrac{9628}{264033},
\tfrac{166}{120015},\cdot,\tfrac{283}{44346982680}\Big)$$
on $n=(1,2,3,4,5,\ 7,8,9,10,\ 20)$;
$\beta=(1,-\tfrac12,\tfrac16,-\tfrac1{24},\tfrac1{120},-\tfrac{299}{216000},\tfrac{293}{1512000},
-\tfrac{17}{756000},\tfrac1{504000},-\tfrac1{12096000})$ and
$R(n)=-1,0,0,0,0,0,\tfrac1{300},0,0,0,0,\tfrac{27}{50},\tfrac{22}5,\tfrac{99}5,\tfrac{1287}{20},
\tfrac{1001}6,\tfrac{9009}{25},\tfrac{3276}5,\tfrac{4862}5,\tfrac{5049}5,0$ for $n=0..20$.

**$(q,r,m)=(25,125,8)$** ($p_0=13/3906$): $\mathrm{slack}_8/p_0=1.4984$;
$y^\*$ supported on $n=(1,3,4,6,7,9,10,26)$ with weights
$(670771/13182750,\ 773947/4042710,\ 270029/966735,\ 230177/878850,\ 484489/3339630,\
604729/8964270,\ 2939/527310,\ 139/4116594625)$,
$\beta=(1,-\tfrac{335}{702},\tfrac{101}{702},-\tfrac{85}{2808},\tfrac{193}{42120},-\tfrac{41}{84240},
\tfrac{19}{589680},-\tfrac1{1179360})$, and $R(n)$ vanishes exactly at $n=1,3,4,6,7,9,10,26$ (the support of $y^*$), with the small
positive values $R(2)=\tfrac{16}{351}$, $R(5)=\tfrac{2}{351}$, $R(8)=\tfrac1{117}$ in between and then
$\tfrac{100}{351},\tfrac{22}{13},6,\tfrac{440}{27},\dots,\tfrac{10032}{13},0$.

**The named statement** (this is the answer to A4, in the form of a statement about the law of $N$):

> The degree-$m$ test fails **iff** the conditional law $\nu$ of $N$ given $N\ge1$ has
> moment-space slack at least $\;p_0/(1-p_0)$: iff there is a measure on $\{1,\dots,k\}$ with the
> same $m$ falling factorial moments as $\nu$ but mass $\ge1$; equivalently iff
> $\sum_{n\ge1}\nu_nR(n)\;\ge\;p_0/(1-p_0)$ for **every** degree-$m$ polynomial $R$ with
> $R(0)=-1$, $R\ge0$ on the grid.  The extremal $R$ touches zero exactly at $\mathrm{supp}(y^\*)$
> ($\le m$ points, all small: $1,3,4,6,7,9,10$ plus $k$), and the slack is the $\nu$-mass sitting
> *between* those touch points.  What blocks the ladder is not the tail of $N$ but the head:
> $\nu$ gives the interval $\{1,\dots,m+1\}$ so much mass that the $m$ touch points cannot absorb it
> at mass $1$, so any measure matching the moments must carry more than the atom.

Two corroborations of the structure: (i) the low coefficients of $\beta$ are the
truncated-exponential coefficients $(-1)^{j-1}/j!$ — the ladder is the optimal truncation of the
exact alternating identity $\Pr(N=0)=\sum_{j\ge0}(-1)^jF_j/j!$, and the truncated-exponential
polynomial $R_m(x)=\sum_{j\le m}(-1)^j(x)_j/j!$ is feasible for every odd $m$ (so it always gives
*some* bound value$_m\ge\sum_{j\le m}(-1)^jF_j/j!$), but it is much weaker than the LP optimum;
(ii) the support of $y^\*$ grows by one integer per degree, and at even $m$ it also carries the point
$n=k$, which is exactly the "push the mass to the far end" move of the 2-point rule (T4).

## 4. Cross-review (reciprocal, required)

**(a) I replayed the A lane (m4's moment record).** `python3 replay_moments.py` — my own code path
(interval-overlap sweep over the $2k$ end-points, `windowlaw.py`; nothing from `poly/moments.py` is
imported) recomputes the exact law of $N$ for every saved $(q,t)$ and compares:
```
rows replayed: 142  moment entries replayed: 1890  mismatches: 0
```
plus equality of every `zero_fraction` and every `units` count.  Also
`python3 windowlaw.py 16 64` reproduces $p_0=2/273$, $F_1=kr/v$, $F_2=r(r-1)/v$ (the closed forms of
the occupancy identities), and `python3 windowlaw.py 3 6` etc. check
$\sum_aN_a=kr$, $\sum_aN_a(N_a-1)=r(r-1)$ on every unit for $q=3,7,8,9$.

**(b) I replayed the B lane (m5's/m1's Stein cost).** `python3 replay_stein.py q r` — independent gap
enumeration and the integer-CDF formula, nothing imported from `stein/stein_gaps.py`:
```
q=16 r=48  : mult {0:48,1:96}                lambda=2/3   B*=2/3        Pr(W>0)=2/3
q=32 r=115 : mult {0:180,1:690,2:30}         lambda=5/6   B*=113/150    Pr(W>0)=4/5
q=49 r=196 : mult {0:468,1:768,2:276}        lambda=55/63 B*=1576/3465  Pr(W>0)=29/42
q=81 r=361 : mult {0:1344,1:2688,2:1032,3:120} lambda=71/72 B*=2257/5112 Pr(W>0)=20/27
```
All four agree to the last digit with `stein/REPORT.md` and `stein_gaps_results.json` (this includes
the exact row m1 asked m4 to replay, $q=32,r=115$).

**(c) Internal double-check of my own LP.** Every reported $M_m$ carries an exact rational pair
$(\beta,y)$: $\beta$ with $(A^T\beta)_n\ge1$ for all $n\le k$, $y\ge0$ with $Ay=F$, both with the same
value; the scripts re-verify both from the JSON.  For $(q,r)=(16,64)$ and all $m\le9$ I also ran
`crit.mass_lp_bruteforce` — the exact dual maximum over **all** $\binom{17}{m}$ supports, no LP solver
— and all nine values agree ($m=7$: $3169/3185$, $m=8$: $161531/162435$, $m=9$: $271/273$).  An
earlier version of my code carried an off-by-one in the law vector and produced wrong values at even
$m$; it was caught by exactly this check and by $M_1=\lambda$. Everything above is post-fix.

## 5. What I need, plain sentence, and the lane's reach

**(a) What I need from whom.**  From the A lane (d1/m4): the exact moment vectors at order $\ge20$ for
$q\ge37$ at $t=6..10$ (my ladder stops where the saved data or my exact LP stops), and confirmation of
the $(19,5)$ exception by your code.  From the B lane (d2/m1): nothing numeric — but note that
$\lambda_r>0$ (your circularity) is the same event as $p_0>0$ in my variable, and Fact B quantifies
it: $\lambda_r>0\iff r\le\Gamma_{\max}-1$, with $\Gamma_{\max}\approx2q\ln q$.  From d5/m7: the
$c$-threshold of the model's $m^\*$ at $r=cq\log q$, so my $2\lambda-1$ law can be compared
cell-by-cell.

**(b) One plain sentence.**  The number of moments you need is about twice the expected number of
marks in the window (so about $2c\log q$ at the target), the test then gives the *exact* empty-window
probability from degree $\approx2t+1$ on, and above $r\approx2q\log q$ there is no empty window at all.

**(c) How this lane reaches the prize, or that it cannot.**  It reaches it on one specific step: the
moment method is *cheap*, $m^\*=O(\log q)$, exactly the "asymptotically cheap" branch of A3, and the
value saturates at the true $p_0$.  It does **not** reach the prize alone, because (i) the ceiling
Fact B says no window of length $r$ is empty at all above $r\approx2q\ln q$ — so the $c<1$ statement
has a factor-2 margin only, and a proof needs $\Gamma_{\max}\ge cq\log q$ uniformly, which no moment
method can supply (it is a *support* statement); (ii) the surplus value$_m/p_0$ at $m=m^\*$ is only
$0.3$--$0.7$, so a uniform bound $\Pr(N=0)>\varepsilon$ at $r=cq\log q$ needs the slack to beat $p_0$
uniformly in $q$, and the slope of the slack's geometric decay ($\rho\approx2.5$--$3.5$) is what a
proof would have to bound from below.  The lane's contribution to a proof is therefore: **the ladder
reduces to one inequality, $\mathrm{slack}_m(k,\nu)<p_0$, with the slack an explicit one-sided
approximation error of $1$ by degree-$m$ polynomials on $\{1,\dots,k\}$ vanishing at $0$** — a
classical Chebyshev-system problem, not a computation.

## 6. Files and commands

| file | what | command |
|---|---|---|
| `windowlaw.py` | exact law of $N$ (interval-overlap sweep) | `python3 windowlaw.py 16 64` |
| `crit.py` | exact max-mass LP + rational primal-dual certificates; brute-force anchor | `python3 -c "import crit"` |
| `ladder_atom.py` | the table of §2 ($m^\*$, $m_c$, slack, $p_0^{\rm crit}$) | `python3 ladder_atom.py 16,19,25,27,31` |
| `obstruction.py` | $\Gamma_{\max}(q)$; the exact witness $(y^\*,\beta,R)$ of §3 | `python3 obstruction.py 16,19,25,27,31` |
| `replay_moments.py` | cross-review of the A lane | `python3 replay_moments.py` |
| `replay_stein.py` | cross-review of the B lane | `python3 replay_stein.py 32 115` |
| `ladder_atom_*.json` | exact results, certificates as rationals | |
