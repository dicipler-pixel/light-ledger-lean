# Read of branch `handoff/erdos30` (light-ledger-lean), Erdős Problem #30 workbench

Read-only. Clone at `/home/claude/dicipler-pixel/ll-erdos30`, head `2278821` (2026-11-30 19:05 UTC), 40 commits (all dated 30 Nov 2026). Nothing was edited, committed or pushed.

**Abbreviations used below, spelled out once.**
- COT = Carter–O'Bryant–Tao, arXiv:2610.36207 (2026).
- HZ = Hou–Zhao, arXiv:2607.01169v3 (2026).
- WT-triple = COT's "window/table" certificate triple (υ, α, β); its N^(1/4) coefficient is 2√(αβ) in diameter form.
- γ ("gamma") means two different things in the repo:
  - in the **N^(1/4) form**, h(N) ≤ √N + γ·N^(1/4) + O(1), with γ = √(ab);
  - in the **diameter form**, diam ≥ k² − γ·k^(3/2).
  - The diameter constant is twice the N^(1/4) constant (DB_AUDIT §5: "gamma = 2c"). I always say which form I mean.
- (a, b) = the two constants of an HZ kernel–boundary system; the "floor" claim is ab ≥ 8/9, that is √(ab) ≥ 2√2/3 = 0.9428090416.
- Singer set: the (v, k, 1) cyclic difference set with v = q² + q + 1 and k = q + 1.
- Γ = the largest circular gap of a unit image uD.
- s_k = k² − G(k), the "saving" of the optimal k-mark Golomb ruler, where G(k) is the optimal ruler length.
- "swarm" = a batch of 8 AI members (named m1…m8, directions d1…d12). The tree's own lead is the "I" in the documents.

---

## 1. Lanes and the current state of each

### Lane A–G: the computable finite part
Files: `results/erdos30/README.md`, `HANDOFF.md`, and the directories `A_upper_bounds/` through `G_excess/`.

**What is settled:**
- **A.** Sharp finite constants for h(N) ≤ ⌊√N⌋ + c via integer certificates from the Erdős–Turán count:
  - c = 1 on N ≤ 6, c = 2 on N ≤ 21, c = 3 on N ≤ 62, and c = 4 on 196…218.
  - With the integer refinement: c = 2 to 22, c = 3 to 78, c = 4 on 1…222 and further blocks.
  - Exact h(N) up to h(375) = 23.
- **B.** An audit of the published table for N ≤ 586:
  - max(h − √N) = 26 − √493, at N = 493;
  - h − ⌊√N⌋ ≤ 4, first reaching 4 at N = 217.
- **C.** h(587) = 28, by an endpoint lemma, conditional on the published a(28) = 585.
- **D.** Singer and Bose–Chowla sets for the 70 prime powers q ≤ 256, each affine-minimised.
- **E.** Exact cyclic maxima m(v) for v ≤ 100.
- **F.** Lean development (see section 2).
- **G.** Certified lower-bound records of h(N) − ⌊√N⌋ for every value 0…17. In particular h(4,118,064) ≥ 2046, so 17 ≤ h − ⌊√N⌋ ≤ 46 at that N.

**Still open:** h(588) ∈ {28, 29}. It reduces to (**): "no 28-mark Golomb ruler of span 585 has an end gap of 1". That statement is proved equivalent to uniqueness of the optimal 28-mark ruler up to reflection (`C_endpoint/end_gap_swarm.md`). The search was stopped on the owner's instruction.

**Status:** finished. Nothing here touches the asymptotics.

### Lane L1: the analytic upper bound (the N^(1/4) constant and the "floor")
Files: `L1_analytic/README.md`, `FLOOR_STRUCTURE.md`, `FLOOR_NEXT_STEP.md`, `SWARM_smx3gqycu.md`, `effective/README.md`, `small_cert/README.md`, `cot_wt/`, plus `UPPER_BOUND_LITERATURE.md` and `results/swarm_smx3lznub/`.

**What is settled:**
- A supplied HZ-type certificate is replayed exactly: γ = 0.9428094912 (n = 512 boxes, 12,289 covering inequalities).
- It is the n = 512 member of an explicit family (centred boxes, weights ∝ ℓ³) whose limit is exactly 2√2/3.
- Self-built certificates exist; an effective additive constant has been obtained; and three improvements of COT's diameter constant 1.88607 exist (all listed in section 2).

**The floor ab ≥ 8/9 over the whole admissible class:**
- Proved for m ≤ 4 (m = number of kernel entries).
- Unproved for every m ≥ 5.
- Certified upper bounds on inf ab(m) exist for m = 5…8, together with a two-branch conjectured law.
- Nothing computed anywhere has gone below 8/9.

**Status:** STATE_OF_WORK calls the floor "the largest open item in the tree". The diameter-constant sub-lane (swarm smx3lznub) closed with three no-go theorems (section 5).

### Lane L2: "instrument" lanes (bounds on k through statistics of the set)
Files: `L2_instrument/THE_QUANTITY.md`, `reports/01–06`, and the cut-robust section of `BOARD.md`.

**What is settled:**
- The proposed prize proxy C_N (wrap-collision count) was refuted: C_N/√N is unbounded, with four or more independent proofs.
- Four interval-side instruments were each proved and each lands at or below the classical N^(1/4) ceiling.
- Fourier/H^p, fixed-prime sieves, count-only relaxations and pair-count statistics were each closed with an obstruction theorem.

**Status:** closed. A durable byproduct: an exhaustive oracle reproducing G(2..13) and h(1..107).

### Lane L2: the saving law
Files: `L2_instrument/THE_NEXT_MOVE.md`, `BOARD.md`.

**What is established:**
- The equivalence: the prize holds exactly when s_k = k^(1+o(1)); a construction with s_k ≥ k^(1+δ) would refute it.
- A fit to the Rokicki–Dogon constructions (40,079 orders k ≥ 100) prefers a log law s_k ≈ c·k·(log k)^1.25 over a power law (δ = 0.1435), with ΔAIC = 3532. This is empirical only, and the two laws are tied on k ≥ 20,000.

**Status:** an empirical verdict "prize-consistent". Pushing k past 40,178 is still listed as a to-do.

### Lane L2: the Singer gap lane (λ / tail lane)
Files: `L2_instrument/lambda/STATE.md` (§§1–27), `ACCEPTED*.md`, `poly/`, `stein/`, `fraction/`, `multiplicative/`, `structure/`, `GAP_CEILING.md`, `SINGER_GAP_LITERATURE.md`.

**Target S1:** some unit image of the Singer set has a gap Γ ≥ c·q·ln q. This would give s_k ≥ c·k·ln k + k − 1. It is a **lower-side** statement, and the lane says explicitly that it "cannot prove Erdős 30" (STATE §20).

