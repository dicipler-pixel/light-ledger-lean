# Erdős Problem 30 — FALSE side, round 4: the build

**Jeromie Beasley** · builder round 4 (false side; the round-3 breaker, roles swapped) · 1 December 2026
Working folder: `/home/claude/bb/false_r4/` (every script carries a `# SCRIPT:` line; outputs `*.out`, `*.jsonl`, `*.txt`). Every earlier folder was read and none was written. No repository was edited.

Grades: **derived** (proved here, step by step) · **measured** (computed, finite range) · **recognised** (known result, source named) · **conjecture** · **failed this way**.

Words in full:
- "Fixed point" = 0 in the frame where the set is invariant under doubling (p·D′ = D′).
- μ = v/k, the mean gap.
- G₀ = a + b, the gap holding the fixed point, with sides a and b in mean gaps.
- T(ρ) = the ratio count: ordered triples of distinct marks d₁, d₂, d₃ with d₃ − d₁ = ρ(d₂ − d₁).
- T̄′ = (q³ − q)/(v − 2), the mean of T(ρ) over ρ ≠ 0, 1.
- Var(T) = (1/v)·Σ_ρ (T(ρ) − (q³−q)/v)².
- "rinv" = a random union of full doubling orbits (symmetric, not Sidon).
- "The orbit law" = the hypergeometric law of round-3 break §2.
- "The compound-Poisson model" = the round-2 fixed-point model, without orbit thinning.
- "The orbit model" = the same model with the orbit thinning built in (§4).

---

## 0. Results, in order of weight

1. **The third rung of T1 is now one written theorem plus one open inequality (derived; every step checked numerically).**
   - Theorem (§2.2, constants explicit): for prime v and a window of L = t·v/k positions,
     |E₃/H₃ − 1| ≤ √(Σ′(T − T̄′)²) · L²·√(16(ln L + 1) + 60.64·⌊2L²/v⌋) / (T̄′·L(L−1)(L−2)).
     So the Poisson third rung holds along any family where **Var(T) = o(q²/ln q)**, at fixed t.
   - Every inequality in the chain held at q = 41, 89, 131, 173, 293 and t = 1, 2, 4 (`rung3_theorem_check.out`). The exact identity behind it matched to 10⁻¹⁶.
2. **The second moment, set up exactly, and a new unconditional bound Var(T) ≤ q^{2.5}(1 + o(1)) (derived).**
   - The F_{q³} form T(ρ) = #{x ∈ F_{q³}∖F_q : log(1−x) = ρ·log x} matched the Singer ratio count at every residue (q = 5, 17, 41).
   - Σ_ρ T(ρ)² counts solutions of log(1−x)·log x′ = log(1−x′)·log x.
   - Fourier-expanding that equation turns the inner sum into Jacobi sums of F_{q³}, each of modulus exactly q^{3/2}. That gives Var(T) ≤ (q³−q)(q^{1.5}+q)/v ≈ q^{2.5}: better than the Gauss level q³ named in round 3's break, but short of the target q²/ln q by a factor √q·ln q.
   - What is missing is cancellation *between* Jacobi sums whose characters move with x. Measured: their mean excess is ≈ 3m, against a trivial bound of q^{1.5}.
3. **The Diffie–Hellman-triple route, read and tested on paper (recognised + derived).**
   - Σ_ρ T² is exactly a count of pairs of Diffie–Hellman triples (X, Y, Z) and (1−X, Y, 1−Z) sharing their middle element.
   - The best bound fetched for complete Diffie–Hellman sums (Canetti–Friedlander–Shparlinski, prime field: O(p^{31/16+ε}) against trivial p²) is a power saving. A power saving would be enough here, because the target is only a relative error o(1/ln q).
   - But our count is not a linear combination of triple entries. Its natural expansion goes through Gauss sums of F_{q³} and loses q^{1.5}. **Failed this way, as a direct transfer.**
4. **Var(T)/(3mq) measured at every prime v reachable: 40 orders, q = 5 … 1931 (`var_sweep.log`).**
   - All prime q ≥ 59: 0.978–1.040.
   - All prime q ≥ 677: 0.992–1.002.
   - Prime powers: q = 512 (m = 9): 1.037; q = 1331 = 11³ (m = 3): 1.053.
   - Var(T)/q² falls from 0.067 (q = 41) to 0.0016 (q = 1931).
