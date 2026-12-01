# Erdős Problem 30 — FALSE side, round 3: the build

**Jeromie Beasley** · builder round 3 (false side; the round-2 breaker, roles swapped) · 1 December 2026
Working folder: `/home/claude/bb/false_r3/` (every script carries a `# SCRIPT:` line; outputs `*.out`). No repository was edited.

Grades: **derived** · **measured** · **recognised** · **conjecture** · **failed this way**.

Words in full:
- "Fixed point" = 0 in the p-invariant frame (p·D′ = D′).
- "Image" = one dilate u·D′.
- μ = v/k, the mean gap.
- G₀ = a + b = the gap holding the fixed point, with a its left side and b its right side, both in units of μ.
- "Bubble" = the cut-out arc; m = the number of marks inside it; t = its length in mean gaps; α = m/t.
- "rinv" = a random union of full doubling orbits (symmetric, not Sidon).
- "I_cp" = the large-deviation rate of the fixed-point compound-Poisson model.

---

## 0. Results, in order of weight

1. **The records reproduced like for like, and the T2 observable read off them.**
   - A full-breadth search (all images, bubbles holding up to 110 marks) reproduces Rokicki–Dogon exactly at 2^11 (16.70, Singer, m = 3) and 2^12 (19.87, Bose, m = 12). Every best bubble holds the doubling fixed point.
   - Each record is a large-deviation event, t·I(α) ≈ ln M, so the record itself gives an inferred rate I_rec = ln M/t (measured).
   - Along 2^11 … 2^18 the ratio I_rec/I_cp runs 0.95–0.98 at 2^11–2^12 and 0.83–1.03 at 2^15–2^18, mean 0.91.
   - A power-law excess would need this ratio to fall toward 0; it holds near 1 (measured).
   - The roughly 7–10% decline is the size predicted by the fading of the finite-orbit thinning in item 2 (derived heuristic): about +13% extra rate at 2^11, +1% at 2^17.
2. **A tail law for the fixed-point gap, fitted on one family and transferred.**
   - Law: P(a > s₁, b > s₂) = exp(−c·y − κ(c·y)²), with y = s₁ + s₂ and c = (p−1)/p.
   - κ is fitted on Singer 2048 only (κ = 0.0044). It predicts Bose 2048 at x = 8, 12, 16, 20, 24: 5267 / 929 / 145 / 20.8 / 2.8 against the observed 5281 / 921 / 139 / 17 / 1 (measured).
   - κ scales like m/q: κ·q/m = 0.98, 0.93, 0.88 at q = 512, 1024, 2048. It does not transfer across q at fixed κ.
3. **Self-correction of my round-2 break: the tail thinning is symmetry, not Sidon (measured).**
   - Random orbit unions of real size (62 orbits at q = 2048) show nearly the same thinned tail as the real Singer set: 853 / 829 against 840 images above 12μ, 143 / 138 against 110 above 16μ, against 946 / 165 under independence. They also show the push-pull anti-correlation (0.40–0.89 against the real 0.59 at 8μ).
   - My round-2 statement "rinv has the independence tail by construction" was false.
   - Mechanism (derived heuristic): a set made of N full orbits has a binomial, not Poisson, chance of an empty window, so P(empty) ≈ exp(−λ − λ²/(4N)), with κ = ord_v(p)/(4k). For Singer in characteristic 2 this is 3m/(4q) = 0.0040 at q = 2048 against the fitted 0.0044. It undershoots Bose and odd p by about 2×.
