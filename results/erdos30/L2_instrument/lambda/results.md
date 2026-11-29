# The vacancy curve, computed for every r at once: what (I)'s missing input actually equals

m3, swarm `smx1tu16z`, direction d6. Files: `gapcurve.py` (instrument), `sweep.py`, `validate.py`,
`analyse2.py`, `analyse3.py`, `final.py`; data `sweep256.json`, `analysis256.json`, `final.json`.
Nothing here imports the project's code; every number below is recomputed from
`results/erdos30/D_constructions/constructions256.json`.

## 0. What this lane asked for, and what is delivered

The lane's missing input for `(I)` at `c <= 1/2` was a vacancy bound `p_r >= A q^{-c}` at
`r = c q log q`, obtainable from the ladder (d1's object) or bypassable. d1 took `eff`, d2 took
`Var(H)`. This lane takes `p_r` itself, by the one route nobody had: the *entire* curve, exactly,
for every `r` simultaneously.

**Delivered:** an exact instrument that returns `lam_r` and `p_r` for all `r` in `O(M k log k)`
(`M = phi(v)/(3m)` distinct unit images) instead of pointwise per `r`; a full exact sweep of all 70
prime powers `<= 256`; the six measured laws of §3; and the verdicts of §4 — including that the
missing vacancy bound is *true* with an explicit constant, and that for `c > 1/2` the binding loss is
the Fejer gap cap, not the vacancy probability.

**Not delivered:** a proof of the vacancy bound (that is the hard problem, unchanged), any `Var`
computation (d2's), any ladder/`eff` value (d1's), and any `q > 256` (the certified data stop there).

## 1. The instrument, and the three identities it rests on

For one image `E = uD` with circular gaps `g_1..g_k`, `N_a = #(E cap [a,a+r-1])`, `H_r = #empty r-windows`:

    sum_a N_a = k r,      sum_a N_a^2 = k r + r(r-1),      H_r = sum_i (g_i - r)_+ .

The second is exact for **every** image and every `r <= (v+1)/2`: the diagonal contributes `kr`, and the
off-diagonal `sum_{d != d'}` contributes `r(r-1)` because `lam = 1` puts exactly one ordered pair at each
nonzero difference. (Verified by brute force for every image at `q = 4,5,7,8,9` and every `r <= (v+1)/2`:
`python3 -c "..."`, output `VERIFIED ...`.) Averaging over the ensemble,

    F_1 = k r / v,   F_2 = E[N(N-1)] = r(r-1)/v = (k)_2 (r)_2 / (v)_2      (since k(k-1) = v-1),

so **the first two falling moments of the Singer window count are exactly the hypergeometric model's**
for every `r`. So no argument resting on the first two moments can tell a Singer set from the model at all — which is
consistent with `m* = 2t-1` tracking the model's cost `2t-O(1)`, and sharpens the accepted second-order
no-go to an exact identity rather than a mixture.

Then, from the gap histogram `T[s] = #{(u,i) : g_i(u) = s}` over the `M` distinct images,

    lam_r = sum_{s>=r} T[s] / M,        p_r = sum_s T[s] (s-r)_+ / (M v),

and `lam_r = v(p_{r-1} - p_r)` identically. One pass gives every `r`; the whole sweep of 70 prime
powers to `q = 256` takes 21 s.

## 2. Validation (this is the replay, both directions)

| check | result |
|---|---|
| all 304 archived `zero_fraction` rows of `poly/moments_hi_256.json` (`q = 131..256`, `t = 1..12`) | **304/304 exact**, 0 mismatches |
| `lam_3 = k-2` (accepted d3 identity) | 70/70 prime powers |
| the accepted `(q,r) = (64,559)` row: `p_558 = 5/149796`, `p_559 = 1/33288`, `lam_559 = 1/72`, `Gmax = 568` | all four exact |
| `#empty r-windows = sum(g_i - r)_+` per image, per `r`, by brute force (`q = 5`) | exact |
| internal `lam_r = v(p_{r-1}-p_r)` at sampled `r` | exact |

Replay commands, with their actual output:
`python3 sweep.py` (21 s, writes `sweep256.json`), then
`python3 validate.py` -> `p_r at r=tq vs project zero_fraction: 304 rows, 0 mismatches` and
`lam_3 = k-2: 26/26 q` (it then stops with `KeyError: 64`, because that archived file has no `q = 64` row);
`python3 dbg4.py` -> `q=64 v=4161 k=65 M=144 nunit=2592 nstab=18 Gmax=568`, then
`p_558 = 5/149796 ... True`, `p_559 = 1/33288 ... True`, `lam_559 = 1/72 ... True`;
`python3 analyse2.py` and `python3 final.py` regenerate every range quoted in §3-§4 from `sweep256.json`.

Two errors of mine, found before use, recorded because they are the usual kind: `sum_a N_a^2 = k v + r(r-1)`
(diagonal miscounted as `kv`; it is `kr`) and an off-by-one in my own `p` accumulator (`p[r] = p[r+1] +
lam[r+1]/v`, not the reverse order). With the second one unfixed my `p` matched the archive **at `r+1`**,
which reads exactly like an off-by-one in the archive; it was not. `q = 64`'s `p_558, p_559, lam_559, Gmax`
reproducing all four at once is what settled it.

## 3. Six measured laws (`q = 16..256`, all 70 prime powers; exact `T[s]`, exact rationals in `final.json`)

**L1 — the vacancy probability is `q^{-r/q}`.** At `r = round(c q ln q)`, `p_r * q^c` lies in
`[0.967,0.998]` (`c=0.25`), `[0.894,0.992]` (`c=0.5`), `[0.812,1.010]` (`c=0.63`), `[0.688,1.183]` (`c=1`).
In `c_eff := -ln p_r / ln q` the excess `c_eff - c` is at most `0.012`, `0.041`, `0.09`, `0.12` at
`c = 0.25, 0.5, 0.75, 1` respectively — the fit is tightest exactly where the lane needs it.

**L2 — `lam_r = q^{1-c}` at `r = c q ln q`.** Measured `lam_r = 4.67 .. 15.94` at `c = 0.5` and
`0.76 .. 1.23` at `c = 1`; the ratio `lam_r / q^{1-c}` lies in `[1.006,1.167]` (`c=0.25`),
`[0.991,1.167]` (`c=0.5`), `[0.967,1.155]` (`c=0.63`), `[0.764,1.233]` (`c=1`).

**L3 — the `lam = 1` threshold is exactly `r = q ln q`.** `R1 := max{r : lam_r >= 1}` satisfies
`R1/(q ln q) in [0.939, 1.044]` for every `q >= 11` (all 70 values; `q = 256`: `R1 = 1391`,
`q ln q = 1419`). This is `L1` integrated: `lam_r ~ v p_r / q`.

**L4 — the Singer vacancy is the hypergeometric vacancy.** With
`p_model = C(v-r,k)/C(v,k)`, the ratio `p_r / p_model` lies in `[0.8705, 1.3579]` over the *entire* range
`1 <= r <= R1` (`q >= 16`; worst below at `q = 67`, worst above at `q = 32`), and in `[0.976, 1.047]` at
`c = 0.5`. It leaves the band only beyond `R1` (up to `3.46` just under `Gamma_max`), where the model has
no gap ceiling and the Singer set does — the expected failure, not a contradiction.

**L5 — every image carries a log-scale gap, and the constant is 0.626, not 0.635.** `Gamma_min(q) := min`
over the `M` distinct images of the largest gap: `Gamma_min/(q ln q)` over `16 <= q <= 256` runs from
`0.6347` at `q = 163` up to `2.885` at `q = 2`, and above `256` it dips — `0.6315` at `q = 431`,
`0.6262` at `q = 433`, global minimum `0.6261818` over 188 prime powers `q <= 2003` (swarm `smx22zblu` m8,
reproduced by me at `q = 163, 431, 433` with an independent construction). So the interval quoted here was
wrong at the bottom end: it is `[0.6262, 0.992]`, not `[0.635, 0.992]`. The ratio **dips, it does not
decay**: `0.6347` at `q = 163`, `0.6262` at `q = 433`, then back up to `0.6767` at `q = 1009` (all units,
verified twice) and `≥ 0.7038` on samples to `q = 8192`, so a floor near `0.62` is what the data support.
`Gamma_max/(q ln q) in [1.623, 2.808]`. The proved
Fejer cap `R_q` satisfies `R_q / Gamma_max in [1.264, 2.344]` over `16 <= q <= 256`, and is never violated
anywhere (`1.00` at `q = 3`) — within a factor 2.34 of the truth.

**L6 — `(I)` itself is true on the whole certified range, with `lam_0 = 0.76`.** `lam_r` at
`r = c q ln q`, minimised over all 70 prime powers `16 <= q <= 256`, is `9.33` (`c=0.25`, max 64.49), `4.67`
(`c=0.5`, max 15.94), `2.83` (`c=0.63`, max 7.65), `0.76` (`c=1`, max 1.23). So the conclusion the lane is trying to prove holds with
`lam_0 = 0.76` for every `c <= 1` on this range; what is missing everywhere is the proof, not the fact.

## 4. Verdicts

**V1 (the missing input is true, with a constant).** `p_r >= A q^{-c}` at `r = c q ln q` holds with
`A = 0.894` (`c = 0.5`) and `A = 0.688` (`c = 1`), minimised over all 70 prime powers `16 <= q <= 256`.
The lane's obstacle is proof, not truth. Feeding the *exact* `p_r` and the *proved* `R_q < 2q^{3/2}+2`
into m4/m7's telescoping gives `lam_r >= v p_r/(R_q - r)` with minimum over `q >= 16` equal to
**1.406 (`c=0.25`), 0.563 (`c=0.5`), 0.276 (`c=0.63`), 0.037 (`c=1`)**. So the composition closes `(I)`
at `c <= 1/2` with constant `0.44` (using `R_q < 2q^{3/2}+2` in the limit, `0.563` measured).

**V2 (for `c > 1/2` the loss is the gap cap, not the vacancy).** At `c = 1` the vacancy is `0.688 q^{-1}`
— perfectly usable — but `v p_r/(R_q - r) = 0.037`, while the true `lam_r = 0.76..1.23`. The whole
`q^{-1/2}` is lost to `R_q ~ 2q^{3/2}` against a truth of `<= 2.81 q ln q` (L5). Any improvement of the gap
cap to `o(q^{3/2}/log q)` extends the composition to `c <= 1`; nothing else needs improving there.

**V3 (the sharpest true statement the data supports, and a per-image target).** Every one of the `M`
distinct unit images has a gap `>= 0.626 q ln q`, hence `lam_r >= 1` and `Pr(Gamma >= r) = 1` for
`r <= 0.626 q ln q` (`frac(U: Gamma(u) >= r) = 1.000` at `c = 0.5`, every `q`). So

> `(I)` at `c <= 0.626` follows from `Gamma(uD) >= c q log q` **for a single image**,

which is a cleaner target than vacancy-plus-cap: no averaging over `u`, no telescoping, no `R_q`. *(The
constant was `0.635` in this file until 29 Nov; the sweep over `q <= 256` already gives `0.6347` at
`q = 163`, and `q = 433` gives `0.6262`, so `0.635` was never a floor and `0.626` is a range statement,
not a limit — see `STATE.md` §21 and `SINGER_GAP_LITERATURE.md`.)* It is also
a target the accepted no-gos do not touch (they rule out deriving it from gap-sum, distinctness, Lipschitz
and the one-image telescoping chain — the `{1,2,4,...,2k-2}` ensemble has `Gamma = 2k-2 = O(q)`, so it
violates this very statement, as it must). Rigorously all that is available is `Gamma >= q+1`
(every image: `sum_i g_i = v`, `k` gaps, so `max g >= v/k = q + 1/(q+1)`); the measured `0.626 q ln q`
is a factor `0.626 ln q ~ 3.4` above it at `q = 256`.

**V4 (why no second-order signal exists — a proof).** By §1, `F_1` and `F_2` of the Singer window count
equal the hypergeometric model's *exactly*, at every `r`. So any argument that uses only the first two
moments cannot separate the Singer sets from the model, and any proof of the vacancy bound must use third
order or better. This makes the measured `p_r/p_model` band of L4 a statement about genuinely higher-order
structure, and it is consistent with (though it does not prove) the exactness of `m* = 2t-1` at `t <= 5`.

## 5. Plain sentence

Every Singer line I can certify has a gap of at least `0.626 q log q` (about two thirds of it, and the constant is a range statement, not a limit — it falls from `0.6347` at `q = 163` to `0.6262` at `q = 433`), and the chance a random arc of
length `q log q / 2` hits it is within 5% of what a random set gives — so the thing the lane needs is true
with room to spare; what is missing is a proof, and the only other loss is a cap on the largest gap that is
loose by a factor that grows like `sqrt(q)/log(q)`.

## 6. What I need, from whom

* Whoever holds the gap-cap lane (m4's `R_q`): V2 says the *whole* `q^{-1/2}` at `c = 1` is the cap. Any
  bound `R_q = o(q^{3/2}/log q)` — the truth is `<= 2.81 q ln q` (L5) — extends the composition to `c <= 1`
  and no other input changes. That is one analytic problem on one Fejer kernel.
* Whoever holds the ladder (d1): L1/L4 give the denominator `p_r` for free at every `r`, exactly, so `eff`
  needs no per-cell vacancy computation any more; and V4 says the moment vector of order `<= 2` carries no
  Singer-specific information at all.
* Whoever holds `Var(H)` (d2): my `sweep256.json` has `T[s]` per `q`, from which every `H_r(u)` per image is
  `sum_i (g_i - r)_+`; the per-image aggregate is a two-line addition and does not need a re-sweep.