5. **The orbit law is the fixed-point tail law of the symmetric null, with no parameter (derived + measured).**
   - Against 5 rinv seeds per family at q = 2048, G₀ tail counts at x = 8, 12, 16, 20:
     - Singer: law 4797 / 853 / 134.5 / 19.6, rinv mean 4775 / 840 / 132 / 21.2.
     - Bose: law 5277 / 941 / 149 / 21.9, rinv mean 5276 / 934 / 151 / 24.4.
   - The real sets sit on the law except Singer at x = 16 (110 against 134.5, z = −2.1).
   - The dual-flow wall law O_b = min(b, 2·O_A) held in all 114,514 right walls.
6. **The second measurement, with the thinning built in (measured).**
   - At the real image counts, the orbit model's best bubbles are 5–16% longer than the real ones: t_real/t_model = 0.84–0.95. The compound-Poisson model without thinning gave 0.82–0.92.
   - So orbit thinning explains roughly a third of the shortfall at q = 2048 and about half at 8192. The rest is the Sidon cost, paid in the marks inside the bubble.
   - The ratio rises with q (Singer 0.88 → 0.90 → 0.92, Bose 0.84 → 0.91 → 0.95). No power-law signal.
7. **The two Rokicki–Dogon projective rows restored, graded inferred.** With n = 131043 (2^17) and n = 262112 (2^18), both one-digit corrections, the rows read b(R) = 33.57 and 32.13 as printed. Their inferred-rate ratios are 0.92 and 1.01, inside the band of the other rows.

---

## 1. Atlas first (notes `/home/claude/erdos30_record/ATLAS_x_ERDOS30_NOTES_v1.md`; structural mappings only, flagged)

| Card | Item | Mapping |
|---|---|---|
| **B104** (finitely many moments certify; the order is set by a block dimension) | 1 | The third rung is certified at moment order **two**: the second moment Σ_ρ T(ρ)² of the ratio count. The "block" is the distribution of the q³ − q difference vectors over the v + 1 lines through the origin of F_v². |
| **B196** (Ramanujan bound = square-root cancellation; on the circle exactly when no minimal solution) | 1 | Each Jacobi sum in §2.4 sits **exactly on** its circle, \|J\| = q^{3/2}. The rung asks for cancellation *among* the on-circle values as their characters move with x: a statement about a family of Ramanujan-size terms, not about one of them. |
| **B194** (two non-commuting loops frustrate) | 1 | The coincidence equation log(1−x)·log x′ = log(1−x′)·log x couples the field shift x ↦ 1 − x (an addition loop) with the discrete logarithm (a multiplication loop). In Diffie–Hellman form, the two triples (X, Y, Z) and (1−X, Y, 1−Z) are linked through both loops at once. |
| **B151** (offset = log-odds of empty) | 2 | −ln P(empty) = −ln[C(n − F_d, N)/C(n, N)]: the offset is an orbit count without replacement. |
| **B20** (change the measurement), **B182** (slow against no return) | 3 | The like-for-like model ratio is the second measurement. Three doublings cannot tell "rises to 1" from "plateaus below 1". Either way the excess stays logarithmic, because both models are. |
| **B98/B100** (front reflection and echo compose; a ray through the origin decides the side) | 2 (dual flow) | Push = 2·O_A (halved density beyond the wall); pull = the echo 2b. They compose by minimum, O_b = min(b, 2·O_A), exact. The sign of the wall shift is set by the ray b = 2·O_A. |
| **B75** (the extremal element accumulates) | 2 | The fixed point is the extremal element of the doubling order: all its chain partners lie outward. |
| B117 / B212 (a null must preserve what it claims; an envelope needs its null law) | 2, 3 | rinv preserves size and symmetry exactly; the orbit model is rinv restricted to the window, run at the real M. |

---

## 2. Item 1 — the third rung as an energy statement

