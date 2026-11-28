# Exact maxima of modular Sidon sets in `Z_v`, `1 <= v <= 100`

## Scope and result

This is a **cyclic finite-model computation**, not a computation of the interval
function `h(N)` in Erdos Problem 30.  It does not extend A003022, prove any new
interval maximality statement, or address the asymptotic conjecture.  The reason
for computing it is that Singer and Bose--Chowla are cyclic constructions, so the
cyclic table gives an exact finite baseline against which their sizes can be
checked without confusing modular and interval Sidon conditions.

For nonempty `A subset Z_v`, use the directed-difference definition: every
nonzero residue has **at most one** ordered representation `a-b` with `a,b in A`
and `a != b`.  Let `m(v)` be the maximum possible `|A|`, and define the elementary
integer upper bound

```
b(v) = max { k >= 1 : k(k-1) <= v-1 }.
```

There is a one-way connection to the original problem.  On the representatives
`0,...,v-1`, every modular witness is also an integer Sidon set: equal integer
sums would reduce to equal modular sums.  Adding 1 therefore puts the set in
`{1,...,v}` and certifies the lower bound `h(v) >= m(v)`.  These lower bounds are
generally weak and are not exact interval values.  Conversely, reduction of an
interval Sidon set can create modular collisions, so none of the cyclic upper
bounds below implies an interval upper bound.

The computation establishes, exactly:

* `m(v) = b(v)` for every `1 <= v <= 100` **except** the following 33 moduli:

  ```
  22;
  32, 33, 34;
  43, 44, 45, 46, 47;
  58, 59, 60, 61, 62;
  74, 75, 76, 77, 78, 79;
  81, 82, 83, 84;
  92, 93, 94, 95, 96, 97, 98, 99, 100.
  ```

* At each of those 33 moduli, `m(v) = b(v)-1` (never lower).

The complete table, with an explicit maximizing witness for every `v`, the failed
larger-target node counts, and timing-only integer microsecond fields, is in
[modular_1_100.csv](modular_1_100.csv).  A compact machine-readable version of the
main formula and construction comparisons is [summary.json](summary.json).

For example:

| `v` | `b(v)` | exact `m(v)` | maximizing witness found | excluded larger target (search calls) |
|---:|---:|---:|:---|:---|
| 21 | 5 | 5 | `{0,1,4,14,16}` | none needed |
| 22 | 5 | 4 | `{0,1,3,7}` | size 5: 337 |
| 31 | 6 | 6 | `{0,1,3,8,12,18}` | none needed |
| 32 | 6 | 5 | `{0,1,3,7,12}` | size 6: 3,428 |
| 43 | 7 | 6 | `{0,1,3,7,12,20}` | size 7: 37,899 |
| 91 | 10 | 10 | `{0,1,3,9,27,49,56,61,77,81}` | none needed |
| 92 | 10 | 9 | `{0,1,3,7,12,20,43,67,77}` | size 10: 31,037,187 |
| 99 | 10 | 9 | `{0,1,3,7,12,20,30,46,78}` | size 10: 102,721,647 |
| 100 | 10 | 9 | `{0,1,3,7,12,20,30,64,79}` | size 10: 83,587,165 |

Thus, for instance, the modular statement at `v=100` is both that the displayed
9-set is valid and that exhaustive search excludes every 10-set.  This says
nothing about maximum Sidon subsets of the integer interval `{1,...,100}`.

## Why the two modular definitions agree

The directed-difference condition is equivalent to distinctness of all sums
`a+b mod v` over unordered pairs with repetition.  This includes even moduli and
2-torsion; no odd-order hypothesis is hidden.

If unequal multisets `{a,b}` and `{c,d}` have `a+b=c+d`, put

```
delta = a-c = d-b.
```

If `delta=0`, the multisets are equal.  Otherwise `(a,c)` and `(d,b)` are two
ordered pairs with nonzero difference `delta`.  They are distinct ordered pairs,
since equality of those pairs would again make the original multisets equal.
Conversely, unequal ordered pairs `(a,b) != (c,d)` with the same nonzero
difference give `a+d=c+b`; equality of the two relevant sum multisets would force
the ordered pairs to agree or the difference to be zero.

As a separate computational check, `verify.py` evaluated both definitions on
**every subset** of `Z_v` for every `v <= 16`; they agreed in every case.

## Exact comparison with Singer and Bose--Chowla

