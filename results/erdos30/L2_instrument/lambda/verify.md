# m6 (d5) — independent replay ledger, and three scope corrections

Everything below is computed by my own code (`core.py`, `lp.py`), written from scratch: it imports
no project module, and uses `fractions.Fraction` / exact `sympy` rational simplex throughout.
Raw data: `replay_cells.json` is superseded by `replay_lp.json`, `replay_C.json`, `replay_C2.json`,
`replay_model.json`, `replay_ratio.json`, `poisson65.json`, `poisson65_large.json`, `summary.json`.

Engines:
* `core.py` — gap/window machinery. `H_L(u) = sum_i (g_i - L)_+`; the law of `N_a^(L)` per image comes
  from the gap vector alone (interior positions of gap `i`, `N_a >= m  <=>  P(i,m) <= s+L-1`), which is
  `O(k)` per image instead of `O(v)`. Validated against direct enumeration on 7 units × 5 window
  lengths at `q = 16` (exact agreement of the full histogram), and it reproduces `F_1 = kL/v` exactly.
* `lp.py` — exact primal ladder LP `max c.F s.t. sum_j c_j (n)_j <= -1`, solved on a reduced node set,
  then **every** constraint `n = 1..k` rechecked in rationals (enlarge on violation). Since the optimum
  returned is feasible for the full node set, the reduced-node optimum is also an upper bound and hence
  the exact value. Two-sided: the dual measure `y >= 0` with `sum_n y_n (n)_j = F_j` is recomputed and
  checked against `value = 1 - mass`; this held in **all 22** solves below.

## 1. Replay of the archived numbers (all agree)

| what | archive | my replay |
|---|---|---|
| all 70 Singer sets in `constructions256.json` are `(v,k,1)`, `v=q^2+q+1`, `k=q+1` | asserted | **certified**: exhaustive difference check, 70/70, 0 failures |
| `(64,559)`: `p_558`, `p_559`, `lambda_559`, `Gamma_max` | `5/149796`, `1/33288`, `1/72`, `568` | identical, `lambda_559 = v(p_558-p_559) = 1/72` |
| `lambda_3 = k-2` | all 14 tested `q` | holds at `q = 16,25,49,64,128,169,256` |
| `Gamma_max` | `3454, 1438, 568, 712, 1239, 1751, 357, 159, 98` at `q=256,128,64,81,121,169,49,25,19` | identical for all nine |
| `m*` cells | `(25,2)=3`, `(25,5)=9`, `(19,5)=11`, `(49,7)=15`, `(64,6)=10`, `(64,8)=13`, `(128,9)=14`, `(256,2)=4` | **all eight reproduced, both sides exact** |
| exact values | `-2404/2821, 331/7812, -5686/3427515, 4021/2050650, -14943923/82022297760, 1825/12279168, -1992299/359448643008, 3860935891/324582124636224, -50803/315470376, 122423/1367038296` | digit for digit identical |
| `C = Var(H_{r-1})/A^2`, `c=0.5` | `0.0154 … 0.0940`, `A = 85.7 … 3134` | `0.0749,0.1021,0.0392,0.0455,0.0251,0.0162,0.0232,0.0806,0.0940` for `q=25…256`; `A = 85.67 … 3134.29` |
| `C`, `c=1.0` | `0.617 … 3.343` | `0.6173,0.4186,1.2471,1.5306,0.7506,2.0858,1.7612,1.352,3.3434`; max exactly at `q=256,t=6` |
| model `m*`, `eff_model(2t-1)`, `eff_model(2t+1)` (float in the archive) | `2t-1` at integer `lambda`; `0.18–0.24`; `0.699–0.816` | **exact**: `m*_model = 2t-1` in 20/20 cells (`q=49,64,128,256`, `t=4..8`); `eff_model(2t-1) in [0.1834,0.2427]`; `eff_model(2t+1) in [0.6993,0.8163]` |

