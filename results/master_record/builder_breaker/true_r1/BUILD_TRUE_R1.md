# Erdős Problem 30, TRUE side, round 1 — the weight across the bubble wall

**Jeromie Beasley** · builder's record, round 1 · 1 December 2026
Idea under test: Jeromie Beasley's *weight across the bubble wall* (from *The Weight Between*, coupling energy E_B = ‖P H (1 − P)‖², and *The Offset Speed Limit*, |τ̇| ≤ 2√(E_B S); atlas cards B208–B212).
Built and measured by Claude (builder seat). A breaker attacks this next; then the seats swap.

Grades used on every claim: **derived** (proved here, step by step), **measured** (computed on the data, not proved for all sizes), **recognised** (already in the literature or in the team record), **conjecture** (stated, not proved), **failed this way** (an attempt that did not work in the stated setup; the idea stays open in other setups).

All scripts are in `/home/claude/bb/true_r1/`, each carries a `# SCRIPT:` line, and each can be re-run as is (Python 3 with numpy only). Raw outputs are the `*_out.json` files beside them.

---

## 0. The result in one page

1. **The Erdős–Turán slack, split by where it sits (derived, exact).** For every Sidon set A in {0,…,N−1} with k marks and every window length u,

   k² − N = BOUND(u) − EDGE(u) − LAG(u) − INTERIOR(u),

   where BOUND(u) is exactly the Erdős–Turán / Lindström bound, EDGE is the variance carried by the windows that stick out past an end of the ruler (the *outer wall*), LAG is the weight of short lags that are never used, and INTERIOR is the variance of the windows fully inside (the *interior bubble walls*). The identity was checked in exact rational arithmetic on all 1,267 readings (every data set, seven window lengths each). The whole N^(1/4) error of Erdős–Turán is EDGE + LAG + INTERIOR, which their proof throws away.

2. **The plain wall weight is blind (derived).** Every wall statistic that is quadratic in the marks and averaged evenly over all window positions — the plain cross-wall pair count ‖P H (1 − P)‖² with P the coordinate projector, the inner-wall count, the nested-bubble count, phase-turned quadratic versions, and the window variance itself — is a function of the difference multiset alone. On the homometric pair {0,2,7,18,22,31} / {0,2,15,20,24,31} all of them read identically at all 30 window lengths (exact). They sit inside the recorded pair-count and Fejér walls.

3. **The positional versions are not blind (derived and measured).** Three things separate the homometric pair: (a) the split of the variance into EDGE versus INTERIOR (16 of 30 window lengths); (b) Jeromie's wall weight with the *rank-one bubble state* (the uniform state on the marks inside the bubble), whose expansion is a count of triples — one mark outside the wall, two inside within reach (26 of 30); (c) the phase-turned rank-one wall weight (26 of 30).

4. **Higher window moments are exactly "which labels sit at which separations" (derived).** Σ_t C(a_t, r) = Σ over mark pairs i < j with lag d < u of (u − d)·C(j − i − 1, r − 2). Checked in 144 of 144 cases, r = 2…5. So the "lemma tying which mark labels sit at which separations" asked for by Open Math is precisely a statement about window moments of order 3 and up. Order 2 is the pair-count wall; order 3 is the first positional order.

5. **The measured split (measured).** At the window length Erdős–Turán uses (u ≈ √(kN) ≈ N^(3/4)), the slack on the 23 exact optimal rulers (6–28 marks) and the 141 record rulers (29–3,792 marks) is: EDGE 23–81%, LAG 0–58%, INTERIOR 18–59%. The outer wall (the two ends of the ruler) carries a quarter to four fifths of the Erdős–Turán loss. At u = √N the INTERIOR piece carries 64–100%.

6. **The cross-wall weight is a poor witness of the slack (measured, failed this way).** Used as a test function in a reverse Cauchy–Schwarz step, a wall weight W can certify at most the fraction ρ² of the variance, ρ = correlation between the window count and W along the slide. Median ρ² per data family at u ≈ N^(3/4): plain cross-wall 0.01–0.33, rank-one 0.03–0.26, outside-only rank-one 0.00–0.13, phase-turned 0.02–0.53; no genuine cross-wall reading anywhere above 0.59. Only the inner-wall and nested-bubble weights reach 0.76–0.93, and they do so because they are nearly functions of the window count itself (circular). In this form the weight across the wall cannot move the exponent; the most it could buy is part of the constant.

7. **Why no single-scale window argument can move the exponent by itself (derived).** Because item 1 is an identity, any proof through it at one window length is exactly a lower bound on EDGE + LAG + INTERIOR that does not already assume the answer. At u = √N, Erdős 30 TRUE is *equivalent* to the interior window counts being Poisson-dispersed up to a factor N^ε in the defect: 1 − F_int(√N) ≤ N^(ε − 1/2), F_int = variance / mean of the interior counts. In words: **near-extremal Sidon sets must not be hyperuniform** (must not be more regular than random) at scales just above the mean spacing. The data agree with the identity to the third digit (it is an identity), so this reading carries no extra evidence; what it gives is the exact shape of the missing lemma.

