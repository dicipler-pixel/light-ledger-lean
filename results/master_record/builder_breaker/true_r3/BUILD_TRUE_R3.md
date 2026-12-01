# Erdős Problem 30, TRUE side, round 3 — the window-moment ledger, the three-point record, and the short lags

**Jeromie Beasley** · builder's record, round 3 · 1 December 2026

**Ideas under test.** All are Jeromie Beasley's:
- push and pull across the bubble wall, with back-reaction (the memory arrow), now read with the blind pair terms removed;
- his atlas cards B184 (the signed book difference), B197 and B206 (the cubic / Bargmann record that both books erase) and B202 (books are blind to direction).

**Who did what.** Built by Claude (builder seat) after breaking round 2 (`/home/claude/bb/true_r2_break/BREAK_TRUE_R2.md`). The round-2 builder breaks this next.

**Grades.** Every claim carries one:
- **derived**: proved here, step by step;
- **measured**: computed, not proved for all sizes;
- **recognised**: already known;
- **conjecture**: stated, not proved;
- **failed this way**: the claim failed in the stated setup; the idea stays open elsewhere.

**Files.** All scripts are in `/home/claude/bb/true_r3/`, each with a `# SCRIPT:` line. Console outputs are in `*.log` and raw outputs in `*_out.json`. Nothing outside this folder was edited.

**Data.**
- the exact optimal rulers with 6–28 marks;
- the record rulers with 29 marks and up (100 of them, every one up to 400 marks plus 538, 606, 833, 1,312, 1,601 and 2,046, in the moment ledger; the full file in the short-lag eye);
- Singer dilates (q = 31, 61, 101, 151) and Bose cuts (q = 31, 61, 101);
- every Golomb ruler with 6–12 marks and c ≥ 0.5 (332,205 mirror classes, exhaustive C search).

**Nulls everywhere.**
- 20 matched random sets per ruler: same k and N, both end marks kept, not Sidon.
- 20 gap-shuffles per ruler: the ruler's own consecutive gaps in random order, so the same gap multiset.
- For the arrow, a third null: the first and last three gaps kept, interior gaps shuffled.
- The mirror image, which is an exact identity check.
- The homometric pair {0,2,7,18,22,31} / {0,2,15,20,24,31}.
- The η² ceiling, for any witness claim.

---

## 0. The result in one page

1. **Window moments of order 2–4 (derived and measured).** Theorem D gives every factorial moment Σ_t C(a_t, r) exactly: a pair sum weighted by C(rank gap − 1, r − 2) (checked exactly, r = 2, 3, 4).
   - The mirror leaves every moment unchanged (derived; checked).
   - On the homometric pair the interior moments separate at 16 (order 2 interior), 16 (order 3) and 5 (order 4) of 30 window lengths.
   - Read *conditionally on the lower orders* through closure ratios K3, K4 (1 for Poisson), records sit below random at u ≈ N^(3/4): median z −1.8; 40% of sets below −2.
2. **That order-3 deficit is inherited from the variance (measured).** A binomial-type count with the same Fano factor has the same K3 deficit.
   - After subtracting it, the order-3 residual is null against gap-shuffles: 54 of 100 records above.
   - The order-4 residual is slightly *positive* on records: 70 of 100 above the gap-shuffle null (median z +0.25), 88 of 100 above random. **A weak four-point signal; it is where Jeromie's push × pull (a four-mark quantity) lives once the pair part is gone.**
3. **The three-point memory arrow (measured, strongest signal of the round).** With the blind pair term removed exactly (closed form derived here), the depth-1 back-reaction orientation of record rulers sits above its null in:
   - 55 of 56 records against 20 random draws each (sign test p = 8 × 10⁻¹⁶);
   - 54 of 56 against an end-keeping interior gap shuffle (p = 2 × 10⁻¹⁴);
   - 18 of 19 optimal rulers.

   But Singer largest-gap cuts (6 of 12) and Singer shortest windows (9 of 15, median z +0.10) do *not* show it. So it is a property of the record constructions' interior arrangement, **not of the Sidon property in general**. The round-2 residue (−0.327 against −0.351) is confirmed on 56 sets and placed.
