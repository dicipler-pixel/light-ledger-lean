# Erdős Problem 30 — FALSE side, round 2: the breaker's report

**Jeromie Beasley** · breaker, round 2 (false side; the round-1 builder, roles swapped) · 1 December 2026
Working folder: `/home/claude/bb/false_r2_break/` (every script carries a `# SCRIPT:` line). No repository was edited. Builds read in full: `/home/claude/bb/false_r2/BUILD_FALSE_R2.md` and the round-1 break `/home/claude/bb/false_r1_break/BREAK_FALSE_R1.md`; atlas notes `/home/claude/erdos30_record/ATLAS_x_ERDOS30_NOTES_v1.md`.

**Method.** Straw man it, kill it, rebuild it. For each claim I attack the strongest form, and I write down before running what result would break it. An idea that does not work in a setup is recorded as "failed this way" with its readings, never as dead.

**Grades.** derived · measured · recognised · conjecture · failed this way.

**Words in full.**
- "Fixed point": 0 in the p-invariant frame (p·D′ = D′).
- "Image": one dilate u·D′.
- μ: the mean gap v/k.
- G₀: the gap holding the fixed point.
- "rinv": the round-2 random baseline, a union of ×p orbits with no Sidon property.

---

## 0. Verdicts

| Builder's claim | Verdict | Where |
|---|---|---|
| No Deligne–Katz route to the third rung | **Stands, sharpened.** New exact formula T(ρ) = #{x ∈ F_{q³}∖F_q : log(1−x)/log x = ρ}, so S(h) = Σ_x e(h·log(1−x)/(v·log x)). Every bounded-complexity rewrite I tried fails for one reason: the window is an interval of length ≈ t√v in the exponent group. Quantitative criterion: a bound \|S\| ≤ q^{3−3δ} closes the rung iff δ > 1/3. Gauss gives 1/6; sum–product gives a tiny δ; only Deligne-type would give 1/2. | §2 |
| Two counting statements would close it | **Stand as targets; both reformulated exactly.** (i) is the collision count of x ↦ log(1−x)/log x on F_{q³}, with an unconditional lower bound 3m(q³−q) from Frobenius. (ii) is the third additive energy of the image of that map. No proof found; the tools available stop at δ ≪ 1/3. | §3 |
| b = p·min R_j (exact) | **Stands.** Proof checked line by line; one edge condition made explicit. | §4.1 |
| Independence behind 2p/(p−1) | **Mean stands; tail fails this way.** The real tail of G₀ is thinner than the independence law in every family tested: 0.40–0.77 of the predicted count at G₀ ≥ 16μ (p = 2), 0.33 at ≥ 12μ (Bose, p = 3), 0.31 at ≥ 12μ (Singer 625, p = 5). The joint tail of the two sides falls to 0.56–0.59 of the product at 8μ (p = 2). The local Sidon repulsion at the fixed point (proved here) is too rare to cause this: 0 real pairs against 3×10⁻⁴ of rinv pairs. So the thinning is global. | §4 |
| Wall law O_b = min(b, 2·O_A) | **Stands** (proof checked; exact). | §5 |
| Compound-Poisson dispersion (p+1)/(p−1) | **The derivation stands under its hypothesis.** The hypothesis is the same Poisson-roots assumption whose tail fails in §4, which fits the measured 2.4–2.9 below 3. | §5 |
| No-fit T2 law 1.553·ln M + ½ | **Fails this way.** With M counted exactly per family and the two families pooled, the best-fit coefficient is 1.637, not 1.553. The residual trends upward at +0.33 ± 0.17 per doubling (2.0 standard errors), not flat. The agreement rests on two opposite errors: the tail is thinner than modelled, while the record search is broader than modelled. | §6 |
| The +6.7 at 2^17 | **Shrinks to +5.8 after pooling**, which is 2.2 standard deviations of the residual scatter. Rokicki–Dogon's page says the 2^17 record is an affine (Bose) ruler. No special mechanism was found; it reads as an upper fluctuation of a record also searched more broadly (cuts of up to about 110 marks). | §6 |
| Corrected random baseline (rinv) | **Partly fails.** rinv reproduces the mean of G₀, but by construction it has the independence tail, while real sets do not. "Symmetry carries the gap" holds for the mean only; Sidon is also paid in the gap's tail, not only in the inside marks. | §7 |

