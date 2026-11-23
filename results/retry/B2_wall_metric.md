# B2 — derivative-defined wall metric

**Status: CLOSED.**

- **Exact obstruction (historical).** Fréchet derivatives into `Matrix (Fin 2) (Fin 2) ℂ`.
- **Exact claim / locator.** WPMK Thm. 13, at $x=0$:
  $g(0,y)=\operatorname{diag}(1,-2y)/(1-y^3)^2$, where
  $g_{ij}=\tfrac12\operatorname{Re}\operatorname{Tr}(\partial_iP\,\partial_jP)$, not an
  algebraic substitute for the derivatives.
- **Closing proof.** [`Fit.wallChart_metric_formula`](../formal/Seams.lean#L509) proves
  `wallMetric y = ((1 - y^3)^2)⁻¹ • !![1, 0; 0, -2*y]` for `1 - y^3 ≠ 0`. The preceding
  definitions construct `wallDx` and `wallDy` as genuine chart derivatives.
- **Smallest next step.** None for this target. Reopen only if the derivative definitions or the
  denominator hypothesis are shown not to match WPMK's chart.
- **Closed when (met).** The exact derivative-defined formula compiles with only the three standard
  axioms; see [verification](INDEX.md#verification-of-closed-items). No `sorry` stub is needed.