So the ledger stands: every number I replayed is confirmed, including the even `m*` and the two-sided
crossing. The B-lane constant `C = 3.3434` at `(256, c=1)` is reproduced exactly by an independent
enumeration (all `phi(v) = 34560` multipliers, `Y`'s moments exact over the integers).

## 2. Correction 1: `eff_model(2t+1) >= 0.699` is a window artefact, not a constant

`F_j = (k)_j (r)_j / (v)_j`, exact LP, `q = 256`: `eff_model(2t+1) =`
`0.788 (t=4), 0.762 (5), 0.736 (6), 0.703 (7), 0.699 (8), 0.693 (9), 0.684 (10)`.
It is **decreasing in `t` at fixed `q` and in `q` at fixed `t`**, so 0.699 is the value at the corner
`(q,t) = (256,8)` of the archived window and the quantity has already left the range at `t = 9, 10`.
The `Poisson` limit (`F_j = t^j`, support bound `K = 65`, full `1..K` recheck) is
`0.771, 0.751, 0.732, 0.705, 0.670, 0.663, 0.665, 0.659, 0.648, 0.636, 0.617, 0.608, 0.608`
for `t = 4..16`: it decays and flattens near **0.60**, not 0.70. The model link of the composition is
therefore real but its constant is `c1 ≈ 0.6`, and *any* proof must be of a `t`-uniform statement, not of
0.699.

## 3. Correction 2: the `c2` link is healthy exactly where the prize needs it

`value_Singer(2t+1)/value_model(2t+1)` over `q in {49,64,128,169,256}`, `t = 4..10`
(`replay_ratio.json`, 33 cells) is in `[0.072, 4.450]` overall, but the low end occurs **only** in the
corner where `r` approaches the largest gap: `0.648` at `(49,6)` with `r/Gamma = 0.824`, `0.122` at
`(49,7)` with `0.961`, `0.627` at `(169,9)` with `0.869`, `0.072` at `(169,10)` with `0.965`.
**Restricted to `r/Gamma < 0.8` the ratio is in `[0.882, 4.307]`** — an order of magnitude better than
the archived `0.12`, and every cell with `r/Gamma < 0.5` is in `[0.882, 2.30]`.

Measured `Gamma/(q ln q) = 1.87, 2.13, 2.32, 2.02, 2.43` at `q = 49,64,128,169,256`, i.e. `Gamma ≈ 2q ln q`,
while the target is `r = c q ln q`: so **at the target `r/Gamma ≈ c/2`**, about 0.25 at `c = 1/2`.
The archived `t = 4..8, q <= 256` window therefore is *not* representative of the prize window: it sits at
`r/Gamma = 0.90` (`q=64,t=8`), where the certificate is being asked to certify a nearly false target.

### 3b. Which corner the prize window is actually in

Along `r = c q ln q` with `c <= 1/2`, `t = r/q = c ln q`, so `t = 4,5,6,7,8` corresponds to
`q = e^{2t} = 2981, 22026, 1.6e5, 1.2e6, 8.9e6` and `r/Gamma = c/2 <= 0.25`. The right extrapolation of
the two links from the measured range is therefore **t fixed, q -> infinity**, i.e. the Poisson limit,
where `eff_model(2t+1) = 0.771, 0.751, 0.732, 0.705, 0.670` for `t = 4..8` (`poisson65.json`), and
`p_model/e^{-t} = 0.89..0.98` at my finite `q` (so `p_model/q^{-c} -> 1` along `t = c ln q`; the
archived `p_model/q^{-c}` range `0.79-0.92` is a rounding-of-`t` effect, `pmodel_check.json`).
On this reading the composition constant is `c1 c2 c3 ≈ 0.67 * 1 * 1`, not `0.699 * 0.12 * 0.79`.


## 4. What is not proved

Neither chain link is proved, and I did not close a target. `eff_model`'s exact surface stops at
`q = 256, t = 10` (and the Poisson limit at `t = 16`); the `c1 ≈ 0.6` limit is measured, not proved.

## Replay commands

```
python3 replay2.py     # 8 m* cells, exact two-sided, -> replay_lp.json      (~47 s)
python3 replayC.py     # C at c=0.5,1.0, q=25..256 (all units), -> replay_C.json (~48 s)
python3 replayC2.py    # C at c=1.0, q=128,169,256, -> replay_C2.json        (~22 s)
python3 replay3.py     # 70-set certification, lambda identities, model ladder -> replay_model.json (~110 s)
python3 replay4.py     # Singer/model ratio at 2t-1, 2t+1 -> replay_ratio.json (~175 s)
python3 poisson2.py ; python3 poisson3.py   # Poisson-limit eff -> poisson65*.json (~30 s, ~21 s)
```
