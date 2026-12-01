# Erdős Problem 30 — FALSE side, round 5: the breaker's report, and the rebuild

**Jeromie Beasley** · breaker, round 5 (false side) · 1 December 2026
Working folder: `/home/claude/bb/false_r5_break/` (every script carries a `# SCRIPT:` line; outputs `*.out`, `*.jsonl`). The target `/home/claude/bb/false_r5/BUILD_FALSE_R5.md`, its scripts and outputs, and every earlier folder were read; none was written to. No repository was touched.

**Method.**
- Attack exactly the one inequality the builder named, (★), and the items that feed it.
- Write the kill condition before each run.
- Try every failed idea the opposite way before calling it.
- Inherit what survives: the section REBUILT BY THE BREAKER is my own build, for the round-5 builder to attack next.

**Grades.** derived · measured · recognised · conjecture · failed this way · stands · stands with repair.

**Words in full.**
- N_L(u, a) = the number of marks of uD + a in [0, L).
- "Hypergeometric" = C(v−L, k)/C(v, k), the empty-window probability of a uniformly random k-subset.
- "Far windows" = windows whose centre lies more than R = min(100 mean gaps, v/12) from the doubling fixed point 0 and the period-2 points v/3, 2v/3. For odd p > 13 only 0 is excluded.
- "rinv" = one random union of full doubling orbits with exactly k marks (symmetric, not Sidon). "Dilate null" = all dilate images of one rinv.

**A note on mirrors (asked for).** Every reading here is taken over all distinct images counted modulo the reflection u ↦ −u, and over all translates. They are mirror-invariant by construction, so **mirroring is no test for them**, and none is claimed. The tests used instead:
- matched controls: the dilate null, with the same size, symmetry and image count;
- same-distance windows: the near and far split, at the same lengths and the same budgets;
- independent families: Singer and Bose, prime q and powers of 2.

---

## 0. Verdicts

| Item | Verdict | Where |
|---|---|---|
| (a) (★) ⟹ h(N) − √N ≥ (1+t)/2 − o(1) | **Stands, exact.** The excess k − √(v − L) is 1.5012, 1.5001, 1.5000 at t = 2 for q = 101, 1031, 10⁶ (and 2.5113 → 2.5000 at t = 4), approaching (1+t)/2 from above. With a deletion budget of m marks the cost is exactly m. The rung count needed is about 3.4·t for a lower bound of e^{−t}/2, not e·t; e·t is where the terms start to fall. | §1 |
| (b) Is (★) plausible? | **Measured: yes, in every family.** At each fixed t, P(N = 0)/hypergeometric → 1 as q grows: Singer and Bose powers of 2 from 64 to 4096, and prime q from 101 to 2003. Far windows follow **one cubic law, ln(P/hypergeometric) ≈ −c·t³/q**, steady in q: c = 0.53–0.65 (Singer powers of 2), 0.45–0.53 (Bose, q ≥ 1024), 0.03–0.08 (prime q). Orbit thinning does **not** push P toward zero: windows near resonances raise P (2.1× at t = 12, Singer 4096), and the far deficit fades like 1/q. | §2 |
| (c) Bunyakovsky dependence | **Stands with repair.** The prime-v route needs infinitely many primes q with q² + q + 1 prime: a two-polynomial prime pattern, Schinzel's Hypothesis H for (x, x²+x+1). That is stronger than Bunyakovsky, which concerns one polynomial over all integers. Prime powers add nothing: v prime forces q = p^{3^s} (round-4 break lemma), and only 8, 27, 512 and 1331 exist below q ≈ 2·10⁶. Composite v is already inside the measurement of (★): every power-of-2 row of §2 has composite v. Only the proof of rung 3 needs v prime. | §3 |
| (d) Theorem J | **Stands, independently re-derived and checked at the prime powers q = 8 and 27**, which the build did not cover. My own F_{p^{3m}} field code gives: T equals the Singer ratio count at every residue; the identity holds to the last digit (3972.328767; 177795.107001); \|K + q − 2\| = q^{3/2} at every (λ, x) to 3·10⁻¹³; Var = 54.4 ≤ 194.9 and 234.9 ≤ 4286.4. Mean K = 7.99 and 9.06 against 3m = 9. | §4 |
| (e) Same-dilate control (cost ratio 0.47–0.53) and the off-centre Sidon signal at 12 mean gaps | **Ratio stands, sharpened. The signal stands and is confirmed on all translates.** The builder's off-centre side used 8 centres, three of them within 3.5 mean gaps of each other (480.5, 482.6, 484.0), so they are not independent. Its ℓ = 12 empty-window entry rests on **3.0 windows** (ℓ = 10: 18). With every far translate in place of 8 centres, the real Singer 2048 ratio is 0.497 / 0.494 / **0.500** at ℓ = 8 / 10 / 12 (builder 0.496 / 0.503 / 0.526). Off-centre Sidon signal: real/dilate-null P(N ≤ 2) at t = 12 is 0.87 and 0.86 (Singer 2048, 2 seeds), 0.87 and 0.89 (Bose 2048). | §5 |
| (f) Sidon tail transfer "failed this way" | **Tried the opposite: it works modestly, and the build's failure is a wrong law shape.** The Sidon constant is taken from generic windows (real/dilate null, c = 0.396 at Singer 2048, cubic law). It is carried to the fixed point by the half-cost map x ↦ x/2, with zero parameters fitted on fixed-point data. χ² over all 24 points is **39.3, against 45.6 with no Sidon term.** Fitting on the largest q (Singer 8192) and transferring *down* gives c = 0.30 and χ² = 36.7. Control without halving: χ² = 1265. **The tail term is cubic in the window length and halves at the fixed point. The build's quadratic x² law was the wrong shape.** | §6 |

