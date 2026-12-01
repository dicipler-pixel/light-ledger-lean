# Erdős Problem 30 — FALSE side, round 2: the build

**Jeromie Beasley** · builder round 2 (false side; the round-1 breaker, roles swapped) · 1 December 2026
Working folder: `/home/claude/bb/false_r2/` (every script carries a `# SCRIPT:` line). No repository was edited.

Grades: **derived** (proved here, step by step) · **measured** (computed, finite range) · **recognised** (known result, source named) · **conjecture** · **failed this way** (did not work in this setup; kept with its readings).
Words in full: "fixed point" = the point 0 of Z_v fixed by multiplication by the characteristic p, after translating so that p·D′ = D′; "antipode" = (v+1)/2, the half of 1 modulo v; "image" = a dilate u·D′; "bubble" = the open arc cut out; "walls" = the marks bounding it; μ = v/k, the mean gap; "rinv" = a random union of ×p orbits of exactly k marks (symmetric, not Sidon).

---

## 0. Results, in order of weight

1. **The third rung of T1 cannot be closed by Deligne–Katz in any form found here, and the failing hypothesis is named exactly (derived).** S(h) is written exactly as a character sum over the 3-dimensional set ℓ × G (ℓ the Singer line, G = F_{q³}*/F_q*). The summand is e(h·log_P(X/Y_P)/v): an additive character of a *ratio of two discrete logarithms*. That is not a fixed character composed with a regular map, so it is not the trace function of a sheaf of bounded conductor. Sliced by ratio ρ instead, each slice is a genuine variety V_ρ, but its degree is the base-q digit sum of ρ, up to about 2q: complexity unbounded in q. And ρ ↦ V_ρ is not an algebraic family, so the double sum has no single variety. **Measured:** the slices behave far better than their degree allows. The deviation of #V_ρ from its mean is √(3·mean) whatever the degree proxy (19.7 against 19.8 at q = 131; 33.2 against 34.0 at q = 383), except at the three progression ratios 2, 1/2, −1, where #V_ρ = 0.
2. **Exact structure of S(h) and a proved conditional route (derived + measured).**
   - Frobenius lumping: ratio counts T(ρ) are multiples of 3m (q = p^m); 100% in every q measured.
   - Anharmonic symmetry: T(ρ) = T(1−ρ) = T(1/ρ), checked exactly. It forces S(h)·e(−h/2v) to be real.
   - Prediction rms|S| = √(3m)·q^{1.5}: measured 0.93–1.03 of it for q = 8 … 677, **including q = 512 (m = 9, ratio 1.02)**.
   - Normalised moments M4 ≈ 3.0 and M6 ≈ 15.0: the real-Gaussian values, as the realness predicts.
   - Hölder gives max|S| ≤ ((v−1)·M6)^{1/6}·rms. So **the third rung follows from two counting statements:** variance of T(ρ) = O(m·q), and M6 = o(q/m³). Both are measured to hold with large margin. Neither is proved.
3. **The 2p/(p−1) law: exact identity plus a one-line conditional theorem (derived; measured hypotheses).** b = p·min_j R_j and a = p·min_j L_j exactly, where R_j, L_j are the distances from the p−1 real points jv/p to the nearest marks. If these 2(p−1) distances are asymptotically independent exponentials with mean μ, then G₀/μ → (p/(p−1))·Gamma(2), mean 2p/(p−1). Measured: means 0.95–1.02, correlations at most 0.08 in absolute value; G₀ means 2.30–4.01 against 2.33–4.
4. **The dual flow, exact, with the back-reaction across the orbit (derived; 0 violations in 29,376 walls).**
   - **Wall law:** O_b = min(b, 2·O_A). The push is twice the antipodal outer gap; the pull is the forced echo 2b.
   - **Bubble-doubling law:** expanding (−a, b) to (−2a, 2b) changes the excess by (a+b)/(2q) − 2 − N_L − N_R, where N_L and N_R are exact counts at the antipode. The mean is −2.0, so in characteristic 2 doubling is length-neutral; only the two echo walls cost. For p ≥ 3 the drift is (p−1)(a+b)/μ·(1/2 − (p−1)/p) − 2. Measured −3.13/−2.93, −4.81/−5.09 and −6.89 against predicted −3.00/−2.99, −4.82/−5.05 and −6.92.
   - **Compound-Poisson fixed point:** the count near 0 has dispersion (p+1)/(p−1) (3, 2, 1.5, 1.33). Measured 2.9, 1.8–1.97, 1.3–1.5 and 1.26–1.32.
   - **The same resonance at every periodic point of x ↦ px on the circle,** with dispersion (pⁿ+1)/(pⁿ−1). Found by accident: my "generic" control v/3 is a period-2 point for p = 2, and it read 1.45–1.67 against the predicted 5/3.
