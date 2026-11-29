# B-lane: the Stein cost is the Fano deficit

## The result in one line

For the Singer gap count $W_r=\#\{i:g_i\ge r\}$ over the full unit orbit,
$$\boxed{\;B_r^* \;=\; 1-\frac{\operatorname{Var}W_r}{\lambda_r}\;}
\qquad\text{exactly on every Dirichlet (random-spacing) row, and to within }0.087\text{ on every Singer row.}$$

So the entire content of the Stein size-bias bound
$\Pr(\Gamma\ge r)\ge(1-e^{-\lambda_r})(1-B_r^*)$
is the **variance-to-mean ratio of the large-gap count**. The cost does not saturate at $1$; it decays,
but at a rate that is useless at every $q$ that can be computed. Both halves are measured exactly below.

## What is proved, and what is measured

**PROOF (two lines).** For integer $W\ge0$ with $\lambda=\mathbb EW$, $B^*=W_1(W+1,W^s)$ satisfies
$$B^*=\int_0^1\bigl|(F_{W+1})^{-1}(u)-(F_{W^s})^{-1}(u)\bigr|\,du=\mathbb E|D-1|,\qquad D=W^s-W$$
in the comonotone coupling (optimal for $W_1$ on $\mathbb R$). Size biasing makes $W^s\ge_{\text{st}}W$, so
$F_{W^s}\le F_W$ pointwise and $D\ge0$ a.s., with $\mathbb ED=\mathbb E W^s-\mathbb EW=\operatorname{Var}W/\lambda=:\rho$.
Therefore, writing $J=\Pr(D=0)$,
$$B^*=\mathbb E|D-1|=\mathbb E[(D-1)\mathbf1_{D\ge1}]+\Pr(D=0)=\rho-1+2J\in[\rho-1,\ \rho+1].$$
Two consequences used below. Since $D\in\{0\}\cup[1,\infty)$ with $\mathbb ED=\rho$, we have
$\rho\ge\Pr(D>0)=1-J$, i.e. $J\ge\max(0,1-\rho)$, and hence
$$\boxed{\;\bigl|\rho-1\bigr|\;\le\;B^*\;\le\;\rho+1\;}\qquad(\rho=\operatorname{Var}W/\lambda).$$
The lower half is exactly the inequality quoted in the brief; the upper half is the one that matters, because it is
the upper bound that would have to produce $B^*\le1-\delta$. Moreover
$$B^*=1-\rho\ \ (\text{the proved minimum})\quad\Longleftrightarrow\quad J=1-\rho\quad\Longleftrightarrow\quad
D\in\{0,1\}\text{ a.s.}\quad\Longleftrightarrow\quad W^s\le W+1\ \text{a.s.},$$
and this can only happen when $\rho\le1$. The one-sided bounds hold on 4000 random integer laws (`Fraction`
arithmetic, `b_star_algebra.py`), no violation, and a search over those laws plus an exhaustive scan of all laws on
$\{0,\dots,4\}$ with masses $\le4$ finds no law with $B^*<|\rho-1|$.

