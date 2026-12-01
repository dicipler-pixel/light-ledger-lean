# Erdős Problem 30, TRUE side, round 2 — the break

**Jeromie Beasley** · breaker's record, round 2 · 1 December 2026

**Target.** `BUILD_TRUE_R2.md`, which tests Jeromie Beasley's push and pull across the bubble wall, with back-reaction.

**Method.** Straw man it, kill it, rebuild it. For each claim I attacked its strongest form, and wrote down what would break it before running anything. "Failed this way" means the claim failed in the stated setup, not that the idea is dead.

**Who did what.** Claude built round 1, then broke round 2 (this record). Nothing in `/home/claude/bb/true_r2/` was edited.

**Grades:**
- **derived**: proved here, step by step;
- **measured**: computed, not proved for all sizes;
- **recognised**: already known;
- **conjecture**.

**Files.** All scripts are in `/home/claude/bb/true_r2_break/` and each carries a `# SCRIPT:` line. Console outputs are in `*.log`, raw outputs in `*_out.json`.
- For the exact checks I used my own code (`wall_lib.py` from round 1, a different Singer construction, brute-force window sums), not the builder's library.
- I reused the builder's library in two places only: the feedback recursion (checked first against my own slow implementation: maximum difference 0) and the books.

---

## 0. Verdicts

| # | Builder's claim | Verdict | Evidence (short) |
|---|---|---|---|
| 1 | Signed-flow triple formula | **stands** | Re-derived; 168 of 168 brute-force matches with my code, at s < u, s = u, s = u+1, s > 2u. Σ_t F = 0 in every case; the mirror flips T3 in 111 of 111. |
| 2 | Record event law E_{k+1} − E_k = 2k + 1 − g_new | **stands (an identity)**; the reading "the boundary pushes back with a short end gap" **failed this way** | 40 of 40 nested pairs (my nesting test allows reflection and both ends; the builder found 38). A shuffled-gap null gives the same short gaps on rising steps. Short gaps at events are the definition of an event. |
| 3 | Shortest-window end law | **stands; recognised** (scan-statistic minimality) | Re-derived; 2,190 inequalities on my own Singer sets (q = 13, 31, 47), 0 violations. |
| 4 | Sidon end lemma | **stands**; the leading constant **overstates the finite-size floor** | 411 readings, 0 violations, minimum wall/bound 2.02. The leading formula k⁴u²/(6T³) is 41% above the exact bound at 2,046 marks. |
| 4b | Both ends Sidon *together* | **derived: raises the floor by a factor 1.28–1.72, still of order √N** | The joint maximum h₂(n) loses 1–4 marks against 2h(n) for n ≤ 26 (exact). Per end the cap drops from √n + n^(1/4) to about √n; the leading order is unchanged. |
| 5 | The −1/3 memory arrow | **stands as the continuum limit, at every depth, when s ≥ u** (derived again here) | Random and jittered sets reach −0.337 to −0.344 at ā ≈ 24–29. |
| 5b | "Only the deviation from −1/3 could see Sidon" | **sharpened** | Most of the deviation is an exact *pair* term (the same mark sits in a past window and beyond the left wall), so it is blind. Removing it brings every family to −0.32 … −0.36. On 2,400 small rulers the deviation is not explained by end features (R² 0.02–0.05), does not track ruler length (corr −0.05), and matches random sets. |
| 6 | Packed-end counterexample to Conjecture 2 | **searched: none found in the meaningful range; the kill line fired only where the conjecture is vacuous** | Exhaustive: every Golomb ruler with 6–12 marks and c ≥ 0.5 (332,205 mirror classes). θ < 0.10 only at k ≤ 7 with u = N^(3/4)/2 ≤ 7. Floors at u = N^(3/4): 0.23–0.29. |
| 6b | Conjecture 2 as stated | **cannot be tested by finite data (derived)** | O(√N)/u = N^(−1/4) ≈ 0.3 at the sizes where c ≥ 0.5 sets are known, about the size of the floor. Repair: an explicit constant. |
| 7 | "No even dual quantity is a Sidon-specific lever" | **numbers refuted, verdict stands with a theorem** | At u = 2N^(3/4) and reach 2u, combinations reach ρ² = 0.92–0.99 and single quantities 0.7–0.9. Derived: ρ²(a, W) ≤ η²(W given a_t) for every W, so every good witness is ≥ 92% a function of a_t (circular). Random sets read the same or higher. |
| 8 | Short-lag lemma holds on the constructions | **stands; extended** | LAG(⌈√N⌉) = 0 on Bose cuts q = 31, 61, 101 and on Ruzsa cuts (3 dilates each). Ruzsa's unused class p − 1 sits just above ⌈√N⌉, so it is borderline. |

