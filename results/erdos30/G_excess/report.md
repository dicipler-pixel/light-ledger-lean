# Erdős Problem 30: certified excess records from Sidon witnesses

## Result

I obtained a **lower-bound counterexample hunt beyond the exact table**, not a new maximality proof.

For every integer record site listed below, an explicit Golomb ruler was checked by two independent programs, using both distinct-difference and distinct-sum definitions of a Sidon set. The strongest result is

\[
 h(4118064)\ge 2046,\qquad
 h(4118064)-\left\lfloor\sqrt{4118064}\right\rfloor\ge17,
\]
and, without the floor,
\[
 h(4118064)-\sqrt{4118064}>16.
\]

The first excess beyond the order-28 tabulated range is
\[
 h(624)\ge29,\qquad h(624)-\lfloor\sqrt{624}\rfloor\ge5.
\]
Here \(\lfloor\sqrt{624}\rfloor=24\), since \(24^2=576\le624<625=25^2\).

These are genuine lower bounds on \(h\), so they falsify numerical extrapolations such as “\(h(N)-\lfloor\sqrt N\rfloor\le4\) for all \(N\)” or “...at most 16”. They do **not** contradict \(h(N)=\sqrt N+O(1)\), and they do not prove equality in any displayed lower bound.

Within the selected published ruler inputs through order 3999, the exhaustive integer scan found strict record lower bounds \(0,1,2,\ldots,17\), largest \(17\). It scanned every integer
\(1\le N\le15875645\). The last order used in the metadata has span \(L_{3999}=15875644\).

## Ruler-to-Sidon reduction and the exact quantity scanned

A Golomb ruler \(R=\{0=r_1<\cdots<r_k=L\}\) has all nonzero differences distinct. Therefore
\[
 R+1=\{r_1+1,\ldots,r_k+1\}\subseteq\{1,\ldots,L+1\}
\]
is a Sidon set of size \(k\). The same set works in \(\{1,\ldots,N\}\) for every \(N\ge L+1\).

Define the selected input lengths \(L_k\) as follows.

* For \(1\le k\le28\), use the length in OEIS A003022 and the explicit marks in OEIS A106683. A003022's minimality is **tabulated**, not reproved here.
* For \(29\le k\le3999\), choose the shortest metadata line of that order in Tomas Rokicki and Gil Dogon's published `golomb-all-{00,01,02,03}` files, and use the corresponding explicit ruler in `rulers-all-{00,01,02,03}.zip`. These are published constructions, not rulers discovered by this computation, and no “possibly optimal” assertion from the source is used.

Set \(L_0=-1\) only as a notational convenience and define
\[
 \ell(N)=\max\{k\in\{0,\ldots,3999\}:L_k+1\le N\}.
\]
Then \(\ell(N)\le h(N)\), and with exact integer square roots,
\[
 D(N):=\ell(N)-\operatorname{isqrt}(N)
 \le h(N)-\lfloor\sqrt N\rfloor.
\]
Here `isqrt` is Python's exact integer square root; no floating-point operation occurs.

A strict record means \(D(N)>\max_{1\le M<N}D(M)\). The implementation increments the order exactly when \(L_k+1\le N\) and visits every integer \(N\) in the stated range. This is an exhaustive scan **of the selected rulers and integer \(N\)**, not an exhaustive search over Sidon sets.

For \(N\le586\), using A003022's tabulated minimality gives \(\ell(N)=h(N)\), so the first five rows reproduce the exact-table history and its maximum floor-excess 4. Beyond that tabulated range, including at \(N=624\), \(D(N)\) is generally only a lower bound because \(h(N)\) is not known exactly here.

## All strict record lower bounds

The `differences` column is the independently recomputed number of distinct positive differences, necessarily \(\binom{k}{2}\). The validators also checked \(\binom{k+1}{2}\) distinct sums \(a+b\), \(a\le b\); those counts are in `results/excess_records.csv`.

| new lower bound \(D\) | first \(N\) in this scan | order \(k\) | span \(L\) (ruler maximum) | differences |
|---:|---:|---:|---:|---:|
| 0 | 1 | 1 | 0 | 0 |
| 1 | 2 | 2 | 1 | 1 |
| 2 | 7 | 4 | 6 | 6 |
| 3 | 35 | 8 | 34 | 28 |
| 4 | 217 | 18 | 216 | 153 |
| 5 | 624 | 29 | 623 | 406 |
| 6 | 2374 | 54 | 2373 | 1431 |
| 7 | 6779 | 89 | 6778 | 3916 |
| 8 | 17125 | 138 | 17124 | 9453 |
| 9 | 29202 | 179 | 29201 | 15931 |
| 10 | 80637 | 293 | 80636 | 42778 |
| 11 | 122993 | 361 | 122992 | 64980 |
| 12 | 277265 | 538 | 277264 | 144453 |
| 13 | 352354 | 606 | 352353 | 183315 |
| 14 | 672328 | 833 | 672327 | 346528 |
| 15 | 1684485 | 1312 | 1684484 | 860016 |
| 16 | 2514887 | 1601 | 2514886 | 1280800 |
| 17 | 4118064 | 2046 | 4118063 | 2092035 |

In particular, the order-29 witness has marks
```text
0 7 11 31 43 53 100 121 144 150 202 220 229 268 284
285 356 371 390 416 430 465 467 528 582 590 595 620 623
```
Its 406 distinct differences and 435 distinct sums were both checked. Its translate by 1 lies in \(\{1,\ldots,624\}\).