### 2.1 Setting (recognised from rounds 1–3; identity re-derived)
v is prime, D is a Singer set (k = q+1 marks), and the window is [0, L). For (u, a) uniform over units × residues, N_L counts the marks of uD + a in the window. Round 1 gave the exact identity

  E[(N_L)₃] =: E₃ = (1/(v(v−1)))·Σ_ρ T(ρ)·R(ρ),  R(ρ) = Σ_{y ≡ ρx} w(x, y),

where w(x, y) = #{i ∈ [0, L) : i, i+x, i+y ∈ [0, L)} and x, y ≠ 0, x ≠ y.

**Derived facts used below:**
- T(0) = T(1) = 0 and R(0) = R(1) = 0.
- Σ_{ρ≠0,1} T(ρ) = k(k−1)(k−2) = q³ − q.
- Σ_ρ R(ρ) = L(L−1)(L−2) =: L₃, since every ordered triple of distinct window positions is counted once.

So the hypergeometric value H₃ = (q³ − q)·L₃/(v(v−1)(v−2)) equals T̄′·Σ R/(v(v−1)), and

  **E₃ − H₃ = Σ_{ρ≠0,1} (T(ρ) − T̄′)·R(ρ) / (v(v−1)) (exact).**

Checked: residual ≤ 1.2·10⁻¹⁶ of H₃ in all 15 cases.

### 2.2 The theorem (derived)

**Theorem.** Let v be prime, L < v/2, J = ⌊2L²/v⌋. Then

  |E₃/H₃ − 1| ≤ √(Σ′(T − T̄′)²) · L² · √(16(ln L + 1) + 60.64·J) / (T̄′·L₃).

**Proof, step by step.**
1. *Cauchy–Schwarz over ρ:* |Σ′(T − T̄′)R| ≤ √(Σ′(T − T̄′)²)·√(Σ R²). Divide by H₃·v(v−1) = T̄′·L₃.
2. *From R to a lattice count:* w ≤ L, so R(ρ) ≤ L·N(ρ), with N(ρ) = #{(x, y) ∈ (−L, L)², x, y ≠ 0 : y ≡ ρx}. Hence Σ R² ≤ L²·N₂, where N₂ = Σ_ρ N(ρ)² = #{(x, y, x′, y′) nonzero in (−L, L)⁴ : x·y′ ≡ x′·y (mod v)}.
3. *Lift to the integers:* |x·y′ − x′·y| < 2L², so x·y′ − x′·y = j·v with |j| ≤ J.
4. *j = 0 (determinant zero in a box).* Fix (x, y) = g·(a, b) with gcd(a, b) = 1, n = max(|a|, |b|). The solutions are (x′, y′) = λ·(a, b), with 0 < |λ| ≤ L/n: at most 2L/n of them. The pairs (a, b) with max(|a|, |b|) = n number at most 8n, and g ≤ L/n. So the count is ≤ Σ_{n≤L} 8n·(L/n)·(2L/n) = 16L²·H_L ≤ 16L²(ln L + 1).
5. *j ≠ 0.* For fixed (x, y) with g = gcd(x, y), the equation x·y′ − y·x′ = jv is solvable only if g | jv, that is g | j, because v is prime and g < v. The solutions form one coset of the line through (a, b), so there are at most 2L·g/max(|x|, |y|) + 1 in the box. Summing as in step 4 over g | j gives ≤ 4L² + 16L²·σ(j)/j, where σ(j)/j = Σ_{d|j} 1/d. Then Σ_{j≤J} σ(j)/j = Σ_{d≤J} (1/d)⌊J/d⌋ ≤ J·π²/6. Over both signs of j: ≤ L²·J·(8 + 32π²/6) ≤ 60.64·J·L².
6. Combine steps 1–5. ∎

**Asymptotic reading (derived).** T̄′ ≈ q, L₃ ≈ L³, √(Σ′(T − T̄′)²) ≈ √(v·Var(T)) ≈ q·√Var(T), and J ≈ 2t². So

  |E₃/H₃ − 1| ≲ √Var(T) · √(16 ln(tq) + 16 + 121.3 t²) / (t q).

