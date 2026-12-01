# Erdős Problem 30 — FALSE side, round 5: the build

**Jeromie Beasley** · builder round 5 (false side) · 1 December 2026
Working folder: `/home/claude/bb/false_r5/`. Every script carries a `# SCRIPT:` line; outputs are `*.out`. Every earlier folder was read and none was written. No repository was edited.

Grades: **derived** (proved here, step by step) · **measured** (computed, finite range) · **recognised** (known result, source named) · **conjecture** · **failed this way** · **stands** / **stands with repair**.

Words in full:
- "Fixed point" = 0 in the frame where the set is invariant under doubling.
- μ = v/k, the mean gap.
- G₀ = a + b, the gap holding the fixed point, in mean gaps.
- T(ρ) = the ratio count.
- Var(T) = (1/v)·Σ_ρ (T(ρ) − (q³−q)/v)².
- "rinv" = a random union of full doubling orbits (symmetric, not Sidon). "Dilate null" = all dilate images of one rinv.
- "The orbit law" = P(a > s₁, b > s₂) = C(n − F_d, N)/C(n, N) (rounds 4 and 4-break).
- "Half-cost model" = odd sites independent with density 1/2 per mean gap, each odd mark forcing its doubles.

---

## 0. The one inequality

Fixed before this round's runs; the breaker attacks exactly this.

My strongest surviving item is the **third-rung theorem** (round 4, stands): for prime v and a window of L = t·v/k positions,

  |E₃/H₃ − 1| ≤ √(Σ′(T − T̄′)²)·L²·√(16(ln L+1) + 60.64·⌊2L²/v⌋) / (T̄′·L(L−1)(L−2)).

It is a statement about one moment of window counts over the dilate-and-translate ensemble. It says nothing about rulers by itself. The one inequality that turns this line of work into a statement about Erdős 30 is

**(★) For every t > 0: liminf, over Singer orders q → ∞, of P_{(u,a)}( N_{⌈t·v/k⌉}(u, a) = 0 ) > 0,**

where N_L(u, a) is the number of marks of uD + a in [0, L), with (u, a) uniform over units × residues.

**What (★) would give (derived).**
1. If (★) holds, then for each t and every large q some image has an empty arc of length L = ⌈t·v/k⌉ ≈ t·q.
2. Cutting that arc out leaves k = q + 1 marks in a ruler of span N = v − L. By the round-1 transfer, h(N) − √N ≥ (q + L)/(q + 1 + √(v − L)), which tends to (1 + t)/2.
3. Since t is arbitrary, **h(N) − √N is unbounded**: the strong form h(N) = √N + O(1) is false.

**What (★) would not give (derived).**
- It says nothing about Erdős 30 proper (excess O(N^ε)) in either direction.
- A proved logarithmic gap along Singer orders would also kill only the strong bounded-error form.

**How the proved item feeds (★) (derived).**
- By Bonferroni, P(N = 0) ≥ Σ_{j<2r} (−1)^j E[(N)_j]/j!. So (★) at a given t needs the j-th rung for every j ≤ 2r ≈ e·t.
- The theorem reduces rung 3 to **Var(T) = o(q²/ln q)**. Rungs 1 and 2 are exact (the perfect-difference property).
- With only rungs 1–3, Bonferroni gives P(N = 0) ≥ 1 − t + t²/2 − t³(1 + ε)/6 > 0 for t < 1.596. That is an empty window of about 1.6 mean gaps and an excess of about 1.3: **bounded, and weaker than Shakan's 2q.** On its own, rung 3 does not reach the excess.

**Two frontiers inside (★) (derived).**
1. The theorem needs v prime. Whether q² + q + 1 is prime for infinitely many prime powers q is the Bunyakovsky conjecture for this quadratic, which is **unproved**. So (★) along prime-v orders alone is conditional on an open conjecture, even if every rung were proved. Composite v is not optional (§4.4).
2. The **unconditional** bound proved in §4.3, Var(T) ≤ q^{2.5}, puts the theorem's right side at about q^{1/4}/t: **rung 3 itself is still conditional** on the open inequality.

---

## 1. Atlas first (notes `/home/claude/erdos30_record/ATLAS_x_ERDOS30_NOTES_v1.md`; structural only)

