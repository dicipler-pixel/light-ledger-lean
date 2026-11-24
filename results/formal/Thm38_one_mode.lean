/-
Theorem 3.8 of *The Weight Between and the Exit Line* v4, one-mode chart.

An earlier version of `results/coverage_wb_exit.md` said the offset speed limit was "not in
Lean". That was wrong in the one-mode case, which WPMK proves; this file restates the corpus
proof in the paper's own symbols so the row can cite something at the paper's notation.
This file exhibits the statement in Lean, in the exit paper's own symbols, in the
one-mode chart of WPMK §3 / Appendix A.5:

  P = [[c, b], [conj b, 1 - c]]  (Hermitian, idempotent  <=>  |b|^2 = c(1-c))
  g = (1/2) ||Pdot||_F^2 = cdot^2 + |bdot|^2
  S = Tr[(C(I-C))^{-1}] = 1/(c(1-c))
  taudot = d/dt log((1-c)/c) = -cdot/(c(1-c))

The proof is the corpus proof verbatim (`Neutrinos.Memory.offset_gap_identity`,
`.scratch/fit/corpus/What_the_Present_Must_Keep_v1_1_code_and_proofs/lean/Memory.lean:48`),
restated and then rewritten into the paper's notation.  Nothing new is assumed.
-/
import Mathlib

namespace Fit.RedTeam

/-- The exact one-mode gap `4gS - taudot^2 = 4 (Im conj(b) bdot)^2 / (c(1-c))^2`,
multiplied by `(c(1-c))^2`.  Hypotheses: idempotence (`h1`) and its derivative (`h2`). -/
theorem one_mode_gap (c cd br bi dr di : ℝ)
    (h1 : br ^ 2 + bi ^ 2 = c * (1 - c))
    (h2 : 2 * (br * dr + bi * di) = cd * (1 - 2 * c)) :
    4 * (cd ^ 2 + (dr ^ 2 + di ^ 2)) * (c * (1 - c)) - cd ^ 2 =
      4 * (br * di - bi * dr) ^ 2 := by
  linear_combination (-4 * (dr ^ 2 + di ^ 2)) * h1 +
    (2 * (br * dr + bi * di) + cd * (1 - 2 * c)) * h2

/-- **Theorem 3.8's printed inequality, one-mode chart, in the paper's symbols.**
`taudot^2 <= 4 g S` with `g = cdot^2 + |bdot|^2`, `S = 1/(c(1-c))`,
`taudot = -cdot/(c(1-c))`. -/
theorem thm38_one_mode (c cd br bi dr di : ℝ)
    (h0 : 0 < c) (h1c : c < 1)
    (hid : br ^ 2 + bi ^ 2 = c * (1 - c))
    (hder : 2 * (br * dr + bi * di) = cd * (1 - 2 * c)) :
    (-(cd / (c * (1 - c)))) ^ 2 ≤
      4 * (cd ^ 2 + (dr ^ 2 + di ^ 2)) * (1 / (c * (1 - c))) := by
  have hpos : 0 < c * (1 - c) := mul_pos h0 (by linarith)
  have hgap := one_mode_gap c cd br bi dr di hid hder
  have hnn : 0 ≤ 4 * (br * di - bi * dr) ^ 2 := by positivity
  have key : cd ^ 2 ≤ 4 * (cd ^ 2 + (dr ^ 2 + di ^ 2)) * (c * (1 - c)) := by
    linarith
  have hsq : 0 < (c * (1 - c)) ^ 2 := by positivity
  rw [neg_sq, div_pow, div_le_iff₀ hsq]
  have e : 4 * (cd ^ 2 + (dr ^ 2 + di ^ 2)) * (1 / (c * (1 - c))) *
      (c * (1 - c)) ^ 2 =
      4 * (cd ^ 2 + (dr ^ 2 + di ^ 2)) * (c * (1 - c)) := by
    field_simp
  rw [e]
  exact key

/-- The corpus's own statement, for comparison (`Memory.lean:56`), verbatim. -/
theorem offset_gap_nonneg_corpus (c cd br bi dr di : ℝ)
    (h1 : br ^ 2 + bi ^ 2 = c * (1 - c))
    (h2 : 2 * (br * dr + bi * di) = cd * (1 - 2 * c)) :
    cd ^ 2 ≤ 4 * (cd ^ 2 + (dr ^ 2 + di ^ 2)) * (c * (1 - c)) := by
  have e := one_mode_gap c cd br bi dr di h1 h2
  nlinarith [sq_nonneg (br * di - bi * dr)]

-- A concrete, non-vacuous instance: c = 1/2, b = 3/10 + (2/5)i  (so |b|^2 = 1/4 = c(1-c)),
-- velocities cdot = 1/10, bdot = 2/5 - (3/10)i, which satisfy 2 Re(conj b * bdot) = cdot (1-2c) = 0.
-- Then taudot = -2/5, g = 13/50, S = 4, so the claim reads 4/25 <= 104/25, gap exactly 4.
example : (-(((1:ℝ) / 10) / ((1/2) * (1 - 1/2)))) ^ 2 ≤
    4 * (((1:ℝ)/10) ^ 2 + (((2:ℝ)/5) ^ 2 + (-((3:ℝ)/10)) ^ 2)) *
      (1 / ((1/2) * (1 - 1/2))) :=
  thm38_one_mode (1/2) (1/10) (3/10) (2/5) (2/5) (-(3/10))
    (by norm_num) (by norm_num) (by norm_num) (by norm_num)

#print axioms Fit.RedTeam.thm38_one_mode
#print axioms Fit.RedTeam.one_mode_gap

end Fit.RedTeam
