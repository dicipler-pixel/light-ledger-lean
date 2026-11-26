# The Weight Between and the Exit Line — code and proofs (v4)

Jeromie Beasley, 4 November 2026.

This archive holds everything behind the numbers and the machine-checked steps of the paper
*The Weight Between and the Exit Line*. The paper itself (PDF) and its web edition (HTML) are
uploaded as separate files beside this archive.

## Layout

| Folder | What it holds |
| :--- | :--- |
| `paper/` | LaTeX source of the paper (`weight_between_exit_line_v4.tex`; `v4/literate.tex` is a listings helper it inputs). Compile from `paper/` with `pdflatex` twice. |
| `scripts/` | The Python scripts quoted in the paper. Run each from inside `scripts/`; they write to `../outputs/` and `../figures/`. |
| `external/gpt_formal_20261103/review/` | The imported endpoint-filter audit `incoming_exit_filter.py` with its protocol file, prepared with OpenAI tools and kept as imported. Run it from inside that folder. |
| `outputs/` | The printed results of the scripts from the reference run quoted in the paper. |
| `figures/` | Figure `fig09_exit_ladder_v2` (PNG and PDF) used by the paper, made by `scripts/fig09_exit_ladder_v2.py`; `fig09_exit_ladder` is the earlier figure, made by `scripts/fig09_exit_ladder.py`. |
| `lean/votkp/` | The author's Lean file `VOTKP/MatterDisk.lean` (Lean 4 v4.34.1, Mathlib v4.34.1). Build with `lake build` inside `lean/votkp/`. |
| `lean/formal_suite/` | The imported formal suite `MatterGas` (matrix-block theorems for the weight between), prepared with OpenAI tools for the formal development of *Matter, Then On Down* and kept as imported. Build with `lake build` inside `lean/formal_suite/`. Its `formalization_status.md` refers to audit files that are not in this archive; see `lean/formal_suite/AUDIT_ARTIFACTS_NOT_INCLUDED.md`. |

## Running the scripts

Python 3 with `numpy`, `scipy`, `mpmath`, `sympy` and `matplotlib`.

| Script | What it checks | Run time |
| :--- | :--- | :--- |
| `s15_exit_ladder_v2.py` | Eigenvector residual of `C_R` on the selected edge eigenvectors of `T_R` (600 levels, three per point, asserted), the ladder spacing (400 pairs) and phase at 200 random points, the in/out verdict, the `k = 0` phase identity, the exit line, the maximum of s at the test points | about 15 s |
| `s16_weight_between_checks_v2.py` | On 400 random contractions: the defect identity, the two order diagnostics, the positive-spectrum agreement, the ordered-eigenvalue comparison and the norm-stability estimate. On 64 interior covariances: the two information inequalities. Also the sharp family, 100 orthogonal projectors (pure Slater states) and the saturating pair | about 2 s |
| `s17_exit_converse_sympy.py` | The symbolic factorisation behind Theorem 5.4(b), both directions | about 10 s |
| `s18_census_rotation_vs_abel.py` | Plain finite blocks, no commuting operator: the census rotation against the Abel phase at nine points | about 1 s |
| `s05b_predict_exit.py` | Exits predicted from mean Petermann factor 2 before the run, then measured on a 40-cell block (uses `s05a_exit_line.py`) | about 75 s |
| `s06_second_model_exit_law.py` | The massive band, where the census exits far earlier | about 60 s |
| `s11_exit_quarter_turn_v2.py` | Census rotation against the quarter-turn continuation at nine points (uses `nhssh_lib_and_s03a_occupations.py`); convergence judged as non-increase within an absolute slack of 1e-9 | about 60 s |
| `incoming_exit_filter.py` | Exit against the endpoint filter, massless and massive | about 2 s |
| `fig09_exit_ladder_v2.py` | The paper's figure (reuses the functions of `s15_exit_ladder_v2`); the on-the-rim trace uses the exact root of `(1 − v²)/√(2(1 + v²)) = u` at u = 0.5 | about 15 s |

The quoted numbers come from a reference run. A fixed random seed fixes the input sample, but eigensolvers and BLAS builds differ between environments, so a rerun elsewhere agrees with the saved outputs to within ordinary floating-point variation, not bit for bit. As an example, an independent rerun on Python 3.12.14, NumPy 2.3.5, SciPy 1.17.0 gave a spacing error of 1.43e-8 (reference 1.67e-8), a phase error of 3.69e-7 (reference 4.21e-7), a largest normalized phase difference in `s18` of 5.84e-7 (reference 7.21e-7), and `s05b` exit differences of +3.97e-8, −5.06e-10, −4.19e-8; every verdict and count was the same.