The rung (relative error → 0 at every fixed t) follows from **Var(T) = o(q²/ln q)**. With the measured Var(T) ≈ 3mq the bound decays like 11·√(3m/q): 1.14–1.33 at q = 293 and below 1 from q ≈ 400.

**Numerical check (`rung3_theorem_check.out`, measured).** Each step is printed with both sides computed from the definitions.

| q | t | actual \|E₃/H₃ − 1\| | Cauchy–Schwarz (step 1) | N₂ / its bound (step 4–5) | explicit bound (theorem) |
|---|---|---|---|---|---|
| 41 | 1 | 0.022 | 0.528 | 0.24 | 3.34 |
| 131 | 2 | 0.0029 | 0.217 | 0.16 | 1.80 |
| 293 | 1 | 0.0066 | 0.269 | 0.31 | 1.33 |
| 293 | 4 | 0.0014 | 0.114 | 0.14 | 1.14 |

Every inequality held in all 15 (q, t) cases. The lattice-count bound is loose by a factor of 3–7 (the constant 60.64 is crude). Step 1, the Cauchy–Schwarz loss, is the real loss: 20–80× above the actual error, which is exactly the slack a cancellation statement on T would recover.

### 2.3 The second moment as a coincidence equation (derived; identity measured)
**F_{q³} form.** G = F_{q³}*/F_q* is cyclic of prime order v, and log: G → Z_v. Points of the Singer line through the point 1 and a point y are 1, y and 1 + c·y (c ∈ F_q*). Putting x = −c·y, the pairs (y, c) run once over x ∈ F_{q³}∖F_q, and

  **T(ρ) = #{x ∈ F_{q³}∖F_q : log(1 − x) = ρ·log x}.**

Measured (`field_identity.py`, a separate field construction F_q[t]/(cubic)): equal to the Singer ratio count **at every residue** for q = 5, 17, 41. A first run had 1 − x wrong (it negated only one coordinate) and failed; it was found and fixed.

**Second moment.** a = log x, b = log(1−x), and both are nonzero for x ∉ F_q. So

  Σ_ρ T(ρ)² = #{(x, x′) : b·a′ ≡ b′·a (mod v)} = #{(x, x′) : log(1−x)·log x′ = log(1−x′)·log x}.

Since (a, b) ≠ 0, the solutions are (a′, b′) = μ·(a, b) with μ ∈ Z_v*. Writing g for a generator of G, x′ ∈ F_q*·g^{μa} and 1 − x′ ∈ F_q*·g^{μb}. In Diffie–Hellman language: **(X, Y, Z) = (g^a, g^μ, g^{aμ}) and (1−X, Y, 1−Z) are both Diffie–Hellman triples, sharing the middle element Y.** This is the exact energy of the third rung. The term μ = 1 contributes x′ = x, that is q³ − q.

### 2.4 The Jacobi-sum bound Var(T) ≤ q^{2.5} (derived)
Write the indicator of b·a′ ≡ b′·a as (1/v)Σ_λ e(λ(a·b′ − a′·b)/v), with χ(·) = e(log(·)/v):

  Σ_ρ T² = (1/v)·Σ_λ Σ_x Σ_{x′∉F_q} χ^{λa}(1 − x′)·χ^{−λb}(x′).

- λ = 0 gives (q³ − q)².
- For λ ≠ 0 the inner sum is K_λ(x) = J(χ^{−λb}, χ^{λa}) − (q − 2). Here J is the Jacobi sum of F_{q³} (characters trivial on F_q*), and q − 2 is the contribution of x′ ∈ F_q∖{0, 1}.
- Both characters are nontrivial (λ ≠ 0, a, b ≠ 0). Their product is trivial only if log(1−x) = log x, that is 1 − x ∈ F_q*·x, which forces x ∈ F_q. So **|J| = q^{3/2} exactly** (recognised: Jacobi sums of three nontrivial characters of a field of size Q have modulus √Q).

Hence

  **v·Var(T) = Σ_ρ T² − (q³−q)²/v = (1/v)·Σ_{λ≠0} Σ_x K_λ(x),  |K_λ(x)| ≤ q^{1.5} + q,**

  **Var(T) ≤ (v−1)(q³−q)(q^{1.5}+q)/v² = q^{2.5}(1 + o(1)).**

