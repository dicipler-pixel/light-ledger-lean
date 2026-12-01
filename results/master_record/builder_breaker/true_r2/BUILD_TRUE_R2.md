# Erdős Problem 30, TRUE side, round 2: push and pull across the bubble wall

**Jeromie Beasley** · builder's record, round 2 · 1 December 2026

**Idea under test.** This round tests Jeromie Beasley's weight across the bubble wall, now read the way he asked: "do you account for the push and pull from both sides there, and what about feedback / back-reaction — there is always a dual flow or nature."

This round sets the two walls apart, gives the flow a sign, adds back-reaction as an exact walk recursion, and books the two energies of his non-normality pair, E_minus = ‖[K,K*]‖²/8 and E_plus = ‖K² − K*²‖²/8 (atlas cards B183–B193). His *The Weight Between* (E_B = ‖P H (1 − P)‖²) and *The Offset Speed Limit* are the source of the wall weight.

**Who did what.** Built by Claude in the builder seat, after breaking round 1 (`/home/claude/bb/true_r1_break/BREAK_TRUE_R1.md`). The round-1 builder breaks this next.

**Grades on every claim:**
- **derived**: proved here, step by step;
- **measured**: computed on data, not proved for all sizes;
- **recognised**: already known;
- **conjecture**: stated, not proved;
- **failed this way**: did not work in the stated setup; the idea stays open in other setups.

**Files.** All scripts are in `/home/claude/bb/true_r2/` and each carries a `# SCRIPT:` line. Console outputs are in `*.log` and raw outputs in `*_out*.json`.

**Data used everywhere ("every eye on every data set"):**
- the 23 exact optimal rulers with 6–28 marks (the 21-mark ruler added);
- all 141 record rulers with 29–3,792 marks;
- the verified 4,091-mark ruler (N = 16,583,410, Sidon on all 8,366,095 differences, re-checked here);
- 36 Singer dilates (q = 31, 61, 101, each cut at its largest gap);
- 12 Bose dilates (q = 31, 61, 101);
- the enumerated populations: every Golomb ruler with 6–11 marks up to length G(k) + 3…10. Up to 400 per size were drawn uniformly for the eyes.

**Nulls beside every eye:**
- matched random sets: same k and N, both ends kept, not Sidon;
- the mirror image;
- shortest windows of Singer dilates (the selection that makes record rulers), with random windows of the same cyclic sets;
- the homometric pair {0,2,7,18,22,31} / {0,2,15,20,24,31}.

---

## 0. The result in one page

**What is new and exact (derived and checked).**

1. **Push equals pull exactly.** Summed over all window positions, the right-wall weight equals the left-wall weight for every finite set, every window length and every reach. The even average is exactly where the direction disappears, which is the content of the blindness theorem.
2. **The signed flow has an exact triple formula.** Σ_t a_t·(WR − WL) is a sum over triples (one mark beyond a wall, two marks inside), with weight (min(u − |x − z|, distance to the wall))₊. It is third order and flips sign under reflection. Checked exactly in 153 of 153 cases, and the flip in 111 of 111.
3. **The two-wall ledger.** EDGE = EDGE_left + EDGE_right exactly, and the mirror swaps them (140 of 140 exact).
4. **The Sidon end lemma.** Each wall carries at least (T/u²)·Σ_j (ā − h(j+1))₊², where h(n) is the largest Sidon set in n integers. This is about k⁴u²/(6T³) per wall: a proved floor for the outer wall. It holds in 639 of 639 readings on all Sidon data and fails on packed non-Sidon sets, so it really uses the Sidon property.
5. **The two books on the directed wall operator.** Their budget is fixed: E_minus + E_plus = ‖HA‖² + ‖AH‖². At reach ≤ half the window the plus book is identically zero.
6. **Back-reaction as an exact walk recursion.** The fast event-driven code equals the slow step-by-step code in exact fractions (24 of 24). Depth 0 is blind on the homometric pair; depth 1 and up separate it (26 of 30 window lengths).
7. **The shortest-window end law.** Pushed-in outside gaps outweigh the inside end gaps on both ends (11,680 inequalities, 0 violations).
8. **The record event law.** E_{k+1} − E_k = 2k + 1 − g_new exactly, where g_new is the new end gap (38 of 38 nested pairs).

**What the dual flow reads on the data (measured).**

9. **The memory arrow.** With back-reaction the trailing wall always outweighs the leading wall: the depth-1 orientation is −0.33 to −0.41 on every family. The featureless value derived here is −1/3. Random sets read the same, so this is a universal law of the slide and blind to the Sidon property.
10. **Every even dual quantity, used as a variance witness, sees less on Sidon sets than on matched random sets.** Median ρ² on records against matched random sets:

    | Quantity | Records | Random |
    |---|---|---|
    | push × pull | 0.37 | 0.51 |
    | E_minus | 0.43 | 0.52 |
    | E_plus | 0.16 | 0.36 |
    | feedback | 0.39 | 0.49 |

    The same holds on optima and on all populations. **Failed this way**: none of them is a Sidon-specific lever on the variance.