For a prime power `q`, Singer's construction gives size `q+1` in
`Z_(q^2+q+1)`, and Bose--Chowla gives size `q` in `Z_(q^2-1)`.  These existence
theorems are background from the problem statement; I did not rederive them here.
My search independently found and checked its own witnesses at all construction
moduli in range.

The notation below is `modulus : construction size = my computed m(v)`.

| prime power `q` | Singer | Bose--Chowla |
|---:|:---|:---|
| 2 | `7 : 3 = 3` | `3 : 2 = 2` |
| 3 | `13 : 4 = 4` | `8 : 3 = 3` |
| 4 = `2^2` | `21 : 5 = 5` | `15 : 4 = 4` |
| 5 | `31 : 6 = 6` | `24 : 5 = 5` |
| 7 | `57 : 8 = 8` | `48 : 7 = 7` |
| 8 = `2^3` | `73 : 9 = 9` | `63 : 8 = 8` |
| 9 = `3^2` | `91 : 10 = 10` | `80 : 9 = 9` |

All 14 comparisons saturate `b(v)`.  This is also immediate exactly: Singer has
`(q+1)q = q^2+q = v-1`, while for Bose--Chowla, `q >= 2` gives
`q(q-1) <= q^2-2 = v-1 < q(q+1)`, so `b(v)=q`.  The next construction moduli are
outside my searched range (`q=11` gives `v=133` and `v=120`).  No interval
`h(N)` comparison is inferred from this cyclic table.

## Completeness of the maximality search

The implementation is [modular_sidon.cpp](modular_sidon.cpp), a single
fixed-cardinality depth-first search using only integer/bit operations.

1. **Difference bound.**  A `k`-set has `k(k-1)` ordered pairs of distinct
   elements.  Their differences must be distinct nonzero residues, proving
   `k(k-1) <= v-1`.  The code computes `b(v)` by integer multiplication, not a
   floating square root.

2. **Translation loses nothing.**  For `target >= 1`, translate any putative
   Sidon set so that one element is 0.  Translation preserves the property and
   cardinality.  It therefore suffices to enumerate sets `{0=x_0<x_1<...<x_t}`
   with all other representatives in `1,...,v-1`.

3. **Reflection loses nothing.**  The first-branch restriction
   `x_1 <= floor(v/2)` is complete.  If a translated representative has
   `x_1 > floor(v/2)`, all its positive elements exceed `v/2`.  Reflecting the
   whole set (`x -> -x mod v`) fixes 0 and makes every positive element less
   than `v/2`; in particular the new least positive element is at most
   `floor(v/2)`.  Reflection preserves Sidon sets.  One of the two orientations
   is therefore searched.

4. **Every candidate extension is exact.**  On adding `x` to a partial set `A`,
   the code inserts `(x-a) mod v` and `(a-x) mod v` for every `a in A`.  It rejects
   precisely if any residue was already used or occurs twice among these new
   differences.  A local rollback list removes exactly the bits inserted for
   that candidate.  Partial Sidon sets are hereditary, so no prefix of a valid
   target can be discarded except by the proved symmetry reductions.

5. **Ascending enumeration is exhaustive and duplicate-free.**  Increasing
   representatives enumerate every sorted set containing 0 once.  The only other
   pruning is the exact remaining-candidate count: if fewer elements remain than
   are needed to reach the target, the branch cannot succeed.

6. **Descending targets prove maximality.**  For each `v`, the code starts at
   `target=b(v)`.  A failed search exhausts every set of that target after the
   normalizations above.  It then decrements the target.  The first successful
   target is therefore maximum; every larger target down from `b(v)` is recorded
   in `failed_target_nodes`.

No timeout, random seed, floating comparison, or heuristic cut participates in a
maximality decision.  Timings are output only as diagnostics.

### Bug found during validation

The first prototype used one shared rollback vector.  A recursive call could
clear its caller's list, leaving stale difference bits after backtracking.  That
version incorrectly rejected a size-5 Singer witness modulo 21.  I replaced it
with a rollback vector local to each candidate, discarded the prototype output,
and regenerated the table.  The regression, independent enumeration, and the
no-reflection run below all apply to the corrected search.  This incident is why
none of the preliminary `v <= 30` output is used as evidence.

## Independent checks actually run

* **`verify.py`, all 100 rows:** recomputed every `b(v)` using integer products;
  checked the witness size/range/distinctness; checked all `k(k-1)` directed
  differences; and checked all `k(k+1)/2` unordered sums with repetition.
  Result: **100/100 pass both definitions**.