The order-2046 witness is too long to reproduce conveniently here, but is included in full in `results/record_witnesses.txt` and `results/excess_summary.json`. Select it with
```bash
awk '$1 == 2046' results/record_witnesses.txt
```
Its final marks are `... 4111735 4117407 4117739 4118063`, and it has \(2092035=\binom{2046}{2}\) distinct differences and \(2094081=\binom{2047}{2}\) distinct sums.

At its first record site,
\[
 2029^2=4116841\le4118064<4120900=2030^2,
\]
so \(\lfloor\sqrt{4118064}\rfloor=2029\), while \(2046-2029=17\). Also \(\sqrt{4118064}<2030\), hence \(h(4118064)-\sqrt{4118064}>2046-2030=16\).

## Every interval attaining the final 17-record

All ten intervals below were computed exactly. Every representative ruler was fully validated; the full record/ruler map is `results/excess_record_runs.csv`.

| start \(N\) | end \(N\) inclusive | order \(k\) | span \(L_k\) |
|---:|---:|---:|---:|
| 4118064 | 4120899 | 2046 | 4118063 |
| 9362014 | 9363599 | 3076 | 9362013 |
| 9369153 | 9369720 | 3077 | 9369152 |
| 9372780 | 9375843 | 3078 | 9372779 |
| 10423035 | 10426440 | 3245 | 10423034 |
| 10429627 | 10432899 | 3246 | 10429626 |
| 10438385 | 10439360 | 3247 | 10438384 |
| 10444586 | 10445823 | 3248 | 10444585 |
| 11747290 | 11751183 | 3444 | 11747289 |
| 14252536 | 14258175 | 3792 | 14252535 |

The ten intervals contain 26481 integer values of \(N\). No larger record occurs later in the scan through \(N=15875645\).

## Witness completeness and independent checks

For each ruler used at any running-record site, the programs assert:

1. exactly \(k\) strictly increasing integer marks, minimum 0 and maximum \(L_k\);
2. all \(k(k-1)/2\) positive differences are distinct;
3. all \(k(k+1)/2\) sums \(a+b\), \(a\le b\), are distinct.

There are 168 distinct rulers needed at some running-record site, not just the 18 strict-first representatives. All 168 pass both implementations:

* `excess_audit.py`: Python integer sets, direct enumeration of every pair;
* `verify_record_witnesses.cpp`: independent C++ implementation using direct bit-array membership for differences and sums.

Thus every reported record interval is backed by its actual checked representative, including later regain intervals with different orders. Any nominal larger strict record would itself introduce another candidate that the same loop validates; none occurs in these inputs. This completeness concerns the **record-envelope calculation only**, not maximality of any ruler or of \(h(N)\).

## Reproduction

The input archives and OEIS b-files are included under `data/`, with hashes in `data/SHA256SUMS`. To regenerate results without network access, run from this directory:

```bash
python3 excess_audit.py --data data --out results | tee results/excess_audit.log
mkdir -p .scratch
g++ -O2 -std=c++17 -Wall -Wextra -pedantic \
  verify_record_witnesses.cpp -o .scratch/verify_record_witnesses
.scratch/verify_record_witnesses results/record_witnesses.txt \
  > results/verify_record_witnesses.log
sha256sum -c data/SHA256SUMS
```

The expected final lines are:
```text
largest: 17 N range 4118064 14258175 number of integer N 26481 number of intervals 10
ALL 168 RECORD-ENVELOPE RULERS PASS (independent C++ checker)
```

To redownload the exact public inputs instead, run `./fetch_data.sh`; it checks the pinned SHA-256 hashes. Output and input hashes are also in `results/SHA256SUMS`.

## Sources and provenance

* OEIS **A003022**, “Length of shortest (or optimal) Golomb ruler with \(n\) marks”, b-file `https://oeis.org/A003022/b003022.txt`. Used for orders 2–28; its optimality is treated as tabulated.
* OEIS **A106683**, rows 1–28 of explicit optimal-ruler marks, `https://oeis.org/A106683/b106683.txt`. Their Sidon property is independently checked here.
* Tomas Rokicki and Gil Dogon, *Possibly Optimal Golomb Rulers Calculated for 160 to 40,000 Marks*, `https://cube20.org/golomb/`. This page documents the metadata format and construction labels `pp` and `ap`; the downloaded files supply the explicit rulers through order 3999 used here.
* Singer (1938) and Bose–Chowla underlie the construction families documented by Rokicki–Dogon; no new finite-field construction is claimed in this report.

## What was not established

* No new exact value \(h(N)\), no new optimal Golomb ruler, and no exhaustive exclusion of larger Sidon sets.
* In particular, \(h(624)\) may exceed 29 and \(h(4118064)\) may exceed 2046. The words “record” and “attaining” refer to \(D(N)\) and its certified witnesses, not to equality of \(\ell(N)\) with \(h(N)\).
* This does not identify the first actual \(N\) with floor-excess 5: values between the exact-table frontier and 624 are not settled here. The displayed \(N=624\) is the first such site in this selected lower-bound scan.
* No optimality or minimality assertion is inferred from Rokicki–Dogon's “possibly optimal” terminology; only direct witness validation and exact finite arithmetic are mine.
* Orders above 3999 and \(N>15875645\) were not scanned. No asymptotic growth law, bounded-error disproof, or progress on the \(N^\varepsilon\) exponent is inferred from this finite sequence of construction lower bounds.
