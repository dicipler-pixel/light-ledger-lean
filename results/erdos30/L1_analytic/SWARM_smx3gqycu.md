# Swarm `smx3gqycu` — the floor at `m = 5, 6` over the whole class

8 members, `deepseek/deepseek-v4.1-flash`, max effort, 150 min, started 30 Nov. The brief: extend the proved
`m ≤ 4` theorem to `m = 5, 6` — either a certified lower bound `ab ≥ c_m > 8/9` over the whole class
(`R ≤ ⌊m/2⌋`, `L ∈ {1,2,3}`, all symmetric kernels, all weights, all covering-feasible `w`), or an exact
rational refutation `ab < 8/9`. Exact rational arithmetic for every number; a search over a grid, a family or
a sampled mixture is an **upper** bound and must be labelled as one.

## Accepted so far

**m8 (d6)** — no refutation; two exact witnesses and the `L` axis settled. Every number below was recomputed
here by an independent exact rational active-set (`verify_m8_clean.py`), not read from the member's log.

| | `L=1` | `L=2` | `L=3` | `L=4` | margin over `8/9` at `L=3` |
|---|---|---|---|---|---|
| `m=5`, `R=2` | 0.919923 | 0.896734 | **0.896314** | 0.896306 | `+0.007425` |
| `m=6`, `R=2` | 0.935731 | 0.908411 | **0.907474** | — | `+0.018585` |

So `inf ab(5) ≤ 0.8963137` and `inf ab(6) ≤ 0.9074742`, against `0.926` at `m=4`. The `m=5` witness:
`λ = (29/32, 3/32)`, `p¹ = (31/200, 11/50, 1/4, 11/50, 31/200)`, `p² = (0, 59/500, 191/250, 59/500, 0)`,
`L = 3`, giving `P = 3923891/16000000`, `R_z = 0.672602341069`, `S = 14.327397658931`, and the primal `w`
rebuilt from the dual has energy exactly `S` with **every** covering inequality exactly tight (verified).

**The reduction, exact and now used twice.** With `w^r = 1 + f^r`, `f^r` supported on `[0,N)`, `N = Lm`,

```text
S = N − R_z,   R_z = (1/4)·min_{y ≥ 0} Σ_r λ_r Σ_{j<N} ((p^r*y)_j − 2)²,
ab = P·(m − 2R_z),   P = Σ_r λ_r ‖p^r‖².
```

The residual is the `λ`-average of the **per-kernel** residuals, not the residual of the averaged kernel —
conflating those inflates `ab`. The same identity `S = b'M⁻¹b` is what reproduced the external review's
`Δ ≈ 1.99×10⁻²³` at `n = 2` for the certificate family, from a different direction; the framework is
cross-validated twice.

**`L` is settled, and it contradicts a live lane.** `ab` is nonincreasing in `L` (both tables), converged by
`L = 3–4`: **large `L` binds, `L = 1` is the safe end**. d2's brief assumed the opposite ("`L = 1` is worst");
that lane is working from a false premise and the board now says so.

**What is still missing, and why.** No whole-class `c_m > 8/9`. The obstruction is exact: no single test
vector suits both components of the extremal mixture (it would need `f₁ ≤ 1.425` and `f₂ ≤ 7.09` while
`4R_z = 2.6904` forces `f₂ ≥ 14.9`), so a proof needs a **piecewise** certificate over the kernel simplex
(5-dimensional at `m=5`, 8-dimensional at `m=6`) — which is exactly what the piecewise-Positivstellensatz lane
was chartered to build.

**Not certified.** The `m = 7` value `25/28 = 8/9 + 1/252` and the scan to `m = 9` are search outputs with no
exact witness or dual in the report; they are upper-bound candidates only. The reflected-lift sanity check
(`R_z = 2k/9`, `ab = 80/81`) was not rechecked here.

**A constraint on any scaling law.** The values are **not monotone in `m`**: `0.926` (`m=4`), `0.8963` (`m=5`),
`0.9075` (`m=6`), `0.8929` (`m=7`). Any claimed `inf ab(m) = 8/9 + c/m²` must explain a rise from `m=5` to
`m=6`, and the earlier `8/(9m²)` conjecture is already dead at `m=4`.
