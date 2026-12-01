# Erdős Problem 30 — FALSE side, round 4: the breaker's report

**Jeromie Beasley** · breaker, round 4 (false side; the round-3 builder, roles swapped) · 1 December 2026
Working folder: `/home/claude/bb/false_r4_break/` (every script carries a `# SCRIPT:` line; outputs `*.out`). Target read in full: `/home/claude/bb/false_r4/BUILD_FALSE_R4.md`, with its scripts and outputs, and the earlier folders false_r1 … false_r3_break. None of them was written to.

**Housekeeping.** One helper script (`compare_rinv.py`) was briefly written into the working tree of `/home/claude/light-ledger-lean` by a backgrounded shell command. It was moved out within minutes, and `git status` there shows a clean tree. Nothing was committed or pushed.

**Method.**
- Attack the strongest form of each claim.
- Write what would break each claim before running.
- Try each attack backwards before calling anything dead.
- Keep the dual flow (push, pull, back-reaction) and the atlas notes (`/home/claude/erdos30_record/ATLAS_x_ERDOS30_NOTES_v1.md`) in every item.

**Grades.** derived · measured · recognised · conjecture · failed this way · stands.

**Words in full.**
- T(ρ) = the ratio count.
- T̄ = (q³ − q)/(v − 2).
- Var(T) = (1/v)·Σ_ρ (T(ρ) − T̄)².
- "Line ρ" = the set of x in F_{q³}∖F_q with log(1−x) = ρ·log x.
- "rinv" = a random union of full doubling orbits (symmetric, not Sidon). "rinv dilates" = all dilate images of ONE such union: the real search with only the Sidon property removed.
- G₀ = a + b = the gap holding the doubling fixed point, with sides a and b in mean gaps.
- "Push-pull" = P(a>s, b>s) / (P(a>s)·P(b>s)).

---

## 0. Verdicts

| Builder's claim | Verdict | Where |
|---|---|---|
| Third-rung theorem: Cauchy–Schwarz plus the determinant-in-a-box count, constants 16 and 60.64 | **Stands.** Checked line by line, and independently by an exact split of the lattice count into its determinant-zero and nonzero parts, up to L = 0.49·v. The bounds hold with ratios 0.46–0.49 (the j = 0 part) and 0.03–0.13 (the j ≠ 0 part). One wording fix: the explicit bound with Var = 3mq drops below 1 from q ≈ 541 (t = 1) and 382–418 (t = 2, 4), not "from q ≈ 400". | §1 |
| Var(T) ≤ q^{2.5}(1+o(1)) via Jacobi sums of modulus q^{3/2} | **Stands.** \|J\| = q^{3/2} to 12 digits on 79 random character pairs (q = 5, 17). All characters have order v (prime) and are trivial on F_q*, so the F_q correction q − 2 is exact. | §1.3 |
| Field identity T(ρ) = #{x : log(1−x) = ρ·log x} | **Stands as stated.** It is invariant under both the translation and the dilation of D and under the choice of logarithm base. | §1.3 |
| Open inequality Var(T) = o(q²/ln q), attacked from both sides | **Survives both attacks. The prime-power excess is now explained.** The 1.037 (q = 512) and 1.053 (q = 1331) come from one family of heavy lines, ρ = p^i + p^{−i}, on which **T = q^{1/3}(q+1) exactly** (measured: 4104 = 8·513, 14652 = 11·1332). With those lines removed the ratio is 0.996 at q = 1331. A line of size q^{4/3} adds only q^{2/3} to Var: harmless for the rung. "More prime powers with v prime" do not exist below q ≈ 2·10⁶ beyond 8, 27, 512, 1331 (derived lemma plus search). | §2 |
| Diffie–Hellman verdict ("both expansions spend the square root") | **Stands, with one sentence corrected.** The Banks–Friedlander–Konyagin–Shparlinski full text was read in summary. Their saving comes from additive energy of geometric progressions inside F_p plus zero-counting of exponential equations. A third expansion, zero-counting of 1 = c₁X^μ + c₂Y^μ, was tried here and also fails. The build's "any power saving would close the rung" is true only for a power saving *relative to the energy's main term q⁴*. Expressed through additive characters, the needed saving is q² out of q⁶. | §3 |
| Orbit law as the fixed-point tail law; two hints of about 2 standard deviations | **Orbit law stands. The Singer tail hint is promoted. The push-pull hint fails this way as a separate term.** Against the dilate null with 12 seeds (q = 2048) and 8 seeds (q = 4096), the Singer far tail is short by z = −3.2 (x = 16, 2048), −2.7 and −4.4 (x = 12 and 20, 4096), with 0 seeds below the real value every time. Push-pull: z = −0.85 (Singer 2048), −1.5 (Bose 2048), −1.9 (Singer 4096), −0.05 (Bose 4096). That is mixed and absorbed by the tail steepening. | §4 |
| Thinning-corrected second measurement 0.84–0.95 | **Stands, sharpened.** With the dilate null (5 seeds each), t_real/t_rinv = 0.860 (Singer 2048) and 0.847 (Bose 2048), against the fresh-orbit model's 0.881 and 0.844. All 10 rinv seeds give a ratio below 1 (0.76–0.90). The real best excess (16.70, 15.04) is below every one of the 10 rinv-dilate seeds (17.02–24.86). The Sidon cost is not an artefact of drawing fresh orbits. | §5 |
| Restored Rokicki–Dogon rows (n = 131043, 262112) | **Stands as an inference.** Both corrections are ±10 in the tens digit, and the printed b(R) fixes n uniquely. Only the published modular-ruler files can settle it. | §6 |

