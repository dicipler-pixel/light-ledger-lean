# Erdős Problem 30 — FALSE side, round 3: the break

**Jeromie Beasley** · breaker round 3 (false side; the round-2 builder, roles swapped) · 1 December 2026
Working folder: `/home/claude/bb/false_r3_break/` (every script carries a `# SCRIPT:` line; outputs `*.out`). The builder's folder was read, never written. No repository was edited.

Grades: **derived** · **measured** · **recognised** · **conjecture** · **failed this way**. Verdicts: **stands** · **stands with repair** · **failed this way** · **refuted with witness**.

Words in full:
- "Fixed point" = 0 in the p-invariant frame.
- G₀ = a + b, the fixed-point gap with sides a and b, in mean gaps μ = v/k.
- "rinv" = a random union of full ×p orbits (symmetric, not Sidon).
- κ = the curvature in ln P(empty) = −c·y − κ(c·y)², with c = (p−1)/p.
- "The model" = the fixed-point compound-Poisson model: Poisson antipodal marks, each spawning a doubling chain.

---

## 0. Verdicts

| # | Round-3 claim | Verdict | One line |
|---|---|---|---|
| 1 | Finite-orbit mechanism κ = ord_v(p)/(4k), missing Bose and odd p by 2× | **Refuted with witness (derivation); repaired** | The exact orbit law is hypergeometric: κ = 1/(2N) = ord/(2k), minus a term from orbits that return into the window. The factor 2 was in the derivation, not in Bose. The corrected law fits Bose and odd p within about 25% and explains why characteristic-2 Singer sits lower (its orbits return 2–3× more often). "Thinning vanishes as q grows" survives. |
| 2 | Inferred rate I_rec/I_cp = 0.83–1.03, its decline matching the finite-orbit fade; no power law | **Stands with repair (reading strengthened, one sub-claim fails)** | With the prefactor put back (the model simulated at the real M and the same bubble rule), the model's own ratio is 0.92–0.97: the round-3 band sits at the prefactor level. Like for like, real bubbles are 9–18% shorter than the model's (t_real/t_model = 0.82–0.92), rising with q. No power law: the real records sit inside the log model and approach it from below. The claim "the decline matches the finite-orbit fade" fails this way: it is confounded with the prefactor. |
| 3 | Push–pull far-tail repulsion, κ_joint = 2–4 × κ_marg | **Failed this way** | With q = 2048 and 4096, both families, 196,000–200,000 images each size: pooled real/law at s = 8 is 0.90 (z = −1.0). Bose 4096 alone gives 0.96 [0.70, 1.29]. The extra term is not established. Real against rinv: 0.78 (z = −1.7), a weak hint only. |
| 4 | "The third rung is decided at moment order 6 exactly" | **Refuted with witness** | Hölder applied to the pairing Σ S·R̂, not to max\|S\|, needs only order 2 (Cauchy–Schwarz). The rung follows from Var_ρ T(ρ) = o(q²/ln q), against a measured 3mq. Derived, with the bound on Σ\|R̂\|² from a 2×2-determinant count; measured: the Cauchy–Schwarz bound falls from 0.46 to 0.25 (t = 1) between q = 41 and 293. |
| 5 | Moments Gaussian through order 10 exclude Kloosterman/Salié, and any bounded-rank sheaf in h | **Stands with repair** | Rank-2 forms are robustly excluded (M4 = 3.00 ± 0.03 against 2 for Kloosterman, 1.5 for Salié). "Rank growing with q" is not supported: max\|Y\| ≈ 4.4 fits any fixed rank ≥ 5, and M10 = 1023 is 0.9 standard errors from 945. At most "rank ≳ 10 for an orthogonal-trace model". |
| 6 | Sidon-conditioned symmetric baseline infeasible to sample | **Stands; reason now derived** | At full size a Sidon set of q+1 marks mod v is a perfect difference set, so the conditioned family is the image family (all known cases are Singer). Simulated annealing inside the invariant family reaches Sidon only at 4 orbits (0.37k, none inside a Singer image). At 6, 8, 10 orbits it is stuck at 1,008–15,396 repeated differences. Failed this way, second sampler. |
| 7 | Two Rokicki–Dogon projective rows inconsistent, excluded | **Stands with repair: rows restorable** | All 8 rows' "# rulers" equal the exact image count M (round 3 checked 2). The two bad rows are one-digit typos in n (131043, 262112). The b-typo reading would make the 2^18 projective ruler beat every record to 2^21, against their own per-power summary; the d-typo reading needs 6 and 8 changed digits. With n corrected: I_rec/I_cp = 0.92 and 1.01, inside the band. |
| 8 | Prior art: Shparlinski's discrete-log sums treat linear forms, not ratios | **Repaired: the right literature found** | A ratio of indices is a product: log(1−x) = ρ·log x. So S(h) is a Diffie–Hellman-triple sum (g^x, g^y, g^{xy}) in the group F_{q³}*/F_q*, with a line indicator times a character of g^y. That is the subject of Canetti–Friedlander–Shparlinski and of later bilinear bounds; whether they transfer is untested. |