**State:**
- Many reductions to one missing input. The sharpest is §23: prove Var(H_{q ln q − 1}) ≤ 2.13·A².
- Many no-go theorems (section 5).
- The Fejér cap Γ ≤ 2q^(3/2) + 2 was found to be beaten by COT's diameter corollary from q = 97 onward.
- The minimum over images is ≥ 0.6262·q·ln q on every prime power q ≤ 2003. That is measured, not proved.

**Status:** no uniform c is proved. "Five routes agree the missing input is third-order joint data at logarithmic order" (§25).

### Lane L2: the projection lane, M(q) and the 3/2 question
Files: `lambda/PROJECTION_TABLE.md`, `M56_pmin3.csv`, `CORRECTION_3HALVES.md`, `SWARM_smx3fol7a.md`, `BLOCKING_SET_CHECK.md`, `PHASE_LOOP.md`, `results/formal/Singer*.lean`.

**Established:**
- The rigorous projection theorem max_u Γ(uD) ≥ M(q).
- An exact census of M(q) for every prime power q ≤ 500.
- M ≥ (3/2 − O(1/k))·d*/k.

**What changed on 30 Nov:**
- The claim "3/2 is the wall" was **withdrawn** after an external 35-page review showed 3/2 + ε (block-sum capacity).
- That improvement has since been made effective with δ = 10^-71.

**Status:** open items are a quantitative stability estimate, "the ln k" factor, and the multiplicative-covering dual.

### Capacity / 15-mark exclusion lane and the lead's board
Files: `CAPACITY_GAP_NOTE.md`, `QUANT_CAPACITY_AUDIT_2026-11-30.md`, `TRANSFER_TESTS_AUDIT_2026-11-30.md`, `YANG_MILLS_CITATION_RESOLVED.md`, `lead_drive/`, `ATLAS_LEADS.md`, `tptp_encodings/`.

These are finite exclusion certificates for 15-mark rulers at diameter 150, plus the lead's board v23 and instrument readings.
- Packages are partly replayed. Of 17,633 atoms, 4,161 were independently verified in one package; another package replays fully, with 2,517 excluded and 15,116 left.
- The 6/79 margin's citation to `gap_transfer_of_nonuniform_tail` (in the separate yang-mills-lean repository) was compiled. It turned out to be a trivial three-line real inequality with no Sidon content, so the citation is downgraded.
- **Status:** finite only. The record says no claim on Erdős 30.

### Not Erdős-related, sharing the branch
These sit on the same branch but are not part of the Erdős 30 work:
- the fit audit (`results/INDEX.md`, `fit_report.md`);
- the sixteen-matrix tree bound (`results/vp_vnp/`);
- the Atlas and database audits (`results/DB_AUDIT_2026-11-30.md`, where only §2, §4, §5 and Part 4 touch Erdős);
- the light-ledger Lean library at the repository root.

The root `README.md`, `LIMITATIONS.md` and `PAPER_SCOPE.md` concern the *Light Keeps the Ledger* paper (122 Lean theorems) and say nothing about Erdős 30.

---

## 2. Strongest established results, with the repo's own grade

The tag in brackets is the closest of {Lean checked / exact replay / proposed / refuted / withdrawn}, followed by the repo's own wording.

### Lean checked (kernel; axioms only propext, Classical.choice, Quot.sound unless noted)

1. **The plateau theorem** (`F_lean/Plateau.lean`): `h N = k−1 ∧ h (N+1) = k ⟹ h (N+2) = k` for N ≥ 1, k ≥ 2.
   - Hence h(587) = 28 from h(585) = 27 and h(586) = 28.
   - h(0..9) are checked by the kernel `decide`. h(10..18) use `native_decide`, which carries the native-evaluation axiom, as the repo declares.
2. **`results/formal/SingerFibre.lean`:**
   - The map (root, length) ↦ (p_i, p_{i+r}) is injective, so the block-sum capacity has **no factor h**.
   - Σ_y f_y² = k + n − 1 for any planar difference set reduced mod d (n = v/d).
   - 2(k − s) + 1 ≤ n, that is 0 ≤ k − s ≤ (n − 1)/2, with no fibre hypothesis.
3. **`SingerFourier.lean`:**
   - ∫ e^{3πix} over the uniform law is −2/(3π).
   - 6 − 20/π < 0.
   - `no_six_gram`: six unit vectors with every off-diagonal value −2/(3π) contradict positive semidefiniteness.
   - The h = 4 analogue stays positive.
4. **`SingerSelection.lean`:** the extremal selection lemmas with their equality cases (a density f with 0 ≤ f ≤ 1, mass 1 and minimum mean a + 1/2 must be uniform on (a, a+1]), and the two block-law specialisations.
5. **Build result:** `./build.sh` exits 0 with 75 axiom lines and 0 `sorryAx`.

**Scope, as the repo states it:** these Lean files do **not** prove 3/2 + ε. They certify that its two load-bearing steps are not false.

### Exact replay — the N^(1/4) constant (HZ form)

**γ = √(ab) ≤ 0.942809491151628931**
- Supplied certificate: n = 512, m = 1024, L = 12, a = 349525/262144.
- All 12,289 covering inequalities hold, minimum exactly 1.
- "Verified by me." It is **not** the state of the art (see the next item).

**The published record, as the repo has it** (optimisation-constants table entry 5a):
- 0.942809048611 [Nutz26, n = 4096], starred (the star means "minimal verification").
- Unstarred row: 0.94304 (COT Corollary 1.2, k ≥ 483).
- The tree's 0.9428094912 sits between these two.

**The family closed form:**
- a = (4n² − 1)/(3n²) and b* = (2n² + 1)/(3n²).
- γ² = 8/9 + 2/(9n²) − 1/(9n⁴), so γ(n) → 2√2/3. The limit is exact.
- S*(n) is **asymptotic, not exact**: the defect Δ at n = 2 is about 1.99×10^-23.

**Self-built certificate:**
- γ ≤ 0.9432684124591, with m = 32, L = 4, 16 kernels, 129 inequalities, a = 341/256.
- It beats HZ's 0.9434925907. It is beaten by [Mad26] 0.943260253 on the same grid.

**Effective bound:**
- h(N) ≤ N^(1/2) + 0.9428094912·N^(1/4) + 0.4483 for N ≥ 35⁴ = 1,500,625.
- The additive constant improves to 0.4455 at N ≥ 10^8 and 0.4446 at N ≥ 10^12. The limit of this route's constant is ab/2 = 0.4444449.
- The true crossing at t₁ = 35 is C* = 0.4481963. The documented negative control at 0.4482 wrongly passes; this is recorded as a failure in `effective/README.md`.
- Grade: proved by Bernstein-certified rounds, re-derived independently.

### Exact replay — the floor sub-lane (ab ≥ 8/9)

**Proved for m ≤ 4** (all R, all L, all symmetric kernels, every real covering-feasible w):
- certified ab ≥ 0.8926474472 at m = 3;
- certified ab ≥ 0.8926911516 at m = 4;
- m = 1, 2 are elementary, with ab ≥ 1.

