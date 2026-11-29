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