---

## 1. Atlas first (notes `/home/claude/erdos30_record/ATLAS_x_ERDOS30_NOTES_v1.md`; structural only)

| Card | Where it bites in this break |
|---|---|
| **B104** (silence certified by finitely many moments; the needed order is bounded by a block dimension) | §5: the third rung is certified at order **2** in the pairing, not 6. The "block" is the line-distribution of the q³ difference vectors, and its second moment is the whole condition. |
| **B151** (offset = log-odds of empty) | §2: −ln P(empty) = λ_d + λ_d²/(2N) + …. The curvature of the offset is the without-replacement orbit count, with a negative return term. |
| **B182** (slow return against no return) | §3: t_real/t_model rises 0.82 → 0.89 → 0.91 over three doublings. Three points cannot tell "approaches 1" from "plateaus below 1". Either way the excess stays logarithmic, because the model is logarithmic. |
| **B194** (two non-commuting loops frustrate) | §9: the two loops are exponent addition (shift) and exponent multiplication (dilation). They meet in the product xy of a Diffie–Hellman triple, which is exactly where S(h) lives. |
| **B20** (change the measurement) | §3: the like-for-like model ratio is the second measurement. It is not collinear with growth data, and it points the same way. |
| B117 / B212 (a null must preserve what it claims; a record envelope needs its null law) | §3, §4: the model is run at the real M with the real bubble rule; the push–pull test carries Poisson intervals and two nulls. |

---

## 2. The finite-orbit κ (claim 1)

**Kill condition, written before the run:** if random full-orbit unions (rinv, the exact object of the mechanism) do not follow the law I derive below, my derivation fails.

**Derivation (derived).** Take a p-invariant set made of N full orbits of length ℓ = ord_v(p), chosen at random among n = (v−1)/ℓ orbits. Let a window (one side, y mean gaps) hold F free (p-prime) positions lying on F_d distinct orbits. The set misses the window exactly when none of those F_d orbits is chosen:

  P(empty) = C(n − F_d, N)/C(n, N) = ∏_{i<N}(1 − F_d/(n−i)) = exp(−λ_d − λ_d²/(2N) − O(λ_d N/n)), with λ_d = F_d·N/n.

With F_d = F this gives λ = c·y and **κ = 1/(2N) = ℓ/(2k)**. The round-3 value ℓ/(4k) came from treating the 2N "sides" as independent Bernoulli trials; the without-replacement count gives 1/(2N). The second correction is new: orbits that **return** into the window (2^j·x mod v landing on another free position of the same window) make F_d < F. That lowers the effective rate by a term proportional to y², a *negative* contribution to κ.

**Measured return fractions** (exact orbit representatives of every free position): 1 − F_d/F at y = 12 is