- This improves round 3's break statement "Gauss-level Var ≤ q³" by √q.
- The target Var = o(q²/ln q) needs the average of K_λ(x) over (λ, x) to be o(q/ln q), against the termwise q^{1.5}.
- **Measured:** v²Var/((v−1)(q³−q)) ≈ 3m (from §2.6). The Jacobi sums at x-dependent characters average to the Frobenius-orbit size and nothing more. That is cancellation of the full square-root size, q^{1.5} → O(1), across a family on the B196 circle.

### 2.5 Does a Diffie–Hellman bilinear bound give a saving? (recognised + derived) — failed this way, as a direct transfer
**Read (fetched 1 Dec 2026, abstracts only):**
- Canetti, Friedlander, Shparlinski (with coauthors; IBM Research listing "On certain exponential sums and the distribution of Diffie–Hellman triples"): for a primitive root g mod p, Σ_{x,y} e((a g^x + b g^y + c g^{xy})/p) = O(p^{31/16+ε}), uniformly in gcd(a, b, c, p) = 1. Trivial: p². The listing's author and venue fields were unreliable on that page.
- Banks, Friedlander, Konyagin, Shparlinski, "Incomplete exponential sums and Diffie–Hellman triples", Math. Proc. Cambridge Philos. Soc. 140 (2006) 193–206: the same for (x, y) in small boxes. The bound is not stated in the abstract.

**What a saving would need here (derived).** Σ_ρ T² = (q³−q)²/v + v·Var(T), with main term (q³−q)²/v ≈ q⁴. The rung needs Var(T) = o(q²/ln q), that is v·Var(T) = o(q⁴/ln q): **a relative error o(1/ln q) in the energy.** So any power saving in a sum that expresses Σ_ρ T² would close the rung.

**Why the fetched bound does not apply as stated (derived).**
1. Their sum is over a *box* of (x, y) and uses *additive* characters of the triple entries. Ours runs over the q³-point set {(log x, log(1−x))}, not a box, and couples *two* triples through Y.
2. Writing the coupling condition "1 − c₁Z₁ ∈ F_q*·Z₂" with additive characters of F_{q³} gives a factor 1/q³ against q³ frequencies. The μ-sum then becomes a binomial sum Σ_{y∈G} ψ(α₁y + α₂y^ρ) with exponent ρ = b/a of size up to v. Termwise the error is q⁵·B against the main term q⁴, so it needs B = o(1/q), impossible.
3. Writing it instead with multiplicative characters gives Gauss sums of modulus q^{3/2}, which brings back the Jacobi-level q^{2.5}.

Either way the expansion spends the square root the bound would save. **A transfer would need a bilinear bound for pairs of Diffie–Hellman triples tied by x ↦ 1 − x** (the B194 frustration). Not found; untested beyond this argument.

### 2.6 Measurement: Var(T)/(3mq) at every prime v reachable in about 20 minutes (`var_sweep.py`, `var_sweep.log`)
40 orders with v prime, own Singer construction, Sidon checked each time. T(ρ) vanishes at ρ = 2, 1/2, −1 in every case (no three-term progressions).

| q | 5 | 17 | 41 | 59 | 89 | 131 | 293 | 512 (m=9) | 677 | 911 | 1091 | 1331 (m=3) | 1559 | 1709 | 1931 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Var/(3mq) | 0.549 | 0.862 | 0.914 | 1.014 | 1.040 | 1.020 | 1.003 | 1.037 | 0.996 | 1.000 | 0.998 | 1.053 | 1.000 | 0.999 | 1.002 |
| Var/q² | 0.330 | 0.152 | 0.067 | 0.052 | 0.035 | 0.023 | 0.0103 | 0.0547 | 0.0044 | 0.0033 | 0.0027 | 0.0071 | 0.0019 | 0.0018 | 0.0016 |

- All prime q from 59 to 1931 (33 orders): 0.978–1.040. From 677 on: 0.992–1.002.
- The prime powers sit 4–5% high at m = 3 and 9, consistent with the lumping law to first order.
- Var/q² falls like 3m/q, the margin needed by the theorem. **Measured, not proved.**
- Seconds per order grew from under 1 to 131 at q = 1931; q = 1973 and 2129 were still running at write-up; any result will be appended to the same log.

