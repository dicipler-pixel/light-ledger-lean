# Erdős Problem 30 — FALSE side, round 1 build

**Jeromie Beasley** · builder round 1 (false side) · 1 December 2026
Working folder: `/home/claude/bb/false_r1/` (every script named below sits here and carries a `# SCRIPT:` line).

Grades used on every claim:
**derived** (proved here, step by step) · **measured** (computed on real data, finite range) · **recognised** (known result, source named) · **conjecture** (stated, not proved) · **failed this way** (an idea that did not work in one setup, kept with its readings).

Words written in full throughout: "multiplier fixed point" = the point of Z_v left fixed by the multiplier p (see §4); "image" = one dilate uD of the Singer set up to translation; "bubble" = the arc that is cut out of the circle; "walls" = the two marks just outside the bubble.

---

## 0. What this round found, in order of weight

1. **An explanation of the "powers of two make the best rulers" mystery, and of where every record cut sits.** Rokicki and Dogon write on their ruler page: "powers of two greater than 2^10 generate rulers with the largest b(R)" and "We do not yet have an explanation on why powers of two generate better Golomb rulers" (recognised; cube20.org/golomb/indexp2.html). Here: when q = 2^m the Singer set can be translated so that it is closed under doubling; then a mark x that is even is present exactly when x/2 is; so near the doubling fixed point only the odd positions are free, and an empty window there costs half as much (derived, §4.1). Measured consequences, all on real Singer sets: the gap holding the fixed point averages 3.6–3.97 mean gaps for q = 64…1024 against the predicted 4 (2.0 for a prime q, 2.41 for q = 5^3 against the predicted 2.5); the largest gap of an image sits on the fixed point 4–10.5 times more often than chance in characteristic 2; **every record bubble checked (q = 2048 and q = 4096, five records) contains the fixed point**; and the Gumbel law for the fixed-point gap predicts the largest gap at q = 512, 1024, 2048, 4096 within −13% … +5%, where the generic random model misses q = 2048 by 35%.
2. **The certified excess-17 record is this mechanism exactly.** My bubble eye, run blind over all images at q = 2048, returns h(4,118,064) ≥ 2046 (a bubble holding 3 marks), the same N and count as the record in `G_excess` (listed there as "pp 2048"), and the removed bubble contains the doubling fixed point (§3.6, §4.3). At q = 4096 the same eye gives a verified 4091-mark ruler with N = 16,583,410: **h(N) − ⌊√N⌋ = 19, h(N) − √N = 18.73** (Sidon property checked from the definition on all 8,366,095 differences). This lies past the lane's scan range (k ≤ 3999); the Rokicki–Dogon table for k ≥ 4000 could not be fetched (proxy refusal), and their search covers this construction class, so read it as a reproduction that extends the lane's certified records from 17 to 19, **not** as a new world record (§3.6).
3. **Unboundedness of h(N) − √N needs only fixed-length empty windows, not logarithmic ones** (derived, §5.1). The target "some dilate has a gap ≥ c·q·ln q" (S1) is stronger than needed. Refuting the strong form h(N) = √N + O(1) needs only this: for every fixed t, some image has an empty window of length t·q once q is large. By the method of moments that follows from the dilate-averaged j-point correlations being Poisson for each fixed j.
4. **The third rung of that ladder comes down to one explicit exponential sum.** For prime v (derived, identity checked against a direct sweep): the third correlation equals a main term plus a sum built from S(h) = Σ_ρ T(ρ)e(hρ/v), where T(ρ) counts triples of the Singer set sharing a base point, with difference ratio ρ. The Poisson limit at the third rung follows if max_{h≠0}|S(h)| = o(q²). The perfect-difference (Gauss-sum) bound gives only k²√q, which misses by exactly √q. That is wall 14 written as one inequality. **Measured:** max|S(h)| ≈ 6–7·q^{1.5} (square-root cancellation) for q = 41…131. The same Fourier route **fails this way** from the fourth rung on, even with perfect cancellation (§5.4).
5. **T2 (refuting Erdős 30 itself): the honest case points against refutation.** It rests on three findings. First, the exact optima k ≤ 28 cannot tell k^{3/2} from k·ln k: both laws fit with the same error, 7.20 against 7.24 (measured), because ln k/√k is stationary at k = e² ≈ 7.4 (derived). Second, the long-scale deficit of every Singer image is capped by its flat spectrum and runs at 0.67 of the random-set value in 81/81 q (measured). Third, the best cut always happens at t ≤ 32 mean gaps, a logarithmic scale (measured). §7 sets out what would have to happen for T2 to hold.
6. **Owner's direction, "push and pull from both sides, back-reaction, dual flow"** (§6). The two walls are read separately and signed. The back-reaction is read across the phase-turned family, and the two books are put on the weighted next-mark shift. Derived: E_minus + E_plus = (1/4)Σ g⁴ exactly. That makes the books third-order in marks, so they are **not** blind to the dilate. The measured dual flow: around a big gap, a generic Singer image pulls its outside marks in (restoring), while at the characteristic-2 fixed point the doubling echo pushes them out (reinforcing).