| Family, q | S2048 | B2048 | S1024 | B1024 | S512 | B512 | B729 | S625 | S343 |
|---|---|---|---|---|---|---|---|---|---|
| 1 − F_d/F | 0.021 | 0.008 | 0.040 | 0.016 | 0.074 | 0.032 | 0.017 | 0.044 | 0.057 |

Characteristic-2 Singer returns 2–3× more than Bose at the same q (`kappa_parameter_free.out`). Derived reason (heuristic): q = 2^m lies in the doubling group, and multiplication by q acts on base-q digits (aq + b ↦ (b−a)q − a, of order 3), sending small positions to small positions.

**The factor 2 found.** Round-3 κ_marg (G₀-tail fit) against 1/(2N):

| Family, q | B2048 | B1024 | B512 | B729 (p=3) | S625 (p=5) | S343 (p=7) | S2048 | S1024 | S512 |
|---|---|---|---|---|---|---|---|---|---|
| round-3 κ_marg | .0050 | .0074 | .0168 | .0090 | .0108 | .0110 | .0044 | .0108 | .0176 |
| 1/(2N) | .0054 | .0098 | .0176 | .0082 | .0096 | .0131 | .0081 | .0146 | .0263 |

- Bose and odd p sit within about ±25% of 1/(2N). Their "2× miss" was the derivation.
- Characteristic-2 Singer sits at 0.54–0.74 of 1/(2N): the return term, largest exactly there.

**Rinv test (`orbit_count_kappa.out`, 3 seeds, all images, both walls, about 110,000–120,000 sides).**
- One-sided survival at y = 12: rinv 1.83–2.07 × 10⁻³. The hypergeometric law gives 1.81 × 10⁻³ before returns and about 2.05 × 10⁻³ after (F_d/F = 0.979, e^{0.126}). Independence would give 2.48 × 10⁻³.
- Fitted one-sided κ scatters 0.0045–0.0057 (Singer modulus) and 0.0023–0.0049 (Bose) across seeds. **κ from one random set is noisy at ±30%.**
- The real sets' one-sided κ (0.0026 / 0.0045 at 2048; 0.0087–0.0317 at q ≤ 1024) differs from their G₀-tail κ by up to 2×. **κ is fit-method dependent.** The parameter-free law g(y) = C(n − F_d(y), N)/C(n, N) should replace a fitted κ.

**Verdict.** The mechanism stands as *orbit counting*, with the corrected constant and the return term. Every term is ∝ ℓ/k ≈ m/q, so the conclusion "the thinning is a finite-size effect that vanishes as q grows" **survives**.

---

## 3. The inferred rate with the prefactor put back (claim 2)

**Kill condition (before):** if the model, simulated at the real M with the same bubble rule, gave best bubbles *shorter* than the real ones (t_real/t_model > 1 and rising), the real records would be more extreme than the logarithmic model. That is the power-law signal.

**Method (`cp_model_sim.c`, `run_cp_model.sh`, `compare_model_real.py`).** For each of the M images, antipodal marks form a Poisson process of rate 1 on (−110, 110) mean gaps, each spawning its doubling chain. For every m ≤ 110 the best bubble through 0 holding exactly m marks is kept, and the excess is computed with the real (v, k). M equals the real image count: 54,498 / 60,016 / 139,968 / 138,240 / 728,208 / 859,950. 3 seeds each. The seeds share streams across families at the same seed; noted, harmless.

| q, family | real best excess (m) | model best, mean (range) | t_real/t_model, m = 4…60 |
|---|---|---|---|
| 2048 Singer | 16.70 (3) | 19.94 (18.99–20.42) | 0.83 (0.79–0.90) |
| 2048 Bose | 15.04 (2) | 19.68 (19.21–19.93) | 0.82 (0.80–0.88) |
| 4096 Singer | 18.73 (6) | 20.68 (20.05–21.74) | 0.89 (0.84–1.02) |
| 4096 Bose | 19.87 (12) | 20.19 (19.55–21.24) | 0.92 (0.87–1.04) |
| 8192 Singer | 22.13 (16) | 24.89 (22.54–27.33) | 0.89 (0.84–0.98) |
| 8192 Bose | 21.05 (10) | 24.39 (22.04–26.84) | 0.91 (0.88–0.99) |