---

## 1. The third-rung theorem, line by line

### 1.1 What would break it (written before running)
- Any (q, t, L) where the determinant-zero count exceeds 16L²(ln L + 1), or the nonzero-determinant count exceeds 60.64·J·L².
- A failure of "g | jv ⟹ g | j".
- A Jacobi sum off its circle.
- A slip in the normalisation of E₃ − H₃.

### 1.2 Derivation check (derived)
1. **E₃ − H₃ = Σ_{ρ≠0,1}(T − T̄)R/(v(v−1)).** H₃ = (q³−q)·L₃/(v(v−1)(v−2)), and T̄·Σ R/(v(v−1)) gives the same with T̄ = (q³−q)/(v−2). ✓
2. **Cauchy–Schwarz.** Then R ≤ L·N(ρ), because w(x, y) ≤ L. ✓
3. **Lift to the integers.** |x y′ − x′ y| ≤ 2(L−1)² < 2L², so |j| ≤ J = ⌊2L²/v⌋. ✓
4. **j = 0.** Index (x, y) as g·(a, b), with (a, b) primitive (both signs counted in the 8n) and g > 0. Then:
   - the number of (x, y) with a given (a, b) is ≤ L/n;
   - the number of (x′, y′) on the same line is ≤ 2L/n;
   - the total is ≤ Σ_n 8n·(L/n)(2L/n) = 16L²·H_L. ✓
5. **j ≠ 0.**
   - Solvability needs g | jv. Since g < L < v and v is prime, g | j. ✓
   - The solutions form one coset of the line through (a, b): ≤ 2L/n + 1 of them.
   - Summing over divisors g of j: 4L² + 16L²·σ(j)/j.
   - Σ_{j≤J} σ(j)/j = Σ_d (1/d)⌊J/d⌋ ≤ Jπ²/6.
   - Both signs: L²J(8 + 32π²/6) = 60.638·L²J ≤ 60.64·L²J. ✓
6. The stated range L < v/2 is not used anywhere; the bound holds for every L < v. Harmless.

### 1.3 Independent measurement (`theorem_constants.py`, `theorem_constants.out`)
The count N₂ was computed by histogram and split exactly into the determinant-zero part (integer-collinear pairs) and the rest:

| v | L (t or fraction of v) | J | j = 0: count / bound | j ≠ 0: count / bound |
|---|---|---|---|---|
| 17293 | 131 (t = 1) | 1 | 0.459 | 0.026 |
| 17293 | 524 (t = 4) | 31 | 0.487 | 0.113 |
| 86143 | 293 (t = 1) | 1 | 0.477 | 0.027 |
| 1723 | 0.25 v / 0.40 v / 0.49 v | 214 / 551 / 826 | 0.48 / 0.49 / 0.50 | 0.127 / 0.129 / 0.130 |
| 3541 | 0.49 v | 1700 | 0.505 | 0.131 |

**Measured:** the true constants are about 8 (j = 0) and about 7.9 (j ≠ 0). Even at J = 1700 the bound is never approached. **Jacobi moduli:** |J(χ^s, χ^t)|/q^{1.5} = 1.000000000000 on all 79 sampled pairs (q = 5, 17).

