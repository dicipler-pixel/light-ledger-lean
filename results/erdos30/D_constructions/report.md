# Erdős problem 30 — exact construction-side computation (direction C)

## Outcome

I constructed **140 explicit integer Sidon sets**, one Singer set and one
Bose–Chowla set for each of the **70 prime powers $q\le256$**.  For every
set I checked the defining modular certificate and both integer formulations
of the Sidon property.  I also found the exact minimum ambient interval over
all invertible affine images of its modular set.  An independent checker,
which does not import the finite-field generator, passed every record.

This is a construction result, **not a proof of Erdős problem 30**.  I did not
prove any new value of $h(N)$, and I did not exhaustively exclude a larger
Sidon set at any new $N$.  Values of $h(N)$ below are exact conversions of the
*tabulated* OEIS A003022 values, not independently reproved optimality claims.
There is no conflict with A003022.

## What each construction gives, for every prime power $q$

Write $k$ for the number of marks and $N$ for the smallest interval
$\{1,\ldots,N\}$ containing the supplied representatives.

* **Singer (1938):** a perfect difference set $D\subset\mathbb Z_v$, where
  $v=q^2+q+1$ and $|D|=q+1$.  Every nonzero residue modulo $v$ occurs exactly
  once as an ordered difference of distinct elements.  Thus $\{d+1:d\in D\}$
  is an integer Sidon set with
  $$k=q+1,\qquad N\le q^2+q+1.$$
  Taking least nonnegative representatives gives the explicit guarantee
  $h(q^2+q+1)\ge q+1$.  Here
  $$k^2-v=q,\qquad k-\sqrt v=\frac{q}{k+\sqrt v}>0.$$
  This identity uses square roots only as notation; no numerical square root
  is used in any comparison.

* **Bose–Chowla:** for primitive $\theta\in\mathbb F_{q^2}^\times$, set
  $D=\{\log_\theta(\theta+a):a\in\mathbb F_q\}\subset\mathbb Z_v$ with
  $v=q^2-1$ and $|D|=q$.  Its $q(q+1)/2$ unordered modular sums, including
  doubled elements, are distinct.  Indeed, a sum collision gives
  $(\theta+a)(\theta+b)=(\theta+c)(\theta+d)$; equality of two monic
  quadratics at degree-two $\theta$ forces the unordered pairs to agree.
  Least nonnegative representatives give
  $$k=q,\qquad N\le q^2-1,\qquad h(q^2-1)\ge q,$$
  and
  $$k^2-v=1,\qquad k-\sqrt v=\frac1{k+\sqrt v}>0.$$

For each computed representative I also give a generally smaller $N^*$.  It
is the exact minimum over images $uD+t\pmod v$ with $\gcd(u,v)=1$.  The full
sets, original residues, finite-field data, and affine parameters are in
`constructions256.json`; all 140 rows are summarized in
`construction_summary.csv`.  Since these are fixed explicit sets, they prove
$h(N)\ge k$ for every $N\ge N^*$.  Every row additionally satisfies the exact
integer inequality $k^2>N^*$, hence $h(N^*)>\sqrt{N^*}$.

## Completeness of the affine minimization

There is no heuristic pruning.  Fix a unit $u$ and sort the residues of $uD$
cyclically.  A cyclic translation chooses a cut.  If the gap at that cut has
length $g$, the integer representatives after the cut have diameter exactly
$v-g$; every translation occurs this way.  Therefore the best translation for
this $u$ uses the largest gap and has
$$N(v,u)=v-g_{\max}+1.$$
The generator enumerates **every** $u=1,\ldots,v-1$ with $\gcd(u,v)=1$ and takes
the minimum.  It also emits the winning $u$, winning cut (`best_start`), all
rotated residues, and the one-based witness.  Consequently $N^*$ is globally
minimal **within this stated affine family**.  It is not asserted to be
minimal over other inequivalent modular Sidon sets or over all constructions.

The run tested 1,292,000 unit multipliers.  The largest-gap argument covers
all cyclic cuts for each multiplier.  Direct certificate checking included
1,211,426 positive integer differences (and independently all unordered sums
with repetition).  For Singer records the checker enumerates all $v-1$
nonzero modular differences; for Bose–Chowla records it enumerates all
$q(q+1)/2$ modular sums.

## Exact comparison with A003022