4. **Bargmann record (B206/B197) and signed books (B184) (derived and measured).** Mark triples were given coherent states inside each window.
   - Tr(P_a P_b P_c) summed over triples separates the homometric pair (24 of 28).
   - With a quadratic chirp the whole invariant is mirror-even (derived: the reflection flips the area and reverses the order). With a cubic chirp its imaginary part is exactly mirror-odd, the orientation record.
   - Against 20 random and 20 gap-shuffles: no Sidon signal (median |z| ≤ 0.8 on every family).
   - The signed book difference E⁻ − E⁺ = 2 Tr((A_K H_K)²) was checked to 10⁻¹⁰. As a share of the budget it reads +0.4…+0.7, also with no signal against the nulls (median z −1.2 … +0.4, no optimum or record beyond ±2).
   - **Failed this way**, with the instruments now standing.
5. **Short-lag lemma, attacked (derived, failed this way at the needed strength).**
   - *Exact equivalence:* the lemma is P(⌈√N⌉) ≥ (1 − o(1))·N/2, i.e. the second window moment at mean count ≈ 1 must be nearly Poisson.
   - *Lemma S1 (derived):* the tangent-line ladder C(i,2) ≥ i − 1 + 1[i = 0], together with distinct gaps summing to N − 1, gives LAG(√N) ≤ 0.10–0.55·N on the optimal rulers (better than round 2's second-order 0.37–0.94·N) and 0.52–0.74·N on the records, tending to **3/4·N** (derived).
   - *Rank-2 rung:* weaker.
   - *Exhaustive eye on all 332,205 rulers with c ≥ 0.5:* the maximum of LAG(√N)/N falls with c — about 0.49–0.53 for c in [0.5, 0.6), 0.33–0.42 for [0.6, 0.7), 0.13–0.33 for [0.7, 0.8), **0 for c ≥ 0.8**. Near-extremal rulers do use almost every short lag; nothing proved explains it yet.
   - Ruzsa's never-used class p − 1 sits at ⌈√N⌉ ± 2 and is stated in the lemma.
6. **Conjecture 2 with an explicit constant (conjecture).** For sets with c ≥ c₀ and every u in [N^(3/4)/2, 2N^(3/4)]:

    EDGE + LAG ≥ θ₀·u − √N.

   - It is now falsifiable. The data hold it with θ₀ = 0.12 at every size checked.
   - At large N the allowed slack √N/u is small (0.08 at the 606-mark record) and the measured floor is 0.19.
   - It is only reachable at large N if near-extremal sets exist there.
7. **Three-block end lemma (derived; failed this way for the floor).** Any m disjoint intervals of length n satisfy Σ C(b_i, 2) ≤ n − 1 (all internal differences are distinct values below n). For the two ends this is the round-2 joint lemma. A third block cannot raise the EDGE floor: EDGE contains end windows only, and an interior block of length ≤ ā² holds about one mark. It is the disjoint-tiling form of the Erdős–Turán count (recognised).
8. **Open Math run suggestion.** The exhaustive search for 13 and 14 marks, calibration first, splittable across machines by the first gap (split totals checked equal to the unsplit count).

**No exponent moved.** What this round adds:
- the moment ledger with its conditional readings, showing that Sidon sets differ from random at order 2 and that what looks like order 3 is inherited;
- a real three-point signal, the triple-only arrow, which turns out to be specific to record constructions rather than to the Sidon property in general;
- a proved short-lag bound with an explicit 3/4 ceiling, and an exhaustive eye showing the lemma's truth at small sizes;
- a testable Conjecture 2.

---

## 1. Notation (plain words)

- A = {a_1 < … < a_k}, a_1 = 0, a_k = L = N − 1, E = k² − N, c = (k − √N)/N^(1/4).
- Window I_t = {t, …, t + u − 1}, count a_t, T = N + u − 1 windows. *Interior* windows lie inside [0, N − 1].
- P(u) = Σ_{d<u} (u − d) r(d) is the weighted count of used lags below u. LAG(u) = (2T/u²)(u(u − 1)/2 − P(u)) is Theorem A's unused-lag piece.
- m_r = mean of C(a_t, r) over the interior windows, and F = variance/mean (the Fano factor).
- Closure ratios K3 = (3/2) m3 m1/m2² and K4 = (4/3) m4 m2/m3². Both equal 1 exactly for a Poisson count. They read order 3 (order 4) *given* orders 1–2 (orders 2–3).

---

## 2. The window-moment ledger, orders 2–4 (`r3_moments.py`, `r3_moments_resid.py`)

### 2.1 Exact facts (derived; checked)

- **Theorem D for every order.** Σ_t C(a_t, r) = Σ_{i<j, a_j − a_i < u} (u − (a_j − a_i))·C(j − i − 1, r − 2). Order 2 is the pair count (blind). Order r ≥ 3 weights each pair by how many marks lie between its ends. Checked exactly, r = 2, 3, 4, on the homometric pair and the 12-mark optimum, u = 5, 9, 14.
- **Mirror.** Reflection x ↦ L − x maps interior windows onto interior windows bijectively and keeps every count, so every m_r is mirror-even. Checked exactly. *Consequence:* order-odd *orientation* content cannot appear in any moment. It needs a signed object (the flow of round 2, the arrow below, the cubic Bargmann phase).
- **Sidon budget at order 3 (derived; recognised as the "raw higher moments" wall).** A pair at lag d has at most h(d + 1) − 2 marks strictly between its ends, so Σ_t C(a_t, 3) ≤ Σ_{d<u} (u − d)(h(d + 1) − 2)₊ r(d). Pairing this with Jensen gives the recorded k ≲ D^(2/3); it is not pursued.

### 2.2 Homometric pair, interior windows, u = 2…31

| m2 | m3 | m4 | F | K3 | K4 |
|---|---|---|---|---|---|
| 16 | 16 | 5 | 16 | 17 | 8 |

(Separations out of 30.) The interior restriction is positional (round-1 break), so even m2 separates here. Over all windows m2 is blind.

### 2.3 Readings against the nulls

Median z of the set against its 20 nulls; in brackets the share of sets with z < −2.

| Family (n) | u | F vs random | F vs gap-shuffle | K3 vs random | K3 vs gap-shuffle | K4 vs random | K4 vs gap-shuffle |
|---|---|---|---|---|---|---|---|
| optima 10–28 (19) | N^(3/4) | −1.0 (0%) | −0.9 (0%) | −1.6 (5%) | −1.4 (16%) | −1.7 (26%) | −1.4 (21%) |
| records (100) | N^(3/4) | −1.7 (27%) | −1.7 (28%) | −1.8 (39%) | −1.7 (28%) | −1.8 (40%) | −1.6 (26%) |
| records (100) | √N | −0.9 | −0.6 | −0.5 | −0.4 | −0.3 | −0.2 |
| Singer (16) | N^(3/4) | −0.5 | +0.1 | −0.3 | +0.1 | −0.2 | −0.0 |
| Bose (3) | N^(3/4) | +0.2 | +0.2 | −0.1 | −0.2 | −0.1 | −0.3 |

Median values at N^(3/4):

| Family | F | K3 | K4 | Random null F | Random null K3 | Random null K4 |
|---|---|---|---|---|---|---|
| records | 0.350 | 0.937 | 0.934 | 0.885 | 0.987 | 0.981 |
| optima | 0.223 | 0.779 | 0.727 | 0.619 | 0.890 | 0.842 |

### 2.4 Is the higher-order deficit inherited from the variance? (derived and measured)

**Derivation.** For a binomial-type count (n trials, probability p) the factorial moments are C(n, r)p^r. This gives:
- F = 1 − p;
- K3 = (n − 2)/(n − 1) = 1 − p/(m1 − p);
- K4 = (n − 3)/(n − 2) = 1 − p/(m1 − 2p).

So a variance deficit alone pushes K3 and K4 below 1.

**Residuals.** The residuals R3 = K3 − (1 − p/(m1 − p)) and R4 = K4 − (1 − p/(m1 − 2p)), with p = 1 − F, remove that part. Against the same nulls (`r3_moments_resid.log`):

| Family (n), u = N^(3/4) | R3 vs random | R3 vs gap-shuffle | R4 vs random | R4 vs gap-shuffle |
|---|---|---|---|---|
| records (100) | +0.28 (81 above) | +0.04 (54 above) | +0.49 (88 above) | +0.25 (70 above) |
| optima (19) | +0.37 (19 above) | +0.39 (14 above) | +0.72 (19 above) | +0.80 (15 above) |
| Singer (16) | +0.38 (11) | −0.12 (7) | +0.38 (11) | +0.13 (9) |

**Reading.**
- The order-3 deficit of round 2's question is inherited from the order-2 (blind, pair) deficit. Once that is removed, records do not differ from their own shuffled gaps at order 3.
- At order 4 a small, consistent excess remains on records and optima (70/100 and 15/19 above the gap-shuffle null).

**Where Jeromie's dual flow sits.** Push × pull Σ_t WL·WR is a four-mark sum, and the books are four-mark sums. Their even, pair-subtracted content can live at order 4, which is the only order where the ledger still shows something after conditioning.

**Untested:** a direct expansion of Σ WL·WR into the order-4 moment terms, and the same residual on all 40,174 Rokicki–Dogon rulers.

### 2.5 Bargmann record of triples (B206, B197) and the signed books (B184) (`r3_bargmann.py`, `r3_bargmann2.py`)

**Construction.**
- Inside window I_t, mark a at window position x = a − t gets a Gaussian coherent state of width σ = u/6 and momentum p(x).
- The overlaps are closed-form and come from genuine states, so every Gram matrix is positive semidefinite:

    ⟨a|b⟩ = exp(−(x_b − x_a)²/(8σ²) − σ²Δp²/2 + iΔp(x_a + x_b)/2).

- Per window, Z_t = Σ over position-ordered triples of ⟨a|b⟩⟨b|c⟩⟨c|a⟩ = Tr(P_a P_b P_c). This is computed as Σ (U @ U) ∘ conj(U) with U the strict upper triangle of the Gram matrix.

**Parity (derived; checked exactly).**
- *Quadratic chirp* p = κ(x − c)²: the triple phase is the signed triangle area in the (x, p) plane. The reflection x − c ↦ −(x − c) flips that area and also reverses the position order of the triple, so **the whole invariant is mirror-even** (checked: Re and Im identical on a ruler and its mirror, u = 9, 20, 37).
- *Cubic chirp* p = κ(x − c)³: the reflection maps (x, p) to (−x, −p), a half turn that keeps area. The order still reverses, so **Im Z is exactly mirror-odd** (checked: Im flips sign, Re identical). This is the orientation record of B206.

**Homometric pair:** Re Σ Z and |Im Σ Z| each separate R from S at 24 of 28 window lengths, for both chirps. It is genuinely three-point, as B206 says pairs cannot be.

**Against the nulls** (u = √(kN), phases of order one; median z, share beyond ±2):
- optima (17): every Bargmann reading has |median z| ≤ 0.8, and at most 6% of sets beyond ±2;
- records (30): |median z| ≤ 0.5, at most 10% beyond;
- Singer (6): |median z| ≤ 0.5.

The orientation |Im Z| reads like random sets.

**Signed books, B184.**
- *Derived:* writing K = H_K + A_K, E⁻ − E⁺ = (‖[H,A]‖² − ‖{H,A}‖²)/2 = −2⟨HA, AH⟩_F = 2 Tr((A_K H_K)²). Checked numerically to 10⁻¹⁰. This is the indefinite trace form, the one non-positive certificate in the toolkit, and so the one that the Fejér positivity barrier does not cover by definition.
- *Measured:* its share Σ_t(E⁻ − E⁺)/Σ_t(E⁻ + E⁺) is +0.57 to +0.68 at reach u and +0.17 to +0.40 at reach 2u. Against the nulls: median z −1.2 to +0.4 across families, no optimum or record beyond ±2, Singer 17–33% above +2 at reach 2u (6 sets).

**Failed this way:** the instruments work (positional, the correct parity, a non-positive form) but do not separate Sidon sets from matched random or gap-shuffled sets at u = √(kN).

**Untested:** other chirp strengths, widths and window lengths; the signed books at u = N^(3/4) and 2N^(3/4).

---

## 3. The memory arrow with the pair term removed (standing eye) (`r3_arrow.py`, `r3_arrow_selection.py`, `r3_arrow_endnull.py`)

### 3.1 Closed form of the blind pair term (derived; checked)

Use depth 1, reach s = u, β = 1, and the residence sum over windows t′ from x − u to t − 1. Take a pair z < x at lag d < u.

1. The mark z is beyond the left wall of a window t that holds x exactly when t ∈ [max(x − u + 1, z + 1), x]. That is d windows.
2. In each of them, z sat in the windows t′ ∈ [x − u, z] that built w¹(x). That is u − d + 1 windows, the same for every t.

So

 L_pair = Σ over pairs with lag d < u of d·(u − d + 1),

a pure function of the difference multiset (blind). It matches my round-2 slow split code exactly (maximum difference 0, 9 cases).

**The triple-only orientation** is O3 = (R − (L − L_pair))/(R + L − L_pair), with R and L the depth-1 push and pull sums (builder's event-driven code, checked exact in round 2).

### 3.2 Readings

At u = √(kN), with 20 draws per null:

| Family (n) | O₁ median | O3 median | Random-null mean | Gap-shuffle mean | z vs random, median (sets above) |
|---|---|---|---|---|---|
| optima 10–28 (19) | −0.379 | −0.307 | −0.376 | −0.344 | +0.99 (18 of 19, p = 4 × 10⁻⁵) |
| records 29–610 (56) | −0.346 | −0.329 | −0.345 | −0.341 | +1.10 (55 of 56, p = 8 × 10⁻¹⁶) |
| records 29–140 (31) | | −0.326 | −0.355 | | +1.09 |
| records 141–300 (14) | | −0.328 | −0.342 | | +1.19 |
| records 301–610 (11) | | −0.333 | −0.339 | | +1.08 |
| Singer cuts (12) | −0.379 | −0.346 | −0.346 | −0.344 | +0.05 (6 of 12) |
| Bose cuts (3) | −0.402 | −0.369 | −0.346 | −0.346 | −0.18 |

**End-keeping interior gap shuffle** (first and last 3 gaps fixed):
- records: z median +1.05, 54 of 56 above (p = 2 × 10⁻¹⁴);
- optima: +0.58, 15 of 17 above.

**Selection null:**
- Singer shortest 0.8k-mark windows (15): z median +0.10, 9 of 15 above;
- random windows (15): −0.46, 4 of 15 above.

**Reading.**
- The round-2 residue is real and steady on records: about +1 standard deviation per set, on 55 of 56.
- It lives in the interior arrangement of gaps (it survives keeping the ends), with effect size O3 − null ≈ +0.02.
- It is **not** produced by the Sidon property alone (Singer and Bose cuts show nothing) and **not** by shortest-window selection (Singer shortest windows show +0.10).
- Its source is in how the record constructions arrange their interior, a three-point signature of those constructions. Whether it relates to ruler quality: corr(z, c) = −0.14 (none); corr(O3 − null, c) = 0.69, confounded with size.

**Graded measured.** It is a construction fingerprint, not yet a lever on the bound.

---

## 4. The short-lag lemma, attacked at the next order (`r3_shortlag.py`, `r3_enum.c`)

**Statement (conjecture).** Every Sidon set with c ≥ c₀ has LAG(⌈√N⌉) = O(N^(1/2+ε)).

**Ruzsa note.** Ruzsa sets mod p(p − 1) never use lags in the classes of p or p − 1. With ⌈√N⌉ = p − 3 … p − 1 for the cuts tested (round-2 break: LAG = 0 at 28–30 with p − 1 = 30), the class p − 1 sits at the edge. A slightly longer window shows a small unused weight, so the lemma should be read at u ≤ p − 1 for these sets.

### 4.1 Exact reformulation (derived)

Theorem D at r = 2 gives P(u) = Σ_t C(a_t, 2). LAG(u) = (2T/u²)(u(u − 1)/2 − P(u)). At u = ⌈√N⌉ the mean count is about 1, and the lemma is exactly

 Σ_t C(a_t, 2) ≥ (1 − o(1))·N/2,

i.e. the occupancy of windows at the mean spacing must be nearly Poisson. Round 2's second-order attack failed because variance positivity alone allows Σ C(a_t, 2) ≈ 0 (a lattice).

### 4.2 Lemma S1, the tangent ladder with distinct gaps (derived; checked on all data)

1. For every integer i ≥ 0, C(i, 2) ≥ (i − 1) + 1[i = 0]. (Equality at i = 0, 1, 2; the gap is C(i − 1, 2) above that.) Summing over windows: P(u) ≥ ku − T + n₀, where n₀ is the number of empty windows.
2. Edge windows always hold an end mark, so empty windows sit inside gaps: n₀ = Σ over consecutive gaps G of (G − u)₊.
3. Sidon: the k − 1 gaps are distinct positive integers with sum L. Put m gaps above u and the rest at the top values ≤ u. Then n₀ ≥ Zmin(k, L, u) = min over m of max(m(m + 1)/2, L − mu − (sum of the top k − 1 − m values ≤ u)).
4. Therefore LAG(⌈√N⌉) ≤ (2T/u²)·(u(u − 1)/2 − (ku − T) − Zmin). ∎

**Asymptotics (derived).** With k ≈ u ≈ √N, the minimiser spreads the distinct gaps symmetrically about u, so Zmin ≈ N/8. The bound tends to 2(1/2 − 1/8)·N = **0.75·N**: a hard ceiling for this rung.

**Readings** (0 violations on all 23 optima, 141 records, 5 Singer cuts):

| Family | S1 bound / N | Zmin / N | Measured LAG / N |
|---|---|---|---|
| optima 6–28 | 0.10–0.55 (median 0.45) | 0.04–0.11 | 0 |
| records | 0.52–0.74 (3,792 marks: 0.743) | → 0.124 | ≤ 0.034 |
| Singer | 0.65–0.73 | | 0 |

- Using the ruler's own gaps instead of Zmin gives 0.07–0.28.
- **Rung 2** (C(i, 2) ≥ 2i − 3 + 2·1[i=0] + 1[i=1], with n₁ + 2n₀ = Σ over rank-2 spans S of (S − u)₊ inside the ruler) is *weaker* on the data: 0.33–0.83.

**Failed this way:** the ladder with distinct-span constraints is a count-only relaxation and stops at a constant fraction of N. The next rung needs which gaps sit next to which: whether short gaps are adjacent, i.e. rank-2 spans below u. That is exactly a third-order fact (a triple a_i, a_{i+1}, a_{i+2} inside one window), and Theorem D at r = 3 counts it.

### 4.3 The exhaustive eye (measured; `r3_enum.log`, `r3_enum_11_12.log`)

Maximum of LAG(⌈√N⌉)/N over all rulers with 6–12 marks and c ≥ 0.5, by c bin:

| k | c in [0.5, 0.6) | [0.6, 0.7) | [0.7, 0.8) | ≥ 0.8 |
|---|---|---|---|---|
| 6 | 0.376 | 0.381 | 0.288 | 0 |
| 7 | 0.512 | 0.387 | 0.132 | 0 |
| 8 | 0.510 | 0.328 | 0.236 | 0 |
| 9 | 0.525 | 0.424 | 0.249 | 0 |
| 10 | 0.521 | 0.415 | 0.243 | 0 (and c ≥ 0.9: 0) |
| 11 | 0.529 | 0.376 | 0.218 | 0 |
| 12 | 0.489 | 0.349 | 0.328 | 0 |

**Reading.** The worst short-lag waste falls steadily as the set approaches extremal, and is exactly 0 for every ruler with c ≥ 0.8 at every size 6–12. The lemma's shape (near-extremal ⇒ almost every short lag used) holds exhaustively at small sizes. What is missing is a proof that turns "close to extremal" into "short lags used" at large N.

---

## 5. Conjecture 2 with an explicit constant

**Conjecture 2′ (conjecture).** There are θ₀ > 0.111 and c₀ < 0.9428 such that every Sidon set with c ≥ c₀ satisfies, for every u ∈ [N^(3/4)/2, 2N^(3/4)],

 EDGE(u) + LAG(u) ≥ θ₀·u − √N.

- **What it buys (derived, as in rounds 1–2).** The Erdős–Turán step becomes E ≤ (1 − θ₀)u + kN/u + √N, so the constant on N^(1/4) drops to √(1 − θ₀) < 0.9428.
- **Why this form is falsifiable.** The allowed slack √N/u is 2N^(−1/4) at the bottom of the range: 0.32–0.49 at 6–12 marks, 0.17 at the 29-mark record, 0.08 at the 606-mark record. Any Sidon set with c ≥ c₀ and (EDGE + LAG)/u < θ₀ − √N/u refutes it.

**Status on the data, with θ₀ = 0.12 (measured).**
- *Exhaustive, 6–12 marks:* floor at N^(3/4) is 0.23–0.29 against a needed 0.12 − 0.3 ≈ −0.2 (trivially held).
- *Records with c ≥ 0.5 (up to 606 marks):* floor 0.193 at N^(3/4)/2 and 0.288 at N^(3/4) (round 2), needed at most 0.12 − 0.08 = 0.04. Held, with room.
- *Large N:* the conjecture can only be tested if sets with c ≥ c₀ exist there. That is itself open, and if Erdős 30 is true they do not. Stated plainly so that no one reads the data as evidence at large N.

**Liminf form (conjecture).** Along any sequence of Sidon sets with c ≥ c₀ and N → ∞, liminf (EDGE + LAG)/u ≥ θ₀ uniformly on the range.

---

## 6. The end lemma for three blocks (derived)

**m-block lemma.** For any m pairwise disjoint intervals of length n, the counts b_1, …, b_m satisfy Σ_i C(b_i, 2) ≤ n − 1.
**Proof.** Every difference inside a block is a positive integer below n, and all differences of a Sidon set are distinct. ∎ When the blocks tile [0, N), this is the disjoint-tiling form of the Erdős–Turán count (recognised).

**Two ends (round-2 break).** C(j)(C(j) − 1)/2 + C′(j)(C′(j) − 1)/2 ≤ j for j + 1 < L/3. This raises the edge floor by 1.28–1.72× (still order √N).

**Three blocks:** left end, right end, and any third interval of length j + 1 away from both.

 C(j)(C(j) − 1)/2 + C′(j)(C′(j) − 1)/2 + b(b − 1)/2 ≤ j.

**Why it cannot raise the EDGE floor (derived).**
- EDGE consists only of the 2(u − 1) end windows, whose counts are C(j) and C′(j). The third term only *removes* room: it constrains b, not C or C′.
- The edge floor comes from j ≲ ā² (where the end caps fall below ā). There a third block of length j + 1 typically holds about (j + 1)k/N ≈ ā²k/N = O(1) mark, so b(b − 1)/2 is 0 and the constraint is idle.
- Its only bite is the reverse direction: if both ends are packed (C, C′ ≈ √j), every other interval of length j + 1 holds at most one mark. That is a statement about INTERIOR at scale j and about which short lags remain free. It belongs to the short-lag lemma (§4), not to the edge floor.

**Failed this way, with the reason.**

---

## 7. Atlas mapping (cards re-read in `cards_v5_parsed.json`: B183, B184, B197, B202, B206)

| Card | Statement (atlas) | Where it lands here | Status |
|---|---|---|---|
| B184 | The two books are halves of one product; their difference is the indefinite trace form Re Tr X² | E⁻ − E⁺ = 2 Tr((A_K H_K)²) for the wall operator, derived and checked to 10⁻¹⁰; measured with no Sidon signal | derived / failed this way |
| B197 | The triangle's first prime keeps the cubic record both books erase | The order-3 window moment and the Bargmann Z: both separate the homometric pair. The order-3 *moment* signal is inherited from order 2 (§2.4). | derived / measured |
| B206 | All pairwise overlaps miss a loop's orientation; Bargmann invariants (1 ± i)/4 | Coherent-state Tr(P_a P_b P_c) over window triples; the cubic chirp makes Im exactly mirror-odd (orientation) | derived; no Sidon signal |
| B202 | Books are blind to which way an edge runs | Every window moment is mirror-even (§2.1): direction needs a signed object (the arrow, Im Z) | derived |
| B183 | The opposite energy | E⁺ is empty at reach ≤ u/2 (round 2), so the signed form is the plain book there | recognised from round 2 |

---

## 8. Run suggestion for Open Math (a suggestion; Jeromie decides)

**The 13- and 14-mark exhaustive search.** Self-contained: `r3_enum.c` (C, no libraries beyond `-lm`).
- Compile: `gcc -O2 -o r3_enum r3_enum.c -lm`.
- Usage: `./r3_enum k Lmax [first_gap]`.

**Calibration first.** Reproduce exactly:

| Command | Rulers (one per mirror pair) | Floor at N^(3/4) | Short-lag maxima by c bin |
|---|---|---|---|
| `./r3_enum 10 71` | 43,319 | 0.2446 | 0.5213 / 0.4153 / 0.2434 / 0 |
| `./r3_enum 11 88` | 108,916 | 0.2286 | 0.5285 / 0.3764 / 0.2181 / 0 |
| `./r3_enum 12 106` | 147,883 | 0.2485 | 0.4888 / 0.3491 / 0.3281 / 0 |

Also check that the split runs `./r3_enum 9 57 g` for g = 1…57 sum to 25,570 (checked here).

**Runs.**
- `./r3_enum 13 127` and `./r3_enum 14 149`. L_max is the largest length with c ≥ 0.5: N ≤ ((√(16k + 1) − 1)/4)⁴.
- Estimated single-core time: about 2 hours for 13 marks and about a day for 14 (12 marks took 10.5 minutes here; each extra mark multiplies the time by about 12).
- Split across cores with the third argument (first gap g = 1, 2, …), then add the counts and take the minima across splits.

**Eyes, not kill lines.**
1. **Conjecture 2′:** the floor of (EDGE + LAG)/u per window length, and the smallest rulers' marks. Does the floor at N^(3/4)/2 keep falling (0.215, 0.172, 0.128 for 10, 11, 12 marks), and do the minimisers keep the shape "packed end pair, hole longer than u"?
2. **Short-lag lemma:** the maximum LAG(√N)/N per c bin. Does the c ≥ 0.8 bin stay at exactly 0, and does the [0.7, 0.8) maximum fall?

**Outputs to post:** the full console output per k (counts, floors, histogram, five smallest rulers), plus the per-split outputs.

---

## 9. Files

| File | What it does |
|---|---|
| `r3_moments.py` → `.log`, `_out.json` | Moment ledger orders 2–4, Theorem D checks, mirror identity, homometric table, z-scores vs 20 random and 20 gap-shuffles |
| `r3_moments_resid.py` → `.log` | Binomial-inherited part removed from K3 and K4; residual z-scores and sign counts |
| `r3_bargmann.py` → `.log`, `_out.json` | Bargmann Z with small phases (first run), mirror check, homometric check, B184 identity, signed books vs nulls |
| `r3_bargmann2.py` → `.log`, `_out.json` | Bargmann Z with phases of order one, quadratic and cubic chirps, parity checks, nulls |
| `r3_arrow.py` → `.log`, `_out.json` | Closed-form pair term (checked), triple-only arrow O3 vs 20 random and 20 gap-shuffles |
| `r3_arrow_selection.py` → `.log` | Sign tests; Singer shortest and random windows as the selection null |
| `r3_arrow_endnull.py` → `.log`, `_out.json` | End-keeping interior gap-shuffle null |
| `r3_shortlag.py` → `.log`, `_out.json` | Lemma S1, Zmin, rank-2 rung, on all optima, records and Singer cuts |
| `r3_enum.c` → `r3_enum.log`, `r3_enum_11_12.log` | Exhaustive search with c ≥ 0.5: Conjecture 2 floors, short-lag eye; optional split by first gap |

**Coverage (honest).**
- The moment and arrow nulls use 20 draws per set.
- The Bargmann and signed-book eyes ran at u = √(kN) only, on 53 sets.
- Records in the moment ledger: 100 of 141. In the arrow: 56 (every second record up to 610 marks).
- Singer and Bose are for prime q only.
- The record constructions' own recipes (which would explain the arrow fingerprint) were not read this round.

---

## WHAT A BREAKER SHOULD ATTACK FIRST

1. **The arrow fingerprint (§3).** It is the strongest signal I have, so attack it hardest.
   - The null keeps k, N and either the end marks or the end gaps. Records come from modular constructions with structured interiors (arithmetic-like runs of gaps).
   - Build a null that keeps the record's gap sequence *up to a local shuffle within blocks of 5–10 gaps*. If the signal dies, it is a short-range gap-correlation effect (two-point in gaps, but not two-point in marks).
   - Also test it on the Rokicki–Dogon construction families directly.
2. **The binomial residual (§2.4)** assumes a binomial closure. A different closure (negative binomial, or the exact hypergeometric for the gap-shuffle) could move R4's small positive signal to zero, or flip it. Redo R4 with the closure fitted to each null rather than a formula.
3. **Lemma S1's Zmin.** I minimise the empty-window weight over distinct gap multisets with the m-above-u decomposition. Check that the minimiser is right, including gaps far below u and the edge windows, and that the 3/4 asymptote is exact.
4. **Bargmann parameters.** I fixed σ = u/6 and two chirps. A breaker should search width and chirp strength, and window lengths N^(3/4) and 2N^(3/4), before accepting "no Sidon signal". The parity claims are exact and should stand.
5. **The exhaustive eye's c bins (§4.3).** "0 for c ≥ 0.8" rests on 1–10 rulers per size. Check whether it is the optimum alone, and whether a near-optimal ruler with a missing short lag exists at 13–14 marks (the Open Math run will show it).
6. **Conjecture 2′'s constant** (θ₀u − √N). Argue whether √N is the natural scale: the end lemma gives k⁴u²/(6T³), which is √N/6 at N^(3/4). A smaller constant makes the conjecture stronger and possibly false on the records at N^(3/4)/2 (floor 0.193).
7. **Three-block reasoning (§6).** I argue the third block is idle for the edge floor because interior blocks of length ā² hold O(1) mark. Find a configuration where it binds: a ruler with a dense interior cluster.