---

## 1. Independent re-derivations (`brk2_exact.py`, `brk2_exact.log`)

### 1.1 Signed-flow triple formula (derived again; stands)

**Setup.** Fix marks z, x, y with x < y and y − x < s. The window t holds z and x and has y beyond the right wall exactly when:
- t ≤ min(x, z),
- t + u − 1 ≥ max(x, z),
- t + u − 1 < y.

**Count.** The number of such t is min(x, z, y − u) − max(x, z) + u. Since min(x, z) − max(x, z) = −|x − z|, this equals min(u − |x − z|, y − max(x, z)) when positive. The left side mirrors this, with t ≥ y + 1 replacing the last condition.

**The window range does not matter.** A window outside t ∈ [−(u−1), N−1] holds no marks and contributes a_t = 0. So the builder's item 7 holds trivially, even at s > u.

**Why the check proves it.** I summed over a window range three reaches wider than needed, used brute force per window, and included s > 2u. An off-by-one in either min would show up.
- Result: 168 of 168 match.
- Σ_t F = 0 in all 168.
- T3 ≠ 0 in 111 cases, and the mirror flips its sign in 111 of 111.

### 1.2 Record event law (identity; stands)

**Proof.** (k+1)² − k² = 2k + 1, and the length grows by the new end gap g. ∎

**Check.** My own nesting test (ruler k equals k consecutive marks of ruler k + 1 at either end, directly or reflected) finds 40 nested pairs among 107 consecutive pairs; the law holds in 40 of 40. The builder's 38 used a narrower test. The extra two do not change anything.

### 1.3 Shortest-window end law (recognised; stands)

**Proof.** Shifting a shortest k′-mark window by j cannot shorten it. Cancelling the shared middle gives both inequalities. This is the minimality condition of the scan statistic.

**Check.** 2,190 inequalities on 15 random dilates each of Singer q = 13, 31, 47 (built by my code), k′ = n/2, 0.8n, n − 2: 0 violations.

### 1.4 Sidon end lemma (stands; constant overstated)

**Check.** Proof checked. 411 readings (all optima, records up to 400 marks, 20 Singer dilates; u = N^(3/4)/2, N^(3/4), 2N^(3/4)): 0 violations, smallest wall-to-bound ratio 2.02. This agrees with the builder.

**Leading constant (measured).** At 2,046 marks and u = N^(3/4):
- exact bound per wall: 233;
- builder's leading formula k⁴u²/(6T³): 327.

**Reason.** The Lindström cap √n + n^(1/4) + 1 is far above √n at the relevant n ≤ ā² ≈ 2,000, so the leading order is approached slowly. Quote the exact sum, not the leading formula, at reachable sizes.

### 1.5 Short-lag lemma on constructions (extended)

**Result.** LAG(⌈√N⌉) = 0 on:
- Bose cuts, q = 31, 61, 101;
- Ruzsa cuts mod p(p − 1), three dilates each.

**Ruzsa caveat.** Ruzsa sets never use the residue classes of multiples of p and of p − 1. With ⌈√N⌉ = 28–30 at p = 31, lag p − 1 = 30 sits at or just above the window, so a slightly larger u would show a small unused weight. Worth one line in the lemma's statement.

---

## 2. The memory arrow (`brk2_arrow.py`, `brk2_arrow_split.py`)

### 2.1 −1/3, derived properly (stands as a continuum limit)

**Setup.** Reach s = u, uniform density, interior windows, steady state.

