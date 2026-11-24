# Cross-links to the three further projects, and three corrections

Links supplied by the author on 23 Nov. Recorded here with what each one changes in this audit.

| work | link | status here |
|---|---|---|
| Yang–Mills — *Retained Geometry and Certified Gauge Cutoffs* | [PDF](https://github.com/dicipler-pixel/yang-mills-lean/blob/e81bbc75f839b8a856afc89d4713b5e2a7e78358/paper/2026-09-08/YANG_MILLS_CONTINUATION.pdf) · [repo](https://github.com/dicipler-pixel/yang-mills-lean/tree/e81bbc75f839b8a856afc89d4713b5e2a7e78358) · [SCHUR_INERTIA_BRIDGE.md](https://github.com/dicipler-pixel/yang-mills-lean/blob/e81bbc75f839b8a856afc89d4713b5e2a7e78358/SCHUR_INERTIA_BRIDGE.md) | read: scope note and Lean boundary |
| Rank-two Coxeter | [repo](https://github.com/dicipler-pixel/coxeter-rank2-lean/tree/5e5bb4af5961e00b9258934abeede9d43abe9b23) · [RankTwoClassification.lean](https://github.com/dicipler-pixel/coxeter-rank2-lean/blob/5e5bb4af5961e00b9258934abeede9d43abe9b23/RankTwoClassification.lean) | read: integral reflection model |
| Two Trees in One Ball v4 | [Zenodo](https://doi.org/10.5281/zenodo.23847114) · [theorem guide](https://github.com/dicipler-pixel/votkp-lean/tree/main/two-trees) | already counted: 159 theorems, no Mathlib, in `votkp-lean/two-trees` |

## 1. Correction: Coxeter and Two Trees cannot be identified as groups

I suggested testing whether the Coxeter group equals the boost group. That is wrong and the reason
is decisive: `RankTwoClassification.lean` works in the **integral reflection model**
`s₁(x,y) = (−x + a y, y)`, `s₂(x,y) = (x, b x − y)`, and proves the Coxeter element has exact period
`3`, `4`, `6` for `a b ≤ 3` — a finite-order element. Two Trees proves the boosts at `ln 5`
generate a **free** group: every non-identity element has infinite order. A finite dihedral group
and a free group are not isomorphic, and a `(2,3,∞)` triangle group has torsion that the free group
does not. Nothing is gained by forcing the identification.

What survives as a real question is **element-level**: does a particular word in the reflections
realise a particular boost, and does its trace/`Γ` agree with the Two Trees formula
(`Γ²` in the Thomas rotation, `ln z` as the boost length)? That is a computable check on a word,
not a group isomorphism, and `RankTwoClassification.lean`'s `step_sq_char` (charpoly
`X² − (ab−2)X + 1`) is the natural bridge object: a rank-two step and a boost both satisfy a
two-term recurrence, with `ab − 2 = 2cos θ` against `2cosh ℓ`.

## 2. Correction: the Yang–Mills certificate is not a family of finite zeta statements

I described B125/B139/B195 as "finite spectral statements once the section is fixed". The scope note
shows why that skips the step. The certificate's object is the coupling **matrix** `B` in
`H = [[A,B],[B†,D]]`; the Schur complement `S(z) = A − z − B R(z) B†` is compared against a matrix
floor `K(z)`, and Loewner order carries a certified positive subspace across. Replacing `B` by a
norm gives only `K_M(z) = A − z − M/(d−z)` with `M ≥ BB†`, which is weaker — the whole point is that
the matrix carries more than its norm.

What is formalizable here is therefore not the zeta ledger but the **inertia transfer**: Loewner
order preserves a certified positive trial subspace and a negative upper-comparison vector, and the
signature identity counts exactly one negative direction. The YM repo already has Lean for these two
steps (`SchurInertiaComparison.lean`, `SchurInertiaCount.lean`); the domains and the physical
`K_res ≤ S(z)` are written, not formalized.

B125 in particular needs three things before any formalization: the operator, the expansion, and the
argument producing `3βR` — a heat-kernel computation, not finite matrix algebra. It stays `[C]`.

## 3. Correction: B126 is the uncoupled case

`Fit.b126_nonneg` **assumes** `P K = K P` and **derives** `P K⁻¹ = K⁻¹ P`. The assumption is not
decoration: `P K = K P` says `K` preserves the retained and discarded sectors separately, so the
coupling block `P K (1−P)` is zero. That is the easy case, and for a spectral projector of `K` it is
automatic. A coupled split need not give a positive form. The register entry is therefore
**closed in the commuting case, open in general**, and the general case is exactly what the
Yang–Mills Schur certificate addresses.

## 4. What this suggests as the next join

Not the zeta questions. The concrete, checkable one is the **Schur-complement thread**, which all
three corpora already contain:

| where | statement |
|---|---|
| Yang–Mills | `SchurInertiaComparison.lean`, `SchurInertiaCount.lean` — Loewner transfer and the negative-direction count |
| this corpus | `LightBridges/Boundary` — the Schur lift with every inverse stated as an equation |
| this corpus | Atlas B48 "the seam is a Schur complement" [derived]; B144 "gluing keeps the resolvent bound when the coupling is small" [theorem] |
| MatterGas / VOTKP | `schur_memory` in `VOTKP/Peel.lean` — the hidden-block memory kernel |

Whether the YM inertia count and the corpus's Schur lift are the same theorem under a dictionary is
a bounded question with a Lean answer, and it would join the fourth paper to the formal core
without touching any interpretive claim.

---

## 5. Outcome of the two joins (second round)

**Join 2 — reflection word vs boost: settled.** The element-level bridge holds through the trace,
not through the groups:

| result | statement | status |
|---|---|---|
| `cosh_log_sqrt` | `2 cosh(½ ln z) = √z + 1/√z` | proved |
| `tanh_log_div_two` | `tanh(½ ln z) = (z−1)/(z+1)` | proved |
| `tanh_sq_of_two_cosh` | `Γ² = 1 − 4/t²` from `Γ = tanh(ℓ/2)`, `t = 2cosh(ℓ/2)` | proved |
| `gamma_sq_of_trace`, `gamma_sq_of_z` | the dictionary, with and without `z` | proved |
| `cosh_log_five`, `irrational_six_div_sqrt_five` | the `ln 5` boost has irrational trace `6/√5` | proved |
| `no_integral_step_conj_log_five_boost` | **no matrix of trace `ab−2` is similar to one of trace `2cosh(½ ln 5)`** | proved |

Consequence: an integral rank-two Coxeter step has `Γ² = ab(ab−4)/(ab−2)²`, rational and vanishing
exactly at the parabolic point `ab = 4`; the `ln 5` boost sits between `ab = 4` and `ab = 5` and is
conjugate to neither. A reflection word realises a boost only after passing to a real parameter.

**Join 1 — Schur: COROLLARY, and the missing lemma is now proved.** The dictionary is exact
once the blocks are swapped so that the eliminated block is `E = D − zI`: with `R = E⁻¹`,
`U = [−RC†; I]`, `J = [0; I]`, the corpus residua give `LU = JZ` and `U†J = 1`, hence
`U†LU = S(z)`. The Yang–Mills certificate is then: corpus restriction + YM's two Loewner sign
transfers + YM's count on `S(z)` + **Haynsworth's inertia additivity** to carry
`sigNeg = 1, radical = 0` from `S(z)` to `H − z`.

Haynsworth was not in Mathlib and is now `Fit.SchurInertia.inertia_add_schur`: for `A` positive
definite and arbitrary real `B, D`,
`sigPos H = sigPos A + sigPos S` and `sigNeg H = sigNeg A + sigNeg S` with `S = D − Bᵀ A⁻¹ B`,
proved from Mathlib's LDU identity plus a weighted-sum-of-squares diagonalisation (checked against
200 random instances). With it, the YM certificate is the corpus restriction plus Haynsworth plus
the glue below — the mathematics of join 1 is closed.

Required beyond the extracts, in the order they bind:

1. ~~Haynsworth~~ — **done** (`Fit.SchurInertia.inertia_add_schur`, `schur_congruence`,
   `schurIsometryEquiv`).
2. The real/complex adapter — `sigNeg` over `ℝ` for a complex Hermitian matrix is *not* the number
   of complex negative eigenvalues, since realification doubles the dimension.
3. Range/line glue: `T` injective of rank `m−1` gives the subspace; a negative trial vector gives
   the line and is nonzero.
4. `MatrixOrder` must be open, or `≤` is read entrywise.
5. Physical inputs: finite cutoff, `D − zI ≻ 0`, the actual `K(z) ≤ S(z) ≤ A_phys − zI` comparisons,
   and the full hidden-space floor.

And the sharp reason none of it is automatic: `A = 1`, `B = D = 0` satisfies every Schur-lift
equation, yet `diag(1,0)` has zero negative directions and a one-dimensional radical. The Schur
identity cannot manufacture a negative direction.

---

## 6. *The Weight Between and the Exit Line* (4 Nov 2026, DOI 10.5281/zenodo.23969285)

The latest paper on the weight and the rate. Its claims, sorted by what this audit can do with
them today.

**Already Lean, or one line from it.**

| paper claim | status here |
|---|---|
| `X_A = C_A − C_A²` for a pure Gaussian (Slater) state | `MatterGas.thermalDefect_projector` + `boundary_projector` — already proved |
| `X_A ≥ 0`, both sides share the positive spectrum | `boundary_posSemidef` gives positivity; the shared spectrum is not formalised |
| the exit line `E(0)E(π) = u²` | `Fit.exit_closed_form` and `exit_lt_critical` — proved |
| its eliminated form `(w²−v²)² = 2u²(w²+v²)` | **`Fit.exit_line_alt_form` — proved this round**. Exact: `E(0)²E(π)² = ((v+w)²−u²)((v−w)²−u²)` and `(a−u²)(b−u²) = u⁴ ⟺ ab = u²(a+b)` |
| `τ̇² ≤ 4gS` | WPMK Thm 8, and the register entry for its biorthogonal form stays open |

**New, and worth formalising.**

1. **`X_A ≤ ¼` — closed, and it was never a gap.** The paper states it for the complex correlation
   matrix, and the corpus's quarter bound is *already complex*: `MatterGas.local_defect_le_quarter`
   (`MatterGas/Boundary.lean:87`) is stated for `Matrix m m ℂ` with `IsHermitian`. The join is two
   lines in `Joins.lean` — `Fit.local_defect_le_quarter_C`, then `Fit.boundary_le_quarter_C` from
   `boundary_le_local_defect`. The earlier note here said the quarter bound was real-only and
   queued the work as S2; that misread the library's statement, and S2 closes with no new
   mathematics.
2. **`4 Tr X_A` bounds the Gaussian mutual information from below, with a sharp constant and no
   upper constant without a spectral margin.** This is the one claim in the paper with real
   mathematical weight that nothing in the corpus covers. The audit's own check of
   `I_G − 4 Tr X_A ≥ 0` (200 random cases, minimum `2.0e-03`) is numerical, not a proof.
3. **The weighted operator `T_R = ½{X + ½, H}_R` and its ladder — now checked, with a repair.** `ε_j = jΔ + iθ`,
   `Δ = 2πK'(k)/K(k)`, `θ = πF(arcsin s | k)/K(k)`. This is the most interesting item in the paper
   and the hardest: the spacing is an elliptic-integral ratio, the same `K'/K` that fixes the
   modular parameter. It connects three things the corpus already has separately — the Ising peel
   ladder (constant step), the opened-chain complex levels (the exit line), and Two Trees'
   `K(k)`-based Schottky threshold. Nothing here is formalised, and Mathlib's elliptic-integral
   library is the limiting factor.

### The ladder, checked

**The two spacings are one formula, but not under the naive complement.** The new paper's
`Δ = 2πK'(k)/K(k)` and the corpus's `Δ = 4πK(ũ)/K'(ũ)` differ by exactly a factor 2 if `ũ` is
taken as the complementary modulus `k' = √(1−k²)` (verified over 200 moduli, max deviation
`2e-12`, and at `k = 1/√2` they are `4π` against `2π`). They agree **exactly** under the
degree-two Landen dictionary

    ũ = (1 − k)/(1 + k),

