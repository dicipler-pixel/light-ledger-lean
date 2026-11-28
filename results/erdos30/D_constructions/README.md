# Singer and Bose–Chowla, made explicit and affine-minimised

**COMPUTATION**, construction side only. One Singer set and one Bose–Chowla set for each of the 70
prime powers `q ≤ 256` (140 sets), each carried to the smallest integer interval containing any
invertible affine image `uD + t mod v`.

- Singer: `v = q²+q+1`, `|D| = q+1`; Bose–Chowla: `v = q²−1`, `|D| = q`.
- The affine minimum is exact within the family: for fixed `u` the best translate has diameter
  `v − (largest circular gap)`, and every unit `u` is enumerated (`1,292,000` multiplier scans).
- `N*` is minimal **in this family only** — not over all modular Sidon sets, and not over all
  constructions.

What it contributes to the rest of this directory: the `q = 27` Singer set is a 28-mark integer
Sidon set of diameter 585, i.e. an explicit witness attaining `a(28)`; and of the 29 constructions
with `N* ≤ 586`, exactly 28 have `h(N*) = k` against the tabulated table, the single exception being
Bose–Chowla `q = 25` at `N* = 508` with `k = 25` while `h(508) = 26`.

I rechecked this independently: every witness is integer-Sidon with `N = diameter + 1`, every
`original_D` is a modular Sidon set, and `N*` recomputed from scratch (all `v ≤ 60` plus the large
moduli of `q = 23,25,27`) agrees everywhere.

```sh
python3 -B verify_certificates.py constructions256.json   # ~3 min, 1.2M difference checks
python3 -B compare_tabulated.py                            # needs ../fetched/A003022.txt
```
