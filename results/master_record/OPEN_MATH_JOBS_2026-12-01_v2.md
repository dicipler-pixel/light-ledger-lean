# Open Math run suggestions — Erdős 30, 1 December 2026

Jeromie Beasley · suggestions, not orders (Jeromie leads Open Math)

Reference code for every job is on GitHub, `dicipler-pixel/light-ledger-lean`, branch `handoff/erdos30`,
folder `results/master_record/builder_breaker/`. The scripts carry hard-coded `/home/claude/bb/...` paths; point them
at your own copy. Every job starts by reproducing a known answer. Post the raw readings, not only a summary, and
say where each eye worked and where it did not.

---

## Job 1 — The third rung as an energy count (v2: updated after the false-side round 4 build)

Setting. q is a prime power with v = q² + q + 1 prime; D is the Singer perfect difference set in Z_v (k = q + 1).
T(ρ) = #{ (d₁, d₂, d₃) in D³, d₂ ≠ d₁, d₃ ≠ d₁, d₂ ≠ d₃ : (d₃ − d₁)/(d₂ − d₁) ≡ ρ (mod v) }.

Where it stands (round 4 build, being broken now): the Cauchy–Schwarz reduction is written out with every constant
(`false_r4/BUILD_FALSE_R4.md`, `rung3_theorem_check.py`). The rung follows once **Var_ρ T(ρ) = o(q²/ln q)**.
Proved so far: Var(T) ≤ q^2.5 (Jacobi sums of modulus q^(3/2)), short by √q·ln q. Measured: Var(T)/(3mq) sits at
0.978–1.040 for prime q from 59 to 1973; prime powers read 1.037 (q = 512) and 1.053 (q = 1331).

1. Proof track (the main job). Close the gap from q^2.5 to o(q²/ln q). What is missing is cancellation among Jacobi
   sums whose characters move with x. Σ T² counts pairs of Diffie–Hellman triples (X, Y, Z) and (1−X, Y, 1−Z) sharing
   Y; a bilinear bound for two triples tied by x ↦ 1−x would do it. Any power saving below q^2.5 toward q² closes the rung.
   Also check the reduction itself independently.
2. Measurement track. Var(T) for every v prime with q ≤ 5000, prime powers included (the place to look for drift).
   Calibration first: q = 1931 must give Var(T)/(3q) = 1.002. Reference `false_r4/var_sweep.py`.
   Eye: Var/(3mq) per q, prime q and prime powers shown separately. A steady drift above 1 is the signal against the rung.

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