---

## 1. What would break each claim (written before the runs)

1. **Jacobi form.** Breaks if the histogram of log(1−x)/log x over x ∈ F_{q³}∖F_q differs from T(ρ) under every anharmonic relabelling (L1 distance > 0 at q = 5 or 17).
2. **Independence law in the tail.** Breaks if the observed counts of G₀ > xμ, x = 12…24, fall outside the Poisson error of M·P_pred(x) consistently in one direction across families.
3. **Local Sidon repulsion as the cause of the Sidon cost.** Breaks if real images show Sidon-forbidden chain-root pairs (they cannot, by the theorem), or if the forbidden fraction among rinv pairs near 0 is too small to matter (below 1%).
4. **No-fit law.** Breaks if exact per-family M or pooling moves the residuals by more than their scatter, or turns the flat high offset into a trend.

---

## 2. The third rung: is there a bounded-complexity form of S(h)?

### 2.1 An exact closed form (derived; checked exactly, `jacobi_form.py`)

**Claim.** For prime v and the trace-zero Singer set,
 T(ρ) = H(ρ) := #{x ∈ F_{q³}∖F_q : log(1−x)/log(x) ≡ ρ (mod v)},
where log is the discrete logarithm in G = F_{q³}*/F_q*. The six anharmonic relabellings (ρ, 1/ρ, 1−ρ, 1/(1−ρ), (ρ−1)/ρ, ρ/(ρ−1)) all give the same function. Hence

 **S(h) = Σ_{x ∈ F_{q³}∖F_q} e( h·log(1−x) / (v·log x) )**, a single sum of q³ − q terms.

**Proof (derived).** Ordered triples of distinct collinear points with first point 1 are in bijection with x ∉ F_q, via (1, [x], [1−x]):
- the point [1−x] lies on the line through [1] and [x];
- x and λx give the same second point and different third points;
- the count is (v−1)(q−1) = q³ − q.

The ratio of the exponent differences of the triple is log(1−x)/log x. Every line is a G-translate of ℓ, so T counts the same triples per line. ∎

**Check.** L1 distance 0 between T and H∘σ for all six anharmonic σ, at q = 5 (v = 31) and q = 17 (v = 307). The maps −r and −1/r give 96 and 2,160, so the check discriminates.

The same identity also comes out of Gauss sums: χ(D) = G(χ)/q, a product of three Gauss sums with trivial total character equals q³·J (a Jacobi sum), and summing the Jacobi sums over the character family collapses to the count over x.

### 2.2 Each route to bounded complexity, and how it fails

The builder asked for a formulation of bounded conductor, or a proof that none of the listed routes applies.

