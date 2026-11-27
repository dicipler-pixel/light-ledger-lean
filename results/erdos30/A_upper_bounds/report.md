# Erdős problem 30 — exact finite certificates from an optimized Erdős–Turán bound

## Scope and headline results

This is **not** a solution of Erdős problem 30 and not an extension of the
published optimal-ruler table.  It is a self-contained finite upper-bound
computation, with explicit lower witnesses and integer-only certificates.

The following uniform bounds are proved, and the stated $c$ is genuinely the
smallest integer that can hold uniformly on that same range (not merely the
smallest that my upper-bound program happens to return):

| range of $N$ | proved bound | witness proving that $c-1$ fails |
|---|---|---|
| $1\le N\le6$ | $h(N)\le\lfloor\sqrt N\rfloor+1$ | $h(2)\ge2$, so $2-\lfloor\sqrt2\rfloor=1$ |
| $1\le N\le21$ | $h(N)\le\lfloor\sqrt N\rfloor+2$ | $h(7)\ge4$, so $4-\lfloor\sqrt7\rfloor=2$ |
| $1\le N\le62$ | $h(N)\le\lfloor\sqrt N\rfloor+3$ | $h(35)\ge8$, so $8-\lfloor\sqrt{35}\rfloor=3$ |
| $196\le N\le218$ | $h(N)\le\lfloor\sqrt N\rfloor+4$ | $h(217)\ge18$, so $18-\lfloor\sqrt{217}\rfloor=4$ |

The third row is a particularly simple finite certificate: all $62$ upper
checks are explicit integer inequalities in `uniform_c_certificates.csv`, and
its sharpness witness is

$$A=\{1,2,5,10,16,23,33,35\}\subset\{1,\ldots,35\}.$$

Its $28$ positive differences are exactly

$$1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,17,18,19,21,22,23,25,28,30,31,32,33,34,$$

so it is Sidon.  The other sharpness witnesses are

* $N=2$: $\{1,2\}$;
* $N=7$: $\{1,2,5,7\}$;
* $N=217$: $\{1,3,11,23,54,57,83,84,90,99,131,149,154,168,189,193,206,217\}$.

The last set has $153$ distinct positive differences.  All four sets and
their complete sorted difference lists are in `summary.json`.

As a second consequence, the same upper bound plus explicit lower rulers
proves **54 exact values** $h(N)$, on these $14$ intervals:

| $N$ interval | exact $h(N)$ | $N$ interval | exact $h(N)$ |
|---|---:|---|---:|
| $[1,1]$ | 1 | $[26,29]$ | 7 |
| $[2,3]$ | 2 | $[35,39]$ | 8 |
| $[4,6]$ | 3 | $[45,49]$ | 9 |
| $[7,10]$ | 4 | $[56,62]$ | 10 |
| $[12,15]$ | 5 | $[73,76]$ | 11 |
| $[18,21]$ | 6 | $[86,91]$ | 12 |
|  |  | $[107,109]$ | 13 |
|  |  | $[217,218]$ | 18 |

Thus the largest $N$ for which this run independently established both
halves of an exact value is $\boxed{N=218}$, with $h(218)=18$.  Fifty-three
of these upper certificates use the analytic inequality below; the remaining
one, $N=10$, uses the elementary difference count.  These values agree with
the A003022/A143824 conversions, but none of the published **minimality**
claims is needed for this derivation.

## Complete proof of the upper certificates

### 1. The finite Erdős–Turán inequality, with all constants

Let $A\subset\{1,\ldots,N\}$ be Sidon, $|A|=k$, and let $m\ge1$ be an integer.
Put $B=\{0,\ldots,m-1\}$ and let $r(x)$ count representations $x=a+b$ with
$a\in A$, $b\in B$.  Then

$$\sum_xr(x)=km.$$

