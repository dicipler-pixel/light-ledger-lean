# B1 — finite ground-row $\alpha_0$ bound

**Status: CLOSED.**

- **Exact obstruction (historical).** Real cube roots combined with Hölder at exponents 3/2 and 3.
- **Exact claim / locator.** Light Cor. 4.8 = WPMK Cor. 7: for a finite ground row,
  $\alpha_0\le 2(g^2F)^{1/3}$. In the formal variables, with $t_i>0$, $w_i\ge0$ and nonempty
  positive-weight support, this is
  $2\sum_i w_i/t_i\le 2((\sum_iw_i/t_i^2)^2(\sum_iw_it_i))^{1/3}$.
- **Closing proof.** [`Fit.alpha0_cube_bound`](../formal/Seams.lean#L215), proved by two finite
  Cauchy inequalities and monotonicity of the real cube root. No hypothesis was added beyond the
  nonempty support; the target was not weakened.
- **Smallest next step.** None for this target. Reopen only with a compiling counterexample to the
  exact statement or a demonstrated mismatch in the named dictionary to the paper variables.
- **Closed when (met).** The theorem compiles and its `#print axioms` output contains only
  `propext`, `Classical.choice`, `Quot.sound`; see the
  [verification record](INDEX.md#verification-of-closed-items). No retry stub is appropriate.