OEIS A003022 tabulates the optimal Golomb-ruler lengths $a(k)$ for
$2\le k\le28$.  Because a Sidon set in $\{1,\ldots,N\}$ is exactly an integer
ruler of diameter at most $N-1$,
$$h(N)=\max\{k:a(k)\le N-1\}$$
while enough terms are available.  The table determines $h(N)$ through
$N=a(28)+1=586$.  The endpoint needs the elementary observation that deleting
an endpoint from a $(k+1)$-mark ruler of length $L$ leaves a $k$-mark ruler of
length at most $L-1$, so $a(k+1)\ge a(k)+1$; thus 29 marks are impossible at
$N=586$ as well.  I downloaded the b-file from
<https://oeis.org/A003022/b003022.txt> and saved it verbatim as
`A003022-b003022.txt`.  These upper bounds remain **tabulated input**.

Define the exact diameter overhead, when $a(k)$ is available, by
$$E=N^*-(a(k)+1).$$
Thus $E=0$ means that the constructed ruler attains the tabulated shortest
length for its own cardinality, even though my computation does not reprove
that no shorter ruler exists.

**Singer results through $q=27$.**  The exact-zero cases are
$$q=2,3,4,5,9,11,13,17,19,23,25,27.$$
The only positive overheads are
$$E(7)=1,\qquad E(8)=1,\qquad E(16)=2.$$
For every computed Singer row with $q\le27$, A003022 gives the cardinality
match $h(N^*)=q+1$.  In particular, my explicit 28-mark Singer set has
$N^*=586$, matching $a(28)=585$.

**Bose–Chowla results through $q=27$.**  The exact-zero cases are
$$q=2,3,5,17.$$
The remaining $(q,E)$ pairs are
$$(4,1),(7,3),(8,3),(9,3),(11,2),(13,5),(16,6),
 (19,11),(23,16),(25,27),(27,40).$$
Among all 29 constructions of either type with $N^*\le586$, 28 have tabulated
$h(N^*)=k$.  The unique exception is Bose–Chowla at $q=25$: its explicit
25-element set has $N^*=508$, while
$$h(508)=26,\qquad h(508)-k=1,$$
because $a(26)=492\le507$ and $a(27)=553>507$.  Moreover, my Singer $q=25$
witness has 26 marks at $N^*=493\le508$, so the lower half $h(508)\ge26$ is
reproduced by one of my own explicit certificates; only the exclusion of 27
marks relies on A003022.

For Bose–Chowla $q=27$, $N^*=594$ lies beyond the exact table range.  My
28-mark Singer $q=27$ set fits at $N=586$, hence independently proves
$h(594)\ge28$ and $h(594)-27\ge1$; the exact value of $h(594)$ is not
established.

The small-$q$ table follows.  The final column is exact where it is a bare
integer and only a lower bound where it carries $\ge$.

$a(k)$ denotes OEIS A003022; its tabulated range is $2\le k\le28$. $N^*$ is the exact affine minimum found here, and $E=N^*-(a(k)+1)$. A dash means the tabulated range does not determine $h(N)$.

| construction | $q$ | $k$ | period $v$ | $N^*$ | $E$ | $h(N^*)$ | $h(N^*)-k$ | lower bound at naive $N=v$ |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Singer | 2 | 3 | 7 | 4 | 0 | 3 | 0 | 4 |
| Bose--Chowla | 2 | 2 | 3 | 2 | 0 | 2 | 0 | 2 |
| Singer | 3 | 4 | 13 | 7 | 0 | 4 | 0 | 5 |
| Bose--Chowla | 3 | 3 | 8 | 4 | 0 | 3 | 0 | 4 |
| Singer | 4 | 5 | 21 | 12 | 0 | 5 | 0 | 6 |
| Bose--Chowla | 4 | 4 | 15 | 8 | 1 | 4 | 0 | 5 |
| Singer | 5 | 6 | 31 | 18 | 0 | 6 | 0 | 7 |
| Bose--Chowla | 5 | 5 | 24 | 12 | 0 | 5 | 0 | 6 |
| Singer | 7 | 8 | 57 | 36 | 1 | 8 | 0 | 10 |
| Bose--Chowla | 7 | 7 | 48 | 29 | 3 | 7 | 0 | 9 |
| Singer | 8 | 9 | 73 | 46 | 1 | 9 | 0 | 11 |
| Bose--Chowla | 8 | 8 | 63 | 38 | 3 | 8 | 0 | 10 |
| Singer | 9 | 10 | 91 | 56 | 0 | 10 | 0 | 12 |
| Bose--Chowla | 9 | 9 | 80 | 48 | 3 | 9 | 0 | 11 |
| Singer | 11 | 12 | 133 | 86 | 0 | 12 | 0 | 14 |
| Bose--Chowla | 11 | 11 | 120 | 75 | 2 | 11 | 0 | 13 |
| Singer | 13 | 14 | 183 | 128 | 0 | 14 | 0 | 16 |
| Bose--Chowla | 13 | 13 | 168 | 112 | 5 | 13 | 0 | 15 |
| Singer | 16 | 17 | 273 | 202 | 2 | 17 | 0 | 19 |
| Bose--Chowla | 16 | 16 | 255 | 184 | 6 | 16 | 0 | 19 |
| Singer | 17 | 18 | 307 | 217 | 0 | 18 | 0 | 20 |
| Bose--Chowla | 17 | 17 | 288 | 200 | 0 | 17 | 0 | 20 |
| Singer | 19 | 20 | 381 | 284 | 0 | 20 | 0 | 23 |
| Bose--Chowla | 19 | 19 | 360 | 258 | 11 | 19 | 0 | 22 |
| Singer | 23 | 24 | 553 | 426 | 0 | 24 | 0 | 26 |
| Bose--Chowla | 23 | 23 | 528 | 389 | 16 | 23 | 0 | 26 |
| Singer | 25 | 26 | 651 | 493 | 0 | 26 | 0 | $\ge28$ |
| Bose--Chowla | 25 | 25 | 624 | 508 | 27 | 26 | 1 | $\ge28$ |
| Singer | 27 | 28 | 757 | 586 | 0 | 28 | 0 | $\ge28$ |
| Bose--Chowla | 27 | 27 | 728 | 594 | 40 | — | — | $\ge28$ |