---

## 1. Setting and the two transfer formulas

**1.1 (recognised / derived).** q is a prime power, v = q² + q + 1, k = q + 1, and D ⊂ Z_v is a Singer perfect difference set: every nonzero residue is d − d′ for exactly one ordered pair. For every unit u, uD is again a perfect difference set. A Sidon set mod v is Sidon in the integers for any choice of representatives, so any arc of the circle gives a Golomb ruler.

**1.2 Empty bubble (derived; this is the m6 transfer in the record).** Cut an empty arc of length L. Then k marks remain in a ruler of span N = v − L, and
h(N) − √N ≥ k − √(v − L) = ((k)² − v + L)/(k + √(v−L)) = (q + L)/(q + 1 + √(v − L)), using k² − v = q.

**1.3 Bubble with m marks inside — Jeromie's "two in one big bubble" (derived).** Cut the open arc between mark i and mark i+m+1. It holds m marks and has length L_m = x_{i+m+1} − x_i − 1. The other k − m marks form a ruler of span N = v − L_m:

  **h(v − L_m) ≥ k − m, excess E_m = k − m − √(v − L_m).**

First-order reading (derived): √(v − L) = √v − L/(2√v) + O(L²/v^{3/2}) and √v = q + 1/2 + O(1/q), so
E_m = 1/2 + L/(2q) − m + O(L²/q³ + 1/q) — the **weight across the bubble wall is L/(2q) − m**: the bubble pays m for each mark it swallows and earns L/(2q) for its length.
Random-model optimum (derived under a Poisson heuristic, not a theorem): the bubble is worth length t·q at count αt. The best ratio of earning to rarity is max_α (1/2 − α)/(α ln α − α + 1) ≈ 0.627 at α ≈ 0.19, against 0.5 for the empty bubble (α = 0). So allowing marks inside should raise the attainable excess by about 25%. **Measured:** the m achieving the best excess is ≥ 1 in most q (mean m = 1.93, range 0–13; at q = 4096 it is m = 6). The q = 2048 record uses m = 3.

---

## 2. Prior art checked this round (recognised)

