/-
  §2 of "The Weight Between and the Exit Line": the three statements the paper grades [L] on
  Proposition 2.1, kept here because the paper's own package proves the bridge and the squared
  identity but neither the tangent form nor the δ-window.

  Body below is verbatim from the v4 swarm's member m5 (`.ultramath/smwwninom/m5/section2_audit.lean`),
  compiled here unchanged so the claim has a durable path.  The window theorem needs no hypothesis on δ,
  which is stronger than the paper's "for real ν"; `bridge_general` needs only ν ≠ 0.
-/
import Mathlib

/-- The bridge identity holds for every nonzero real occupation, not just 0 < ν < 1. -/
theorem bridge_general (ν : ℝ) (hν : ν ≠ 0) :
    (((1 - ν) / ν) - 1) / (((1 - ν) / ν) + 1) = 1 - 2 * ν := by
  field_simp
  ring

/-- No hypothesis on δ is needed for the stated real-window equivalence. -/
theorem real_window_iff (δ ν : ℝ) :
    (δ ≤ ν ∧ ν ≤ 1 - δ) ↔ |1 - 2 * ν| ≤ 1 - 2 * δ := by
  rw [abs_le]
  constructor <;> rintro ⟨h₁, h₂⟩ <;> constructor <;> linarith

/-- The threshold used for the window also gives its squared-radius identity. -/
theorem real_window_squared (δ ν : ℝ) :
    (1 - 2 * δ) ^ 2 - (1 - 2 * ν) ^ 2 =
      4 * (ν - δ) * (1 - δ - ν) := by
  ring