---

## 1. (a) The implication, every step (derived; `implication_check.py`)

**Kill condition (written before):** any step where the cyclic empty window does not yield an integer Sidon set of the stated span, or where the limit is not (1+t)/2.

1. **From a cyclic window to an integer ruler.**
   - If [a, a+L) contains no mark of uD, all k marks lie in the arc [a+L, a+v−1], which is v − L consecutive residues.
   - Lift them to integers in that order. A set that is Sidon modulo v is Sidon in the integers for any choice of representatives, since an integer coincidence x − y = z − w reduces to one modulo v.
   - So h(v − L) ≥ k.
2. **The excess.** E = k − √(v − L), with v = q² + q + 1, k = q + 1 and L = ⌈t·v/k⌉ = t·q + O(t), since v/k = q + 1/(q+1).
   - Then √(v − L) = q·√(1 + (1−t)/q + O(1/q²)) = q + (1−t)/2 + O(t²/q).
   - So **E = (1+t)/2 − O(t²/q)**. Measured: 1.0000, 1.5012 / 1.5001 / 1.5000, 2.5113 → 2.5000, 4.5628 → 4.5000 (q = 101 → 10⁶).
3. **Deletion budget.** With m marks allowed in the window, E_m = k − m − √(v − L): the budget costs exactly m, so it pays only when t grows by more than 2m.
4. **Unbounded excess.** For each C, choose t = 2C + 1. (★) at t gives, for every large prime-v order q, an empty window, hence E ≥ C + 1 − o(1). **Stands.**

**Rung count (corrected).** The Bonferroni lower bound needs the alternating Poisson series truncated at an odd index n with partial sum at least e^{−t}/2. Measured: n = 7, 13, 27, 55 at t = 2, 4, 8, 16, so n ≈ 3.4·t. The builder's "2r ≈ e·t" is where the terms start to decrease, not where a positive bound is guaranteed. Rungs 1–3 alone give t < 1.5961 and an excess of 1.298, as the build says.

**Not needed, but true:** (★) asks for positive probability, while the excess needs only one empty window per q. The moment method delivers probability anyway, so (★) is the natural form for it.

---

## 2. (b) Is (★) plausible? Every family, all images, all translates (`window_eye.py`, `window_sweep.jsonl`, `analyze_windows.out`)

**Kill condition (written before):** for some fixed t, P(N = 0)/hypergeometric falls with q in a family, the sign that the liminf could be 0.

**Method (derived).** For an image with sorted marks x_i, the window [a, a+L) has N ≤ m exactly when x_{i+m} ≥ a + L, where x_i is the first mark at or after a. The qualifying starts a in (x_{i−1}, x_i] therefore form an interval of length max(0, min(x_i, x_{i+m} − L) − x_{i−1}). Summing over i and over all images gives P(N_L ≤ m) exactly, over every translate.

**Measured, empty windows, P/hypergeometric ("all" is the (★) quantity; "far" excludes the resonance zones):**