## Certificates, implementation, and reproduction

`constructions.py` uses deterministic integer finite-field arithmetic.  For
$q=p^m$ it chooses a base-field irreducible polynomial (SymPy's exact Rabin
test), chooses a quadratic/cubic extension polynomial with no root, and
verifies a primitive element by its multiplicative order.  Singer sets use the
trace-zero hyperplane; Bose–Chowla sets use a complete discrete-log table.
The modular and integer checks mean that the emitted certificates are valid
even without trusting those construction steps.

`verify_certificates.py` is a separate standard-library checker.  Starting
only from the JSON records, it verifies:

1. the complete modular Singer difference or Bose–Chowla sum certificate;
2. all positive integer differences and all sums $a+b$ with $a\le b$;
3. reconstruction of the emitted set from `original_D`, `best_unit`, and
   `best_start`;
4. the claimed minimum by a fresh exhaustive scan of every unit multiplier.

The mathematical generator/search/comparison arithmetic is integer-only.
`math.isqrt` is used for the CSV integer square-root column.  Timings use
integer nanoseconds, and floating-point values never decide a comparison.
The environment used Python 3.12.14 and SymPy 1.14.0.

Run these commands in this directory:

```bash
python3 -B constructions.py --qmax 256 --out constructions256.json > constructions256.log
python3 -B verify_certificates.py constructions256.json | tee verification256.log
python3 -B compare_tabulated.py | tee comparison_summary.txt
sha256sum -c SHA256SUMS
```

The complete final regeneration and independent verification took about 265
seconds in this VM.  `verification256.log` ends with:

```text
PASS: 140 constructions at 70 prime powers; max q=256; 1211426 integer positive-difference checks; 1292000 complete unit-multiplier scans.
Each witness passed both integer-sum and integer-difference checks; each original modular certificate and affine minimum passed independently.
```

Files:

- `constructions256.json`: full modular data and explicit integer witnesses;
- `witnesses_small.md`: every optimized witness through $q=27$ in readable form;
- `construction_summary.csv`: all 140 exact rows and comparison columns;
- `comparison_small.md`, `comparison_summary.txt`: generated small-$q$ outputs;
- `constructions256.log`: complete generation trace;
- `verification256.log`: independent checker result;
- `A003022-b003022.txt`: tabulated comparison source, not a proof;
- `SHA256SUMS`: hashes of the final artifacts.

## What was not established

* No new exact entry of $h(N)$, no exhaustive exclusion search beyond the
  published table, and no extension of A003022.
* No upper bound sharper than the quoted literature, and no progress on the
  infinitary $N^\varepsilon$ conjecture itself.
* No optimality claim outside the explicitly defined affine family.  I used
  one deterministic finite-field representative per construction and $q$;
  I did not enumerate all inequivalent Singer or Bose–Chowla sets.
* No exact comparisons from A003022 past its range.  In particular,
  $N\ge587$ is not assumed to have known $h(N)$ merely because $a(28)$ is
  tabulated.  Where possible I give explicit lower bounds from my own sets.
* The stopping point $q=256$ is a computational scope choice, not a claim
  that the next prime power is infeasible.

No value here conflicts with the tabulated A003022 data or with the stated
Singer lower-bound asymptotic.