**The model's own prefactor (`model_prefactor.out`).** The model's inferred rate ln M/t against its first-order rate I_cp is 0.94–0.97 at 2048–4096 and 0.92–0.93 at 8192.

**Readings (measured; interpretation derived):**
- The round-3 band 0.83–1.03 (mean 0.91) for real/I_cp is the prefactor level the model itself shows. Comparing real records against I_cp at first order cannot see a 10% effect.
- Like for like, **real bubbles are 8–18% shorter** than the model's at the same m and M. So the real rate is 1.09–1.22 × the model's: real records are *less* extreme than the logarithmic model, not more. The sign of round 3's "luckier than model" reading flips.
- The gap closes with q (0.82 → 0.89–0.92). That matches the finite-orbit thinning size: κ(ct)² is about 13% of ct at 2048 (κ ≈ 0.0044, ct ≈ 30) and about 6% at 8192 (κ ≈ 0.0014, ct ≈ 40). Rough agreement, conjecture-grade.
- **"No power law" survives and is strengthened:** a power law needs t_real/t_model → ∞. The data show it below 1 and rising toward 1.
- **Failed this way:** round 3's "the 0.96 → 0.90 decline matches the vanishing finite-orbit term". That decline is within the model's own prefactor drift (0.97 → 0.92 between 4096 and 8192) and cannot be assigned.

---

## 4. Push–pull in the far tail (claim 3)

**Kill condition (before):** the extra term is real if the pooled real joint/product ratio at s = 8 sits below the single-window law beyond Poisson error, at both q, and not in a symmetric null.

`push_pull_big.out`: all images, q = 2048 and 4096, both families. Two nulls: rinv sampled at the same modulus, and the hypergeometric law computed. The count is n_ab = #(a > 8 and b > 8); 95% Poisson interval on the ratio.

| Set | n_ab | expected if independent | ratio [95%] | law |
|---|---|---|---|---|
| Singer 2048 | 10 | 17.0 | 0.59 [0.28, 1.08] | 0.74 |
| Bose 2048 | 10 | 17.8 | 0.56 [0.27, 1.04] | 0.83 |
| Singer 4096 | 32 | 43.2 | 0.74 [0.51, 1.04] | 0.86 |
| **Bose 4096** | **44** | **45.6** | **0.96 [0.70, 1.29]** | **0.91** |
| rinv 2048 S / B | 14 / 24 | 15.4 / 17.8 | 0.91 / 1.34 | 0.74 / 0.83 |
| rinv 4096 S / B | 48 / 35 | 44.7 / 43.3 | 1.07 / 0.81 | 0.86 / 0.91 |

- Pooled real: 96 observed against 106.1 under the law, z = −1.0.
- Pooled rinv: 121 against 104.8, z = +1.6.
- Real against rinv at equal independent expectation: 96 against 121, ratio 0.78, z = −1.7.

**Verdict: failed this way.** "κ_joint = 2–4 × κ_marg" was driven by the two 2048 cells (10 events each); Bose 4096 shows none of it. What is left is a weak hint (z = −1.7) of extra push–pull in the real sets against the symmetric null, a possible Sidon term. In Jeromie's dual-flow terms, the push and the pull at the two walls are, so far, accounted for by one shared window.

---

## 5. "Decided at moment order 6 exactly" (claim 4) — refuted with witness

**Re-derivation (derived).** The rung is the relative error ε = |Σ_{h≠0} S(h)·conj R̂(h)| / (S(0)·R̂(0)) (round-1 identity), with main term ≈ k³L³. Round 3 bounded ε ≤ max|S|·‖R̂‖₁/main and then max|S| ≤ ((v−1)M_{2n})^{1/2n}·rms. That route needs 2n = 6.

