# Erdős 30, the upper bound: the current record and the known techniques

Pulled 30 Nov before any upper-bound swarm, so the record is external rather than the project's summary of
it. Sources: `erdosproblems.com/30` (via the erdős-problems skill), the arXiv abstract page for 2607.01169
(read directly), and zbMATH records for the journal versions. **What I read myself** is marked ✓; what comes
from a zbMATH summary or review is marked accordingly.

## 1. The record, in order

Upper bounds of the form `h(N) ≤ N^{1/2} + c·N^{1/4} + O(1)`; the prize needs `c → 0` (indeed `N^{o(1)}`).

| `c` | who | where | note |
|---|---|---|---|
| `1` | **Erdős–Turán 1941**, independently **Lindström 1969** | classical | both give exactly `N^{1/2}+N^{1/4}+1` ✓ (database) |
| `0.998` | **Balogh–Füredi–Roy 2021** | — | ✓ (database) |
| `< 0.998` | **O'Bryant**, arXiv:2207.07800 → Ukr. Math. J. 76 (2025) 1352–1368 | doi:10.1007/s11253-024-02392-x | ✓ zbMATH record |
| `0.98183` | **Carter–Hunter–O'Bryant 2025** | Acta Math. Hung. 175 (2025) 108–126, doi:10.1007/s10474-024-01499-8 | ✓ zbMATH record; the value quoted as "current record" on erdosproblems.com |
| **`0.94349…`** | **Hou–Zhao 2026**, arXiv:2607.01169v3 (v1 Jul 2026, v3 Sep 2026) | abstract read directly ✓ | "improves the previously published coefficient `0.98183`" |
| **`0.94304`** | **Carter–O'Bryant–Tao 2026**, arXiv:2610.36207, Corollary 1.2 | `k ≤ N^{1/2}+0.94304N^{1/4}+0.44466` **only for `k ≥ 483`** | ✓ read at the PDF; beats Hou–Zhao where it applies |
| `0.945` | **Carter–O'Bryant–Tao 2026**, arXiv:2610.36207, Corollary 1.1 | `|A| ≤ N^{1/2} + 0.945N^{1/4} + 0.447`, all `k` | ✓ read at the PDF |
| `0.9428095` | **this project**, `L1_analytic/` | unpublished; exact replay | a *supplied* certificate, replayed here; see §4 |
| `0.942809048611`* | **Nutz 2026** (27 Nov), optimisation-constants table entry 5a, `n = 4096` member of the same family | starred = minimal verification | **Corrected 1 Dec 2026 (housekeeping, see ERDOS30_MASTER_RECORD_v1 §8):** row added; best listed value |
| `0.943260253` | **[Mad26]**, optimisation-constants table, `m = 32, L = 4` grid | table entry | **Corrected 1 Dec 2026 (housekeeping, see ERDOS30_MASTER_RECORD_v1 §8):** row added; beats this project's self-built `0.9432684` on the same grid |

**The frontier has to be stated with its `k`-range; there is no single number.** For **every** `k`, the best
published coefficient is Hou–Zhao's `0.94349…`; for **`k ≥ 483`** it is Carter–O'Bryant–Tao's `0.94304`
(their Corollary 1.2, from `b_∞ ≤ 1.88607` halved), which is *below* Hou–Zhao. So "the published frontier is
`0.94349`" unqualified is wrong — COT's own introduction calls their result an asymptotic improvement of
Hou–Zhao's `1.887` to `1.88607` in the `b_∞` normalisation. Corrected 30 Nov from a swarm review (m4); the
error was mine, and it matters because a claimed improvement has to name which of the two it beats.
`erdosproblems.com` is stale for both — it still reports `0.98183` as the record, and its status line is
dated 2025-08-31.

**The database can be cited for the statement, the prize, the tag set and the OEIS links; it should not be
cited for the record.**

## 2. Two things the project's board did not have

**(a) Carter–O'Bryant–Tao 2026 state the bound in the project's own language.** Their main result is a
*diameter* bound (zbMATH summary):

$$\operatorname{diam}(\mathcal A) \;\ge\; k^2\Big(\tfrac{1}{1+0.945/\sqrt k} - \tfrac{0.945}{\sqrt k}\Big) - 1,
\qquad\text{in particular}\qquad \operatorname{diam}(\mathcal A) \ge k^2 - 1.89\,k^{3/2},$$