8. **The outer wall is where optimal rulers win (measured; matches a remark of Carter–O'Bryant–Tao 2026).** In the label-space form of the same argument (the original 1941 Erdős–Turán sum over spans of rank ≤ m), the slack splits into END MASS (how far the first and last j marks sit from the ends) and HOLES (how far the spans sit above 1, 2, …). The end mass of optimal and record rulers is 18–96% of what a uniform spread would give: real rulers are crowded at their ends. Carter, O'Bryant and Tao write that "extremely high-quality Sidon sets ought to be significantly denser near their ends than in the middle" and leave it open. This is Jeromie's "the tail controls the tip" read literally: the tails of the ruler hold the slack the 1941 proof does not see.

9. **The opposite tries.** Inner wall and nested bubbles (failed this way: circular); phase-turned Singer dilates (measured: across all 220 and 768 dilate classes at q = 31 and 61, the ruler's quality E correlates −0.71 / −0.61 with LAG share and −0.55 / −0.48 with the interior Fano factor, +0.45 / +0.36 with EDGE share); the regularity pigeonhole (derived: a Sidon set whose rank spans stay within β mean gaps of a lattice has excess ≤ √(β/2)·N^(1/4) + O(1), beating the Erdős–Turán constant when β < 2 — measured β is 1.6–2.9 on the optimal rulers with 19–28 marks and 2.5–22 on records, and on every real set with 19 or more marks the bound it certifies sits above Erdős–Turán; the robust version with only a variance bound gives N^(3/8), failed this way).

10. **The offset speed limit holds on bubble states (derived and measured).** Discrete form: |Δτ| ≤ sin(2θ)·√E_B + sin²θ·(λ_max − λ_min) for each slide step, θ the Fubini–Study angle between consecutive bubble states. 5,351 steps on 84 set/window pairs: no violations, maximum ratio 1.000 (the bound is reached).

**No exponent moved.** What this round delivers: the exact ledger and its measured split; a proof that the plain wall weight is blind and that the rank-one wall weight is the first positional version; the identity that turns "labels at separations" into window moments; two precise conjectures with what each would buy (section 7); and the measured weakness of the cross-wall witness.

---

## 1. Setting and notation (plain words)

- A = {a_1 < a_2 < … < a_k} is a Sidon set (Golomb ruler), shifted so a_1 = 0 and a_k = L. The ruler fits in N = L + 1 consecutive integers. E = k² − N is the *excess in k²*; the usual excess k − √N is about E / (2√N). c = (k − √N)/N^(1/4) is the constant on the quarter power.
- A *bubble* (window) of length u at position t is I_t = {t, t+1, …, t+u−1}. We use every t from −(u−1) to N−1, so T = N + u − 1 windows; every mark lies in exactly u of them.
- a_t = |A ∩ I_t| is the bubble count, ā = ku/T its mean, V(u) = Σ_t (a_t − ā)² the bubble variance.
- r(d) ∈ {0, 1} says whether lag d is used (Sidon: at most once). P(u) = Σ_{d<u} (u − d) r(d) is the weighted count of used short lags, Δ(u) = Σ_{d<u} (u − d)(1 − r(d)) the weighted count of unused ones; P + Δ = u(u − 1)/2.
- *Interior* windows: those fully inside {0,…,N−1} (t from 0 to N − u; there are N − u + 1). *Edge* windows: the other 2(u − 1), which stick out past an end.
- F_int(u) = (variance of the interior counts about their own mean) / (their mean): the Fano factor. A uniformly random k-subset gives about F_hyp = (1 − u/N)(N − k)/(N − 1) ≈ 1 (Poisson-like). F_int < 1 means more regular than random (sub-Poisson, "hyperuniform" in physics language).

---

## 2. Where the quarter power lives: the exact ledger (Theorem A)

**Step 1 (derived).** Each mark lies in u windows: Σ_t a_t = ku.

**Step 2 (derived).** A pair of marks at lag d < u lies together in u − d windows, a pair at lag ≥ u in none: Σ_t a_t² = ku + 2P(u). (Exactly the pair identity of Erdős–Turán and Lindström; checked in the script on every reading.)

**Step 3 (derived).** V = Σ a_t² − (ku)²/T. Insert step 2 and P = u(u−1)/2 − Δ:
 k²u²/T = ku + u(u − 1) − 2Δ − V.

**Step 4 (derived).** Multiply by T/u² and subtract N:
 k² − N = [ (u−1)²/u − N/u + kT/u ] − 2TΔ/u² − TV/u².

**Step 5 (derived).** Split V into the edge and interior windows, both measured about the global mean ā (so V = V_edge + V_int exactly):

 **E = BOUND(u) − EDGE(u) − LAG(u) − INTERIOR(u)**,
 BOUND(u) = (u−1)²/u − N/u + kT/u,  EDGE = T·V_edge/u²,  LAG = 2TΔ/u²,  INTERIOR = T·V_int/u².

**Step 6 (recognised).** Dropping the three non-negative pieces gives k² ≤ T(k + u − 1)/u, which at u ≈ N^(3/4) is k ≤ √N + N^(1/4) + O(1): the Erdős–Turán / Lindström bound. So the entire N^(1/4) term is the discarded EDGE + LAG + INTERIOR.

**Check (measured):** `eye_ledger.py` asserts the identity in exact rational arithmetic on 1,267 readings: 23 exact optimal rulers (6–28 marks; the 21-mark ruler 0 2 24 56 77 82 83 95 129 144 179 186 195 255 265 285 293 296 310 329 333 added, lengths checked against A003022), 141 record rulers 29–3,792 marks from `record_witnesses.txt` (each re-checked as Sidon here), Singer cuts and one dilate each for q = 31, 61, 101, 151, 199, Bose cuts q = 31, 61, 101, Welch–Costas lifts p = 31, 61, 101; seven window lengths each (√N, ¼, ½, 1, 2, 4 × N^(3/4), and √(kN)). Zero failures.

### 2a. Fano form, and a warning (derived)

Writing V = F·ku (F the overall Fano factor), step 4 reads
 k² = T(u − 1)/u + kT(1 − F)/u − 2TΔ/u².
Erdős–Turán uses F ≥ 0. If F were ≥ 1 − θ, the bound would improve to k² ≤ N + u + θkN/u, i.e. excess ≤ √θ·N^(1/4).

**Warning:** for a given set this is an identity, so F is *determined* by k, N and Δ. Measuring F only re-reads E. For example, at u = √N the identity gives 1 − F_int ≈ E/N, so (1 − F_int)/(u/N) ≈ E/√N ≈ twice the excess: measured 4–6 on the optimal rulers, rising to 35 on the 3,792-mark record ruler, 2.7–8.4 on Singer cuts — exactly the excess, as it must be. Readings of F are useful only for *where* the slack sits (edge or interior, scale by scale), never as independent evidence about the size of k.

### 2b. What Erdős 30 TRUE would need from the ledger (derived)

Because Theorem A is an identity, a proof of h(N) ≤ √N + O(N^ε) through it is exactly a lower bound
 EDGE(u) + LAG(u) + INTERIOR(u) ≥ BOUND(u) − O(N^(1/2 + 2ε)) at some u.
- At u = √N (mean count about 1): BOUND ≈ N, and the need is INTERIOR ≥ N − O(N^(1/2+2ε)), i.e. **1 − F_int(√N) = O(N^(2ε − 1/2))**: the bubble counts at the mean-spacing scale must be Poisson-dispersed up to the finite-population correction. (A random set has 1 − F ≈ u/N + k/N ≈ 2N^(−1/2).)
- At u = N^(1−δ): BOUND ≈ u + kN^δ, and the need is **EDGE + LAG ≥ u − O(N^(1/2+δ))** (interior can be dropped): the outer wall plus unused lags must cancel the "+u" of the window overhead almost exactly.

Heuristic (derived for a set of uniform density with uncorrelated lag use; not a theorem): EDGE ≈ 2u/3 (the edge windows ramp from 0 to ā) and LAG ≈ u/3 (lag d unused with chance about d/N), so EDGE + LAG ≈ u to leading order for "featureless" sets. Measured (section 5.1): (EDGE + LAG)/u = 0.26–0.60 (optimal) and 0.30–0.84 (records) at u = √(kN). They beat the featureless shape at the outer wall: their ends are crowded (section 5.6).

---

## 3. The weight across the wall: definitions, the blindness theorem, the first positional order

### 3.1 Variants (all measured in `eye_walls.py`)

Fix the bubble I_t, a reach s (default s = u/2), and the short-lag kernel H on the marks, H_xy = 1 when 0 < |x − y| < s.

| Name | Definition | Order in the marks |
|---|---|---|
| WA, plain wall weight | ‖P_t H (1 − P_t)‖²_F with P_t the coordinate projector onto marks inside: the number of pairs (x inside, y outside) with |x − y| < s | 2 |
| WB, rank-one wall weight | Π_t = projector onto ψ_t, the uniform unit state on the marks inside; E_B = ‖Π H(1 − Π)‖² = ‖Hψ‖² − ⟨ψ|H|ψ⟩² = (1/a_t)Σ_z n_z² − τ_t², n_z = number of inside marks within reach of mark z | 3 |
| WBo, outside part | (1/a_t)Σ_{z outside} n_z²: one mark beyond the wall, two inside within its reach | 3 |
| WC, phase-turned | as WB with ψ_t ∝ Σ_{x inside} e^(2πi x/u)|x⟩ (one turn of phase across the bubble) | 3 |
| WI, inner wall | pairs inside the bubble on opposite sides of its midpoint | 2 |
| WN, nested bubbles | pairs (x in I_t, y in the shell of width u/2 on each side) | 2 |

### 3.2 Theorem C — quadratic, evenly averaged wall weights are blind (derived)

**Statement.** Let φ, ψ: ℤ → ℂ be finitely supported. Then Q = Σ_{t∈ℤ} (Σ_x 1_A(x)φ(x − t))·conj(Σ_y 1_A(y)ψ(y − t)) depends only on the lag multiset of A.

**Proof.** Exchange the sums: Q = Σ_{x,y} 1_A(x)1_A(y) K(x − y) with K(d) = Σ_s φ(d + s)·conj ψ(s). Group pairs by their lag: Q = Σ_d r_A(d) K(d). ∎

The same exchange handles any statistic of the form Σ_t Σ_{x,y∈A} G(x − t, y − t) (sum over pairs, weight depending on positions relative to the window): it equals Σ_{x,y} K(x − y) with K(d) = Σ_s G(d + s, s).

**Covered:** the window variance V (φ = ψ = box), Σ_t WA(t) (G = 1[x inside, y outside, |x − y| < s], giving Σ over pairs of 2·min(d, u)·1[d < s]), Σ_t WI(t), Σ_t WN(t), and every phase-turned quadratic (complex φ). **Not covered:** (i) sums over a non-even set of window positions (the edge/interior split); (ii) anything with a normalisation or square that brings in a third mark (WB, WBo, WC); (iii) products such as Σ_t a_t·W(t) or Σ_t W(t)².

**Consequence.** All covered statistics are pair-count instruments, so the homometric wall and the Fejér positivity wall both apply to them.

### 3.3 Homometric check (derived by exact computation, `eye_homometric.py`)

R = {0,2,7,18,22,31}, S = {0,2,15,20,24,31}, same N = 32, same difference set. Window lengths u = 2…31, reach s = u/2, exact rationals:

| Statistic | Separates R from S at |
|---|---|
| Σ a_t² (variance) | 0 of 30 (blind, as Theorem C says) |
| Σ_t WA(t) (plain wall weight) | 0 of 30 (blind) |
| V_int and V_edge separately (their sum is blind) | 16 of 30 (u = 9…24) |
| Σ_t C(a_t, 3) (third window moment) | 12 of 30 |
| Σ_t WA(t)² | 20 of 30 |
| Σ_t (a_t − ā)·WA(t) | 20 of 30 |
| Σ_t WB(t), Σ_t WBo(t), Σ_t WC(t) | 26 of 30 each |
| Σ_t (a_t − ā)·WB(t) | 26 of 30 |

Example, u = 12: V_int = 12329/1849 on R against 25831/1849 on S, V_edge = 23619/1849 against 10117/1849, same sum. Σ WB = 154/9 against 146/9. Third window moments over u = 2…31: R starts 0,0,0,0,0,0,1,2,3,…; S starts 0,0,0,0,0,0,0,0,1,…

### 3.4 Theorem D — window moments are labels at separations (derived)

**Statement.** For every r ≥ 2 and every u:
 Σ_t C(a_t, r) = Σ_{i<j, a_j − a_i < u} (u − (a_j − a_i))·C(j − i − 1, r − 2).

**Proof.** An r-element subset of marks inside one window is fixed by its smallest mark a_i, its largest a_j, and r − 2 of the j − i − 1 marks strictly between them. A window contains the subset exactly when it contains a_i and a_j, which happens in u − (a_j − a_i) windows when that is positive. Sum over subsets. ∎

**Check:** `check_moment_identity.py`, 144 of 144 cases (optimal rulers with 12, 20, 28 marks, Singer cut q = 31, homometric pair; six window lengths; r = 2…5).

**Reading.** For r = 2 the right side is the pair count (blind). For r ≥ 3 each pair is weighted by its *rank gap* j − i − 1, the number of marks between its two ends: which labels sit at which separation. This is the "ordered light reader" tag (rank gap, distance) of the team record, and the "lemma tying which mark labels sit at which separations" of Open Math, written as a window moment. The recorded wall "raw higher moments / triple windows give only k ≤ (1 + o(1))D^(2/3)" closes *one way* of using these moments (Jensen's inequality against a Sidon upper bound). It does not close using them as positional data.

### 3.5 The rank-one wall weight is third order (derived)

‖Hψ_t‖² = (1/a_t) Σ_z n_z², and n_z² = Σ_{x, x' inside} 1[|x − z| < s]·1[|x' − z| < s] (x, x' ≠ z). So E_B counts triples (z, x, x') with z anywhere and x, x' inside the bubble, and its outside part WBo counts triples with z beyond the wall. Not a pair-count statistic: separates the homometric pair at 26 of 30 window lengths.

### 3.6 Theorem F — the offset speed limit on bubble states (derived; recognised form)

**Statement.** For unit vectors ψ, φ, Hermitian H, τ = ⟨ψ|H|ψ⟩, E_B = ‖(1 − |ψ⟩⟨ψ|)Hψ‖², and cos θ = |⟨ψ|φ⟩|:
 |⟨φ|H|φ⟩ − τ − sin²θ·(⟨χ|H|χ⟩ − τ)| ≤ sin(2θ)·√E_B, hence |Δτ| ≤ sin(2θ)√E_B + sin²θ·(λ_max − λ_min).

**Proof.** Write φ = e^(iα)(cos θ ψ + sin θ χ) with χ a unit vector orthogonal to ψ. Expanding, ⟨φ|H|φ⟩ = cos²θ τ + sin²θ ⟨χ|H|χ⟩ + sin(2θ) Re⟨χ|Hψ⟩, and |⟨χ|Hψ⟩| = |⟨χ|(1 − |ψ⟩⟨ψ|)Hψ⟩| ≤ √E_B. Both τ and ⟨χ|H|χ⟩ lie in [λ_min, λ_max]. ∎ For small steps this is |τ̇| ≤ 2θ̇√E_B, the B208 form with S = θ̇². It is the standard quantum speed limit for an expectation value (recognised).

**Check (measured):** slide steps on 84 set/window pairs (k ≤ 120, u = √N), 5,351 steps: no violations, median ratio 0.15–0.31, maximum 1.000 (reached, as B209 says it can be when the step lies along the projected gradient).

**What it does not do:** τ_t is an internal record of the bubble; the bound controls how fast it moves along the slide. It gives no lower bound on V. Recorded as a working bridge from B208 to the slide, not as a route to the bound.

---

## 4. How a wall weight would enter the bound (Theorem E)

**Statement (derived).** For any real sequence W_t over the windows,
 V ≥ (Σ_t (a_t − ā)(W_t − W̄))² / Σ_t (W_t − W̄)² = ρ²·V,
ρ being the correlation along the slide. With Theorem A:
 E ≤ BOUND(u) − LAG(u) − T·(Cov)²/(u²·Var-sum),
so a proof of a lower bound on |Cov| and an upper bound on Σ(W − W̄)² from the Sidon property and position would feed in directly.

**Limit (derived).** The most this can recover is ρ² of the bubble variance. It moves the exponent only if one has a W with ρ² → 1 *and* both bounds provable. A W with ρ² ≤ ρ₀² < 1 improves at most the constant.

**Measured efficiency ρ²** (median over each family; range in brackets), `eye_walls.py`:

| Family | u | WA plain | WB rank-one | WBo outside | WC phase | WI inner | WN nested |
|---|---|---|---|---|---|---|---|
| optimal 6–28 | √N | 0.02 (0–0.10) | 0.03 (0–0.11) | 0.01 (0–0.07) | 0.30 (0.19–0.47) | 0.47 | 0.16 |
| optimal 6–28 | √(kN) | 0.01 (0–0.41) | 0.03 (0–0.40) | 0.13 (0–0.59) | 0.07 (0–0.44) | 0.76 | 0.14 |
| record 29–361 | √N | 0.11 | 0.09 | 0.06 | 0.39 (0.24–0.48) | 0.49 | 0.29 |
| record 29–361 | √(kN) | 0.11 (0–0.31) | 0.05 (0–0.20) | 0.02 (0–0.29) | 0.12 (0–0.38) | 0.88 (0.67–0.92) | 0.36 |
| Singer cut q = 31, 61, 101 | √(kN) | 0.30 | 0.18 | 0.04 | 0.33 | 0.87 | 0.47 |
| Singer dilate ×2 | √(kN) | 0.25 | 0.26 | 0.10 | 0.53 | 0.87 | 0.49 |
| Bose cut q = 31, 61 | √(kN) | 0.31 | 0.24 | 0.12 | 0.48 | 0.87 | 0.49 |
| Welch–Costas lifts | √(kN) | 0.33 | 0.06 | 0.00 | 0.02 | 0.93 | 0.64 |
| random 30- and 60-subsets (not Sidon) | √(kN) | 0.12 | 0.10 | 0.03 | 0.38 | 0.79 | 0.45 |

**Reading (measured, failed this way):** the genuine cross-wall weights (WA, WB, WBo) see 1–30% of the bubble variance; the phase-turned one does best at the mean-spacing scale (30–48%). The inner-wall and nested weights see 76–93%, but WI = (count left of midpoint)·(count right of midpoint) ≈ a_t²/4 and WN = a_t·(shell count): they are nearly functions of a_t, so a lower bound on their covariance with a_t *is* a lower bound on V. Circular. The weight across the bubble wall, used as a variance witness, fails this way on every data set.

---

## 5. The eyes: readings on every data set, kept whether they worked or not

### 5.1 Ledger split at u = √(kN) (measured, `eye_ledger.py`; slack = BOUND − E)

| Set | k | N | c | BOUND / E | EDGE % | LAG % | INTERIOR % | (EDGE + LAG)/u | F_int |
|---|---|---|---|---|---|---|---|---|---|
| optimal | 10 | 56 | 0.92 | 1.20 | 71.0 | 0.0 | 29.0 | 0.26 | 0.14 |
| optimal | 14 | 128 | 0.80 | 1.37 | 50.8 | 0.0 | 49.2 | 0.31 | 0.28 |
| optimal | 18 | 217 | 0.85 | 1.28 | 60.8 | 0.0 | 39.2 | 0.30 | 0.18 |
| optimal | 21 | 334 | 0.64 | 1.70 | 43.9 | 23.2 | 32.9 | 0.60 | 0.35 |
| optimal | 24 | 426 | 0.74 | 1.47 | 58.3 | 0.0 | 41.7 | 0.40 | 0.24 |
| optimal | 28 | 586 | 0.77 | 1.40 | 67.9 | 0.0 | 32.1 | 0.42 | 0.18 |
| record | 89 | 6,779 | 0.74 | 1.43 | 46.4 | 21.0 | 32.6 | 0.42 | 0.20 |
| record | 293 | 80,637 | 0.54 | 1.92 | 35.9 | 6.1 | 57.9 | 0.41 | 0.59 |
| record | 833 | 672,328 | 0.46 | 2.23 | 42.5 | 15.8 | 41.7 | 0.65 | 0.46 |
| record | 2,046 | 4,118,064 | 0.37 | 2.73 | 47.0 | 4.7 | 48.3 | 0.66 | 0.60 |
| record | 3,792 | 14,252,536 | 0.27 | 3.70 | 35.0 | 6.0 | 59.0 | 0.60 | 0.86 |
| Singer cut | 200 | 38,691 | 0.24 | 4.39 | 22.9 | 16.8 | 60.4 | 0.63 | 0.99 |
| Bose cut | 101 | 9,716 | 0.25 | 4.27 | 28.3 | 14.8 | 56.9 | 0.69 | 0.84 |
| Welch–Costas lift | 100 | 18,465 | −3.08 | (E < 0) | 3.1 | 96.3 | 0.7 | 8.2 | 0.03 |

Exact ranges over all 23 optimal and 141 record rulers: at u = √(kN), EDGE 23–81%, LAG 0–58%, INTERIOR 18–59%, (EDGE + LAG)/u 0.26–0.60 (optimal) and 0.30–0.84 (records). At u = √N the INTERIOR piece carries 64–100% (optimal) and 82–100% (records). At u = 4N^(3/4) EDGE and LAG carry 77–98% (INTERIOR 2–23%).

**Reading:** the Erdős–Turán loss at its own window length is shared between the outer wall (EDGE, the largest single piece on the optimal rulers) and the interior walls. The best rulers (small k, c ≈ 0.8) are the most sub-Poisson inside (F_int 0.14–0.35) **and** the most crowded at the ends ((EDGE + LAG)/u 0.26–0.60 for k = 10–28 at this length, against the featureless value ≈ 1).

**Controls:** Welch–Costas lifts {iM + g^i mod p} are Sidon, very regular (F_int 0.03 at u ≈ N^(3/4), 0.25–0.29 at √N) and far from extremal (k² ≈ 0.54–0.58·N): hyperuniform Sidon sets are small. Random 300-subsets of 88,802 have F_int ≈ 0.98–1.00 at small u.

### 5.2 Growth laws along the record rulers (measured fits, not theorems; `fit_growth.py`)

At u = √(kN), records with k ≥ 300 (52 rulers): total slack ∝ N^0.821, EDGE ∝ N^0.811, LAG ∝ N^0.890, INTERIOR ∝ N^0.842, E ∝ N^0.623. All pieces grow a little faster than N^(3/4) because E/N^(3/4) falls (c drops from 0.55 to 0.27 along the records, which are mostly modular constructions). The LAG fit on the full range is spoiled by zero readings at small k (reported as N^1.93; not meaningful). At u = √N the INTERIOR piece is N^1.006: the whole slack, of size N, as the identity requires.

### 5.3 Before and after each excess-record event (measured)

Within each cluster of neighbouring record rulers (k − 3 to k + 2 around a record), at u = √(kN):

| k | record? | c | EDGE % | LAG % | INTERIOR % | F_int |
|---|---|---|---|---|---|---|
| 605 | | 0.475 | 36.5 | 27.0 | 36.4 | 0.389 |
| 606 | yes | 0.509 | 37.7 | 23.7 | 38.6 | 0.389 |
| 607 | | 0.494 | 43.4 | 18.1 | 38.6 | 0.393 |
| 608 | | 0.492 | 47.4 | 13.5 | 39.1 | 0.396 |
| 1,311 | | 0.370 | 38.3 | 19.8 | 41.9 | 0.527 |
| 1,312 | yes | 0.392 | 38.6 | 18.2 | 43.3 | 0.526 |
| 1,313 | | 0.414 | 39.2 | 15.9 | 44.8 | 0.526 |
| 2,043 | | 0.339 | 45.3 | 8.8 | 45.9 | 0.598 |
| 2,046 | yes | 0.371 | 47.0 | 4.7 | 48.3 | 0.599 |

(Full clusters for k = 536–538, 832–834, 1,598–1,603 are in `eye_dilates_pigeonhole_out.json`.)

**Reading:** across an event the interior Fano factor does not move (to three digits); the slack moves from LAG to EDGE. The neighbouring rulers share their interior and differ at the ends. The record events in this data are outer-wall events.

### 5.4 Wall witnesses: see section 4. Homometric: see section 3.3.

### 5.5 Discrete speed limit: see section 3.6.

### 5.6 The label-space bubble: the 1941 argument as an exact ledger (Theorem B, `eye_rank_ledger.py`)

**Statement (derived; the argument is Erdős–Turán's original one, recognised).** For 1 ≤ m ≤ k − 1 let M_m = Σ_{j≤m}(k − j) be the number of spans a_{i+j} − a_i of rank at most m (all distinct by the Sidon property), let B_j = Σ_{i≤j} a_i + Σ_{i>k−j}(L − a_i) be the END MASS of the first and last j marks, and let H_m = (sum of those spans) − M_m(M_m + 1)/2 ≥ 0 be the HOLE EXCESS (how far the spans sit above 1, 2, …, M_m). Then exactly
 M_m(M_m + 1)/2 + H_m + Σ_{j≤m} B_j = L·m(m + 1)/2.
**Proof:** Σ_i (a_{i+j} − a_i) telescopes to (sum of the top j marks) − (sum of the bottom j marks) = jL − B_j; sum over j ≤ m. ∎ Dropping H and B gives k ≤ √(L(m+1)/m) + (m+1)/2, again √N + N^(1/4) at m ≈ N^(1/4).

Both slack pieces are positional: B depends on the first and last labels, H on which separations carry which ranks. The bubble here is m + 1 consecutive *labels*, the window in label space; its length is a span.

**Readings (measured):** at m ≈ N^(1/4) the end mass carries 21–100% of the slack on the optimal rulers and 26–77% on the records; at m ≈ ½N^(1/4) the holes carry 54–100% (optimal) and 70–97% (records). The end mass relative to a uniform spread (marks at i·L/(k − 1)) is:

| Set | m | END MASS / uniform |
|---|---|---|
| optimal 10, 14, 18, 21, 24, 28 | ≈ N^(1/4) | 0.53, 0.67, 0.62, 0.62, 0.87, 0.76 |
| optimal 21 | 2 | 0.18 |
| record 29, 54, 89 | ≈ N^(1/4) | 0.42, 0.53, 0.50 |
| record 293, 538, 2,046 | ≈ N^(1/4) | 0.53, 0.63, 0.96 |
| Singer cuts q = 31…199 | ≈ N^(1/4) | 0.62–0.87 |
| Welch–Costas lifts | ≈ N^(1/4) | 1.00–1.07 |

Real near-optimal rulers are crowded at their ends; the regular lifts are not. Carter, O'Bryant and Tao (arXiv 2610.36207, section 7) expect "extremely high-quality Sidon sets ought to be significantly denser near their ends than in the middle" and ask for constructions that do it. This eye measures that crowding directly and shows it is where the 1941 proof's slack is not spent.

### 5.7 Phase-turned dilates (measured, `eye_dilates_pigeonhole.py`)

Every multiplier class of the Singer set (220 classes at q = 31, 768 at q = 61), each cut at its largest gap:

| q | E range | corr(E, EDGE share) | corr(E, LAG share) | corr(E, INTERIOR share) | corr(E, F_int) | corr(E, end mass/uniform) |
|---|---|---|---|---|---|---|
| 31 | 112–239 | +0.45 | −0.71 | −0.23 | −0.55 | −0.30 |
| 61 | 248–628 | +0.36 | −0.61 | −0.14 | −0.48 | −0.15 |

**Reading:** among the turns of one cyclic set, the better linear rulers use more of their short lags and are more regular inside. Wall 13 says spectral magnitude is constant on the multiplier orbit; these positional pieces are not, and they track ruler quality. (E = q + largest gap for a Singer cut, so this is also a reading of what a big gap does to the bubble ledger.)

### 5.8 Regularity pigeonhole: the opposite of the variance route (Lemma G)

**Statement (derived).** Let g = L/(k − 1) and w_m = max_i(a_{i+m} − a_i) − m·g, the largest stretch of a rank-m span beyond the lattice. Then for every m,
 k ≤ g + (m + 1)/2 + w_m/m.
**Proof.** Every span of rank j ≤ m is at most max_i(a_{i+m} − a_i) (for i ≤ k − m directly; for i > k − m because a_{i+j} − a_i ≤ a_k − a_{k−m}). The M_m spans are distinct positive integers, so M_m ≤ mg + w_m; divide by m. ∎ (The max-span count is classical; the assertion M_m ≤ X_m is checked in the script on every set.)

**Corollary (derived).** If w_m ≤ w for all m ≤ ⌈√(2w)⌉, then k ≤ g + √(2w) + 1, and so k ≤ √N + √(w/2) + O(1). For a set whose spans stay within β mean gaps of the lattice (w = βg ≈ β√N): **excess ≤ √(β/2)·N^(1/4) + O(1)**, below the Erdős–Turán constant 1 when β < 2.

So regularity *also* costs size. Erdős–Turán punishes irregular sets (large V shrinks k); the pigeonhole punishes regular ones (small w shrinks k). An extremal set must sit between.

**Measured β (at the best m per set):** optimal rulers 0.0–2.9 (β < 2 for k ≤ 18, 22 and 24–28); records 2.5–22; Singer cuts 0.8–11; Welch–Costas lifts 0.2–0.4 (regular, and small). The pigeonhole bound the set certifies about itself sits below the Erdős–Turán bound for the optimal rulers with 6, 9, 10, 12, 14, 17 and 18 marks (e.g. 10.2 against 11.2 at 10 marks), and above it on every real set with 19 or more marks (e.g. 31.0 against 30.1 at 28 marks; 1,784 against 1,627 at the 1,601-mark record).

**Robust version (derived sketch, failed this way).** Replacing the maximum by a variance (discard spans that overshoot by more than λ, count them with Chebyshev through the window variance) gives k ≤ g + m/2 + λ/m + k·σ_m²/λ², with σ_m² ≈ g²F·m. Optimising λ and m gives excess O(N^(3/8)): worse than N^(1/4). With a Gaussian tail in place of Chebyshev it is still O(N^(1/3)), because for Poisson-like sets w_m grows like g√m, not like m². The two-regime picture does not close in the middle.

---

## 6. Proof attempts on the bound, and how each failed

### 6.1 Single scale (derived: why it cannot work alone)
Theorem A is an identity; at one u, any bound is a lower bound on EDGE + LAG + INTERIOR. Section 2b shows that the bound needed is equivalent to the conclusion. So a single-scale window argument needs an *outside* inequality on one slack piece. None of the wall weights supplies one (6.3).

### 6.2 All scales at once, second order (recognised: inside a recorded wall)
Σ_t a_t²(u) = ku + 2P(u) for every u, and P has second differences r(u) ∈ {0, 1}. Using every u with only 0 ≤ r ≤ 1 and Cauchy–Schwarz is a positivity-only relaxation: the uniform-window wall (no re-weighting beats Erdős–Turán) and the Fejér barrier (positivity alone cannot beat N^(1/4)) both apply. Theorem C shows the plain wall weight adds nothing to this class.

### 6.3 Cross-wall witness (measured: failed this way)
Section 4. ρ² ≤ 0.59 for every genuine cross-wall variant on every data set, median 0.01–0.53. Even with perfect proofs of the needed covariance and variance bounds, it would recover a fraction of the bubble variance: a possible change of constant, never of exponent, unless a variant with ρ² → 1 is found.

### 6.4 Opposite: inner wall and two nested bubbles (failed this way)
WI and WN are pair counts (blind when averaged) and nearly functions of a_t (ρ² 0.76–0.93), so a covariance bound for them is the original problem again. The identity V(u) = 2V(u/2) + 2C(u/2), C = covariance of the two halves across the inner wall, holds exactly and shows the sub-Poisson deficit is built from inner-wall anti-correlation at every scale; but C is itself a pair count (Theorem C), so this repeats 6.2.

### 6.5 Opposite: phase turn (measured; one positive reading)
The phase-turned rank-one weight WC is the best cross-wall witness at the mean-spacing scale (median ρ² 0.30–0.48 against 0.01–0.18 for the unturned cross-wall weights), on every family including random sets. Phase beats amplitude here, as Jeromie's rule predicts, but not by enough to matter for the exponent. Untested: other phase turns (2, 3, … turns per bubble; turns tied to the window position), and the phase-turned weight on records above 361 marks.

### 6.6 Opposite: label-space bubble (derived ledger; open)
Section 5.6 puts the slack into END MASS and HOLES. A lower bound on end mass that beats the sub-ruler bound would be a positional lemma about the outer wall. The trivial bound (the first j marks form a Sidon set, so a_j ≥ about j²) gives Σ_{j≤m} B_j ≥ about m⁴/6, a fraction m²/(3L) of the budget: useless at m ≈ N^(1/4). The *measured* end mass is 0.4–0.9 of uniform, between the two. The holes H at small m are where TRUE would have to come from (section 7).

### 6.7 Opposite: regularity (derived; failed in the middle)
Section 5.8.

---

## 7. Where the door is: two precise conjectures (conjecture grade; untested as proofs)

**Conjecture 1 (no hyperuniform near-extremal Sidon sets).** For every ε > 0 there is C_ε such that every Sidon set A in {0,…,N−1} with k ≥ √N has, at u = ⌈√N⌉, interior Fano factor 1 − F_int(u) ≤ C_ε·N^(ε − 1/2).
- *What it buys:* by section 2b, h(N) ≤ √N + O(N^ε): Erdős 30 TRUE. It is an equivalent reformulation at that scale, not a reduction to something easier; what it adds is the *shape* of the needed lemma: anti-concentration of window counts, the opposite direction from everything the Sidon property gives directly (the Sidon property gives upper bounds on every correlation count).
- *Evidence:* measured (1 − F_int(√N))/(√N/N) = 4–35 on the data, which is ≈ twice the excess (identity), so the data neither support nor refute it beyond the known excess values.
- *Bridge:* the lower side has the same statement in the other direction — Singer sets with a gap of size q·ln q are not hyperuniform; the upper side wants near-extremal sets not to be hyperuniform. Third-order window moments (Theorem D) are where wall 14's "three points at once" input would enter.

**Conjecture 2 (the outer wall cannot be emptied).** There is θ₀ > 0 such that for every Sidon set and every u between N^(1/2) and N^(3/4 + η), EDGE(u) + LAG(u) ≥ θ₀·u − O(N^(1/2)).
- *What it buys:* the Erdős–Turán step becomes E ≤ (1 − θ₀)u + kN/u, so the constant on N^(1/4) drops to √(1 − θ₀). Beating the current 0.945 needs θ₀ > 0.107. **A constant, not the exponent.** For the exponent one would need θ₀ → 1 at u = N^(1 − δ) (section 2b), which fails on the data: (EDGE + LAG)/u is 0.26–0.60 on optimal rulers at u = √(kN) and 0.63–0.76 at 4N^(3/4) (records 0.57–0.84).
- *Smallest measured values* of (EDGE + LAG)/u over optimal and record rulers: 0.181 (record 60 marks, u = ¼N^(3/4)), 0.193 (record 59, u = ½N^(3/4)), 0.282 (optimal 18, u = N^(3/4)), 0.255 (optimal 10, u = √(kN)), 0.349 (optimal 12, u = 2N^(3/4)), 0.571 (record 90, u = 4N^(3/4)). Singer and Bose cuts 0.46–0.93 at √(kN). The floor is lowest at the smaller window lengths, which is where Conjecture 2 is most at risk. Nobody has measured it over *all* near-optimal rulers of a given size; that is the first Open Math suggestion below.
- *Tension to resolve first:* Carter–O'Bryant–Tao expect the best rulers to be denser at their ends; end crowding lowers EDGE. Conjecture 2 says it cannot lower it to zero. Their section 7 question and this conjecture are the same question from two sides.

---

## 8. Mapping onto the atlas (cards read in full: B5, B17, B22, B35, B48, B124, B133, B144, B159, B194, B201–B212)

| Card | What it says (atlas) | How it lands here | Status |
|---|---|---|---|
| B208 | A record moves no faster than twice the square root of the weight | Theorem F on bubble states: proved discrete form, 0 violations in 5,351 steps | derived + measured |
| B209 | Tight exactly when the velocity lies along the projected gradient | Maximum ratio 1.000 reached on the slide | measured |
| B210 | Without self-adjointness the bound fails | All H here are real symmetric; the oblique case was not tested | untested |
| B211 | Off the orthogonal locus the census has no quarter bound | Not used | — |
| B212 | Copies compose: m_L + m_R + m_cross | The plain wall weight WA is exactly m_cross between bubble and outside; Theorem C shows its even average is a pair count | derived |
| B206 | Three overlaps of two subspaces; the books see only the first | Window moments: order 2 sees pair counts only (blind), order ≥ 3 sees rank gaps (Theorem D) — the same hierarchy | derived |
| B22, B133 | Leakage out of a channel / the off-diagonal block counts the mixed channels | WA = ‖PH(1 − P)‖² is the off-diagonal block; on the coordinate projector it is blind, on the rank-one projector it is not | derived |
| B5 | Without a boundary there is no list to count | The edge/interior split exists only because the ruler has ends; that split is positional | derived |
| B204 | The boundary sets the sign of the offset | Outer-wall slack (EDGE, END MASS) carries 35–93% of the loss at the Erdős–Turán scale; record events move slack between LAG and EDGE | measured |
| B35 | Phase crosses what amplitude cannot | Phase-turned wall weight is the best cross-wall witness at √N (ρ² 0.30–0.48 vs ≤ 0.18) | measured |
| B48, B144 | The seam is a Schur complement / measure cross-pairs before treating blocks as independent | Section 6.4: V(u) = 2V(u/2) + 2C(u/2), C the cross-seam covariance | derived |
| B159, B194 | Path ledger / two incompatible loops | Not used in this round | — |

Jeromie's "tail controls the tip" reading of his Kakeya work maps onto section 5.6: the tails of the ruler (its first and last marks) carry the 1941 slack.

**Nothing here is called new before this check.** Prior-art check (web, 1 December): Carter–O'Bryant–Tao 2026 (arXiv 2610.36207) use positions (their Corollary 1.5 bounds how far a_ℓ sits from (ℓ/k)a_k, error order k^(7/4)) but do not study window-count variance and raise end-density as an open question; Eberhard–Manners (arXiv 2110.13447) prove extremal Sidon sets are Fourier-uniform and equidistributed at macroscopic scale, and note that at window length N^(3/4) the known bounds (Cilleruelo) are of the same order as the mean, not finer; Balogh–Füredi–Roy (arXiv 2103.15850) combine two elementary proofs; the combinatorial large sieve paper (arXiv 2606.17487) constrains Sidon sets badly spread modulo many primes, not interval variance. Welch–Costas arrays and their link to Golomb rulers are classical (Golomb–Taylor). The ledger in section 2 is a rearrangement of the standard proof; the four-way split, its measurements, Theorem D as stated, the rank-one wall weight, the pigeonhole corollary for regular sets and the two conjectures were not found in the sources searched. That is a statement about this search, not a novelty claim.

---

## 9. Run suggestion for Open Math (a suggestion; Jeromie decides)

Self-contained; needs Python 3 and numpy; the four scripts here (`wall_lib.py`, `eye_ledger.py`, `eye_rank_ledger.py`, `eye_walls.py`) are the reference implementation.

**Calibration first.** Reproduce three numbers from this record before anything else: (i) homometric pair at u = 12: V_int = 12329/1849 (R) and 25831/1849 (S); (ii) optimal 28-mark ruler at u = 128 (= √(kN)): EDGE share 67.9%, INTERIOR 32.1%, F_int 0.183; (iii) Theorem D at r = 3 on the homometric pair for u = 2…31 (the two lists in section 3.3).

**Run A — the outer-wall floor over all near-optimal rulers.** For k = 10 to 14 marks, enumerate every Golomb ruler of length at most G(k) + 3 (G = optimal length). For each, record (EDGE + LAG)/u at u = √N, √(kN), 2√(kN), and END MASS / uniform at m = N^(1/4). Post: the minimum, the ruler attaining it, and the full histogram. Eye, not kill line: if the minimum falls with k, show how fast (Conjecture 2 is the question).

**Run B — every Singer and Bose dilate to q = 500.** For every multiplier class, cut at the largest gap, record E, the four ledger pieces at √(kN), F_int at √N and √(kN), END MASS / uniform. Post the correlations of E with each piece per q, and their trend in q.

**Run C — all 40,174 Rokicki–Dogon rulers.** Ledger at u = √(kN) and u = √N; growth fits of each piece; the before/after table at every excess-record event.

**Run D — third-order window moments.** For every ruler in A–C, Σ_t C(a_t, 3) at u = √N, √(kN), against the Poisson value T·ā³/6 and the hypergeometric value. This is the first positional order (Theorem D) and the input Conjecture 1 would need.

Outputs to post: one CSV per run with the set label, k, N, u, every piece, plus the minimum and maximum rows.

---

## 10. Files

| File | What it does |
|---|---|
| `wall_lib.py` | Loaders (exact optima 6–28 with the 21-mark ruler added, record witnesses), Singer (prime q, via a primitive cubic), Bose, best cut, dilates, Welch–Costas lift, numpy Sidon check |
| `eye_ledger.py` → `eye_ledger_out.json` | Theorem A on every set, seven window lengths, exact rational assertion |
| `eye_walls.py` → `eye_walls_out.json` | Six wall-weight variants, ρ², discrete speed-limit check (Theorem F) |
| `eye_homometric.py` | Every eye on the homometric pair, exact |
| `check_moment_identity.py` | Theorem D, r = 2…5 |
| `eye_rank_ledger.py` → `eye_rank_ledger_out.json` | Theorem B (1941 ledger), END MASS and HOLES |
| `eye_dilates_pigeonhole.py` → `eye_dilates_pigeonhole_out.json` | Singer dilate classes q = 31, 61; Lemma G readings; before/after event clusters |
| `fit_growth.py` | Growth-law fits along the records |

Coverage gaps (honest): the wall-weight eyes ran on rulers up to 361 marks and Singer/Bose to q = 101 (cost); the ledger and rank ledger ran on everything to 3,792 marks and Singer to q = 199. Singer and Bose are built for prime q only. Random-subset controls are single samples (their F_int at large u is noisy: 0.11–1.37).

---

## WHAT A BREAKER SHOULD ATTACK FIRST

1. **The ledger is an identity, so every "reading" of F_int or of the split may be read-back of E.** Attack: show that the measured split (EDGE versus INTERIOR versus LAG) is also forced, to leading order, by k, N and the macroscopic density profile, so that sections 5.1–5.3 carry no information beyond E and the end density. If so, the only content left is Theorem C, Theorem D, and the conjectures.
2. **Conjecture 2 may be false.** It is supported by one ruler per size. A ruler crowded hard enough at both ends with all short lags used would drive (EDGE + LAG)/u toward 0. Build one (Run A, or a hand construction with dense sub-rulers at both ends), or show the cost elsewhere. If false, the outer-wall route gives nothing even for the constant.
3. **Conjecture 1 is equivalent to the problem at that scale.** Attack the claim that it says anything new: show it is just a restatement (I say so in section 7) or find a near-extremal Sidon set construction that is hyperuniform at scale √N (that would also attack Erdős 30 itself).
4. **The witness numbers ρ² use one window length per set and a stride over t for big sets.** Check them at other window lengths and reaches (s = u, s = u/4); a variant with ρ² near 1 that is not a function of a_t would overturn section 4's "failed this way".
5. **Theorem C's scope.** I claim every evenly averaged quadratic wall statistic is a pair count. Check the edge cases: windows restricted to t in {−(u−1),…,N−1} versus all of ℤ (I argue they agree because empty windows contribute nothing; verify for kernels that do not vanish on empty windows, e.g. statistics with a constant term).
6. **Lemma G's corollary** assumes the bound w_m ≤ w holds for all m up to √(2w); the measured β per set is at one m only. Re-measure β as a maximum over the needed range of m, and check the O(1) terms in "excess ≤ √(β/2)N^(1/4) + O(1)".
7. **The robust pigeonhole sketch (N^(3/8), N^(1/3))** is a sketch with rough constants and heuristic span variance σ_m² ≈ g²Fm. A sharper tail argument might do better; I may have given up too early there.
8. **Data provenance:** the 28-mark ruler in `record_witnesses.txt` is the 27-mark optimal ruler plus the mark 585; I checked it is Sidon and has the A003022 length, not that it is the unique optimum. Singer sets come from my own field arithmetic, checked as Sidon with q + 1 marks, not against a published table.
9. **Discrete speed limit:** the maximum ratio is 1.0000000000000009 (floating point at equality). A tolerance of 10^(−9) was used to count violations; redo it in exact arithmetic on a few steps.