| Card | Item | Mapping |
|---|---|---|
| **B104** (finitely many moments; order set by a block) | 0, 3 | (★) needs about e·t rungs. Rung 3 is certified at moment order two (the energy Σ T²). |
| **B196** (Ramanujan: on the circle) | 3 | Every Jacobi sum in §4.3 is on its circle, \|J\| = q^{3/2}, verified at every (λ, x) for q = 5, 17, 41. The open inequality is about the *family average* of those on-circle terms, measured at 2.2 → 2.8 (q = 5 → 41), against q^{3/2}. |
| **B194** (two non-commuting loops) | 3 | The shift x ↦ 1 − x against the discrete logarithm. The heavy lines ρ = p^i + p^{−i} are where a Frobenius conjugate and its inverse balance the shift, so the two loops nearly commute there. |
| **B151** (offset = log-odds of empty) | 1, 2 | Item 1 measures the offset −ln P(N = 0) at the fixed point against off-centre windows in the same dilate. Item 2 tests a Sidon curvature term on the fixed-point gap offset. |
| **B98 / B100 / B75** | 1 (dual flow) | Push = the halved density at odd sites; pull = the forced doubles 2x, 4x, … (the echo). In the window count this is a compound sum: each odd root carries its echo chain. The fixed point is B75's extremal element, with all chain partners outward. |
| **B20 / B182 / B212** | 1, 2 | Same-dilate control as the matched null (B212). The Sidon tail term is read as "slow fade against no fade" across q (B182). |

---

## 2. Item 1 — the control first: fixed-point windows against off-centre windows in the same dilate

**Kill condition (written before the run).** The half-cost model fails if, in the same dilate, with the same window length ℓ and the same deletion budget m:
- the centre window's emptiness cost −ln P(N = 0) is not about half the off-centre cost; or
- the centre-window count law departs from the compound-Poisson model (odd sites independent, each carrying its double chain) beyond the symmetric null's own departure.

**Design (`control_same_dilate.py`).**
- Every image of Singer 2048 and Bose 2048 (54,498 and 60,016 images).
- Centre window (−ℓμ/2, ℓμ/2) at the fixed point, against 8 off-centre windows of the same length at fixed generic centres. Those centres lie more than 60 mean gaps from 0 and from the period-2, 3 and 4 doubling points jv/3, jv/7, jv/15.
- ℓ = 2…12 mean gaps; budget m = 0, 1, 2, 4.
- The same readings for two dilate nulls (rinv seeds) and for the half-cost model (simulated, 400,000 draws).

**Measured** (`control_S2048.out`, `control_B2048.out`). Selected rows; centre / off-centre / half-cost model:

| set, ℓ | P(N=0) | P(N≤2) | cost ratio centre/off (model 0.5) | dispersion centre / off (model 3 / 1) |
|---|---|---|---|---|
| Singer real, 4 | 0.135 / 0.0183 / 0.135 | 0.405 / 0.239 / 0.405 | 0.501 | 2.92 / 1.00 |
| Singer real, 8 | 0.0173 / 2.82e−4 / 0.0185 | 0.108 / 0.0134 / 0.110 | 0.496 | 2.91 / 0.98 |
| Singer real, 12 | 1.93e−3 / 6.9e−6 / 2.43e−3 | 0.0218 / 3.76e−4 / 0.0244 | 0.526 | 2.88 / 0.96 |
| Singer rinv (2 seeds), 12 | 1.96e−3, 2.31e−3 / 6.9e−6, 4.6e−6 / 2.5e−3 | 0.022, 0.023 / 4.7e−4, 4.9e−4 / 0.025 | 0.524, 0.494 | 2.88 / 0.96 |
| Bose real, 8 | 0.0163 / 3.19e−4 / 0.0185 | 0.107 / 0.0129 / 0.110 | 0.511 | 2.91 / 0.98 |
| Bose real, 12 | 1.97e−3 / 2.1e−6 / 2.43e−3 | 0.0227 / 3.89e−4 / 0.0244 | 0.476 | 2.87 / 0.96 |
| Bose rinv (2 seeds), 12 | 2.02e−3, 2.25e−3 / 4.2e−6, 2.1e−6 / 2.5e−3 | 0.023, 0.023 / 4.5e−4, 4.3e−4 / 0.025 | 0.501, 0.466 | 2.92 / 0.96 |