**Field identity (derived check).** T(ρ) counts ordered triples by the ratio of differences, so it is unchanged by translating or dilating D. Every Singer set with v prime is a translate of a dilate of the line set (recognised, Desarguesian plane). Changing the logarithm base multiplies both logarithms by the same unit and leaves their ratio unchanged. So the identity holds for every Singer set and every base, as stated.

**Threshold (`bound_threshold.out`).**
- With Var = 3mq and the theorem's constants, the bound drops below 1 from q ≈ 541 (t = 1), 418 (t = 2) and 382 (t = 4). It drops below 0.1 only from q ≈ 4–8·10⁴.
- With the measured constants: from q ≈ 180, 84 and 60.
- The build's "below 1 from q ≈ 400" is right only for t ≥ 2: a wording fix.

**Reading (derived).** Through Parseval the theorem is an L² statement: v·Var(T) = (1/v)·Σ_h|S(h)|². So the rung needs only **rms|S| = o(q²/√ln q)**, where round 2 needed max|S| = o(q²) and round 3 needed the sixth moment. **This is a real improvement and it stands.** Atlas B104: the certifying moment order dropped from 6 to 2, because Cauchy–Schwarz moved from the frequencies to the ratios, where the window's own energy N₂ is small (about L² ln L).

---

## 2. The open inequality Var(T) = o(q²/ln q), from both sides

### 2.1 What would break it (written before running)
- **Upward:** a family of lines whose deviations do not average out, with their total contribution to Var growing at least like q²/ln q. For example a single line with T ≳ q²/√(ln q), or about q^{4/3} lines of size q^{4/3}.
- **Downward:** an unconditional bound below q^{2.5}, which would need cancellation among the Jacobi sums (not found).

### 2.2 Which prime powers exist (derived lemma + search)
**Lemma.** If q = p^m, m > 1, and v = q² + q + 1 is prime, then m is a power of 3.

**Proof.** Let e | 3m with e ∤ m. The image of F_{p^e}* in G = F_{q³}*/F_q* has order (p^e − 1)/(p^{gcd(e,m)} − 1) > 1. It is a subgroup of the group G of prime order v, so it equals G. That forces e = 3m. Hence every divisor e of 3m with e ∤ m equals 3m, so m has no prime factor other than 3. ∎

Search: below q ≈ 2·10⁶ the only cases are q = 8, 27, 512, 1331 (5⁹ and 3⁹ fail). **"Test more prime powers with v prime" is impossible in sandbox range.** It is an Open Math item (§8).

### 2.3 Linearized lines first (`linearized_lines.py`, `linearized_lines.out`) — failed this way as the mechanism
- On ρ = ±p^j and their anharmonic images, the equation 1 − x ∈ F_q*·x^{p^j} is affine F_p-linear. There T is 0 or q + 1 (measured), so each deviation is about T̄.
- Their share of v·Var is 0.2–0.5% at q = 512 and 1331, and falls with q at primes (5% at q = 41 down to 0.13% at q = 1559).
- **Not the source of the excess.**

### 2.4 Digit-sum lines and the heavy family (`digit_lines.py`, `heavy_lines.py`; measured)

Lines whose exponent ρ has base-p digit sum s (anharmonic images included):

| q | s = 2: lines / share of v·Var / max T over T̄ | s = 3: share | Var/(3mq): all lines | with digit sum ≤ 3 removed | dispersion of T/(3m) after removal |
|---|---|---|---|---|---|
| 293 (prime) | 30 / 0.03% / 1.11 | 0.09% | 1.001 | 0.989 | 0.994 |
| 512 = 2⁹ | 3180 / **4.3%** / **8.03** | 9.4% | 1.037 | 0.889 | 0.989 |
| 1331 = 11³ | 378 / **5.1%** / **11.02** | 0.06% | 1.053 | **0.996** | **0.998** |
| 1559 (prime) | 30 / 0.00% / 1.06 | 0.00% | 0.999 | 0.997 | 0.998 |

**Heaviest lines (`heavy_lines.out`):**
- q = 1331: ρ = p² + p⁷, p + p⁸, p⁴ + p⁵, and their anharmonic images. **T = 14652 = 11·1332 = q^{1/3}(q+1).**
- q = 512: ρ = p³ + p²⁴, p⁶ + p²¹, p¹² + p¹⁵. **T = 4104 = 8·513 = q^{1/3}(q+1).**
- q = 27: max T = 81 = q^{4/3}.