---

## 3. Item 2 — the orbit law as the fixed-point tail law

### 3.1 The law (derived; round-3 break §2 with the two-sided union)
A set made of N full doubling orbits drawn at random from the n orbits of Z_v∖{0} misses a region exactly when it picks none of the distinct orbits meeting that region. So, for the left window (−s₁μ, 0) and the right window (0, s₂μ):

  **P(a > s₁, b > s₂) = C(n − F_d(s₁, s₂), N) / C(n, N),**

F_d = the number of distinct orbits meeting either window. Returns (an orbit meeting a window twice) and left–right sharing are counted once; nothing is fitted. F_d is computed exactly from orbit representatives (`orbit_tail_law.py`).
- The G₀ tail comes from mixed differences on a grid of 0.25 mean gaps.
- **Failed this way, then repaired:** the first version dropped the grid cells that the line a + b = x cuts through their middle, which biased every tail count down by about 5%. With those cells given half weight, the tail is unbiased (`orbit_tail_law_halfweight.out`).

### 3.2 Measured (all images, both walls; 5 rinv seeds per family; `orbit_tail_law.out`)

| q = 2048 | one-sided y = 8 / 12 | G₀ tail x = 8 / 12 / 16 / 20 | push–pull s = 6 / 8 |
|---|---|---|---|
| Singer: law | 1.71e−2 / 2.16e−3 | 4797 / 853 / 134.5 / 19.6 | 0.912 / 0.867 |
| Singer: rinv, mean of 5 | 1.70e−2 / 2.13e−3 | 4775 / 840 / 132 / 21.2 | 0.869 / 0.88 (range 0.45–1.24) |
| Singer: real | 1.76e−2 / 2.16e−3 | 4910 / 840 / **110** / 17 | 0.828 / 0.590 |
| Bose: law | 1.71e−2 / 2.16e−3 | 5277 / 941 / 149 / 21.9 | 0.930 / 0.897 |
| Bose: rinv, mean of 5 | 1.70e−2 / 2.21e−3 | 5276 / 934 / 151 / 24.4 | 0.924 / 1.05 (range 0.60–1.40) |
| Bose: real | 1.72e−2 / 2.04e−3 | 5281 / 921 / 139 / 17 | 0.868 / 0.563 |

**Readings:**
- **The parameter-free orbit law reproduces the symmetric null** to within the seed scatter at every x (measured). The law of the fixed-point gap of a symmetric set is fully understood: it is orbit counting.
- The real sets agree with the law except Singer at x = 16 (110 against 134.5, Poisson z ≈ −2.1). Bose at x = 16 and 20 is 0.93 and 0.78 of the law.
- **Push–pull at s = 8:** real 0.59 and 0.56; law 0.87 and 0.90; rinv seeds anywhere from 0.45 to 1.40. The rinv scatter is as large as the real gap, so this stays a hint (round-3 break: z = −1.7 pooled).
- **Dual flow (derived, exact; measured with 0 violations):** at every right wall, O_b = min(b, 2·O_A). Push (the halved density beyond the wall, read as twice the outer gap at the antipodal wall) and pull (the forced echo 2b) compose by minimum: 0 violations in 54,498 + 60,016 walls. The orbit law carries both automatically, because the echo 2b lies on the wall's own orbit.

**Verdict (measured):** the orbit law **stands** as the tail law of the symmetric family. A Sidon-specific term, if any, is at most about 20% at x = 16–20, shows up only in the real sets, and is a 2-standard-deviation reading.

---

## 4. Item 3 — the second measurement, with the corrected thinning built in

**Model (`orbit_model_sim.c`, `make_window.py`, `run_orbit_model.sh`).**
- Each simulated image is a fresh random union of N full doubling orbits: exactly rinv. Only the window (−110μ, 110μ) is materialised, as every position with its orbit index.
- The window meets 116,834 of 127,162 orbits at Singer 2048, and 757,604 of 1,720,950 at Singer 8192. So at record scale the window is *not* small against the orbit structure, which is why the thinning matters there.
- The fixed point, the push beyond each wall, the echo 2b and all returns come from the orbits; nothing is put in by hand.
- The best bubble through 0 holding m marks (m ≤ 110) is kept over M images, with M equal to the real image count. 3 seeds.

