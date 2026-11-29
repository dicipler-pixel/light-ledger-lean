# What the 29 Nov swarm (`smx1f7u04`) landed, and what I checked

Eight members, model `deepseek/deepseek-v4.1-flash`, reasoning effort max, 150 minutes. Three
directions accepted, each after my own independent replay; one abandoned by its member as
already-covered work. Copied here from `.ultramath/` so the record has durable paths.

| lane | result | where | my replay |
|---|---|---|---|
| d9, m2 | the multiplicative side is at the random level; the scaled-interval covering route is **vacuous at second order** (`r ≤ v`, i.e. no information), first order gives only `r ≥ v/k` | [`multiplicative/`](multiplicative/REPORT.md) | identity `Σ_ρ R(ρ;r) = φ + Σ_{y≠0} |U_y||W_0 ∩ yU|` replayed on `(v,r) = (651,50), (1057,128), (183,39), (57,14), (21,8)`: 1709, 14725, 1084, 149, 42 — all match, and the naive gcd form is false on all five. Second-moment vacuity re-derived by hand |
| d8, m8 | the input file is certified (70/70 perfect difference sets, exactly the 70 prime powers `q ≤ 256`); the multiplier stabiliser is `⟨p⟩` of order `3m`, so there are `φ(v)/(3m)` distinct images, not `φ(v)`; `0 ∈ D` exactly when `p = 3`; `r(u) ≡ k (mod 3)` with `min r = k mod 3`; 53 of 70 sets contain non-units | [`structure/`](structure/REPORT.md) | all seven structural claims rechecked by my own code on all 70 sets, 0 failures; `Σ_{q≤256} φ(v) = 938886` reproduced (it is the project's own quoted count); multiplicative energy at `q=64` is 28.8× the random prediction against their 28.6× |
| d4, m7 | **the Stein bound is redundant and cannot be made uniform.** `Pr(W>0) ≥ λ²/(λ²+VarW)` beats it on 269/269 live rows (means 0.5571 vs 0.1362, true 0.5867); an explicit law with `(mean, EW², EW³) = (14/5, 54/5, 224/5)` fixed has `B*` crossing 1, so **no fixed-order moment argument can bound `B*`** | [`fraction/`](fraction/bridge.md) | the 269-row dominance recomputed in exact rationals (CS > Stein 269/269, 94 vs 0 rows above 0.9); the three-moment family re-solved at five values of `t`, moments exact every time, `B* = 153/175, 4/5, 52/105, 517/672, 59/56` |
| d3, m2 | abandoned by the member, correctly: its "gap-orbit" identity `Σ(g_i − r)_+ = v·Pr(N=0)` is already in `poly/REPORT.md` (3) | — | — |

**The one correction this swarm made to my own work** (accepted, and both copies fixed): I had written
that a uniform `B* ≤ 1−δ` together with `λ_r → ∞` makes the good-multiplier fraction tend to 1. It gives
`≥ δ`, not 1 — tending to 1 needs `Var(W_r)/λ_r → 0`. More importantly, `λ_r ≥ λ_0` is **not in the
record**: the ladder's only surrogate is `λ_r ≥ Pr(N=0) ≥ value(m)`, and at `r = c q log q` that is short
by a factor `v/k ≈ q`. So (I) is the single missing quantity, not the coupling cost.

## Rejected, and why (kept on the record)

**d7, m6 — family robustness, rejected once.** The lane is the right test: run the same instruments on the
Bose–Chowla half of `constructions256.json` (not perfect, so `F₂ ≠ r(r−1)/v`) and on the binomial model,
to see whether any headline number is a Singer artefact. Its conclusion survived; its table did not.
`stageB_81.json` reports `m*(25,6) = 13`; the exact value is **11** — the primal LP at degree 11 has
optimum `c·F = 97/368280`, witness rechecked against all 26 constraints, while degree 12 gives
`89/253890` and degree 13 gives `1/2170 = Pr(N=0)` exactly. The cause is visible in its own
`stageC_81.json`: the max-mass LP returned `None` from `m = 11` on, and 13 was a fallback rather than a
computed crossing. Correcting it turns a `+2` deviation into a `0`, so the member's law `m* = 2t−1` is
*stronger* than claimed — but the deviation histogram `{0:185,+1:37,+2:7,−1:1}` cannot be quoted until the
table is redone in the primal form. Two exact cells to calibrate against: `m*(49,7) = 15` (`−6.357433×10⁻⁵`
at degree 13, `+4.533×10⁻⁵` at 15, saturating at `1/22059`) and `m*(64,8) = 13`
(`−14943923/82022297760` at 12, `+1825/12279168` at 13).

| d2, m1 | the Stein cost, measured wide: `B* = Var/λ − 1 + 2J` (0 mismatches in 1240 rows), exactly `1 − Var/λ` in 1147/1240, `B* < 1` in 1221, `= 1` in 19 (all `Var = 0`), `> 1` in none over 1678 rows at `q ≤ 256`; and the exact bridge `λ_r = v(Pr(N=0;r−1) − Pr(N=0;r))` | [`stein/REPORT.md`](stein/REPORT.md), `b1_rows_256.json` | reproduced all four counts from its own data with my code; proved the bridge identity from the definitions. Accepted **with the lane retired**: m7's Paley–Zygmund dominance stands, and the missing input is an *upper* bound on `Var/λ`, not the lower bound this lane needed |

| d6, m3 | the ladder **terminates, it does not stop**: with `N`'s law written `(1−p₀)ν + p₀δ₀`, the max mass factorises as `M_m = (1−p₀)M̃_m(ν)`, so `value_m = p₀ − slack_m` and `m⁎` is where the zero atom beats the moment-space slack; it saturates at `m_c ≤ 1 + max{N_a}`. Exact cells: `m⁎ = 2t−1` in **26 of 27** live cells for `q ∈ {16,19,25,27,31}` with the single exception `(19,5) → 11`; `Γ_max = 72, 98, 159, 172, 209` is the sharp ceiling above which `p₀ = 0` | [`poly/atom_ladder.csv.gz`](poly/atom_ladder.csv.gz), `poly/REPORT.md` | recomputed `m*(19,5) = 11` from my own moments to order 16 and the exact primal LP (my earlier surface had it undecided); checked `M_2 = F_1 − F_2/k = 5225/2821` against my exact LP; `Γ_max(16) = 72` against another lane's independent gap maximum; `m_c ≤ 1 + max{N_a}` on all 50 rows. **Its prose says "29 of 30 live cells"; its own data says 26 of 27** — the count, not the numbers |

| d1, m4 | **the degree ladder, wide and two-sided**: exact `F_j` to order 20 for all 44 prime powers `q ≤ 128`, `t ≤ 10`, 381 rows; 261 decided on both sides with `m* − (2t−1) ∈ {0: 248, +2: 6, −2: 7}`; 82 rows with `Pr(N=0)=0`; a certificate at `m*` and a mass-`≥1` witness at `m*−1` on every decided row. Binomial-spacings model gives `m* = 2t−1` on all 381 rows, Poisson on all 351 realisable ones | [`poly/exact_ladder_q128.json`](poly/exact_ladder_q128.json), [`poly/REPORT.md`](poly/REPORT.md) | five cells recomputed from my own order-20 moments and exact rational primal — `(64,8)→13`, `(49,7)→15`, `(19,5)→11`, `(25,6)→11`, `(64,5)→9` — all match; deviation histogram re-derived from its file; `binomial_mstar = 2t−1` on 381/381 confirmed from `model_ladder.json`. **Rejected once**: it had claimed `m*` is always odd as a lemma (false — `N ∈ {0,2}`, `P(N=2)=3/5` gives `m* = 2` exactly), miscounted its own exceptions, and filed an algebraically identical rewriting as a "correction" to m1. All three withdrawn in the accepted version. **A fourth defect found after acceptance, by me**: the sweep evaluated only odd degrees, so its "odd in all 261 decided rows" is self-fulfilling — running every degree gives `m*(64,6) = 10`, an even value in the Singer family. Its decided values stand (102 of 102 agree with mine) but its coverage is one-sided |

| d5, m5 | **how far the ladder reaches, and the right null model.** Exact certificates of a gap `≥ 2.1 q log q` at `q = 41,53,59,61,64`, max `r = 559 = 8.73q` at degree 17 (vs `4q` before); of 115 rows only **2** stop for degree, the rest stop because `Pr(N=0) = 0`. And the correction that matters: since `k(k−1) = v−1`, `F_1 = kr/v` and `F_2 = r(r−1)/v` **exactly**, so the correct reference model is the hypergeometric (uniform `k`-subset), not the binomial m4 used. Also `B* = λ` **iff** `W ∈ {0,1}`, 111 rows, zero violations | [`poly/target_all.json`](poly/target_all.json), `poly/REPORT.md` | recomputed `Γ_max` by enumerating every unit: `326, 490, 522, 568, 568` against the five thresholds, all hold; re-derived the 2-row stopping account and the 20 `Pr(N=0)=0` rows; recomputed the `B* = λ ⟺ W∈{0,1}` biconditional over all 269 live rows with 0 violations |

| d7, m6 | **the four-law surface, rebuilt in the primal form after rejection**: 737 determined of 852 cells (`q ≤ 81`, `t ≤ 8`, Singer / Bose–Chowla / two models), `m* − (2t−1) ∈ {−2: 3, −1: 6, 0: 649, +1: 70, +2: 9}`, max deviation 2, in both directions; `modelS` exactly `2t−1` on all 211 cells, `modelB` drifting `+1` on 31; 115 cells left honestly blank | [`poly/stageD_81_min.csv.gz`](poly/stageD_81_min.csv.gz), `poly/REPORT.md` | six reference cells match my independent exact surface, including the even `(64,6) → 10`; aggregate histogram and per-family split recomputed from its file; calibration fractions `97/368280`, `1/22059`, `1825/12279168`, `16/3185`, `331/7812`, `4021/2050650` are the ones my own ladder produced |
