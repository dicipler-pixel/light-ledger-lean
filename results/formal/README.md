# The formal side of the fit audit

What is machine-checked in this corpus, what was added here, and what will not go through yet.

## The three libraries, all recompiled on one toolchain

| library | paper | theorems | negative controls | status here |
|---|---|---:|---:|---|
| `light-ledger-lean` (this repo) | *Light Keeps the Ledger* 7.2 | **122** | 6 | all 13 modules compile, 6/6 controls rejected |
| `MatterGas` | *Matter / Gases / VOTKP* reproduction | **34** | 5 | all 5 modules compile, 5/5 rejected |
| `votkp-lean` | *VOTKP* v2.9 | **140** | 15 | all 15 modules compile, 15/15 rejected |
| | **total** | **296** | **26** | Lean 4.35.0 + the VM's Mathlib |

Pinned toolchains differ (`v4.33.0`, `v4.34.1`, `v4.34.1`) and none matches the VM's `v4.35.0`;
all three still compile, so the split is a policy choice, not an obstacle. There is no `lake`
build here — `/opt/mathlib` is root-owned — so every file is checked with `lean file.lean` and the
`LEAN_PATH` below.

## The Erdős 30 gap lane (added 30 Nov 2026)

Three files, `SingerSelection.lean`, `SingerFourier.lean` and `SingerFibre.lean`, formalise the two
load-bearing steps of the gap lane's strict-improvement argument and the finite combinatorics behind Singer
applicability. They import only `Mathlib`. See §6 of [`VERIFICATION_LOG.md`](VERIFICATION_LOG.md) for what each
pins down and what it explicitly leaves on paper, and
[`../erdos30/L2_instrument/lambda/SWARM_smx3fol7a.md`](../erdos30/L2_instrument/lambda/SWARM_smx3fol7a.md) for
the mathematics and the three routes that were closed.

| file | the theorem that carries the weight |
|---|---|
| `SingerSelection.lean` | `eq_base_of_mass_mean_of_density_le_one` (equality case), `block_law_eq_base`, `first_law_eq_base` |
| `SingerFourier.lean` | `no_six_gram` (the `h=5` contradiction, no independence hypothesis), `six_gram_energy`, `fourier_energy_h4_positive` |
| `SingerFibre.lean` | `SingerGap.rootBlockMap_injective` (capacity has no factor `h`), `sq_fibreCard_sum_of_perfect`, `support_deficit_bounds_of_perfect` |

## What was added in this audit

`Seams.lean` — the joins, none of which existed in any of the three libraries:

| theorem | statement | joins | batch |
|---|---|---|---|
| `smithPower_eq_normSq` | Light's `smithPower x y` **is** `‖Γ(x+iy)‖²` | Light ↔ MTOD | A |
| `gamma_norm_lt_one_iff` | `‖Γ(z)‖ < 1 ↔ 0 < Re z`, all `z ≠ −1` (includes `z = 0`) | MTOD §5, complex form | A |
| `gamma_norm_eq_one_iff` | `‖Γ(z)‖ = 1 ↔ Re z = 0` (the rim) | MTOD §5 | A |
| `exit_quadratic` | `E(0)E(π) = u²` as a quadratic in `v²` | MTOD Prop. 3 | B |
| `exit_closed_form` | `v_exit² = 1+u²−u√(u²+4)` solves it | MTOD §6.2 | B |
| `exit_lt_critical` | the exit lies strictly before the critical point | MTOD §6.2 | B |
| `books_ratio_scalar_edge` | `E⁻/E⁺ = Γ²` on a scalar edge | Atlas B189 ↔ VOTKP | C |
| `traceless_sq_eq_q_smul_one` | `T² = q(T)·1` for traceless 2×2 | Atlas B199 / WPMK Thm 11 | C |
| `q_eq_zero_iff_sq_eq_zero` | `q = 0` exactly for nilpotents | Atlas B199 | C |
| `wallChart_idem` | the wall chart is an idempotent | WPMK Thm 13 | D |
| `wallChart_trace` | rank one | WPMK Thm 13 | D |
| `wallChart_selfAdjoint_iff` | self-adjoint exactly on `y = 0` for `|y| < 1/4` (outside that box `y = −1` is Hermitian too) | WPMK Prop. 14(i) | D |
| `wallChart_metric_formula` | `g(0,y) = diag(1,−2y)/(1−y³)²` from the actual derivatives | **WPMK Thm 13's metric** | D |
| `ladder_cauchy` | finite Cauchy–Schwarz rung of the ladder | WPMK Prop. 5 | E |
| `alpha0_cube_bound` | `α₀ ≤ 2(g²F)^{1/3}` for a finite ground row | **Light Cor. 4.8 = WPMK Cor. 7** | E |
| `gamma_sq_eq_smithPower` | `MatterGas.gamma a b ^ 2 = smithPower (b/a) 0` | MatterGas ↔ Light | F |
| `census_threshold_dictionary` | the two census theorems are the **same proposition**, up to `Iff.symm` | Light ↔ MatterGas | F |
| `census_threshold_iff_of_le` | the `ε ≤ 1/2` bridge between them | Light ↔ MatterGas | F |
| `b126_nonneg` | `q ≥ 0` under `K ⪰ 0`, `P = Pᴴ = P²`, `[P,K] = 0` — the hypotheses B126 omits | Atlas B126 | R1 |
| `ledger_diagonal` | `(2πi)⁻¹∮ f(z) Tr(z−K)⁻¹ dz = Σ f(λᵢ)` for diagonal `K`, as an actual circle integral | **WPMK Prop. 10(c)** | R2 |
| `ledger_shift_log_real` | `Σ log(λ+c) = Σ log λ + Σ log(1+c/λ)` on the positive real domain | WPMK (7) | R1 |
| `diagonalLogLedger_shift_of_arg` | the same with complex logs, under the argument window that makes `log_mul` legal | WPMK (7) | R1 |
| `offset_eq_logdet_sub_logdet` | `τ = Σ log((1−ν)/ν) = log det(I−C) − log det C` | **MTOD eq. (2)** | R1 |
| `energyOffset_shift` | the energy offset shifts by `n·k` under `K ↦ K + kI` | Offset v31 Thm 2 | R1 |
| `ledger_shift_log_as_stated_false` | **refutation of the spec's own unrestricted complex shift law** | register §A7 | R1 |

`wallChart_metric_formula` and `alpha0_cube_bound` are the two to notice. The first builds
`wallDx`/`wallDy` as genuine derivatives of the chart and then computes `½ Re Tr(∂ᵢP ∂ⱼP)` — the
first derivative-defined geometric object in this corpus to be machine-checked. The second: Light's `LIMITATIONS.md` says the general bound is *not*
proved in Lean and WPMK tags only the middle rung `[L]`. For finite ground rows it is now proved
outright, with no weakening and no extra hypothesis beyond a nonempty support.

`Refutations.lean` — three machine-checked refutations, one for each statement in the papers that
is false as printed (see `FAILURES.md` §A1–A3): the oblique idempotent that breaks MTOD (4)
without "orthogonal", the two states with equal `C` and different empty/full log-odds, and `Γ` at
`z = 0`.

Every theorem in both files depends only on `propext`, `Classical.choice`, `Quot.sound`.

`VpVnp.lean` — the sixteen-matrix ratio of the vp-vnp note, as finite exact arithmetic
(21 theorems, all closed by kernel computation):

| theorem | statement |
|---|---|
| `card_rank1`, `card_rank2` | 72 rank-1 pairs, 48 rank-2 pairs in `M₂(F₂)` |
| `star_ratio` | the three-legged star gives exactly **5/3** (tree metric, any leg length) |
| `star_flat_ratio` | the same star at 120° in the plane gives exactly **3/2** |
| `cube_ratio` | the code `A ↦ (ΣA, a₁₁, a₂₂)` in `F₂³` with Hamming distance gives exactly **5/2** |
| `rank_ratio` | the rank metric `d(A,B) = rank(A−B)` gives exactly **4** |
| `prod_ratio` | the `ℓ¹` product of the star with a segment of length 4/5 gives exactly **2101/1219** |

The kernels are the squared distances, so `√3` never appears. What is *not* in this file: the
upper bound 3/2 over all Euclidean placements (that is the character/Laplacian argument), any
statement about CAT(0) or "prices", and the claim that 2101/1219 is the supremum over products.

## Build

```sh
./build.sh
```