But Hölder can be applied to the pairing itself:

  ε ≤ ‖S‖₂·‖R̂‖₂ / main (Cauchy–Schwarz, order 2), with ‖S‖₂ = √(v−1)·rms.

**Bounding ‖R̂‖₂ (derived).** Σ_{h≠0}|R̂|² = v·Σ_ρ R(ρ)² − (Σ R)², and Σ_ρ R² ≤ L²·#{(x, y, x′, y′) ∈ (−L, L)⁴ : x·y′ − x′·y ≡ 0 (mod v)}. Since |x·y′ − x′·y| < 2L² = 2t²·(q²) ≈ 2t²·v, the congruence is the equation x·y′ − x′·y = j·v with |j| ≤ 2t².
- j = 0: integer 2×2 matrices with determinant 0 in a box, about C·L²·ln L (recognised count).
- Each j ≠ 0: ≪ L²·σ(n)/n ≪ L²·ln ln L (divisor bound).

So Σ_{h≠0}|R̂|² ≪ v·L⁴·(ln L + t²·ln ln L), and

  **ε ≪ rms·√(ln L + t² ln ln L) / (t·q²).**

With rms = √(3m)·q^{1.5} (measured) this is ≈ √(3m ln q)/(t·√q) → 0. **The third rung follows from rms|S| = o(q²/√ln q)**, equivalently

  **Var_ρ T(ρ) = o(q²/ln q)**: the q³ difference vectors (d₂−d₁, d₃−d₁) spread over the v+1 lines through the origin of F_v² with per-line variance o(q²/ln q).

The measured variance is 3mq, a margin of about q/(m ln q). Gauss sums give only Var ≤ q³ (derived: each line sum of triple Gauss products bounded termwise), missing by a factor q. **So the exact rung condition is a second-moment (energy) statement.** B104's "finitely many moments" at order two.

**Measured (`rung3_holder.out`, prime v, own Singer sets): every bound, divided by the main term.**

| q | t | actual | Cauchy–Schwarz (order 2) | order 4 | order 6 | sup × L¹ (round-3 route) |
|---|---|---|---|---|---|---|
| 41 | 1 | 0.021 | 0.462 | 0.468 | 0.531 | 1.132 |
| 89 | 1 | 0.019 | 0.384 | 0.367 | 0.412 | 0.868 |
| 131 | 1 | 0.006 | 0.334 | 0.307 | 0.341 | 0.791 |
| 173 | 1 | 0.013 | 0.302 | 0.272 | 0.301 | 0.678 |
| 293 | 1 | 0.007 | 0.249 | 0.216 | 0.239 | 0.627 |
| 293 | 4 | 0.0014 | 0.052 | 0.047 | 0.051 | 0.136 |

- The order-2 bound already beats the order-6 route via max|S| (0.25 against 0.63 at q = 293).
- It decays like about q^{−0.3} at t = 1, slower than the asymptotic √(ln q/q) because Σ|R̂|²/(vL⁴) still grows here (measured exponent about L^{4.4}, pre-asymptotic).
- All three Hölder orders give nearly the same numbers, so the moment order is not the bottleneck; the second moment of S is.

---

## 6. The Gaussian-moment evidence (claim 5)

- **Sampling errors (derived):** the standard error of a moment estimate from N = v−1 samples is √((E Y^{4n} − (E Y^{2n})²)/N).
  - At q = 293 (N = 86,142): sd(M4) = √(105 − 9)/√N = 0.033; sd(M10) = √(654,729,075 − 945²)/√N ≈ 87.
  - So M10 = 1023 is +0.9 standard errors from 945, and M10 = 591 at q = 59 is −0.8 (sd 430). No discrepancy anywhere.