**COROLLARY (B4, the three-moment question).** The upper bound is $\rho+1\ge1$ always.
Hence **no argument using only finitely many moments of $W_r$ can ever prove $B^*\le1-\delta$**: the moment
interval for $B^*$ given $(\mathbb EW,\mathbb EW^2)$ — hence given any higher moments too — is
$[|\rho-1|,\rho+1]$ with $\rho=\operatorname{Var}/\lambda$, and it contains $1$ for every $\rho\in[0,2]$,
in particular for every $\rho$ occurring on the whole Singer surface ($\max\rho=1.043$).
An explicit witness pair with *identical first three moments* and $B^*$ on opposite sides of $1$
(`b4_moments.py`, exact) is
$$A:\Bigl(\tfrac1{11},\tfrac3{11},\tfrac3{11},\tfrac2{11},\tfrac1{11},\tfrac1{11}\Bigr)\text{ on }\{0,\dots,5\},
\quad B^*_A=\tfrac{23}{132}=0.1742;\qquad
B:\bigl(\tfrac6{11},\tfrac1{11},\tfrac4{11}\bigr)\text{ on }\{1,2,4\},\quad B^*_B=\tfrac{149}{132}=1.1288,$$
both with $\mathbb EW=\tfrac{24}{11}$, $\mathbb EW^2=\tfrac{74}{11}$, $\mathbb EW^3=\tfrac{270}{11}$ and hence both with
$\operatorname{Var}/\lambda=\tfrac{119}{132}$. **Where the three-moment argument breaks:** at $J$. The moments reach
$\operatorname{Var}/\lambda$ and stop; $J$ is a lattice/atom functional (the overlap of the two CDF's), invisible
to every moment, and it supplies the whole $[0,2]$ slack.

**MEASURED LAW (this is the substance; `b2_identity.py`).** All of it is exact `Fraction` arithmetic on the 1678
saved rows; `b1_rows_256.json` holds every histogram.

* Dirichlet model (k uniform spacings on a circle of length $v$, so $(g_i)/v\sim\mathrm{Dirichlet}(1^k)$):
  $B^*=1-\operatorname{Var}/\lambda$ **exactly** in all **1675 / 1675** rows with $\lambda>0$ — i.e. $B^*$ sits at
  its proved minimum $|1-\rho|$ in every row, and $\rho<1$ there.
* Singer: exactly in **1147 / 1240** rows with $\lambda>0$. The 93 exceptions are exactly the rows where the equivalent
  condition fails: $W^s\le W+1$ a.s. in the comonotone coupling, i.e. $\Pr(W^s>w)\le\Pr(W\ge w)$ for all $w$,
  i.e. $\mathbb E[W\,\mathbf1_{W>w}]\le\lambda\Pr(W\ge w)$. On those rows $B^*$ exceeds $1-\operatorname{Var}/\lambda$;
  the largest excess over the whole surface is $3935/45591=0.0863$, at $(q,r)=(167,1549)$, and all 93 have
  $\operatorname{Var}/\lambda$ close to or above $1$.

So on this family the Stein cost is not merely *related* to the Fano factor: it **is** the Fano deficit
$1-\rho$, the smallest value the two-sided bound allows, with $\rho$ the ordinary variance-to-mean ratio.

## B1 — the exact surface

Input: the 70 certified Singer sets of `constructions256.json`, **all** prime powers $q\le256$ (44 with $q\le128$),
every one of the $\varphi(v)$ unit images, so 43k–63k multipliers per $q$ at the top end; total $\approx1.8\times10^8$
gap values sorted and binned. Thresholds: $r=c\,k\log k$ for $c=0.2,0.4,\dots,3.0$ and the full ladder $r=tq$, $t=1..10$.
1678 rows. Wall time 205 s on one core (vectorised `numpy`, exact integers for the orbit scan, `Fraction` for everything
called a number below). `python3 -B b1_scan.py --qmax 256 --out b1_rows_256.json`.

Totals over the surface: $B^*<1$ in **1221** rows, $B^*=1$ in **19**, $B^*>1$ in **0**.
All 19 saturating rows have $\operatorname{Var}W_r=0$, i.e. $W_r$ deterministic, and all are small:
$q\le7$, $r\le10$ (table in `b1_tables.py`). **The deterministic shape is attained only where the count is degenerate;
it is never approached at a target threshold.**

Exact cross-check against the earlier record: my independent code reproduces the saved $q=32,r=115$ row
(multiplicities $180,690,30$, $\lambda=5/6$, $\Pr(W>0)=4/5$, $B^*=113/150$) and the $q=16,r=48$ row of
`stein/REPORT.md`.

Representative exact rows at $r=k\log k$ ($c=1$), Singer vs model:

| $q$ | $k$ | $r$ | $\lambda_S$ | $\operatorname{Var}/\lambda$ | $B^*_S$ | $\Pr(W>0)$ | Stein LB | $\lambda_M$ | $\operatorname{Var}/\lambda$ | $B^*_M$ |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 8 | 9 | 20 | 0.7500 | 0.2500 | 0.7500 | 0.7500 | 0.1319 | 0.6948 | 0.4859 | 0.5141 |
| 32 | 33 | 115 | 0.8333 | 0.2467 | 0.7533 | 0.8000 | 0.1395 | 0.8275 | 0.6688 | 0.3312 |
| 81 | 82 | 361 | 0.9861 | 0.5585 | 0.4415 | 0.7407 | 0.3502 | 0.8877 | 0.7831 | 0.2169 |
| 128 | 129 | 627 | 0.9196 | 0.6758 | 0.3242 | 0.6875 | 0.4064 | 0.9093 | 0.8297 | 0.1703 |
| 256 | 257 | 1426 | 0.8931 | 0.8939 | 0.1061 | 0.6153 | 0.5279 | 0.9413 | 0.8856 | 0.1144 |

`steinLB` is $(1-e^{-\lambda})(1-B^*)$ — the factor the Stein inequality actually delivers, always the *lower*
estimate of the true $\Pr(W>0)$. It is non-vacuous everywhere ($>0$) and, at $c=1$, it improves strongly over the computed range
($0.13$ at $q=8$ and $0.14$ at $q=32$, rising to $0.35$ at $q=81$, $0.41$ at $q=128$, $0.53$ at $q=256$),
with non-monotone local fluctuations from lattice effects ($0.34$ at $q=25$ against $0.14$ at $q=32$).

A second exact fact worth carrying: at $c\in\{0.2,0.4,0.6\}$ and **every one of the 70 $q\le256$**,
$\Pr(W_r>0)=1$ — *every* unit image has a gap $\ge c\,k\log k$ (at $c=0.8$ the minimum fraction over $q$ is
$9/10$). So the truth at $c\le0.6$ is maximal, the mean cannot deliver it (a mean says *some* unit, not all), and
the Stein inequality's role here is only the *certification*, never the fact.

## B2 — is there a uniform bound $B^*\le1-\delta$, and at what price?

Because $B^*=1-\operatorname{Var}/\lambda$ (to $0.087$), the question is exactly: **is the Fano factor of $W_r$
bounded below?** Two answers, one finite and exact, one asymptotic and exact for the model.

**(a) Finite, exact (not a theorem; `b24_adversarial.py`, log `b24_suptable.log`).**
Supremum of $B^*$ over Singer rows with $q\ge q_{\min}$ and $\lambda_r\ge\lambda_0$:

| | $\lambda_0=0.5$ | $1$ | $2$ | $5$ | $10$ | $20$ | $50$ |
|---|---:|---:|---:|---:|---:|---:|---:|
| $q\ge2$ | 0.9818 | 0.9818 | 0.9818 | 0.9818 | 0.9500 | 0.9043 | 0.8670 |
| $q\ge16$ | 0.9545 | 0.9545 | 0.9545 | 0.9545 | 0.9500 | 0.9043 | 0.8670 |
| $q\ge32$ | 0.9043 | 0.9043 | 0.9043 | 0.9043 | 0.9043 | 0.9043 | 0.8670 |
| $q\ge64$ | 0.8818 | 0.8818 | 0.8818 | 0.8818 | 0.8818 | 0.8818 | 0.8670 |
| $q\ge128$ | 0.8685 | 0.8685 | 0.8685 | 0.8685 | 0.8685 | 0.8685 | 0.8670 |
| $q\ge256$ | 0.8264 | 0.8264 | 0.8264 | 0.8264 | 0.8264 | 0.8264 | 0.8264 |

So over the entire computed surface the uniform bound **holds with $\delta=0.018$**, and over $q\ge128$ with
$\delta=0.132$ (infimum Fano factor $0.1318$). The supremum is always attained at the smallest admissible $q$;
it is a small-$q$ lattice artefact, not a trend.

**(b) Asymptotic, exact for the model.** At $r=c\,k\log k$ the Dirichlet model has
$\lambda=k^{1-c}(1+o(1))$ and, from the exact pair-moment formula
$\operatorname{Var}W=kp(1-p)+k(k-1)(p_2-p^2)$ with $p=(1-r/v)^{k-1}$, $p_2=(1-2r/v)^{k-1}$,
$$\operatorname{Var}W/\lambda \;=\; 1-k^{-c}\bigl(1+c^2\log^2k\bigr)(1+o(1)),
\qquad\text{hence}\qquad
B^*_{\text{model}}\;=\;k^{-c}\bigl(1+c^2\log^2k\bigr)(1+o(1)).$$
Verified numerically (`b2_fit.py`) against the exact Fractions: ratio exact/predicted $=1.001$ at $c=0.2$,
$0.997$ at $c=0.4$, $0.982$ at $c=0.6$, $0.957$ at $c=0.8$, $0.925$ at $c=1.0$, for $k$ up to 257.
So $B^*\to0$ for every fixed $c$: **a uniform bound exists, and in the model family it is even asymptotically
sharp**, but the price is a $k^{-c}\log^2k$ decay. Solving $k^{-c}(1+c^2\log^2k)\le\delta$:

| $c$ | $\delta=\tfrac12$ | $\tfrac14$ | $\tfrac1{10}$ | $0.05$ |
|---|---:|---:|---:|---:|
| 0.2 | $k\ge3\times10^{6}$ | $>3\times10^{9}$ | $\gg10^{10}$ | $\gg10^{10}$ |
| 0.4 | $1.8\times10^3$ | $6.2\times10^4$ | $2.4\times10^6$ | $2.9\times10^7$ |
| 0.6 | $1.5\times10^2$ | $1.6\times10^3$ | $1.8\times10^4$ | $9.6\times10^4$ |
| 0.8 | $43$ | $2.5\times10^2$ | $1.6\times10^3$ | $5.4\times10^3$ |
| 1.0 | $21$ | $81$ | $3.7\times10^2$ | $9.8\times10^2$ |

**Verdict on B2.** "No such bound" is *false*: the bound holds and improves. "A useful such bound" is *false too*:
at $c\le0.6$ nothing below $q\sim10^5$ sees $B^*\le0.1$, and at $c\le0.2$ nothing below $q\sim10^{10}$.
The honest statement is: $B^*_r=1-\operatorname{Var}W_r/\lambda_r\le k^{-c_{\rm eff}}$ with $c_{\rm eff}$ measured
(not proved) to be $0.04$ at $c=0.2$, $0.19$ at $c=0.6$, $0.74$ at $c=1.0$ for Singer
(`b2_fit.py`, least squares on the 25 largest $q$; Singer residuals are large because the surface oscillates —
these are local slopes, not a law). The missing input for a theorem is a **lower bound on
$\operatorname{Var}W_r$**, i.e. an upper bound on $1-\operatorname{Var}/\lambda$; that is a *second*-moment
statement, and it is the only thing standing in the way.

## B3 — what a proof of $\Pr(\Gamma\ge r)\ge\varepsilon$ needs, and the circularity

The exact bridge between the two lanes, verified on every row (`identity_ok` in `b1_rows_256.json`;
the only two failures in 1678 rows are $r=1$ at $q=2,3$, where $r-1=0$ has no empty-window meaning):
$$\lambda_r \;=\; \frac{Z_{r-1}-Z_r}{\varphi(v)},\qquad Z_r=\sum_u\#\{a: N_a(uD)=0\}=v\,\varphi(v)\,{\Pr}_{u,a}(N=0),$$
i.e. $\lambda_r = v\bigl(\Pr(N=0;r-1)-\Pr(N=0;r)\bigr)$. The large-gap mean is a *difference of two empty-window
probabilities*, so the occupancy lane feeds the Stein lane directly.

**The coordinator's reading is correct, with one correction.** Correct: the implication
$$\lambda_r\ge\lambda_0\ \text{ and }\ B^*_r\le1-\delta \;\Longrightarrow\; \Pr(\Gamma\ge r)\ \ge\ (1-e^{-\lambda_0})\,\delta$$
is a statement about the *fraction* of the group, strictly stronger than existence, and the dichotomy
$\lambda_r>0\iff\exists u:\Gamma(uD)\ge r$ never enters it. The circularity does **not** block the fraction statement.

Correction: the circularity does not vanish, it is **relocated into the hypothesis** $\lambda_r\ge\lambda_0$.
That hypothesis is still an average-over-the-group statement about gaps of length $r$, and it is currently
*unprovable* at the target threshold. Quantitatively: the only two-sided handle on $\Pr(N=0;r)$ available is the
polynomial lower bound (certificate value $c_r$, currently $\le0.0198$ and only up to $r=4q$) and the Cantelli
upper bound $\Pr(N=0;r)\le \operatorname{Var}N/(\operatorname{Var}N+\mu^2)=1/(1+c\log k+O(1))$ at $r=ck\log k$.
Then
$$\lambda_r\ \ge\ v\bigl(c_{r-1}-1/(1+c\log k)\bigr),$$
which is **negative** for every $r\gtrsim4q$: the sandwich gives nothing at $r=c\,k\log k$. So a proof needs,
in this order:
1. a lower bound on $\lambda_r$ (equivalently on $Z_{r-1}-Z_r$) at $r=ck\log k$, $c<1$ — a first-moment counting
   statement, attackable, and *not* implied by the dichotomy; and
2. a uniform lower bound on $\operatorname{Var}W_r/\lambda_r$, equivalently $B^*_r\le1-\delta$.

Given both, the fraction statement follows with $\varepsilon=(1-e^{-\lambda_0})\delta$, and since
$\lambda_r=k^{1-c}\to\infty$ the bound tends to $1-\delta$ — the whole "fraction tends to 1" reading is sound.
With $\lambda_0$ just $\ge1$ one already gets $\varepsilon\ge0.63\,\delta$.

## B4 — adversarial

**Does the Singer law approach the deterministic shape at the target thresholds?** No, and the mechanism is now
explicit. $B^*=1-\operatorname{Var}/\lambda$, so $B^*\to1$ requires the Fano factor to vanish; on the measured
surface the Fano factor *increases* with $q$ at every fixed $c$ (0.05→0.15 at $c=0.2$, 0.20→0.48 at $c=0.6$,
0.25→0.89 at $c=1.0$, from $k=17$ to $k=257$). $B^*=1$ is reached only for genuinely deterministic $W_r$
(19 rows, $q\le7$, $r\le10$, all listed in `b1_tables.py`), and those are not a family: they are the rows where
$W_r\equiv$ const over the whole group, which happens exactly when $r$ is below/above the group's gap band.
No adversarial family with $B^*\to1$ at $r=c\,k\log k$, $c<1$ exists among the Singer sets, and none can, because
$\lambda_r\to\infty$ there while $W_r\le v/r$, so $W_r$ cannot be concentrated at a fixed value.

**Can a bound needing only the first three moments of $W_r$ exist?** No — see the Corollary and the witness pair
above. The break is at $J$, not at $\operatorname{Var}/\lambda$.

Soundness of the model as a benchmark, measured. The two means agree well ($\lambda_S/\lambda_M\in[0.99,1.02]$
for $q\ge64$), but the costs do not. At the largest $q$ and $c=0.4,0.6,0.8,1.0$ the differences
$B^*_S-B^*_M$ are $+0.1286,+0.0962,+0.0215,-0.0083$: Singer is **more** concentrated than uniform spacings for
$c\le0.8$, so the model *understates* the Stein cost there. Over the whole surface the maximum absolute gap is
$0.6239$ (at very small $q$). Concretely at $c=0.6$: $\operatorname{Var}/\lambda=0.481$ for Singer against $0.575$
for the model. So the model's clean asymptotic $k^{-c}(1+c^2\log^2k)$ is an **optimistic** (lower) bound on the
Singer cost for $c\le0.8$ and must not be transferred to Singer without proof; the direction of the error is
unhelpful, exactly as it is for the classical second-moment obstruction.

## CROSS-REVIEW — B-lane replay of A-lane work (required, and delivered)

Independent code, no import of `moments.py`, `moment_lp.py`, `certificates.py` or `stein_gaps.py`.
Occupancy law computed by indicator array + cumulative sums; moments in `Fraction`; the LP solved by
**exact rational simplex** (`sympy.solvers.simplex.lpmax`, i.e. rational, not scipy floats).

```
$ python3 -B a_replay2.py 16:4 31:5
q=16 t=4 r=64 k=17  Pr(N=0)=2/273 (0.007326)  F_1=3.985348 F_2=14.769231 F_3=49.282051
    m=1  maxmass=1088/273  = 3.98534799
    m=2  maxmass=14464/4641 = 3.11656970
    m=3  maxmass=4903/4095  = 1.19731380
    m=4  maxmass=80273/69615 = 1.15309919
    m=5  maxmass=34967/34398 = 1.01654166
    m=6  maxmass=196933/194922 = 1.01031695
    m=7  maxmass=3169/3185   = 0.99497645 CERTIFIES
  => m*(q=16,r=64) = 7
q=31 t=5 r=155 k=32  Pr(N=0)=58/18205 (0.003186)  F_1=4.994965 F_2=24.038268 F_3=110.697556
    m=1  maxmass=4960/993 = 4.99496475   ...   m=9  maxmass=5000119/5006375 = 0.99875039 CERTIFIES
  => m*(q=31,r=155) = 9
```

and `$ python3 -B a_replay.py 25` (log `a_replay_25.log`) gives
`m*(25,25)=1`, `m*(25,50)=3`, `m*(25,75)=5`, `m*(25,100)=7`, `m*(25,125)=9`, and **no certification at degrees
1..10 for `r=150,175,200`** (maxmass $=1.000749$ at degree 9 for $r=150$, with $\Pr(N=0)=1/2170$ — the ladder keeps
climbing, so the A lane's `m*` is not bounded by 10 either). **All four m\* values quoted in the brief — 7, 3, 9, 9 —
are reproduced exactly, by exact rational LP from independently computed moments.** Two further exact coincidences tie the two languages together:
$1-\text{maxmass}(25,75;m{=}5)=452/22785$ and $1-\text{maxmass}(25,100;m{=}7)=4751/878850$, which are exactly
m4's saved certificate values `certificates.json`. `$ python3 -B cert_replay.py` replays all four saved
root-product polynomials and prints `MATCH` on each: $P(0)=1$, $P(n)\le0$ on $1..k$, and
$\mathbb E[P(N)]=452/22785,\ 553/36410,\ 4751/878850,\ 10712/2457675$ — with
$\Pr(N=0)=55/1302,\ 443/10923,\ 22/1953,\ 1217/109230$ alongside, as required (certificate and probability reported
separately). **The degree ladder and the polynomial certificate stand replayed from the B lane.**

## Files and replay commands

| file | what it is | command |
|---|---|---|
| `gaporbits.py` | orbit scan, exact summaries, Dirichlet-model law | library |
| `b1_scan.py` | the 1678-row exact surface | `python3 -B b1_scan.py --qmax 256 --out b1_rows_256.json` (205 s) |
| `b1_rows_256.json` | every $W_r$ histogram, $\lambda$, $\operatorname{Var}$, $B^*$, $J$, model row | data |
| `b1_analyse.py`, `b1_bylambda.py`, `b1_tables.py` | counting, per-$c$ tables, the 19 degenerate rows | `python3 -B b1_analyse.py` |
| `b2_identity.py` | the $B^*=1-\operatorname{Var}/\lambda$ law and its equivalent condition | `python3 -B b2_identity.py` |
| `b2_fano.py` | Fano factor / Stein bound along the ladder | `python3 -B b2_fano.py` |
| `b2_fit.py` | power-law fits, the $k^{-c}(1+c^2\log^2k)$ law, threshold table | `python3 -B b2_fit.py` |
| `b24_adversarial.py` | sup $B^*$ / inf Fano tables | log `b24_suptable.log` |
| `b4_moments.py` | the equal-three-moment witness pair | `python3 -B b4_moments.py` (7 s) |
| `b_star_algebra.py` | tests of the one-sided bounds | `python3 -B b_star_algebra.py` |
| `a_replay.py`, `a_replay2.py`, `cert_replay.py` | cross-review of the A lane (takes `q` or `q:t`; exact rational LP; degrees capped at 10 because `sympy`'s simplex fails above that) | see above |
| `b2_fixed_lambda.py` | alternative probe: $B^*$ at fixed mean $\lambda_r=L$ | `python3 -B b2_fixed_lambda.py 81` |

Everything called a certificate is an integer or a `fractions.Fraction`. Decimals appear only in `*_float`,
`*_decimal` and the tables of this report, always as a rendering of an exact value.

## (a) What I need from whom

* **A lane (m2/m4):** a lower bound on $\Pr(N=0;r)$ at $r=c\,k\log k$. That is now the *single* missing input for
  the fraction statement (via $\lambda_r\ge v(c_{r-1}-1/(1+c\log k))$); the Cantelli ceiling
  $1/(1+c\log k)$ already exists and is not the obstruction.
* **A lane:** replay two numbers of mine so this report carries a two-sided review:
  `b1_rows_256.json` row $(q,r)=(256,1426)$: $\lambda=?, \operatorname{Var}/\lambda=0.8939, B^*=0.1061$;
  and the model row at the same $(q,r)$: $\operatorname{Var}/\lambda=0.8856, B^*=0.1144$. Both from formula (2)
  alone, no shared code.
* **m5/m6:** nothing.

## (b) One plain sentence for the owner

The Stein size-bias method for large Singer gaps costs exactly the amount by which the large-gap count fails to be
Poisson-spread — $1-\operatorname{Var}/\lambda$ — and that failure shrinks so slowly with $q$ that the method gives
a genuine but weak tail bound (about $0.13$ at $q=8$ rising to $0.53$ at $q=256$ for the $r\approx k\log k$
windows), never the near-certainty the prize needs at reachable sizes.

## (c) How this lane could reach the prize — or that it cannot

This lane cannot reach the prize. It can, at best, deliver the fraction statement
$\Pr(\Gamma\ge c\,k\log k)\ge\varepsilon(q)$ with $\varepsilon(q)\to1$, and even that needs two inputs it does not
supply: a lower bound on $\lambda_r$ at $r=ck\log k$ (an occupancy-lane first moment) and a lower bound on
$\operatorname{Var}W_r/\lambda_r$ (a second moment of the gap count, which is *not* a Fourier or spectral object
and so is not excluded by the project's no-gos). What it cannot do is produce a $q$-uniform $\varepsilon$ at
$r$ close to the group maximum: at $c\ge1$ the mean $\lambda_r$ stays $O(1)$ while $B^*$ only decays like
$k^{-c}\log^2k$, so the inequality degrades exactly where the prize needs it. The one route out of this lane
would be a *proof* that $\operatorname{Var}W_r\ge(1-o(1))\lambda_r$ at $r=ck\log k$; the measurement says that is
true but with an $o(1)$ of size $k^{-c}\log^2k$, which is a rate, not a constant.
