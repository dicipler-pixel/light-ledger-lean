# Open Math run suggestions — Erdős 30, 1 December 2026

Jeromie Beasley · suggestions, not orders (Jeromie leads Open Math)

Reference code for every job is on GitHub, `dicipler-pixel/light-ledger-lean`, branch `handoff/erdos30`,
folder `results/master_record/builder_breaker/`. The scripts carry hard-coded `/home/claude/bb/...` paths; point them
at your own copy. Every job starts by reproducing a known answer. Post the raw readings, not only a summary, and
say where each eye worked and where it did not.

---

## Job 1 — The third rung as an energy count (proof plus measurement)

Setting. q is a prime power with v = q² + q + 1 prime; D is the Singer perfect difference set in Z_v (k = q + 1 marks).
For ρ in Z_v let

  T(ρ) = #{ (d₁, d₂, d₃) in D³, d₂ ≠ d₁, d₃ ≠ d₁, d₂ ≠ d₃ : (d₃ − d₁)/(d₂ − d₁) ≡ ρ (mod v) },

and S(h) = Σ_ρ T(ρ)·e(hρ/v). By Parseval, Σ_{h≠0} |S(h)|² = v²·Var_ρ T(ρ).

What the false-side round-3 break derived (not yet checked by anyone else): by Cauchy–Schwarz on the pairing,
the third rung follows from **Var_ρ T(ρ) = o(q²/ln q)**. The measured variance is about 3mq (q = p^m); the Gauss-sum
bound gives only Var ≤ q³.

Two tracks, independent of each other:

1. Proof track. (a) Check the Cauchy–Schwarz reduction line by line, including the count of integer 2×2 matrices
   with determinant j·v in the box (−L, L)⁴ (j = 0 and j ≠ 0 with divisor bounds). (b) Attack the variance
   directly: Σ_ρ T(ρ)² counts coincidences log(1−x)·log x′ ≡ log(1−x′)·log x over x, x′ in F_{q³} ∖ F_q.
   Test whether bilinear bounds for sums over Diffie–Hellman triples (Canetti–Friedlander–Shparlinski and later
   work) transfer to the quotient group F_{q³}*/F_q* of prime order v. Any saving of more than q·ln q over q³ closes the rung.
2. Measurement track. Exact Var_ρ T(ρ) for every q with v prime, up to q ≈ 2000 (about q³ triples each).

Calibration first: at q = 293 (m = 1) the root mean square of S over h ≠ 0, divided by √3·q^1.5, must come out
1.003 (and 0.968 at q = 41); the normalised moments at q = 293 must read M4 3.00, M6 15.05.
Reference: `false_r3/rung3_moments.py`, `false_r3_break/rung3_holder.py`, Singer sets from `false_r2/break_eye.c`.

Eye: Var(T)/(3mq) against q, every q reached, plotted and tabulated. Record whether it stays flat, drifts, or
jumps at particular q.

---

## Job 2 — The arrow fingerprint over every multiplier image

Setting. For a prime g, build the Singer modular ruler (v = g² + g + 1) and multiply it by every unit (symmetry
removes 5/6 of them). For each image, sort it and find the shortest window of k consecutive marks,
k = g + 1 − j with j = 0, 1, 2, 4, 8. "RD-best" is the shortest over all images (the Rokicki–Dogon pipeline).

Calibration first: RD-best must reproduce these record lengths exactly:

| marks | 29 | 38 | 41 | 42 | 44 | 46 | 52 | 53 | 54 | 59 | 60 | 62 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| length | 623 | 1146 | 1305 | 1397 | 1596 | 1703 | 2270 | 2347 | 2373 | 2911 | 3019 | 3215 |

The arrow is O3, the triple-only depth-1 orientation with the pair term removed in closed form, reach
u = round(√(kN)), β = 1. Reference: `true_r3/r3_arrow.py` (function O3) with `true_r2/r2_lib.py` (feedback).

Run: every prime g up to about 400. For each (g, k), compute the shortest window length and O3 for **every** image,
not just the best.

Eyes, all recorded:
- the rank of the RD-best image when the images are sorted by O3;
- the correlation between O3 and the quality c = (k − √N)/N^{1/4} across images;
- whether the O3-ranked top 1%, 5% and 10% of images contain the RD-best one;
- the same readings for Bose rulers (prime g, v = g² − 1) beside the Singer ones.

The question being asked: does the three-point arrangement pick out the extreme image before the search finds it?

---

## Job 3 — Conjecture 2′ out of sample

Setting. The exact window ledger k² − N = BOUND − EDGE − LAG − INTERIOR with u the window width (definitions and code
in `true_r1/eye_ledger.py`, function `ledger`; `BUILD_TRUE_R1.md` line 69). Conjecture 2′:
EDGE + LAG ≥ θ₀·u − C·√N, with C ≥ 0 free; so far C = 0 fits every known set.

Calibration first: on the Rokicki–Dogon records with 29 to 606 marks and c ≥ 0.5, the maximum over the u-grid of
(0.12u − EDGE − LAG)/√N must come out −0.27, and the data must support θ₀ up to 0.193.

Run: every Rokicki–Dogon record above 606 marks (their per-mark files go to 40,000 marks), plus RD-best windows from
Job 2 as a second population.

Eyes: the largest θ₀ the new data allow, and the smallest C needed at θ₀ = 0.12 and 0.193, both against k. The
proof only needs θ₀ > 0.111 to beat the 0.9428 constant; record where the margin narrows, if it does.

---

## Job 4 — The doubling fixed point at scale (q = 2^m)

Two runs from the false-side round-3 break:

1. The compound-Poisson model with importance sampling at M = 10⁷ to 10⁹ images (2^14 to 2^18).
   Calibration: the M = 54,498 run must give best excess 19.9 ± 0.6 (Singer 2048). Reference `false_r3_break/cp_model_sim.c`,
   `run_cp_model.sh`. Eye: t_real/t_model against q (the reading went 0.82, 0.89, 0.91 over three doublings).
   Does it approach 1, or level off below it?
2. Push and pull in the far tail at q = 8192, both families, with random orbit unions (rinv) at 5 seeds.
   Calibration: q = 4096 pooled 76 events observed against 88.8 predicted. Reference `false_r3_break/push_pull_big.py`.
   Eye: real/law and real/rinv at s = 8, with their spread over seeds.

---

## Job 5 (heaviest; only if a team has room) — Settle the two Rokicki–Dogon typo rows

The 2^17 and 2^18 projective rows are internally inconsistent; the parsimonious reading is a one-digit typo in n
(131043 and 262112). Rebuilding the 2^17 projective best window over all images decides it. Calibration: the
2^11 Singer and 2^12 Bose records must come out at quality 16.70 and 19.87.