**Measured (`compare_three.out`):**

| q, family | real best (m) | compound-Poisson best, mean (range) | t_real/t_model, compound-Poisson | orbit-model best, mean (range) | t_real/t_model, orbit model |
|---|---|---|---|---|---|
| 2048 Singer | 16.70 (3) | 19.94 (18.99–20.42) | 0.827 | 18.19 (16.89–19.97) | **0.880** |
| 2048 Bose | 15.04 (2) | 19.68 (19.21–19.93) | 0.823 | 19.83 (17.81–22.98) | **0.843** |
| 4096 Singer | 18.73 (6) | 20.68 (20.05–21.74) | 0.886 | 21.19 (18.97–23.87) | **0.895** |
| 4096 Bose | 19.87 (12) | 20.19 (19.55–21.24) | 0.915 | 20.94 (20.23–21.46) | **0.905** |
| 8192 Singer | 22.13 (16) | 24.89 (22.54–27.33) | 0.891 | 23.98 (22.72–26.17) | **0.919** |
| 8192 Bose | 21.05 (10) | 24.39 (22.04–26.84) | 0.913 | 23.62 (22.42–24.85) | **0.951** |

**Readings:**
- **Orbit thinning moves the model toward the real records but does not close the gap (measured).** The shortfall 1 − t_real/t_model drops from 17% to 12% (Singer 2048), and from 9–11% to 5–8% at 8192. Bose 4096 is unchanged within seed noise.
- The rest, 5–16% of bubble length, is **not symmetry**: rinv has the same symmetry and orbit count. It is the Sidon cost.
  - The best bubbles are long count-deficit windows (m up to 16 marks over 40–75 mean gaps).
  - Dense Sidon sets cap long-window deficits. Derived in round 1's break: every image of a perfect difference set has the same translate-variance Σ_a N(a)², so no image can be unusually empty over a long window.
  - This agrees with round 2: the gap itself is symmetry, while the inside-mark gain is where the Sidon property is paid.
  - It corrects the round-3 build's "thinning is mostly symmetry", which was read on G₀ tails (empty windows), not on bubbles with marks inside.
- **T2 reading:** the ratio rises with q in both families (Singer 0.88 → 0.90 → 0.92, Bose 0.84 → 0.91 → 0.95). Real records stay *inside* a logarithmic model and approach it. A power law in the excess needs t_real/t_model → ∞. **No power-law signal (measured).** Whether the ratio reaches 1 or plateaus is the B182 question, open.
- The orbit model's seed scatter (±1.5–2.5 in best excess) is larger than the compound-Poisson model's, because fresh orbit draws vary more. Three seeds are few. The like-for-like ratio t_real/t_model is far steadier than the best excess.

---

## 5. Item 4 — the two Rokicki–Dogon projective rows, restored (graded inferred)

From round 3's break (`/home/claude/bb/false_r3_break/rd_rows_check.out`, the table re-fetched verbatim):
- All 8 rows from 2^15 to 2^18 have "# rulers" equal to the exact image count φ(v)/(2·ord_v 2). They searched every image.
- **2^17 projective:** printed n = 131033, d = 17163471622, b(R) = 33.57; n − √d = 23.57. One-digit correction **n = 131043** gives b(R) = 33.57, m = 30 marks inside, t = 126.1 mean gaps, α = 0.238, inferred-rate ratio 0.92.
- **2^18 projective:** printed n = 262122, d = 68685856466, b(R) = 32.13; n − √d = 42.13. One-digit correction **n = 262112** gives b(R) = 32.13, m = 33, t = 129.3, α = 0.255, ratio 1.01.
- **Rejected readings:**
  - b(R) mistyped instead: the 2^18 row would then be 42.13, beating every listed quality through 2^21 and contradicting the site's own best of 33.97 at 2^18.
  - d mistyped: needs 6 and 8 changed digits.
