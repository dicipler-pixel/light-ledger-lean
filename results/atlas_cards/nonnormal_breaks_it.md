# Draft card B210 — off the orthogonal locus the bound fails, and `S` stops being a norm

- **route:** L5 → L3 (Memory → Wall)
- **grade:** theorem
- **hero:** Without self-adjointness the bound fails, and `S` is not the norm of anything.
- **eq:** `τ̇² = 625/16 > 4gS = 5009/200`
- **eqsub:** `the step that breaks: 2S = ‖PFQ‖² + ‖QFP‖² · repaired: τ̇² ≤ 2g(‖PFQ‖² + ‖QFP‖²)`
- **eqcap:** the printed proof needs an identity that only orthogonal projectors satisfy

**say.** The proof needs `S = ‖PFQ‖² = ‖QFP‖²`, which is a fact about orthogonal projectors. Off
that locus `S` and the norm of the off-diagonal part of `F` are unrelated — median discrepancy `4.1`
over 300 random idempotent cases — and the bound fails. What survives is one line of Cauchy–Schwarz
with the norm in place of `S`; it reduces to `4gS` when `P = P*`, so it is an extension rather than a
weakening. This is B23's statement for the offset instead of the geometric tensor.

**legs.**
1. *Carry* — an idempotent `P` (`P² = P`, `P ≠ P*`), a region `E`, `C = E†PE`, and a velocity.
2. *Check* — the diagonal blocks of `H` still cancel, so only `S` is at risk; `Q = I − P`.
3. *Arrive* — an exact violation, and the inequality that replaces the bound.

- **closed:** The repaired bound holds for every idempotent and reduces to `4gS` when `P = P*`; it is
  **not sharp** off the locus. The sharp constant is the sum of `‖F₂₁*‖²` and `‖F₁₂*‖²` projected onto
  the ranges of `A ↦ PAQ` and `B ↦ QBP`; closed form open.
- **why:** `Tr(FṖ) = Tr(PFQ·QṖP) + Tr(QFP·PṖQ)`, so two Frobenius Cauchy–Schwarz inequalities give
  the repaired bound. `S = Tr[(C(I−C))⁻¹]` equals half of `‖PFQ‖² + ‖QFP‖²` only when `C` is
  Hermitian and `P` orthogonal, because `‖PFQ‖² = Tr[W(I−C)WC]` uses the adjoint structure.
- **witness:** `P(c) = [[c,10],[c(1−c)/10,1−c]]` is idempotent, `C = c = 1/5`, and
  `τ̇² = 39.0625` against `4gS = 25.045` — machine-checked as
  `Fit.MThm8_fails_without_orthogonality`. Repaired: `2g(‖PFQ‖²+‖QFP‖²) = 5330.09`, ratio `0.0073`.
  The inequality holds on 1,985 random idempotent cases (max ratio `0.446`); the broken identity
  `2S = ‖PFQ‖²+‖QFP‖²` holds to `1.6e-15` orthogonal and fails with median relative error `4.08` off.
- **ref:** MTOD eq. (4) / WPMK Thm 8; `FAILURES.md` A1; `results/nonnormal_speed_limit.md`;
  `results/scripts/nonnormal_bound.py`.
- **links:** contrasts **B23** (the geometric-tensor sibling); contrasts **B208**; pairs with **B91**
  (the licence wall).