4. **The third rung: every classical square-root route fails, with a precise reason for each (derived).** The sum is S(h) = Σ_{x∈F_{q³}∖F_q} e(h·log(1−x)/(v·log x)).
   - **Kloosterman- or Salié-type closed forms are excluded by the data.** The normalised moments are real-Gaussian through order 10 (M4 3.00, M6 15.05, M8 108, M10 1023 at q = 293), not Sato–Tate (2, 5, 14, 42). max|Y| sits at 0.82–0.97·√(2 ln v), the Gaussian extreme-value law. So no bounded-rank sheaf in h fits (measured + derived).
   - **Smooth completion and Poisson summation in the exponent group cannot shrink the h-range**: the third correlation lives on ratios y/x, and division spreads every smooth window over all frequencies.
   - **Katz-type equidistribution of the pairs (log x, log(1−x))** needs a test function of bounded variation; e(h·ℓ₂/ℓ₁) has variation about v².
   - **Atlas route (B104, finite moment order): the rung is decided at moment order 6 exactly** (derived): 2n = 6 is the least even order with ((v−1)M_{2n})^{1/2n}·rms = o(q²). But M6 is a sextuple-energy count of the same difficulty.
   - Verdict: the δ > 1/3 target stands; no method found.
5. **A Sidon-conditioned symmetric baseline at full size is infeasible to sample (measured).** Random greedy 2-invariant Sidon sets reach only 0.74, 0.51, 0.38, 0.32, 0.28 of k at q = 2^6…2^10, near (v ln v)^{1/3}. Exception: at q = 64, two of five seeds found a full perfect difference set. At matched lower density (275 marks, q = 1024) the greedy Sidon set and rinv both show the thinned tail and the anti-correlation, which agrees with item 3.
6. **The 2^17 affine record, read from its published row.**
   - The bubble holds m = 30 marks over t = 133.3 mean gaps, so α = 0.225. The compound-Poisson model's optimum shape is α ≈ 0.24 at t ≈ 115.
   - Its inferred rate is the lowest of the series, I_rec/I_cp = 0.83: the luckiest record, an upper fluctuation of order a few percent probability.
   - The multiplier is not published in the table, and the per-mark files stop at 40,000 marks, so the ruler was not rebuilt here (Open Math suggestion, §6).
   - No mechanism specific to 2^17 was found. A Bose set misses one full residue class mod q+1. In the invariant frame that class is the fixed-point class, so the fixed point and every period-17 point are forced holes, about one per mean gap. That is a density effect of 1/(q+1), negligible.
7. **Data hygiene.** Two Rokicki–Dogon projective rows (2^17, 2^18) are internally inconsistent: n − √d gives 23.57 and 42.13, while the table lists 33.57 and 32.13. I re-fetched verbatim. Those two rows are excluded from all inference. They are not the records (the affine rows win at both).

---

## 1. Atlas first (structural mappings only, flagged)

| Item | Card | Mapping |
|---|---|---|
| Third rung | **B194** (one loop never frustrates; two incompatible loops do) | The two loops are the field shift x ↦ 1−x and the multiplicative coordinate (discrete log, the dilation). Each alone gives only exact structure: Frobenius orbits give the 3m lumping; the anharmonic group S₃ generated by x ↦ 1−x and x ↦ 1/x gives realness (f(1/x) = 1 − f(x), f(1−x) = 1/f(x), because log(−1) = 0 in G). Cancellation must come from their composite f = log(1−x)/log x. That is the frustration, and it is exactly what no bounded-complexity sheaf carries. |
| Third rung | **B79 / B35** (when amplitude fails take the phase) | S(h) = Σ_c A_c(h) − (v−1)(1 + e(h/v)), with \|A_c\| = √q exactly for every c (each A_c is a full line sum of a nontrivial character: derived from the perfect-difference property). The amplitude is constant, so **all content is phase**: S(h)/√q is a sum of v−1 unit phases, and the rung needs it to be o(v^{3/4}), weaker than square root. |
| Third rung | **B196** (Ramanujan bound) | Measured: \|S\| sits at the Gaussian extreme value rms·√(2 ln v), not at a fixed multiple of q^{1.5}. In B196's language this is a Ramanujan bound with a slowly growing degree (rank ≥ the max of \|Y\| grows like √ln v), not a fixed-degree one. |
| Third rung | **B104** (finite moment order) | The finite order is 6 (§2.3). |
| Tail law | **B151** (offset = log-odds of empty) | The fixed-point offset is −ln P(empty) = c·y + κ(c·y)². Its curvature κ is the finite-orbit term. |
| Push-pull | Jeromie's dual flow; **B98/B100** | The two walls' joint tail is the "push and pull": joint/product = exp(−2κc²s²) in the law. Measured coupling κ_joint ≈ 2–4·κ_marg at q = 2048: the walls push against each other harder than one window's thinning explains (§3.3). |
| T2 | **B20** (second measurement), **B182** (slow against no return) | The inferred rate I_rec/I_cp is the second observable (§4). Growth data alone are collinear. |