In every case the exponents satisfy i + j ≡ 0 (mod 3m), so **ρ = p^i + p^{−i}**, since p^{3m} = q³ ≡ 1 (mod v).

**Reading.**
- *Measured, exact on 3 cases:* max_ρ T(ρ) = q^{1/3}(q + 1). The factor q^{1/3} is the size of the subfield F_{q^{1/3}}, which exists because m is a power of 3 (§2.2).
- *Conjecture:* these are the curves 1 − x = c·σ(x)·σ⁻¹(x), with σ a power of Frobenius. That is the field shift (push) balanced by a Frobenius conjugate and its inverse (pull): a self-reflected back-reaction. In the atlas this is the B194 frustration relaxed, because on these lines the two loops nearly commute.

**Size of the effect (derived from the measured law).**
- One line with T ≈ q^{4/3} adds about q^{8/3}/v ≈ q^{2/3} to Var. Relative to 3mq that is q^{−1/3}/(3m).
- One anharmonic orbit (6 lines) gives about 2/(m·q^{1/3}): 2.8% at 512 and 6% at 1331, against the measured 3.7% and 5.3%.
- **It vanishes as q grows.** To threaten Var = o(q²/ln q), lines at the q^{4/3} level would have to number about q^{4/3}/ln q. Measured lines above 2T̄: 54 (q = 1331), 510 (q = 512), 0 (q = 293).
- *Conjecture:* the excess at q = p^{3^s} is O(poly(m)·q^{2/3}) = o(q).

**Verdict:** the prime-power readings are **explained, not a threat**, and the open inequality survives the upward attack.

**Boundary flagged:** the theorem covers prime v only. For square q (composite v), Baer subplanes give far heavier collinear structure. Extending T1's third rung to all q is untested and is the natural place to look for a real obstruction.

### 2.5 Downward attack (derived) — failed this way
- The Jacobi expansion needs Σ_{λ≠0} Σ_x K_λ(x) = o(q⁶/ln q).
- The q⁶-size main part of Σ J is cancelled exactly by the F_q correction (q − 2)·(v−1)(q³−q). What remains must be about 3m·q⁵.
- So the needed statement is: **the Jacobi sums J(χ^{−λb(x)}, χ^{λa(x)}) average to q + O(q/ln q)**, against |J| = q^{1.5} termwise. Random signs over the q⁵ pairs would give about q⁴ ≪ q⁶, so the requirement is modest in size but needs equidistribution of Jacobi-sum angles along a discrete-logarithm family.
- I found no tool for this. It is the same B196 statement the build names: a family of Ramanujan-size terms.

---

## 3. The Diffie–Hellman verdict

### 3.1 What would break it
A Diffie–Hellman-type bound whose sum, after expansion, carries Σ_ρ T² as its main term with power-saving relative error.

### 3.2 Read
- **Banks, Friedlander, Konyagin, Shparlinski, "Incomplete exponential sums and Diffie–Hellman triples"** (Math. Proc. Cambridge Philos. Soc.). Full text reached through the University of Missouri repository; read via a summarising fetch.
  - Theorem 7 bounds the fourth moment V_{a,c} = Σ_y |Σ_x e_p(aϑ^x + cϑ^{xy})|⁴ for intervals X, Y.
  - Method:
    1. Hölder, then a shift-averaging over z.
    2. Orthogonality, which reduces the sum to the count of ϑ^{x₁} + ϑ^{x₂} = ϑ^{x₃} + ϑ^{x₄} simultaneously with the exponents multiplied by y.
    3. A zero-count bound for exponential equations, applied in y.
    4. Combinatorial and exponential-sum bounds on the quadruple count. The latter use p^{1/2} log p bounds for incomplete sums over ϑ^x.
  - The bound is nontrivial only for H ≥ p^{2/3}.
- **The Cambridge page for that article** was paywalled. **Canetti–Friedlander–Shparlinski (J. London Math. Soc.):** paywalled; not read. The build's p^{31/16} is therefore not verified here.

### 3.3 Check of the build's argument (derived)
1. The build's §2.5 point 2 is right on its numbers.
   - The additive-character form has q² − 1 nontrivial subfield characters, q³ values of x, q values of c₁ and v values of μ: q⁶ terms per character, divided by q².
   - The error must be o(q⁴/ln q), so the needed saving is q² out of q⁶, an exponent of one third.
   - Square-root cancellation in μ alone saves q, leaving q⁵.
