# Exact quantitative audit of the tabulated Sidon data

## Scope and headline results

This is a finite computation for Erdős Problem 30, **not** a solution or an asymptotic proof. Let

$$E(N)=h(N)-\sqrt N,\qquad D(N)=h(N)-\lfloor\sqrt N\rfloor.$$

Using the published optimal Golomb-ruler lengths through 28 marks, I recomputed all 586 values of $h(N)$, $1\le N\le586$, and obtained the following exact results.

* $E(1)=0$ and $E(N)>0$ for $2\le N\le586$.
* The unique maximum of $E$ on this range is
  $$\boxed{E(493)=26-\sqrt{493}},$$
  and $3<26-\sqrt{493}<4$. There are 16 strict record-setting sites, listed below.
* Throughout $1\le N\le586$,
  $$\boxed{0\le E(N)<N^{1/4}}\quad\text{and}\quad\boxed{0\le E(N)<4}.$$
* $D(N)$ ranges from 0 to 4. Its strict records are
  $$D(1)=0,\ D(2)=1,\ D(7)=2,\ D(35)=3,\ D(217)=4.$$
  Thus 4 is the largest tabulated value of $h(N)-\lfloor\sqrt N\rfloor$, first attained at $N=217$.
* Hence the finite table is exactly consistent with the bounded-error bounds above and with an $O(N^{1/4})$ upper bound. A finite table cannot discriminate between $O(1)$ and an eventual unbounded growth law such as $\Theta(N^{1/4})$; this computation supplies no asymptotic lower bound and no evidence that unbounded error is required.

All comparisons used integer arithmetic or exact rational brackets. No float was used, including for display.

## Input, provenance, and what was actually reproduced

Let $G(k)$ be the minimum possible diameter $\max A-\min A$ of a $k$-element Sidon set of integers (equivalently, an optimal $k$-mark Golomb ruler), with $G(1)=0$.