Poisson reference at ℓ = 12: P(N = 0) = 6.1e−6, P(N ≤ 2) = 5.22e−4.

**Readings (measured; interpretation derived).**
- **The half-cost reading survives the same-dilate control.** In every row (ℓ = 2…12, both families, real and nulls) the centre-to-off-centre cost ratio sits at 0.47–0.53, and at 0.50 ± 0.01 for ℓ ≤ 6.
- **The half-cost model matches the centre-window law through ℓ = 8** at every budget m (within 1–7%). The dispersion is 2.87–2.98 against the model's 3.
- **It is a model, not a theorem, and it drifts at long windows.** At ℓ = 10–12 the centre P(N = 0) falls 10–20% below the model. The dilate null falls by the same amount (rinv 1.96–2.31e−3 against model 2.4–2.5e−3), so this is the finite-orbit thinning of the symmetric family, not a Sidon effect. The dispersion likewise drifts from 2.95 to 2.87.
- **What the doubling does and does not do.** It ties every mark to its double: an exact chain, forced. It does not make the odd sites independent: their joint law is set by the orbit structure (round-3 break, round-4 build). Independence is a first approximation that holds within a few percent to about 8 mean gaps.
- **A Sidon signal off-centre, not at the centre.** At ℓ = 12, m ≤ 2, the real off-centre P(N ≤ 2) = 3.76e−4 (Singer) and 3.89e−4 (Bose) sits below both rinv seeds (4.3–4.9e−4) and below Poisson (5.22e−4). Generic long windows are thinner in the Sidon set: the round-1 translate-variance cap, seen inside the control. At the fixed point the real and null centres agree within seed spread.
- **Paired, same dilate:** the centre window holds fewer marks than the mean off-centre window in 54–61% of images (ℓ = 2 → 12), as expected from a skewed law with the same mean.

**Verdict on item 1: stands with repair.** "Half the cost" is an exact identity only for the gap (G₀ = 2·G_antipode). For windows with a deletion budget it is the half-cost model. That model passes the same-dilate control at short and moderate windows and drifts by 10–20% at 10–12 mean gaps, for symmetric reasons. **Dual flow:** push (halved odd-site density) and pull (the forced echo chain) appear together as the compound count, with dispersion about 3 at the fixed point against about 1 off-centre in the same dilate.

---

## 3. Item 2 — the Sidon tail law

**Kill condition (written before the run).** A law fitted on Singer 2048 only, transferred with no refit, must predict Singer 4096 and 8192 and Bose 2048, 4096 and 8192 better than the pure orbit law (no Sidon term).

**Data (`g0_tails.py`, `g0_tails.out`; all images).** Real counts #(G₀ > x) at x = 8, 12, 16, 20, 24 against the orbit law:

| family, q | real | orbit law |
|---|---|---|
| Singer 2048 | 4910 / 840 / 110 / 17 / 2 | 4797 / 853 / 135 / 19.9 / 2.6 |
| Bose 2048 | 5281 / 921 / 139 / 17 / 1 | 5277 / 941 / 149 / 22.2 / 3.0 |
| Singer 4096 | 12572 / 2199 / 357 / 42 / 9 | 12549 / 2295 / 378 / 58.4 / 8.2 |
| Bose 4096 | 12629 / 2341 / 351 / 48 / 6 | 12391 / 2270 / 375 / 58.2 / 8.2 |
| **Singer 8192** | **65877 / 12203 / 2017 / 315 / 52** | 65996 / 12264 / 2071 / 329 / 47.9 |
| **Bose 8192** | **78215 / 14536 / 2309 / 352 / 51** | 77906 / 14487 / 2449 / 389 / 57.0 |

**The null.** The orbit law sits within 1–3% of the dilate-null seed means at x ≤ 16 (2048 and 4096; `sidon_tail_fit.out`). At x = 20 the gap is 6% (2048) and 3% (4096), which is inside the null's seed spread. The orbit law is used at 8192, where no dilate null was run.