5. **T2 sharpened: a parameter-free law, and a mechanism reason why no power appears (derived heuristic + measured).** The fixed-point compound-Poisson model predicts best excess ≈ 1.553·ln M + 1/2, with M the number of images, and no fitted constant. It predicts an inside-mark gain of 1.55; measured 1.31–1.53. Against the records it gives 17.68 / 19.69 / 21.72 / 23.76 for q = 2^11…2^14; the records are 16.70 / 19.87 / 22.13 / 24.60. Above 2^14 the records sit about +2 higher, and that offset does not grow from 2^18 to 2^21.
   - A power law needs half-density windows whose probability is not exponentially small. The half-density rate is Poisson-like for Singer sets (0.20–0.29 for t = 8…40, Singer = random within 0.015). At the fixed point it is 0.056: a bounded constant, because every multiplier resonance has a geometric chain law.
   - The record increments per doubling (2.41 ± 2.08, trend −0.16 ± 0.24) disfavour the fitted power law (+0.22) only at about 1.6 standard errors. The fitted laws separate by 3 residual standard deviations only at q ≈ 2^23 (log against power) and 2^29 (log against polylog).
6. **The symmetric random baseline, repaired; what is Sidon and what is symmetry (measured; corrects my own round-1 claim).** Round 1's random orbit unions did not have exactly k marks, and the best-excess image was biased toward smaller sets. With exactly k marks, rinv still matches the real sets on the gap:
   - fixed-point gap 3.94–4.01 against 3.95–3.99;
   - empty-bubble excess at q = 2048: 14.61 against 15.13 (Singer) and 14.18 against 13.72 (Bose).

   But rinv beats them on the **inside-mark gain**: 2.6–5.0 against 0.0–2.1. Best-excess differences at 2048 shrink from round 1's +4.6 to +0.55 (Singer) and +2.17 (Bose). **The gap is symmetry; the Sidon property is paid in the marks inside the bubble,** because Sidon sets cap long-window count deficits.

---

## 1. Atlas first: where each item sits on Jeromie Beasley's cards (structural mappings only, flagged)

Read in full: `/home/claude/erdos30_reads/atlas.txt` (212 cards plus extensions), and the full card texts for B75, B98, B100 and B196 in `cards_v5_parsed.json`. The mappings below compare structure only; no card's theorem is imported into a proof.