| family, q | t = 4 all / far | t = 8 all / far | t = 12 all / far |
|---|---|---|---|
| Singer 256 | 0.97 / 0.80 | 1.94 / 0.34 | 3.34 / 0 |
| Singer 512 | 1.03 / 0.92 | 1.65 / 0.53 | 5.96 / 0.15 |
| Singer 1024 | 0.99 / 0.95 | 1.28 / 0.73 | 3.96 / 0.38 |
| Singer 2048 | 1.005 / 0.978 | 1.20 / 0.865 | 3.32 / 0.636 |
| Singer 4096 (40,000 images) | 0.999 / 0.991 | 1.07 / 0.933 | 2.11 / 0.793 |
| Bose 1024 / 2048 / 4096 | 1.02 / 0.96 · 1.00 / 0.99 · — | 1.43 / 0.76 · 1.17 / 0.89 · — / 0.93 | 5.0 / 0.47 · 3.3 / 0.65 · — / 0.79 |
| Singer prime q = 401 / 809 / 1601 / 2003 (20,000 images) | 1.00 / 1.00 | 0.95, 1.00, 0.99, 0.99 | 0.94, 1.10, 0.91, 0.96 |

**The cubic law (measured).** −ln(P_far/hypergeometric)·q/t³ at t = 8, 10, 12:
- Singer powers of 2: 512: 0.63, 0.65, 0.57; 1024: 0.62, 0.57, 0.57; 2048: 0.58, 0.53, 0.54; 4096: 0.55, 0.53, 0.55.
- Bose: 1024: 0.54, 0.46, 0.44; 2048: 0.45, 0.45, 0.52; 4096: 0.53, 0.52, 0.52.
- Prime q: 0.03–0.08.

The constant holds steady across an 8-fold range of q. So at fixed t the deficit is exp(−c·t³/q) → 1.

**Readings.**
- **(★) is consistent with every reading, with liminf P(N = 0) = e^{−t}.** (Measured to q = 4096; the limit itself is a conjecture.)
- **Orbit thinning does not push P toward zero.**
  - Near the resonances it *raises* P (the "all" column runs 1.07–5.96 above hypergeometric at t ≥ 8 for powers of 2): the half-cost windows.
  - Far from them, the symmetric part is itself a fading term: rinv/hypergeometric = 0.87–0.92 (Singer 2048) and 0.74 (Singer 1024) at t = 12.
- **The cubic law also covers the logarithmic scale.** At t = C·ln q, c·t³/q → 0. This agrees with the measured largest gaps of about 3·q·ln q.
- **Split, Singer 2048 at t = 12 (measured):** total 0.636 ≈ symmetric part (rinv 0.87–0.92) × Sidon part (real/rinv 0.69–0.73). The Sidon part alone also follows −c_S·t³/q, with c_S = 0.37–0.41 at both 1024 and 2048 (Singer).
- **Open (conjecture):** prime q, where the multiplier orbit has size 3, show a *total* c of only 0.03–0.08. So the Sidon cost of long windows is amplified by the doubling symmetry. A doubling-invariant Sidon set carries forbidden ratios (round-2 break: x ∈ S ⟹ 3x ∉ S) that a prime-order multiplier does not. This is a Sidon-times-symmetry interaction, not Sidon alone.
- **Budget m = 2 (far, against Poisson):** the same pattern, rising with q at every t (Singer t = 12: 0.37, 0.57, 0.77, 0.89 at 512 → 4096).

**Verdict on (★): plausible, measured in both families and at prime q, with an explicit fading law.** Not proved.

---

## 3. (c) Bunyakovsky, and bringing composite v in

