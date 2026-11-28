# Lower-bound excess records: how far `h(N) − ⌊√N⌋` is *known* to reach

**COMPUTATION**, lower bounds only. Using the published ruler tables (A003022/A106683 for `k ≤ 28`,
Rokicki–Dogon's best constructions for `29 ≤ k ≤ 3999`), every integer `1 ≤ N ≤ 15,875,645` is scanned
for strict records of the certified excess `D(N) = ℓ(N) − ⌊√N⌋`, where `ℓ(N) = max{k : L_k + 1 ≤ N}`
and `L_k` is the length of the selected `k`-mark ruler.

$$D(N) \le h(N) - \lfloor\sqrt N\rfloor,\qquad
h(4118064) \ge 2046,\qquad h(624) \ge 29.$$

The eighteen strict records are `d = 0…17`, first attained at

| `d` | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 |
|---|---|---|---|---|---|---|---|---|---|---|
| `N` | 1 | 2 | 7 | 35 | 217 | 624 | 2374 | 6779 | 17125 | 29202 |
| `k` | 1 | 2 | 4 | 8 | 18 | 29 | 54 | 89 | 138 | 179 |

| `d` | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 |
|---|---|---|---|---|---|---|---|---|
| `N` | 80637 | 122993 | 277265 | 352354 | 672328 | 1684485 | 2514887 | 4118064 |
| `k` | 293 | 361 | 538 | 606 | 833 | 1312 | 1601 | 2046 |

The arithmetic at the top: `24² ≤ 624 < 25²`, and `2029² = 4,116,841 ≤ 4,118,064 < 4,120,900 =
2030²`, so `2046 − ⌊√4,118,064⌋ = 17` and `2046 − √4,118,064 > 16`.

**What this settles.** Any claim of the shape "`h(N) − ⌊√N⌋ ≤ 4` for all `N`" (true on the tabulated
range, see [`../B_table_audit`](../B_table_audit/report.md)) or "`≤ 16`" is false. The excess
certifiably grows. Put beside the Erdős–Turán bound that [`../A_upper_bounds`](../A_upper_bounds/report.md)
proves (`h(N) ≤ √N + N^{1/4} + 1`), the truth at the far end of this scan is bracketed:

$$17 \;\le\; h(4118064) - \lfloor\sqrt{4118064}\rfloor \;\le\; 2075 - 2029 \;=\; 46 .$$

**What it does not settle:** `h(624)` may exceed 29 and `h(4,118,064)` may exceed
2046 — these are lower bounds, not values; `N = 624` is the first record *in this scan*, not the first
`N` whose true excess is 5, since nothing between 587 and 624 is decided here. No upper bound and no
asymptotic statement is made, and none follows.

**Provenance.** The `29 ≤ k ≤ 3999` rulers are Tomas Rokicki and Gil Dogon's constructions from
<https://cube20.org/golomb/>, which calls them *possibly* optimal — a claim this work does not use.
Only the explicit rulers are used, and every one is re-verified as a Sidon set here.

## What I checked

`check_excess.py` (10 assertions, 0 failures): all **168** rulers in `results/record_witnesses.txt`
are Sidon with the stated size and diameter, tested from the definition, including the 2046-mark one
of diameter 4,118,063; `L_k` rebuilt from the metadata alone (shortest line per order) plus A003022,
and the scan re-run over the full `1…15,875,645` — **all eighteen record rows reproduce exactly**;
and the square-root arithmetic re-done in integers. Nothing here calls the member's code.

```sh
bash fetch_data.sh        # ~22 MB of published zips, not vendored
python3 check_excess.py
```

The independent scan takes about 20 s. `results/excess_records.csv` is the table;
`results/record_witnesses.txt` holds every ruler actually used, one per line; `verify_record_witnesses.cpp`
is the member's second, independent checker.