`Section2.lean` — the three statements *The Weight Between and the Exit Line* grades `[L]` on
Proposition 2.1 but whose own package does not prove (3 theorems). Copied unchanged from the v4 swarm's
member m5 and compiled here, so the claim has a durable path:

| theorem | statement |
|---|---|
| `bridge_general` | `Γ = 1 − 2ν` for the odds `z = (1−ν)/ν`, with only `ν ≠ 0` (not `0 < ν < 1`) |
| `real_window_iff` | `δ ≤ ν ∧ ν ≤ 1−δ ↔ \|1−2ν\| ≤ 1−2δ`, **with no hypothesis on `δ`** — covers reversed and empty windows |
| `real_window_squared` | `(1−2δ)² − (1−2ν)² = 4(ν−δ)(1−δ−ν)` |

It compiles `Seams.lean`, `Refutations.lean`, `Joins.lean`, `Thm38_one_mode.lean`, `VpVnp.lean` and
`Section2.lean` with

```
LEAN_PATH=<here>:<light>:<mattergas>:<votkp>:$LEAN_PATH
```

Set `LIGHT`, `MATTERGAS`, `VOTKP` if your builds live elsewhere; the defaults point at this
session's `.scratch` builds.

## The two outside joins

`Joins.lean` carries the cross-project results, kept separate from the corpus seams.

**Join 1 — Schur inertia.** The Yang–Mills certificate and this corpus's Schur lift are compared
here; see `results/cross_links.md` §4 for what is missing between them (Haynsworth's inertia
additivity, absent from Mathlib).

**Join 2 — reflection word vs boost.** The element-level bridge between an integral rank-two
Coxeter step and a Lorentz boost:

| theorem | statement |
|---|---|
| `cosh_log_sqrt` | `2 cosh(½ ln z) = √z + 1/√z` for `z > 0` — the positive dictionary |
| `cosh_log_five` | the `ln 5` boost has trace `6/√5` |
| `irrational_six_div_sqrt_five` | `6/√5` is irrational |
| `no_integral_step_matches_log_five` | no integers `a b` give `a b − 2 = 6/√5` |
| `no_integral_step_conj_log_five_boost` | **no matrix of trace `ab − 2` is similar to one of trace `2cosh(½ ln 5)`** |
| `tanh_log_div_two` | `tanh(½ ln z) = (z−1)/(z+1)` — Two Trees' Smith coordinate |
| `tanh_sq_of_two_cosh` | `Γ² = 1 − 4/t²` from `Γ = tanh(ℓ/2)`, `t = 2cosh(ℓ/2)` |
| `gamma_sq_of_trace` | the dictionary as a theorem in `Γ`, `t`, `ℓ` |
| `gamma_sq_of_z` | the same with `z` eliminated |
| `local_defect_le_quarter_C`, `boundary_le_quarter_C` | the complex quarter bound and the paper's `X_A ≤ ¼` — two lines over the library |
| `charpoly_mul_comm_scaled`, `eval_charpoly_mul_comm_iff`, `rootMultiplicity_charpoly_mul_comm` | `X^n χ_(AB) = X^m χ_(BA)`: `X_A` and `X_B` share their nonzero spectrum **with multiplicity** |

So the answer to "does a reflection word realise a boost?" is: not at `ln 5`, and not for any
integral step — but the real-parameter dictionary is `Γ² = 1 − 4/t²` with `t` the trace, and for an
integral step that is `Γ² = ab(ab−4)/(ab−2)²`, vanishing exactly at the parabolic point `ab = 4`.

## The retry queue

[`results/retry/`](../retry/INDEX.md) is the work queue: one short file per open item, each with the
claim and its locator, the exact obstruction, the smallest next step and what would count as
closed, plus `stubs/` holding the Lean statement of each formalizable item with `by sorry` and a
`-- NOT IN BUILD` header. Two entries are closed by this round (A6, and the diagonal part of B3),
two were closed earlier (B1, B2), and the rest stay open on purpose.

## What is not here

`FAILURES.md` is the register of everything that did not pass: statements false as printed
(refuted where Lean can refute them), true statements that resist formalization with the exact
obstruction, and numerical claims that did not reproduce. Nothing is dropped; that file is the
work plan for the next pass.