**Fit and transfer (`sidon_tail_fit.py`).**
- Law tested: ln[P_real/P_null] = α − β·x², the B151 offset curvature. Fitted on Singer 2048: α = +0.074, β = 7.6e−4.
- Three transfers, each a zero-parameter prediction: β fixed; β·q fixed; β·q/m fixed.
- χ² over the 20 test points: **184, 663 and 601**, against **37.8 with no Sidon term at all.**
- **Failed this way.** The intercept fitted at 2048 (the real excess at x = 8, z = +2.6 against the dilate null) does not transfer.
- **Opposite, tried:** pure steepening, α = 0, β fitted on x = 12–20 (3.2e−4).
  - β fixed: χ² = 180.
  - β·q fixed: χ² = 43.6. That is no better than no term (37.8).

**What is left (measured).** Pooled real/null at x = 16 and 20:

| | q = 2048 | 4096 | 8192 |
|---|---|---|---|
| Singer | 0.82 ± 0.08 | 0.91 ± 0.05 | 0.97 ± 0.02 |
| Bose | 0.91 ± 0.08 | 0.92 ± 0.05 | **0.94 ± 0.02** |

- The Singer deficit roughly halves per doubling of q: a fading, finite-size Sidon term consistent with β ∝ 1/q.
- The Bose deficit fades more slowly. At 8192 it is −6% at z ≈ −3.3 (Poisson; the law runs 1–3% below the dilate null, so against the dilate null the deficit would be larger).
- The x = 20 cell at Singer 4096 (z = −4.4 against the dilate null, round-4 break) is the strongest single reading. At 8192 the Singer cell is 315 against 329 (−4%).

**Verdict on item 2: failed this way as a transferable tail law. The Sidon tail effect stands as measured:** real far-tail deficits of 3–18% below the symmetric null, fading with q for Singer and holding near 6% for Bose to q = 8192. No single offset-curvature law fitted at one q predicts the others better than the bare orbit law. **Dual flow:** the deficit is a pull on the far tail with mass moved into moderate gaps (x = 8: real excess z = +2.6 at Singer 2048 and +2.3 at Bose 4096). It is a back-reaction on the gap distribution, read on the total G₀; no separate two-wall term (round-4 break).

---

## 4. Item 3 — the third rung as one L² statement, heavy lines named, frontier stated

### 4.1 The statement (derived reduction; prime v only)
By the theorem (§0) and Parseval, the third rung at fixed t is equivalent in strength to **one L² inequality**:

  **v·Var(T) = Σ_ρ (T(ρ) − (q³−q)/v)² = o(q⁴/ln q),**

equivalently rms_{h≠0}|S(h)| = o(q²/√ln q).

### 4.2 The exceptional lines, named (measured, round-4 break, and here)
Split the residues ρ into four sets:

| set | which ρ | T(ρ) | share of v·Var |
|---|---|---|---|
| E₀ | {0, 1} | 0 | excluded from the sums |
| E_AP (one anharmonic orbit) | 2, 1/2, −1 | **0** (derived: a Sidon set has no three-term progression) | ≈ 3T̄² ≈ 3q², about 1/q of v·Var |
| E_heavy (only when q = p^{3^s}, s ≥ 1) | ρ = p^i + p^{−i} and anharmonic images | **q^{1/3}(q+1)** (measured exactly at q = 512 and 1331); conjecture: the point count of the curve 1 − x = c·σ(x)·σ⁻¹(x), σ a Frobenius power | 3.7% at q = 512, 5.3% at 1331 |
| generic | the rest | — | **measured: = 3m·q·v·(1 + o(1))**, with Var/(3mq) at 0.992–1.002 for prime q from 677 to 1931 (round 4) |

Two independent confirmations of the generic row:
- An independent Open Math swarm reproduced Var(T) = 3q(1+o(1)) up to q = 1973 with its own code. It flagged its q = 593 row as composite v, an artefact.
- Here: with the heavy lines removed, 0.996 at q = 1331 (round-4 break).

**The rung needs only o(q²/ln q). The generic part sits at 3mq, a margin of about q/(m·ln q).**

### 4.3 The unconditional Jacobi bound, stated for external checking (derived; every term verified numerically)
**Setting.** q a prime power with v = q² + q + 1 prime; G = F_{q³}*/F_q*, cyclic of order v; log: G → Z_v through a generator; χ(y) = e(log y / v). For x ∈ F_{q³}∖F_q put a(x) = log x and b(x) = log(1 − x); both are nonzero.