**b > 0 is a theorem:**
- D = N − S ≤ (m − 1)/2 for odd m and (2m − 3)/4 for even m, with no dependence on L.
- So b ≥ 1/m, and ab ≥ P (odd m) or ab ≥ 3P/2 (even m).

**The L direction:** ab is non-increasing in L, so the floor over all L is equivalent to the floor at L = ∞.

**Certified upper bounds on the infimum** (these are not lower bounds):

| m | upper bound on inf ab(m) |
|---|---|
| 5 | 0.8962964637 |
| 6 | 0.9074074399 |
| 7 | 0.8928636731 |
| 8 | 0.9000106112 |

**Even-m extremal family:** ab → (8/9)(1 + 1/(m(m+2))), verified exactly at n = 2..5, giving 25/27, 49/54, 9/10 and 121/135.

**Guard-rail families:**
- proportional lifts give ab ≥ 1;
- the reflected lift gives exactly 80/81 at L = 1, and 0.98692 at every L ≥ 3;
- a single centred box gives exactly γ² = 1;
- the asymmetric 0.8165 = √(2/3) construction is a scope fact, not a refutation.

### Exact replay — the diameter constant (diameter form; COT printed 1.88607 for k ≥ 483)

| Constant | k range | Source and status |
|---|---|---|
| 1.8860636456 (safe 1.886063646) | k ≥ 483 | The tree's WT-triple: υ = 10, N = 400 cells, 401/401 covering, 4αβ = 3.5572360752, k₀ = 482.348. Files are now in `L1_analytic/cot_wt/`. |
| 37721393/20000000 = 1.88606965 | k ≥ 483 | m6. Precision recovery of COT's own triple; γ² − 4q = 538849/4×10^14. Not a new certificate. |
| 94303/50000 = 1.88606 | k ≥ 483 | m5. A better six-atom WT-triple; 2√(αβ) = 1.8860542275. |
| 1.885868 | k ≥ 1000 | m1. A new HZ-type certificate (m = 64, L = 4, R = 8, 257 inequalities, minimum slack exactly 0, ab = 0.8891009527). |
| 1.8859 | k ≥ 20,000 | m1, same certificate. |
| 1.885843 | — | m1 at the optimal λ. **Proposed, not proved.** |

### Exact replay — the lower side (Singer gaps and projections)

1. **Projection theorem:** Γ(R) ≥ cyc_d(π_d(R)) for every proper divisor d | v. Hence max_u Γ(uD) ≥ M(q).
2. **M(q) computed for all 114 prime powers q ≤ 500** (98 with v composite; 16 with v prime, where the method is empty).
   - M(277) = 1612 > 277·ln 277 = 1557.5, giving a proved saving ≥ k·ln k at that q.
   - M(409) = 2465, ratio 1.0022.
   - Over all 56 cases q ≡ 1 (mod 3): M ≥ 0.4283·q·ln q (minimum at q = 16), mean 0.7414, median 0.7389.
3. **p_min(v) = 3 exactly when q ≡ 1 (mod 3)** (theorem). Here p_min is the smallest prime factor of v.
4. **M(q) ≥ (3/2 − O(1/k))·d*/k** by λ = 1 multiplicity packing, where d* = v/p_min. The multiplicity-only relaxation is sharp at 3/2.
5. **3/2 + ε, effective (m5):** M_d > (3/2 + δ)·d/s with δ = 10^-71 whenever q ≥ 24n/δ (that is q ≥ 72×10^71 at n = 3).
   - The boundary was probed: δ = 2×10^-71 fails.
   - "δ ~ 10^-51 is available with the full margin" — this is **proposed**, not certified.
6. **Exponential-test optimum:** x* = 4.4934094579 (root of tan x = x), c_min = cos x* = −0.2172336282.
   - Energies (h+1)(1 + h·c_min).
   - h ≤ 4 cannot contradict; six terms are necessary.
   - I re-checked c_min and 6 − 20/π = −0.3662 myself.
7. **Planar difference sets** are free of 3-term arithmetic progressions, and H_3 = (q − 1)² and λ_3 = k − 2 for every unit image (theorem; verified on 273,728 images).
8. **The Fejér cap** Γ ≤ 2⌊T_q⌋ + 1 < 2q^(3/2) + 2 holds for every unit image (re-derived). It is the best proved cap only for 2 ≤ q ≤ 96.
9. **Measured, not proved:** min over images Γ ≥ 0.6262·q·ln q for all 188 prime powers q ≤ 2003. The minimum is 0.6261818, at q = 433.
10. **Prime v, finite:** the initial window [0, q ln q) is void for some image at every prime-v case q < 500 (for example 96 cosets at q = 293 and 112 at q = 383).

### Exact replay — finite (see section 4(d))

These are the A–G results above, with independent checkers: 94 + 13 + 10 assertions, 0 failures.

### Proposed / conjectural

1. **The floor** √(ab) ≥ 2√2/3 over all admissible systems. Its source is an unrefereed report (Akwei), quoted second-hand. It is sharp as a limit, and unproved.
2. **The two-branch law** (both branches are **conjectures**):
   - inf ab(m) = 8/9 + 8/(9m(m+2)) for even m. This branch is attained as a limit, so it is an upper bound, and equality is conjectured.
   - inf ab(m) = 8/9 + 2/(9m(m+1)) for odd m. This rests on numerics only; there is no closed-form family.
3. **S1, the concentration target, and the review's ε = 10^-60:** all proposed or unverified.
4. **The empirical log law for s_k.**
5. **(**) for h(588).**

### Refuted / withdrawn
See section 3.

---

## 3. Every withdrawal, correction or refutation recorded (one line each)

