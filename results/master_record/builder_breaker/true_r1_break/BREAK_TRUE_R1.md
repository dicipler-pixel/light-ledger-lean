# Erdős Problem 30, TRUE side, round 1 — the break

**Jeromie Beasley** · breaker's record, round 1 · 1 December 2026
Target: `BUILD_TRUE_R1.md` (the weight across the bubble wall). Method: straw man it, kill it, rebuild it. For each claim I attacked the strongest form and wrote down what would break it before running anything. "Failed this way" means the claim failed in the stated setup. It does not mean the idea is dead.

Grades: **derived** (proved here), **measured** (computed, not proved for all sizes), **recognised** (already known), **conjecture**.

Every script is in `/home/claude/bb/true_r1_break/`, carries a `# SCRIPT:` line, and runs as is (Python 3 + numpy). I wrote my own library (`brk_lib.py`): own ledger code, Singer sets built from a randomly chosen primitive cubic (a different route from the builder's), Bose sets, Ruzsa sets, and random cuts. I read the builder's files and did not edit them. Console outputs are in the `*.log` files and raw outputs in the `*_out.json` files.

---

## 0. Verdicts in one table

| # | Builder's claim | Verdict | Evidence (short) |
|---|---|---|---|
| 1 | Theorem A, the exact ledger | **stands** | Re-derived on paper; 668 exact readings, 78 fresh sets, u from 1 up to 2N, zero failures. Holds for non-Sidon sets too. |
| 2 | Theorem C, blindness | **stands with repair (scope)** | The proof is right for window-anchored kernels. The "covered" list overreaches: a quadratic phase anchored to the ruler is not blind (28 of 30 window lengths on the homometric pair). |
| 2b | Theorem C hides the two-wall flow (owner's question) | **derived: yes** | The left wall and the right wall each average to the same pair count, so the signed flow sums to exactly 0. Signed flow times content is third order, escapes the theorem, separates the pair at 26 of 30, and is mirror-odd (§3). |
| 3 | Theorem D, window moments ↔ rank gaps | **stands; recognised-grade** | 320 of 320 exact (r = 2…6, u > N, a non-Sidon set). It is elementary double counting, true for any set, almost certainly folklore. |
| 4 | Conjecture 1 "⇔ Erdős 30 at u = √N" | **stands with repair: one direction only** | Conjecture 1 ⇒ Erdős 30 is derived. The converse also needs LAG(√N) + EDGE(√N) = O(N^(1/2+ε)) for near-extremal sets, which is not proved. Measured LAG share at √N is ≤ 3.6% on all data. |
| 5 | §2b "the need is …" at u = N^(1−δ) | **stands with repair (wording)** | That condition is sufficient. It is not necessary, because INTERIOR was dropped. |
| 6 | Conjecture 2, the outer-wall floor | **stands with repair** | Vacuous at u ≈ √N (the O(√N) term swallows θ₀u). At the Erdős–Turán scale the floor holds across whole populations: k = 6–11, every ruler up to length G(k)+3…+10, floor 0.23–0.45. Singer family (400 dilates × 4 cuts at q = 31, 61, 101): floor 0.31 → 0.34 → 0.35, not falling. |
| 7 | The split is information, not read-back of (k, N) | **stands** | At fixed k and N, the EDGE share spreads e.g. 0.08–0.62 (k = 7, N = 36). End mass explains only R² ≈ 0.2–0.9 (typically 0.4–0.6) of it. On exact optima the ruler is unique per size, so there is one sample per k. |
| 8 | "Optimal rulers are crowded at their ends, matching Carter–O'Bryant–Tao" | **failed this way (mostly an artefact)** | Tip crowding (END MASS) is the shortest-window selection: shortest windows of Singer dilates read 0.78–0.82 median, random cuts 0.96–0.99. Small-k crowding is shared by all short rulers of that k, not special to the optimum. Records above 300 marks are macroscopically flat (0.202 vs flat 0.200). Carter–O'Bryant–Tao themselves say the best known constructions lack the property. |
| 9 | §5.3 record events are "outer-wall events" | **failed this way (construction artefact)** | Neighbouring record rulers are nested windows: ruler k is k consecutive marks of ruler k+1 (605⊂606⊂607⊂608, 1312⊂1313⊂1314, 2045⊂2046). The boundary moves by construction. |
| 10 | Witness efficiency: "no genuine cross-wall ρ² above 0.59" | **refuted with witness; the reading stands** | WA (plain wall weight) at reach s = u reaches ρ² = 0.64 (2,046-mark record, u = √(kN)), rising with k. The reason is circular: at s ≥ u, WA contains −a_t(a_t−1) exactly. "Failed this way as a witness" still stands. |
| 11 | Discrete offset speed limit, "max ratio 1.000, as B209 says" | **inequality stands; tightness reading refuted** | All 12 steps at ratio 1 have E_B = 0: the weight term is absent and the movement is all in the sin²θ·spread term. Among steps with E_B > 0 the maximum ratio is 0.612. Median step angle is π/4, so these are not small steps. |
| 12 | Lemma G (regularity pigeonhole) | **stands; wording repair** | The proof checks. The corollary needs w_m ≤ w at one m only, not for all m. "Regularity costs size" overstates it: β → 0 gives k ≤ √N + O(1), not a small k. |
| 13 | Robust pigeonhole N^(3/8), N^(1/3) | **untested sketch** | Not checked. A failed rough sketch is not evidence that the route is closed. |

---

## 1. Theorem A — the exact ledger (stands)

**On paper (derived).** Σ_t a_t = ku. A pair at lag d < u shares u − d windows, so Σ_t a_t² = ku + 2P. V = Σ a_t² − (ku)²/T. Insert P = u(u−1)/2 − Δ and multiply by T/u². Using T(u−1)/u = N − N/u + (u−1)²/u gives exactly k² − N = (u−1)²/u − N/u + kT/u − 2TΔ/u² − TV/u². The edge/interior split is a partition of the windows about one common mean, so V = V_edge + V_int exactly. No step uses the Sidon property. Sidon is used only for LAG ≥ 0, which is where the bound comes from. Edge cases: at u = 1, BOUND = (k−1)N, EDGE = LAG = 0 and INTERIOR = kN − k², which reproduces E. For u > N the interior set is empty and the identity still holds.

**Why the check proves it:** it is an exact rational assertion on sets the builder never used, run with independent code, at window lengths outside the builder's grid. Any off-by-one in T, in the window range or in the lag weights would fire.

**Run (`brk_ledger_exact.py`, `ledger_exact.log`):** 78 sets and 668 readings:
- records k = 2–40 plus spot records up to 3,792 marks;
- Singer sets p = 5…43 by my own construction, each cut at 3 random gaps (not the largest), plus a random dilate;
- Bose and Ruzsa sets;
- three random non-Sidon sets;
- the homometric pair;
- u ∈ {1, 2, 3, √N, N^(3/4), N−1, N, N+5, 2N}.

**0 failures.** On non-Sidon sets LAG goes negative in 8 readings while the identity still holds, so the identity is algebra and the bound is Sidon.

---

## 2. Theorems C and D, and the scope repair

**Theorem C (stands with repair).** The proof is correct for Σ_t Σ_{x,y∈A} G(x − t, y − t) summed over all t. The restricted range t ∈ [−(u−1), N−1] gives the same answer because every window that holds a mark is in that range. A constant-term statistic such as Σ_t(a_t − c)² brings in T = N + u − 1. N − 1 is the largest difference, so that is still a function of the difference multiset. I checked this edge case and it is fine.

**The overreach.** The "Covered" list says "every phase-turned quadratic". That holds only when the phase is anchored to the window (φ(x − t)). When the phase is anchored to the ruler, cos(2πx/u)·cos(2πy/u) carries cos(2π(x + y)/u), a sum of positions. Witness (`brk_phase_speed.py`): Q_abs(u) = Σ_t (Σ_{x∈A∩I_t} cos(2πx/u))² separates the homometric pair at 28 of 30 window lengths (u = 12: 34.4115 vs 33.2058). The window-anchored version separates it at 0 of 30. **Repair:** restrict the theorem to kernels of x − t. A second-order statistic anchored to the ruler's own origin (its outer wall) is positional and escapes. This matters for the rebuild: the outer wall can make a second-order quantity positional.

**Theorem D (stands; recognised-grade).** The proof checks. It needs only that a window holds an r-subset iff it holds its smallest and largest marks. 320 of 320 exact matches on Singer cuts, records and a non-Sidon set, for r = 2…6 and random u including u > N. It holds for every finite set. My search found no printed statement, but this is the standard double count behind the recorded "raw higher moments" wall, so I grade it recognised-grade folklore and claim no novelty.

---

## 3. The owner's question: push and pull from both walls, back-reaction, two books

*Does the build account for push and pull from both sides, and for feedback (back-reaction)?* Mostly it does not. The builder measures the edge windows only as one pooled EDGE number, uses no signed flow, and has no back-reaction term. Here is what that hides, and what survives.

### 3.1 Theorem C hides the direction exactly (derived; checked)

Define, per window, WL(t) = pairs (x inside, y outside on the left, |x − y| < s), which is the pull in across the left wall, and WR(t) = the same on the right, which is the push out across the right wall. Let F = WR − WL.

**Prediction written before the run:** Σ_t F(t) = 0 for every finite set and every u and s.

**Proof:** take a pair x < y with d = y − x < s. Exactly min(d, u) windows hold y without x (x beyond the left wall), and exactly min(d, u) windows hold x without y (y beyond the right wall). All of these windows lie in the range t ∈ [−(u−1), N−1].

**Run (`brk_dual_flow.py`, `dual_flow_*.log`):** Σ F = 0 on the homometric pair at every u = 2…31, and on 200 random sets with random u and s. Σ WL and Σ WR are each blind (0 of 30).

**Reading:** on the even average, push equals pull exactly. This is a conservation law, and it is precisely why the symmetric even average is a function of the differences. The direction is erased because every close pair is crossed once each way.

### 3.2 The signed flow escapes once it meets the content (measured, exact)

On the homometric pair, separations out of 30 window lengths:

| Statistic | Order in the marks | Reach u/2 | Reach u |
|---|---|---|---|
| Σ_t a_t·F_t (signed flow × content) | 3 | 26 | 26 |
| Σ_t F_t² | 4 | 20 | 25 |
| Σ_t WL·WR (push × pull) | 4 | 19 | 18 |

Σ a_t F_t flips sign under reflection at every u where it is nonzero (25/25 and 26/26).

**Consequence (derived):** a mirror-odd quantity cannot bound k by itself, because a ruler and its mirror have the same k and opposite readings. The signed flow must enter a bound through an even combination: its square, |·|, Σ F², push × pull, or the books below.

### 3.3 The two books on the directed wall operator (derived and measured)

Let D be the directed short-lag kernel (D[x,y] = 1 when 0 < y − x < s). The wall block is K_t = W D (1 − Π) + (1 − Π) D W, where W is the state on the inside marks. Define E_minus = ‖[K,Kᵀ]‖²/8 and E_plus = ‖K² − Kᵀ²‖²/8.

**Budget (derived):** write K = H + A (symmetric + antisymmetric). Then [K,Kᵀ] = −2[H,A] and K² − Kᵀ² = 2(HA + AH), so E_minus + E_plus = ‖HA‖² + ‖AH‖². This is atlas B184's fixed budget. Checked on every window: largest error 4×10⁻¹⁶.

**New fact (derived):** at reach s ≤ u/2 the plus book is empty, E_plus ≡ 0. A directed two-step path in → out → in would need an outside mark strictly between two inside marks, which is impossible for an interval. A path out → in → out would need z − x ≥ u + 1 while z − x < 2s ≤ u. So K² = 0, and all of the budget sits in E_minus. Measured: Σ E_plus = 0 at every u with reach u/2.

**At reach s = u both books live:** Σ E_minus separates the pair at 26 of 30 window lengths and Σ E_plus at 19 of 30 (24 of 30 with feedback). So the plus book needs a reach that crosses the whole bubble. It counts through-flow: one mark beyond each wall, joined through the inside.

### 3.4 Back-reaction (feedback loop), as built here

The state on the marks starts uniform. At each slide step: w ← restrict to the new window(w + β·H w), with β = 1/2. Marks entering get weight 1/√a, and the state is renormalised. The weight a mark carries depends on everything that was inside before it. Feedback wall readings: FL, FR = ‖left / right outside part of H w‖².

- **Homometric pair:** FR − FL and FL + FR each separate it at 26 of 30.
- **As a variance witness on rulers** (`brk_dual_rulers.py`, `brk_rho_grid.py`): ρ² = 0.00–0.52. Matched random k-subsets give mean 0.23 and maximum 0.70.

**Failed this way:** the feedback wall weight is not a better witness than the builder's, and it reads nothing Sidon-specific. The plus share Σ E_plus / (Σ E_plus + Σ E_minus) is 0.10–0.22 on rulers and 0.12–0.22 on random sets, so it is a density reading. Orientation |corr(a_t, F_t)| is 0.00–0.27 on rulers and 0.03–0.35 on random sets.

### 3.5 Record events read through push and pull (measured)

At u = √(kN), across the clusters at 605–608, 1311–1313 and 2043–2046:
- orientation |corr(a, F)| ≤ 0.032 at every event;
- the signed covariance Σ(a − ā)F sits on the edge windows (edge share 0.9–3.1 of the total, so the interior part is small and of opposite sign);
- the two ends contribute with opposite signs: left edge windows give (a < ā)·(F > 0), right edge windows give (a < ā)·(F < 0).

So the net boundary flow is the **asymmetry between the two ends**.

The nesting test explains the builder's "slack moves from LAG to EDGE". Ruler k is k consecutive marks of ruler k + 1 in 6 of the 9 testable cases (605, 606, 607, 1312, 1313, 2045; not 1311, 2043, 2044). A record event is one mark added at one end, with an end gap small enough that k² grows faster than N. The boundary does push back: in literal terms, a record is a short end gap. That is a selection fact about where the window was cut, not a new law of the interior.

**The honest dual reading (derived):** for a shortest window holding k marks of a cyclic set, local optimality forces at each end gap just outside ≥ gap just inside at the other end. That is an exact push/pull inequality at the outer wall and the true source of the measured end crowding (§5).

---

## 4. Conjecture 1 and the "equivalences"

**Derived (Conjecture 1 ⇒ Erdős 30).** V_int about the global mean is at least (N − u + 1)·F_int·(interior mean). Dropping EDGE and LAG (both ≥ 0) gives E ≤ k√N(1 − F_int) + O(k). So 1 − F_int ≤ C N^(ε−1/2) gives E = O(kN^ε), hence k ≤ √N + O(N^ε).

**Not derived (Erdős 30 ⇒ Conjecture 1).** From the identity, INTERIOR = BOUND − E − EDGE − LAG. A near-extremal Sidon set with LAG(√N) ≈ αN, meaning it misses many lags below √N, would have F_int ≈ 1 − α. That contradicts Conjecture 1 and does not contradict Erdős 30. The converse needs a separate **short-lag lemma**: near-extremal Sidon sets have LAG(√N) + EDGE(√N) = O(N^(1/2+ε)). EDGE(√N) = O(√N) holds for any set with bounded window counts. LAG is the open part. Nothing in the Erdős–Turán identity forces it: the Cauchy–Schwarz step only gives 2Δ ≤ ku + u³/N, which is about N at u = √N.

Measured: the LAG share at √N is ≤ 3.6% on every optimal, record, Singer and Bose ruler, so the lemma is supported by data and untested as a proof. Singer cuts use every lag below their cut gap (derived: lag d < g cannot be replaced by v − d > N − 1).

**Repair:** the honest equivalent at u = √N is "INTERIOR + LAG ≥ N − O(N^(1/2+ε))": the sub-Poisson deficit must be paid by unused short lags. Conjecture 1 is that statement plus the short-lag lemma. The "equivalent" in §0.7 and §7 should read "implies".

**§2b at u = N^(1−δ):** "EDGE + LAG ≥ u − O(N^(1/2+δ))" is sufficient. It is not necessary, because INTERIOR was dropped.

---

## 5. Conjecture 2 and the outer-wall floor

**Scope (derived):** at u ≈ √N, the term θ₀u − O(√N) is vacuous. The populations confirm that the floor really goes to about 0 there: 0.001–0.07 on non-optimal rulers with k = 6–9 (`conj2_small.log`). The conjecture has content only at u ≫ √N.

**At the Erdős–Turán scale** (`brk_population.py`, `brk_conj2_small.py`; every Golomb ruler of k = 6–11 marks up to length G(k) + 3 for k = 10 and 11 and up to G(k) + 8 or + 10 for k = 6–9, which is 2,308, 12,532, 5,198, 2,860, 36 and 50 rulers):

| k | floor at N^(3/4), optimum | floor at N^(3/4), all rulers | floor at √(kN), all rulers |
|---|---|---|---|
| 6 | 0.259 | 0.370 | 0.445 |
| 7 | 0.288 | 0.342 | 0.406 |
| 8 | 0.360 | 0.262 | 0.329 |
| 9 | 0.298 | 0.233 | 0.238 |
| 10 | 0.308 | 0.287 | 0.279 |
| 11 | 0.360 | 0.385 | 0.389 |

Near-optimal rulers sometimes sit below the optimum (k = 8, 9), so the optimum is not the floor. No ruler goes below 0.23.

**Singer family** (`brk_singer_family.py`; 400 random dilates × (largest-gap cut + 3 random cuts)):

| q | floor at N^(3/4) | floor at √(kN) | floor at ¼N^(3/4) |
|---|---|---|---|
| 31 | 0.313 | 0.307 | 0.149 |
| 61 | 0.342 | 0.350 | 0.082 |
| 101 | 0.351 | 0.356 | 0.126 |

The floor does not fall with q at the Erdős–Turán scale.

**Repair:** state Conjecture 2 on u ∈ [N^(3/4−η), N^(3/4+η)] and only for sets with c ≥ c₀ (sets below the target constant are irrelevant to it). Kill attempt failed. Conjecture 2 survives as stated in that range, and its measured floor is about 0.23–0.36, above the 0.107 it needs to beat 0.9428.

**Mechanism, so that a breaker can aim at it (derived sketch):** emptying EDGE needs about ā marks packed at each end. Packing them in clusters kills short-lag use, so LAG grows to about N, while a uniform spread pays EDGE ≈ 2u/3. EDGE and LAG trade off through the same packing, which is why their sum has a floor. This is the proof target.

---

## 6. End crowding and Carter–O'Bryant–Tao (failed this way)

I checked Carter–O'Bryant–Tao (arXiv 2610.36207) section 7.2 in one fetch. They say the shape of their Figure 2 "suggests that extremely high-quality Sidon sets ought to be significantly denser near their ends than in the middle", present this as a suggestion, note that the best known constructions do not have this property, and pose Question 7.2.

**Selection null on END MASS / uniform** (`singer_family.log`, medians; flat = 1):

| Window chosen as | q = 31 | q = 61 | q = 101 |
|---|---|---|---|
| random cut | 0.96 | 0.98 | 0.96 |
| largest-gap cut | 1.09 | 1.01 | 0.99 |
| random 0.8k-mark window | 0.97 | 0.95 | 0.99 |
| **shortest 0.8k-mark window** | **0.82** | **0.78** | **0.78** |

The record rulers (0.42–0.96) are shortest windows of modular sets. Their tip crowding is what the selection produces. The builder's Singer cuts (0.62–0.87) lie inside the largest-gap 5–95% band (0.56–1.50), so they are not evidence of crowding.

**Small k (`brk_population`):** all short Golomb rulers of a given k have median END MASS 0.42–0.80 (random subsets with the same ends have mean 1.00), and the optimum sits inside that population.

**Macroscopic profile** (`macro_profile.log`; share of interior marks in the outer 10% of the length, flat = 0.200):

| Set | Share |
|---|---|
| optima 6–28 | 0.275 |
| all rulers to G + extra, k = 9–11 | 0.300–0.316 |
| records 29–300 | 0.221 |
| records 301–3,999 | 0.202 |

So "end-dense" is a property of short rulers at small k in general, and it disappears on the large constructions, exactly as Carter–O'Bryant–Tao say.

**Verdict:** "the outer wall is where optimal rulers win" failed this way. The END MASS eye measures selection, not optimality. What survives is Theorem B (the 1941 ledger with END MASS and HOLES; proof checked) and the question itself.

---

## 7. Other items

- **Witness grid** (`brk_rho_grid.py`, records 606, 1,312 and 2,046; u ∈ {√N, ¼N^(3/4), N^(3/4), √(kN)}; s ∈ {u/4, u/2, u}). WA climbs to 0.64 at s = u, and WB and WBo to 0.52. The cause: with s ≥ u every inside pair is within reach, so WA = Σ_{x inside} n_total(x) − a_t(a_t − 1) exactly, which is a function of a_t plus a first-order density sum. This is the same circularity as WI and WN. WC peaks at 0.43 at the mean-spacing scale.
- **Speed limit** (`phase_speed.log`): 544 steps in all; 12 reach ratio > 0.999, all with E_B = 0. Of those, 5 are the case θ = π/4 with spread exactly 2 (H a matching: a pair {x,y} loses x). Steps with E_B > 0: maximum ratio 0.612, median 0.306, and the weight term carries a median 40% of the bound. B209's tightness (velocity along the projected gradient) is therefore not exhibited. Exact arithmetic is not needed for the degenerate cases: E_B = 0, θ = π/4 and Δτ = 1 = ½·2 hold exactly.
- **Data provenance:** the 28-mark optimum and the 21-mark ruler pass Sidon and A003022 length checks in my code too. My enumeration reproduces the known counts of optimal rulers: 2, 4, 5, 1, 1, 1, 2 for 5–11 marks, up to reflection.
- **Prior art:** checked as listed above, plus Eberhard–Manners "The apparent structure of dense Sidon sets" (arXiv 2107.05744): it is about algebraic origin and says nothing on short intervals. I did not re-fetch arXiv 2110.13447; the builder's reading of it stands unchecked by me.

---

## WHAT I WOULD BUILD FROM WHAT SURVIVES (round 2 plan; the dual flow is the centre)

**Survivors:**
- Theorem A as an exact ledger;
- Theorems C and D, with C restricted to window-anchored kernels;
- the push = pull conservation (Σ F = 0);
- the signed flow × content as the first escape (order 3, mirror-odd);
- the two books with the s ≤ u/2 emptiness theorem;
- Conjecture 1 ⇒ Erdős 30, plus the short-lag lemma;
- Conjecture 2 at the Erdős–Turán scale (floor 0.23–0.36);
- the shortest-window push/pull inequality at the ends.

1. **Two-wall ledger (exact).** Split EDGE = EDGE_left + EDGE_right and write the mirror-even part (sum) and mirror-odd part (difference). Derive the exact triple formula for Σ_t a_t·WR(t) and Σ_t a_t·WL(t) in the style of Theorem D: ordered triples (two inside, one beyond a wall within reach) weighted by gaps and rank gaps. Calibrate on the homometric pair (26 of 30) and the mirror flip.
2. **Even dual quantities that can enter a bound.** These are Σ F², push × pull Σ WL·WR, and the two books at reach s = u. For each, derive its expansion in pairs, triples and quadruples, and then the one inequality a bound needs: a lower bound on V (or on EDGE + LAG) in terms of it, from the Sidon property. Kill condition written first: if every such inequality reduces to Cauchy–Schwarz on a_t, record it as failed this way and go to step 3.
3. **Back-reaction done exactly.** Replace the renormalised feedback with the linear recursion w_{t+1} = P_{t+1}(I + βH)w_t. Its sum over t expands exactly into weighted walks inside the moving window, so the order in the marks grows with the depth of the walk. Set the depth to about log k. This is the "third-order joint data at logarithmic order" that wall 14 asks for, built from Jeromie's feedback idea. Measure it against random sets with matched k and N first (the null that killed §3.4).
4. **Boundary back-reaction law.** For shortest windows (how records are made), prove and measure the exact end inequalities (outside gap ≥ inside gap at the opposite end). Read every record event as a push/pull event at the two ends, against the shortest-window null, never against a flat profile.
5. **Conjecture 2, repaired range.** Use u ∈ [N^(3/4−η), N^(3/4+η)] and c ≥ c₀. Prove the EDGE–LAG trade-off sketched in §5: packing ā marks at an end costs short lags. Open Math run suggestion: every Golomb ruler of k = 12–14 marks to length G(k) + 3, plus every Singer and Bose dilate and cut to q = 500. Post the floor per k and q. The eye watches whether the floor falls.
6. **Short-lag lemma for Conjecture 1.** State and attack it: near-extremal Sidon sets use all but O(N^(ε)·√N)-weight of the lags below √N. Check prior art first, then build the null by searching for near-extremal sets that skip small lags.
7. **Standing nulls for every eye:** random k-subsets with matched k and N, shortest-window selection, the mirror image, and the homometric pair. An eye reported without its null is not reported.