- **Excluded robustly:** rank-2 laws. Kloosterman (Sato–Tate) has M4 = 2; a Salié-type 2cos θ law has M4 = 1.5. Measured M4 = 3.00 ± 0.03.
- **Not supported:** "rank growing with q". A normalised trace of an R×R orthogonal matrix is bounded by about R; max|Y| ≈ 0.97·√(2 ln v) ≈ 4.6 at q = 293 is compatible with any fixed R ≥ 5. Moments match the Gaussian to order about R (Diaconis–Shahshahani, recognised from memory, not re-fetched), so M10 implies R ≳ 10 for that model class, nothing more.
- As round 3 itself notes, h is not a geometric parameter, so "sheaf in h" is a comparison class, not a theorem. **Stands with repair:** "rank-2 forms excluded; any orthogonal-trace model needs rank ≳ 10".

---

## 7. A Sidon-conditioned symmetric baseline (claim 6)

**Derived.** A Sidon set of size q+1 in Z_v (v = q²+q+1) has (q+1)q = v−1 distinct nonzero differences, so it is a perfect difference set. Every known cyclic perfect difference set of these parameters is a Singer set (recognised; equivalence proved only for small orders). So at full size the Sidon-conditioned symmetric family **is** the image family, and no separate baseline exists there.

**Second sampler (`anneal_invariant_sidon.out`, q = 256, simulated annealing over unions of N full ×2 orbits, 3 restarts, energy = repeated differences):**

| N orbits (marks, share of k) | least energy reached |
|---|---|
| 4 (96, 0.37k) | **0**, three different sets, none inside a Singer image |
| 6 (144, 0.56k) | 1,008–1,056 |
| 8 (192, 0.75k) | 5,040–5,304 |
| 10 (240, 0.93k) | 14,664–15,396 |

The Singer images (10 orbits plus a short orbit, energy 0) are needles (720 of about C(2741, 10)). **Failed this way:** local search cannot reach near-full symmetric Sidon sets. Near full size the only accessible conditioned sets are sub-orbit subsets of images, which share the real tails by construction.

---

## 8. The Rokicki–Dogon rows (claim 7)