---

## 2. The third rung: square-root attempts

**Setting (recognised from the round-2 break, derived there):**
- T(ρ) = #{x ∈ F_{q³}∖F_q : log(1−x)/log x = ρ}, so S(h) = Σ_x e(h·f(x)/v) with f(x) = log(1−x)/log x.
- Rung criterion: |S(h)| ≤ q^{3−3δ} with δ > 1/3.

### 2.1 The phase-only form (derived)
- Group x by c = log x: x = λ·α^c with λ ∈ F_q*.
- Then e(h·f(x)/v) = χ^{h c̄}(1 − λα^c), and the inner sum over λ is the line sum over the line through the points 1 and α^c, minus its two points at λ = 0 and λ = ∞.
- The point at λ = ∞ contributes χ^{h c̄}(α^c) = e(h/v) for every c.
- The full line sum A_c has |A_c| = √q (perfect-difference identity; the line through 1 and α^c is a translate of ℓ).

So **S(h) = Σ_{c≠0} A_c(h) − (v−1)(1 + e(h/v)), with |A_c(h)| = √q for all c**. The rung needs |Σ_c e^{iθ_c(h)}| = o(q^{1.5}) = o(v^{3/4}).

### 2.2 Classical candidates, each with its failing point
1. **Kloosterman or Salié closed forms (failed this way: excluded by the moments).**
   - A closed form as a sum of boundedly many Kloosterman-type terms would make Y(h) = S(h)e(∓h/2v)/rms (real) follow a compact law with semicircle-type moments (2, 5, 14, 42).
   - Measured (`rung3_moments.out`, prime v, q = 41…293): M4 2.91–3.08, M6 13.5–16.1, M8 82–116, M10 591–1043, against the real Gaussian 3, 15, 105, 945. max|Y|/√(2 ln v) = 0.82–0.97.
   - The trace of an R×R Haar orthogonal matrix has Gaussian moments only up to order about R and is bounded by R. So any sheaf model in h has rank at least about 10, growing with q (its bound must exceed max|Y| ≈ √(2 ln v)).
2. **Smooth completion and Poisson summation in the exponent group (failed this way, derived).**
   - Replacing the interval window by a smooth weight w makes ŵ decay beyond |h| ≈ v/L.
   - But the third correlation is Σ_ρ T(ρ)R_w(ρ), with R_w(ρ) = Σ_{y ≡ ρx} w(x)w(y)w(x−y)-type sums.
   - Its Fourier transform at h is Σ_x Σ_y (…)·e(h·y·x̄/v), which is concentrated on h ≡ x·s with |x| < L and |s| < v/L.
   - As x ranges over |x| < L, those h cover all of Z_v about four times over. Smoothing cannot shrink the h-range because the ratio map y/x scrambles frequencies.
3. **Katz-type equidistribution of discrete-log pairs (failed this way, derived).**
   - The point set {(log x, log(1−x))} ⊂ Z_v² has discrepancy about q^{1.5}·(log v)², by the Weil bound on the Jacobi sums J(χ^s, χ^t) (recognised class).
   - S(h) = Σ F(log x, log(1−x)) with F(a, b) = e(h·b·ā/v). The sum of F over all of Z_v² is 0, so there is no main term, but F's total variation is about v².
   - The Koksma–Hlawka-type bound gives discrepancy × variation, far above trivial.
