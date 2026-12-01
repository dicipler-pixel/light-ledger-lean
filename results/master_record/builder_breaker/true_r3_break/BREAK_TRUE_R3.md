# Erdős Problem 30, TRUE side, round 3: the break

**Jeromie Beasley** · breaker's record, round 3 · 1 December 2026

Target: `/home/claude/bb/true_r3/BUILD_TRUE_R3.md` (window moments of orders 2–4, the pair-subtracted memory arrow, the Bargmann eye, the signed books, Lemma S1, Conjecture 2′, the three-block end lemma). Breaker: Claude, who built round 2; the round-3 builder broke round 2.

**Method: straw man it, kill it, rebuild it.**
- I attacked the strongest form of each claim.
- For each, I wrote down what would break it before running anything.
- I tried the opposite before dismissing anything.
- "Failed this way" means failed in the stated setup, never "dead".

**Grades:**
- **derived**: proved here;
- **measured**: computed;
- **recognised**: known before;
- **conjecture**: stated, not proved.

**Files.** Scripts are in `/home/claude/bb/true_r3_break/`, each with a `# SCRIPT:` line. Console outputs are in `*.log` and raw outputs in `*_out*.json`. The builder's files and the repositories were read only.

---

## 0. Verdicts in one table

| # | Round-3 claim | Verdict | Evidence (short) |
|---|---|---|---|
| 1 | The arrow fingerprint is "a property of the record constructions' interior arrangement, not of the Sidon property", unrelated to quality | **stands with repair: it is a Singer-plus-selection fingerprint that tracks quality** | Rebuilding Rokicki–Dogon's own selection (shortest k-window over all multipliers) gives the records' lengths exactly. Those rulers carry the fingerprint (median z +0.62, 38/45) and it grows with c (corr +0.41). One multiplier's shortest window: +0.18. A random window: −0.08. The same extreme selection on random, non-Sidon cyclic sets: −0.40 (10/27). |
| 2 | The fingerprint lives in the interior arrangement | **stands with repair: it lives at several scales** | Local-order nulls halve it but do not kill it: within-block shuffles of 5 or 10 gaps +0.49 / +0.86 (14/19); block permutations of 5 or 10 +0.75 / +0.76 (13–14/19); keeping the ends +1.25 (17/19). |
| 3 | An order-4 residual R4 > 0 on records: "where push × pull's pair-free content lives" | **refuted with witness: a closure artefact** | With a closure fitted to 200 gap-shuffles, or a jittered-lattice null matched in Fano factor, the residual turns slightly *negative*: records median z −0.53 (8/32 above) and −0.52 (9/32), optima −0.90 and −0.48. |
| 4 | Lemma S1 and its 3/4 ceiling | **stands; ceiling proved tight for its information** | Zmin closed form equals brute force in 1,500/1,500 cases. Distinct-gap sets that use every lag below u at most once *attain* the S1 bound exactly (LAG/N = 0.807 → 0.758 → 3/4). No proof from gaps and short-range distinctness can beat 3/4. |
| 5 | Exhaustive eye: max LAG(√N)/N = 0 for c ≥ 0.8 | **stands as data; over-read** | The bin holds 4–20 rulers per size (mirrors counted), all at or near the optimal length, with u = 5–9. LAG(√N) = 0 also holds for 73–100% of *all* rulers within G(k) + 3 at those sizes, so it is not specific to c ≥ 0.8. |
| 6 | Bargmann eye: no Sidon signal at u = √(kN) | **stands, after widening** | 40 configurations (4 window lengths × 5 width/chirp settings × 2 chirps), each read for phase, coherence and Re share on 3 families: 360 median-z readings. The one candidate (records' phase coherence at u = 2N^(3/4)) fails out of sample against random and gap-shuffle nulls (4/8 and 3/8 above). It survives only against matched-F jittered lattices (0/8 above), likely a pair-level effect. |
| 7 | Signed books E⁻ − E⁺: no Sidon signal | **stands with repair: the verdict depends on the null** | At N^(3/4) and 2N^(3/4) records and optima sit below random and gap-shuffle nulls on 0–3 of 19 sets (median z −0.7 to −1.0). At matched regularity they sit *above* jittered lattices: 19/19 sets at reach 2u (median +1.15). It is a regularity-ordered reading. A Sidon-preserving matched-F null is still needed. |
| 8 | Conjecture 2′ (θ₀u − √N) "held with room" | **stands; the √N allowance is never used, and the data stop at 606 marks** | Max over all c ≥ 0.5 sets of (0.12u − EDGE − LAG)/√N is −0.27 (records), −0.37 (optima), so θ₀ up to 0.193 holds with no allowance at all. The largest record with c ≥ 0.5 has 606 marks (N = 352,354). |
| 9 | Three-block lemma: "a third block cannot bind / is idle" | **refuted with witness (the 'idle' part); the universal-floor part stands** | It binds in 29,890 of 248,022 readings on all 6–11-mark rulers, 3,094 of them with ≥ 3 marks in the interior block. Example: ruler 0 2 7 8 11 21 at j = 4 (ends hold 2 and 1 marks, block [7,11] holds 3). The lemma itself is never violated. |
| 10 | B132 probe-span (atlas) on every round-3 instrument | **new: only the moment ledger carries the targets** | On 400 rulers with k = 8, N = 42: the targets EDGE + LAG, INTERIOR and EDGE are out of the span of the arrow (residual 0.67–0.79), Bargmann (0.59–0.71), signed-flow / oblique (≥ 1.15) and pair probes (0.74–0.77); the books are partial (0.28–0.46); the moments are in span (≤ 0.03, except EDGE 0.40). |
| 11 | B123 oblique window (atlas), once | **derived; measured; failed this way as a lever** | Q_t = P_t + γ P_t (D − Dᵀ)(1 − P_t) is an exact oblique projector, with ⟨1_A, Q_t 1_A⟩ = a_t + γF_t and Σ_t = ku for every γ. Cauchy–Schwarz gains exactly T3²/ΣF². Measured: 0.8–1.1% of the Erdős–Turán slack (median), at most 14%. On optima the gain is smaller than on random sets. |

---

## 1. The arrow fingerprint (the builder's strongest signal)

### 1.1 How the records are actually made (recognised; read before testing)

The Rokicki–Dogon page (cube20.org/golomb, read once) gives their pipeline:
1. Build the Singer ("pp", projective plane) or Bose–Chowla ("ap", affine plane) modular ruler for a prime power g.
2. Multiply it by every unit, excluding 5/6 of the multipliers by symmetry (3/4 for Bose).
3. Sort each multiplied ruler.
4. Scan every contiguous window, keeping the shortest for each mark count.

The record-file metadata confirms this, for example:
- 29 marks from pp 29, multiplier 188;
- 606 from pp 613;
- 1,312 from pp 1,321;
- 1,601 from ap 1,609;
- 2,046 from pp 2,048.

A record is therefore the **globally shortest** window of k consecutive marks over all multipliers of a modular set with g slightly above k (a few marks dropped). The round-3 "selection null" (0.8k marks from *one* random multiplier) is a different selection.

### 1.2 Construction trace (measured; `b3_arrow.py` part B, `b3_arrow_B.log`)

**Calibration.** For prime g = 29…61 and k = g + 1 − j (j = 0, 1, 2, 4, 8), my "RD-best" (shortest k-window over all units) reproduces the record lengths exactly wherever the record came from that prime g:

| Marks | 29 | 38 | 41 | 42 | 44 | 46 | 52 | 53 | 54 | 59 | 60 | 62 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Length | 623 | 1,146 | 1,305 | 1,397 | 1,596 | 1,703 | 2,270 | 2,347 | 2,373 | 2,911 | 3,019 | 3,215 |

**Triple-only arrow O3** against 12 matched random sets each:

| Selection (45 rulers) | Median z | z > 0 |
|---|---|---|
| RD-best (global selection) | **+0.62** | 38 |
| one multiplier's shortest window | +0.18 | 27 |
| random window | −0.08 | 21 |

The top cases are the near-complete windows (j ≤ 2) with high c: +2.05, +1.49, +1.60, +2.23, +2.16, +2.32. Over RD-best rulers, corr(z, c) = **+0.41**.

**Opposite test** (`b3_arrow_selnull.py`). Apply the same extreme selection (shortest k-window over up to 3,000 cyclic sets) to *uniformly random* (g + 1)-subsets of Z_v, which are not Sidon. Median z −0.40, 10/27 above. Those selected windows are far shorter (c ≈ 0.8–1.2, impossible for a Sidon set) and show no fingerprint.

**Verdict.**
- The fingerprint needs both the Singer structure *and* the global shortest-window selection.
- It is absent from one multiplier's windows and from extreme selections on random sets.
- Inside the Singer family it **grows with ruler quality c**.

The builder's reading ("not of the Sidon property; unrelated to quality, corr(z, c) = −0.14") came from the records alone. All records are already the top of the selection, so their spread in c is small and confounded with size. Repair: **a three-point marker of extremality within Sidon (Singer) windows**, measured, not yet a lever.

### 1.3 Local-order nulls (measured; part A, `b3_arrow_A.log`)

19 records with 29–610 marks (every 6th), 12 draws per null:

| Null | Median z | Above 0 |
|---|---|---|
| matched random | +1.08 | 19/19 |
| gap-shuffle | +1.04 | 19/19 |
| shuffle within blocks of 5 gaps | +0.49 | 14/19 |
| shuffle within blocks of 10 gaps | +0.86 | 14/19 |
| permute blocks of 5 (order kept inside) | +0.75 | 13/19 |
| permute blocks of 10 | +0.76 | 14/19 |
| keep 3 end gaps, shuffle the rest | +1.25 | 17/19 |

Killing the order inside blocks of 5 gaps removes half the signal. Killing the order of the blocks removes about a quarter. **The fingerprint is spread over short and long scales.** It is not a purely local gap correlation, and it is not at the ends.

---

## 2. The order-4 residual (refuted with witness; `b3_closure.py`, `b3_closure.log`)

**Kill condition (written first).** The residual R4 used one formula, the binomial closure K4 ≈ 1 − p/(m₁ − 2p), to remove what the Fano factor forces. If a closure *fitted to the data*, or a null with the *same Fano factor*, makes the excess vanish or flip, the "order-4 pair-free content" is an artefact.

**Runs** (u = N^(3/4); 16 optima with 12–28 marks, 32 records with 29–400 marks):
- **Fitted closure.** Regress K3 and K4 on F across 200 gap-shuffles per set, and read the set's residual in units of the shuffles' spread. K4: records median z **−0.53** (8/32 above), optima −0.90 (3/16). K3: −0.41 and −0.78.
- **Matched-F jittered lattices.** Same k and N, jitter tuned so F matches; achieved F z = −0.29 (records) and +0.03 (optima). K4: records **−0.52** (9/32 above), optima −0.48 (5/16).

**Verdict.**
- The positive R4 (the builder's +0.25, 70/100 above) has the wrong sign once the closure is fitted rather than assumed.
- At equal regularity, records carry slightly *fewer* quadruples than expected, not more, and not significantly.
- The claim that push × pull's pair-free content shows up at order 4 has no support from the moment ledger.
- The order-3 verdict ("inherited from order 2") stands and is strengthened: still negative and not significant.

---

## 3. Lemma S1 and the short-lag lemma

**Arithmetic (`b3_shortlag.py`).** The closed-form Zmin equals the brute-force minimum of Σ(G − u)₊ over all sets of k − 1 distinct positive gaps with sum L, in 1,500 of 1,500 cases (k = 4–8, 30 lengths, u = 2–11). Steps 1–2 of the lemma re-derived on paper: the tangent ladder, and empty windows lying inside gaps (edge windows always hold an end mark). **Stands.**

**The 3/4 ceiling is tight (derived and checked).**
- *Construction.* Take m = u/2 gaps u + 1, …, u + m and u/2 − 1 gaps u, u − 1, …, alternating big and small. A window of length u then holds at most 2 marks, all gaps are distinct, and every lag below u is used at most once.
- *Readings.* These sets give LAG(⌈√N⌉)/N equal to the S1 bound itself, to every printed digit: 0.807, 0.780, 0.765, 0.758 at u = 20, 40, 80, 160, tending to 3/4.
- *They are not Sidon,* but only through differences ≥ u.
- *Consequence (derived).* No argument using only the gap multiset and short-range distinctness can prove more than LAG ≤ 3N/4. A proof of the short-lag lemma must use **differences of length ≥ √N**: the Sidon property between far-apart marks.

This is a B132 statement too: the gap-multiset probes leave the short-lag target invisible up to 3/4·N.

**The c ≥ 0.8 bins (measured).** For k = 6…11 the bin holds 8, 10, 20, 18, 8 and 4 rulers (mirror images counted). Their lengths are the optimum or at most 4 above it, with u = ⌈√N⌉ = 5–9. Among *all* rulers within G(k) + 3, LAG(√N) = 0 holds for 73%, 78%, 89%, 93%, 100% and 88%. At u ≤ 9, "every lag below u is used" is cheap for any short ruler. The "0 for c ≥ 0.8" row is **true but says little about large N**; the [0.7, 0.8) bins carry the information.

---

## 4. Bargmann eye and signed books, widened

### 4.1 Bargmann (B206/B197): phase, not only modulus (`b3_bargmann_books.py`)

**Setup.**
- Window lengths u ∈ {√N, N^(3/4), √(kN), 2N^(3/4)}.
- (width, chirp strength) ∈ {(u/6, ×1), (u/12, ×1), (u/3, ×1), (u/6, ×0.5), (u/6, ×2)}.
- Quadratic and cubic chirps.
- Readings: the **phase** arg Σ_t Z_t (its absolute value for the mirror-odd cubic chirp), the **phase coherence** |Σ Z_t|/Σ|Z_t|, and the Re share.
- Families: 9 optima, 9 records, 2 Singer cuts; 6 random and 6 gap-shuffle nulls each.

**Results.**
- 360 median-z readings: 52 with |median z| > 1, 10 with > 2.
- The ten largest are records' coherence at u = 2N^(3/4) (−2.40, 0/9 above, several width/chirp settings) and the Singer cubic phase at 2N^(3/4) (+2.3, only 2 sets).

**Follow-up** (`b3_followup.py`, 19 records and 9 optima, each null separately; coherence at u = 2N^(3/4), quadratic chirp ×0.5, width u/6):

| Family | vs random | vs gap-shuffle | vs matched-F lattice |
|---|---|---|---|
| records (19) | −1.07 (3/19 above) | −1.06 (2/19) | −2.87 (1/19) |
| optima (9) | −1.93 (1/9) | −1.11 (3/9) | −1.53 (1/9) |

**Out of sample** (`b3_coherence_oos.py`, 8 records with 438–834 marks, never used before):

| Null | Median z | Above 0 |
|---|---|---|
| random | −0.10 | 4/8 |
| gap-shuffle | −0.71 | 3/8 |
| matched-F lattice | −2.38 | 0/8 |

**Verdict.**
- Against random and gap-shuffled sets the candidate **fails out of sample**; the round-3 "no signal" verdict stands after the widening.
- What survives is a difference from jittered lattices of the same regularity. Lattices are full of repeated differences, so this is very likely pair-level (Sidon against non-Sidon at order 2), not three-point.
- At large k the coherence is 0.9998–0.9999, so the instrument saturates there.

### 4.2 Signed books (B184) at other window lengths

Share Σ(E⁻ − E⁺)/Σ(E⁻ + E⁺), against random and gap-shuffle nulls together:

| u, reach | Records | Optima |
|---|---|---|
| √N, reach 2u | +1.48 (8/9 above) | — |
| N^(3/4) and 2N^(3/4), reach u and 2u | z −0.6 to −1.0, 0–1 of 9 above | z −0.6 to −1.0, 0–2 of 9 above |

Follow-up at N^(3/4):

| Reach | vs random | vs gap-shuffle | vs matched-F lattice |
|---|---|---|---|
| u | −0.87 (2/19 above) | −0.82 (4/19) | +0.31 (11/19) |
| 2u | −0.99 (1/19) | −0.71 (3/19) | **+1.15 (19/19)** |

**Verdict.** The share orders random < Sidon at the same k and N, and lattice < Sidon at the same F. The sign flips with the null, so it is a **regularity-ordered reading**. Its Sidon content is not yet isolated from pair-level structure. "No Sidon signal" stands against random and gap nulls. Against matched-regularity nulls there is a consistent shift; whether it is beyond pairs needs a Sidon-preserving matched-F null.

---

## 5. Conjecture 2′ and its √N (`b3_conj2_blocks_oblique.py` part 1)

**Run.** All c ≥ 0.5 sets: 23 optima, 92 records, 2 Singer cuts. Nine window lengths across [N^(3/4)/2, 2N^(3/4)].

| Family | Sets | Non-trivial (0.12u > √N somewhere) | Max C_min = max_u (0.12u − EDGE − LAG)/√N | Floor of (EDGE + LAG)/u |
|---|---|---|---|---|
| optima | 23 | 8 | −0.37 | 0.263 |
| records | 92 | 92 | −0.27 | 0.193 |
| Singer | 2 | 2 | −0.88 | 0.445 |

**Readings.**
- The **√N allowance is never needed**. The data hold the stronger statement EDGE + LAG ≥ 0.193·u with no allowance.
- The natural proved scale is the end lemma's ≈ √N/3 at N^(3/4). The builder's −√N is three times that, harmless but unmotivated.
- **Data stop at k = 606 (N = 352,354).** No c ≥ 0.5 set beyond that is known, as the builder says.

**Repair:** state Conjecture 2′ with −C√N, C ≥ 0 free, and record that C = 0 is consistent with every known set.

---

## 6. The three-block lemma: a third block binds (part 2)

**Kill condition.** The builder says a third (interior) block "only removes room" and "is idle" because interior blocks of length about ā² hold O(1) mark. A ruler and a j with equality in the three-block lemma, where the third block holds ≥ 2 marks, breaks "idle".

**Run.** Every ruler with 6–11 marks (the enumerated populations), every j ≤ L/3, and the fullest interior interval of length j + 1 disjoint from both ends:
- 248,022 readings, 0 violations (the lemma stands);
- **binding with b ≥ 2: 29,890; with b ≥ 3: 3,094**;
- witness: ruler 0 2 7 8 11 21 at j = 4. The left end holds 0, 2 (difference 2), the right end holds 21 alone, and the block [7, 11] holds 7, 8, 11 (differences 1, 3, 4). Together that is every difference 1–4, so equality holds;
- records with 54, 89 and 293 marks: one binding reading each, and interior blocks up to 17, 29 and 82 marks at large j.

**Verdict.**
- The universal edge floor does not rise. The worst case has b ≤ 1, so the builder's conclusion for the *floor* stands.
- The lemma is not idle. **Given** an interior block with b marks, the ends must satisfy C(C − 1)/2 + C′(C′ − 1)/2 ≤ j − b(b − 1)/2.
- That is a coupling between interior clusters (which raise INTERIOR) and end density (which sets EDGE). It is exactly the EDGE–INTERIOR trade-off seen in round 2's packed-end picture.
- **Repair:** use it as a joint lower bound on EDGE + INTERIOR, not on EDGE alone.

---

## 7. Atlas tests

### 7.1 B132 probe span on every round-3 instrument (`b3_probespan.py`, `b3_probespan.log`)

**Setting.** 400 random Golomb rulers with k = 8 and N = 42 (same E). Probes are each instrument's readings at every u = 2…41. Targets are the slack pieces the round-3 conjectures need:
- T1 = LAG(⌈√N⌉);
- T2 = EDGE + LAG at N^(3/4);
- T3 = INTERIOR at √(kN);
- T4 = EDGE at N^(3/4).

**Test.** Fit each target linearly from the probes on half the rulers and read the residual on the other half (0 = in span, about 1 = invisible).

| Instrument (probes) | T1 | T2 | T3 | T4 |
|---|---|---|---|---|
| pair Σ a_t² (Erdős–Turán) (40) | **0.000** | 0.74 | 0.77 | 0.75 |
| interior moments m2–m4 (120) | **0.000** | **0.02** | **0.03** | 0.40 |
| arrow R, L (80) | 0.49 | 0.79 | 0.77 | 0.67 |
| Bargmann Re, Im, 2 chirps (160) | 0.35 | 0.65 | 0.71 | 0.59 |
| books ΣE⁻, ΣE⁺ (80) | 0.30 | 0.40 | 0.46 | 0.28 |
| signed flow T3 / oblique (40) | 1.15 | 1.26 | 1.27 | 1.19 |
| all together (520, rank 200) | 0.04 | 0.06 | 0.06 | 0.05 |

**Readings.**
- Only the moment ledger has the slack targets in its probe span. That is close to definitional: INTERIOR *is* an interior second moment, and adding the interior first moment would make it exact.
- The arrow, Bargmann and signed-flow instruments leave every target invisible (residual ≥ 0.35). They see positional structure, but not the structure the bound needs.
- No pair of rulers in this population has identical probe vectors and different targets. The only coincidences are mirror pairs, with equal targets. So the invisibility here is linear (no certificate in the span), not a realised homometric twin.

**Consequence for any certificate built from these instruments.** It must combine them with the moment probes, or use them non-linearly.

### 7.2 B123 oblique window, once (part 3)

**Construction (derived).**
- Q_t = P_t + γ P_t (D − Dᵀ)(1 − P_t), with D the directed reach-u kernel. Because (1 − P_t)P_t = 0, Q_t² = Q_t exactly (checked: 0 error). It is a genuine oblique projector, not self-adjoint, so the Fejér positivity barrier does not apply by its hypotheses.
- ⟨1_A, Q_t 1_A⟩ = a_t + γF_t (checked).
- Σ_t (a_t + γF_t) = ku for every γ, because push = pull.
- The Cauchy–Schwarz step becomes k²u² ≤ T(Σa_t² + 2γT3 + γ²ΣF²), so the best γ gains **exactly T3²/ΣF²**.

**Measured** at u = √(kN):

| Family | Gain as share of the Erdős–Turán slack (median, max) | Gain/u | Matched random gain/u |
|---|---|---|---|
| optima | 1.1%, 14% | 0.0097 | 0.0161 |
| records | 0.8%, 7% | 0.0065 | 0.0019 |

**Failed this way.** The oblique window escapes the positivity hypothesis, but its whole gain is the mirror-odd triple sum squared, which is small and not Sidon-specific. The round-2 parity argument now has an atlas home: an oblique certificate needs a Sidon *lower* bound on |T3|, and nothing supplies one.

---

## 8. What stands untouched

- Theorem D at orders 2–4 and the mirror-evenness of every moment (re-read; exact).
- The closed-form pair term L_pair (the builder checked it against the slow split code; I re-used it).
- The Bargmann parity statements (quadratic chirp mirror-even, cubic chirp Im mirror-odd).
- The B184 identity E⁻ − E⁺ = 2 Tr((A_K H_K)²).
- The m-block lemma.
- The exhaustive-search code and its calibration counts (not re-run; the Open Math suggestion stands).

---

## WHAT I WOULD BUILD FROM WHAT SURVIVES

1. **The arrow as an extremality marker inside Sidon families (the centre of round 4).**
   - Run over every multiplier of Singer (pp) and Bose (ap) sets with prime and prime-power g up to about 200, as Rokicki–Dogon do.
   - Read O3 (minus its matched-random mean) against c for *every* multiplier's shortest window, not only the best. That gives hundreds of Sidon rulers per g with a spread of c.
   - The eye: does O3 rise with c inside one g (a monotone law), and at which scale does the signal sit (block-shuffle profile at b = 2, 3, 5, 10, 20)?
   - If it is monotone, derive the triple expansion of O3 − null (the triple formula of round 2 restricted to the depth-1 walks). Look for the inequality linking it to the slack: Jeromie's back-reaction read as a quality meter.
2. **Sidon-preserving matched-F nulls.** For every "signal against lattices" (books share, Bargmann coherence), build nulls that are Sidon and have the same F: other multipliers' windows of the same g with matching F, and enumerated rulers at small k. If the books and coherence shifts survive, they are beyond pairs; if not, they are pair-level and closed.
3. **Short-lag lemma through long differences.** Since S1 is tight for gap and short-range information, the next rung must use Sidon constraints on differences ≥ u: the rank-r spans that land near multiples of u. Concretely: count windows holding 0 marks next to windows holding ≥ 3, via Theorem D at r = 3 *restricted to spans ≥ u*. Test the rung first on the tight fake sets of section 3, which it must reject.
4. **Joint EDGE + INTERIOR floor from the m-block lemma.** Use the binding configurations: with an interior block of b marks the end caps fall by b(b − 1)/2. Prove EDGE + INTERIOR ≥ f(u) by minimising over b. Measure f against all populations and records. This replaces Conjecture 2′ (EDGE + LAG) with the trade-off the data keep showing.
5. **Conjecture 2′ restated** with −C√N, C ≥ 0 free (C = 0 fits all data), and the data limit (606 marks) printed beside it.
6. **B132 as a standing gate.** Every new instrument is fitted against the four slack targets on the k = 8, N = 42 population, and on a k = 10 population via the C enumerator, before it is read for signals.
7. **Open Math suggestion.** The builder's 13/14-mark exhaustive run, plus the "every multiplier" arrow scan for g up to 400 (calibration: my RD-best lengths for g = 29…61 in `b3_arrow_B.log`).