**Theorem J.**
1. T(ρ) = #{x ∈ F_{q³}∖F_q : b(x) = ρ·a(x)}.
2. Σ_ρ T(ρ)² − (q³−q)²/v = (1/v)·Σ_{λ=1}^{v−1} Σ_{x∉F_q} K_λ(x), with
   K_λ(x) = Σ_{x′∉F_q} e(λ(a(x)b(x′) − a(x′)b(x))/v) = J(χ^{−λb(x)}, χ^{λa(x)}) − (q − 2).
   Here J is the Jacobi sum over F_{q³}, and q − 2 counts x′ ∈ F_q∖{0, 1}, where both characters are 1.
3. |J(χ^{−λb(x)}, χ^{λa(x)})| = q^{3/2} for every λ ≠ 0 and every x ∉ F_q.
4. Hence **Var(T) ≤ (v−1)(q³−q)(q^{3/2} + q − 2)/v² = q^{5/2}(1 + O(q^{−1/2})).**

**Proof.**
- (1): points of the Singer line through 1 and y are 1, y and 1 + cy; put x = −cy, so (y, c) ↔ x is a bijection onto F_{q³}∖F_q.
- (2): orthogonality in λ. The inner sum over x′ is the full Jacobi sum minus its F_q part.
- (3): both characters have order v (prime, λ ≠ 0, a, b ≠ 0 mod v). Their product is trivial only if b ≡ a, that is 1 − x ∈ F_q*·x, that is x ∈ F_q, which is excluded. Jacobi sums of three nontrivial characters on F_Q have modulus √Q (recognised).
- (4): |K| ≤ q^{3/2} + q − 2, summed. ∎

**Numerical verification (`jacobi_identity_check.py`, `jacobi_identity_check.out`).** Separate field construction F_q[t]/(cubic). K_λ(x) is computed for **every** (λ, x) through a 2-D Fourier transform of the (log x′, log(1−x′)) histogram.

| q | v·Var(T) | (1/v)·ΣK | max over all (λ, x) of \| \|J\| − q^{1.5} \| | Var(T) / bound | mean K over (λ, x) |
|---|---|---|---|---|---|
| 5 | 255.4839 | 255.4839 | 7e−15 | 8.24 / 53.1 | 2.20 |
| 17 | 13503.1661 | 13503.1661 | 2e−13 | 43.98 / 1352.6 | 2.77 |
| 41 | 193791.0714 | 193791.0714 | 7e−13 | 112.47 / 12047.1 | 2.82 |

**How this relates to the external swarm's result.** The swarm proved that the *Gauss-sum Fourier expansion in the frequency h* cannot reach the rung: |G|² = q is attained, so the error is q^{1.5} against a main term q. Theorem J is a different expansion. It is two-dimensional, in the (log x, log(1−x)) plane, and its inner sums are *complete Jacobi sums of F_{q³}*. It gives an unconditional power, Var ≤ q^{2.5}, but it also cannot reach the rung by itself: the target q²/ln q is √q·ln q below.

**The open inequality in Jacobi form:** the mean of K_λ(x) over the q⁵ pairs (λ, x) must be o(q/ln q). Termwise each is up to q^{3/2}; measured, the mean is 2.2 → 2.8, tending to 3m.

### 4.4 The composite-v and Baer-subplane frontier (stated; nothing claimed beyond prime v)
The theorem and Theorem J use v prime in three places:
1. Every nonzero difference is a unit, so the ratio ρ = (d₃−d₁)/(d₂−d₁) is defined, and the units act transitively on nonzero residues. This is the round-1 identity behind E₃.
2. g | jv ⟹ g | j in the lattice count.
3. Every nontrivial character of G has order v, which is what makes |J| = q^{3/2} for all λ.

For composite v, all three fail.
- **Differences:** some differences are non-units, and ratios are undefined for them.
- **Square q (derived):** v = (q + √q + 1)(q − √q + 1). The subgroup of order q + √q + 1 is the Singer group of a Baer subplane PG(2, √q). Each line meets a Baer subplane in √q + 1 or 1 points, so D carries heavy collinear arithmetic structure along cosets: sets of size about √q with far more ratio coincidences than a generic √q-subset.
- **Characters:** characters of small order appear, and Jacobi sums with a trivial product character occur.