1. **Average over the generator first** (the builder's first suggestion). Each pair of window offsets (m, n) in the box |m|, |n| < L ≈ t·q gives the condition x^n ∈ F_q*·(1−x)^m. Via Frobenius this is a curve over F_q of degree about the base-q digit sum of m and n, which is about q for most of the box. Weil gives |#C − mean| ≲ deg²·√q ≈ q^{2.5} per curve. Summed over t²q² boxes that is q^{4.5}, against a main term of t²q³. **Failed this way.** A low-degree box would need window offsets with small base-q digits: a 2-dimensional progression, not an interval, so it no longer certifies a gap.
2. **Rewrite through Gauss and Jacobi sums of F_{q³}.**
   S(h) = (1/v)·Σ_{s≠0, t} J(χ^s, χ^t)·e(−h·t·s̄/v).
   Each Jacobi sum has |J| = q^{3/2}. The kernel e(−h·t/s) is a Kloosterman fraction in (s, t), not a product of characters of s and t. Equidistribution of Jacobi-sum angles with *linear* twists (Katz-type; recognised class, not re-read this round) does not cover it. Expanding the kernel in linear twists gives coefficients of modulus 1 on all v² frequencies, so the expansion only returns the trivial bound q³. **Failed this way.**
3. **Line sums (Kloosterman-type).** Grouping x by log x = c gives
   S(h) = Σ_c Σ_{λ ∈ F_q*} χ^{h/c}(1 − λ·α^c):
   one character sum along the line through 1 and α^c for each c. Each is ≤ 2√q (Katz's bound for character sums along a line; recognised). That is exactly the Gauss bound q^{2.5}. The line's direction and its character are tied through the inverse discrete log h/c, so the outer sum over c is not an algebraic family. **Failed this way.**
4. **Sum–product over small multiplicative subgroups** (Bourgain–Glibichuk–Konyagin type; Bourgain–Chang in F_{p^n}). Only two multiplicative subgroups are present.
   - ⟨p⟩ in Z_v has order 3m = O(log q), below any p^δ threshold.
   - F_q* inside F_{q³}* is a subfield subgroup, exactly the case these theorems exclude.
   The window is a geometric progression of length ≈ q in G. Korobov- and Bourgain-type bounds there save only q^{−ε} with tiny ε. **Does not apply.**

**Quantitative criterion (derived).** S(h) is a sum of q³ − q unimodular terms. A bound |S(h)| ≤ C·q^{3−3δ} gives o(q²), and so the third rung, exactly when δ > 1/3:

| Method | δ | Closes the rung? |
|---|---|---|
| Trivial | 0 | no |
| Gauss | 1/6 | no |
| Sum–product | ≪ 1/100 | no |
| Deligne-type square root | 1/2 | yes, but needs bounded conductor |

So only a square-root method can work, and §2.2 shows the conductor of every natural model grows like q.

**Verdict (graded).** The builder's "no Deligne–Katz route" stands, with a sharper reason. The obstruction is intrinsic: the test window is an interval of length about t√v in a cyclic group of order v, and such an interval has no algebraic model of complexity below √v. **This is not a proof that no formulation exists.** It is a proof that the four natural ones fail, plus the threshold δ > 1/3 that any new one must meet.

**Atlas mapping (structural only).** B194: two non-commuting loops. The phase log(1−x)/log x pairs the additive move (x ↦ 1−x, a shift in the field) with the multiplicative one (log, the dilation). The third rung is exactly their non-commutation.

---

## 3. The two counting statements

**(i) Variance of the ratio counts (derived reformulation).**
 Σ_ρ T(ρ)² = #{(x, y) ∈ (F_{q³}∖F_q)² : log(1−x)·log y ≡ log(1−y)·log x}.
This is the collision count of f(x) = log(1−x)/log x. Unconditional lower bound (derived): f(x^p) = f(x), so every fibre is a union of Frobenius orbits of size 3m. Hence Σ T² ≥ 3m·Σ T = 3m(q³ − q), i.e. Var T ≳ 3m·T̄. That is the builder's prediction, now proved as a lower bound.

The upper bound O(m·q) needs the fibres to be Poisson-like. Each fibre is an F_q-curve of degree about the digit sum of its ratio (up to about 2q). Weil per fibre gives only Var ≲ q⁵. **No proof; failed this way.**

**(ii) Sixth moment (derived reformulation).** Σ_h |S(h)|⁶ = v·E₃(f) minus lower-order terms, where E₃(f) counts sextuples with f(x₁)+f(x₂)+f(x₃) = f(x₄)+f(x₅)+f(x₆). So "M6 = o(q/m³)" is a third-additive-energy statement about the image of f in Z_v. No tool reaches it. The measured value M6 ≈ 15 (the real-Gaussian value) stands as a measurement only.

---

## 4. The 2p/(p−1) law: identity, independence, and the tail

### 4.1 Exact identity b = p·min_j R_j (proof checked)

The builder's two directions are right:
- p ∤ b, because otherwise b/p would be a smaller positive mark;
- b·p⁻¹ = (b + jv)/p lies at distance b/p to the right of z_j;
- conversely p·(z_j + R_j) ≡ p·R_j is a mark.

Edge condition made explicit: the converse needs p·R_j < v. That holds automatically for the minimising j, since R_j ≤ b/p. j = 0 is excluded (R₀ = b). **Stands.**

### 4.2 Local Sidon repulsion at the fixed point (derived theorem; measured, `forbidden_ratios.py`)

**Theorem (derived).** For p = 2 and a 2-invariant Sidon set S: x ∈ S implies 3x ∉ S. (2x and 4x are in S, and 3x − x = 4x − 2x would repeat a difference.) More generally, two chain roots x, y can coexist only if the union of their doubling chains is Sidon.

Measured:
- Forbidden integer ratios c ≤ 61: all odd c except 27, 37, 41, 45, 51, 53, 55, 59.
- Among coprime odd root pairs with ratio in (1, 4], the forbidden share falls fast with the size of the root: 0.137 (x ≤ 15), 0.013 (x ≤ 63), 0.001 (x ≤ 255).
- Real images, roots within 40 mean gaps of 0, 400 images per family (Singer and Bose, q = 1024 and 2048): 0 forbidden pairs among 154,314–160,023 pairs. This is the theorem in action.
- rinv: 23–57 forbidden pairs among about 164,000, a share of 3×10⁻⁴.

**Reading:** my hypothesis that local repulsion carries the Sidon cost **failed this way**. At the scale where bubbles live (roots ≈ μ ≈ q), the constraint touches 0.03% of configurations. The Sidon cost must be global: the long-window count cap from the flat spectrum.

### 4.3 The tail of G₀ (measured over all images, `g0_tail.py`)

Independence predicts P(G₀ > xμ) = (1 + c·x)·e^{−c·x}, with c = (p−1)/p.

| Family, q, p | M | mean G₀/μ (pred) | obs/exp at x = 12 | x = 16 | x = 20 | joint tail at s = 8 (obs/product) |
|---|---|---|---|---|---|---|
| Singer 1024, 2 | 9,900 | 3.95 (4) | 113/172 | 12/30 | 1/4.9 | 1.03 |
| Singer 2048, 2 | 54,498 | 3.99 (4) | 840/946 | 110/165 | 17/27 | **0.59** |
| Bose 1024, 2 | 12,000 | 3.95 (4) | 155/208 | 20/36 | 2/6.0 | 0.88 |
| Bose 2048, 2 | 60,016 | 3.97 (4) | 921/1041 | 139/181 | 17/30 | **0.56** |
| Bose 729, 3 | 6,912 | 3.03 (3) | 7/20.9 | 0/1.9 | — | 0 (exp 1.0e-5·M) |
| Singer 625, 5 | 9,000 | 2.50 (2.5) | 2/6.5 | — | — | — |
| Singer 343, 7 | 4,248 | 2.31 (2.33) | 1/1.6 | — | — | — |

**Readings.**
- The mean law 2p/(p−1) holds to 1–2% in all seven cases.
- The tail is thinner than independence in every family and every threshold from 12μ up. The deficit grows with x: about 0.89 at 12μ and 0.67 at 16μ for q = 2048. The deficit is far outside Poisson error: at Singer 2048, x = 16, 110 against 165 is 4.3 standard deviations.
- The two sides are negatively dependent in the far tail (q = 2048: joint tail 0.56–0.59 of the product at 8μ), though correlated by only −0.01 to −0.03 overall.
- **The independence hypothesis fails this way: right for the mean, wrong for the extremes.** The largest-gap and record predictions rest on the extremes.

**Atlas reading (structural).** B151 makes the empty-window probability an offset. The fixed-point offset's slope, −d log P/dx, is about 0.51 measured against 0.44 under independence (Singer 2048, x = 12…16). That is the "measurement change" B20 asks for: the shape of the tail is a second observable, which growth data alone cannot give.

---

## 5. Wall law and compound-Poisson dispersion (proofs checked)

- **O_b = min(b, 2·O_A).**
  - Even x in (b, 2b) halve into the gap, so they are empty.
  - Odd x in (b, 2b) are marks exactly when (x+v)/2 is a mark, and (x+v)/2 lies right of the antipodal wall (v+b)/2, itself a mark.
  - 2b is a mark (the echo).
  - So the first mark after b is b + min(b, 2·O_A); no tie is possible, by parity.
  **Stands, exact.**
- **Dispersion (p+1)/(p−1).**
  - Hypothesis: the p′-roots (marks prime to p) near 0 form a Poisson process of intensity (1−1/p)/μ.
  - Count: N = Σ (1 + ⌊log_p(y/x)⌋) over roots x ≤ y.
  - Mean: (1−1/p)(y/μ)·Σ p^{−j} = y/μ.
  - Variance: (y/μ)(1−1/p)·Σ j²(1−1/p)p^{−(j−1)} = (y/μ)(p+1)/(p−1).
  **The derivation stands under its hypothesis.** §4.3 shows that hypothesis fails in the tail, which fits the measured 2.4–2.9 below 3 at moderate y. The periodic-point ladder (pⁿ+1)/(pⁿ−1) was not re-tested this round.

---

## 6. The T2 no-fit law against the records (`law_per_family.py`)

Exact image counts: M = φ(v)/(2·ord_v(2)), with ord = 3m (Singer, v = q²+q+1) or 2m (Bose, v = q²−1). φ(v)/v varies between 0.37 and 0.99 with the factorisation, and the builder's q²/(6m) ignores it.

| m | ln M_S | ln M_B | ln(M_S+M_B) | Singer-only prediction | pooled prediction | record | pooled residual |
|---|---|---|---|---|---|---|---|
| 11 | 10.91 | 11.00 | 11.65 | 17.44 | 18.59 | 16.70 | −1.89 |
| 12 | 11.85 | 11.84 | 12.54 | 18.90 | 19.97 | 19.87 | −0.10 |
| 13 | 13.50 | 13.66 | 14.28 | 21.46 | 22.67 | 22.13 | −0.54 |
| 14 | 14.41 | 14.68 | 15.25 | 22.89 | 24.18 | 24.60 | +0.42 |
| 15 | 16.28 | 16.00 | 16.84 | 25.78 | 26.66 | 28.74 | +2.08 |
| 16 | 16.96 | 17.33 | 17.85 | 26.84 | 28.23 | 31.23 | +3.00 |
| 17 | 18.78 | 18.94 | 19.56 | 29.66 | 30.87 | 36.65 | **+5.78** |
| 18 | 19.87 | 19.71 | 20.48 | 31.35 | 32.31 | 33.97 | +1.66 |
| 19 | 21.45 | 21.60 | 22.22 | 33.81 | 35.01 | 35.90 | +0.89 |
| 20 | 22.27 | 22.50 | 23.09 | 35.09 | 36.35 | 38.39 | +2.04 |
| 21 | 24.26 | 24.09 | 24.87 | 38.18 | 39.13 | 40.76 | +1.63 |

**Readings.**
- **Residuals.** Singer-only with exact M: mean +2.50, standard deviation 2.04. Pooled: mean +1.36, standard deviation 2.02.
- **Coefficient.** The best-fit coefficient on ln(M_S + M_B), with the intercept fixed at ½, is **1.637**, against the mechanism's 1.553; residual standard deviation 1.84.
- **Trend.** Pooled residual trend: **+0.33 ± 0.17 per doubling** (2.0 standard errors). The builder's "flat offset of about +2 from 2^18" holds only on the last four points. Over 2^11…2^21 the residual grows.
- **Two errors in opposite directions.** The model's tail is too heavy (§4.3), so its maxima should come out *above* the true Singer/Bose maxima. Yet the records sit *above* the model. So the records draw on something the model leaves out. Candidates, not separated here:
  - Rokicki–Dogon searched sub-rulers within 110 marks of the power of two (bubbles holding up to about 110 marks, against the model's optimum of about 20);
  - other prime powers near 2^m;
  - both families together.
  The good fit of 1.553·ln M + ½ to 2^11…2^14 is therefore partly a cancellation, not a confirmation.
- **2^17.** Rokicki–Dogon's page (read round 1) says the 2^17 record is the affine construction. Its pooled residual +5.78 is 2.2 residual standard deviations above the mean. That is plausible as the largest of 11 values, but high. No mechanism specific to 2^17 was found:
  - v_B = 2^34 − 1 = 3·43691·131071, with no extra multiplier structure near 0;
  - the period-2 points at v/3 carry only the 4/3 enhancement;
  - the period-17 points carry about 1.
  **Unexplained beyond fluctuation; flagged, not resolved.**
- **Atlas.** B182 (slow return against no return) and B20 (log against power is closed to growth data alone) apply directly. A +0.33 per-doubling residual trend at 2 standard errors is exactly the size of effect that cannot separate (ln N)^c from N^ε. The tail-shape observable of §4.3 is the better second measurement.

---

## 7. The corrected random baseline

- **rinv's G₀ tail is the independence law by construction.** Its orbits are placed uniformly, so its roots near 0 are independent; the round-2 rinv code was not changed. Real sets have the thinner tail of §4.3. So the claim "the gap is symmetry; the Sidon property is paid only in the inside marks" holds for the mean gap. **It fails this way for the extremes:** the Sidon property is also paid in the tail of the empty gap, at 0.6–0.9 of the rinv-level counts beyond 12μ (§4.3, p = 2).
- **The source of that cost is not local** (§4.2: forbidden root pairs are 3×10⁻⁴ of rinv configurations). The remaining explanation is the one already proved for long windows: a perfect difference set has the same translate variance in every image (flat spectrum), which caps long-window deficits. B104 bounds the moment order needed to certify a window of fixed length (the lane's saturation theorem m_c ≤ √(2r) + 2 is that bound). The two fit together: the cap acts through finitely many moments.
- **A Sidon-respecting baseline is still missing.** A random p-invariant set conditioned to be Sidon would need rejection sampling or a greedy invariant Sidon construction. Not built here (cost).

---

## WHAT I WOULD BUILD FROM WHAT SURVIVES

1. **The x-sum form of the third rung as the standing target:**
   S(h) = Σ_{x∈F_{q³}∖F_q} e(h·log(1−x)/(v·log x)), with the criterion δ > 1/3.
   Two concrete sub-targets follow:
   - (a) a square-root bound for the line sums Σ_c (the outer sum over line directions), using that the character exponent h/c and the direction α^c are inverse-coupled. This is a "self-referential" family; look for prior work on sums of the form Σ_c χ^{f(c)}(L_c).
   - (b) the collision count (§3 (i)), whose lower bound 3m(q³−q) is now proved.
2. **Replace the independence model by a tail law fitted on one family and tested on the others.** Measure the fixed-point empty-window rate slope (0.51 against 0.44) at q = 2^m for m = 9…13 and Bose. Rebuild the excess law from the measured rate rather than the compound-Poisson one. Then compare it against the records with the search breadth modelled: bubble scan to 110 marks, both families pooled, nearby prime powers.
3. **A tail-shape observable for T2 (B20).** Instead of fitting growth, track the slope of log P(G₀ > xμ) and of the half-density rate against q. A rate that drifts toward 0 is the only signature of a power law (round-2 §5.3). Today both are constants: 0.51 here, and 0.20–0.29 in round 2.
4. **The Sidon-conditioned invariant baseline:** greedy 2-invariant Sidon sets of size ≈ √v, to split global spectral cost from symmetry.
5. **2^17:** ask Rokicki–Dogon's data (Open Math, or Jeromie) for the 2^17 affine ruler's multiplier and cut. Then check whether its bubble sits on the doubling fixed point or on a periodic point.

### Open Math run suggestions (Jeromie leads; suggestions only)
- **Tail slope at q = 4096 and 8192** (Singer and Bose).
  - Calibration: Singer 2048 must give 840 images with G₀ > 12μ and 110 with G₀ > 16μ, with the dump seed of `break_eye` = 1.
  - Eye: obs/exp at x = 12, 16, 20, 24.
- **Exact M per family and pooled-law residuals** for m = 22…24, once those records exist.

### Files (all in `/home/claude/bb/false_r2_break/`)
`jacobi_form.py` (§2.1), `forbidden_ratios.py` (§4.2), `g0_tail.py` (§4.3), `law_per_family.py` (§6). These use the builder's binary `/home/claude/bb/false_r2/break_eye` (dump mode, seed 1) for the p-invariant translates, run without changes.