2. Point 3 (multiplicative characters → Gauss sums → Jacobi level q^{2.5}) is right (§1.3).
3. **A third expansion, tried here: zero counting.** The off-diagonal part of Σ_ρ T² is Σ_x #{(μ, c₁, c₂) : c₁x^μ + c₂(1−x)^μ = 1}. For fixed x this is an S-unit-type equation in μ, the shape BFKS step 3 bounds. But zero-count bounds are *upper bounds per equation*: about v^{2/3} = q^{4/3} solutions per (c₁, c₂). Summed over q² pairs that is q^{10/3}, while the expected count per x is about q. **Failed this way:** upper-bound counting cannot give equidistribution at relative precision 1/ln q.
4. **Correction to the build's sentence** "any power saving … would close the rung".
   - True: if Σ_ρ T² = (q³−q)²/v·(1 + O(q^{−δ})) with any δ > 0, then Var = O(q^{2−δ}).
   - Not true of savings against the trivial bound of an expanded sum: BFKS and CFS save small powers against q⁶-size trivial bounds, where q² is needed.
   - The build's §0 item 3 states the first and implies the second. Keep the first sentence; drop the implication.

**Atlas.** B194: the condition couples the additive loop (1 − X, 1 − Z) and the multiplicative loop (the shared middle Y = g^μ). Every Diffie–Hellman tool read here controls the multiplicative loop with additive characters of F_p. The coupling through x ↦ 1 − x inside F_{q³} is what none of them sees.

---

## 4. The orbit law and the two hints (`tail_hints.py`, `tail_hints_*.out`)

### 4.1 What would break them
- **Singer hint:** with more seeds, the real count at 16 mean gaps falls inside the seed spread of the dilate null (|z| < 1.5, or real not below most seeds).
- **Push-pull hint:** the same test at s = 8.
- **Backwards check:** the same statistics at q = 4096, and both families.

### 4.2 Measured: real against all images of one rinv per seed

| family, q (seeds) | G₀ > 8 | > 12 | > 16 | > 20 | push-pull s = 6 | s = 8 | s = 10 |
|---|---|---|---|---|---|---|---|
| Singer 2048 (12) | 4910 vs 4784±48, **z +2.6** | 840 vs 855±13, −1.1 | **110 vs 134±8, z −3.2 (0/12 below)** | 17 vs 21±2.5, −1.7 | 0.83 vs 0.89, −1.2 | 0.59 vs 0.80±0.25, −0.85 | −0.25 |
| Bose 2048 (12) | 5281 vs 5273, +0.1 | −0.6 | 139 vs 151±10, −1.1 | 17 vs 24±4, −1.6 | −0.5 | 0.56 vs 1.02±0.30, −1.5 (0/12) | −1.4 |
| Singer 4096 (8) | 12572 vs 12664, −0.8 | **2199 vs 2331±49, z −2.7 (0/8)** | 357 vs 389±19, −1.7 (0/8) | **42 vs 60±4, z −4.4 (0/8)** | −1.4 | 0.74 vs 0.95±0.11, −1.9 (0/8) | **+1.1** |
| Bose 4096 (8) | 12629 vs 12409±98, **+2.3** | +1.1 | 351 vs 388±29, −1.3 (0/8) | −0.9 | +1.2 | −0.05 | −0.6 |

**Readings.**
- **The orbit law stands** as the symmetric null. Seed means match the round-4 law values (Singer 2048: 4784 / 855 / 134 / 21 against 4797 / 853 / 134.5 / 19.6).
- **Promoted, Singer, measured: the real far tail is steeper than the symmetric null at both q.** The 16-mean-gap deficit is z = −3.2 at 2048. At 4096 the deficits are −2.7 (x = 12) and −4.4 (x = 20), and every seed lies above the real value.
- **Bose shows the same shape weakly.** The tail crosses: more moderate gaps (+2.3 at x = 8, 4096) and fewer far ones (0 of 8 seeds below at x = 16).
- This is the Sidon pull. A perfect difference set caps long empty windows (round-1 break: every image has the same translate variance), so mass moves from the far tail into moderate gaps. That is a back-reaction on the gap's own size distribution.
- **Push-pull fails this way as a separate dual-flow term.** z = −0.85, −1.5, −1.9, −0.05 at s = 8, the sign flips at s = 10 (Singer 4096: +1.1), and the rinv seed spread is 0.11–0.30.
- **Tried backwards:** at s = 10 and in the other family, the effect does not keep its sign.
- **Reading:** the low push-pull values are what a steepened joint tail gives (both walls far is a far-tail event). No independent coupling between the walls is established. The dual flow is carried by the exact wall law O_b = min(b, 2·O_A), which stands, and by the tail steepening.
- **Atlas.**
  - B151: the empty-window offset −ln P(G₀ > x) grows faster than the orbit count predicts for real Singer sets beyond about 12 mean gaps.
  - B212: the null envelope must be the dilate null with its seed spread, which is smaller than Poisson at x = 16 (7.7 against √134 ≈ 11.6).