11. **The ends of record rulers.** Ruler ends are crowded exactly as the shortest-window selection predicts. Mean of the two outermost gaps over the mean gap:

    | Family | Outermost gap | Outer three gaps |
    |---|---|---|
    | records | 0.46 | 0.67 |
    | shortest windows | 0.49 | 0.73 |
    | random windows | 1.12 | 1.11 |
    | Singer largest-gap cuts | 0.86 | 0.97 |

    Every excess-record event that comes from a nested step adds a short end gap: g_new/(2k − 1) = 0.08–0.54, against a median of 0.59 over all nested steps. **The boundary pushing back is a short end gap at a record.**
12. **Conjecture 2 on the repaired range** (u between N^(3/4)/2 and 2N^(3/4), sets with c ≥ 0.5). Floor of (EDGE + LAG)/u:

    | Family | Floor |
    |---|---|
    | optima | 0.255 |
    | records | 0.193 (at u = N^(3/4)/2), 0.288 (at N^(3/4)) |
    | Singer | 0.28–0.36 |
    | Bose | 0.50 |
    | populations 6–11 marks | 0.23–0.37 |

    The proved floor from the end lemma is at most 0.084·u. The gap between them is the open part.
13. **Short-lag lemma.** The proof attempt failed this way at second order, with the numbers: the best second-order bound on LAG(√N) is 0.37–0.94·N, while the measured value is ≤ 0.034·N. It is proved for Singer and Bose cuts whose cut gap is ≥ √N (LAG = 0 there).

**No exponent moved.** The dual flow is now exact and on every data set. Its leading behaviour is universal (push = pull on the even average, and a −1/3 memory arrow with back-reaction), so it does not by itself separate Sidon sets from random ones. What is positional and Sidon-specific sits at the ends: the end lemma, the end law, and the record event law. Section 9 says where the door is.

---

## 1. Setting (plain words)

- **The ruler.** A = {a_1 < … < a_k} is a Sidon set (Golomb ruler) with a_1 = 0 and a_k = L. It fits in N = L + 1 consecutive integers, E = k² − N, and c = (k − √N)/N^(1/4).
- **Windows.** The window (bubble) I_t = {t, …, t + u − 1} for t from −(u − 1) to N − 1, so there are T = N + u − 1 windows. a_t is the number of marks in I_t, and ā = ku/T.
- **Interior and edge windows.** Interior windows lie fully inside {0, …, N − 1}. *Left-wall* edge windows have t < 0 and *right-wall* edge windows have t + u > N (for u ≤ N).
- **Reach and the two wall weights.** With reach s:
  - WL(t) = number of pairs (x inside, y beyond the left wall, |x − y| < s): the **pull** in across the left wall;
  - WR(t) = the same for the right wall: the **push** out across the right wall;
  - F = WR − WL is the **signed flow**.
- **Directed kernel.** D[x,y] = 1 when 0 < y − x < s; H = D + Dᵀ.
- **The ledger.** Theorem A from round 1 (re-checked in the break): k² − N = BOUND − EDGE − LAG − INTERIOR, an identity.

---

## 2. The two-wall ledger (derived; checked)