The input values $G(2),\ldots,G(28)$ are the **tabulated** values from [OEIS A003022](https://oeis.org/A003022), whose b-file is snapshotted in `data/A003022-b003022.txt`. I did not independently reproduce the exhaustive searches proving those minima. In particular, the final case $G(28)=585$ relies on the published OGR-28 result; [distributed.net's completion announcement](https://blogs.distributed.net/2022/11/23/03/28/bovine/) describes its exhaustive search and gives the same 28-mark ruler checked here.

I did independently perform the following checks:

1. I took all 28 explicit ruler rows from [OEIS A106683](https://oeis.org/A106683), checked that their pairwise positive differences are distinct, and checked that each diameter equals the corresponding A003022 value. This verifies the **existence/lower-bound half** $G(k)\le$ the tabulated value for every $k\le28$. There are $\binom k2$ checked differences for each $k$, ending with 378 distinct differences at $k=28$.
2. I generated $h(N)$ from A003022 and reproduced every term $0..586$ of [OEIS A143824](https://oeis.org/A143824), including a(0)=0. This is a consistency check, not the source of the computation.
3. I independently reproduced every threshold $G(k)+1$ in [OEIS A227590](https://oeis.org/A227590).
4. Every reported record and extremum was then recomputed by the exact algorithms below. A second, independent check separated all record comparisons and all 585 comparisons against the global maximizer using rational intervals with denominator $10^6$.

No conflict with a published value was found. The general upper-bound papers of Erdős–Turán, Balogh–Füredi–Roy, and Carter–Hunter–O'Bryant were not needed for these finite calculations.

## Why the ruler table determines exactly $h(N)$ through $N=586$

Translation preserves the distinct-difference property. A $k$-element Sidon subset of $\{1,\ldots,N\}$, normalized by subtracting its least element, is a $k$-mark ruler of diameter at most $N-1$. Conversely, adding 1 to a ruler of diameter at most $N-1$ puts it in $\{1,\ldots,N\}$. Therefore

$$h(N)=\max\{k:G(k)\le N-1\}.$$

There is a small completeness point at the top end. If there were a 29-mark ruler of length at most 585, deleting its smallest mark (which is at least 1 below the next mark) would leave a 28-mark ruler of length at most 584, contradicting the tabulated $G(28)=585$. The same argument gives $G(k+1)\ge G(k)+1$ in general. Thus no set with 29 or more elements needs to be considered for $N\le586$. The largest $k$ for which $G(k)\le N-1$ therefore gives the exact published value of $h(N)$ throughout the stated range.

For every $N$ the program simply tests all $k=1,\ldots,28$; there is no search pruning. It then enumerates every $N=1,\ldots,586$ when finding extrema. Consequently the record and maximum claims are complete over the whole stated range, subject only to the clearly identified published optimality inputs.

The full 586-row sequence, including the exact symbolic entry $h(N)-\sqrt N$ for every $N$, is `results/h_values.csv`. The 28 ruler thresholds are `results/thresholds.csv`.

## Exact records for $E(N)=h(N)-\sqrt N$

A strict record means strictly larger than $E(M)$ for every earlier $M$ in the range.

| record | $N$ | $h(N)$ | exact value $E(N)$ | $D(N)$ |
|---:|---:|---:|:---|---:|
| 1 | 1 | 1 | $1-\sqrt1=0$ | 0 |
| 2 | 2 | 2 | $2-\sqrt2$ | 1 |
| 3 | 4 | 3 | $3-\sqrt4=1$ | 1 |
| 4 | 7 | 4 | $4-\sqrt7$ | 2 |
| 5 | 12 | 5 | $5-\sqrt{12}$ | 2 |
| 6 | 18 | 6 | $6-\sqrt{18}$ | 2 |
| 7 | 26 | 7 | $7-\sqrt{26}$ | 2 |
| 8 | 35 | 8 | $8-\sqrt{35}$ | 3 |
| 9 | 45 | 9 | $9-\sqrt{45}$ | 3 |
| 10 | 56 | 10 | $10-\sqrt{56}$ | 3 |
| 11 | 86 | 12 | $12-\sqrt{86}$ | 3 |
| 12 | 200 | 17 | $17-\sqrt{200}$ | 3 |
| 13 | 217 | 18 | $18-\sqrt{217}$ | 4 |
| 14 | 247 | 19 | $19-\sqrt{247}$ | 4 |
| 15 | 373 | 23 | $23-\sqrt{373}$ | 4 |
| 16 | 493 | 26 | $26-\sqrt{493}$ | 4 |

For the exact comparison algorithm, suppose $N>M$, put $a=h(N)-h(M)\ge0$, and observe

$$E(N)>E(M)\iff a+\sqrt M>\sqrt N.$$

Let $c=N-M-a^2$. Squaring the positive sides shows that the sign is the sign of $2a\sqrt M-c$. If $c\le0$, it is positive. If $c>0$, its sign is exactly the sign of $4a^2M-c^2$. This also detects equality. `audit.py` applies this integer test to every candidate and then compares the final maximizer against every other $N$.

The independent rational-interval check uses

$$q=\lfloor s\sqrt N\rfloor=\operatorname{isqrt}(Ns^2),\qquad
\frac qs\le\sqrt N<\frac{q+1}s,$$

with $s=10^6$, and proves $E(N)>E(M)$ whenever the lower rational endpoint for $E(N)$ exceeds the upper endpoint for $E(M)$. These are certified inequalities, not numerical estimates used as evidence.

The maximizer at 493 is only slightly larger than the endpoint value at 586, so it is useful to record the deciding integer calculation explicitly:

$$E(493)>E(586)
\iff \sqrt{586}-\sqrt{493}>2
\iff \sqrt{586}>\sqrt{493}+2
\iff 89>4\sqrt{493},$$

and the last inequality holds because

$$89^2=7921>7888=16\cdot493.$$

Also $E(493)>3$ because $23^2=529>493$, while $E(493)<4$ because $22^2=484<493$.

## Integer deviation $D(N)$ and bounded-error data

The strict record sites are exactly

| first attainment | $N$ | $h(N)$ | $\lfloor\sqrt N\rfloor$ | $D(N)$ |
|---:|---:|---:|---:|---:|
| 1 | 1 | 1 | 1 | 0 |
| 2 | 2 | 2 | 1 | 1 |
| 3 | 7 | 4 | 2 | 2 |
| 4 | 35 | 8 | 5 | 3 |
| 5 | 217 | 18 | 14 | 4 |

All sites where the maximum $D(N)=4$ occurs are

$$[217,224],\ [247,255],\ [284,288],\ [357,360],\ [373,399],$$
$$[426,440],\ [481,483],\ [493,528],\ [554,575],\ \{586\}.$$

Among the 586 values, the counts for $D=0,1,2,3,4$ are respectively $1,11,97,347,130$. In particular, on this range

$$0\le h(N)-\lfloor\sqrt N\rfloor\le4,$$

and for $N\ge2$ the lower endpoint can be replaced by 1. The smallest integer constant $c$ for which the tabulated range satisfies $h(N)\le\lfloor\sqrt N\rfloor+c$ is therefore exactly $c=4$; this is a finite audit, not a new asymptotic upper bound.

For the quartic-scale comparison, positivity was checked by the integer test $h(N)^2\ge N$. To check $E(N)<N^{1/4}$, put $k=h(N)$ and

$$B=k^4+6k^2N+N^2-N,\qquad D_0=4k(k^2+N).$$

Since $E(N)\ge0$, the desired inequality is equivalent to $E(N)^4<N$. Expanding $(k-\sqrt N)^4$ and isolating the radical makes this $B<D_0\sqrt N$. Both sides are positive, so the single integer test $B^2<D_0^2N$ decides it. It passed for all 586 values. The assertion $E(N)<4$ was likewise checked by integer squaring.

Thus the table is compatible with both formulations in the following precise sense: it obeys explicit bounded-error inequalities and also obeys an explicit quartic upper inequality. It does **not** establish boundedness asymptotically, $\Theta(N^{1/4})$ growth, or a choice between them.

## Exact witnesses at the two especially relevant points

The following are A106683 rulers shifted by $+1$; my checker recomputed all their pairwise differences.

At $N=217$, an 18-element Sidon set with 153 distinct pairwise positive differences is

$$\{1,3,11,23,54,57,83,84,90,99,131,149,154,168,189,193,206,217\}.$$

Its published optimality context is $G(18)=216$ and $G(19)=246$, giving the tabulated $h(217)=18$. Even the lower bound alone proves $D(217)\ge4$.

At $N=493$, a 26-element Sidon set with 325 distinct pairwise positive differences is

$$\{1,2,34,84,105,111,125,164,186,201,204,250,252,259,315,319,344,357,387,431,441,457,465,476,488,493\}.$$

Here $G(26)=492$ and $G(27)=553$ give the tabulated $h(493)=26$. All 28 normalized witness sets, including the 28-element set of diameter 585 at $N=586$, are in `results/witnesses.txt`; `results/witness_checks.csv` records the difference counts.

## Beyond the table

I did **not** extend the exact $h(N)$ table and did not settle any $N>586$.

The deletion argument above gives only $G(29)\ge586$. Consequently the ruler table alone leaves

$$h(587)\in\{28,29\},$$

with $h(587)=29$ precisely if $G(29)=586$, and $h(587)=28$ if $G(29)>586$. I did not run a 29-mark exhaustive search, and no such search is hidden behind this statement. Therefore $N=586$ is the largest tabulated value audited here, not a new computational record.

Nor did this work prove any general upper bound, verify published exhaustive-search node certificates, or address the open asymptotic conjecture.

## Reproduction

From this directory (`.ultramath/smwzm6yy6/m3/`), the stored snapshots are sufficient:

```bash
python3 audit.py > results/run.log
sha256sum -c results/SHA256SUMS
```

The last command checks the input snapshots and generated outputs listed at the time `SHA256SUMS` was made. To refresh the source snapshots instead:

```bash
curl -fsSL https://oeis.org/A003022/b003022.txt -o data/A003022-b003022.txt
curl -fsSL https://oeis.org/A106683/b106683.txt -o data/A106683-b106683.txt
curl -fsSL https://oeis.org/A143824/b143824.txt -o data/A143824-b143824.txt
curl -fsSL https://oeis.org/A227590/b227590.txt -o data/A227590-b227590.txt
python3 audit.py > results/run.log
```

`audit.py` uses only Python integers, `math.isqrt`, and `fractions.Fraction` for arithmetic. It exits successfully only after all parsing, witness, cross-sequence, extremum, independent-interval, and range-bound assertions pass.

Artifacts:

* `audit.py` — complete checker and generator;
* `results/h_values.csv` — full exact 586-row quantitative sequence;
* `results/sqrt_record_maxima.csv` — exact record table;
* `results/thresholds.csv` — $G(k)$ and first-$N$ conversion;
* `results/witnesses.txt`, `results/witness_checks.csv` — explicit constructions and checks;
* `results/summary.json`, `results/run.log` — machine-readable and logged summaries;
* `results/SHA256SUMS` — input/output hashes;
* `data/` — the four fetched OEIS snapshots.