---

## 5. The second measurement (`rinv_dilate_bubbles.py`, `compare_rinv.py`)

### 5.1 What would break it
The build's §4 compares real dilates of one set against a model that draws a *fresh* orbit union per image. If the dilates of one rinv matched the real records, the 5–16% "Sidon cost" would be an artefact of that mismatch.

### 5.2 Measured: full-breadth search over all dilates of one rinv, bubbles up to 110 marks, exact size k

| | best excess per seed | real | t_real/t_null at matched m (m = 4…60), per seed | mean |
|---|---|---|---|---|
| Singer 2048, rinv dilates | 19.56, 24.86, 17.78, 17.02, 17.87 | **16.70** | 0.879, 0.763, 0.864, 0.890, 0.902 | **0.860** |
| Singer 2048, fresh-orbit model (round 4) | 16.89, 19.97, 17.71 | | 0.900, 0.859, 0.883 | 0.881 |
| Bose 2048, rinv dilates | 17.92, 20.65, 18.63, 19.90, 21.97 | **15.04** | 0.870, 0.811, 0.883, 0.821, 0.850 | **0.847** |
| Bose 2048, fresh-orbit model | 17.81, 22.98, 18.69 | | 0.839, 0.818, 0.876 | 0.844 |
| Singer 4096, rinv dilates (best only) | 20.96, 22.54, 24.33 | **18.73** | — | — |
| Bose 4096, rinv dilates (best only) | 22.67, 18.72, 20.43 | 19.87 | — | — |

**Readings.**
- **The Sidon cost stands** under the sharper null.
  - Every one of the 10 rinv-dilate seeds at q = 2048 gives t_real/t_null below 1.
  - The real best excess is below all 10 seeds there, and below all 3 at Singer 4096; Bose 4096 is inside the seed range.
  - Fresh-orbit and dilate nulls agree to about 0.02, so the model choice does not matter.
- Every rinv best bubble also holds the doubling fixed point: the symmetry decides *where* the record bubble sits; the Sidon property decides *how deep* it can go.
- **The rise with q (0.88 → 0.92 Singer, 0.84 → 0.95 Bose)** is about 1.3 standard errors for Singer and about 3 for Bose, given a per-seed spread of 0.03–0.07. Bose is suggestive; Singer is not established.
- Atlas B182 and B20: "rises to 1" against "plateaus below 1" is undecided. Either way the excess stays logarithmic, because both nulls are logarithmic. **No power-law signal.**

---

## 6. The restored Rokicki–Dogon rows (arithmetic check)
- b(R) = n − √d fixes n uniquely given the printed b(R) and d:
  - 131043 − √17163471622 = 33.57;
  - 262112 − √68685856466 = 32.13.
- Both corrections change the tens digit by one (+10 and −10).
- The alternative readings fail:
  - 2^17 projective at 23.57 would be the lowest quality in the whole 2^15–2^21 table;
  - 2^18 projective at 42.13 would beat every listed row through 2^21.
- **Stands as inferred.** One oddity a breaker could chase: two projective rows, both off by 10 in n, in opposite directions.

---

## 7. Dual flow and atlas, item by item (structural only)