- **Repair (derived).** The prime-v route needs infinitely many *prime* q (or q = p^{3^s}) with q² + q + 1 prime. Bunyakovsky's conjecture for x² + x + 1 asks only for infinitely many integers x with x² + x + 1 prime. Our need is the joint pattern (x prime and x² + x + 1 prime): Schinzel's Hypothesis H, or the Bateman–Horn conjecture, for the pair. **Stronger than Bunyakovsky; open either way.** The prime-power escape is closed: v prime forces m = 3^s, and below q ≈ 2·10⁶ only q = 8, 27, 512, 1331 occur (`window` folder search, round-4 break lemma).
- **What composite v costs (derived).** Of the three uses of primality listed in build §4.4, only the proof of rung 3 is affected. The quantity in (★) is defined for every v: dilates over units, translates over Z_v. **It is measured here at composite v:** every power-of-2 row of §2 (v = 4^m + 2^m + 1, for example 4161 = 3·19·73), and the law is the same.
- **A concrete route to composite v (conjecture, recognised class).** Non-unit differences make up a fraction 1 − φ(v)/v ≤ Σ_{ℓ|v} 1/ℓ of all differences. If every prime factor ℓ of v exceeds q^δ, the ratio identity holds up to a relative error O(q^{−δ}·(number of factors)). The rung-3 theorem then carries over with that error.
  - What is needed: infinitely many primes q with q² + q + 1 free of prime factors below q^δ.
  - That is the kind of statement lower-bound sieves give for a quadratic at prime arguments. Results of this almost-prime type exist as a class (recognised); I have not verified a specific theorem.
  - This would remove Hypothesis H from the route. **Untested.**

---

## 4. (d) Theorem J from scratch (`theorem_j_scratch.py`, `theorem_j_scratch.out`)

**Kill condition (written before):** any (λ, x) with |K_λ(x) + q − 2| ≠ q^{3/2}, a mismatch of T with the Singer ratio count, or a failure of the identity, at a prime power.

- **Field.** F_{q³} = F_p[t]/(f) with f primitive of degree 3m (2⁹ and 3⁹ elements). F_q* is the set of elements whose exponent is a multiple of v. log x = exponent mod v.
- **The q − 2 correction (derived again).** For x′ ∈ F_q∖{0, 1}, both x′ and 1 − x′ lie in F_q*, where every character of G is 1. That is q − 2 terms equal to 1. x′ = 0 and x′ = 1 do not occur in the sum over x′ ∉ F_q, but they sit inside the full Jacobi sum with value 0. ✓
- **The product character is never trivial (derived again).** χ^{−λb}·χ^{λa} is trivial only if a ≡ b, that is 1 − x = c·x with c ∈ F_q*, that is x = 1/(1+c) ∈ F_q (c = −1 is impossible), which is excluded. ✓
- **Measured:**

| q | T = Singer count at every residue | v·Var / (1/v)ΣK | max \| \|K + q − 2\| − q^{1.5} \| | Var / bound | mean K |
|---|---|---|---|---|---|
| 8 | yes | 3972.328767 / 3972.328767 | 1.8e−14 | 54.4 / 194.9 | 7.99 |
| 27 | yes | 177795.107001 / 177795.107001 | 3.4e−13 | 234.9 / 4286.4 | 9.06 |

**Theorem J stands.** The mean K sits at 3m = 9 at the prime powers, as at the primes (3).

---

## 5. (e) The same-dilate control and the off-centre Sidon signal (`cost_ratio_alltranslates.py`)

**Kill condition (written before):** the 0.47–0.53 band or the ℓ = 12 signal is a small-sample artefact.

- **Small samples, found.**
  - The builder's 8 off-centre centres (mean gaps 1291.3, 480.5, 1839.3, 1851.3, 1031.4, 482.6, 1982.3, 484.0) include three within 3.5 mean gaps of each other. At ℓ = 12 those windows overlap almost entirely.
  - Expected empty windows behind the builder's off-centre P(N = 0): 122.9 (ℓ = 8), 18.0 (ℓ = 10), **3.0 (ℓ = 12)**.
- **Replacement: all far translates** (about 10^11 windows at q = 2048). Real Singer 2048 cost ratio: **0.497 / 0.494 / 0.500** at ℓ = 8 / 10 / 12, against the builder's 0.496 / 0.503 / 0.526.
  - The band tightens to 0.49–0.50 for the real set. The ℓ = 12 departure (0.526) was noise.
  - The rinv rows mix the builder's rinv centres with my rinv far windows, which are *different* random sets. They read 0.500–0.515 and are reported only as a range.
  - **Stands, sharpened.**
- **Off-centre Sidon signal at 12 mean gaps.** Real/dilate-null for P_far(N ≤ 2), all translates:
  - Singer 2048: 0.87 and 0.86;
  - Bose 2048: 0.87 and 0.89;
  - Singer 1024: 0.78 and 0.72;
  - for m = 0: 0.73 and 0.69 (Singer 2048).
  - The builder's 8-centre reading (3.76e−4 against 4.3–4.9e−4, ratio 0.77–0.87) agrees. **Stands, and now rests on all translates and two families.**
