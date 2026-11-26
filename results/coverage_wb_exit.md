# Coverage — *The Weight Between and the Exit Line* v4, theorem by theorem

A sweep of every numbered statement in the paper — **eighteen** of them (Theorem, Proposition,
Lemma, the *domain of the phase* lemma, and *Measured statement* 5.3, which an earlier version of this
sweep omitted). The earlier claim of completeness was false twice over: the table had sixteen rows, and
Statement 5.3's evidence had been filed under Thm 5.4. **v4 then added the domain lemma**, which the
seventeen-row table did not have; it is row 15 below. "Checked" means verified here or machine-checked;
"improved" means true but with a better statement available.

| # | statement | status | evidence |
|---|---|---|---|
| Prop 2.1 | `Γ = tanh(ε/2) = 1 − 2ν`, `ν(1−ν) = (1−Γ²)/4`, and for real `ν` the window `ν ∈ [δ,1−δ] ⇔ \|Γ\| ≤ 1−2δ` | **checked, Lean — all three parts now named** | `smithPower_eq_normSq`, `tanh_log_div_two`, `MatterGas.square_offset_identity` |
| Thm 2.2 | `\|Γ\|<1 ⟺ Re z>0` | **checked, Lean** | `gamma_norm_lt_one_iff` (all `z ≠ −1`, `z=0` included) |
| Thm 3.1 | `X_A ≥ 0`, `X_A ≤ ¼`, `X_A = C_A − C_A²` for Slater; *as printed*, item 1 also claimed "and this needs no Hermiticity" | **checked, Lean — the false clause has been repaired** (edit 07, commit 609ea34: the applied text now says the off-diagonal product, `Y_A = BE`, not `B_CB_C^*`) | `MatterGas.boundary_posSemidef`, `Fit.boundary_le_quarter_C` and `MatterGas.thermalDefect_projector` cover the Hermitian case, which is the theorem's hypothesis (the first and third live in the *paper's* Lean, the second in this repository's; see [`exit_v4_pass.md`](exit_v4_pass.md) §3 for both builds). But item 1's parenthetical *"and this needs no Hermiticity"* is **false**: with `C = [[2,1],[−2,−1]]` (idempotent, non-Hermitian) the printed split asserts `−2 = 1`. The correct object is `Y_A = B_C E_C`, as Thm 4.1 already uses — **repair 7**. The paper's *own* Lean has both halves: `MatterGas.block_defect_identity` assumes `C.IsHermitian`, and `VOTKP.MatterDisk.idempotent_cross` proves `B*E = A − A*A` from `C² = C` alone, with no Hermiticity — the sentence item 1 should print |
| Thm 3.2 | stability `‖X_A(C) − X_A(C̃)‖ ≤ δ`, counts shift by `δ` | **checked by hand** | needs `‖B‖ ≤ ½`, which is Thm 3.1's quarter bound at norm level; then `‖BB*−B̃B̃*‖ ≤ (‖B‖+‖B̃‖)‖B−B̃‖ ≤ δ` and Weyl |
| Thm 3.3 | `X_A ≤ F_A ≤ X_A + ηI`, `η = ‖C−C²‖` | **checked by hand** | the block identity: `F_A = X_A + (C−C²)_AA` with `0 ⪯ (C−C²)_AA ⪯ ηI` |
| Prop 3.4 | `\|Γ_b(λ) − Γ_b(λ̃)\| ≤ 2√\|λ−λ̃\|`, and `(2/g)\|λ−λ̃\|` when both radii are at least `g` | **checked by hand — corrected 23 Nov** | `Γ_b = √(1−4λ)` on the attained `λ`. The `√` form is `\|√a−√b\| ≤ √\|a−b\|` with `a = 1−4λ`; the linear form is `\|√a−√b\| = \|a−b\|/(√a+√b) ≤ (2/g)\|λ−λ̃\|` when `√a, √b ≥ g`. **There is no global 2-Lipschitz bound** — `λ: 0 → ¼` gives `\|ΔΓ\| = 1` against `2\|Δλ\| = ½` — so the paper's `√` is necessary, not slack. An earlier version of this row said `Γ_b = \|1−2λ\|` and claimed 2-Lipschitz; both were wrong |
| Prop 3.5 | `P_A = [[A, √(A−A²)],[√(A−A²), I−A]]` is a projector with `X_A = A−A²` | **checked by hand** | multiply out: `A²+(A−A²)=A`, `A√+√(I−A)=√`, `(A−A²)+(I−A)² = I−A`; the disconnected `A ⊕ (I−A)` gives the same block with `X_A = 0` |
| Prop 3.6 | `Var(N_A) = Tr F_A`, `Cov(N_A,N_B) = −Tr X_A`, and `Var(N_A) = Tr X_A` on a pure Slater state | **checked by hand** | Wick: `Cov(n_i,n_j) = δ_ij C_ii − \|C_ij\|²`; summing over `A×A` gives `Tr(C_A−C_A²)`, over `A×B` gives `−‖C_AB‖²` |
| Thm 3.7 | `4 Tr X_A ≤ I_G`, sharp; `I_G ≤ Tr X_A/(δ(1−δ))` with a margin | **improved** | true; on **pure** states `I_G ≥ 8 ln 2 · Tr X_A = 5.545 Tr X_A` — see `edits/06` |
| Thm 3.8 | `τ̇² ≤ 4gS`, equality off-diagonal, `g = ‖PH(1−P)‖²` | **checked by exact proof and numerics; Lean for the one-mode case only** | Exact proof of `τ̇ = ⟨Ṗ,T⟩`, `‖T‖² = 2S` and `R = cos²∠(Ṗ,T)` in [`saturation_hunt.md`](saturation_hunt.md), checked to `2.3e-12` on 1,559 random instances ([`scripts/sat_converse.py`](scripts/sat_converse.py) §5). **Lean**: the one-mode case (`m = 1`) since WPMK's `offset_gap_identity` / `offset_gap_nonneg` / `one_mode_speed` (in WPMK's own `lean/Memory.lean`, lines 49, 56, 65), restated in the paper's symbols as `Fit.RedTeam.thm38_one_mode` in [`formal/Thm38_one_mode.lean`](formal/Thm38_one_mode.lean). **Not** in Lean: the general step `‖T‖² = 2S` and the squared-cosine form. An earlier row said "checked, Lean + proof" citing `Fit.b126_nonneg`, which is a different statement; the row after that said "not in Lean", which understated the one-mode case |
| Prop 3.9 | the two preparations saturate with opposite signs | **checked exactly; the converse is closed off** | `τ± = ∓2 artanh(sin 2ωt)`, `τ̇²/(4gS) = 1` to `1e-16`. With the Hamiltonian free the same four data give `R = sin²φ ∈ [0,1]`. With `H` fixed, the data determine `R` exactly when the data-fibre carries a single value — transverse `H` (where `R = s_y²/((1−s_z²)(s_y²+s_z²))` and saturation is `ν = ½` or `⟨σ_x⟩ = 0`), `ν = ½` (`R = (g−v_z²)/g` for any `H`), maximal coupling `g = ‖v‖²`, or a fibre with one admissible branch. They do **not** in general: `σ_x+σ_z` at `ν = ¾` gives `44/93` against `4/31`, yet the same `H` at `g = 1` gives `R = 2/3` for both fibre states, so the direction of `H` alone decides nothing; at `n ≥ 3` failure is generic but not universal (transverse `H` at `ν = ¼` gives `R = (4g−‖χ‖²)/(3g)`). All statements need `g > 0`, `0 < ν < 1`, `H` Hermitian, pure state |
| Thm 4.1 | biorthogonal idempotent survives opening: `Y_A = C_A - C_A^2` | **checked; the range of `lambda` is by construction, not by sampling** | the block identity holds with `C^2 = C` and no Hermiticity. **Range, proved in three lines**: for any multiset `lambda_1...lambda_m` choose `nu_j` with `nu_j(1-nu_j) = lambda_j` (always solvable over C), put `A = diag(nu_j)`; then `C(A) = [[A,I],[A-A^2,I-A]]` is idempotent and `Y_A = A-A^2 = diag(lambda_j)`. So every multiset with any prescribed multiplicities is attained. `scripts/nn_census.py` **illustrates** this on random `A` for `m <= 4` (`\|\|C^2-C\|\| <= 1.9e-14`, `spec(Y_A)` matching to `5.0e-14`) and is where the corpus's `nu = 2` witness lives -- an illustration of the construction, not its argument |
| Prop 4.2 | `K(k) = 1 + u²/E²`, `⟨K⟩ = 2 ⟺ E(0)E(π) = u²` | **checked + Lean** | `exit_closed_form`, `exit_line_alt_form`, and the 4000-point band average to machine zero |
| Lemma 5.1 | `E_0, E_π` substitution | **checked** | the algebra behind `exit_line_alt_form` |
| Thm 5.2 | `[P,T]=0` for `T = half{X+half,H}` **with nearest-cell hopping**, and `[C_R,T_R]=0` entrywise | **holds off normality -- by algebra, not by a tolerance** | `[P,T] = (i/2)[P,h'] - i h P'`, and `[P,h] = 0` because `P = half(I - h/E)` with `h^2 = E^2 I` and scalar `E`; differentiating kills the first term. `H^T = H` is unused. `scripts/nn_ladder_symbolic.py` re-checks the identity symbolically at sampled moduli with assertions, not tolerances; a finite-difference check of the same identity returns `5e-9`, which is the step size rather than an error in the identity. A finite open chain is *not* a check -- its commutator carries a boundary term |
| **Domain lemma** (§5.3, new in v4) | `s = uw/(w²−v′²) ∈ (0,1)`, and `s → 1` at `u → w−v` | **checked line by line, and it is complete** | `v′(u) = (E₀−E_π)/2` gives `dv′/du = (u/2)(1/E_π − 1/E₀) > 0` since `E_π < E₀`; as `u↑w−v`, `E_π→0`, `E₀→2√(vw)`, so `v′→√(vw)` and hence `v′² < vw` in the open gapped region; then `w²−v′² > w(w−v) > wu > 0` and `0 < s < 1`. The `v=0` case is separate and correct (`v′=0`, `s=u/w<1` since `u<w`). Every step is used; nothing is asserted by sampling. This row was missing from the table because the table predates v4 |
| **Statement 5.3** | the edge ladder: one phase, one crossing (`θ = π/2` on `E₀E_π = u²`) | **reproduced numerically** | 200/200 points, eigenvector residual `8.3705e-12`, spacing max `2.22–2.42e-8`, phase `6.59e-7` — all three under the printed figures after `edits/04` was applied (abstract: `8.4e-12` in the reference run, `2.5e-8`, `7e-7`; both maxima declared protocol values) |
| Thm 5.4 | (a) the conditional ladder; (b) `θ = π/2` exactly on the Petermann line; (c) the exact dimer limit | **`[T]` — proof checked line by line and correct** | (b) was audited and **passed**: with the paper's own `r = √(E₀E_π)` and its own roots `w²`, `v²`, the quadratic is `(x−w²)(x−v²)`, `w² − v′² = ½(u²+r²+D)`, `F(D)F(−D) = W r²u²(W+r)²(W−r)(u²−r²)`, and the converse closes on `u² = r²` ([`scripts/exit_v4_thm54_check.py`](scripts/exit_v4_thm54_check.py)). The earlier entry here claimed a spurious `u²` and a broken arithmetic: it substituted `r := E₀E_π` and the roots `w′²`, `v′²`. That finding is withdrawn in [`formal/FAILURES.md`](formal/FAILURES.md) A9 and [`edits/08`](edits/08_thm54_quadratic.md) |