1. **Depth 1.** w¹(x) = β Σ over the windows x has sat in of n_{t′}(x). With s = u every inside mark is within reach of x, so n_{t′}(x) ≈ ā. Hence w¹(x) ≈ βā·τ, where τ = u − 1 − p is the residence time and p is the position of x from the left wall.
2. **Deeper levels.** (H w^(ℓ−1))(x) = Σ_{inside y ≠ x} w^(ℓ−1)(y). In steady state this is the same total S^(ℓ−1) for every inside mark, up to the self term, which is O(1/ā). So w^(ℓ)(x) ∝ τ at every depth ℓ ≥ 1.
   - This step needs s ≥ u. With s < u the inner sum depends on the position of x, and the value changes.
3. **Readouts.** The marks beyond the right wall within reach of x fill a length p. Those beyond the left wall fill u − p.
4. **Integrals.** R ∝ ∫(u − p)p dp = u³/6 and L ∝ ∫(u − p)² dp = u³/3, so O = (1/6 − 1/3)/(1/6 + 1/3) = −1/3 at every depth ℓ ≥ 1. ∎

**Measured (featureless sets, not Sidon).**

| Set type | ā = 2 | ā ≈ 24–29 |
|---|---|---|
| random | −0.460 | −0.339 / −0.344 |
| jittered lattice | −0.302 | −0.337 |
| exact lattice | −0.477 | −0.348 / −0.350 |

So −1/3 is the limit. At small ā the sign of the deviation depends on local spacing structure: jittered sets sit above −1/3, random and lattice sets below.

### 2.2 The deviation is mostly a pair term (derived; measured)

**Prediction written before the run.** In the pull readout, the mark z beyond the left wall can be the same mark y that sat in a past window and built w¹(x). That term involves only the pair (x, z), so it is a function of the difference multiset. In the push readout it cannot happen: a mark beyond the right wall was never in a past window.

**Poisson size of that term.** It inflates the pull by a factor 1 + 1/(2ā). That gives the prediction O_P = (1/6 − (1/3)(1 + 1/(2ā)))/(1/6 + (1/3)(1 + 1/(2ā))).

**Measured on random sets.**

| ā | measured | O_P |
|---|---|---|
| 4.95 | −0.381 | −0.375 |
| 9.81 | −0.354 | −0.355 |
| 24.3 | −0.339 | −0.342 |

**Exact split** (`brk2_arrow_split.py`). My slow code first reproduces the builder's depth-1 sums exactly (maximum difference 0). It then removes the y = z pair term from the pull.

| Family | O₁ median | O₁ with the pair term removed | Pair share of the pull |
|---|---|---|---|
| all 8-mark rulers (sample 150) | −0.483 | −0.342 | 0.29 |
| all 9-mark rulers (150) | −0.480 | −0.351 | 0.26 |
| all 10-mark rulers to G + 5 (36) | −0.431 | −0.317 | 0.24 |
| matched random, 9 marks | −0.472 | −0.362 | 0.22 |
| records 29–140 (11) | −0.352 | −0.327 | 0.06 |
| matched random to those records | −0.371 | −0.351 | 0.05 |
| Singer q = 31 dilates (12) | −0.393 | −0.351 | 0.09 |

**Reading.** The −0.43 … −0.48 the builder reports on small populations is mostly the blind pair term. The genuinely three-point orientation sits at −1/3 ± 0.03 on every family.

One small residue is worth a second look:
- records read −0.327 against −0.351 for their matched random sets, in only 11 sets;
- I did not pursue it. Untested beyond this.

### 2.3 Is the deviation a function of k, N and the ends? (measured)

**Setup.** 1,200 rulers each with 8 and 9 marks (every ruler to G(k) + 8), u = √(kN).

**Results:**
- O₁ spreads from −0.84 to −0.26;
- a linear fit on N, ā, the sum and asymmetry of the end gaps, and the end mass explains R² = 0.045 and 0.024;
- correlation with ruler length is −0.054 and −0.061;
- matched random sets have the same median (−0.483 against −0.486).

**Verdict.** The deviation is not end read-back. It is also not Sidon-specific: random sets show it identically, and it does not see quality. The arrow is real, universal, and blind at leading order. Its Sidon content, if any, lies in the triple-only remainder above (records −0.327 against random −0.351, 11 sets).

---

## 3. Conjecture 2: the packed-end counterexample search

**Kill line (written first).** A Sidon set with c ≥ 0.5 and θ = (EDGE + LAG)/u < 0.10 at some u ∈ {N^(3/4)/2, N^(3/4), √(kN), 2N^(3/4)} breaks the repaired conjecture at that size. If the best found stays ≥ 0.19, the attack fails this way.