### Gap lane and projection lane
1. "3/2 is the wall for all pair-difference information" — **withdrawn**. Block sums of 2–5 consecutive gaps force 3/2 + ε (`CORRECTION_3HALVES.md`, `STATE.md` §27, commit 6b83e39). The three "confirmations" were of one weakened relaxation.
2. The 0.635·q·ln q floor for the minimum over images — **refuted**: 0.6347 at q = 163 and 0.6262 at q = 433 (STATE §21).
3. "The ratio decreases with no positive floor" — **corrected**: it dips and recovers (0.6767 at q = 1009; ≥ 0.7038 sampled to q = 8192).
4. "Every unit image has largest gap ≥ M(q)" — **refuted** as a category error. M is a maximum; at q = 277 one image has gap 1507 against M = 1612 (STATE_OF_WORK §2).
5. The Ramanujan-sum bound |c_d(n)| ≤ τ(d) (τ = number of divisors) — **wrong**. The truth is |c_d(n)| ≤ gcd(d, n); counterexample c_91(13) = −12.
6. Support-level second moments are unit-invariant — **false** (18 vs 20 at q = 7, d = 19). Only the fibre-multiset moments are invariant.
7. "No moment argument can ever work" — **false in general**; true only for the specific truncated relaxation.
8. The stabiliser of order 3m (and the n_eff basis) — **withdrawn** in BOARD/CORRECTION (but see section 7, item 5).
9. t = 2·ln k — corrected to t = ln k at r = (d/k)·ln k.
10. The review's support formula s = k − (n − 1)/2 — **fails** at q = 32 (31 vs 30, triple fibre) and at q = 243 (241 vs 238, quadruple fibre).
11. The review's headline "for any cyclic sets" — **false** without the capacity hypothesis. Counterexample: P = sZ in Z/s², where G/μ = 1.
12. "Moment arguments are empty"/the multiplicative-covering dual — a window-length off-by-one was fixed: a gap ≥ r means r − 1 empty positions.
13. Blokhuis citation — the date is 1994, not 1984. Bruen's bound needs q to be a square; Blokhuis–Brouwer q + √(2q) + 1 was missed.
14. "The multiplier orbit is where the difficulty lies" (the phase-loop frame) — withdrawn. A single projection suffices (`PHASE_LOOP.md`, commit e82e6b1).
15. Orbit resonance as a predictor — refuted (correlation −0.13).
16. The Gumbel sample size — corrected to φ(d)/(3m) (median ratio 0.793 → 0.875).
17. `PROJECTION_TABLE.md`: "all 25 cases with ratio < 0.25 have p_min ≥ 13" — **false**. q = 11, 23, 32 and 53 have p_min = 7.
18. `PROJECTION_TABLE.md`: the column "measured median" was in fact the **mean**.
19. PROJECTION_TABLE coverage: the stored CSV had 77 rows to q = 283 while the text claimed 114. The 20 missing p_min = 3 cases were recomputed and the numbers stood.
20. Pearson r = 0.993 / median ratio 0.814 — re-measured as 0.9904 / 0.793.
21. "X/A² → 1" — **false** as a derivation; the limit is 1 + C_∞ (STATE §20).
22. "D ≤ 0" universally — **false**: D > 0 at q = 167 and q = 419, outside the prize window. D is also indexed by the chosen generator.
23. `SURFACE.md`'s "no exception in 180 rows" — wrong. It is 242 rows, with one exception at (256, 2) → 4.
24. `X_REFERENCE.md`'s T/A² column — wrong in 7 of 8 rows.
25. The §13 joint certificate's b = 0 hypothesis — does not follow as stated. Must be re-derived before reuse.
26. The Stein-bound route — **retired**. Paley–Zygmund dominates it on 269/269 rows, and no fixed-moment argument can bound B* (a three-moment family has B* crossing 1).
27. The `stageB_81.json` value m*(25,6) = 13 — wrong; the exact value is 11.
28. eff_model(2t+1) ≥ 0.699 — a window artefact. The c₂ = 0.12 constant was measured in the wrong regime.
29. "A swarm sent to prove Γ ≤ √2·q^(3/2)" / Cilleruelo-based √2 — **withdrawn**. It came from an invalid substitution: a linear gap is not the circular gap.
30. The √2·q^(3/2) gap bound for Singer sets — **retracted** for the same reason (STATE_OF_WORK §1).
31. The Fejér constant 2 "as a contribution" — demoted to prior art. COT's diameter route is better from q = 97.
32. The bridge s_k ≥ Γ + k − 2 — corrected to Γ + k − 1.