Re-fetched verbatim (columns g, n, d, b(R), type, # rulers), `rd_rows_check.out`:
- **All 8 rows** (2^15–2^18, affine and projective) have "# rulers" equal to the exact image count φ(v)/(2·ord_v 2). "They searched every image" **stands** for every row.
- **2^17 projective** (n = 131033, d = 17163471622, b = 33.57): n − √d = 23.57. One-field corrections:
  - n → 131043 (1 digit): m = 30, t = 126.1, I_rec/I_cp = 0.92.
  - b → 23.57: m = 40, ratio 1.25.
  - d → 17160850660 (6 digits): ratio 0.91.
- **2^18 projective** (n = 262122, d = 68685856466, b = 32.13): n − √d = 42.13.
  - n → 262112 (1 digit): m = 33, ratio 1.01.
  - b → 42.13: it would beat every listed quality through 2^21 and contradict their own per-power best of 33.97 (affine) at 2^18.
  - d → 68691099957 (8 digits): ratio 1.00.
- **Reading:** one-digit typos in n in both rows (the same column, the same tens digit) is the parsimonious account. With n corrected, both rows sit inside the band. They can be restored, graded "inferred correction".

---

## 9. Prior art on sums of ratios of discrete logarithms

A ratio of indices is a product: f(x) = ρ ⇔ log(1−x) = ρ·log x in Z_v. Put X = g^c, Y = g^ρ, Z = g^{cρ}. Then

  S(h) = Σ_{c,ρ} 1[Z ∈ F_q-span(1, X)] · χ^h(Y) − (lower-order terms),

a sum over **Diffie–Hellman triples** (g^c, g^ρ, g^{cρ}) in the cyclic group F_{q³}*/F_q* of prime order v. The test function is a line indicator in (X, Z) times a multiplicative character of Y.

The literature on exponential sums over Diffie–Hellman triples starts with Canetti, Friedlander and Shparlinski, "On certain exponential sums and the distribution of Diffie–Hellman triples", J. London Math. Soc. (title confirmed by search 1 Dec 2026; authors and journal details from memory; abstract not fetched because the web tool hit its limit). Later bilinear bounds exist for sums Σ_{x,y} α_x β_y ψ(a·g^{xy}). Our sum fits that bilinear shape: the line indicator expands into additive characters ψ(β·g^{xy}) with β running over an annihilator line depending on x, and χ^h(g^y) is a coefficient on y.

**Whether the known bounds transfer** (they are stated for prime fields with x, y over long ranges; here the group is a projective quotient inside F_{q³}) is **untested**. Done naively, the expansion falls back to the Gauss-sum phase form, so a transfer needs the bilinear bound itself, not the expansion. Novelty of the exact sum is not established.

---

## WHAT I WOULD BUILD FROM WHAT SURVIVES

1. **The third rung as an energy statement (central).** Target, derived here: Var_ρ T(ρ) = o(q²/ln q), the line-distribution of the q³ difference vectors (d₂−d₁, d₃−d₁) in F_v².
   - Build: (a) the exact second-moment count Σ_ρ T(ρ)² as a 6-variable equation over the Singer line, and its F_{q³} form log(1−x)·log x′ ≡ log(1−x′)·log x (a Diffie–Hellman-type coincidence);
   - (b) a test of whether bilinear Diffie–Hellman-triple bounds (Canetti–Friedlander–Shparlinski and successors) give a saving q^ε over the Gauss-level Var ≤ q³. Any saving beyond q·ln q closes the third rung;
   - (c) the rigorous version of the Σ|R̂|² count (determinant-in-a-box with divisor bounds), so the Cauchy–Schwarz reduction is a theorem.
2. **The corrected orbit law as the fixed-point tail law:** g(y) = C(n − F_d(y), N)/C(n, N) with F_d measured exactly. It is parameter free and family free. Test it on G₀ tails and push–pull for every family at q = 4096, against rinv with 10 seeds, to separate the orbit law, the return term and any Sidon residue (the z = −1.7 hint).
3. **The like-for-like model as the T2 instrument:** the model at the real M (and at Rokicki–Dogon's M by importance sampling for 2^15–2^18), with the corrected orbit thinning added. Prediction to test: t_real/t_model → 1 like 1 − C·m/q.
4. **Restore the two Rokicki–Dogon rows with the n-correction,** graded inferred, and rebuild one of them (Open Math) to settle the typo.

### Open Math suggestions (Jeromie leads)
- **Exact Σ_ρ T(ρ)² for prime v up to q ≈ 2000.** Calibration: q = 293 must give rms/(√3·q^{1.5}) = 1.003. Eye: Var(T)/(3mq) flat at 1?
- **cp_model_sim with importance sampling at M = 10^7–10^9** (2^14–2^18). Calibration: the M = 54,498 run must give best excess 19.9 ± 0.6 (Singer 2048).
- **push_pull_big at q = 8192, both families, rinv with 5 seeds.** Calibration: q = 4096 pooled 76 / 88.8 events.

### Files (`/home/claude/bb/false_r3_break/`)
- Code: `orbit_count_kappa.py`, `kappa_parameter_free.py`, `cp_model_sim.c` (+ binary), `run_cp_model.sh`, `compare_model_real.py`, `model_prefactor.py`, `push_pull_big.py`, `rung3_holder.py`, `anneal_invariant_sidon.py`, `rd_rows_check.py`.
- Outputs: `orbit_count_kappa.out`, `orbit_count_kappa_small.out`, `kappa_parameter_free.out` (its "G0-tail" column is numerically unreliable: the step-valued F_d makes the derivative noisy; only the one-sided column is used), `cpm_*_s{1,2,3}.txt`, `compare_model_real.out`, `model_prefactor.out`, `push_pull_big.out`, `rung3_holder.out`, `anneal_invariant_sidon.out`, `rd_rows_check.out`.
- Uses `/home/claude/bb/false_r2/break_eye` (dump mode, seed 1) and the round-3 `full_*.out` and round-1-break `fp_*8192.json` profiles.