### 3.1 Local search (failed this way)

Simulated annealing from the optimum and from hand-built packed seeds (`brk2_packed.py`, `brk2_packed.log`). Moves of 1–3 marks were re-placed only at positions that keep the Sidon property (all feasible positions enumerated).

At c ≥ 0.5 the rulers are rigid:
- removing one mark from the 12-mark optimum leaves exactly 1 feasible position (its own);
- multi-mark refills never completed;
- random fill around packed end blocks never reached k marks.

The search returned the optimum every time. This is a statement about the search tool, not about the conjecture, so I replaced it with exhaustive enumeration.

### 3.2 Exhaustive enumeration (`brk2_golomb_enum.c`, `brk2_golomb_enum.log`)

**Method.** A C depth-first search over **every** Golomb ruler with k marks and c ≥ 0.5 (length ≤ L_max), one per mirror pair, θ computed at the four window lengths.

| k | L_max | rulers | floor at N^(3/4)/2 | floor at N^(3/4) | floor at √(kN) | floor at 2N^(3/4) |
|---|---|---|---|---|---|---|
| 6 | 22 | 250 | **0.021** (u = 5) | 0.259 | 0.255 | 0.403 |
| 7 | 32 | 1,513 | **0.065** (u = 6) | 0.288 | 0.298 | 0.441 |
| 8 | 43 | 4,754 | 0.107 | 0.262 | 0.329 | 0.433 |
| 9 | 57 | 25,570 | 0.157 | 0.233 | 0.238 | 0.423 |
| 10 | 71 | 43,319 | 0.215 | 0.245 | 0.255 | 0.366 |
| 11 | 88 | 108,916 | 0.172 | 0.229 | 0.303 | 0.460 |
| 12 | 106 | 147,883 | 0.128 | 0.249 | 0.269 | 0.349 |

**Smallest found:** 0 2 19 24 30 31 40 44 79 87 102 105 (12 marks, c = 0.531, θ = 0.128 at u = 17), and at 11 marks 0 1 19 27 33 58 62 67 69 79 82 (θ = 0.172 at u = 14). Both have a packed end pair followed by a hole longer than u: the builder's mechanism, visible at the smallest window.

**Reading.**
- The kill line fires only at 6 and 7 marks, with u = 5 and 6, where θ₀u is swamped by the O(√N) term (√N ≈ 5).
- At N^(3/4) and above, no ruler of any size goes below 0.229.
- The floor at N^(3/4)/2 does not fall steadily: 0.21 → 0.17 → 0.13 for 10–12 marks, which I record as an eye reading, not a trend.
- **Conjecture 2 survives the search in its stated range.**

### 3.3 Conjecture 2 cannot be tested by finite data as stated (derived)

**The constant problem.** "EDGE + LAG ≥ θ₀u − O(√N)" with an unnamed constant in O(√N) is consistent with any finite table. At u = N^(3/4) the error term relative to u is C·N^(−1/4). Sets with c ≥ 0.5 are known only up to about 600 marks (N ≤ 3.5 × 10⁵, N^(−1/4) ≥ 0.04); at 6–12 marks it is 0.3–0.45. So the measured floors 0.23–0.29 cannot separate "θ₀ > 0.11" from "θ₀ = 0".

**The empty-class problem.** Whether Sidon sets with c ≥ c₀ exist at all for large N is open. If Erdős 30 is true they do not, and the conjecture is then vacuous at large N.

**Repair.**
- State it with an explicit constant, for example EDGE + LAG ≥ θ₀u − 2·(end-lemma scale k⁴u²/T³) for all u in the range.
- Or state it as a lower limit along any sequence of Sidon sets with c ≥ c₀.
- Either form can be attacked by data; the current one cannot.

---

## 4. The variance witness at other window lengths, reaches, and in combination (`brk2_witness.py`)

**Setup.**
- Sets: optimal 20 and 28, records 89, 179, 361, Singer q = 61, and one matched random set for each.
- Window lengths: √N, N^(3/4)/2, N^(3/4), √(kN), 2N^(3/4).
- Reaches: u/4, u/2, u, 2u.
- Quantities per window: push + pull, push × pull, F², E_minus, E_plus, my round-1 rank-one weight E_B (WB), its outside part, the phase-turned WC, and depth-1 feedback (at s = u).

