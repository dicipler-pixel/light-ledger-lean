# Erdős Problem 30 — FALSE side, round 1: the breaker's report

**Jeromie Beasley** · breaker round 1 (false side) · 1 December 2026
Working folder: `/home/claude/bb/false_r1_break/` (every script carries a `# SCRIPT:` line; the builder's folder was read, never written).

Grades: **derived** (proved here, step by step) · **measured** (computed on real data, finite range) · **recognised** (known result, source named) · **conjecture** · **failed this way** (did not work in this setup; kept with its readings).
Verdicts per claim: **stands** · **stands with repair** · **failed this way** · **refuted with witness**.

Words in full: "fixed point" = the point 0 of Z_v left fixed by multiplication by the characteristic p, after the set is translated so that p·D′ = D′; "image" = one dilate u·D′; "bubble" = the open arc cut out of the circle; "walls" = the two marks just outside it; "antipode" = the point (v+1)/2 (half of 1 modulo v); "rinv" = a random union of ×p orbits (not Sidon) of the same size, the random set that has the symmetry and nothing else.

---

## 0. Summary of verdicts

| # | Claim of the build | Verdict |
|---|---|---|
| 1 | Doubling fixed-point mechanism explains why powers of two make the best rulers | **Stands with repair** — upgraded from heuristic to an exact identity; confirmed in a second family (Bose–Chowla) and against Rokicki–Dogon's own records; but it is pure symmetry (random symmetric non-Sidon sets do it better), characteristic 3 behaves differently from the build's description, and novelty is still not established |
| 2 | The record's "rising ratio 1.58 → 3.31" is a powers-of-two artefact | **Stands with repair** — the non-power-of-two ratios sit on the generic prediction, but that prediction itself rises (toward 3), so part of the rise is generic and is evidence *for* the logarithmic gap, not against |
| 3 | Excess-19 ruler (4,091 marks, length 16,583,409) | **Refuted as new, with witness**: it is Rokicki–Dogon's projective record for k = 4091, same length. Their table holds better: floor excess **20** at q = 4096 (Bose, 4,084 marks) and **23** at q = 8192 (Singer, 8,177 marks) — both reconstructed and certified here, both through the fixed point |
| 4 | T1 reduces to fixed-length windows and Poisson correlations; third rung = one exponential sum; Gauss sum misses by √q | **Stands with repair** — reduction correct and complete (finitely many rungs per target, no uniformity loss); the open "B = O(1)" is now **derived** (B ≤ 8), so the third rung needs only max\|S(h)\| = o(q²); S(h) reproduced exactly by independent code |
| 5 | Weak links: no random-Sidon baseline | **Built here.** Three dense Sidon families plus a symmetric non-Sidon baseline. The long-scale deficit cap, the third-moment shortfall and the generic wall pull-in are **any-dense-Sidon effects**, not Singer effects; the powers-of-two gain is a **symmetry effect**, not a Sidon effect |
| 6 | T2: "excess grows like a logarithm" | **Stands with repair** — the data cannot separate (ln N)^1.36 from N^0.062 (Rokicki–Dogon, q = 2^11…2^21); the logarithm is the mechanism's prediction (conjecture), not a measurement |
| 7 | §6 two books and the dual flow | Identity **stands with repair** (true for k = 3 and k ≥ 5, false for k = 2 and 4). Signed walls: the build saw half the flow. **Derived and measured:** at the fixed-point wall the outer gap is min(push, pull) — halved density pushes out, the forced echo mark 2b pulls in at distance exactly b; they cancel in the mean (1.00 mean gap) and the echo wins exactly half the time (0.496, 0.498 measured) |

---

## 1. The doubling fixed-point mechanism (§4 of the build)

### 1.1 What would break it (written before the runs)
- If the fixed-point gap mean were not 2p/(p−1) mean gaps for p = 5, 7, 11, 13, 17, 19, 23, 29, 31, the "rate times p/(p−1)" law is wrong.
- If Bose–Chowla sets with q = 2^m (a different construction, v = q² − 1) did **not** show the 4-mean-gap fixed-point gap and the enrichment, the mechanism is a Singer accident, not the doubling symmetry.
- If a random union of ×2 orbits (symmetric but not Sidon) did **not** reproduce it, Sidon structure is part of the cause.
- If Rokicki–Dogon's record bubbles at q = 4096 and 8192 did **not** pass through the fixed point, the mechanism does not explain their records.

### 1.2 Repairs to the derivation (derived)

**(a) The invariant translate always exists — one line, no case split.** The build (4.2) solves (p−1)c ≡ s and notes "solvable whenever gcd(p−1, v) divides s". Replace with: here gcd(k, v) = gcd(q+1, q²+q+1) = 1, so put D′ = D − c with c = (Σd)·k⁻¹ mod v, giving Σ_{d∈D′} d ≡ 0. Since p is a multiplier, pD′ = D′ + s for some s. Sum both sides: p·0 ≡ 0 + k·s, so k·s ≡ 0, so s ≡ 0. Hence pD′ = D′. The same argument works for Bose–Chowla (gcd(q, q²−1) = 1). Recognised in general form: McFarland and Rice, "Translates and multipliers of abelian difference sets", Proc. AMS 68 (1978) (a translate fixed by every multiplier exists when gcd(k, v) = 1). The code asserts pD′ = D′ in every run.

**(b) The "independent halves" heuristic becomes an exact identity (p = 2).** Let 2D′ = D′, 0 ∉ D′, and let the gap at 0 be the open arc (−a, b) with walls −a and b. Then a and b are odd (if b were even, b/2 would be a mark inside (0, b)). Halving modulo v (v is odd): the half of b is (v+b)/2 and the half of −a is (v−a)/2; both are marks. Any mark y strictly between them would give a mark 2y − v strictly inside (−a, b), impossible. So the gap covering the antipode is exactly ((v−a)/2, (v+b)/2):

  **G₀ = 2 · G_antipode exactly** (gap lengths measured wall to wall).

Measured: the identity held in **every** image of every q = 2^m run (0 violations in 295,684 images: Singer, Bose and the random symmetric sets). So the fixed-point gap is a doubled copy of an ordinary gap at one point. The only heuristic left is that the antipode behaves like a typical point, for which the covering gap has mean 2·(Σg²/v)/μ ("size-biased mean"). Measured 2 × size-biased mean = 3.97–4.00 for q ≥ 128; the fixed-point mean is 3.82–3.99. The build's shortfall below 4 at small q is the Singer set's own gap law, not a correction to the mechanism.

**(c) General p (derived).** Positions in (0, b) prime to p are the p-multiples of positions near jv/p, j = 1…p−1 (multiply by p⁻¹ = (x + jv)/p). So the right half of the fixed-point gap is p × (the minimum of p − 1 one-sided waiting lengths), mean p/(p−1) mean gaps, and the whole gap 2p/(p−1).

**(d) Characteristic 3 is different (derived; the build's "1.3–1.9× in characteristic 3" needs this).** The Singer line fixed by Frobenius is the kernel of the trace Tr_{q³/q}, and Tr(1) = 3. In characteristic 3, Tr(1) = 0, so **0 is a mark of D′**: there is no fixed-point gap at all, only the two gaps flanking the mark 0, each with mean p/(p−1) = 1.5 mean gaps. In characteristic 2 and p ≥ 5, Tr(1) = 3 ≠ 0, so 0 is not a mark. Bose–Chowla sets do not have this, and in characteristic 3 they do show a fixed-point gap of 3 mean gaps.

### 1.3 Measured (`break_eye.c` full mode, `analyze_full.py` → `analyze_full.out`)

Independent code: own field construction, own hyperplane (a₁ + a₂ = 0 in the basis 1, α, α²), Sidon property checked from the definition in every run. It reproduces the build's largest gaps exactly (568 at q = 64, ratio 3.82 at q = 2048).

| family | p | q values | fixed-point gap mean (mean gaps) | prediction |
|---|---|---|---|---|
| Singer | 2 | 128 … 2048 | 3.97, 3.82, 3.91, 3.95, 3.99 | 4 |
| Bose–Chowla | 2 | 128 … 2048 | 3.80, 3.80, 3.96, 3.95, 3.97 | 4 |
| Bose–Chowla | 3 | 243, 729 | 2.95, 3.03 | 3 |
| Singer | 3 | 243, 729, 2187 | 0 is a mark; flanking gaps 1.48/1.51, 1.48/1.49, 1.50/1.50 | 1.5 each |
| Singer | 5 | 125, 625 | 2.41, 2.50 | 2.5 |
| Singer | 7 | 343 | 2.31 | 2.33 |
| Singer | 11, 13, 17, 19, 23, 29, 31 | 121 … 961 | 2.10, 2.23, 2.16, 2.11, 2.07, 2.08, 2.09 | 2.20, 2.17, 2.12, 2.11, 2.09, 2.07, 2.07 |
| Singer / Bose | prime q | 101 … 2053 | 1.97–2.03 | ≈ 2 |
| **rinv (random ×2-orbit unions, not Sidon)** | 2 | 128 … 2048 | 3.83, 4.05, 3.88, 3.90, 4.00 | 4 |

Enrichment (largest gap of the image holds the fixed point, observed / chance): Singer 10.4, 13.2, 18.2, 24.9 and Bose 9.5, 13.0, 17.4, 24.4 at q = 256, 512, 1024, 2048. The factor grows with q. Prime q: 0.92–1.03.

**Out-of-family and against the outside record (measured; `fp` mode searches only bubbles through the fixed point):**
- Singer q = 4096: the fixed-point-only search returns the build's full-search profile digit for digit (m = 0: 14.27 … m = 6: 18.73) in 13 s against the full sweep's 58 s.
- **Bose q = 4096:** best bubble through the fixed point, m = 12 marks inside, length 260,058 → **4,084 marks, length 16,517,156, excess 19.8695**. That is exactly Rokicki–Dogon's affine record for n = 4084 (d = 16,517,156, b(R) = 19.87). Their best ruler at q = 4096 sits on the fixed point.
- **Singer q = 8192:** best bubble through the fixed point, m = 16 marks inside → **8,177 marks, length 66,501,869, excess 22.1321**. That is Rokicki–Dogon's projective record at 8192 (b(R) = 22.13).
- Bose q = 8192, fixed point only: 21.05 (m = 10). Their 8192 record is projective, so that is consistent.

All four kill conditions passed.

### 1.4 What the attack does break

**(i) It is the symmetry, not the Sidon set (measured).** Best excess E* = max_m (k − m − √(v − L_m)) at q = 2048: Singer 16.70, Bose 15.04, while **rinv reaches 21.31 and 18.06**. Averaged over q ≥ 100 with p = 2: Singer − rinv = −3.16 and Bose − rinv = −3.06. The perfect-difference structure *costs* excess relative to a symmetric random set, because Sidon sets cluster less. Generic q: Singer − random = −0.9 to −1.3. So the build's "powers of two win" survives, but its cause is the ×2 invariance alone. Any rival construction with a multiplier-2 symmetry would inherit it.

**(ii) The answer to Rokicki–Dogon's own puzzle (derived).** Their page says that powers of two have a larger symmetry group, "so there are even fewer derived rulers to explore, and thus we would expect slightly worse rulers". The image count does drop by the factor m (orbits of length 3m instead of 3), which costs only ln m in the extreme-value law. The fixed point, by contrast, doubles the length scale of one gap per image. Net: Γ_max ≈ 2q(ln M + ln ln M + γ) against q(ln(kM) + γ), that is 4 q ln q against 3 q ln q.

**(iii) Marks inside the fixed-point bubble pay more than the build's 25% (measured).** Best excess over empty-bubble excess: Singer 4096: 18.73/14.27 = 1.31; Bose 4096: 19.87/13.01 = 1.53; Singer 8192: 22.13/16.43 = 1.35; Bose 8192: 21.05/15.13 = 1.39. A derived reason: a mark inside the fixed-point bubble is the double of a mark near the antipode. Placed in the outer half of the bubble its doubling chain leaves the bubble at once, so it costs 1. Optimising that placement gives a gain of about 1.30 (derived under the Poisson model, max_α (2−α)/(2 + α ln α − α) ≈ 1.30 at α ≈ 0.45), against 1.25 generic. The build's Γ_max prediction (2q(ln M + ln ln M + γ)) still overshoots the measured empty-bubble excess by 5–15% (15.4 predicted against 14.27 Singer and 13.01 Bose at 4096).

**(iv) Prior art (recognised / not found).** Fetched Rokicki–Dogon (cube20.org/golomb/indexp2.html, 1 Dec 2026): "We do not yet have an explanation on why powers of two generate better Golomb rulers". Every record quality between 4,000 and 40,000 marks comes from affine or projective constructions on powers of two. Shakan (arXiv 2004.14828; SIAM J. Discrete Math. 34 (2020)): the abstract proves a dilate with a gap ≥ 2p/|A| − 2 and says nothing on multipliers. Carter–O'Bryant–Tao (arXiv 2610.36207) and Gupta (arXiv 2607.07931) contain nothing on fixed points or powers of two. MathOverflow 265085 was blocked by the proxy (site blocked), so Banakh's problem is taken from the lane's notes. The invariant translate itself is classical (McFarland–Rice 1978; in sequence language, the 2-decimation-invariant phase of an m-sequence). **Not found:** any source linking that classical translate to the gap law or to ruler quality. Novelty is still not established: three search batches, one page blocked.

**Verdict 1: stands with repair.** Repairs: use the sum-zero translate; replace the independence heuristic by G₀ = 2·G_antipode (exact); state characteristic 3 correctly (0 is a mark for Singer); say the cause is ×p symmetry, not Sidon structure; quote the Bose and 8192 confirmations.

---

## 2. "Rising ratio 1.58 → 3.31 is a powers-of-two artefact" (§3.2)

**Kill condition (before the run):** if non-power-of-two q at sizes ≈ 1000–2200 sat clearly above the generic extreme-value prediction (ln(kM) + γ)/ln k, the generic model is wrong and the rise could be a general Singer law.

**Measured** (`summarize_full.out`): largest-gap ratio minus the generic prediction, mean over q ≥ 100:
- Singer, prime q: −0.19 (n = 10); Singer, other odd prime powers: −0.10 (n = 13); Bose, prime: −0.23; Bose, odd prime powers: −0.20.
- Ruzsa: −0.97. Ruzsa sets have far smaller gaps; they hold one mark in every residue class mod p and mod p−1.
- p = 2: Singer +0.57, Bose +0.47.
- The random baselines sit at −0.03 to −0.15.
- At matched size: q = 2039: 2.70 (prediction 2.64); 2053: 2.56 (2.64); 2187: 2.78 (2.58); against 2048: 3.82 (2.51).

**Repair (derived).** The generic prediction is not flat. With M ≈ q²/6 images, (ln(kM) + γ)/ln k → 3. It rises from about 1.84 at q = 16 (M = 6) to 2.49 at q = 4096 along powers of two, and from 2.2 to 2.8 for primes q = 100…2000. So of the record's rise 1.58 → 3.31, about 0.65 is generic and the rest is the fixed point (limit 4). The rise is real and bounded. In both readings it is the extreme-value signature of a gap ≈ c·q·ln q with c → 3 or 4: **evidence for the target S1 (heuristic), not against it.**

**Verdict 2: stands with repair.**

---

## 3. The excess-19 ruler and the cut-with-marks-inside search (§3.6)

**Witness (measured, fetched):** Rokicki–Dogon's table lists g = 4096, n = 4091, d = 16,583,409, b(R) = 18.73, proj. That is the build's ruler exactly. **Not new.** The same table holds g = 4096, n = 4084, d = 16,517,156, b(R) = 19.87, aff. Their best quality by power of two: 16.70 (2^11), 19.87, 22.13, 24.60, 28.74, 31.23, 36.65, 33.97, 35.90, 38.39, 40.76 (2^21, n = 2,097,125).

**What this round certified (measured; `extract_verify.py`, every pairwise difference checked distinct in the integers):**

| source | marks | length | N = length+1 | real excess | floor excess | file |
|---|---|---|---|---|---|---|
| Singer q=4096, u=572099, m=6 | 4,091 | 16,583,409 | 16,583,410 | 18.7267 | 19 | `ruler_S4096_u572099_m6.txt` |
| **Bose q=4096, u=1162009, m=12** | **4,084** | **16,517,156** | **16,517,157** | **19.8695** | **20** | `ruler_B4096_u1162009_m12.txt` |
| **Singer q=8192, u=936127, m=16** | **8,177** | **66,501,869** | **66,501,870** | **22.1321** | **23** | `ruler_S8192_u936127_m16.txt` |

So the lane's certified excess records can go 17 → 20 → 23. These are reproductions of Rokicki–Dogon records, to be cited to them. All three bubbles pass through the doubling fixed point: positions 0.37, 0.014 and 0.08 of the way across. The fixed point can sit at the very edge of the bubble: the Bose record bubble is (−3,625, 256,434).

**Can the cut-with-marks-inside search beat them at 4096 or 8192?** Not in its own class. The fixed-point search with marks inside (m ≤ 60, window ±130 mean gaps) over **all** images reaches exactly their values at 4096 (both families) and at 8192 Singer, and stays below at 8192 Bose (21.05). Within dilate-and-cut of these two families, their records look optimal (measured). Note: a window of ±60 mean gaps **missed** the Bose 4096 record (it gave 19.25); ±130 found it. Any future run should use the wider window.

**Verdict 3: refuted as new (witness: Rokicki–Dogon table); the ruler itself stands as certified. Improvement found: floor excess 23 certified for the lane.**

---

## 4. T1 reductions and the third rung (§5)

**Kill conditions (before checking):** (a) if the method of moments needed infinitely many rungs, or needed uniformity in t, to give one empty window, the reduction is incomplete; (b) if B (the Fourier mass of the window kernel) could grow like a power of q, the condition max|S| = o(q²) would not suffice; (c) if independent code gave a different S(h), the identity is in doubt.

**(a) Complete (derived).** For a fixed C take t = 2C + 1. By Bonferroni, P(N = 0) ≥ Σ_{j<2r} (−1)^j E[(N)_j]/j!, truncated after an odd term. If the first 2r factorial moments are within ε of t^j, then P(N = 0) ≥ e^{−t} − (tail of the alternating series) − ε·e^t, and that is positive once 2r ≳ e·t and ε is small. So **finitely many rungs per C, no uniformity in t, any infinite family of q**. The build's §5.1 is correct and complete. One honest addition: the conclusion needs only liminf P(N_{tv/k} = 0) > 0. Poisson is sufficient, not necessary.

**(b) B = O(1) is now derived (it was "unproved").** R̂_L(h) = Σ_x Σ_y w(x,y)·e(h·x̄·y/v). For fixed x, y ↦ w(x, y) is a trapezoid: the convolution of boxes of lengths L and L − |x|. So its transform at θ is at most min(L, 1/(2‖θ‖))². As h runs over the nonzero residues, h·x̄ does too. So
Σ_{h≠0} |inner| ≤ 2 Σ_{g=1}^{v/2} min(L², v²/(4g²)) ≤ 2(Lv/2 + Lv/2)(1+o(1)) = 2Lv(1+o(1)).
Summing over the 2L − 2 values of x gives ≤ 4L²v. Removing the two excluded terms y = 0 and y = x (weight ≤ L each) adds at most 4L²v. **Hence B ≤ 8.** Measured B = 0.81–1.23. So **the third rung's Poisson limit follows from max_{h≠0}|S(h)| = o(q²) alone.**

**(c) Reproduced exactly (measured, `s_check.out`).** S(h) depends only on ratios of differences, so it is the same for every Singer set of order q. From my own construction: max|S| = 1614.930 (q = 41) and 5523.755 (q = 89), identical to the build's. So max|S|/q^1.5 = 6.15 and 6.58.

**Gauss-sum statement: right.** S(h) = Σ_{δ≠0} D̂(hδ̄)·e(−h·b(δ)·δ̄/v) − (v−1)(1 + e(h/v)). Re-derived: each nonzero δ is d₂ − d₁ for exactly one pair, b(δ) = d₁. That gives |S| ≤ (v−1)(√q + 2), and with B ≤ 8 the relative error is ≤ 8√q/t·(1 + o(1)). It misses by a factor √q, up to the constant.

**What the third-moment shortfall is (derived + measured, `third_moment_ap.out`).** A Sidon set has no three-term progressions: a + c = 2b breaks the Sidon property. So T(ρ) = 0 at ρ = 2, 1/2 and −1 (checked: all three zero at q = 41 and 89). Those three ratios carry 1.5L² of the L³ window triples, predicting E3/hypergeometric ≈ 1 − 1.5/L. At q = 71…131 this explains 79–231% of the measured shortfall, the right order. **The shortfall is an any-Sidon effect of size about 1/(tq), and it vanishes.** It is no obstruction to the Poisson limit.

**Higher rungs (§5.4).** The count "|S_j| ≈ q^{j/2} even with perfect cancellation" is a heuristic, not checked here. At j = 4 it gives relative error of order 1/t², which does not go to 0, so "borderline" should read **"fails"**. The sup-norm route proves at most the third rung. That agrees with the build.

**Verdict 4: stands with repair** (B ≤ 8 derived; j = 4 fails rather than borderline; Poisson is sufficient, not necessary).

---

## 5. The random-Sidon baseline the build never built

**Why a literal "random Sidon set of matched size" does not exist (derived / recognised):** a random or greedy Sidon process in Z_v stalls at size of order (v log v)^{1/3}, far below k ≈ √v. At k ≈ √v the only Sidon sets known are algebraic. So the baseline is a 2 × 2 design:

| | symmetric under ×p | not symmetric |
|---|---|---|
| dense Sidon | Singer, Bose with q = p^m | Ruzsa (p prime); Singer/Bose with q prime (the symmetry is negligible) |
| not Sidon | **rinv**: random union of ×p orbits, same size | uniform random k-subset |

**Kill conditions (before the runs):** if Bose and Ruzsa did not share the long-scale deficit cap, the "flat spectrum" story is Singer-specific; if they did not share the moment shortfall and wall pull-in, those are Singer effects.

**Measured** (`analyze_full.out`, `summarize_full.out`, `occ.jsonl`):
- **Long-scale deficit at L = v/2** (largest over images, set / random): Singer 0.55–0.68, Bose 0.58–0.67, **Ruzsa 0.49–0.60**. All dense Sidon families sit below random. Derived reason: Σ_a N(a)² over translates = kL + Σ_d r(d)(L − |d|)⁺ depends only on the difference function. For a perfect difference set it is the **same for every image**, so no image has a lucky large variance, while random sets do. **Any-dense-Sidon effect.** It weakens the build's T2 argument "Singer runs at 0.67 of random". That is true of every family we have, so it says nothing special about Singer. The build's question "does any family exceed random?" stays the right T2 eye.
- **Generic wall pull-in** (mean outer neighbour of gaps of 8–10 mean gaps, set / random): Singer prime q: 0.966 / 0.992 (509), 0.981 / 0.987 (1021), 0.992 / 0.998 (2039). Bose: 0.993 / 0.978 (509), 0.985 / 0.984 (1021), 0.992 / 1.000 (2039). It is small, shared, and shrinks with q. The build's "restoring back-reaction" (0.81 at q = 101) is a **finite-size Sidon effect fading roughly like 1/q**, not a law.
- **Moments and vacancy** with capped samples (120–300 images): the random baseline itself scatters 0.96–1.04 in the third moment at t = 1, and 0.73–1.19 in vacancy at t = 6. **Failed this way:** a capped run cannot resolve the build's 0.98–0.999 shortfall or its vacancy ratio 0.77. It needs full-image runs (Open Math item 3 below). The no-three-term-progression derivation in §4 is the better instrument for this.
- **Best excess E*:** Singer is below random in most non-power-of-two q (by −0.9 to −1.3) and Ruzsa far below (−3.7). Only the symmetric families beat random, and **rinv beats them all**.

**Verdict 5: built; the effects split into symmetry effects (powers of two) and any-dense-Sidon effects (deficit cap, moment shortfall, pull-in). None is a Singer-specific signal.**

---

## 6. T2 (§7)

**Kill condition:** if one law beat the other by ΔAIC > 6 on the exact optima, the build's "tie" is wrong.

**Measured** (`t2_fits.out`, the full exact-optimum table k = 10…28 including k = 21 = 333, which the build's witness file lacked). Fit errors (rms) and AIC, two-parameter forms in brackets: c·k^1.5: rms 8.08, AIC 81.4 [c·k^1.5 + b·k: rms 8.04, AIC 83.2]; a·k ln k: rms 8.87, AIC 85.0 [a·k ln k + b·k: rms 8.26, AIC 84.2]. ΔAIC ≈ 2.8 slightly favours k^1.5 at one parameter, and it is not decisive. The build's tie stands, and its stationary-point explanation (ln k/√k flat near k = e²) is correct (derived). Out of sample, both laws fail against the best-known savings, in opposite directions (k = 3999: 310,745 and 79,334 against 116,357).

**New data, Rokicki–Dogon b(R) along q = 2^11…2^21 (measured, fetched):**
- b/ln N = 1.10, 1.19, 1.23, 1.27, 1.38, 1.41, 1.56, 1.36, 1.36, 1.38, 1.40;
- b/N^{1/4} = 0.369 → 0.028;
- fits: b = 1.72 ln N − 8.25 (rms 1.62); b = 0.44 (ln N)^1.36 (log rms 0.056); b = 7.3·N^0.062 (log rms 0.076).
- Six decades of N **cannot separate (ln N)^1.36 from N^0.062.** No finite data can refute "Erdős 30 true", which allows any exponent ε. It could only refute a claimed exponent.
- Mechanism prediction (conjecture): empty fixed-point bubble 0.5 + ln M + ln ln M + γ, with M ≈ q²/(6m), times the measured inside-mark gain of 1.3–1.5. That gives 18.2–21 at 2^11 (Rokicki–Dogon 16.70), 28–32 at 2^17 (36.65) and 36–43 at 2^21 (40.76). The order c·ln N + O(ln ln N) fits; 2^17 sits above it.

**Verdict 6: stands with repair.** Repair: "excess grows like a logarithm" should read "measured excess along powers of two to N ≈ 4.4·10^12 is 1.1–1.6·ln N. The extreme-value mechanism predicts c·ln N + O(ln ln N) (conjecture). The data alone cannot exclude a small power." T2 is unsupported by every family measured, and the reason is now sharper: every dense Sidon family caps long-scale deficits below random (§5).

---

## 7. §6 the two books, signed walls, dual flow

**(a) Identity (derived, `books_check.out`).** With H e_i = g_i e_{i+1}: HH* = diag(g_{i−1}²), H*H = diag(g_i²), so [H,H*] = diag(g_{i−1}² − g_i²). H² e_i = g_i g_{i+1} e_{i+2}. Then (1/8)Σ(a² − b²)² + (1/4)Σa²b² = (1/8)Σ(a⁴ + b⁴) = (1/4)Σg⁴. **True for k = 3 and k ≥ 5. False for k = 2 and k = 4**: there the entries of H² and H*² land on the same positions (i+2 ≡ i−2), and the error measured from the matrices is 96–100%. Irrelevant for Singer sets (k ≥ 17) but needed for "exactly". Note also that the "fixed budget" (1/4)Σg⁴ is fixed **per image** and varies across images, dominated by G⁴, as the build says.

**(b) Signed walls at the fixed point — my first model failed this way, then the repaired one held.**
- Before the run I predicted the outer gap beyond the right wall b to be ≈ 1.5–2 mean gaps, because the even positions in (b, 2b) are forbidden (their halves lie in the gap). **Measured 0.99–1.00** for q ≥ 512. The model failed this way.
- The reason: **2b is a forced echo mark at distance exactly b.** The next mark beyond the wall is whichever comes first: the first odd arrival A (the push out, at halved density) or the echo at distance b (the pull in). So **O_b = min(A, b)** (derived).
- With A and b each exponential with mean 2 mean gaps: E[O_b] = 1 mean gap exactly; P(the echo is the outer neighbour) = 1/2; E[O_b | b] = 2(1 − e^{−b/2}) in mean gaps.
- **Measured** (`dual_flow_walls.out`, 3,000 images × 2 walls; walls read signed, the left wall mirrored): overall 0.992 and 0.997 at q = 1024 and 2048; P(echo) = 0.496 and 0.498.

| b / mean gap | [0,0.5) | [0.5,1) | [1,2) | [2,3) | [3,5) | [5,8) | ≥ 8 |
|---|---|---|---|---|---|---|---|
| model | 0.225 | 0.609 | 1.029 | 1.410 | 1.694 | 1.895 | 1.981 |
| Singer 2048 | 0.223 | 0.599 | 1.043 | 1.371 | 1.686 | 1.913 | 2.129 |
| rinv 2048 | 0.220 | 0.598 | 1.047 | 1.411 | 1.588 | 1.829 | 2.114 |

- Back-reaction one step along the orbit: the inner gap of the echo mark 2b (towards 0) is min(A′, b), because b itself is an odd mark at distance b. Model and measurement agree in every bin (e.g. 1.044 against 1.029 and 1.717 against 1.694 at q = 2048).
- **Reading:** the build's "push-out (1.19–1.25)" is the large-b half of one two-sided law. A small fixed-point gap pulls its next mark in to exactly its own length (the echo); a large one pushes it out to double spacing. The two balance to exactly one mean gap. That is the owner's "dual flow" as an exact, measured statement at the fixed point. It is a symmetry effect: rinv shows it identically.

**Verdict 7: identity stands with repair (k ≠ 2, 4); signed-wall reading stands with repair (push and pull, O_b = min(A, b)); the generic "restoring" flow is a fading Sidon finite-size effect (§5).**

---

## WHAT I WOULD BUILD FROM WHAT SURVIVES (round-2 plan)

1. **T1 via the antipode, characteristic 2 (target theorem).** By G₀ = 2·G_antipode (exact), a gap of length ℓ covering the *prescribed* point (v+1)/2 in some image gives a fixed-point gap 2ℓ and excess ≈ ℓ/q. So T1 along q = 2^m needs, for every fixed t, some unit u with u·D′ empty on a window of length t·q around one prescribed point. That ensemble has only one free parameter, u. Its j-th rung is a **multiplicative** correlation: j-tuples from the window whose ratios match ratios of D′. The ×2 invariance kills every multiplicative character with χ(2) ≠ 1 on D′ (build §4.4). Build: write rung 2 exactly as a sum over characters with χ(2) = 1 (a subgroup of index 3m), measure it at q = 2^6…2^11, and see whether index-3m restriction buys the √q that the Gauss bound misses.
2. **T1 via the dilate-and-translate ensemble (kept).** With B ≤ 8 now derived, the third rung is exactly "max_{h≠0}|S(h)| = o(q²)". Next: express S(h) as an incidence sum over points and lines of PG(2,q) (ratios of differences are cross-ratios on the line D), and test whether known cross-ratio or Kloosterman-type bounds give q^{2−δ}. Rung 4 needs the averaged form (K_j-avg) and should be framed as such from the start.
3. **Certified records.** Add the q = 4096 Bose ruler (floor excess 20) and the q = 8192 Singer ruler (floor excess 23) to the lane, cited to Rokicki–Dogon. Run the fixed-point search at q = 16384 (Rokicki–Dogon 24.60) and 32768 (28.74) as the calibration chain (Open Math 1).
4. **T2 eye.** Use rinv (random ×2-symmetric sets) as the upper envelope: it beats Singer by about 3 in excess. Ask whether *any* dense Sidon family with a multiplier symmetry can be found whose long-scale deficit exceeds random. That is the only T2 signal left. The flat-second-moment cap is now derived for perfect difference sets, so the search must go beyond them, for example to near-perfect Sidon sets with uneven difference functions.
5. **Dual flow, general p.** Extend O_b = min(A, b) to p ≥ 5. Beyond the wall a fraction 1/p of positions is forbidden (push), and the echo pb sits at distance (p−1)b (pull). Predict E[O_b] and P(echo) and measure them at q = 125, 625, 343. Then read E_minus locally at the fixed-point wall, signed, with these laws as the null.

### Open Math run suggestions (Jeromie leads; these are suggestions)
1. **Fixed-point search, q = 16384 and 32768**, Singer and Bose: `break_eye.c` fp mode, window ±130 mean gaps, m ≤ 60. Calibration first: q = 8192 must return 22.1321 at m = 16, and q = 4096 Bose must return 19.8695 at m = 12. These values do not depend on the seed, because the invariant translate is unique. Eye: per m, the best excess and the fixed point's position in the bubble; compare with Rokicki–Dogon 24.60 and 28.74. Cost: about 5·10^10 multiply-mod operations at 16384, about 4·10^11 at 32768. For v > 2^31 the ruler extraction needs 64-bit storage, and the Sidon check should be streamed.
2. **(K3) past q = 131**: max|S(h)|/q^1.5 at q = 167, 173, 293, 383 (the build's suggestion 2). With B ≤ 8 now derived, B no longer needs measuring.
3. **Full-image moments**: third and fourth factorial moments and vacancy at t = 1…8, for Singer, Bose and Ruzsa at q = 101…521, every image, against the 1 − 1.5/L no-progression prediction. The capped runs here could not resolve the differences.

---

### Files (all in `/home/claude/bb/false_r1_break/`)
Code: `break_eye.c` (binary `break_eye2`; modes full / fp / occ / dump; families Singer, Bose–Chowla, Ruzsa; the random and rinv baselines), `run_full.py`, `analyze_full.py`, `summarize_full.py`, `dual_flow_walls.py`, `extract_verify.py`, `t2_fits.py`, `third_moment_ap.py`, `s_check.py`, `books_check.py`, `run_occ.py`.
Data and outputs: `full.jsonl` (64 runs), `analyze_full.out`, `summarize_full.out`, `dual_flow_walls.out`, `fp_S4096.json`, `fp_B4096.json`, `fp_B4096_w130.json`, `fp_S8192.json`, `fp_B8192.json`, `verify_*.out`, `ruler_B4096_u1162009_m12.txt`, `ruler_S4096_u572099_m6.txt`, `ruler_S8192_u936127_m16.txt`, `t2_fits.out`, `third_moment_ap.out`, `s_check.out`, `books_check.out`, `occ.jsonl`, `run_occ.log`.
Seeds: full sweep seed 5; fp runs and ruler extraction seed 1 (`extract_verify.py` needs the same seed to rebuild a ruler from its u). The first eight rows of `full.jsonl` (Singer, q = 16…2048) came from the first build of the same source. That build had a bug in the random-orbit baseline that hangs in characteristic 3 only; it was fixed before any odd-characteristic run, so the p = 2 rows are unaffected.
