# Draft card B210 — off the orthogonal locus the bound fails, and `S` stops being a norm

- **route:** L5 → L3 (Memory → Wall)
- **grade:** theorem
- **hero:** Without self-adjointness the bound fails, and `S` is not the norm of anything.
- **eq:** `τ̇² = 625/16 > 4gS = 5009/200`
- **eqsub:** `broken step: 2S = ‖PFQ‖² + ‖QFP‖² · valid: τ̇² ≤ 2gK, K = ‖Π_V(F*)‖², V = {X = PXQ + QXP}`
- **eqcap:** the printed proof needs an identity that only orthogonal projectors satisfy

**say.** The proof needs `S = ‖PFQ‖² = ‖QFP‖²`, which is a fact about orthogonal projectors. Off
that locus `S` and the norm of the off-diagonal part of `F` are unrelated — median discrepancy `4.1`
over 300 random idempotent cases — and the bound fails. What survives is Cauchy–Schwarz against the
**whole** velocity space `V`, not against the two blocks separately: their ranges are not mutually
orthogonal once `P ≠ P*`, and the cross terms are what carry the constant. The sharp value is
`K = ‖Π_V(F*)‖²`, attained at `X = Π_V(F*)`; it reduces to `2S` when `P = P*`, so `2gK = 4gS` on the
locus. And `K` is **not a function of `C`**: the same `C = 1/5` gives `K = 19.4962, 16.6152, 12.5` for
three different off-diagonal blocks, so no census-only functional can be sharp.

**legs.**
1. *Carry* — an idempotent `P` (`P² = P`, `P ≠ P*`), a region `E`, `C = E†PE`, and a velocity.
2. *Check* — the diagonal blocks of `H` still cancel, so only `S` is at risk; `Q = I − P`.
3. *Arrive* — an exact violation, and the inequality that replaces the bound.

- **closed:** Sharp off the locus but not computable from the census; the best `C`-only repair is
  `K ≤ ‖[C(I−C)]⁻¹‖_F²`, valid and loose. On the orthogonal locus `K = 2S` and the two agree. In the
  one-parameter family below, `K = (b⁴+t²)/(t²Δ)` exactly.
- **why:** `Tr(FṖ) = Tr(PFQ·QṖP) + Tr(QFP·PṖQ)`, and `⟨F*, X⟩` over `X ∈ V` is maximised at
  `X = Π_V(F*)` with squared value `‖Π_V(F*)‖²`. `S = Tr[(C(I−C))⁻¹]` equals half of
  `‖PFQ‖² + ‖QFP‖²` only when `C` is Hermitian and `P` orthogonal, because `‖PFQ‖² = Tr[W(I−C)WC]`
  uses the adjoint structure. For `P(c,b) = [[c,b],[c(1−c)/b,1−c]]`, `t = c(1−c)`,
  `Δ = 2b⁴+(2c−1)²b²+2t²`, the exact constant is `K = (b⁴+t²)/(t²Δ)`.
- **witness:** `P(c) = [[c,10],[c(1−c)/10,1−c]]` is idempotent, `C = c = 1/5`, and
  `τ̇² = 39.0625` against `4gS = 25.045` — machine-checked as
  `Fit.MThm8_fails_without_orthogonality`. It is the **extremal** case, not merely a violation:
  `K = 122070625/6261266 = 19.4961570072`, so `2gK = 39.0625001797` against `39.0625000000` — slack
  `1.8×10⁻⁷`. The printed bound understates the sharp one by exactly `K/(2S) = 1.5597 = 39.0625/25.045`.
  The valid-but-loose repair gives `5330.09` here (ratio `0.0073`), and the broken identity
  `2S = ‖PFQ‖²+‖QFP‖²` holds to `1.6e-15` orthogonal and fails with median relative error `4.08` off.
- **ref:** MTOD eq. (4) / WPMK Thm 8; `FAILURES.md` A1; `results/nonnormal_speed_limit.md`;
  `results/scripts/nonnormal_bound.py` (the loose repair) and `results/scripts/nn_sharp.py` (the exact
  constant and the family).
- **links:** contrasts **B23** (the geometric-tensor sibling); contrasts **B208**; pairs with **B91**
  (the licence wall).