| Source | What it says | Bearing |
|---|---|---|
| Banakh, MathOverflow 265085 (read in the lane's SINGER_GAP_LITERATURE.md) | Every (q²+q+1)-cyclic difference set has a gap ≥ q + √q − 1; Problem 2: is gap > C√n possible for every C? (open) | T1 for the Singer route is Banakh's Problem 2 with dilates allowed |
| Shakan, "A large gap in a dilate of a set", arXiv 2004.14828 | For A ⊂ F_p, some dilate dA has a gap ≥ 2p/\|A\| − 2 | For prime v: some image has gap ≥ 2q·(1−o(1)); excess ≈ 1.5, bounded |
| Konyagin–Ruzsa–Schlag, "On uniformly distributed dilates of finite integer sequences" | Largest gap of the best real dilate: ≤ 2N^{−1/2}; sets exist where it is only of order (log N)²/N | The real-dilate analogue; no Singer input |
| Rudnick–Zaharescu, "The distribution of spacings between small powers of a primitive root", Israel J. Math. 120 (2000) | m-level correlations of the first N powers of a primitive root mod p are Poisson when N ≫ p^{1−1/(2m)+ε} | Same flavour (exponent intervals against algebraic sets); their range stops far above our √v regime: the square-root barrier |
| Rokicki–Dogon, cube20.org/golomb | Best known rulers to 40,000 marks; powers of two give the best quality above 2^10, "no explanation yet"; projective cuts use multiplier 2 | §4 offers the explanation |
| Dimitromanolakis 2002 | Rotate-and-cut verification of h(N) > √N | Already in the record (bigger bubble turned in phase) |

Not found in what I read: the doubling-fixed-point mechanism, the fixed-length reduction of Banakh's Problem 2 to Poisson correlations of dilates, the S(h) form of the third correlation. The prior-art check was one batch of searches plus the sources above, so **novelty is not established**. A breaker should search further (§9).

---

## 3. Eyes on the Singer family (measured, all q)

Code: `singer_bubble_eye.c` (builds D from a primitive cubic over GF(q), verifies the perfect difference property from the definition, sweeps every distinct image u·D with u running over the units modulo the multiplier group ⟨p⟩ and reflection, and runs the same sweep on the same number of uniformly random k-subsets). Driver `run_sweep.py`, output `sweep.jsonl` (120 prime powers: all q ≤ 400 plus 23 values to 2187) and `q4096_bubble.json`. Analysis: `analyze_bubble.py`, `effect_sizes.py`, `occupancy_eye.py`.

**3.1 Independent reproduction (measured).** Largest gaps: 72 (q=16), 568 (64), 3,454 (256), 22,134 (1024), **112,664 (4096)**. These are the Open Math values exactly, from independent code (q = 4096: 139,968 images, 58 s).

**3.2 Ratio Γ_max/((v/k) ln k), Singer against random and against the generic Gumbel prediction (v/k)(ln(kM)+γ)/ln k, M = number of images (measured).** Selected rows:

| q | M | Γ_max | Singer | random | generic prediction |
|---|---|---|---|---|---|
| 101 | 1,717 | 1,085 | 2.32 | 2.32 | 2.74 |
| 256 | 720 | 3,454 | 2.43 | 2.09 | 2.29 |
| 512 | 4,864 | 9,968 | 3.12 | 2.88 | 2.45 |
| 1024 | 9,900 | 22,134 | 3.12 | 2.37 | 2.41 |
| 1031 | 150,336 | 20,859 | 2.92 | 2.86 | 2.80 |
| 2048 | 54,498 | 59,724 | **3.82** | 2.63 | 2.51 |
| 2053 | 398,736 | 42,873 | 2.74 | 2.66 | 2.77 |
| 2187 | 105,168 | 46,752 | 2.78 | 2.49 | 2.58 |
| 4096 | 139,968 | 112,664 | **3.31** | 2.51 | 2.49 |

Reading: non-characteristic-2 q sit on the generic random prediction (mean ratio − prediction = −0.25 over 94 non-squares). The "rising ratio 1.58 → 3.31" in the record comes from measuring only powers of two, and powers of two are exactly the anomalous family (§4). It is **not** evidence of a rising law for Singer sets in general. That reading corrects Open Math Part 86's framing.

**3.3 Mean over images of the longest m-bubble, Singer minus random, in mean gaps v/k (measured, `effect_sizes.py`).** Generic q show a small positive bias that shrinks with q: +0.05 (q=101), +0.039 (251), +0.012 (1031), +0.012 (2053), each 2–4 standard errors. Characteristic 2: +0.65 (32), +0.39 (128), +0.15 (512), +0.075 (1024), **+0.108 ± 0.008 (2048)**, +0.053 ± 0.005 (4096). Mean +0.199 over 9 values, against +0.033 over 103 others.

**3.4 Window-count moments (measured, q ≤ 211, every image and every position, L = t·v/k).** The second factorial moment is exactly hypergeometric: ratio 1.0000 in every cell, which is the perfect-difference identity. The third moment runs 0.98–0.999 of hypergeometric and the fourth 0.96–0.99, closing towards 1 as q grows. Singer windows are slightly *less* clustered than random. Vacancy P(N = 0) at t = 6 for non-characteristic-2 q ≤ 211 is 0.77 of random (fewer empty windows at small q). In characteristic 2 it is 1.08–1.48 of random at t = 2–4.

**3.5 Best excess E*(q) = max_m E_m (measured).** Linear fits in ln q: Singer 2.21 ln q − 3.99 (all q ≥ 16), 2.62 ln q − 6.57 (q ≥ 200); random 1.83 ln q − 1.12 and 1.69 ln q − 0.22; empty bubbles only 2.03 ln q − 3.77 (q ≥ 200). Singer beats random in only 14 of 112 q, and the clear wins are powers of two (2048: 16.70 against 10.63; 4096: 18.73 against 14.07). **Reading:** the excess grows like c·ln q with c ≈ 1.7–2.6. That is unbounded (strong form false) and polylogarithmic (Erdős 30 safe) along this family. The slope is **measured, not proved**, and it drifts upward with the lower cut-off, so a breaker should not trust the constant.

**3.6 The record events, read a little before and after (measured).** At q = 4096 the eye gives this excess profile against m (u = 124091 for most m). The real excess k − m − √N, with the floor excess in brackets:

m: 0→14.27(15), 1→16.30(17), 2→16.38(17), **3→17.73(18)**, 4→17.27(18), 5→16.93(17), **6→18.73(19)**, 7→17.97(18), 8→17.92(18), 9→17.86(18), 10→17.16(18), 13→17.32(18), 15→17.22(18), 20→15.14(16), 24→14.39(15).

Extracted and verified (`extract_ruler.py`, every pairwise difference checked distinct):
- q = 2048, m = 3: **2046 marks, length 4,118,063** → h(4,118,064) ≥ 2046, floor excess 17: identical to the lane's excess-17 record.
- q = 4096, m = 6: **4091 marks, length 16,583,409** → floor excess 19, real excess 18.7267 (file `ruler_q4096_m6.txt`).
- q = 4096, m = 3: 4094 marks, length 16,615,955 → floor excess 18. Smaller N with floor excess 18 also appear at m = 7, 8, 9, 10, 13, 15 (N down to 16,522,450).

---

## 4. The multiplier fixed point (the doubling shadow)

**4.1 Odd-part lemma (derived).** Let p be the characteristic, v = q² + q + 1 (so p ∤ v), and let S ⊂ Z_v satisfy pS = S. Write residues as integers in (−v/2, v/2). If x ≠ 0 and p | x, then x ∈ S ⟺ x/p ∈ S. (pS = S and multiplication by p is a bijection, so y ∈ S ⟺ py ∈ S; take y = x/p.) Hence for any interval J ⊂ (−v/2, v/2) around 0:
  S ∩ (J∖{0}) = ∅ ⟺ S ∩ J_{p′} = ∅, with J_{p′} = {x ∈ J∖{0} : p ∤ x}.
(If x ∈ S ∩ J with p | x, divide by p until it no longer divides; the result is in S, in J, and prime to p.)

**4.2 Existence of the invariant translate (derived).** pD = D + s for one shift s, because p is a numerical multiplier of a Singer set (recognised, the multiplier theorem). Put D′ = D − c with (p−1)c ≡ s (mod v). This is solvable whenever gcd(p−1, v) divides s. It was solved in every case run; the script asserts pD′ = D′. Then every image uD′ is p-invariant too, because multipliers commute with dilation.

**4.3 Consequences.**
- *Heuristic rate (derived under a Poisson model of the p-free positions, not a theorem).* An empty window at 0 of length y on one side needs only the (1 − 1/p)·y positions prime to p to be empty, so its probability is about e^{−(1−1/p)y·k/v}. The fixed-point gap is the sum of two independent one-sided waiting lengths, so its mean is 2·(p/(p−1))·(v/k). That is 4 mean gaps for p = 2, 2.5 for p = 5, and → 2 for large p (the size-biased value). Its maximum over M images is about (p/(p−1))(v/k)(ln M + ln ln M + γ).
- *Measured* (`two_walls_eye.py`, `shadow_scan.py`): mean fixed-point gap / (v/k) = 3.59 (q=64), 3.97 (128), 3.83 (256), 3.91 (512), 3.95 (1024), against the predicted 4. For q = 125 (p = 5) it is 2.41 against 2.5; for q = 101 and 521 (prime) it is 2.03 and 1.98 against 2. The two sides are uncorrelated at large q (corr(Y−, Y+) = −0.03 at q = 512 and 1024), as the model says.
- *Measured enrichment:* the largest gap of an image contains or touches the fixed point 4.0×, 4.4×, 5.9×, 7.7×, 10.5× more often than chance at q = 16, 32, 64, 128, 256 (characteristic 2). The factor is 1.3–1.9× in characteristics 3, 5, 7, 17 and 0.83× on average over 49 prime q.
- *Measured prediction of Γ_max for q = 2^m:* 2q(ln M + ln ln M + γ) = 11,476 / 24,571 / 56,820 / 122,060 against the true 9,968 / 22,134 / 59,724 / 112,664 (q = 512, 1024, 2048, 4096). The generic formula gives 39,130 at q = 2048.
- *Measured location of records* (`fixed_point_of_bubble.py`): every bubble checked contains the doubling fixed point. At q = 4096: m = 0 (position 0.50 across), m = 6 (0.63), m = 9 (0.74). At q = 2048: m = 0 (0.08), m = 3 (0.29), and the latter is the excess-17 record.
- *Asymptotic reading (conjecture):* along q = 2^m, Γ_max ≈ 2q·ln(q²/(6m)) → 4 q ln q, against 3 q ln q for generic q (characteristic 3 ties). So powers of two win only by a constant factor. That fits Rokicki–Dogon's "largest b(R) above 2^10". **It does not change the logarithmic order**, so it does not touch T2.

**4.4 First-order proof at the fixed point (derived; equals Shakan for p = 2, so recognised in strength).** Let v be prime and 0 ∉ D′. For an interval J ∋ 0 of length L (excluding 0), the units u with uD′ ∩ J ≠ ∅ form the set ⋃_{d∈D′} d^{−1}J_{p′}, of size ≤ k·|J_{p′}| ≤ k((1−1/p)L + 2). So if k((1−1/p)L + 2) < v − 1, some image has an empty window of length L at 0. Hence Γ_max ≥ (p/(p−1))·(v−1)/k − O(1), which is about 2q for p = 2. For p = 2 this is Shakan's 2v/k − 2 by another road, and it gives excess ≈ 1.5: bounded. Its value is as rung 1 of a ladder whose rung 2 is a **multiplicative** energy (pairs x, y ∈ J_{p′} with y/x ∈ D′/D′). By §4.2, every multiplicative character χ with χ(p) ≠ 1 vanishes on D′ (χ(D′) = χ(pD′) = χ(p)χ(D′)). That is a structural gift no generic window has. Rung 2 is stated, not proved: it needs Σ_{χ≠1, χ(p)=1} |χ(D′)|²|χ(J_{p′})|² ≤ ε·k²|J_{p′}|², which asks for square-root cancellation of short multiplicative character sums of length ≈ q in F_v with v ≈ q². That is beyond Burgess. **Failed this way, not dead.**

---

## 5. T1: refuting h(N) = √N + O(1)

**5.1 Fixed length is enough (derived).** By 1.2, an empty window of length (2C+1)q in some image of some q gives excess ≥ C + o(1). So "for every C some image has an empty (2C+1)q window" implies that h(N) − √N is unbounded. Write N_L(u,a) = |(uD + a) ∩ [0, L)| for (u, a) uniform over units × residues. Suppose that for each fixed j, E[(N_L)_j] → t^j as q → ∞ with L = t·v/k (Poisson factorial moments). Then N_L converges in law to Poisson(t), by the method of moments (Poisson is determined by its moments). So P(N_L = 0) → e^{−t} > 0, and for large q an empty window of length t·v/k exists for every fixed t. **So T1 ⟸ Poisson j-correlations of the dilate-and-translate ensemble, each fixed j.** Only finitely many j are needed for each C, and no logarithmic order is required anywhere. (S1 at c·q·ln q gives more, an excess of c′·ln N, but more than T1 needs.)

**5.2 Collinearity form (derived).** Put w = α^{u^{−1}} (a generator of the Singer group) and P₀ = α^{−u^{−1}a}. Then N_L(u, a) = #{i < L : P₀wⁱ ∈ ℓ}: an orbit segment counted on a line. Averaging over (u, a) averages over generators and over all lines, so
  E[(N_L)_j] = (1/(φ(v)·v)) · Σ_w #{distinct i₁…i_j < L : w^{i₁}, …, w^{i_j} collinear}.
For j = 2 every pair is collinear, so E[(N_L)_2] = L(L−1)/v, exactly hypergeometric: second order is blind (wall 10, made concrete). Multiplying by w^{−i₁}: the j-th correlation counts generators w for which 1, w^{x₂}, …, w^{x_j} lie on one line, over exponent tuples |x_r| < L. For j = 3 this depends only on the ratio ρ = x₃/x₂, and C(ρ) = #{w : 1, w, w^ρ collinear}. Example: C(2) = 0, since 1, w, w² dependent over GF(q) forces w ∈ GF(q). That is the absence of 3-term progressions.

**5.3 Third rung = one exponential sum (derived; identity checked exactly).** Let v be prime. Define T(ρ) = #{distinct d₁, d₂, d₃ ∈ D : d₃ − d₁ = ρ(d₂ − d₁)}, R_L(ρ) = Σ_{y ≡ ρx} w_L(x,y) with w_L(x,y) = #{i ∈ [0,L) : i, i+x, i+y ∈ [0,L)}, and S(h) = Σ_ρ T(ρ)e(hρ/v). Then
  E[(N_L)_3] = (1/((v−1)v)) Σ_ρ T(ρ)R_L(ρ) = k₃L₃/(v²(v−1)) + (1/(v²(v−1))) Σ_{h≠0} S(h)·conj(R̂_L(h)),
where k₃ = k(k−1)(k−2), L₃ = L(L−1)(L−2), and the main term is (v−2)/v times the hypergeometric value. Exact identity checked against a direct sweep over all (u, a) at q = 5, 8, 17 and t = 1, 2 (e.g. 2.9419 = 2.9419; `kloost3.py`).
Writing Σ_{h≠0}|R̂_L(h)| = B·L²·v:
  |E[(N_L)_3]/main − 1| ≤ B·max_{h≠0}|S(h)| / (t·k²).
- Gauss-sum bound (derived): |S(h)| ≤ k(k−1)√q + 2(v−1), from |D̂(s)| = √q. Relative error ≤ B√q/t: **misses by exactly √q**. This is wall 14 written as one inequality.
- **Target (K3):** max_{h≠0}|S(h)| = o(q²) together with B = O(1) (or B = O(log q) with o(q²/log q)). This gives the Poisson third rung.
- **Measured** (prime v, q = 5…131): rms|S| / q^{1.5} = 1.66–1.78 for q ≥ 17 (3.0 at q = 27, 2.8 at q = 8, both prime powers); max|S| / q^{1.5} = 5.8–7.1 (q = 41…131); max|S| / q² falls from 0.96 to 0.62; B = 1.07–1.23 at t = 1, rising slowly (possibly like log q). E3/hypergeometric = 0.990, 0.995, 0.997 at q = 101 and 0.994, 0.997, 0.998 at q = 131 (t = 1, 2, 4).
- Shape of S (derived): S(h) = Σ_{δ≠0} D̂(h/δ)·e(−h·b(δ)/(δ v)) − (v−1)(1 + e(h/v)), where b(δ) is the unique base point with b(δ) + δ ∈ D. The phases of the Gauss sums D̂ enter, so S is not a function of the magnitudes. That is consistent with wall 13 (phase can, magnitude cannot).

**5.4 Higher rungs (derived — failed this way).** For the j-th rung the same expansion gives relative error ≤ 2·max|S_j|/(k²t^{j−2}), where S_j is a sum over v ≈ q² terms, each a product of j−2 Gauss sums of size √q. Even perfect square-root cancellation gives |S_j| ≈ q^{j/2}. That is fine at j = 3, borderline at j = 4, and fails for j ≥ 5. **The sup-norm Fourier route proves at most one rung.** Rungs j ≥ 4 must use the phases of R̂_L, whose mass sits on the multiplicative lines h = x·s with |x| < L and |s_r| < v/L, that is, an average of S_j along phase-turned frequencies. Stated as the next target **(K_j-avg)**, not attempted.

**5.5 Where T1 stands (honest).** Proved: the reduction (5.1), the collinearity form (5.2) and the exact third-rung identity with its sufficient condition (5.3). Measured: every rung behaves as Poisson within 0.2–2% for q ≤ 211, and S(h) shows square-root cancellation. **Not proved:** (K3) and anything beyond it. T1 remains open. This build replaces "third-order joint data at logarithmic order" with "the j-point collinearity of short power tuples, for each fixed j, with one explicit sum at j = 3".

---

## 6. Push and pull from both sides, back-reaction, and the two books (owner's direction)

The owner asked: "do you account for the push and pull from both sides, and what about feedback / back-reaction — there is always a dual flow or nature."

**6.1 Why a signed reading is needed (derived; agrees with the true-side builder).** Every image of a Singer set has the same difference multiset (all nonzero residues once). So any statistic that depends only on differences, including any quadratic form averaged evenly over both walls, is identical across images and cannot pick the best dilate (wall 13). A reading that keeps the walls apart, signed, sees ordered triples of marks: order 3 in marks.

**6.2 The two books on the weighted next-mark shift (derived).** On the circle of k marks with gaps g_i, let H e_i = g_i e_{i+1}: the transport from each mark to the next, weighted by the gap. Then
- [H, H*] is diagonal with entries g_{i−1}² − g_i², so **E_minus = (1/8)‖[H,H*]‖² = (1/8)Σ_i (g_i² − g_{i+1}²)²**: the push difference across each mark, left gap against right gap.
- H² − H*² has entries ±g_i g_{i+1} on the second off-diagonals, so **E_plus = (1/8)‖H² − H*²‖² = (1/4)Σ_i g_i² g_{i+1}²**: the joint weight of adjacent gaps.
- **Fixed budget: E_minus + E_plus = (1/4)Σ_i g_i⁴** (expand (a² − b²)² + 2a²b² = a⁴ + b⁴ and sum cyclically; checked numerically on every image).
Each term involves three consecutive marks: a mark with both its neighbours, which is "a pair inside and a point outside". So the books are third-order and not blind. Atlas mapping (structural only): B184 (two books split a fixed budget), B189 (squared books do not say which end is larger, so the **signed** wall reading is kept separately), B191 (centering matters: the frame is fixed at the multiplier fixed point).

**6.3 Measured (`two_walls_eye.py`, q = 64…1024, all images, against random).**

| q | p | corr(G, outside walls) S / R | outside walls of top-10% gaps, in mean gaps, S / R | Spearman(book share E_minus/budget, G) S / R | fixed-point gap, in mean gaps, S / R |
|---|---|---|---|---|---|
| 101 | 101 | −0.135 / −0.037 | 0.81 / 0.97 | 0.70 / 0.64 | 2.03 / 1.97 |
| 128 | 2 | +0.03 / +0.08 | 0.98 / 0.89 | 0.71 / 0.65 | 3.97 / 2.04 |
| 256 | 2 | +0.14 / −0.04 | **1.25 / 0.89** | 0.68 / 0.63 | 3.83 / 1.98 |
| 331 | 331 | −0.041 / +0.014 | 0.92 / 0.99 | 0.66 / 0.60 | (0 ∈ D′, not defined) |
| 521 | 521 | −0.029 / −0.005 | 0.95 / 0.99 | 0.63 / 0.61 | 1.98 / 1.99 |
| 1024 | 2 | +0.089 / −0.017 | **1.19 / 0.97** | 0.65 / 0.60 | 3.95 / 2.00 |

**The dual flow, as read:**
- *Generic Singer: restoring back-reaction.* Around a big gap the outside marks are pulled in (outside walls 0.81–0.95 of a mean gap, against 0.97–0.99 for random sets; the correlation is negative). Reading (conjecture): the exact pair count forces compensation next to a big hole.
- *Characteristic 2 at the fixed point: reinforcing back-reaction.* The outside walls are pushed out (1.19–1.25 mean gaps). Derived reason: if b is the right wall of the fixed-point gap, then b is odd and 2b, 4b, 8b, … are forced marks (all present in the 200 images checked), while the halved density holds over a wider neighbourhood. The gap's size feeds back into where the next marks must sit. This loop runs through the multiplier orbit, so it is the back-reaction across the phase-turned family.
- *Both walls kept separately:* all fixed-point walls are prime to p (100% in every q checked, as 4.1 requires). The share Y+/(Y−+Y+) has quartiles ≈ 0.25 / 0.50 / 0.75 at large q, the uniform split of two independent equal halves.
- *Books:* the E_minus share ranks the image with the largest gap a little better for Singer than for random sets (Spearman 0.63–0.75 against 0.59–0.65). Much of this is trivial, since G⁴ dominates the budget. **Failed this way as an independent instrument; kept as a reading.**

---

## 7. T2: refuting Erdős 30 itself — the strongest honest case, both ways

**7.1 The case FOR (what would have to be true).**
(derived) Any construction that cuts a modular Sidon set of size ≈ √v has excess ≤ 1/2 + L/(2√v) − m + o(1) (from 1.3). So refutation by cutting needs arcs of length L ≈ v^{1/2+δ} holding at most L/(2√v) − v^{δ/2} marks: a deficit of about half the expected count over polynomially long arcs. The Fourier bound with |D̂| = √q allows deficits up to about √q·log q, so the order N^{1/4}·log N is not excluded by any second-order fact (derived). Refutation needs the Gauss-sum phases along an arithmetic progression of characters (the dilate's low frequencies) to line up over about v^{1/4} terms. That is the precise "phase conspiracy" any refutation via Singer-type sets must exhibit.
The small-k evidence ("(h − √N)/N^{1/4} flat for k ≤ 28") is real but cannot discriminate (7.2).

**7.2 Why the small-k flatness says nothing (derived + measured; `small_k_mechanism.py`).** ln k/√k has derivative zero at k = e² ≈ 7.39 and changes only 13.5% from k = 10 to k = 28 (0.728 → 0.630). So a k·ln k law looks like k^{3/2} on exactly the exact-optimum range. Fit on the 18 exact savings k = 10…28: law A s = 1.310·k^{1.5} (rms 7.20); law B s = 2.623·k ln k − 1.922k (rms 7.24): a tie. Out of sample, against the best-known (lower-bound) savings:

| k | best known s | law A | law B |
|---|---|---|---|
| 89 | 1,143 | 1,100 | 877 |
| 293 | 5,213 | 6,569 | 3,802 |
| 833 | 21,562 | 31,488 | 13,091 |
| 2046 | 68,053 | 121,208 | 36,975 |
| 3999 | 116,357 | 331,209 | 79,297 |

The best-known savings lie between the two laws. They are lower bounds, so law A is not refuted by them. But s/(k ln k) = 2.86, 3.13, 3.85, 4.36, 3.51 matches the mechanism's prediction: Γ_max ≈ (3 to 4)·q ln q (generic random model to the characteristic-2 fixed point), plus about k and bubble gains.

**7.3 The case AGAINST, measured (`deficiency_eye.c`, `analyze_deficiency.py`, 98 q).** For arcs of length L = (q/4)·√2^j up to v/2, the largest deficit over all images:
- Singer's long-scale deficit is **below** the random-set value at the largest L in 81 of 81 q ≥ 64 (mean ratio 0.669). The flat spectrum (all |D̂| = √q) caps the extremes that random sets reach through occasional large Fourier coefficients. Examples: q = 1024 at t = 512 gives 47 against 81; q = 2048 at t = 1024 gives 68 against 120.
- Δ_Singer at the largest L ≈ 0.20–0.33·√q·ln q, the Fourier-bound order, while the half-density cost L/(2√v) ≈ t/2 is in the hundreds there. The best cut is reached at t ≤ 32 mean gaps in every q (median 16): a logarithmic scale.
- The best excess from long arcs never beats the short-bubble excess of §3.5.

**7.4 Verdict (graded).** No mechanism for s_k ≥ k^{1+δ} was found. The one candidate (phase conspiracy, 7.1) is contradicted by every measured deficit, which falls *short* of random. The characteristic-2 mechanism is a constant-factor gain, 4 against 3 in the log coefficient (derived heuristic + measured). The strongest honest statement: **T2 is not supported; the data and the mechanisms point to excess Θ(log N) along all known constructions, i.e. "Erdős 30 true, strong form false."** What would change this: a family of modular Sidon sets of size ≈ √v whose dilates show long-scale deficits growing faster than √(t·log v) — run as the eye in §8 (3).

---

## 8. Run suggestions for Open Math (Jeromie leads; these are suggestions)

1. **q = 8192 (characteristic 2) fixed-point test.** Calibrate first on q = 4096 (Γ_max must be 112,664). Prediction to test: Γ_max(8192) ≈ 2q(ln M + ln ln M + γ), with M = #images ≈ φ(v)/78. The predicted ratio to (v/k) ln k is ≈ 3.6–3.8; generic random predicts ≈ 2.5. Record the bubble profile E_m for m = 0…24 and the position of the fixed point inside each record bubble. Note v > 2^26, so use radix passes of 14 bits. (`singer_bubble_eye.c` needs that one-line change.)
2. **(K3) past q = 131.** Compute max_{h≠0}|S(h)|/q^{1.5} and B for prime v at q = 167, 173, 293, 383 (the remaining prime-v q ≤ 400). The cost is k³ for T and v log v for the FFT. Calibration: rerun q = 89 (max|S|/q^{1.5} = 6.58). The eye: does max|S|/(q^{1.5}·√(log v)) stay flat?
3. **Long-scale deficit in other families.** Run the same deficit eye on Bose–Chowla (v = q² − 1) and Ruzsa sets, to check that the flat-spectrum cap holds there (their spectra are also flat). Any family whose long-scale deficit exceeds random is the T2 signal.
4. **Rokicki–Dogon cross-check.** Compare their k = 4080…4094 lengths with the q = 4096 bubbles here (h(16,583,410) ≥ 4091), and record whether their best rulers for q = 2^m sit on the doubling fixed point.

---

## 9. WHAT A BREAKER SHOULD ATTACK FIRST

1. **Novelty of the fixed-point mechanism (§4).** I searched once and read the Rokicki–Dogon page, which says the reason is unknown. A breaker should search the difference-set and m-sequence literature (multiplier-invariant translates, "fixed by the multiplier", run statistics of binary m-sequences) before anyone calls this new. The mechanism may be folklore.
2. **The independence heuristic behind "rate halves" (4.3) is not proved.** The measured fixed-point gap means (3.59–3.97 against 4) sit below the prediction at every q. The shortfall could be finite-size or a real correction. The Γ_max predictions are off by −13% … +5%, which is not a fit and not a theorem.
3. **The excess-19 ruler (§3.6) is only "new to the lane".** It was certified here from the definition, but Rokicki–Dogon's k ≥ 4000 tables were not reachable (proxy refusal). Do not cite it as a world record.
4. **(K3) and the constant B (5.3).** B rises slowly (1.07 → 1.23 at t = 1 over q = 41…131). If B grows like log q, the condition becomes max|S| = o(q²/log q). It still holds on the measured q^{1.5}, but the claim "B = O(1)" is unproved. The identity is checked only for prime v. The composite-v version needs the non-unit differences handled.
5. **5.1 uses the full ensemble average over (u, a).** A Poisson limit of the average gives P(N=0) → e^{−t} > 0 for the ensemble, hence existence. That step is sound. But the Poisson limit itself is only conjectured beyond j = 2.
6. **The "rising ratio" correction in 3.2.** I claim the record's rising ratio (1.58 → 3.31) is a powers-of-two artefact. A breaker should check that the non-characteristic-2 ratios at large q (2.74–2.92 at q ≈ 1000–2200) are not also slowly rising towards 3. They would be, under the generic model, whose limit is 3.
7. **Random baseline.** The random k-subsets are not Sidon. Some differences between Singer and random (third and fourth moments below hypergeometric; outside walls pulled in) may be "any Sidon set" effects rather than Singer effects. A random-Sidon baseline (greedy or uniform random Sidon sets of the same size) was not built.
8. **The fits in 3.5 and 7.2 are fits.** Slopes drift with the cut-off. The k ≤ 28 tie between k^{1.5} and k ln k is exactly why no conclusion about T2 can come from exact optima. Equally, my "against" verdict rests on constructions, which are lower bounds on h.
9. **The book reading in §6 is mostly trivial.** The Spearman ≈ 0.7 is largely the G⁴ term. The interesting part is the signed wall reading (pull-in for generic q, push-out at the characteristic-2 fixed point). It rests on single runs per q with modest effect sizes at large q; repeat it with seeds and confidence intervals.
10. **Atlas mappings are structural only** (B184, B189, B191 here; B206 for "pair data sees only the first book"; B35 and B79 for "phase when amplitude fails"). No atlas theorem was imported into a proof.

---

### Files

Code: `singer_bubble_eye.c` (+ binaries `singer_bubble_eye`, `singer_bubble_eye_d` dump mode), `deficiency_eye.c`, `run_sweep.py`, `run_def.py`, `analyze_bubble.py`, `effect_sizes.py`, `occupancy_eye.py`, `analyze_deficiency.py`, `kloost3.py`, `multiplier_shadow.py`, `shadow_scan.py`, `fixed_point_of_bubble.py`, `record_2048_check.py`, `extract_ruler.py`, `two_walls_eye.py`, `small_k_mechanism.py`.
Data: `sweep.jsonl`, `q4096_bubble.json`, `q1024.json`, `bubble_summary.json`, `deficiency.jsonl`, `deficiency_summary.json`, `kloost3_out.jsonl`, `shadow_scan.jsonl`, `two_walls.jsonl`, `ruler_q2048_m3.txt`, `ruler_q4096_m6.txt`.
Seeds: the sweep used seed 7 (q ≤ 2187) and q = 4096 used seed 1. The seed fixes the Singer representation, and `extract_ruler.py` needs the same seed to rebuild a ruler from its dilate u.