### Floor and constant lane
33. S*(n) = 24n − n/3 + 1/(3n) "exact", and a + b = 2 — **false** by Δ ≈ 1.99×10^-23 at n = 2. It was an SLSQP match to nine digits (`FLOOR_STRUCTURE.md`).
34. "The boundary vectors are exactly optimal" — **unproved** per that correction (130,816 unused positive entries reported by the review, not verified).
35. m8's family forms b = (2n² − 1)/(3(n² − 1)) — not exact. The correct form is (2n² + 1)/(3n²).
36. The 8/(9m²) universal-constant conjecture — **refuted** at m = 4 (0.9276 < 0.9444).
37. "The certificate's family saturates the optimum in m" — withdrawn.
38. The pin inf_5 ∈ [0.8963043, 0.8963116] from m1's relaxation — **void**. m5's certified 0.8962964637 lies below it.
39. "L = 1 is worst" (d2's Lemma A) — backwards. Large L binds.
40. The b = 0 refutation route — dead by theorem (D < m/2 strictly).
41. The checker bug — a greedy active-set without a KKT re-check gave a false D = m/2.
42. False dips below 8/9 (0.8736 at m = 5) — caused by non-optimal duals. Rule: a primal w must be exhibited.
43. The naive grid minimum (3.68 at m = 8) — "uninformative".
44. The effective bound's sharpness claim (0.4482 fails) — **wrong**. 0.4482 passes; 0.4480 is the failing side, and C* = 0.4481963.
45. Rounding: 0.9432684 → 0.9432684124591, and 1.8860636 → 1.8860636456 (safe 1.886063646). The short forms rounded the wrong way.
46. "0.9428095 is the state of the art" — withdrawn. Nutz26's 0.942809048611 is better, and COT's 0.94304 is "best not-starred", not "refereed".
47. "WT is second-best" — wrong. In 5a form the order is Nutz < the tree's replayed certificate < WT < COT.
48. "Beating the published record" (small certificate) — true only against HZ's row.
49. "0.94349 is the frontier" without a k-range — corrected: 0.94304 for k ≥ 483.

### Instrument and finite lanes
50. C_N (wrap-collision count) as the prize target — **refuted**. At p = 199, N = 78806: C_N = 4463 = 15.9·√N (`THE_QUANTITY.md`).
51. End-gap census counts 54/639/99/960 — wrong (the enumerator emitted non-Sidon sets). Corrected to 1/2/0/0 at k = 10..13.
52. "An end-gap-1 optimal ruler gives h(588) = 29" — false implication.
53. `check_independent.py` — two of the lead's own assertions were wrong on the first run (an off-by-one, and a slack at N = 63).
54. Transfer tests: the 2,867 and 891 sets overlap in 694, so the union is 3,064, not 3,758. The graded-price counterexample is pair-labelled. 16,579 is the row count *after* dropping 26 rows.
55. The yang-mills-lean citation was recorded as "unverifiable". It was then read and compiled, and found to be a trivial inequality with no Sidon content — downgraded.
56. LJCR (the La Jolla Covering Repository) "does not cover (1057,33,1), (59293,244,1)" — wrong. It covers both.
57. x² − x + 1 called Φ₃ — wrong. It is Φ₆. The link to the Singer modulus is at the level of fields only.
58. "The only number-field fact in the tree" — false.
59. The `VERIFICATION_LOG` quoted a three-file build line that the current `build.sh` cannot produce — corrected.

---

## 4. Separated by what each result bears on

### (a) The CONSTANT on the N^(1/4) term (upper side)

**Published frontier, as recorded:**
- 0.98183 (CHO, Carter–Hunter–O'Bryant 2025)
- 0.94349 (HZ, all k)
- 0.945 + 0.447 (COT Corollary 1.1, all k)
- 0.94304 + 0.44466 (COT Corollary 1.2, k ≥ 483)
- 0.942809048611* (Nutz26, star = minimal verification)
- 0.943260253 (Mad26, on the m = 32, L = 4 grid)

`erdosproblems.com` still shows 0.98183.

**The tree's numbers:**
- 0.9428094912 (replayed supplied certificate).
- 0.9432684124591 (self-built).
- The effective +0.4483 version.
- Diameter-form constants 1.8860636456 / 1.88606965 / 1.88606 (k ≥ 483) and 1.885868 (k ≥ 1000). Halved, these are N^(1/4) constants 0.9430318 / 0.9430348 / 0.94303 / 0.942934 — all worse than the tree's own replayed 0.9428095.

**The floor:**
- The HZ smoothing method cannot go below 2√2/3 = 0.9428090416 **if** the floor holds. Unproved; proved only for m ≤ 4.
- COT conjecture (5.2/5.3) that every WT-triple has 2√(αβ) ≳ 1.886, i.e. about 0.943. The tree's 0.9428095 already sits below that conjectured value, as `UPPER_BOUND_LITERATURE.md` §7 notes.
- COT Theorem 5.4 (proved): 2√(αβ) > √2 for every WT-triple.

**Bottom line in the repo:** "Closed because 2√2/3 > 0: a positive coefficient cannot express √N + O(N^ε). Tuning constants in this family is over."

### (b) Anything bearing on the EXPONENT 1/4 (upper side)

**Nothing in the tree lowers the exponent below 1/4.** What the tree has instead:

1. **The exact equivalence** (THE_NEXT_MOVE): the prize holds exactly when s_k = k^(1+o(1)). The best proved bound is s_k ≤ 1.886064·k^(3/2), that is exponent 1/4 in N.
2. **Every interval-side instrument proved here lands at N^(1/4) or worse:**
   - ordered pair sums: k(k+1) ≤ 4N − 2;
   - cut-loss: B ≥ K⁴/(4L);
   - gap words: exactly the classical k ≤ √L + L^(1/4) + 1;
   - ordered-layer autocorrelation: not asymptotic.
3. **The three diameter no-gos** (section 5) show that whole classes cap at γ = 2 or transmit γ. They say nothing about the exponent itself, but the conclusion drawn is that "a successful gap argument has to use genuine positional information".
4. **COT Theorem 5.4:** the WT framework cannot reach b = 0, i.e. cannot remove the N^(1/4) term. HZ-type smoothing floors at 2√2/3 > 0 if the floor holds. So **both known frameworks are proved or conjectured to be stuck at exponent 1/4** with a positive constant.
5. **Empirical only:** the Rokicki–Dogon savings fit favours s_k ≈ c·k·(log k)^1.25 (ΔAIC 3532), i.e. consistent with the prize. On k ≥ 20,000 the log and power fits are tied.
6. **A cross-lane remark** (GAP_CEILING §3): "the construction side is capped at exactly the exponent the upper-bound side starts from".
   - The Singer route can give at most h(N) − √N ≈ 0.943·N^(1/4).
   - So refuting the prize with Singer sets needs Γ ≥ k^(1+2ε) with 2ε ≤ 1/2.

### (c) The LOWER side

**What M_d is.**
- Take the Singer set D ⊂ Z/v and a proper divisor d of v, and put n = v/d.
- Reduce mod d: π_d(D) is a multiset in Z/d with fibre counts f_y. Every nonzero residue mod d is a difference at most n times, which is the "capacity" n.
- Let P be its support, s = |P| (s = q + O_n(1), proved), and μ = d/s the mean gap.
- **M_d = max over units u ∈ (Z/d)* of the largest cyclic gap of u·P.**
- M(q) = max_d M_d. By divisibility monotonicity, M(q) = max over primes p | v of M_{v/p}, and in all 98 computed composite cases the maximum is at d* = v/p_min.

**What "3/2 + ε" says:** M_d > (3/2 + δ)·d/s. That is, some unit dilate of the projected support has a gap at least (3/2 + δ) times its mean gap.
- Asymptotic version: from the external review, with ε non-effective.
- Effective version: δ = 10^-71 for q ≥ 24n/δ.

**What it would imply for h(N).** The chain is:
1. Projection theorem: Γ(uD) ≥ cyc_d(π_d(uD)), so max_u Γ(uD) ≥ M_d.
2. Cutting the Singer circle at that gap gives a k-mark ruler of diameter v − Γ, so s_k ≥ Γ + k − 1.
3. That gives h(N) ≥ √N + about Γ/(2k), at the special N = v − Γ + 1.

With d = v/3 and s ≈ q, the 3/2 + ε statement gives Γ ≳ (3/2 + δ)·q/3 ≈ (1/2 + δ/3)·q, hence h(N) − √N ≳ 1/4 + O(δ). That is an O(1) improvement.

**My own observation (not stated in the repo):**
- This is **weaker than the trivial pigeonhole bound** on the full circle: Γ ≥ ⌈v/k⌉ ≈ q.
- It is also weaker than the literature's Γ ≥ q + √q − 1 (Banakh, MathOverflow 265085).
- At q = 277: v/k = 277.0, while (3/2)(d*/k) = 138.5.
- So 3/2 + ε has **no new consequence for h(N)**. Its value is methodological: it shows that the 3/2 barrier was a barrier of one relaxation only.
- The repo frames the whole content of a proof as "the factor ln k" (PROJECTION_TABLE: pigeonhole gives M ≥ d*/k, so M/(q ln q) ≥ 1/(3 ln q) → 0).

**Other lower-side facts:**
- **Literature baseline:** Γ ≥ q + √q − 1 (Banakh). Banakh's Problem 2 asks whether Γ > C·q is possible for every C, and is open; S1 (Γ ≥ c·q·ln q) would settle it.
- **S1 would give** s_k ≥ c·k·ln k + k − 1, i.e. h(N) ≥ √N + (c/2)·ln k along special N. A logarithm, prize-consistent. It cannot refute the prize; only s_k ≥ k^(1+δ) could.
- **Proved at single q:** M(277) > 277·ln 277, so c ≥ 1 at q = 277 (and 1.0022 at q = 409).
- **Finite uniform statement:** M(q) ≥ 0.428·q·ln q for all 56 prime powers q ≡ 1 (mod 3) up to 500. This is computation, not a theorem in q.
- **Upper caps on Γ:**
  - Fejér, < 2q^(3/2) + 2 (best for q ≤ 96);
  - COT diameter, Γ ≤ 1.89·k^(3/2) − k + 1, and 1.886064·k^(3/2) − k + 1 for k ≥ 483 with the tree's WT-triple.
- **Unit projections and the prime-v case:**
  - the projection method is empty for prime v (16 of 114 cases at q ≤ 500);
  - the constant it gives is about 2/p_min;
  - three prime-v "companions" were proposed (trace products, interval folds, 3-term-progression development), each reducing to "third-order joint data at logarithmic order";
  - the 3-term-progression device costs about 2/3 (0.644 against 1.89 times q·ln q at q = 17).

### (d) Finite computations

**Exact values and records of h:**
- Exact h(N): 54 values to h(218) = 18 (real relaxation) and to h(375) = 23 (integer refinement).
- Exhaustive h(N) for N ≤ 40 from the definition.
- The Lean powerset h(0..18).
- The oracle h(1..107) and G(2..13) (two independent solvers).
- Audit of N ≤ 586 (h − √N maximum at N = 493).
- h(587) = 28.
- Excess records 0…17 to N = 15,875,645 (168 witnesses re-verified; h(4,118,064) ≥ 2046).
- Cyclic maxima m(v) for v ≤ 100: m(v) = b(v) except at 33 moduli, where m(v) = b(v) − 1.
- 140 affine-minimised Singer and Bose–Chowla sets for q ≤ 256.

**Searches and surfaces:**
- End-gap census k = 10..13. The last-gap ≥ 9 half is excluded on 8 of 32 branches (3.45×10^9 nodes).
- The m* surface (degree of the polynomial certificate, 446 rows, q ≤ 256).
- Γ_min over all images for 188 prime powers up to 2003 (15.6M images).
- The M(q) census for q ≤ 500.

**15-mark capacity exclusions at diameter 150:**
- 17,633 atoms.
- Certificates independently verified for 4,161 of them; another package fully replays 2,517 exclusions.
- 15-mark global run: 8 eligible fibers empty in 4–6 pairs (from the lead's board; not replayed in this tree).

**Other:**
- TPTP (Thousands of Problems for Theorem Provers) first-order encodings, validated by exhaustive evaluation. No prover is installed.
- Rokicki–Dogon savings data (40,174 orders) and the fit.

---

## 5. No-go theorems recorded (classes of method that cap at γ = 2 or transmit γ)

### Upper side (diameter form; γ = 2 is the Erdős–Turán / Lindström constant)

**NG-1. Cartesian-packing ceiling — γ = 2** (m3, swarm smx3lznub, `results/swarm_smx3lznub/m3_tensor_nogo.md`).
- *Class:* form B = A^d; nonnegative weights on any shift subset of an integer box m_1 × … × m_d; bound the second moment coordinatewise by r_A(v) ≤ 1; apply Cauchy–Schwarz on a containing rectangular box.
- *Envelope:* exactly B(k) = max_m (k²·m/(k+m−1) − m) = k² + k − 1 − 2k·√(k−1) (real relaxation), attained by the 1-D unweighted grid. Also (k² − B(k))/k^(3/2) → 2.
- *Conclusion:* no dimension, box or weights beats γ = 2.
- *Checked by the lead:* the 1-D chain and the closed form.
- *Attributed, not independently checked:* the multi-dimensional reduction. The proof file contains it (via the product kernel ⊗((k−1)I + J) and E_S ≥ W²/m_S).

**NG-2. Weighted first-moment short-order certificates — ceiling γ = 2** (m7).
- *Class:* arbitrary c_r ≥ 0.
- *Envelope:* max_s B_s with B_s = (ks − q_s)(ks − q_s + 1)/(s(s+1)), q_s = s(s+1)/2, under the constraint q_s ≤ ks. (Dropping that constraint is a recorded trap.)
- *Values of (k² − B)/k^(3/2):* 1.5495, 1.6484, 1.6938, 1.7461, 1.8680, 1.9416, 1.9597 at k = 10, 16, 20, 28, 100, 483, 1000, rising to 2.
- *Relation to NG-1:* the envelopes cross (1.9416 against 1.9525 at k = 483), so this class is not contained in NG-1.
- *Also:* the boundary-gap curvature refinement E_l = l(l−1)(l+1)²/6 moves only Θ(k).

**NG-3. Ordered-gap / contiguous-window rank relaxation — TRANSMITS γ** (m8, `m8_gap_window_barrier.md`).
- *Class:* the windows x_{r,i} = a_{i+r} − a_i are distinct integers with x_{r,i} ≥ b_{r+1}, all other geometry dropped.
- *Exact optimum:* M_k(b) = max over 2 ≤ j ≤ k−1 of (b_{k−j+1} + j(j+1)/2 − 2).
- *Result:* if m² − γm^(3/2) − C₀m ≤ b_m ≤ m² − γm^(3/2) + C₁m, then −(C₀+2)k ≤ M_k + 1 − (k² − γk^(3/2)) ≤ (C₁ + 3/2)k, the upper bound for k ≥ 9γ².
- *Conclusion:* no γ − ε can be deduced; the class passes γ through unchanged.
- *Checked numerically by the lead:* (Z − target)/k = −1.26, −1.54, −1.68, −1.82, −1.90, −1.94 at k = 20..3000 for γ = 2.
- Bootstrapped from nothing, the same relaxation gives only k(k−1)/2.

**Combined statement recorded:** every counting/structural class examined either caps at 2 or transmits γ. A gap argument needs genuine positional information.

### Other recorded upper-side obstructions

| Obstruction | Statement | Source and grade |
|---|---|---|
| Uniform-window family closed | For nonnegative window weights b, Σr_b² ≤ (k−1)V + W² and V ≥ W²/m, with equality only at the uniform window. No re-weighting beats Erdős–Turán; positive convolutions and nonnegative even trigonometric probes are emptied likewise. | `README.md` A; proved |
| Single centred box | γ² = 1 exactly (three proofs). Proportional lifts: ab ≥ 1. Reflected lift: 80/81, flat in L. | Proved |
| HZ's theorem | Averaging individually valid systems cannot beat the best constituent. | Cited |
| Per-component arguments | Fail: an m = 4, L = 2, R = 2 witness has ab = 66415/69984 = 0.949 with Cov(a_r, b_r) > 0, and a component scoring 0.6312 alone. Caveat recorded: the witness is 7% above the floor, so "dead as a general strategy, not proved dead near the boundary". | Exact witness |
| COT Theorem 5.5 | (α+2υ)β ≥ 3 and (α+υ)β ≥ 2, so the largest-gap constant 4 cannot be improved within WT-triples. | Cited, read at the PDF |
| COT Theorem 5.4 | αβ > 1/2, so 2√(αβ) > √2: the WT framework cannot give b_∞ = 0. | Cited |
| COT Conjecture 5.2/5.3 | WT floor ≈ 1.886. | Conjecture |
| Fejér/Delsarte positive-definite test functions (gap cap) | Ψ_max = R + 1 + O(R³/v²), so relative gain O(1/q). A better kernel cannot beat constant 2 in that mechanism. | **Measured by LP, not proved** (GAP_CEILING §3) |
| Fourier, any order | The fourth moment already contains D_N; global H^p for 0 < p < 4 depends only on k. | `reports/04` |
| Fixed-prime sieves | Ruzsa CRT sets are exactly equidistributed mod every prime in any fixed finite set P, with k < √N < k + 1/2. | `reports/05`; theorem |
| Homometric pair | R = {0,2,7,18,22,31} and S = {0,2,15,20,24,31} have identical difference sets, so every instrument that is a function of the pair-count function is blind. | Exact |
| Count-only relaxations | A relaxed support exists with missing mass 0. | BOARD closed list |
| Raw higher moments / triple windows | Give only k ≤ (1+o)D^(2/3). | BOARD closed list |
| C_N target | C_N/N ≥ m²(m+1)²/(8M⁴) for every modular Sidon set; lim inf ≥ 1/128 along Ruzsa CRT sets; C_N/√N unbounded. | Refutation |
| Integer refinement | O(1) gain only. | BOARD |
| Arity-4 counting relaxation | Vacuous, so no four-mark ledger (`lead_drive/LEDGER_DECISION.md`). | Reasoned |

### Lower side (Singer gap) obstructions

| Obstruction | Statement | Source |
|---|---|---|
| Single-image arguments | The gap vector {1, 2, 4, …, 2k−2} satisfies the gap sum, distinctness, Lipschitz and telescoping identities, yet λ_r = 0 for r ≥ 2k − 1. Cross-image information is necessary. | STATE §3, theorem |
| Second order | A rational mixture matches the random-subset S₂ exactly with λ_r = 0 above 3k − 5. F₂ = r(r−1)/v exactly (hypergeometric), so no second-order proof of the vacancy bound exists. | `second_order_nogo.md` |
| Fibre-multiset coverage second moments | Σ_a C_u(a)² = (k + c_d)r + λr(r−1) for every unit u. Order 2 is exhausted for the multiset. | Theorem |
| Support second moment | Capacity-only quadratics certify at most d/s + 1 + o(1), ratio → 1 < 3/2. | m8, swarm smx3fol7a |
| λ = 1 multiplicity packing | Caps at 3/2 with an explicit extremal multiset. Still true, but superseded by 3/2 + ε. | Theorem |
| Block-sum capacity relaxation | Tops out at 2: T_n = n + U + ε_n is stationary, mean 1, gaps in [0, 2], block laws tiling Lebesgue for every h. Capacity alone cannot force an unbounded gap. | m1 |
| Exponential test | h ≤ 4 gives no contradiction, since c_min = −0.2172 > −1/4. A longer horizon gives no ε without quantitative stability. | m1 |
| Axioms plus Frobenius invariance | Insufficient: sets with the right size, one double class, Σn² = q + 3 and invariance under every unit still have gap O(q) (q = 2557, gap 1261 < q/2). They fail only A_n(t) = 3. | m8, swarm smx33c7rz |
| Per-realisation X | Over all partitions of v into k distinct parts, max X exceeds the budget (1.70 at c = 0.25; 5.6×10³ at c = 1). | m4, Theorem C |
| Union bound | Reach O(q); the Frobenius stabiliser is additive (1 + 2/q); only unit marks serve. | STATE §21 |
| Size-only blocking/stability theorems | Stop strictly below 3(q+1)/2 (Blokhuis–Brouwer–Szőnyi–Weiner Thm 3.5; the projective triangle attains 3(q+1)/2). The blocking-set form is an identity (b(S_u(r)) = nr(q+1) − v + n·E_u(r)), not a reduction. | m3, m6 |
| Spectral magnitudes | Fejér/Delsarte instruments using only magnitudes are constant on the multiplier orbit (dilation permutes magnitudes), so they cannot see max_u. | PHASE_LOOP |
| Discriminants | The log-discriminant equals log v for every unit image. | m6 |
| Inclusion–exclusion (Bonferroni) | Dies at r ≍ q; needs order Θ(c·ln q). | STATE §22 |
| Moment space | A zero-free construction shows moments cannot imply even one empty interval. CRT/covering: Γ*_v ≥ 1 + Σ(Γ_i − 1) ≤ k. | BOARD |
| Stein size-bias | No fixed-order moment bound on B* exists. | `fraction/bridge.md` |

---

## 6. Open questions the repo itself names as sharpest

### Floor lane (L1)
- **"A closed-form odd-m family is now the sharpest open question on this lane"** (`SWARM_smx3gqycu.md`). m2's evidence: a near-flat-plus-spike mixture with λ ≈ 0.907.
- A whole-class certified lower bound c_m > 8/9 at m = 5, 6. The suggested route: certify the order-2 moment relaxation. A certified optimum would give inf_6 = 49/54 exactly; there is 0.83% of room at m = 5 and 1.85% at m = 6. A piecewise certificate over the kernel simplex is needed (5-dimensional at m = 5, 8-dimensional at m = 6).
- **Whether inf ab(m) ≥ 8/9 for all m, and with what uniformity in m.** The floor itself is "the largest open item in the tree".
- `FLOOR_NEXT_STEP.md` gives the order: Step 1 certified global search at small m; Step 2 R = 1 theorem; Step 3 local/per-component no-go near the boundary; Step 4 linear-form dual t·a + b ≥ 2√(8t/9).
- Diameter: improve 1.88607 by a genuinely new argument. Check m1's optimal-λ value 1.885843 ("worth one check").

### Gap lane (L2)
1. **"A quantitative stability estimate at L = 3/2 + δ"** — named as "the single item that would turn the effective δ into a usable one".
2. **"The ln k"** — third-order joint data at multiplicative ratios. A first-moment inequality Σ_u W_r ≥ 1 at r = (d*/k)·ln k would give c = 1.
3. **The multiplicative-covering dual** with overlap control.
4. **The self-contained question (§25):** does A_n(t) = 3 for t ≠ 0, plus the occupancy data, force a gap ≥ c·q·ln q?
5. **The concentration target (§23):** Var(H_{q ln q − 1}) ≤ 2.13·A² for all q gives Pr(Γ ≥ q ln q) ≥ 0.319, hence s_k ≥ k·ln k. Equivalently (I): λ_r ≥ λ_0 at r = c·q·ln q.
6. **A separate argument for prime v.**

### Finite lanes
- (**) — uniqueness of the optimal 28-mark ruler up to reflection — would decide h(588). a(29) is unknown.
- Push the saving-law data past k = 40,178.
- Attribution is blocked for about 17 of the owner's papers the Atlas names that the workspace cannot read.

---

## 7. Things that look inconsistent or unverified to me

1. **Stale summaries contradict the corrections.** `results/STATE_OF_WORK.md` is marked "read first" in `INDEX.md`, yet still asserts:
   - line 24: "optimum is closed-form … S* = 24n − n/3 + 1/(3n)";
   - line 27: "The certificate's boundary vectors are exactly optimal".
   The same assertions stand in `erdos30/BOARD.md` lines 353 ("so a+b = 2 always") and 484, `L1_analytic/FLOOR_NEXT_STEP.md` lines 12, 88 and 90, and `UPPER_BOUND_LITERATURE.md` lines 101–102 ("so a + b = 2").
   `FLOOR_STRUCTURE.md` (correction block in §2) says S* is only asymptotic, a + b = 2 is false at order 10^-23, and exact optimality of w is unproved. The numbers are unaffected; the wording "exactly optimal" is not supported.

2. **`STATE_OF_WORK.md` lines 31–32** list as closed "m = 5, L = 1 (certified ab ≥ 0.8921)" and "the fully-tight spectral-factor class". I found **no file in the tree** containing 0.8921 or a spectral-factor certificate. The only m = 5, L = 1 numbers stored are *upper* bounds (0.9036085 from m3; 0.919923 from m8). Unbacked.

3. **`STATE_OF_WORK.md` line 73:** "M(q) ≥ (3/2 − O(1/k))·d*/k, proved twice by unrelated mechanisms". Commit 611f1f0 says "for all prime powers". But the blocking-set mechanism gives 3/2 **only for prime q** (Blokhuis, 3(p+1)/2, prime p; `BLOCKING_SET_CHECK.md` §1 says so explicitly). For non-prime q, Bruen and Blokhuis–Brouwer give β ≈ q + O(√q), i.e. a ratio tending to 1. So the second proof covers prime q only.

4. **`L2_instrument/lambda/PROJECTION_TABLE.md` line 105** still reads "25 weak (composite v with p_min ≥ 13)" right after the correction that struck the same claim. Counting the file's own table, I get 25 cases below 0.25: 21 with p_min ≥ 13 and 4 with p_min = 7 (q = 11, 23, 32, 53).

5. **Stabiliser "correction" looks like a conflation of two objects.**
   - `BOARD.md` lines 261–264 and `CORRECTION_3HALVES.md` line 76 say the recorded stabiliser order 3m "is wrong" and that image counts using φ(v)/(3m) "need recomputing", treating the Gumbel-shift size as unverified.
   - But `STATE.md` lines 961–962 verify |Stab(D)| = 3m for all 57 sets, with M·|Stab| = φ(v) in every row. `structure/REPORT.md` verifies H = ⟨p⟩, |H| = 3m on all 70 sets.
   - The counterexamples quoted (q = 4, d = 7: {1, 2, 4}; q = 9, d = 13: ⟨4⟩ of order 6) concern the stabiliser of the **projected support in Z/d**, not of D in Z/v. In Z/21 at q = 4, the multiplier 2 has order 6 = 3m; I checked: 2^6 = 64 ≡ 1 mod 21.
   - So φ(v)/(3m) for images in Z/v appears correct. The correction applies only to counts of projected images. Worth an explicit check before discarding the Gumbel numbers.

6. **`results/swarm_smx3lznub/NOTES.md` line 4:** "The exact-data target is gamma near 1.47 (see `results/erdos30/L1_analytic/SWARM_smx3gqycu.md`, two-branch law)". That file contains no 1.47. Its two-branch law concerns inf ab(m) → 8/9, i.e. a diameter constant ≥ 2·√(8/9) = 1.8856, not 1.47. The pointer is unsupported.

7. **`results/swarm_smx3lznub/NOTES.md` lines 122 and 137–145** call m1's 1.885868 (k ≥ 1000) "the largest improvement of the session". The written-out orderings omit the tree's own replayed n = 512 certificate.
   - In diameter form that certificate is 2 × 0.9428094912 = 1.8856190 (DB_AUDIT §5: the diameter form is 5a with γ = 2c).
   - That is better than 1.885868 and than m1's unproved 1.885843.
   - m1's value may be the best **with an explicit diameter threshold** (k ≥ 1000), since no threshold is stated for the n = 512 certificate. The claim needs that qualifier.

8. **`UPPER_BOUND_LITERATURE.md` lines 261–265** still say the WT-triple certificate "rests on a file under `.ultramath/`" and ask the next session to copy it. It is already at `L1_analytic/cot_wt/cert_400.json`, with `verify_cert.py` and `check_wt_independent.py`. The file is also stale in two other places:
   - Its §1 record table (line 21 onward) has no Nutz26 (0.942809048611*) or Mad26 row (0 occurrences of "Nutz" in the file).
   - §6 still says "The best c is 0.9435".

9. **`erdos30/BOARD.md` line 305** still says swarm smx3gqycu is "Live … results pending". `L1_analytic/SWARM_smx3gqycu.md` records 8/8 accepted, with the two-branch law.
   Neither BOARD nor STATE_OF_WORK mentions the smx3lznub results (the three diameter no-gos, 1.88606, 1.885868). The two "read first" documents therefore lag the commits.

10. **COT numbering.** `GAP_CEILING.md` lines 60 and 110–111 and `SINGER_GAP_LITERATURE.md` cite "COT Corollary 1.4" for diam ≥ k² − 1.89k^(3/2). `UPPER_BOUND_LITERATURE.md` §7 (read at the PDF) attributes the diameter statement to Theorem 2.3 and the N-form to Corollaries 1.1/1.2, and says that "Theorem 1.6" was mis-cited. The corollary numbers should be checked once against the PDF.

11. **The 3/2 + ε result's consequence is not stated in the repo** (my point in section 4(c)). For n = 3 it yields Γ ≳ q/2, below the trivial ⌈v/k⌉ ≈ q and below Banakh's q + √q − 1. The record should say plainly that it improves a relaxation, not any bound on Γ or h(N).

12. **Unverified items the repo itself flags:**
   - the review's ε = 10^-60 and its six other "repairs";
   - the 35-page review itself (only parts reproduced);
   - the Akwei floor (unrefereed);
   - HZ Theorem 2.1's proof (used as an external input for the effective bound);
   - m3's multi-dimensional reduction in NG-1;
   - the 130,816 unused boundary entries;
   - the Banakh answer-snippet bounds (O(n^(3/4) log n));
   - the Ruzsa 2026 survey §3 (unread, behind a 403);
   - Bruen, Blokhuis and Blokhuis–Brouwer (zbMATH reviews only; papers not opened);
   - the 13,472 quantitative-capacity atoms not replayable from the package (pass boundaries not recorded);
   - the Delsarte "2 is the end of this mechanism" (LP-measured, not a theorem).

13. **Minor.**
   - The `L1_analytic/README.md` headline still says the lane is "closed" on the strength of the unrefereed floor. That is a framing choice, but the floor is unproved for m ≥ 5.
   - `effective/README.md`'s reproduce block still lists `check_bernstein_independent.py 35 4482 …` with the comment "fails, as it must". The FAILURE section below it corrects this, but the command line itself was left as is.