i.e. `4πK(ũ)/K'(ũ) = 2πK'(k)/K(k)` (verified, max deviation `2.5e-13`).

**The DLMF citation, checked against the source.** `ũ` is the Landen image: DLMF **19.8.11a** is
`k₁ = (1−k′)/(1+k′)`, so applying it to `k′` gives exactly `ũ = (1−k)/(1+k)`; DLMF **19.8.12a** is
`K(k) = (1+k₁)K(k₁)`, and applied at modulus `k′` it gives `K′(k) = (1+ũ)K(ũ)`. Both were verified
numerically here: 19.8.12a holds to 10 digits for `k = 0.1 … 0.98`, and the complement form gives
`2.156516` on both sides at `k = ½`. (A red team suggested this should cite DLMF 19.9 instead; 19.9 is
"Inequalities", so that suggestion is wrong and the citation stands. Also note `ũ′` in some sources
means the label, not the complement — here `ũ` is a modulus in its own right.) Numerically the ladder follows the new formula: relative residuals `≤3.3e-10`
on the PT-SSH chain and `≤2.8e-7` on the corpus Ising chain, while `old(k')/measured = 2` exactly.

So MTOD's undefined `ũ` is a defect with a precise repair: with `ũ = k'` the corpus formula is
wrong by a factor of two against its own data; with `ũ = (1−k)/(1+k)` it is right. Neither
"complementary moduli" nor "irreconcilable formulas" is the correct description.

**The ladder numbers reproduce, with one bound exceeded.** An independent transcription of
Appendix B.1 at all 200 seeded points reproduces 600 levels, 400 pairs, 16 outside, no filtered
levels, 200/200 verdicts, and eigenvector residual `8.3705e-12` against the printed `8.37e-12`.
The spacing maximum comes out `2.42e-8`, which *exceeds* the paper's stated `2e-8`, and the phase
maximum `2.92e-7` stays under the stated `4.21e-7`. The outliers are sensitive to `L`, `N` and
BLAS threading through near-saturated logits, so the spacing bound should be printed with its
`L`, `N` and solver.

**A note on grading.** The paper labels the ladder as *proposed* and gives numerical residuals
(`8e-12` eigenvector, `2e-08` spacing, `4e-07` phase, 200/200 inside-outside). That is `[V]`, not
`[T]`, and the register should keep it that way until the eigvecctor identity is proved rather than
sampled.