4. **Sum–product (BGK, Bourgain–Chang):** inapplicable. Shown in the round-2 break §2.2: the subgroups are ⟨p⟩, of logarithmic size, and F_q*, a subfield subgroup.

### 2.3 The finite moment order (derived; B104)
- Hölder: max|S| ≤ ((v−1)·M_{2n})^{1/2n}·rms, with rms = √(3m)·q^{1.5}(1+o(1)) (measured, 0.97–1.03).
- With M_{2n} bounded: ((v−1)M_{2n})^{1/2n} ≈ q^{1/n}·M_{2n}^{1/2n}.
- n = 2 gives q^{1/2}, so max|S| = O(q²): the bound fails only by a constant.
- n = 3 gives q^{1/3}, so max|S| = O(q^{11/6}) = o(q²).

**So the third rung is decided at moment order 6, exactly.** Σ_h|S|⁶ = v·#{(x₁,…,x₆) : f(x₁)+f(x₂)+f(x₃) = f(x₄)+f(x₅)+f(x₆)} minus lower-order terms. Measured M6 = 13.5–16.1, bounded. No proof.

**Prior-art check:** one search. Exponential and character sums with discrete logarithms and exponential functions are a studied class (Shparlinski and coauthors; e.g. arXiv 1302.4170, math/0505098, seen by title only). They treat linear forms in indices, not ratios of indices. Novelty of the ratio sum is not established.

---

## 3. A tail law for the fixed-point gap (items 2 and 3)

### 3.1 Parameter-free attempt (failed this way, three versions kept)
- **Hypothesis:** the fixed-point window is thinned like a generic window of the same expected free count, P = e^{−cy}·R_fam(cy), with R from the same family (`tail_law.py`, `tail_law.out`).
- **Version 1** (all gaps): R(20) = 95–158. The "generic" long gaps of a characteristic-2 set are themselves fed by the resonance ladder, so R is not generic.
- **Version 2** (gaps holding any of 53–152 resonance points dropped): size-biased; p = 5 gave R(4) = 0.035.
- **Version 3** (exactly removing windows that cover the strong resonances 0, v/3, 2v/3, or jv/(p−1)): R(12) = 1.08–1.38 for p = 2, still above 1 (weaker resonances remain), and 0.49–0.75 for p = 3 and 5.
- **Reading:** in characteristic 2, generic Sidon thinning cannot be separated from the resonance ladder at these sizes. The parameter-free law predicts the push-pull with the wrong sign (model 1.2–2.6 against observed 0.44–0.93).

### 3.2 One-parameter law (measured; `tail_law.out`, `kappa_fit.out`)

Law: P(a > s₁, b > s₂) = exp(−c·y − κ·(c·y)²), y = s₁ + s₂. Hence P(G₀ > x) = g(x) − x·g′(x), where g is the joint survival function.

Fitted on Singer 2048 only (κ = 0.0044). Observed / predicted counts of G₀ > x:

| Family, q | x = 8 | 12 | 16 | 20 | 24 |
|---|---|---|---|---|---|
| Singer 2048 (fit) | 4910 / 4783 | 840 / 844 | 110 / 132 | 17 / 18.9 | 2 / 2.5 |
| **Bose 2048 (test)** | **5281 / 5267** | **921 / 929** | **139 / 145** | **17 / 20.8** | **1 / 2.8** |
| Singer 1024 (test) | 859 / 869 | 113 / 153 | 12 / 24 | 1 / 3.4 | — |
| Bose 1024 (test) | 1077 / 1053 | 155 / 186 | 20 / 29 | 2 / 4.2 | — |
| Bose 729, p = 3 (test) | 193 / 194 | 7 / 16.7 | 0 / 1.2 | — | — |
| Singer 625, p = 5 (test) | 79 / 97 | 2 / 4.6 | — | — | — |

- Transfer across families at the same q: passes.
- Transfer across q: fails this way, because κ depends on q.