## What the sweep adds

Three things the earlier passes had not produced:

0. **Sections 5–6 do not use the failed step.** No `4gS`, no `S =`, no `τ̇` appears in them; the exit
   ladder is independent of the identity that breaks in A1 (`nonnormal_speed_limit.md`, "What this
   does not touch").
1. **Thm 3.2's hidden dependency.** Its proof is only valid because `‖B‖ ≤ ½` for a positive
   contraction, which is the quarter bound of Thm 3.1 at operator-norm level. Stated without that,
   `‖BB* − B̃B̃*‖ ≤ (‖B‖+‖B̃‖)‖B−B̃‖ ≤ δ` would need `‖B‖+‖B̃‖ ≤ 1` and would look like an error.
   It is not — but the paper should say where `½` comes from, because that is the step a referee
   will query.
2. **Prop 3.4's `√` is necessary — and this audit had it wrong.** An earlier version of this row
   claimed that on a positive contraction the coordinate is `2`-Lipschitz and that the paper's `√`
   was only needed off the normal locus. Both claims are false: `λ ↦ √(1−4λ)` has unbounded
   derivative at `λ = ¼`, and `λ: 0 → ¼` gives `|ΔΓ| = 1` against `2|Δλ| = ½`. The paper's
   `√`-Hölder form is the sharp global statement and the linear form needs the margin `g`, exactly as
   printed. Withdrawn, and the row above corrected.
3. **Prop 3.9 admits a characterisation it does not state.** For a fixed two-level
   `H = v·σ` the ratio is `R = (v_x s_y − v_y s_x)²/(g(1−s_z²))`; for transverse `v` this reduces to
   `R = s_y²/((1−s_z²)(s_y²+s_z²))`, so the bound is saturated exactly when `ν = ½` or
   `⟨σ_x⟩ = 0`. The exhibit then sits at `ν = ½` instead of looking curated — and the general formula
   also shows why a component along *each* axis (oblique, neither transverse nor purely longitudinal) is what breaks the fix — note `v = (0,0,q)` has a component along the measurement axis and is purely longitudinal, and there `R = 0` is determined.
4. **Prop 3.5 is the paper's sharpest example and deserves the abstract.** A single positive
   contraction `A` extends to a projector with `X_A = A − A²` and to a disconnected state with
   `X_A = 0` — the same local block, the empty and the full weight. That is the cleanest
   demonstration that the one-body record does not determine the cross weight, and it is two
   lines of block multiplication.

## The honest bottom line

Every numbered statement in this paper is **true as a theorem**, but one carries a false clause and
that is enough to count as printed: Thm 3.1(1)'s *"and this needs no Hermiticity"* fails on the
corpus's own oblique idempotent (`−2 = 1`), and the object that makes it true is `Y_A = B_C E_C`,
which Thm 4.1 already uses. That is the seventh repair. Three printed numbers were too tight (`2e-8` and
`1.7e-8` against observed maxima of `2.22e-8` and `2.42e-8`; and the abstract's "below `8e-12`" against
`8.3705e-12`) — `edits/04` is now applied, so the abstract prints `8.4e-12` in the reference run and the
spacing and phase as protocol values, `2.5e-8` and `7e-7` — one constant is sharp only in the class it was proved
for (`4` mixed, `8 ln 2` pure), and one sentence reads stronger than its proof ("two preparations
… saturate": the four data fix the ratio only for a **two-level** system with Hermitian `H` transverse **or
purely longitudinal** (at `n ≥ 3` even transverse `H` does not determine it: two states with
`ν = 0.50007` and `0.50002` at the same `g` give `R = 1` against `0`) — free `H` gives
`R` from 0 to 1, an *oblique* fixed `H` (`σ_x+σ_z`) gives `44/93` against `4/31`, and `n = 4` gives `176/651`
against `16/217`). Nothing was withdrawn; the first version of this bottom line said "nothing is
false", and the red team found the clause that made it untrue.
