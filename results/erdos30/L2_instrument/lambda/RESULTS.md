# d7 / m7 -- exact multiplicity cap, saturation degree, and the tables

## 0. What is in this directory

| file | content |
|---|---|
| `rig.py` | helper functions (gap list, exact max window count) |
| `mult_main.py` | the enumeration: all units `u` of `Z_v`, all 70 Singer sets, `t = 4..8`; writes `multiplicity.json` |
| `multiplicity.json` | raw exact integers per (q,t): `sum_u H_r`, `sum_u H_{r-1}`, `sum_u W_r`, `maxN`, `Gamma` |
| `cells_summary.json` | per-cell record: `p_r`, `lambda_r`, `Gamma`, `maxN`, `m_c`, Golomb cap, `identity_ok` |
| `verify_sat.py` | independent brute-force replay at q=16,25 and exact check of `E[P_M(N)] = p_r` |
| `RESULTS.md` | this file |

Replay:  `python3 mult_main.py` (142 s, prints one line per q) then
`python3 verify_sat.py`.  Nothing here imports a repo module.

## 1. Conventions, verified against the repo's published exact numbers

`D` = Singer set with `v = q^2+q+1`, `k = q+1`; `u` runs over all `phi(v)` units of `Z_v`;
gaps `g_i` cyclic, `sum_i g_i = v`; `W_r(u) = #{i : g_i >= r}`, `H_r(u) = sum_i (g_i-r)_+`;
`p_r = (sum_u H_r)/(phi(v) v)`, `lambda_r = (sum_u W_r)/phi(v)`;
`N_a(u) = #(uD cap [a,a+r-1])`, `maxN(r) = max_{u,a} N_a`, `Gamma = max_{u,i} g_i(u)`.

Three exact agreements with the accepted record at `q = 64`: `Gamma = 568`; `p_558 = 5/149796`;
`lambda_559 = 1/72`.  And `lambda_r = v(p_{r-1}-p_r)` holds **exactly in all 350 cells**
(integer arithmetic, no floating point anywhere).

## 2. The three lemmas

See `proof.md`.  In one line each:

* **L1 (distinct distances).** In a `(v,k,1)` difference set each unordered pair has a distinct
  circular distance, so a window of `r` consecutive residues holds at most
  `B(r) = (1+sqrt(1+8 min(r-1,(v-1)/2)))/2` points.
* **L2 (saturation is exact and early).** With `M = maxN`, `value(m) = p_r` for all
  `m >= M + (M even)`, so `eff(m_c) = 1` and `m_c = M + (M even) <= 2 + sqrt(2r)`.
* **L3 (constraint truncation, as a relaxation).** Dropping the constraints `n > M` keeps the
  certificate valid (`supp(N) subset [0,M]`) and can only raise its value; it never lowers it, and at
  `m = M` it gives `eff = 1` exactly with no parity correction.  (The tempting form "constraints with
  `n > M` are vacuous" is FALSE: they do not see an atom but they still restrict `c`.)  Measured gain:
  `(25,5)` degree 8 goes from `-5686/3427515` to `+1919/5524200`, `(25,4)` degree 8 from `89039/13710060`
  to `5407/546840`.  See `proof.md` §9, `trunc_lp.py`, `trunc_witness.py`.

## 3. The tables (all exact)

`Gamma` (the true largest gap, for all 70 Singer sets) and the per-cell data are in
`cells_summary.json`; `Gamma < 2q^{3/2}+2` with `Gamma/(2q^{3/2}+2) <= 0.643` and
`Gamma/q <= 15.36` (`13.49` at `q = 256`).

Nondegenerate cells (`p_r > 0`): 278 of 350 (the 72 others have `r >= Gamma`, hence `p_r = 0`).

| `t` | nondegenerate cells | `max maxN/t` | `max m_c/t` | Golomb cap `/t` |
|---:|---:|---:|---:|---:|
| 4 | 63 | 4.25 (q=239) | 4.25 | 11.25 |
| 5 | 60 | 3.80 (q=239) | 3.80 | 10.20 |
| 6 | 57 | 3.67 (q=256) | 3.83 | 9.17 |
| 7 | 51 | 3.29 (q=256) | 3.29 | 8.57 |
| 8 | 47 | 3.13 (q=227) | 3.13 | 8.00 |

`smallest integer C with C t >= m_c in every nondegenerate cell: 5.`

**So on the whole data range `value(5t) = p_r` exactly, i.e. `eff(5t) = 1`** (not merely `>= 1/2`).

## 4. Cross-check against the repo's independently computed saturation degrees

`surface_combined.json` carries `saturates_at`.  On the 38 cells it decided that also lie in my grid,
`m_c = maxN + (maxN even)` holds **38 of 38, no exception**; the other 15 overlapping cells have
`saturates_at = None` (not reached inside that run's degree budget).

## 5. Scope, stated up front

* `eff(m) = 1` at saturation is **not** a bound on `p_r`: `value(m) <= p_r` always, so the degree at
  which the ladder becomes exact is the degree at which it stops conveying information.
* What is proved for **all** `q` is saturation at degree `<= 2+sqrt(2tq)`; what is computed for
  `q <= 256, t = 4..8` is saturation at degree `<= 5t`.
* The step from `5t` (data) to `Ct` for all `q` is exactly a **local-density bound**
  `max_I |uD cap I_{tq}| <= C t`; `L1` gives `sqrt(2tq)` for it and nothing better comes from
  pair-distance rigidity.