Per-family fits: κ_marg = 0.0176 / 0.0168 (Singer / Bose 512), 0.0108 / 0.0074 (1024), 0.0044 / 0.0050 (2048). For p = 2, **κ·q/m = 0.98, 0.93, 0.88**: κ ≈ 0.9·m/q (measured).

### 3.3 Push-pull: the two walls in the tail (measured)
- Observed joint/product P(a>s, b>s)/(P(a>s)·P(b>s)) at s = 4, 6, 8:
  - Singer 2048: 0.93, 0.83, 0.59;
  - Bose 2048: 0.92, 0.87, 0.56;
  - at q ≤ 1024: noisy (0.73–1.37).
- The law with one κ predicts exp(−2κc²s²), which is 0.87 at s = 8 for κ = 0.0044.
- The fitted κ_joint = 0.008–0.018 at q = 2048, 2–4 times κ_marg.
- **Reading (conjecture):** the two sides repel in the far tail more strongly than a single thinned window explains. In Jeromie's terms, the push from one wall and the pull at the other are coupled beyond the shared window: the dual flow has its own term. Statistics are thin (tens of images at s = 8).

### 3.4 What the thinning is: symmetry, not Sidon (measured; corrects my round-2 break)
- `rinv_tail.out`, all images, random full-orbit unions:

  | Set, q | x = 12 | x = 16 | x = 20 |
  |---|---|---|---|
  | rinv 2048, seed 1 / seed 2 | 853 / 829 | 143 / 138 | 18 / 16 |
  | Real Singer 2048 | 840 | 110 | 17 |
  | Independence | 946 | 165 | 27 |

  At q = 1024: rinv 138 / 128 and 16 / 21 against real 113 and 12.
- Push-pull in rinv: 0.40–0.89 at s = 8.
- So rinv's tail is **not** the independence law. The bulk of the thinning is present without any Sidon property. The real set is a little thinner still at x = 16 (110 against about 140, roughly 2.5 standard deviations).
- **Derived heuristic (finite orbit count).** An invariant set made of N full orbits of length ord_v(p) has, in the window of expected root count λ, a binomial rather than Poisson chance of emptiness. With each orbit able to land a root on either side:
  P(empty) ≈ (1 − λ/(2N))^{2N} = exp(−λ − λ²/(4N) − …), so **κ = 1/(4N) = ord_v(p)/(4k)**.
- Check:

  | Family, q | ord/(4k) | fitted κ |
  |---|---|---|
  | Singer 2048 | 0.0040 | 0.0044 |
  | Singer 1024 | 0.0073 | 0.0108 |
  | Singer 512 | 0.0132 | 0.0176 |
  | Bose 2048 | 0.0027 | 0.0050 |
  | Bose 729 (p = 3) | 0.0041 | 0.0090 |

  Right order and scaling for characteristic-2 Singer; Bose and odd p need about 2× more. **Partly explained.**
- **Consequence (derived):** κ·(c·t)² → 0 at the relevant scales t ≈ C·ln q, since κ ≈ m/q. **The thinning is a finite-size effect that vanishes as q grows.** The compound-Poisson fixed-point model is the right asymptotic law, up to this correction.

---

## 4. T2: the like-for-like record comparison and the inferred-rate observable

### 4.1 Full-breadth search (measured; `bubble_any.c`, `full_*.out`)
All images, bubbles up to 110 marks, invariant translate from the round-2 `break_eye` dump:

| q, family | images | best m | t | excess | holds the fixed point | Rokicki–Dogon |
|---|---|---|---|---|---|---|
| 2048 Singer | 54,498 | 3 | 38.2 | **16.6986** | yes | 16.70 (proj) |
| 2048 Bose | 60,016 | 2 | 33.9 | 15.0382 | yes | — |
| 4096 Singer | 139,968 | 6 | 48.3 | 18.7267 | yes | — |
| 4096 Bose | 138,240 | 12 | 63.5 | **19.8695** | yes | 19.87 (aff) |