- **Same-distance check (near against far at equal length and budget).** Near windows carry the excess emptiness and far windows the Sidon deficit, at every q (§2 table). The control's "centre against off-centre" contrast is the near/far contrast at the fixed point only.

---

## 6. (f) The Sidon tail transfer, the opposite way (`tail_transfer_opposite.py`, `tail_transfer_opposite.out`)

**Kill condition (written before):** with c taken from generic windows only and the half-cost map, χ² on the builder's 24 fixed-point points is no better than with no Sidon term (45.6).

| variant (no fixed-point parameter unless stated) | χ², 24 points |
|---|---|
| no Sidon term (orbit law) | 45.6 |
| **c = 0.396 from Singer 2048 generic windows, half-cost map (x/2)** | **39.3** |
| c per family (Bose c = 0.409 from Bose 2048 generic windows) | 39.8 |
| control: same c, **no** halving | 1264.8 |
| opposite direction: c fitted on Singer 8192 fixed-point data alone (c = 0.30), transferred down to all q | 36.7 |

**Readings.**
- The Sidon tail term transfers when it has the right shape: **−c·(x/2)³/q, cubic in the window, halved at the fixed point.** The constant from generic windows (0.40) and the one from the largest-q fixed-point data (0.30) agree to within about 25%.
- The build's law ln ratio = α − β·x² had the wrong exponent. Its best variant (β·q fixed, α = 0) gave 43.6.
- The halving is essential (1265 without it). That is direct support for the half-cost reading of the fixed point, from an independent observable.
- What is left: the moderate-gap excess (Bose 4096: z = +2.8, +2.5 at x = 8, 12). That is mass moved inward, which no multiplicative tail factor makes. The dual flow's back-reaction on the bulk is still unmodelled.
- **The Sidon tail law stands with repair, as the cubic half-cost law.**

---

## 7. Dual flow and atlas (structural only)

| Item | Dual flow | Atlas |
|---|---|---|
| (★) | Push: resonance windows hold *more* empty space (the halved density); pull: the Sidon cap holds *less* in far windows. The two meet in the cubic law with opposite signs, and both fade as q grows. | B151 (the offset −ln P = t + c·t³/q: a cubic curvature on the offset), B182 (slow fade, measured as 1/q), B20 (a second observable: the constant c, not growth data) |
| Fixed-point tail | Push (half cost) halves the window length that the Sidon pull acts on: the x/2 in the law | B75 (extremal element), B98/B100 (the wall law composes push and echo) |
| Rung 3 | Field shift against dilation | B194, B196 (Jacobi sums on their circle; the family mean is 3m), B104 (moment order 2) |

---

## 8. Open Math run suggestions (Jeromie leads; suggestions only)

1. **The cubic vacancy law at q = 8192 and 16384** (both families), and at prime q up to about 10⁴ (20,000 images each).
   - Calibration: Singer 2048, all images, P_far(N = 0)/hypergeometric = 0.865 at t = 8 and 0.636 at t = 12 (`window_sweep.jsonl`).
   - Eye: the constant c = −ln(ratio)·q/t³ at t = 8…16. It should stay near 0.55 (Singer), 0.5 (Bose), 0.05 (prime q).
2. **Factorial cumulants of N_L in far windows** (t = 4…12, Singer 2048 and prime q = 2003), to test whether c·t³/q is the third factorial cumulant (§9, R3).
   - Calibration: the factorial second moment must equal the hypergeometric value to 10⁻¹² (the perfect-difference property).
3. **The sieve route to composite v:** for primes q ≤ 10⁵, the smallest prime factor of q² + q + 1, against q^δ.

---

## REBUILT BY THE BREAKER

**The inherited item:** (★), quantified, with the third rung attached and its hypotheses corrected. The round-5 builder attacks this next.

**R1. The vacancy law (measured; conjecture for all q).**
For Singer and Bose dilate-and-translate ensembles at every fixed t,

  **P(N_{⌈tv/k⌉} = 0) = hyp(t) · exp(−c_F·t³/q·(1 + o(1))) · (resonance factor ≥ 1),**

with c_F as follows:
- 0.53–0.65 for Singer at powers of 2;
- 0.45–0.53 for Bose (q ≥ 1024);
- 0.03–0.08 for prime q;
- steady over 512 ≤ q ≤ 4096.