**Status:** untested here. Because prime v is conjecturally infinite only under Bunyakovsky (§0), a proof of (★) needs composite v. Composite v is also the most likely place for a real obstruction (round-4 break). Note that the "q = 593" artefact the swarm found is exactly a composite-v row run through prime-v code.

---

## 5. Dual flow across the items (structural only)

| Item | Push | Pull | Back-reaction |
|---|---|---|---|
| Fixed-point windows | Halved odd-site density | Forced echo chain 2x, 4x, … | Compound count, dispersion about 3; the exact wall law O_b = min(b, 2·O_A) (0 violations, rounds 2 and 4) |
| Sidon tail | — | The Sidon cap pulls the far tail in | Mass moves into moderate gaps; fades with q (Singer) |
| Third rung | The field shift x ↦ 1 − x | The discrete-logarithm dilation | On the heavy lines a Frobenius conjugate balances the shift (self-reflected back-reaction) |

---

## 6. Open Math run suggestions (Jeromie leads; suggestions only)

1. **The same-dilate control at q = 4096 and 8192**, ℓ up to 20, 4 rinv seeds.
   - Calibration: Singer 2048 real, ℓ = 8: centre P(N = 0) = 1.73e−2, off-centre 2.82e−4, cost ratio 0.496 (`control_S2048.out`).
   - Eye: does the centre's departure from the half-cost model at ℓ ≥ 10 match the dilate null at every q?
2. **Sidon tail ratio at q = 16384** (all images) and a 4-seed dilate null at 8192.
   - Calibration: Singer 8192 real counts 65877 / 12203 / 2017 / 315 / 52 at x = 8…24 (`g0_tails.out`).
   - Eye: pooled real/null at x = 16–20. Singer 0.82 → 0.91 → 0.97 predicts about 0.99; Bose 0.91 → 0.92 → 0.94 predicts 0.95–0.97.
3. **Composite-v eye.** For square q = 16, 25, 49, 64, 81, 121, 256, compute the ratio count over unit differences, and its variance against 3mq. Name every residue class whose count exceeds 3 standard deviations, and test whether they are the Baer-subplane cosets.
   - Calibration (prime v): q = 41 must give Var(T) = 112.47.
4. **Theorem J's mean K at q = 101 and 131** (2-D transform of size v² ≈ 10⁸–3·10⁸).
   - Calibration: q = 41 must give v·Var = 193791.0714 and mean K = 2.815.
   - Eye: does mean K approach 3, and stay o(q/ln q)?

---

## WHAT A BREAKER SHOULD ATTACK FIRST

1. **(★) itself.**
   - Is it the right single inequality? Does the transfer (1 + t)/2 really follow at every t? Check the ceiling and the dependence on L ≈ tq when v/k ≠ q.
   - Is the Bonferroni count of rungs right (2r ≈ e·t)?
   - Is the Bunyakovsky caveat correct and unavoidable for the prime-v route?
2. **Theorem J.** Re-derive the F_q correction q − 2 and the claim that the product character is never trivial. Recompute at a prime power with v prime (q = 8 or 27) with your own field code: my check covers prime q only.
3. **Item 1's control.**
   - The generic centres avoid only period ≤ 4 doubling points. Higher-period points are dense, so a centre could sit near one; check that the off-centre law matches Poisson within Sidon thinning at every centre separately.
   - Check that the half-cost model's 10–20% drift at ℓ ≥ 10 is fully explained by the orbit law (compute the orbit law's centre-window P(N = 0)).
4. **Item 2's failure.** The orbit law, not the dilate null, was the null at 8192. Rerun with a dilate null before concluding that the Singer deficit fades to 3%.
5. **The heavy-line law T = q^{1/3}(q + 1)** rests on two orders. It is conjectured as a curve point count, not proved.

### Files (`/home/claude/bb/false_r5/`)
- Code: `control_same_dilate.py`, `g0_tails.py`, `sidon_tail_fit.py`, `jacobi_identity_check.py`.
- Outputs: `control_S2048.out`, `control_B2048.out`, `g0_tails.out`, `sidon_tail_fit.out`, `jacobi_identity_check.out`.
- Dependencies (read only): `/home/claude/bb/false_r2/break_eye` (dump mode, seed 1); round-4 and round-4-break outputs quoted by file name.