The record at each power of two is reproduced exactly when the search breadth matches. Their published "# rulers" equals the exact image count M per family (e.g. 2^17 affine: 168,424,950 = φ(2^34 − 1)/68; 2^16 affine: 2^25 = φ(2^32 − 1)/64). So Rokicki–Dogon searched every image.

### 4.2 The inferred rate (measured; `record_ldp.py`)
- t·I(α) ≈ ln M; I_rec = ln(M_S + M_B)/t.
- I_cp(α) = sup_θ [θα − ½(e^θ/(2 − e^θ) − 1)], with θ < ln 2.

| Record | m | t | α | I_rec | I_cp(α) | ratio |
|---|---|---|---|---|---|---|
| 2^11 Singer | 3 | 38.2 | 0.078 | 0.305 | 0.320 | 0.95 |
| 2^12 Bose | 12 | 63.5 | 0.189 | 0.197 | 0.204 | 0.97 |
| 2^15 affine / projective | 18 / 13 | 86.2 / 82.4 | 0.21 / 0.16 | 0.195 / 0.204 | 0.189 / 0.231 | 1.03 / 0.89 |
| 2^16 affine / projective | 21 / 14 | 104.4 / 87.4 | 0.20 / 0.16 | 0.171 / 0.204 | 0.195 / 0.228 | 0.88 / 0.90 |
| 2^17 affine | 30 | 133.3 | 0.225 | 0.147 | 0.177 | **0.83** |
| 2^18 affine | 19 | 105.9 | 0.179 | 0.193 | 0.212 | 0.91 |

- **Reading:** the inferred rate stays within 0.83–1.03 of the model over 7 doublings.
- A power-law excess N^ε would need t to grow like a power of q at fixed α, so I_rec = ln M/t → 0.
- **The observable does not move toward 0** (measured). The decline from about 0.96 to 0.90 matches the vanishing finite-orbit term: κ(ct)²/t is about +13% of the rate at 2^11 and +1% at 2^17 (derived from §3.4, heuristic).
- **Caveat:** the polynomial prefactor of the large deviation (∝ t^m-type) also enters I_rec. It lowers I_rec below I_cp at small α (m = 0: 0.374 against 0.5, matching the Gamma(2) prefactor). So ratios across different α are compared at first order only.

### 4.3 The large-deviation curve inside one search (measured)
For each m, the best bubble over all images gives a point (α_m, I_rec,m) (`record_ldp.py`, second table). Singer and Bose at 2048 and 4096 lie on one common curve: for example at m = 16, I_rec = 0.193, 0.192, 0.187, 0.176.
- Against I_cp: real below at α < 0.1 (the prefactor) and above at α > 0.15 (thinning; deep-deficit windows are rarer than compound Poisson).
- **The curve belongs to the symmetry, not the family.** That is the like-for-like T2 object: it should be measured at q = 2^13, 2^14 to see whether it moves.

---

## 5. Sidon-conditioned symmetric baseline (measured)
- `greedy_invariant_sidon.out`: random greedy unions of doubling orbits kept Sidon reach 36–65, 66, 98–101, 162, 270–290 marks at q = 2^6 … 2^10. That is 0.74 → 0.28 of k, about 1.1·(v ln v)^{1/3}.
- At q = 64, two of five seeds found a full perfect difference set (65 marks): the greedy stumbled onto the Singer set itself.
- **A full-size Sidon-conditioned baseline cannot be sampled this way. Failed this way.**
- Density-matched comparison at q = 1024 (`matched_baseline.out`): greedy Sidon (275 marks) and rinv (270 marks), all 9,900 images.

  | Set | x = 12 (obs / independence) | x = 16 (obs / independence) | push-pull s = 4, 6, 8 |
  |---|---|---|---|
  | Greedy Sidon | 121 / 172 | 16 / 30 | 0.74, 0.62, 0.47 |
  | rinv | 86 / 172 | 9 / 30 | 0.72, 0.29, 0.00 |

  Both are thinned and both anti-correlate. At low density the Sidon property does not create the thinning; the orbit structure does (9 orbits here, so κ is large). This agrees with §3.4.