**Combined R²** (a_t regressed on all quantities at once; the fitted combination W* has ρ²(a, W*) = R²), medians over the 6 real sets:

| u | reach u/2 | reach u | reach 2u |
|---|---|---|---|
| √N | 0.59 | 0.56 | 0.69 |
| N^(3/4) | 0.82 | 0.78 | 0.90 |
| √(kN) | 0.85 | 0.78 | 0.91 |
| 2N^(3/4) | 0.96 | 0.91 | 0.98 |

**Single quantities.** At u = 2N^(3/4), reach 2u (medians):
- real sets: E_minus 0.71, push + pull 0.68, my E_B 0.68;
- random sets: 0.73, 0.84, 0.81.

Best single readings:
- E_B 0.90 on the 20-mark optimum;
- E_minus 0.87 on record 89.

**So the builder's numbers (ρ² ≤ 0.54 at one window length and one reach) do not hold at larger windows and reaches.**

**But the verdict stands, now as a theorem (derived).** For any per-window quantity W, Cov(a, W) = Cov(a, E[W | a]), by the law of total covariance. Cauchy–Schwarz then gives

 ρ²(a, W) ≤ Var(E[W | a]) / Var(W) = η²(W | a),

the share of W's own variance that is a function of a_t.
- A witness that certifies a fraction ρ² of the variance is therefore at least that much a function of the window count.
- Measured: the combination’s η² is 0.40–0.998 (medians per cell 0.53–0.99), and ≥ ρ² in every one of the 240 readings (0 exceptions, as the theorem requires).