* **Full-powerset audit:** for every `v <= 16`, independently enumerated every
  subset without translation or reflection, compared the two definitions on
  every subset, and recomputed the exact maximum.  All agreed with the C++ table.
* **Unpruned fixed-size decisions:** for every `v <= 34` initially, and then
  every `v <= 47`, independently used `itertools.combinations` with no tree
  pruning.  Both searches agree with all successful sizes and all larger-size
  exclusions.  The largest independently excluded case is **`v=47`, target 7**.
  See [verification_1_47.log](verification_1_47.log).
* **Reflection audit:** compiled the same search with `-DNO_REFLECTION`, which
  removes the first-branch reflection restriction, and ran every `48 <= v <= 100`
  again.  All 53 maximum sizes and all failed target levels agree with the main
  run.  Both sets of witnesses pass the independent modular checkers.  See
  [noreflect_comparison.log](noreflect_comparison.log) and
  [noreflect_witness_verification.log](noreflect_witness_verification.log).
* **Determinism regression:** rebuilding after adding the validation-only macro
  reproduced every non-timing field for `v=1..47`, including witnesses and node
  counts, exactly.

The full failure tree is not serialized as a separate proof object.  The upper
certificate consists of the short source, the completeness argument above, the
recorded node counts, and the independent checks; replaying the commands below
reconstructs it.

## Measured search growth and stopping point

The main run through 100 made **640,553,398** calls in total, of which
**640,489,313** were in failed larger-target searches.  The sum of its integer
per-modulus timing fields was 271,895,528 microseconds (timing only).  Selected
exclusion costs are:

| failed decision | search calls |
|:---|---:|
| `v=22`, size 5 | 337 |
| `v=32`, size 6 | 3,428 |
| `v=43`, size 7 | 37,899 |
| `v=58`, size 8 | 290,174 |
| `v=74`, size 9 | 2,936,244 |
| `v=81`, size 9 | 11,220,720 |
| `v=92`, size 10 | 31,037,187 |
| `v=99`, size 10 | 102,721,647 |
| `v=100`, size 10 | 83,587,165 |

I stopped the certified table at `v=100`.  I did **not** attempt a complete
`v=101` decision and do not claim that modulus impossible or computationally
infeasible.  The growth above is simply the measured reason for choosing this
finite stopping point.  The no-reflection validation run on rows 48--100 made
648,266,207 calls versus 640,292,100 for the main search on those rows; as
expected, symmetry changes work, not the answers.

## Reproduction commands

Run from this directory.  Mathematical decisions use integers and arbitrary-size
Python integers; no float decides a comparison.

```bash
g++ -O3 -std=c++17 -Wall -Wextra -pedantic modular_sidon.cpp -o modular_sidon
./modular_sidon 100 > modular_1_100.csv

python3 verify.py modular_1_100.csv --powerset-max 16 --decision-max 47 \
  | tee verification_1_47.log

python3 summarize.py

g++ -O3 -DNO_REFLECTION -std=c++17 -Wall -Wextra -pedantic \
  modular_sidon.cpp -o modular_sidon_noreflect
./modular_sidon_noreflect 100 48 > modular_noreflect_48_100.csv
python3 compare_noreflect.py | tee noreflect_comparison.log
python3 verify.py modular_noreflect_48_100.csv --powerset-max 0 --decision-max 0 \
  | tee noreflect_witness_verification.log

sha256sum -c SHA256SUMS
```

The compiler used here was `g++ (conda-forge gcc 16.2.0-7) 16.2.0`; Python was
3.12.14.  File hashes are recorded in [SHA256SUMS](SHA256SUMS).

## What was not established

* No new value of the **integer-interval** `h(N)`, and no extension of the exact
  A003022/Golomb-ruler table.
* No interval translation of the cyclic nonexistence cases: integer differences
  can become equal modulo `v`, so an interval Sidon set need not remain modular
  Sidon under reduction.
* No cyclic maximum beyond `v=100`, and no classification or enumeration of all
  optimal sets (only one maximizing witness per `v`).
* No new proof of the Singer/Bose--Chowla existence theorems or of Erdos--Turan,
  Balogh--Furedi--Roy, or Carter--Hunter--O'Bryant upper bounds.
* Nothing about whether `h(N)=sqrt(N)+O_eps(N^eps)`, nor a proof or disproof of
  the stronger bounded-error form.