---

## 6. Open Math run suggestions (Jeromie leads; suggestions only)
1. **Rebuild the 2^17 affine record.** Use Rokicki–Dogon's `getruler.cpp` and the affine modular-ruler files for q = 2^17. Read the multiplier and the cut, and check that the bubble holds the doubling fixed point.
   - Calibration first: rebuild 2^12 affine, which must give 4084 marks, excess 19.8695, m = 12, bubble t = 63.49 (`full_B4096.out`).
2. **The large-deviation curve at 2^13 and 2^14,** with `bubble_any.c` (all images, m ≤ 110).
   - Calibration: Singer 2048 must give 16.6986 at m = 3.
   - Eye: I_rec,m against α for every m; does the curve move toward lower rates (a power-law signal) or stay put (log law)?
3. **κ for Bose and odd p:** fit κ per family at q = 4096 and q = 3^7, and test κ = ord/(4k) against the round-3 factor-2 discrepancy.
4. **Sixth moment at larger q:** M6 for prime v up to q ≈ 2000 (cost k³ for T, then a transform of length v).
   - Calibration: q = 293 must give M6 = 15.05, M10 = 1023.

---

## WHAT A BREAKER SHOULD ATTACK FIRST

1. **The finite-orbit mechanism (§3.4).** It fits characteristic-2 Singer within 10–35% but misses Bose and odd p by about 2×. Either the count of independent roots is wrong (two sides, multiplier −1, the Bose missing class), or a different term dominates there. If it falls, the claim "thinning vanishes as q grows" falls with it.
2. **The inferred rate (§4.2) ignores large-deviation prefactors** and mixes α values. A breaker could compute the compound-Poisson model's exact finite-M best excess (simulation of the model with the same M and bubble rules) and compare like for like. The 0.83–1.03 band could then move.
3. **κ_joint at 2–4 × κ_marg (§3.3)** rests on tens of images at s = 8. Repeat with seeds and at q = 4096 before reading anything into the push-pull term.
4. **"Rokicki–Dogon searched all images"** rests on matching "# rulers" to exact M for two rows (2^16, 2^17 affine). Check the other rows. The two inconsistent projective rows are excluded; a breaker should find out which field is wrong.
5. **Third-rung exclusion arguments (§2.2) are about natural formulations,** not a proof that no bounded-complexity model exists. In particular the moment-based exclusion of a bounded-rank sheaf uses h as if it were a geometric parameter; it is not. A clever change of variables could still exist.
6. **rinv used full orbits only** (62 at q = 2048, 34 at 1024), so its size differs from k by a few marks. The real-versus-rinv difference at x = 16 (110 against about 140) is the only Sidon-specific reading left, and it is about 2.5 standard deviations.
7. **The 2^17 reading (§0 item 6)** is from the published row only: no multiplier, and the bubble location is inferred, not checked.
8. **Atlas mappings are structural only** (B194, B79/B35, B196, B104, B151, B20, B182). The B104 statement (order 6) is a derived Hölder fact; the card supplies no proof of the moment bound.

### Files (all in `/home/claude/bb/false_r3/`)
- Code: `bubble_any.c` (binary `bubble_any`), `record_ldp.py`, `tail_law.py` (version 3), `kappa_fit.py`, `rinv_tail.py`, `rung3_moments.py`, `greedy_invariant_sidon.py`, `matched_baseline.py`.
- Outputs: `full_S2048.out`, `full_B2048.out`, `full_S4096.out`, `full_B4096.out`, `tail_law.out`, `kappa_fit.out`, `rinv_tail.out`, `rung3_moments.out`, `greedy_invariant_sidon.out`, `matched_baseline.out`.
- Uses the round-2 binary `/home/claude/bb/false_r2/break_eye` (dump mode, seed 1) for invariant translates.
- `full_S2048.out` also carries `break_eye`'s three stderr lines at its end (harmless).