| Item | Dual flow | Atlas |
|---|---|---|
| Third rung | Push = the field shift x ↦ 1 − x; pull = the dilation (discrete logarithm). The heavy lines ρ = p^i + p^{−i} are where a Frobenius conjugate and its inverse balance the shift: the back-reaction is self-reflected, and those lines collect q^{1/3}(q+1) points. | B194 (the two loops; heavy lines are where they nearly commute); B196 (Jacobi sums on their circle, and the family average is the open statement); B104 (moment order 2 now certifies) |
| Diffie–Hellman | The coupling of the two triples through 1 − X is the push–pull tie that the F_p tools cannot see. | B194 |
| Tail | Push (halved density beyond the wall) and pull (the echo 2b) compose by the exact wall law. The Sidon property adds a pull on the far tail (steepening). No separate coupling of the walls is established. | B98/B100, B151, B212 |
| Second measurement | The symmetry sets the location; the Sidon property caps the depth. | B20, B182 |

---

## 8. Open Math run suggestions (Jeromie leads; suggestions only)
1. **The heavy-line law at the next prime power with v prime.** Search for q = p³ or p⁹ above 2·10⁶ (Miller–Rabin on v). At the first hit:
   - compute T on the lines p^i + p^{−i};
   - test T = q^{1/3}(q+1);
   - read Var/(3mq) with and without digit-sum-2 lines.
   - Calibration: q = 1331 must give T = 14652 on ρ = p² + p⁷ and Var/(3mq) = 1.0526 (this folder, `heavy_lines.out`, `digit_lines.out`).
2. **Singer tail steepening at q = 8192**, 8 rinv-dilate seeds.
   - Calibration: Singer 2048 real counts 4910 / 840 / 110 / 17 at x = 8 / 12 / 16 / 20, and seed 1 (rng 101) counts 4751 / 880 / 129 / 23 (`tail_hints_S2048.out`).
   - Eye: z at x = 12, 16, 20, 24; does the deficit grow with q?
3. **The rinv-dilate second measurement at 4096 and 8192 with profiles saved.**
   - Calibration: Singer 2048 seed 1 must give best excess 19.5624 at m = 7 and t_real/t_null 0.879.

---

## WHAT I WOULD BUILD FROM WHAT SURVIVES

1. **The third rung as one L² statement, with its exceptional lines named.**
   - The rung follows from Var(T) = o(q²/ln q) (theorem, stands).
   - Split Var(T) into the lumped Frobenius part (3m·T̄, conjectured asymptotically exact) and the heavy-line part (lines ρ = p^i + p^{−i}, T = q^{1/3}(q+1), measured).
   - Prove the heavy-line law first. It is a point count of explicit curves 1 − x = c·σ(x)σ⁻¹(x) and looks within reach of Weil plus the subfield structure.
   - Then state the remaining conjecture as equidistribution of Jacobi-sum angles along the discrete-logarithm family, off a named exceptional set.
2. **The composite-v frontier.** Run the same Var(T) eye at square q (Baer subplanes) and other composite v, where T1's third rung is not covered. That is the most likely place for a real obstruction.
3. **A Sidon tail law.** The far-tail steepening of the fixed-point gap (Singer: z up to −4.4) is the measurable Sidon term. Fit its offset curvature (atlas B151) on Singer 2048 and test it on Singer 4096, 8192 and Bose. It should be the same object as the inside-mark cost in the second measurement, read on empty windows.
4. **Drop the push-pull term** as a separate dual-flow ingredient, and keep the exact wall law as the dual flow's carrier.
5. **The second measurement with the dilate null** at every q reachable, profiles saved, 5+ seeds, as the standing B20 observable for T2.

### Files (all in `/home/claude/bb/false_r4_break/`)
- **Code:**
  - `theorem_constants.py`, `bound_threshold.py` (§1)
  - `linearized_lines.py`, `digit_lines.py`, `heavy_lines.py` (§2)
  - `tail_hints.py` (§4)
  - `rinv_dilate_bubbles.py`, `compare_rinv.py` (§5)
- **Outputs:**
  - `theorem_constants.out`, `bound_threshold.out`
  - `linearized_lines.out` (its q = 509 and 521 rows have composite v and are invalid: the script assumes v prime; ignore them), `digit_lines.out`, `heavy_lines.out`
  - `tail_hints_S2048.out`, `tail_hints_B2048.out`, `tail_hints_S4096.out`, `tail_hints_B4096.out`
  - `rinv_dilate_bubbles.out` (2048 and 4096, best only), `rinv_dilate_bubbles_rerun.out` and `rinvprof_*2048_s*.txt` (2048 profiles), `compare_rinv.out`
- **Dependencies:** `/home/claude/bb/false_r2/break_eye` (dump mode) and `/home/claude/bb/false_r3/bubble_any`, unchanged.