and `diam ≥ k² − 1.88607 k^{3/2}` for `k ≥ 483`. That is exactly the board's saving formulation
`G(k) = k² − s_k` with `s_k ≤ 1.89 k^{3/2}`: **the best known upper bound on the saving is `1.89 k^{3/2}`,
improved to `1.88607 k^{3/2}` for `k ≥ 483`.** The prize is `s_k ≤ k^{1+o(1)}`, so the gap is a factor
`k^{1/2−o(1)}` and no more.

**(b) They also give distributional bounds** on `|a_ℓ − a_1 − (ℓ−1)(a_k−a_1)/(k−1)|` and on
`max_{1≤i<k}(a_{i+1}−a_i)` for `γ`-Golomb rulers with `diam ≤ (k²−bk^{3/2})/γ`. The second is an **upper**
bound on the largest gap of a near-optimal ruler — the mirror image of `S1`, which is a *lower* bound on the
largest gap of a Singer ruler. Nobody in this project has read that bound; it is the one item in the
literature that touches this lane's object from the other side.

Plus a survey that should be read before anything else: **Ruzsa, "Sidon sets from Erdős and Turán to
yesterday", J. Lond. Math. Soc. 114 (2026), doi:10.1112/jlms.70702** ✓ (zbMATH review by J. Rué). Its §3 is
exactly "refinements of the classical Erdős–Turán upper bound and recent progress on the second-order term".