The outputs of `s15_exit_ladder_v2`, `s16_weight_between_checks_v2` and `s11_exit_quarter_turn_v2` are from the reference run of 4 November 2026 (`*_v2.txt`). The outputs of `s05b`, `s06` and the filter audit are the reruns of 4 November 2026, saved as `*_rerun_20261104.txt`. The earlier scripts `s15_exit_ladder.py`, `s16_weight_between_checks.py`, `s11_exit_quarter_turn.py` and `fig09_exit_ladder.py` and their outputs are kept so that the v3 listings stay reproducible.

Reference environment: Python 3.13.18, NumPy 2.5.3, SciPy 1.18.1, SymPy 1.14.0, mpmath 1.3.0, Matplotlib 3.11.2, on Linux x86_64 (glibc 2.39); BLAS is scipy-openblas (OpenBLAS 0.3.34) with `OPENBLAS_NUM_THREADS=1`.

## Where each Lean grade lives

| Paper result | Lean theorem | File |
| :--- | :--- | :--- |
| Bridge, `Γ = 1 − 2ν` | `bridge` | `lean/votkp/VOTKP/MatterDisk.lean` |
| `ν(1 − ν) = (1 − Γ²)/4` | `census_square` | same |
| Cayley domain, real cases (outside the rim, rim distance, the pole) | `outside_rim`, `rim_distance`, `cayley_pole` | same |
| Positive ratios land inside the disk | `gamma_bounds` | `lean/formal_suite/MatterGas/Scalar.lean` |
| Theorem 3.1(1), defect split | `block_defect_identity`; `topleft_sq` | `MatterGas/Boundary.lean`; `MatterDisk.lean` |
| Theorem 3.1(1), idempotent case with no Hermiticity | `idempotent_cross` | `MatterDisk.lean` |
| Theorem 3.1(2), order and size | `boundary_bounds`, `boundary_le_local_defect`, `local_defect_le_quarter` | `MatterGas/Boundary.lean` |
| Theorem 3.1(5), trace zero iff no cross block | `boundary_trace_zero_iff` | `MatterGas/Boundary.lean` |
| Theorem 4.1, every square block is the compression of an idempotent | `arbitrary_block_idempotent` | `MatterGas/Boundary.lean` |
| Proposition 4.2, final equivalence `1 + u²/p = 2 ⇔ p = u²` | `exit_line` | `MatterDisk.lean` |
| Proposition 2.1, the tangent form and the δ-window (no hypothesis on δ) | `bridge_general`, `real_window_iff`; tangent form `tanh_log_div_two` | `lean/formal_suite/Section2.lean`; tangent form in the audit repository's `Joins.lean` |

The Cayley domain for complex ratios, the commuting operator (Theorem 5.2) and the exit-ladder
theorem (Theorem 5.4) are proved in the paper and are not yet in Lean. Neither Lean folder
contains `sorry`. The audit logs and verifier named in `lean/formal_suite/formalization_status.md`
are not in this archive (`lean/formal_suite/AUDIT_ARTIFACTS_NOT_INCLUDED.md`).

## Status of the claims

Proved: the weight-between theorems, the offset speed limit, the Petermann line, the hidden
Hermitian band, the entrywise commuting operator, the conditional crossing (any ladder of the
stated form crosses the rim all at once), the exact crossing of the proposed phase on the
Petermann line (both directions), the domain lemma 0 < s < 1, and the dimer limit. Measured on
low-index edge levels at 200 sampled points (600 selected levels): the ladder form
`ε_j = jΔ + iθ` with its elliptic spacing and Abel phase, and independently, the census
rotation of plain blocks against that phase. Open: deriving that ladder analytically for the
coupled chain.

## Licence

Code, Lean files and generated outputs: MIT (`LICENSE-MIT`). Paper text and this README:
CC BY 4.0 (`LICENSE-CC-BY-4.0.md`). Copyright (c) 2026 Jeromie Beasley.

Prepared with AI assistance (Claude, Anthropic; and OpenAI tools for parts of the formal
development); the ideas and research direction are the author's.