**Consequences.**
- "A combination with ρ² near 1 that is not a function of a_t" (the builder's item 3) is impossible by this inequality.
- High-ρ² witnesses only re-express V through functions of a_t: push + pull at s ≥ u contains −a_t(a_t − 1) exactly, and E_minus and E_B grow with a_t².
- Their value would come only if the Sidon property controlled their moments more easily than V's. That is a statement about window moments (Theorem D), not about walls.
- Random sets read the same or higher everywhere: no Sidon lever.

---

## 5. Both ends Sidon together (`brk2_joint_end.py`, `brk2_joint_floor.py`)

**Joint lemma (derived).** Let the ruler have length L > 3n. Take the marks in [0, n − 1] and the mirrored marks in [L − n + 1, L].
- Both blocks contain an end mark.
- Each block must be Sidon, and the two must have disjoint positive difference sets. A shared difference d is used twice. Cross differences sit above L − 2n and collide only through a shared internal difference.
- So C(n − 1) + C′(n − 1) ≤ h₂(n), the largest |B₁| + |B₂| over two such blocks.
- A counting bound applies for all n: b₁(b₁ − 1)/2 + b₂(b₂ − 1)/2 ≤ n − 1.

**Exact h₂ for n ≤ 26 against 2h(n)** (each line below is the n-range where h₂ takes that value):

| n | h₂(n) | 2h(n) |
|---|---|---|
| 7 | 5 | 8 |
| 8–11 | 6–7 | 8 |
| 12–13 | 7 | 10 |
| 14–17 | 8 | 10 |
| 18–22 | 9 | 12 |
| 23–25 | 10 | 12 |
| 26 | 10 | 14 |

Against 2h(n), the joint maximum loses 1–4 marks. Per end the cap falls from about √n + n^(1/4) (Lindström) to about √n.

**Floor effect.** Using the minimiser 2(ā − H/2)₊² per j:
- the joint floor is 1.28–1.72 times the single-end floor over 64 readings (median 1.64);
- the largest joint floor/u is 0.123 (10 marks); 0.052 at 3,792 marks; still order √N.

**Reading.** The obvious improvement works and is worth keeping, but it cannot reach the θ₀u of Conjecture 2. The leading order is unchanged because each end is already capped at √n by itself.

---

## 6. Record events read through push and pull (`brk2_event_null.py`)

**The definition already forces short gaps.** On a nested step k → k + 1 with new end gap g, the floor excess rises exactly when g < (⌊√N⌋ + 1)² − N =: room.

**Null.** Shuffle the scaled gaps g/(2k + 1) across all 40 nested steps, and read the rising steps.

| | Rising steps, median g/(2k + 1) |
|---|---|
| null | 0.29 (5–95% band 0.24–0.36) |
| actual | 0.243 (11 rises) |

Shuffling raw g instead gives an even smaller null median (0.08), because gaps grow with k. The actual rising steps use a median 0.46 of their room, consistent with a uniform draw inside it.

**Verdict.** "A record is a short end gap" carries no information beyond the definition of a record.

---

## 7. Prior art (one batch, 1 December)

**Search.** One search for statements that dense Sidon sets have all small differences: no short-lag lemma found (results: Balogh–Füredi–Roy, O'Bryant's survey, Sidon-subsets-of-perfect-difference-sets, prescribed representation functions).

**Recognised, with no novelty claimed:**
- the scan-statistic minimality behind the end law;
- the law of total covariance behind ρ² ≤ η²;
- the residence-time computation behind −1/3, an elementary integral.

**Not checked further:** the builder's Erdős–Sárközy–Sós reading.

---

## WHAT I WOULD BUILD FROM WHAT SURVIVES (round 3)

**Survivors** (exact or derived, independently checked):
- Theorem A (the ledger) and its two-wall split;
- Theorem D (window moments are rank gaps);
- push = pull (Σ F = 0);
- the triple formula for T3;
- the book budget, with E_plus ≡ 0 at reach ≤ u/2;
- the walk expansion of back-reaction and its −1/3 continuum law at every depth (s ≥ u);
- the pair/triple split of the arrow;
- the single-end and joint-end Sidon lemmas;
- the scan end law;
- the record event identity;
- the inequality ρ² ≤ η²;
- LAG(√N) = 0 on Singer, Bose and Ruzsa cuts;
- Conjecture 2 in its range, with no counterexample among the 332,205 c ≥ 0.5 rulers with 6–12 marks.

1. **Stop chasing wall witnesses; build the window-moment ledger.** By ρ² ≤ η², every good wall witness is a function of a_t, so the real object is the distribution of the window count.
   - Theorem D writes each factorial moment Σ_t C(a_t, r) as a pair sum weighted by C(rank gap, r − 2).
   - Build the exact ledger for r = 2, 3, 4 at once, keeping EDGE, LAG and INTERIOR split at each order.
   - Look for one Sidon inequality on the rank-gap weights that is not Jensen against an upper bound. That is the recorded dead end ("raw higher moments give D^(2/3)").
   - Candidate: the rank gap j − i − 1 of a pair at lag d is at most h(d) − 2, and the end lemma bounds it near the walls.
2. **Short-lag lemma at third order.** The builder showed second order cannot do it (best bound 0.37–0.94·N against measured ≤ 0.034·N).
   - Write LAG(√N) against the r = 3 moment ledger and test the deficit on all data (the builder's Run B), with random and shortest-window nulls.
   - Add Ruzsa's borderline class p − 1 to the test set.
3. **Conjecture 2 with an explicit constant.** Restate as in §3.3 and recompute the floors with that constant subtracted.
   - Then push the exhaustive C search to 13 and 14 marks with c ≥ 0.5 as an Open Math suggestion (12 marks took 11 minutes here; 13 marks is perhaps 2–4 hours, 14 marks a day).
   - Eye: the floor per window length, and the structure of the minimisers (packed end pair plus hole).
4. **The three-point arrow.** Make the pair-subtracted orientation (triple-only O₁) a standing eye.
   - Run it on all record rulers with 20 matched random draws each, not one.
   - Follow up the records −0.327 against random −0.351 residue. It is the only Sidon-looking signal in the whole feedback strand, from 11 sets.
5. **Three-block end lemma.** Extend the joint lemma to the left block, the right block and the first interior block at once, and with unequal lengths j ≠ j′.
   - Each added block removes a further n^(1/4)-type allowance.
   - Measure how far the joint floor/u climbs; it is the only proved positional floor on the table.
6. **Standing nulls, extended.** Keep the builder's nulls (matched random, mirror, shortest window, homometric pair) and add three:
   - the gap-shuffle null for any claim about events;
   - the η² ceiling for any witness claim;
   - the pair-subtracted value for any feedback claim.