| Item | Cards | How the item maps |
|---|---|---|
| 1, third rung | **B196** (a zeta zero leaves the circle exactly when its prime-trace recurrence has a minimal solution; the Ramanujan bound \|λ\| ≤ 2√q is square-root cancellation) | rms\|S\| = √(3m)·q^{1.5}: square-root cancellation over about q³ terms, times the Frobenius multiplicity 3m. In the card's words the measured S sits **on the bound**, and the only coherent (non-cancelling) part detected is the Frobenius lumping. B196 also marks the boundary of the analogy: its bound comes from a fixed (q+1)-regular structure, while here the complexity grows with q (§2.3) |
| 1 | **B35** (phase crosses what amplitude cannot), **B79** (take the phase), B206 (the books see only the first overlap), B197 (a third ordered record keeps the cubic coefficient both books erase) | Gauss sums are the amplitude (√q each, too weak). The phase of S(h) is locked: S(h)·e(−h/2v) is real (§2.2). The third rung is exactly B197's "third ordered arrival record" |
| 1 | B126, B104 (finitely many probes fix it; silence certified by finitely many moments), I05 (an FFT can nominate, not reject) | Bonferroni: finitely many rungs per target. Moments M4 and M6 as a certificate route (§2.4). The FFT measurements here nominate; they prove nothing |
| 2, dual flow | **B98** (front reflection a and returning echo x compose as (a + x)/(1 + ax); along a ladder log-ratios add) | Front = the push (halved density beyond the wall, read as twice the antipodal outer gap 2·O_A). Echo = the forced mark at 2b. They compose as **min(b, 2·O_A)**, the first-arrival (tropical) analogue, not B98's Möbius law. The echo ladder b → 2b → 4b is a ladder with constant log-ratio ln 2: "lengths add, coordinates compose" |
| 2 | **B100** (the sign of an echo's effect is decided by a circle through the origin; two echoes of equal size can fall on opposite sides) | The sign of the wall shift (pull in or push out) is decided by the **ray b = 2·O_A through the origin** of the (b, O_A) plane, not by a cutoff on b. Two fixed-point gaps with the same b fall on opposite sides depending on O_A. Measured: P(echo side) = 0.496–0.498 against the model's 1/2 (round 1) |
| 2/3, compound count | **B75** (an extremal element has every partner on one side and its terms accumulate; a middle element's cancel) | The fixed point is the extremal element of the doubling order: every chain partner 2x, 4x, … of a mark x near 0 lies outward, on one side, so the contributions accumulate (dispersion 3). At a generic point the partners scatter both ways (dispersion about 1). In S(h), the extremal ratios are the three progression ratios, with T = 0 |
| 2 | B71, B89, B202, X04 (keep signed directional records), B189 (squared books erase which end is larger), B191 (centering), B152/B174 (fixed points of a symmetry keep only even readings) | Walls kept signed, left and right separately. The fixed point is the centre; mirror images u ↔ −u swap the walls, so odd readings average to zero (measured correlation of the two sides −0.08 to +0.01) |
| 4, T2 | B69 (don't extract asymptotic speed from a finite ladder), B73/B3 (derive the exponent before fitting), **B169** (more precision does not fix collinearity; pair complementary queries), B212 (a record envelope needs a null law), B20 | The (ln N)^c against N^ε question is collinear on the records. The complementary query is the mechanism's large-deviation rate (§5.3) |
| 5, baseline | **B117** (a shuffle must preserve what it claims to preserve), B95 (hold one property fixed while changing the other), B212 | My round-1 symmetric baseline did not preserve the set size: a failed control, repaired here. rinv now holds size and symmetry fixed and changes only the Sidon property |

---

## 2. Item 1 — the third rung: max|S(h)| = o(q²)

Setting (from round 1): v prime, D a Singer set, T(ρ) = #{distinct d₁, d₂, d₃ ∈ D : d₃ − d₁ = ρ(d₂ − d₁)}, S(h) = Σ_ρ T(ρ)e(hρ/v). The rung constant B ≤ 8 is proved, so the Poisson third rung follows from max_{h≠0}|S(h)| = o(q²).

### 2.1 S(h) as a character sum over F_{q³} (derived)
Let G = F_{q³}*/F_q* (cyclic, order v, generator α), ℓ = the line (a 2-dimensional F_q-subspace W, projectivised), D = {i : α^i ∈ ℓ}, and χ the character of G with χ(α) = e(1/v). Each nonzero δ is d₂ − d₁ for exactly one pair, with base point b(δ) = d₁, the unique X ∈ ℓ with X·α^δ ∈ ℓ, that is X = ℓ ∩ α^{−δ}ℓ.

Then S(h) = Σ_{δ≠0} e(−h·b(δ)·δ̄/v)·D̂(hδ̄) − (v−1)(1 + e(h/v)). Put s = hδ̄ (a bijection on nonzero residues) to get

  **S(h) = Σ_{s≠0} conj χ^s(ℓ ∩ α^{−h s̄}ℓ) · Σ_{Z∈ℓ} χ^s(Z) − (v−1)(1 + e(h/v)).**

Put P = α^{h s̄} ∈ G (a bijection s ↔ P ≠ 1). Then χ^s(·) = e(h·log(·)/(log P · v)), and

  **S(h) = Σ_{P∈G, P≠1} Σ_{Z∈ℓ} e( h · log_P(Z / Y_P) / v ) − (v−1)(1 + e(h/v)),  Y_P = ℓ ∩ P⁻¹ℓ.**

The summation set ℓ × G has dimension 1 + 2 = 3 over F_q: about q³ terms, which matches square-root cancellation at q^{1.5}.

### 2.2 Exact structure (derived; checked exactly in every q run)
- **Frobenius lumping.** For the p-invariant translate, multiplication by p maps ordered triples to ordered triples with the same ratio. For prime v no distinct triple is fixed by p^j with j < 3m, because (p^j − 1)d ≡ 0 forces d = 0. So every orbit has size 3m and **3m divides T(ρ)**. Measured: 100% of nonzero T values, all q.
- **Anharmonic symmetry.** Relabelling the three points gives T(ρ) = T(1−ρ) = T(1/ρ) (the group of order 6). From ρ ↦ 1 − ρ: S(h) = e(h/v)·conj S(h), so **S(h)·e(−h/2v) is real**: the phase is locked.
- **Prediction (heuristic, lumped Poisson):** T(ρ) = 3m·X with X ~ Poisson(T̄/(3m)) gives Var T = 3m·T̄ ≈ 3mq. By Parseval, rms_{h≠0}|S| = √(3m)·q^{1.5}·(1 + o(1)). The prime-power excess in the build's data (rms 3.0 q^{1.5} at q = 8 and 27, against 1.7 for primes) is exactly this √m.

### 2.3 Does a Deligne–Katz (Weil II) bound apply? (derived) — **failed this way, hypotheses named**
What Deligne–Katz needs: a sum Σ_{x ∈ V(F_q)} t(x), where V is a variety and t is the trace function of a lisse sheaf. In practice t is ψ(f(x))·χ(g(x)), with *fixed* characters ψ, χ and regular maps f, g. The error is bounded by the sum of Betti numbers × q^{w/2}, and the Betti numbers must be bounded in terms of the degrees of f and g, independently of q. Then a 3-dimensional sum with no main term would give O(q^{1.5}).

Three ways to write S(h) were tried:
1. **Over ℓ × G (§2.1).** The summand e(h·log_P(Z/Y_P)/v) is an additive character of the *ratio of two discrete logarithms*. For each fixed P it is a multiplicative character of Z/Y_P, but *which* character (χ^{h/log P}) depends on P through the inverse of its discrete logarithm. So it is not χ∘g for a fixed χ and a regular g. **Fails: no trace function of a fixed sheaf.**
2. **Sliced by ρ.** T(ρ) = #V_ρ(F_q) with V_ρ = {(x,y,z) ∈ ℓ³ distinct : z·x^{ρ−1} ∈ F_q*·y^ρ}. Over F_q, using Frobenius, y^ρ = y^{r₀}(y^q)^{r₁}(y^{q²})^{r₂} for the base-q digits of ρ, so V_ρ has degree about s_q(ρ) = r₀ + r₁ + r₂, up to about 2q. Weil–Deligne gives only |T(ρ) − T̄| ≤ C·s_q(ρ)²·√q. **Fails: conductor unbounded in q.**
3. **The full twisted sum.** ρ enters V_ρ as an exponent, so ρ ↦ V_ρ is not an algebraic family over any fixed field, and the twist e(hρ/v) is a character of the exponent group, not of a coordinate. **Fails: no single variety carries the double sum.**

Smoothness and "no non-cancelling main term" are not where the method breaks. The main term k₃L₃/(v²(v−1)) is removed exactly, and the only exact zeros are the three progression ratios.

**Measured** (`ratio_variety_check.out`): the slices behave as if their complexity were bounded. rms deviation of T(ρ) by degree proxy, min over the six anharmonic images of s_q(ρ):
- q = 131: degree 8–32: 19.7; degree 32–131: 19.8; lumped-Poisson prediction √(3T̄) = 19.7.
- q = 383: 33.2 and 34.0 against 33.9.
- Only the lowest bin (degree < 8) is inflated: 29.3 and 84.1, carried by the zeros at ρ = 2, 1/2, −1.
- Small-height ratios a/b with |a|, |b| ≤ 6 give 324–399 against T̄ = 382 at q = 383.

**Why even a perfect slice bound would not be enough (derived):** |T(ρ) − T̄| ≤ C√q for every ρ gives only |S(h)| ≤ C√q·v ≈ q^{2.5}, the Gauss bound again. The third rung needs **cancellation across slices**: the signs of T(ρ) − T̄ must not line up with e(hρ/v). This is a "vertical" equidistribution statement over a family of unbounded complexity, which is why it reads as a Ramanujan bound in B196's sense without having a Ramanujan proof.

**Where a proof might come from (recognised class; applicability untested):** the window behind the third moment is a geometric progression of length about q inside F_{q³}*. Sum–product bounds for exponential sums over small multiplicative subgroups and progressions tolerate unbounded degree. Examples: "Bounds on exponential sums over small multiplicative subgroups" (arXiv 0705.4573); "Weil sums over small subgroups" (arXiv 2211.07739); "Exponential sums over small subgroups, revisited" (arXiv 2401.04756). Whether any of them reaches collinearity counts on such progressions is **untested**.

### 2.4 A proved conditional route and its measurement (derived + measured)
Hölder: max|S|⁶ ≤ Σ_{h≠0}|S(h)|⁶ = (v−1)·M6·rms⁶, so max|S| ≤ ((v−1)M6)^{1/6}·rms. With rms ≤ C√m·q^{1.5}:

  **max|S| = o(q²) ⟸ (i) Σ_ρ (T(ρ) − T̄)² ≤ C·m·q·v and (ii) M6 = o(q/m³).**

(i) is an exact count, by Parseval: pairs of triples of the line with equal ratio. It is a fourth-order incidence count, a concrete combinatorial target. (ii) says S is not spiky.

Measured (`s_orbit_moments.jsonl`, own construction, prime v):

| q | m | rms/(√(3m) q^{1.5}) | M4 (real Gaussian 3) | M6 (real Gaussian 15) | max/(rms·√ln v) | max/q² |
|---|---|---|---|---|---|---|
| 8 | 3 | 0.93 | 2.91 | 11.9 | 1.13 | 2.32 |
| 27 | 3 | 1.00 | 3.70 | 25.8 | 1.48 | 2.21 |
| 41 | 1 | 0.97 | 3.01 | 15.4 | 1.34 | 0.96 |
| 131 | 1 | 1.01 | 3.00 | 15.0 | 1.30 | 0.62 |
| 173 | 1 | 1.01 | 3.00 | 14.9 | 1.23 | 0.52 |
| 293 | 1 | 1.00 | 3.00 | 15.0 | 1.38 | 0.47 |
| 383 | 1 | 1.00 | 3.00 | 15.0 | 1.21 | 0.37 |
| **512** | **9** | **1.02** | **3.01** | **15.2** | **1.29** | **1.06** |
| 677 | 1 | 1.00 | 2.99 | 14.9 | 1.30 | 0.31 |

Reading: the √(3m) law holds at m = 9, a sharp test passed. The resonance costs a factor √(3m) ≤ √(3 log₂ q): **Frobenius symmetry raises S only logarithmically**, so it cannot block o(q²). At q = 512, max/q² = 1.06 because of that √27; the decay resumes with q at fixed m. |S| is not constant along h·⟨p⟩ (spread about 1), so the symmetry does not act on h.

**Verdict on item 1:** not closed. What is new: the exact character-sum form, the named failure of Deligne–Katz, the exact lumping and realness, the √(3m) law confirmed at m = 9, and a conditional route through two counting statements that the data support.

---

## 3. Item 2 — the exact dual flow and the largest gap across the orbit

### 3.1 Wall law (derived, exact)
Let 2D′ = D′, 0 ∉ D′, and let the fixed-point gap be (−a, b). Round 1 showed a, b odd and G₀ = 2·G_A, where G_A is the antipodal gap ((v−a)/2, (v+b)/2).

Beyond b: an even x ∈ (b, 2b) has x/2 ∈ (b/2, b), inside the gap, so x is empty. An odd x ∈ (b, 2b) is a mark exactly when (x+v)/2 ∈ ((v+b)/2, v/2 + b) is a mark. And 2b is a mark (the echo). Hence

  **O_b = min( b , 2·O_A )**, with O_A the outer gap beyond the antipodal wall (v+b)/2; the mirror law holds on the left.

Push = 2·O_A (the antipodal neighbour, doubled); pull = b (the echo). Signed **back-reaction term**: β_R = (2·O_A − b)⁺, the amount the echo pulls the wall in relative to pure doubling, and likewise on the left.

**Measured** (`fixed_point_laws.out`): **0 violations in 29,376 walls** (Singer 256, 1024, 2048; Bose 1024, 2048; 3,000 images each, both walls). The count identity "marks in (b, 2b) = marks of D′ in ((v+b)/2, v/2+b)" also had 0 violations.

### 3.2 Bubble doubling (derived, exact up to the square-root expansion)
Expand the fixed-point bubble (−a, b) to (−2a, 2b). It absorbs the two walls plus N_R + N_L marks, the antipodal counts of §3.1. So

  **ΔE = [√(v − L₀) − √(v − L₁)] − 2 − N_R − N_L ≈ (a+b)/(2q) − 2 − N_R − N_L.**

With E[N_R + N_L] = (a+b)/(2μ) and μ ≈ q: **mean ΔE = −2 for p = 2.** The length earned exactly pays for the halved-density marks; only the two echo walls cost. For general p, expanding to (−pa, pb): ΔE ≈ (p−1)(a+b)/μ · (1/2 − (p−1)/p) − 2, which is negative and proportional to length for p ≥ 3. **Characteristic 2 is the only length-neutral case.**

Measured (3,000 images each):

| family, q, p | mean ΔE | prediction | share of images with ΔE > 0 |
|---|---|---|---|
| Singer 256 / 1024 / 2048, p = 2 | −2.00 / −1.98 / −1.96 | −2 | 2.8% / 5.5% / 5.1% |
| Bose 1024 / 2048, p = 2 | −2.01 / −2.03 | −2 | 5.0% / 4.9% |
| Bose 243 / 729, p = 3 | −3.13 / −2.93 | −3.00 / −2.99 | 2.4% / 3.2% |
| Singer 125 / 625, p = 5 | −4.81 / −5.09 | −4.82 / −5.05 | 1.5% / 1.6% |
| Singer 343, p = 7 | −6.89 | −6.92 | 0.8% |

The identity's largest residual, 0.07–0.27, is the second-order square-root term.

### 3.3 The fixed point as a compound-Poisson point, and the resonance spectrum (derived; measured)
Unrolling §3.1, the marks in (0, y] are the doubling chains x, 2x, 4x, … of the antipodal marks within y/2. A chain started at relative position u ∈ (0, 1) has length c = 1 + ⌊log₂(1/u)⌋, so P(c = j) = 2^{−j}. The count is compound Poisson: mean y/μ, variance 3y/μ. For p: P(c = j) = (p−1)p^{−j} and the **dispersion is (p+1)/(p−1)**. This is B75's extremal element: every chain partner lies outward, so the terms accumulate.

Measured dispersion of the count in (0, yμ], y = 4, 8, 16:
- p = 2: Singer 2.4–2.9, Bose 2.8–2.9 (prediction 3);
- Bose p = 3: 1.6–1.97 (prediction 2);
- p = 5: 1.07–1.49 (prediction 1.5);
- p = 7: 1.23–1.32 (prediction 1.33).

The approach to the prediction is slowest at small q (Singer 256: 2.4 at y = 16).

**Resonance spectrum (derived, discovered by accident).** Every real periodic point z = jv/(pⁿ − 1) of x ↦ px on the circle R/vZ carries the same structure, with scale pⁿ: one-sided enhancement pⁿ/(pⁿ − 1) and dispersion (pⁿ+1)/(pⁿ−1). My intended generic control v/3 is a period-2 point for p = 2. It read 1.37–1.67 (q = 256 … 2048) against 5/3; for p = 5, v/3 is period 2 (prediction 26/24 times the Sidon under-dispersion of about 0.85–0.95), measured 0.82–1.06. A true generic Sidon point reads 0.85–0.98 (Bose p = 3), which is under-dispersed. So the fixed point is the top of a ladder: 2, 4/3, 8/7, … in gap enhancement and 3, 5/3, 9/7, … in dispersion. **Every rung is bounded.**

### 3.4 The largest gap across the orbit (conjecture with a derivation)
Over M images, the fixed-point gap is twice a size-biased antipodal gap: maximum about 2μ(ln M + ln ln M + γ). Generic gaps give about μ(ln(kM) + γ). The fixed point wins once ln M + 2 ln ln M > ln k, true for all q = 2^m ≥ 2^7 (M ≈ q²/(6m)). So **conjecture: along q = 2^m, the largest gap over all images sits at the fixed point with probability → 1.** Measured: enrichment 9.5–24.9 times chance at q = 256…2048 (round 1); every record bubble checked sits on the fixed point (q = 2048, 4096, 8192). Its walls are pushed: for b ≫ μ, E[O_b | b] = 2μ(1 − e^{−b/2μ}) → 2μ (round-1 table: 2.13 at b ≥ 8μ). Its excess then grows along the doubling direction at mean −2 per doubling (§3.2), not −(marks)/2.

---

## 4. Item 3 — the 2p/(p−1) law

**Exact identity (derived).** p ∤ v, because v ≡ 1 (Singer) or −1 (Bose) mod p, so the points z_j = jv/p are not integers. Let b be the first positive mark.
- If p | b, then b/p is a smaller positive mark: contradiction. So p ∤ b, and b·p⁻¹ = (b + jv)/p is a mark at distance b/p to the right of z_j for the j with b ≡ −jv (mod p). Hence R_j ≤ b/p.
- Conversely, the nearest mark y to the right of z_j gives the mark py − jv = p·R_j (pD′ = D′). So b ≤ p·R_j whenever p·R_j < v/2.

Therefore **b = p·min_{1≤j≤p−1} R_j and a = p·min_j L_j, so G₀ = p·(min_j L_j + min_j R_j)**, exactly. For p = 2 this is G₀ = 2·G_A.

**Conditional theorem (derived).** If, over the image ensemble, the 2(p−1) distances (L_j, R_j) converge jointly in law to independent exponentials with mean μ, then min_j R_j → Exp(mean μ/(p−1)), the same for L, and **G₀/μ → (p/(p−1))·Gamma(2, 1)**, mean 2p/(p−1), with tail P(G₀ > xμ) = (1 + (p−1)x/p)·e^{−(p−1)x/p}.

**The hypothesis, measured** (3,000 images each): means of R_j and L_j/μ are 0.95–1.02; corr(R₁, L₁) between −0.08 and +0.01; corr(R₁, R₂) between −0.04 and +0.02 (p = 3, 5, 7). The G₀ means:

| family, q | measured | 2p/(p−1) |
|---|---|---|
| Singer 2048 | 3.93 | 4 |
| Bose 2048 | 3.94 | 4 |
| Bose 729 | 2.98 | 3 |
| Singer 625 | 2.54 | 2.5 |
| Singer 343 | 2.30 | 2.33 |

**What a proof of the hypothesis needs.** The empty-window probability at the prescribed points z_j over the multiplicative ensemble {uD′}. Its j-th factorial moment counts tuples of window points whose ratios match ratios of D′: a multiplicative energy between D′ and short windows around jv/p. The ×p-invariance kills the characters with χ(p) ≠ 1 (round-1 build §4.4). Not proved.

---

## 5. Item 4 — T2 restated sharply

### 5.1 The data
- Certified (lane, round 1): floor excess 17, 20, 23 at q = 2048 (Singer), 4096 (Bose), 8192 (Singer).
- Rokicki–Dogon b(R) along q = 2^11…2^21: 16.70, 19.87, 22.13, 24.60, 28.74, 31.23, 36.65, 33.97, 35.90, 38.39, 40.76.
- Exact optima k = 10…28: ΔAIC = 2.8 between c·k^{1.5} and a·k ln k (round 1), not decisive.

### 5.2 A parameter-free law from the mechanism (derived heuristic + measured)
A bubble of t mean gaps with α·t marks has excess ≈ t(1/2 − α). Reaching it among M images needs t·I(α) = ln M, where I is the large-deviation rate of the count. With the fixed-point compound-Poisson rate (`fixed_point_ldp.out`):

| | rate at α = 0.5 | best excess per ln M | best α | inside-mark gain |
|---|---|---|---|---|
| Poisson (generic point) | 0.153 | 0.628 | 0.203 | 1.26 |
| fixed point, p = 2 | 0.056 | **1.553** | 0.24 | **1.55** |
| fixed point, p = 3 | 0.083 | | | |
| fixed point, p = 5 | 0.108 | | | |

The fixed-point inside-mark gain was measured at 1.31–1.53 (q = 4096, 8192). The predicted best bubble is about ln M/0.165 ≈ 82 mean gaps with about 20 marks at q = 8192; measured 75 mean gaps and 16 marks.

**Law (conjecture): best excess ≈ 1.553·ln M + 1/2, with M ≈ q²/(6m) images** (`t2_mechanism.out`):

| q = 2^m | m = 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 | 21 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| predicted | 17.68 | 19.69 | 21.72 | 23.76 | 25.81 | 27.86 | 29.92 | 31.98 | 34.05 | 36.12 | 38.20 |
| record | 16.70 | 19.87 | 22.13 | 24.60 | 28.74 | 31.23 | 36.65 | 33.97 | 35.90 | 38.39 | 40.76 |

It has no fitted constant. The residual is −1.0…+0.8 to 2^14, then about +2 and flat from 2^18 to 2^21. It reads ≈ 1.55·ln N minus 1.55·ln(6m): ln N growth with a coefficient set by the doubling resonance.

### 5.3 What would separate (ln N)^c from a small power
- **On the records (measured):** increments per doubling 2.41 ± 2.08; trend −0.16 ± 0.24 per doubling. The trend each fitted law predicts: log 0, polylog +0.06, power +0.22. The fitted laws differ by more than 3 residual standard deviations only from q ≈ 2^23 (log against power) and q ≈ 2^29 (log against polylog). Fitting the records cannot decide T2 at reachable sizes (B169: collinearity is not cured by precision).
- **The complementary query (derived):** excess from an arc of t mean gaps needs a count of at most t/2 minus the excess. So a power-law excess along a family requires **half-density windows whose probability is not exponentially small in t**: rate I(1/2) → 0 along the family.
- **Measured** (`t2_sharp.out`, mark-anchored windows, 1,500 images): Singer I(t) at t = 8, 16, 24, 32, 40 is 0.289, 0.240, 0.219, 0.208, 0.202 (q = 2039). Random sets: 0.289, 0.239, 0.219, 0.208, 0.200. Poisson: 0.288, 0.239, 0.218, 0.206, 0.198. No drift toward 0 with q (q = 509, 1021, 2039 agree within 0.02).
- **Derived reason no resonance can make a power:** every multiplier resonance has a geometric chain law with dispersion at most 3 (§3.3), so its half-density rate stays a fixed positive constant (0.056 at worst). Hence:

**T2, restated:** T2 along dilate-and-cut constructions requires a family of near-perfect Sidon sets with a resonance whose cluster sizes grow with q (unbounded dispersion), or a half-density rate I_q(1/2) → 0. None of the Singer, Bose or Ruzsa families, nor any multiplier resonance, has either (derived for the resonances; measured for the rate). The data and the mechanism give "Erdős 30 true, strong form false" as the reading, graded **conjecture**.

---

## 6. Item 5 — what part of the gap is Sidon and what is symmetry

**Correction of my round-1 claim (measured).** In the round-1 random orbit unions the size could differ from k by up to 3m/2 while the excess used k. The best-excess image then favoured small sets, and "rinv beats Singer by about 3" (21.31 against 16.70 at q = 2048) was inflated. Repaired in `rinv_exact.py`: exactly k marks, using full orbits plus a random subset of at most three short orbits fixing the residue. A first repair that included each short orbit with probability 1/2 overloaded the periodic points; that run is kept in `rinv_exact_run1_overloaded_short_orbits.out` and was discarded as a control.

**Measured** (`rinv_exact_summary.out`; every image of the real family and the same number of rinv sets):

| | G₀ mean real / rinv | Γ ratio real / rinv | E0 (empty) real / rinv | E* real / rinv | inside-mark gain real / rinv |
|---|---|---|---|---|---|
| Singer 512 | 3.91 / 3.85 | 3.12 / 3.94 | 10.32 / 12.92 | 10.32 / 13.10 | 0.00 / 0.18 |
| Singer 1024 | 3.95 / 4.01 | 3.12 / 3.71 | 11.36 / 13.42 | 12.14 / 15.30 | 0.78 / 1.88 |
| Singer 2048 | 3.99 / 3.97 | 3.82 / 3.69 | 15.13 / 14.61 | 16.70 / 17.25 | 1.57 / 2.64 |
| Bose 512 | 3.96 / 4.02 | 2.84 / 3.38 | 8.94 / 10.66 | 9.50 / 15.69 | 0.56 / 5.03 |
| Bose 1024 | 3.95 / 3.94 | 2.94 / 3.47 | 10.25 / 12.10 | 12.36 / 14.80 | 2.11 / 2.69 |
| Bose 2048 | 3.97 / 3.96 | 3.59 / 3.71 | 13.72 / 14.18 | 15.04 / 17.21 | 1.32 / 3.03 |

The rinv best m sat at or near the scan cap (24 at Singer 2048, 17 at Bose 2048), so rinv's E* is a lower bound.

**Reading (derived + measured):**
- **Symmetry carries the gap.** The fixed-point mean is 3.9–4.0 in both. At q = 2048 the largest gap and the empty-bubble excess agree within single-extreme noise (±0.5), though at 512 and 1024 rinv's single extremes run 1.7–2.6 higher.
- **The Sidon property is paid in the marks inside the bubble.** The inside-mark gain is 1.3–1.6 real against 2.6–3.0 rinv at 2048. The best fixed-point bubble is a count-deficit event over about 70 mean gaps (§5.2). Dense Sidon sets cap long-window deficits: every image of a perfect difference set has the same translate-variance, and round 1 measured long-window deficits at 0.55–0.68 of random. At generic q the same cap costs 0.1–2.5 in E* against random sets (round 1).
- So the excess law splits as **(symmetry) × ln M for the gap, then a Sidon-capped inside-mark factor**: 1.55 in the Poisson-chain model and in rinv, 1.31–1.53 measured for the real record bubbles.

---

## 7. Run suggestions for Open Math (Jeromie leads; suggestions only)

1. **Third-rung moments beyond q = 677.** Prime v with q prime up to about 2000, plus every q = p^m with v prime (the cost is k³ for T and v log v for the transform). Calibration: q = 383 must give rms/(√3 q^{1.5}) = 1.004 and M6 = 14.96. Eye: does M6 stay near 15, and does rms/(√(3m) q^{1.5}) stay near 1? Either drifting is the signal.
2. **Exact-size rinv at q = 4096 and 8192, against the fixed-point search,** with the bubble scan to m = 60. Calibration: rinv at 2048 must reproduce E* ≥ 17.25 (seed 3). Eye: inside-mark gain real against rinv; does the Sidon cost grow with q?
3. **Record law check:** fixed-point search at q = 16384 and 32768 (round-1 suggestion), compared with the predictions 23.76 and 25.81 and with Rokicki–Dogon's 24.60 and 28.74.
4. **Counting statement (i) of §2.4:** compute Σ_ρ(T(ρ) − T̄)² exactly as an incidence count, pairs of line triples with equal ratio, for q up to about 2000, and fit against 3m·q·v.

---

## 8. WHAT A BREAKER SHOULD ATTACK FIRST

1. **"No Deligne–Katz route" (§2.3).** I showed that three formulations fail. A breaker should hunt for a bounded-complexity formulation I missed. Try averaging over the generator w before summing, so each exponent tuple (x, y) gives a point count of "1, w^x, w^y collinear", a variety in w of degree about max(x, y) ≤ L. Or try a change of variables that removes the discrete-log ratio. If one exists, the third rung may close at O(q^{1.5}) outright.
2. **The conditional route (§2.4).** M6 and the variance law are measured only to q = 677 (prime v), with one case at m = 9 (q = 512). Attack with prime powers of larger m, and check whether max/(rms·√ln v) stays near 1.2–1.5.
3. **The compound-Poisson model (§3.3, §5.2).** It assumes the antipodal counts are Poisson. Dispersion at q = 256 is 2.4–2.9, below 3, and the model's 1.55 gain overshoots three of the four measured gains. Test whether the Sidon under-dispersion (0.85–0.98 at generic points) lowers 1.553 to the measured 1.31–1.53, and whether the +2 record residual is that or the ln ln M and Gumbel terms.
4. **The parameter-free law uses M ≈ q²/(6m)** for both families, while Rokicki–Dogon pool affine and projective constructions and search partially at large q. Recompute M per family and see whether the residual changes sign.
5. **rinv.** The short-orbit rule (at most three short orbits) is one choice. Periodic points carry resonances (§3.3), so a different rule could move E*. Also re-run with the bubble scan beyond m = 24.
6. **The bubble-doubling law** is exact for the count, but ΔE uses the first-order square-root expansion; check large a + b.
7. **The half-density eye** uses mark-anchored windows with t ≤ 40; extend t and use uniform anchors.
8. **The atlas mappings in §1 are structural.** In particular B98's composition is Möbius, while the dual flow composes by minimum; check that no claim leans on the analogy.

---

### Files (all in `/home/claude/bb/false_r2/`)
- Code: `break_eye.c` (+ binary `break_eye`, copied from round 1, dump mode used), `s_orbit_moments.py`, `ratio_variety_check.py`, `fixed_point_laws.py`, `fixed_point_ldp.py`, `t2_sharp.py`, `t2_mechanism.py`, `sidon_vs_symmetry.py`, `rinv_exact.py`.
- Outputs: `s_orbit_moments.jsonl`, `s_orbit_big.log`, `ratio_variety_check.out`, `fixed_point_laws.out`, `fixed_point_ldp.out`, `t2_sharp.out`, `t2_mechanism.out`, `sidon_vs_symmetry.out` (uses round-1 `full.jsonl`; its rinv column is the size-biased round-1 baseline, superseded by §6), `rinv_exact2.out`, `rinv_exact_summary.out`, `rinv_exact_run1_overloaded_short_orbits.out` (discarded control, kept).
- Seeds: dumps seed 1 (fixed point, rinv) and 2 (third rung); `fixed_point_laws.py` rng 7; `rinv_exact.py` rng 3; `t2_sharp.py` rng 1.