**Statement.** For u ≤ N, write C(j) = #(A ∩ [0, j]) and C'(j) = #(A ∩ [L − j, L]). Then

 EDGE = EDGE_L + EDGE_R, with EDGE_L = (T/u²) Σ_{j=0}^{u−2} (C(j) − ā)² and EDGE_R = (T/u²) Σ_{j=0}^{u−2} (C'(j) − ā)².

Reflection x ↦ L − x swaps EDGE_L and EDGE_R.

**Proof.**
1. The left edge window t = j − (u − 1) (j = 0, …, u − 2) covers [j − u + 1, j], and its count is C(j).
2. The right edge windows mirror this.
3. Both are measured about the same global mean ā, so the split of V_edge is exact.
4. Reflection maps the left edge window ending at j to the right edge window starting at L − j. ∎

**Check** (`r2_exact_checks.py`, C1): 140 exact rational readings on the optima, the homometric pair and Singer cuts, at u from 2 to N − 1. 0 failures.

**Measured** (`r2_eyes.py`, u = √(kN)):
- wall asymmetry (EDGE_L − EDGE_R)/(EDGE_L + EDGE_R): from −0.71 to +0.71;
- median |asymmetry|: optima 0.22, records 0.13, 4,091-mark ruler 0.04, Singer 0.20, shortest windows 0.14, random windows 0.18.

The two walls usually carry different weight. Asymmetry is mirror-odd, so it cannot by itself bound k (section 3.3).

---

## 3. Push and pull: conservation, the triple formula, and parity

### 3.1 Push equals pull on the even average (derived; recognised as a consequence of the blindness theorem)

**Statement.** Σ_t WR(t) = Σ_t WL(t) for every finite set and every u and s.

**Proof.** Take a pair x < y with d = y − x < s.
- Exactly min(d, u) windows hold y without x (x beyond the left wall): t ∈ [max(x + 1, y − u + 1), y].
- Exactly min(d, u) windows hold x without y (y beyond the right wall): t ∈ [x − u + 1, min(x, y − u)].
- All of these windows lie in the range of t. ∎

**Checked:** homometric pair at u = 2…31, and 200 random sets with random u and s. The difference is 0 every time (break, `brk_dual_flow.py`).

**Reading.** Every close pair is crossed once each way. The symmetric even average is blind *because* push and pull balance.

### 3.2 The triple formula for the signed flow (derived; checked)

**Statement.** For every u and s:

 Σ_t a_t·WR(t) = Σ_{z ∈ A} Σ_{x<y, y−x<s} ( min(u − |x − z|, y − max(x, z)) )₊,
 Σ_t a_t·WL(t) = Σ_{z ∈ A} Σ_{y<x, x−y<s} ( min(u − |x − z|, min(x, z) − y) )₊.

Since Σ_t F = 0, the signed sum T3 := Σ_t (a_t − ā)·F_t = Σ_t a_t·WR(t) − Σ_t a_t·WL(t).

**Proof (right side).** Fix marks z, x and y with x < y and y − x < s. Window t contributes when z and x are inside and y is beyond the right wall. Writing m = min(x, z) and M = max(x, z), that means:
- t ≤ m,
- t + u − 1 ≥ M,
- t + u − 1 < y.

The number of such t is min(m, y − u) − (M − u + 1) + 1 = min(u − (M − m), y − M), when positive. The left side is the mirror of this. ∎

**Diagonal (derived).**
- The terms with z = x give min(u, d) on both sides for each pair, so they cancel in T3.
- The terms with z = y vanish on the right side (y − M = 0).

So **T3 is a sum over genuine triples of distinct marks**: two inside, one beyond a wall. This is the three-point positional input that wall 14 of the master record asks for, now with a sign.

**Checks** (C2): 153 cases (optima to 18 marks, the homometric pair, Singer cuts, s = u/2, u, 2u), window-by-window sums equal the triple sums exactly. T3 ≠ 0 in 111 cases and flips sign under reflection in 111 of 111. On the homometric pair T3 separates R from S at 26 of 30 window lengths (break).

### 3.3 Parity: what can enter a bound (derived)

A ruler and its mirror image have the same k and N. Any mirror-odd quantity (T3, the wall asymmetry, the orientation corr(a_t, F_t)) therefore takes opposite values on two sets with the same size, so no inequality "k ≤ f(odd quantity)" can be sharper than with the odd part replaced by its absolute value.

So the dual flow can enter a bound only through **even** combinations: |T3|, T3², Σ F², push × pull Σ WL·WR, and the two books. The signed flow does give a genuine inequality (derived by Cauchy–Schwarz):

 V ≥ T3² / Σ_t F_t².

It certifies the fraction corr(a, F)² of the window variance. Measured |corr(a, F)| at u = √(kN):

| Family | Median |corr(a, F)| |
|---|---|
| records | 0.039 |
| optima | 0.164 |
| 4,091-mark ruler | 0.017 |
| matched random | 0.025–0.066 |

So it certifies at most a few percent of V. **Failed this way**, as the parity argument predicts.

---

## 4. The even dual quantities and the two books

### 4.1 Definitions and orders (derived)

| Quantity per window | Order in the marks | Blind on the homometric pair? |
|---|---|---|
| WL + WR (plain wall weight) | 2 | yes, on its even average (blindness theorem) |
| F² = (WR − WL)² | up to 4 | no: 20/30 (s = u/2), 25/30 (s = u) |
| WL·WR (push × pull) | up to 4 | no: 19/30, 18/30 |
| E_minus = ‖[K,Kᵀ]‖²/8, K = Π D (1 − Π) + (1 − Π) D Π | up to 4 | no: 26/30 at s = u |
| E_plus = ‖K² − Kᵀ²‖²/8 | up to 4 | no: 19/30 at s = u |

### 4.2 The books (derived)

**Fixed budget.** Write K = H_K + A_K, with H_K = (K + Kᵀ)/2 and A_K = (K − Kᵀ)/2. Then:
- [K, Kᵀ] = −2[H_K, A_K];
- K² − Kᵀ² = 2(H_K A_K + A_K H_K);
- by the parallelogram law, E_minus + E_plus = ‖H_K A_K‖² + ‖A_K H_K‖².

This is atlas B184's fixed budget, checked on every window to 4×10⁻¹⁶.

**Plus book empty at short reach.** At s ≤ u/2, K² = 0, so E_plus ≡ 0 and the whole budget sits in E_minus.
- A directed two-step path inside → outside → inside would need an outside mark strictly between two inside marks, which is impossible for an interval.
- A path outside → inside → outside would need z − x ≥ u + 1 while z − x < 2s ≤ u.

So E_plus measures **through-flow**: a mark beyond each wall, joined through the inside. It exists only when the reach crosses the whole bubble.

### 4.3 The single inequality each would feed, and how it measured

For any even per-window quantity G, Cauchy–Schwarz gives V ≥ Cov(a, G)²/Var(G) = ρ²·V. Inserted into the ledger, this gives E ≤ BOUND − LAG − (T/u²)·ρ²·V.

For a bound, G needs a Sidon-provable lower bound on |Cov(a, G)| and an upper bound on Var(G). It moves the exponent only if ρ² → 1 − O(N^(ε−1/2)) at u = √N; otherwise it changes at most the constant.

**Measured median ρ² at u = √(kN), reach s = u (`r2_eyes.py`, `r2_population.py`):**

| Family | F² | push × pull | E_minus | E_plus | plus share |
|---|---|---|---|---|---|
| optima (23) | 0.01 | 0.07 | 0.16 | 0.01 | 0.15 |
| matched random (optima) | 0.04 | 0.19 | 0.22 | 0.08 | 0.12 |
| records (141) | 0.01 | 0.37 | 0.43 | 0.16 | 0.22 |
| matched random (records) | 0.01 | 0.51 | 0.52 | 0.36 | 0.22 |
| 4,091-mark ruler | 0.04 | 0.54 | 0.53 | 0.34 | 0.24 |
| matched random (4,091) | 0.02 | 0.56 | 0.58 | 0.39 | 0.24 |
| Singer (36) | 0.08 | 0.44 | 0.46 | 0.26 | 0.19 |
| shortest windows (12) | 0.08 | 0.36 | 0.44 | 0.18 | 0.19 |
| random windows (12) | 0.10 | 0.49 | 0.50 | 0.33 | 0.19 |
| populations 6–11 marks (real/random) | 0.01–0.04 / 0.04–0.12 | 0.01–0.03 / 0.06–0.22 | 0.03–0.07 / 0.14–0.34 | 0.03–0.05 / 0.03–0.09 | 0.08–0.11 / 0.08–0.10 |

**Reading (measured, failed this way).** On every family the Sidon sets read a *lower* witness efficiency than matched random sets. A Sidon set has less window variance, and its wall quantities track that variance less well. The plus share is a density reading: equal on real and random sets, and rising with ā. No even dual quantity is a Sidon-specific lever.

---

## 5. Back-reaction: the exact walk recursion

### 5.1 Definition and expansion (derived)

State on the marks, graded by depth ℓ = 0, …, D:

 w^(ℓ)_{t+1} = P_{t+1}( w^(ℓ)_t + β·H w^(ℓ−1)_t ),  and a mark entering the window gets w^(0) = 1.

Here H is the symmetric reach-s kernel and P_{t+1} keeps only marks inside I_{t+1}.

**Expansion.** Unrolling the recursion: w^(ℓ)_t(x) = β^ℓ × (the number of time-ordered walks of ℓ steps that end at x), where each step joins two marks within reach, the walk starts at a mark when it enters, and every mark visited was inside the moving window at the time of the step.

**Readouts** (both linear in the state, so their sums over t are exact walk counts of order ℓ + 2 in the marks):
- push R^(ℓ)(t) = Σ_{x inside} w^(ℓ)(x)·#(marks beyond the right wall within reach of x);
- pull L^(ℓ)(t) = the same with the left wall.

**Event-driven computation (derived).** Between membership changes the update is (I + βH_inside)^n with fixed readout vectors. Its sum over a quiet stretch of m windows is closed-form because Σ_{n<m} C(n, r) = C(m, r + 1). The runtime grows with 2k events instead of N steps, which reaches the 4,091-mark ruler (N ≈ 16.6 million).

**Choices made in the measurements:**
- D = ⌈ln k⌉, the "logarithmic order" of wall 14: 2 at 6 marks, 9 at 4,091;
- reach s = u;
- β = 1/(u·ā), so a mark that stays the whole window gains about a factor e.

### 5.2 Checks (derived by exact computation)

- **C4:** the event-driven code equals the slow step-by-step code in exact fractions, at every depth, push and pull: 24 of 24 cases (homometric pair and the 8- and 10-mark optima, u = 4, 7, 12, s = u/2 and u).
- **C5:** on the homometric pair (s = u, β = 1/u, u = 2…31):
  - depth 0 is blind (0/30), since it is the plain pair count;
  - depths 1 to 4 separate R from S at 26/30, for push + pull, push − pull, and forward + backward slides.
- **Depth-0 orientation** is exactly 0 on every data set (push = pull, section 3.1).

### 5.3 The memory arrow (derived for featureless density; measured everywhere)

**Derivation (heuristic, not a theorem).** Take uniform density, reach s = u, interior windows and large ā.
1. A mark at position p from the left wall has been inside for τ = u − p steps.
2. Every other inside mark is within reach, so w^(1)(x) ≈ βā·τ.
3. Deeper levels likewise grow like τ times a quantity common to all marks.
4. The push readout weights marks by their distance p to the right-wall shell; the pull readout by u − p.
5. So R ∝ ∫(u − p)·p dp = u³/6 and L ∝ ∫(u − p)² dp = u³/3.

The orientation O_ℓ = (ΣR − ΣL)/(ΣR + ΣL) is therefore −1/3 at every depth ℓ ≥ 1, and 0 at depth 0. Small-ā and edge effects push it toward −1/2.

**Measured** (`r2_feedback_eyes.py`; median depth-1 orientation, forward slide, with the backward slide = forward slide of the mirror image in brackets):

| Family | Median O_1 (backward) |
|---|---|
| 4,091-mark ruler | −0.337 (−0.337); depths 1–9: −0.337 to −0.348 |
| records | −0.344 (−0.343) |
| Singer | −0.372 (−0.369) |
| Bose | −0.367 (−0.373) |
| optima | −0.381 (−0.377) |
| shortest windows | −0.392 (−0.383) |
| matched random | −0.339 to −0.409 |
| populations 6–11 marks | real −0.43 to −0.52, random −0.45 to −0.51 |

**Reading.** Back-reaction gives the slide an arrow: the trailing wall (the wall that has fed the bubble longest) always outweighs the leading wall, by the derived −1/3. It is the same forward and backward and the same on random sets. **A universal law of the feedback, blind to the Sidon property at leading order.** In Jeromie's terms, the dual nature is real and exact (push = pull without memory, the −1/3 arrow with memory). But both books balance the same way on every set, so neither alone sees the Sidon property; only the deviation from −1/3 could.

**Witness** (even feedback readout E_fb = Σ_ℓ (R + L)^(ℓ)), median ρ²:

| Family | Real | Matched random |
|---|---|---|
| records | 0.39 (max 0.53) | 0.49 |
| optima | 0.13 | 0.25 |
| Singer | 0.43 | 0.47 |
| shortest windows | 0.30 | 0.38 |
| 4,091-mark ruler | 0.54 | 0.52 |
| populations | 0.01–0.07 | 0.12–0.32 |

**Failed this way** as a variance witness; same pattern as section 4.

---

## 6. Push and pull at the two ends

### 6.1 The shortest-window end law (derived; checked)

**Statement.** Let W = s_i, …, s_{i+k'−1} be a shortest window holding k' consecutive marks of a cyclic set. Then for every j:
- **right wall:** s_{i+k'−1+j} − s_{i+k'−1} ≥ s_{i+j} − s_i. The j gaps pushed in from beyond the right wall outweigh the first j gaps inside the left wall.
- **left wall:** s_i − s_{i−j} ≥ s_{i+k'−1} − s_{i+k'−1−j}.

**Proof.** Shift the window by j each way. Its span cannot drop below the minimum, and the shared middle cancels. ∎ (Recognised: this is the scan-statistic minimality condition.)

**Checked** (`r2_ends.py`): 11,680 inequalities (Singer q = 31, 61, 101, 40 dilates each, k' = 0.5, 0.8, 0.95 of the marks), 0 violations.

**Consequence (measured).** Mean of the two inside end gaps over the mean gap:
- shortest windows: median 0.60 (mean 0.69);
- random windows of the same sets: median 0.89 (mean 1.00).

Across the data sets at u = √(kN), the mean of the two outermost gaps over the mean gap (and of the outer three):

| Family | Outermost | Outer three |
|---|---|---|
| records | 0.46 | 0.67 |
| shortest windows | 0.49 | 0.73 |
| optima | 0.42 | 0.79 |
| 4,091-mark ruler | 0.29 | 0.65 |
| Singer largest-gap cuts | 0.86 | 0.97 |
| random windows | 1.12 | 1.11 |
| matched random sets | 0.52–1.44 | 0.82–1.17 |

The record rulers' ends are what the shortest-window selection produces.

### 6.2 The record event law (derived; checked)

**Statement.** Suppose ruler k is k consecutive marks of ruler k + 1, up to translation and reflection, so one mark was added at one end with gap g_new. Then

 E_{k+1} − E_k = 2k + 1 − g_new.

**Proof.** (k + 1)² − k² = 2k + 1, and N_{k+1} − N_k = g_new. ∎

**Checked:** 38 of 38 nested consecutive pairs in the record file. 38 of the 102 consecutive pairs are nested; the rest come from different windows or constructions.

**Read before and after each excess-record event** (the first k at which k − ⌊√N⌋ reaches a new value). In each case the step is from ruler k − 1 to ruler k:

| Record k (excess) | Step into the record | g_new/(2k − 1) | Change in E |
|---|---|---|---|
| 54 (6) | mark added at the right end | 0.24 | +81 |
| 89 (7) | right | 0.19 | +144 |
| 179 (9) | left | 0.36 | +230 |
| 293 (10) | left | 0.24 | +443 |
| 361 (11) | right | 0.17 | +601 |
| 538 (12) | right | 0.36 | +687 |
| 606 (13) | left | 0.17 | +1,004 |
| 833 (14) | right | 0.18 | +1,359 |
| 1,601 (16) | left | 0.54 | +1,470 |
| 2,046 (17) | right | 0.08 | +3,767 |
| 29, 138, 1,312 | ruler k − 1 is a different window | — | — |

Over all nested steps the median is 0.59, and 66% of steps lower g_new below 2k + 1.

**Reading.** The boundary push-back that round 1 saw (slack moving from LAG to EDGE at a record) is exactly a short new end gap: on average about a fifth of the 2k + 1 a step can afford. It adds to the outer wall's weight by construction (section 2). Which end receives the mark alternates: 5 right, 5 left among the events above.

### 6.3 The Sidon end lemma: a proved floor for each wall (derived; checked)

**Statement.** For every Sidon set and every u ≤ N:

 EDGE_L ≥ (T/u²) Σ_{j=0}^{u−2} (ā − h(j+1))₊²,

where h(n) is the size of the largest Sidon set in n consecutive integers. The same holds for EDGE_R.

Here h is exact from the optimal ruler lengths for n ≤ 586, and Lindström's bound h(n) < √n + n^(1/4) + 1 above that. To leading order, when ā → ∞ and ā² ≤ u, the bound is k⁴u²/(6T³) per wall: √N/6 per wall at u = N^(3/4).

**Proof.**
1. The left edge window ending at j holds A ∩ [0, j], which is a Sidon set in j + 1 integers, so C(j) ≤ h(j + 1).
2. Each term (C(j) − ā)² is therefore at least (ā − h(j + 1))₊².
3. Leading order: replace h(n) by √n and use Σ_{j < ā²} (ā − √j)² ≈ ā⁴/6, with ā = ku/T. ∎

**Checks:**
- `r2_endlemma_all.py`: 639 readings (all optima, all 141 records, the 4,091-mark ruler, Singer and Bose; u = N^(3/4)/2, N^(3/4), 2N^(3/4)). 0 violations; the smallest wall/bound ratio is 2.02.
- **Teeth** (`r2_endlemma_teeth.py`, `r2_exact_checks.py` C3): non-Sidon sets with packed ends fall below the bound (2 of 3 built examples, and 5 of 300 random dense-end sets). So the lemma really uses the Sidon property.

**Size.** Twice the bound is at most 0.084·u (0.01–0.95 √N). It proves "the outer wall cannot be emptied" at order √N, which adds O(1) to the excess. It is far below the θ₀·u that Conjecture 2 needs.

---

## 7. Conjecture 2, repaired, and what was learnt about its mechanism

**Conjecture 2 (repaired statement; conjecture grade).** There are θ₀ > 0, c₀ < 0.9428 and η > 0 such that every Sidon set with c ≥ c₀ satisfies

 EDGE(u) + LAG(u) ≥ θ₀·u − O(N^(1/2)) for all u ∈ [N^(3/4−η), N^(3/4+η)].

It buys a constant of at most √(1 − θ₀) on N^(1/4) (beating 0.9428 needs θ₀ > 0.111). The restriction c ≥ c₀ is harmless, because sets below the target constant need no bound. The range removes the vacuous low end (u ≈ √N) found in the break.

**Evidence** (measured; floor of (EDGE + LAG)/u over u ∈ {N^(3/4)/2, N^(3/4), √(kN), 2N^(3/4)} on sets with c ≥ 0.5):

| Family | Floor |
|---|---|
| optima | 0.255 |
| records | 0.193 (at N^(3/4)/2), 0.288 (from N^(3/4) up) |
| Singer dilates | 0.281 |
| Bose | 0.499 |
| populations 6–11 marks (`r2_population.py`) | 0.233–0.371 |
| Singer family scan in the break (all c) | 0.31–0.36 at N^(3/4) |
| 4,091-mark ruler (c = 0.29, outside the c ≥ 0.5 class) | 0.82 |

**Proved part.** EDGE ≥ 2 × the end-lemma bound, which is ≤ 0.084·u on all data. The gap between 0.084 and the measured 0.19–0.29 is the open part.

**Mechanism, corrected from my break.** In the break I wrote that EDGE and LAG trade off through end packing. Building the packed-end example shows the trade is instead **EDGE against INTERIOR**:
- packing ā marks at an end and leaving a hole of length u behind them empties EDGE_L almost completely;
- the windows that sit over the hole then fall far below ā, so INTERIOR pays;
- the short lags inside the packed block are all used, so LAG does not pay.

So a counterexample to Conjecture 2 would be a near-extremal Sidon set with dense Sidon blocks at both ends followed by holes. Whether such a set can keep c ≥ c₀ is the sharp question. **Untested**: I did not construct or search for one this round. It is the first target for the next break.

---

## 8. The short-lag lemma, with a proof attempt

**Short-lag lemma (conjecture).** Every Sidon set with k ≥ √N has LAG(⌈√N⌉) = O(N^(1/2+ε)), i.e. the weighted count of unused lags below √N is small.

With it, Conjecture 1 (no hyperuniform near-extremal Sidon sets) becomes *equivalent* to Erdős 30 at u = √N (break, section 4).

**Proved for the constructions (derived).** For a perfect difference set mod v cut at a gap g (so N = v − g + 1), every lag d < g is used linearly:
- the residue d is used exactly once, as a linear d or as a linear v − d;
- v − d > N − 1, so it must be the linear d.

So LAG(u) = 0 for every u ≤ g. Cut at its largest gap, g ≥ v/(q + 1) ≥ √N, so LAG(√N) = 0. Bose cuts behave the same way below the multiples of q + 1, which all exceed √N. Measured LAG(√N) = 0 on all 48 Singer and Bose dilates.

**Proof attempt for general sets (derived steps, failed this way)** (`r2_shortlag.py`):
1. From Theorem A with V ≥ 0: 2Δ(U) ≤ kU + U(U − 1) − k²U²/(N + U − 1) for every U.
2. (u − d)₊ ≤ (u/U)(U − d)₊ for u ≤ U, so Δ(u) ≤ (u/U)·Δ(U).
3. Hence LAG(u) ≤ (2T_u/(uU))·Δ(U). Optimise over U ≥ u.

Steps 1 and 2 hold in all 2,261 readings on all data, as they must. But the best bound at u = √N is **0.37–0.94·N**:

| Family | Best bound / N (median) |
|---|---|
| optima | 0.52 |
| records | 0.74 |
| 4,091-mark ruler | 0.92 |
| Singer | 0.90 |
| Bose | 0.94 |

The measured LAG(√N)/N is at most 0.034 (records) and 0.0004 (4,091-mark ruler).

**The obstruction (derived).** At u = √N the diagonal term kU of the second moment is the whole budget, so variance positivity leaves room for LAG ≈ N. A proof needs third-order input. Theorem D at r = 3 is the natural next tool: Σ_t C(a_t, 3) weights each pair by its rank gap. This round did not test it.

**Prior art.** Searched (Erdős–Sárközy–Sós "On sum sets of Sidon sets I", Eberhard–Manners, Carter–O'Bryant–Tao section 7, general searches). No statement of a short-lag lemma was found. Erdős–Sárközy–Sós study gaps in 2A, a different object. That is a statement about this search, not a novelty claim.

---

## 9. Where the door is now

1. The dual flow is exact. Its even average is balanced by conservation, and its leading memory term (−1/3) is universal, so the Sidon information is in the **deviations**: T3 and the depth ≥ 1 walk counts minus their featureless values. Both are positional of order 3 and up (sections 3.2 and 5.1).
2. The Sidon-specific, positional facts proved this round all sit at the **outer wall**: the end lemma, the end law, the record event law. The proved floor (order √N) is a factor of about u/√N below what the constant needs.
3. The two missing lemmas are named and attacked: the short-lag lemma (needs third order) and the outer-wall floor at the Erdős–Turán scale. In the end-packing picture they are the same lemma — a near-extremal Sidon set cannot pack its ends without paying in short lags or interior windows.

**Mapping onto the atlas** (cards read: B183–B194, B201–B212):

| Card | How it lands here |
|---|---|
| B184 (fixed budget, signed trace form) | Book budget identity, checked to 4×10⁻¹⁶ |
| B183 (the opposite, anti-parallel energy) and B192 (the opposite has a gap only with odd cycles) | E_plus ≡ 0 at reach ≤ u/2 is the empty opposite of an interval: no outside → inside → outside path |
| B191 (a constant is invisible to one book, counted by the other) | Depth 0 blind, depth ≥ 1 separating |
| B193 (on an odd ring the two books take turns) | The forward and backward slides give the same −1/3 arrow |
| B208–B209 (offset speed limit) | Not re-used; the round-1 discrete form stands with the break's repairs |
| B212 (m_cross) | WL and WR are the cross terms at each wall |
| B204, B5 (boundary sets the sign; no boundary, no list) | The end law and the record event law |

---

## 10. Run suggestion for Open Math (a suggestion; Jeromie decides)

**Calibration first.** Reproduce four numbers:
1. homometric pair, s = u, β = 1/u, u = 12: depth-1 push + pull separates R from S;
2. record 606 at u = √(kN): depth-1 orientation −0.343;
3. Sidon end lemma on record 2,046 at u = N^(3/4): bound per wall 231.4;
4. record event law at k = 2,046: g_new/(2k − 1) = 0.08, change in E = +3,767.

**Run A (Conjecture 2, the packed-end search).** For q up to 500 (Singer and Bose, every dilate), take every window of k' consecutive marks with k' ≥ 0.9(q + 1). Record (EDGE + LAG)/u, INTERIOR/u and c at u = N^(3/4), and post the minimum of (EDGE + LAG)/u per q among windows with c ≥ 0.5. Eye (not a kill line): does the floor fall with q, and does the set that attains it have packed ends with holes behind them?

**Run B (third-order short lags).** For the same sets plus every enumerated ruler with 12–14 marks, record Σ_t C(a_t, 3) at u = √N against the Poisson and hypergeometric values, and LAG(√N). Post whether the third moment's deficit tracks LAG.

**Run C (deviation from the memory arrow).** For all 40,174 Rokicki–Dogon rulers, record the depth-1 to depth-⌈ln k⌉ orientation minus −1/3, and T3/(k·u²), each against one matched random set. Post the distributions and the rulers in the tails.

**Outputs.** One CSV per run (set label, k, N, u, every reading), plus the minimum and maximum rows.

---

## 11. Files

| File | What it does |
|---|---|
| `r2_lib.py` | Data loaders (optima, records, 4,091-mark ruler, Singer, Bose), nulls (matched random, mirror, shortest and random windows), two-wall ledger, exact Sidon maxima h(n), end-lemma bound, triple sums, window series with the books, feedback walk recursion (event-driven, plus the slow exact reference) |
| `r2_exact_checks.py` → `.log`, `_out.json` | C1 two-wall ledger, C2 triple formula and mirror flip, C3 end lemma, C4 feedback code equality, C5 homometric separation by depth |
| `r2_endlemma_teeth.py`, `r2_endlemma_all.py` → `.log` | End lemma: non-Sidon violations; all Sidon data |
| `r2_eyes.py` → `r2_eyes_*.log`, `r2_eyes_out_*.json` | Every eye on every data set with matched random and mirror nulls, shortest and random windows |
| `r2_feedback_eyes.py` → `r2_feedback_*.log`, `r2_feedback_out_*.json` | Feedback orientation by depth, forward and backward, witness ρ², with matched random nulls |
| `r2_population.py` → `.log`, `_out.json` | All eyes on the enumerated 6–11-mark populations against random |
| `r2_ends.py` → `.log`, `_out.json` | Shortest-window end law, end-gap ratios, record event law and the event table |
| `r2_shortlag.py` → `.log`, `_out.json` | Short-lag proof attempt: inequalities checked, best bound against measured |

**Coverage (honest).**
- The books and feedback series use at most 800 and 500 sampled windows per set; full sums are exact only where stated (the triple formula, the feedback per-depth sums).
- Matched random sets are one draw per set.
- Singer and Bose are prime q only.
- The populations use up to 400 rulers per size.
- No packed-end Sidon construction was attempted.

---

## WHAT A BREAKER SHOULD ATTACK FIRST

1. **The memory arrow.** I derived −1/3 for featureless density with a heuristic (residence time ∝ distance from the right wall, all marks within reach). Re-derive it properly, including the edge windows and the depth ≥ 2 corrections. Check whether a Sidon set's deviation from −1/3 is just a function of k, N and end density. If it is, the feedback carries nothing positional beyond the ends.
2. **Conjecture 2's packed-end counterexample** (section 7). Build a Sidon set with dense Sidon blocks at both ends and holes of length about u behind them, keeping c ≥ 0.5. Joining a Singer set's dense window to Singer pieces at the ends is one route. If EDGE + LAG falls below 0.1·u, the repaired conjecture fails this way.
3. **The witness verdict (section 4.3).** All ρ² are on sampled windows (≤ 800 per set) at one window length (u = √(kN)) and one reach (s = u). Try other u and s, a centered and normalised version of each quantity, and combinations (a linear fit of a_t on all four even quantities at once). A combination with ρ² near 1 that is not a function of a_t would overturn "failed this way".
4. **The end lemma's leading constant.** I claim k⁴u²/(6T³) per wall to leading order. Check the regime condition ā² ≤ u (at u = 2N^(3/4) it holds; near N it does not), and whether a sharper bound follows from requiring both ends to be Sidon *together* (the joint end set must also be Sidon, which my bound ignores). That is the obvious way to raise the floor.
5. **The record event law** is an identity. Its content is the distribution of g_new at events. Is "events have short end gaps" more than the definition of an event (the excess floor must rise)? Build the null: random nested walks with the same gap distribution, and compare.
6. **The short-lag lemma for constructions.** I proved LAG(u) = 0 for u ≤ g on Singer cuts. Check the Bose claim (lags that are multiples of q + 1 are never used, so LAG(√N) = 0 requires √N < q + 1) on prime powers and on Ruzsa sets, where unused residue classes may sit below √N.
7. **The triple formula as stated** counts windows with t over all integers. Recheck that every contributing window lies in t ∈ [−(u − 1), N − 1] when s > u: the y beyond the wall may sit up to s − 1 past it, but t is fixed by x and z, so I believe it does.
8. **Data provenance.** The 4,091-mark ruler comes from the FALSE-side round-1 eye. I re-checked it as Sidon with N = 16,583,410 and nothing more.