- **Grade: inferred correction.** Neither row is a record at its power (affine wins both), so no record changes. With the corrected n, both rows sit inside the inferred-rate band 0.83–1.03 of the other rows.
- **Settling it** needs the published modular-ruler files (Open Math suggestion 3).

---

## 6. Open Math run suggestions (Jeromie leads; suggestions only)

1. **Var(T) beyond q = 2129.** Every prime v with q ≤ 5000 (cost ≈ q³ multiply-mod operations plus a table of size v).
   - Calibration: q = 1931 must give Var(T)/(3q) = 1.002 (seed 2 Singer dump; T itself does not depend on the seed).
   - Eye: Var/(3mq) per q, and for every prime power with v prime. Any steady drift above 1 is the signal against the rung.
2. **The orbit model at Rokicki–Dogon's image counts** (M = 8.9·10⁶ … 4.2·10⁸, q = 2^15 … 2^18), 5 seeds, against their records 25.15 … 36.65.
   - Calibration: Singer 2048, M = 54,498, seed 1 must return best excess 18.19 ± 2 (this folder, `om_S2048_s1.txt`).
   - Eye: t_real/t_model with the real m-profile where it can be rebuilt.
3. **Rebuild the 2^17 and 2^18 projective rows** from the published modular-ruler files.
   - Calibration: 2^12 affine must give 4084 marks, excess 19.8695.
   - Eye: is n 131043 / 262112?
4. **Fourth Hölder test** (cheap; it can run here next round): the exact count Σ_ρ T(ρ)² as a function of q, against (q³−q)²/v + 3m·q·v, to quote the energy itself rather than its variance.

---

## WHAT A BREAKER SHOULD ATTACK FIRST

1. **The theorem of §2.2.** Check step 5 (j ≠ 0) for an off-by-one in "g | jv ⟹ g | j": it needs v prime and g < v. Check whether L < v/2 is enough. The constant 60.64 is loose; a breaker should either confirm the bound or find a case where N₂ exceeds it.
2. **The Jacobi bound of §2.4.** Check that the characters are trivial on F_q* (needed for the x′ ∈ F_q correction q − 2) and that \|J\| = q^{3/2} holds for every λ ≠ 0, including when λ·a or λ·b hits a character of small order. In a prime-order group every nontrivial character has order v, but check that.
3. **The claim that no Diffie–Hellman bound transfers (§2.5).** It rests on two natural expansions failing. A cleverer bilinear setup, for example Cauchy–Schwarz over μ first, might work. Only abstracts were read.
4. **The orbit model's ±2 seed scatter** in best excess. Rerun with more seeds before reading the per-q ordering of t_real/t_model. Also check that the window ±110μ does not cut off bubbles: t up to 75 mean gaps used, cap 220 two-sided.
5. **The "Sidon cost" reading of §4** rests on comparing fresh random orbit sets per image (the model) with dilates of one fixed set (real). A breaker could rerun the model with dilates of one rinv set to match the real structure exactly.
6. **Singer x = 16 (110 against 134.5)** and the push–pull 0.56–0.59 are each about 2 standard deviations. Test with q = 4096 and 10 rinv seeds before naming a Sidon tail term.
7. **The restored rows** are an inference from arithmetic only.

---

### Files (all in `/home/claude/bb/false_r4/`)
- Code: `var_sweep.py`, `field_identity.py`, `rung3_theorem_check.py`, `orbit_tail_law.py`, `orbit_model_sim.c` (+ binary), `make_window.py`, `run_orbit_model.sh`, `compare_three.py`. The Singer and Bose sets come from the round-2 binary `/home/claude/bb/false_r2/break_eye` (dump mode).
- Outputs: `var_sweep.log` (also `var_sweep.jsonl`), `field_identity.out`, `rung3_theorem_check.out`, `orbit_tail_law.out` (data rows; its law line is the biased first version), `orbit_tail_law_halfweight.out` (the corrected law), `window_*.txt`, `om_*_s{1,2,3}.txt`, `compare_three.out`, `run_orbit_model.log`.
- Uses round-3 `full_*.out`, round-1-break `fp_*8192.json`, round-3-break `cpm_*` files and `rd_rows_check.out`.