For $d=0$, the equation $a+b=a'+b'$ has at most $km$ solutions with
$a-a'=b'-b=d$.  For each nonzero integer $d$, Sidon's difference condition
allows at most one ordered pair $(a,a')$ with $a-a'=d$; separately, the
interval $B$ admits at most $m-|d|$ ordered pairs with $b'-b=d$ when
$|d|<m$, and none otherwise.  Consequently

$$\sum_xr(x)^2\le km+2\sum_{d=1}^{m-1}(m-d)=m(k+m-1).$$

All sums lie among the $N+m-1$ integers $1,\ldots,N+m-1$.  Cauchy–Schwarz
therefore gives

$$k^2m^2\le(N+m-1)m(k+m-1),$$

or, with

$$g_{N,m}(k)=mk^2-(N+m-1)(k+m-1),$$

the necessary condition $g_{N,m}(k)\le0$.  After division by $m$ and
expansion it is also

$$k^2\le N+k-2+m+\frac{(N-1)(k-1)}m.\tag{1}$$

This proof applies to every Sidon set; it does not enumerate candidates or
prune a search tree.

### 2. Why one positive integer in a CSV row excludes every larger set

Each upper-certificate row stores $N,c,K,m,g$, where
$K=\lfloor\sqrt N\rfloor+c+1$ and $g=g_{N,m}(K)$.  The verifier recomputes
$K$ and $g$ in integers, and checks $g>0$.

Write $s=N+m-1>0$.  The quadratic $g_{N,m}$ has positive leading coefficient
and

$$g_{N,m}(0)=-s(m-1)\le0.$$

Its smaller real root is therefore at most $0$.  Since $K>0$ and
$g_{N,m}(K)>0$, $K$ lies to the right of the larger root.  Hence
$g_{N,m}(j)>0$ for **every** integer $j\ge K$.  Such a $j$ cannot be the size
of a Sidon set by Section 1.  This is the completeness argument: no branch,
cutoff, or unexamined large cardinality remains.

The only exception in `exact_h_certificates.csv` is marked `pair_count`.
At $N=10$, five marks would require $10$ distinct positive differences but
only $9$ integers $1,\ldots,9$ are available.

### 3. Exact optimization-free relaxation used for the boundary table

For a broader comparison of the method, (1) and AM–GM imply the necessary
condition

$$t:=k^2-N-k+2\le2\sqrt{(N-1)(k-1)}.\tag{2}$$

No floating point is used to test (2).  If $t\le0$, it is automatic.  If
$t>0$, it is equivalent to the integer comparison

$$t^2\le4(N-1)(k-1).$$

The elementary bound $k(k-1)/2\le N-1$ is imposed as well.  Let $U(N)$ be
the largest integer passing these exact tests; then $h(N)\le U(N)$.

## Where this analytic upper bound stops

For each $c$ below, the program scanned upward from $N=1$ and found the
largest initial interval on which $U(N)-\lfloor\sqrt N\rfloor\le c$.  The
last two columns concern $N_0=M+1$, the first **uncertified** point of this
method.  They do **not** say that $h(N_0)=U(N_0)$.

| $c$ | largest prefix endpoint $M$ | $U(M+1)$ | $\lfloor\sqrt{M+1}\rfloor$ |
|---:|---:|---:|---:|
| 0 | 1 | 2 | 1 |
| 1 | 6 | 4 | 2 |
| 2 | 21 | 7 | 4 |
| 3 | 62 | 11 | 7 |
| 4 | 193 | 18 | 13 |
| 5 | 480 | 27 | 21 |
| 6 | 1019 | 38 | 31 |
| 7 | 1930 | 51 | 43 |
| 8 | 3357 | 66 | 57 |

The slack is not monotone between squares.  In particular, after the c=4
prefix failures at $N=194,195$, this method again proves c=4 throughout
$196\le N\le218$; $N=219$ is uncertified.  This explains the fourth sharp
range in the headline table.  At $N=63$, the relaxation permits $k=11$:
indeed $t=49$ and $2401=49^2\le4\cdot62\cdot10=2480$.  This is precisely a
failure of the analytic certificate, **not** an example of an 11-element
Sidon set.  The actual bound c=3 continues farther if published ruler
minimality is used, but that was deliberately not folded into the independent
proof above.

## Files, provenance, and reproduction

* `generate_certificates.py`: deterministic generation, integer arithmetic
  only (`math.isqrt`, never a float).
* `verify_certificates.py`: independent parsing and recomputation of every
  upper inequality, every sharpness witness, all 54 exact values, and every
  prefix endpoint in the table.
* `uniform_c_certificates.csv`: 112 fixed-$m$ rows for the four sharp c
  ranges.
* `exact_h_certificates.csv`: the 54 exact-value rows, including which
  witness supplies the lower bound.
* `analytic_prefixes.csv`: the numerical table above.
* `rulers.json`, `summary.json`: the exact candidate sets, differences, and
  machine-readable results.
* `SHA256SUMS`: hashes of the scripts and generated data.

The ruler candidates were transcribed from **OEIS A106683**.  Their Sidon
property and ranges were recomputed here; their optimality was not assumed.
**OEIS A003022** and **A143824** were consulted as external comparisons only.
The upper-bound derivation is my explicit finite version of the classical
Erdős–Turán argument used for
$h(N)\le N^{1/2}+N^{1/4}+1$.  No asymptotic form of Balogh–Füredi–Roy or of
Carter–Hunter–O'Bryant is needed for any finite claim here.

Run in this directory:

```sh
python3 generate_certificates.py
python3 verify_certificates.py
sha256sum -c SHA256SUMS
```

The verifier run reported:

```text
OK: 14 lower rulers checked; 54 exact h values checked (max N=218).
OK: 112 fixed-m upper certificates checked; four c claims are sharp.
OK: all 9 analytic prefix endpoints rechecked over N=1..3358.
```

## What was not established

No value beyond the published exact range was found or claimed; in
particular, nothing here determines $h(587)$ or a 29-mark optimal ruler.
The 54 exact values are rigorous reproductions at selected $N\le218$, not a
replacement for the full exhaustive minimality proofs behind A003022.  No
search failure was interpreted as nonexistence.  Finally, these finite
calculations do not resolve either the $N^\epsilon$ conjecture or its stronger
$O(1)$ form.