**Tried and blocked, 30 Nov:** the survey is CC BY 4.0 (stated in its zbMATH record) but its only full
text is Wiley's `pdfdirect`, which answers `403`; OpenAlex reports `any_repository_has_fulltext: false`, so
there is no repository copy, and Ruzsa's own publication list stops around 2005. **§3 remains unread.** Do
not cite it as read. Its subject matter is covered by the primary papers this repo already holds (HZ full
text, the COT PDF, zbMATH records for BFR/O'Bryant/CHO), which is what this file is built from.

## 3. The techniques, and where each one stops

1. **Counting with a sliding window (Erdős–Turán / Lindström).** `r(x) = #{(a,b) : a+b = x}` over a window
   of length `m`; `Σr² ≤ m(k+m−1)`; Cauchy–Schwarz over the `N+m−1` attainable sums. Gives `c = 1`. This is
   `A_upper_bounds/report.md` §1 in this repo, with its constants sharpened (`c = 1,2,3` on ranges, `c = 4`
   on intervals, and the integer refinement that buys exact `h(N)` to `h(375) = 23`).
2. **Optimising over a family of test functions** (BFR, O'Bryant, CHO). Choose a weight/window family,
   optimise its parameters, get `c < 1`. **This project proved the uniform-window family is closed**: for
   `B = {0,…,m−1}`, `V ≥ W²/m` with equality only at uniform, so no re-weighting of *that* family improves
   it — the improvement has to come from a genuinely different kernel.
3. **Vector-valued smoothing with boundary weights (Hou–Zhao 2026).** Several discrete smoothing kernels,
   each with boundary weights compensating endpoint effects, combined so the weighted combination satisfies
   finite *covering inequalities*; an 8-component candidate found by numerical optimisation and certified by
   exact rational arithmetic. They also prove that **averaging systems which each satisfy the inequalities
   individually cannot beat the best constituent** — so the only way forward inside the family is a
   *jointly* certified combination, which is what their certificate and this project's are.
4. **Convex programming over diameters (Carter–O'Bryant–Tao 2026).** MSC 2020 lists `90C25`, and the output
   is a diameter bound plus distributional statements — a different formulation from the `N^{1/4}`
   coefficient hunt, and the one that speaks the board's `s_k` language.

## 4. This project's position, stated precisely

* `L1_analytic/` holds an exact replay of a Hou–Zhao-type certificate at `γ = 0.9428094912`, i.e. **below**
  Hou–Zhao's own `0.94349` by `6.8×10⁻⁴`. Provenance: the certificate data was **supplied upstream**
  ("a November certificate supplied upstream (m1 of this run replayed it)"); the theorem is Hou–Zhao's; the
  verification is this project's. So the project does not currently *own* a record — it has verified someone
  else's better certificate.
* **30 Nov: the project now owns a certificate, just not the best one.** Swarm `smx34t3pt` member m8 built,
  from scratch, a 16-kernel system at `m = 32`, `L = 4` with only **129 covering inequalities** and
  `γ ≤ 0.9432684124591 < 0.9434925907` (Hou–Zhao's certified value). I verified it independently from the stored
  boundary matrix in `Fraction` arithmetic: all 129 inequalities hold, minimum exactly `1` at `q = 128`,
  `a = 341/256`, `b = 0.6679687867255725 > 0`. It is worse than `0.9428095`, so it is not a new internal
  best — its value is that the machinery is now demonstrated end to end at a size anyone can audit, by this
  project's own code. [`L1_analytic/small_cert/`](L1_analytic/small_cert/README.md).
* The claimed sharp floor of the entire vector-valued smoothing method is `2√2/3 = 0.9428090416`, from an
  **unrefereed** report (Akwei, quoted second-hand). **30 Nov: this is no longer a mystery number.** The
  certificate is the `n = 512` member of an explicit family — kernels the centred uniform boxes with weights
  `λ_ℓ = 4ℓ³/n⁴`, `m = 2n`, `L = 12` — whose optimum has the closed form `a = (4n²−1)/(3n²)`,
  `S* = 24n − n/3 + 1/(3n)`, `b* = (2n²+1)/(3n²)`, so ~~`a + b = 2`~~ `a + b = 2` up to order `10⁻²³` (**Corrected 1 Dec 2026 (housekeeping, see ERDOS30_MASTER_RECORD_v1 §8):** asymptotic, not exact) and
  `γ² = 8/9 + 2/(9n²) − 1/(9n⁴) → 8/9`. Hence **`2√2/3` is exactly `lim_n γ(n)`**, and `γ² − 8/9 = +8.477e−7`
  at `n = 512` is that formula, not a coincidence. I verified the algebra and re-solved the underlying
  quadratic program independently at `n = 2, 3, 4` (values `47.5`, `71.111…`, `94.75`; the closed form
  matches to 9+ digits). See [`L1_analytic/FLOOR_STRUCTURE.md`](L1_analytic/FLOOR_STRUCTURE.md).
  What is still **not** checked is the floor over the whole class: whether `γ ≥ 2√2/3` for *every* admissible
  system. That is now the single scalar inequality `9(m+2S−2N)P ≥ 8`, and since this family saturates the
  limit from above, **any refutation must change the kernel mixture**. No floor can be an artefact of
  `w ∈ [0,1]`: `w` is real and unbounded in Theorem 2.1. And a single-component reduction is unavailable,
  because `b > 0` is constrained only in total.

## 5. What a swarm must not redo

Closed, with the reason, and none of it should be re-attempted:

* the Erdős–Turán count and its integer refinements (this repo, `A_upper_bounds/`);
* re-weighting the uniform-window family (`V ≥ W²/m`, uniform is the unique optimiser);
* averaging individually-valid smoothing systems (Hou–Zhao's own theorem);
* finite-order moment rungs and the "polynomial-in-`r`" probes (this repo's `L2_instrument`);
* circular/Fourier invariants as a route to `k` (one homometric pair refutes the class);
* anything that only reaches the `N^{1/4}` ceiling — every interval-side instrument in this repo lands there.

## 6. Where the frontier actually is

Three live questions, in decreasing order of how much they could move:

1. **Is `2√2/3` the true floor of the vector-valued smoothing family?** **Half answered 30 Nov**: it is
   exactly `lim_n γ(n)` for an explicit family with closed-form `a(n), b*(n)`, and the certificate is that
   family's `n = 512` optimum. What remains is the floor over the whole class, now the single inequality
   `9(m+2S−2N)P ≥ 8`. Finite-dimensional, decision-relevant, and no longer mysterious.
2. **Can the *diameter* constant `1.88607` be improved** (COT's `s_k ≤ 1.88607k^{3/2}` for `k ≥ 483`)?
   This is the formulation that maps onto the prize, and COT's convex-programming route is new.
3. **COT's upper bound on the largest gap of a near-optimal ruler** — the one literature item that touches
   this project's `S1` object from the opposite side. **Read 30 Nov.** It says two things: their
   Theorem 2.5/Corollary 1.6 (`4k^{3/2}`) is the *weaker* of their two theorems on a cyclically perfect
   ruler, because `diam = v − Γ` turns their *diameter* corollary into `Γ ≤ 1.89k^{3/2} − k + 1`; and the
   constant `4` cannot be improved by a better WT-triple (Theorem 5.5). So the gap lane's ceiling is
   `1.88607k^{3/2}`, not `4k^{3/2}`, and the lane's proved lower bound `q + √q − 1` is `k − 1 + √(k−1) − 1`
   — the room between them is `Θ(k^{3/2})` versus `Θ(k)`, i.e. the lower bound is off by a factor `√k`.
   Compute, not a reading matter any more: [`L2_instrument/lambda/GAP_CEILING.md`](L2_instrument/lambda/GAP_CEILING.md).

*Nothing here implies the prize is near. The best `c` is ~~`0.9435`~~ `0.942809048611` (Nutz 2026, starred; **Corrected 1 Dec 2026 (housekeeping, see ERDOS30_MASTER_RECORD_v1 §8):**) where the prize needs `0`; the best `s_k`
is `1.89k^{3/2}` where the prize needs `k^{1+o(1)}`. The methods are closed at positive constants, and the
honest reading of §4 is that the current family is finished at `2√2/3` if the unrefereed floor holds.*

## 7. What the Carter–O'Bryant–Tao paper actually says (read from the PDF, 34 pp, 26 Oct 2026)

Downloaded and read, because a member quoted it second-hand. The framework is **WT-triples** (Definition
2.1: `υσ α β` with random window/table functions `w,t`, `∫w = 1`, `E[w*~w] ≥ 0`, `E‖t‖² ≤ σ+α`,
`E‖w‖² ≤ β`, `E[w*t] ≥ 1`, and "strong" = both nonnegative).

* **Theorem 2.3** (diameter, any `γ`): `diam(A) ≥ (k²/γ)(1/(1 + (k−γ)k^{−3/2}√(αβ)) − √(αβ)/√k) − 1`, so the
  `N^{1/4}` coefficient is `2√(αβ)`. Lemma 2.2 gives three strong WT-triples: `(1,1,1)`,
  `(3, 1.630563, 0.547610)`, `(10, 0.944814, 0.941259)` — with `2√(αβ) = 2`, `1.88989`, `1.88607`.
* **Corollary 1.1/1.2**: `k ≤ N^{1/2} + 0.945N^{1/4} + 0.447` for all `k`, and
  `k ≤ N^{1/2} + 0.94304N^{1/4} + 0.44466` for `k ≥ 483` — the latter because `1.88607/2 = 0.943035`.
* **Theorem 2.5** (largest gap, not "Theorem 1.6"): for a strong WT-triple and `k ≥ 4(1+υ√(β/(2(α+υ))))²`,
  `max_i (a_{i+1}−a_i) ≤ (√(8β(α+υ)) − b)k^{3/2}/γ + 2`. **Corollary 1.6** is the `(1,1,1)` case: `(4−b)k^{3/2}/γ+2`
  for `k ≥ max{9, 2γ+2}`. The authors note the constant 4 can be "slightly improved" (they compute 1.954 at
  `b = 2` versus the theorem's 2) and that **Conjecture 4.1** would give a `√2` saving.
* **Theorem 5.5**: `(α+2υ)β ≥ 3` and `(α+υ)β ≥ 2`, both tight, whence `√(8β(α+υ)) ≥ 4` — so **Corollary 1.6
  cannot be improved by a better WT-triple than `(1,1,1)`.** That is a proved no-go inside their family, and it
  is what m1 re-derived; credit Theorem 5.5.
* **Theorem 5.4**: `αβ > 1/2`, so `2√(αβ) > √2` — the framework provably cannot give `b_∞ = 0`.
* **Conjecture 5.2/5.3**: every WT-triple has `2√(αβ) ≳ 1.886`, and the authors write that "obtaining
  significantly better bounds on the diameter of Sidon sets must probably be done by another method".

**Why this matters for this project.** `2√(αβ)` is the same quantity as Hou–Zhao's `γ` (both are the
`N^{1/4}` coefficient), the two frameworks reach the same value `≈ 0.9430–0.9435`, and the authors *conjecture*
their family floors at `1.886/2 = 0.943`. So the independent literature expectation is that this whole
direction bottoms out near **0.943**, not at the project's claimed `2√2/3 = 0.9428`. The project's floor claim
is therefore not just unverified — it is *below* what the paper's own conjecture suggests is reachable, which
makes the swarm's Target A sharper: a certified system below `0.943` would contradict Conjecture 5.3, and
settling the floor near `0.9428` would extend that conjecture.

**And the bridge, corrected.** Since `diam = v − Γ` for the cut circle, `s_k = k² − G(k) ≥ Γ + k − 1` (not
`Γ + k − 2`: `q = 2` gives `Γ = 4`, `s_3 = 6 = 4+3−1`). Fixed in `BOARD.md`, `STATE.md` §20 and
`SINGER_GAP_LITERATURE.md`, all three of which carried the short form. So `Γ ≥ c q ln q` gives
`s_k ≥ c k ln k + k − 1`, and the gap between the two literatures' `4k^{3/2}` (largest gap, COT) and
`1.886k^{3/2}` (diameter, COT) is a factor `2.12` — the largest-gap statement is the weaker of the two.

**One more thing in their text, which is a named open problem and was not in our record.** The remark
after Corollary 1.6, quoted verbatim:

> "In the case of Sidon sets (that is, `γ = 1`), Cilleruelo [8] gave a result of this form without an
> explicit constant, and later [9] claimed the stronger bound `max_{1≤ℓ<k}(a_{ℓ+1}−a_ℓ) ≤ (2√2 − b)k^{3/2}
> + O(k)` with an incorrect proof. We suspect that the latter result is still true, and that a variant of
> our argument could extend that result to `γ`-Golomb rulers."

So the largest-gap constant has three values in play: **`4` proved** (COT Cor 1.6, tight inside their WT
framework by Theorem 5.5), **`2√2 ≈ 2.828` claimed with a faulty proof** (Cilleruelo) and **`√2`
conjectural or better**. *(Corrected 30 Nov: an earlier version of this paragraph derived `√2` by
"imposing the Singer self-consistency" on Cilleruelo's `(2√2 − b)k^{3/2}`. That substitution is invalid — a
bound of the form `max gap ≤ (c−b)k^{3/2}` restricts the **linear** gaps of the ruler it is applied to, and on
a circle the largest gap `Γ` is the complement of the cut, not one of them. Cutting at a different gap `g₀`
to make `Γ` linear forces `b = (k−1+g₀)/k^{3/2} ≥ k^{−1/2}`, so the honest forms are `2√2k^{3/2} − k + O(1)`
and `4k^{3/2} − k + 2` respectively. Both are **worse** than the proved diameter constant `1.88607`, so the
largest-gap lane is not the route to improving a Singer-set gap bound. See
[`L2_instrument/lambda/GAP_CEILING.md`](L2_instrument/lambda/GAP_CEILING.md) §2c–d, where the same error is
corrected.)*

What does bound a Singer image's largest gap is the **diameter** theorem, read through `diam = v − Γ`:
`Γ ≤ 1.89k^{3/2} − k + 1` for every `k`, `1.88607k^{3/2} − k + 1` for `k ≥ 483`. That beats the Fejér cap
from `q = 97`, and **30 Nov it was improved in the sixth digit**: a certified strong WT-triple with
`4αβ = 3.5572360752 < 1.88607²` and `k₀ = 482.35` gives `b = 1.8860636456` (safe bound `1.886063646`), so `Γ ≤ 1.886064k^{3/2} − k + 1` —
see §9. The Delsarte LP showing that no nonneg positive-definite test function can get below `2` is in
[`L2_instrument/lambda/GAP_CEILING.md`](L2_instrument/lambda/GAP_CEILING.md) §3.

**Two different `2√2` in this project, not to be conflated.** `2√2/3 = 0.9428090…` is the smoothing floor
of the `N^{1/4}` lane (§4, §8). `2√2 = 2.8284…` is Cilleruelo's largest-gap constant. They share an
irrational and nothing else; §8's exact-rational rule is about the first.

## 8. Standing constraint from the owner (30 Nov)

> **Exact rational certification is MANDATORY for any quantitative claim below `2√2/3 = 0.9428090416`.**

Why it is not pedantry: the project's own certificate sits `4.5×10⁻⁷` above that value, so any claim of a
system below it turns on digits far below floating-point verification. Every such claim must come with the
covering inequalities checked in exact integer/rational arithmetic and a replayable checker; a float-based
claim of `γ < 2√2/3` is not evidence and will be rejected. The same discipline applies to `γ < 0.94349`
(beating Hou–Zhao) and to `s_k < 1.88607 k^{3/2}` (beating Carter–O'Bryant–Tao).

## 9. `1.88607` improved in the sixth digit — certified exactly (30 Nov)

Swarm `smx34t3pt`, member m6, reconstructed COT's WT-triple programme from their TeX source and their
repository, then produced an explicit **strong WT-triple** that beats their reported constant. This is the
one claim in the tree today that crosses the standing exact-rational bar (`§8`), so it was checked here line
by line with my own code (`.scratch/fejopt/wt_check.py`, `fractions.Fraction` only, no float in any
decision):

| what | value |
|---|---|
| triple | `υ = 10`, `σ = 20`, `N = 400` cells of width `δ = 1/40`, `K = 6` components |
| `Σ p_i`, all `p_i ≥ 0` | `1` exactly ✓ |
| `∫ w_i` for every atom | `1` exactly ✓ |
| covering `A_j ≥ 1`, `j = 0…2N` | **401 of 401 hold**, `min_j A_j = 1` exactly at `j = 400`, `max = 1.00000665` ✓ |
| `α = E‖t‖² − σ` | `50234576754247504316529354519845591573 / 53169119831396634916152282411213783040 = 0.9448073790490648` ✓ |
| `β = E‖w‖²` | `25022972320260410486492464050205542203 / 26584559915698317458076141205606891520 = 0.9412596033039545` ✓ |
| `4αβ` | `3.5572360752094867` **<** `1.88607² = 3.5572600449` (margin `2.40×10⁻⁵`) ✓ |
| `b = 2√(αβ)` | `1.8860636456 < 1.88607` |
| `k₀ = 4(1+υ√(β/α))²` | `482.348 ≤ 483` ✓ |

**What it gives.** With COT's diameter theorem (their `thm:motivation`), every `γ`-Golomb ruler with
`k ≥ max{483, γ+1}` satisfies

$$\operatorname{diam}(A)\ \ge\ \frac{k^2}{\gamma}\Big(\frac{1}{1+c\,(k-\gamma)k^{-3/2}}-\frac{c}{\sqrt k}\Big)-1
\ \ge\ \frac{k^2}{\gamma}-1.886064\,\frac{k^{3/2}}{\gamma},\qquad c = 0.943032,$$

i.e. the constant improves `1.88607 → 1.8860636` (safe rounded form `1.886064`), and for Sidon sets
`k ≤ √N + 0.943032\,N^{1/4} + 0.44466` against COT's `0.94304`. **The gain is `6.4×10⁻⁶`.**

**What it is and is not.** It is a genuine improvement of a published constant, exact and replayable, and it
refutes the optimality of COT's own triple inside their discretisation. It is *not* a step toward the prize:
the improvement is in the sixth digit, and m6's own reconstruction reproduces COT's point as a fixed point of
their biconvex scheme (`1.886067719637` for their `N = 200` data, which is what `1.88607` rounds), so the
whole gain comes from refining `N = 200 → 400` and exactifying. Their Conjecture (`2√(αβ) ≳ 1.886` for every
WT-triple) is untouched — m6's value sits *above* it. Nor is there a lower bound: COT's proved floor for
`b*` is `√2`, and nothing here improves it.

**Record-keeping.** The certificate is `.ultramath/smx34t3pt/m6/cert_400.json` — a scratch path, so it is
not durable. To keep it, the tables must be lifted into `results/`; I have not done that, and until it is
done the claim rests on a file under `.ultramath/`, which this project's rules do not treat as a durable
artefact. ~~**Action for the next session: copy `cert_400.json` and `verify_cert.py` into
`results/erdos30/L1_analytic/` and re-run there.**~~ **Corrected 1 Dec 2026 (housekeeping, see ERDOS30_MASTER_RECORD_v1 §8):** done: `L1_analytic/cot_wt/cert_400.json` with `verify_cert.py` and `check_wt_independent.py`.