The resonance factor comes from windows within R of the doubling fixed point and the period-2 points, and only raises P. **Consequence:** liminf P(N = 0) = e^{−t} > 0 at every t, which is (★).

**R2. The split, and the half-cost transfer (measured).**
- c_F = c_symmetric + c_Sidon. c_Sidon = 0.37–0.41 (Singer 1024 and 2048, against the dilate null).
- The fixed-point gap of x mean gaps carries the same Sidon factor at half length, exp(−c_Sidon·(x/2)³/q), with no refit. χ² 39.3 against 45.6 (24 points). The largest-q fixed-point fit gives c = 0.30.

**R3. The bridge to the third rung (derived skeleton; conjecture for the constant).**
- −ln P(N = 0) = Σ_j (−1)^{j+1} κ_[j]/j!, where κ_[j] is the j-th factorial cumulant of N_L.
- For a perfect difference set κ_[2] matches the hypergeometric value exactly (rung 2).
- **So the first deviation from the hypergeometric vacancy is third order:** −κ_[3]/6 ≈ t³·(E₃/H₃ − 1)/6 at leading order in t.
- The measured shape t³/q is exactly the shape a third factorial cumulant of relative size c/q produces. That is the same object the third-rung theorem controls, through Var(T) = o(q²/ln q), in the form |E₃/H₃ − 1| = O(√(Var(T)·ln q)/q).
- **Conjecture R3:** c_F·t³/q is the third-cumulant term, and higher cumulants enter at order t⁴/q² and beyond.
- If R3 holds, (★) at fixed t follows from the third rung together with a bound on the higher factorial cumulants of size o(1) at fixed t. That is a much shorter list than "every rung j ≤ 3.4t".
- Check to run first: the sign. The far-window deficit (P below hypergeometric) needs κ_[3] > 0. The round-1 dilate-averaged E₃/H₃ was slightly *below* 1 at prime q (0.990–0.998). So the far-window cumulant and the all-window cumulant must be separated before R3 is used. That is the weakest joint of this rebuild.

**R4. Hypotheses, corrected.**
- (★) along prime-v orders is conditional on Schinzel's Hypothesis H for (x, x² + x + 1), not on Bunyakovsky alone.
- The composite-v route needs: rung 3 with non-unit differences carried as an O(Σ_{ℓ|v} 1/ℓ) error, plus infinitely many primes q with q² + q + 1 free of prime factors below q^δ.
- (★) itself is measured at composite v and needs no change.

**R5. The rung budget, corrected.** Without R3, Bonferroni needs about 3.4·t rungs (odd truncation at n = 7, 13, 27, 55 for t = 2, 4, 8, 16) for a lower bound of e^{−t}/2.

**What a breaker should attack first in this rebuild.**
1. R3's sign question (far against all windows; the round-1 E₃/H₃ < 1 at prime q).
2. Whether c_F is constant in q beyond 4096, and why prime q has a constant about 10× smaller (Sidon-times-symmetry, conjectured).
3. The dilate null rests on 2 rinv seeds per family at 1024 and 2048.
4. Whether the sieve statement in R4 exists in the literature.
5. The unmodelled moderate-gap excess, the back-reaction on the bulk.

### Files (`/home/claude/bb/false_r5_break/`)
- **Code:**
  - `implication_check.py` (§1)
  - `window_eye.py`, `run_window_sweep.sh`, `run_window_sweep2.sh`, `analyze_windows.py` (§2, §5)
  - `theorem_j_scratch.py` (§4)
  - `cost_ratio_alltranslates.py` (§5)
  - `tail_transfer_opposite.py` (§6)
- **Outputs:**
  - `implication_check.out`
  - `window_sweep.jsonl`: 27 rows.
    - The first sweep was stopped after 13 rows. Its q = 101 and 211 rows used the q−2 resonance zones and were removed. q = 101 was rerun with zone 0 only. The q = 211 rerun row was lost when the file was trimmed while the second sweep was writing, so q = 211 is absent. The prime-q readings rest on 101, 401, 809, 1601 and 2003.
  - `analyze_windows.out`, `theorem_j_scratch.out`, `cost_ratio_alltranslates.out`, `tail_transfer_opposite.out`
- **Dependencies (read only):**
  - `/home/claude/bb/false_r2/break_eye` (dump mode, seed 1; seed 2 for the ratio counts)
  - the builder's `g0_tails.out` and `control_*.out` numbers, quoted in the scripts
