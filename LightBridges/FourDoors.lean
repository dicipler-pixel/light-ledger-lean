import Mathlib

/-!
# Equal detector incidences and the missing pair information

Jeromie Beasley, Zero Hour. The six natural numbers are pair-bin counts in
order 12, 13, 14, 23, 24, 34. Detectors 1 and 2 are on one side.
These are integer table claims. No assertion about event identities is used.
-/
set_option autoImplicit false

namespace LightBridges.FourDoors

def Balanced (k a b c d e f : ℕ) : Prop :=
  a + b + c = k ∧ a + d + e = k ∧ b + d + f = k ∧ c + e + f = k

/-- Common incidence forces equality on each pair of opposite edges. -/
theorem opposite (k a b c d e f : ℕ) :
    Balanced k a b c d e f ↔ a = f ∧ b = e ∧ c = d ∧ a + b + c = k := by
  unfold Balanced
  omega

/-- The cross count has the indicated factor of two. -/
theorem cross_count {k a b c d e f : ℕ} (h : Balanced k a b c d e f) :
    b + c + d + e = 2 * (b + c) := by
  unfold Balanced at h
  omega

/-- The six original bins bound the retained entries separately. -/
def Fits (A B C D E F k m : ℕ) : Prop :=
  ∃ a b c d e f : ℕ, Balanced k a b c d e f ∧
    a ≤ A ∧ b ≤ B ∧ c ≤ C ∧ d ≤ D ∧ e ≤ E ∧ f ≤ F ∧
    b + c + d + e = 2 * m

/-- Every integer in the interval is realized, including both endpoints. -/
theorem fits_iff (A B C D E F k m : ℕ) :
    Fits A B C D E F k m ↔
      k - min A F ≤ m ∧ m ≤ min k (min B E + min C D) := by
  constructor
  · rintro ⟨a, b, c, d, e, f, h, ha, hb, hc, hd, he, hf, hm⟩
    unfold Balanced at h
    omega
  · intro h
    by_cases hcap : m ≤ min B E
    · refine ⟨k - m, m, 0, 0, m, k - m, ?_⟩
      unfold Balanced
      omega
    · refine ⟨k - m, min B E, m - min B E, m - min B E, min B E, k - m, ?_⟩
      unfold Balanced
      omega

/-- Existence of a balanced deletion with a given common incidence. -/
theorem capacity (A B C D E F k : ℕ) :
    (∃ m : ℕ, Fits A B C D E F k m) ↔ k ≤ min A F + min B E + min C D := by
  constructor
  · rintro ⟨m, hm⟩
    have bounds := (fits_iff A B C D E F k m).mp hm
    omega
  · intro h
    refine ⟨k - min A F, (fits_iff A B C D E F k _).mpr ?_⟩
    omega

/-- Two perfectly matched books can put none or all of the pairs across. -/
theorem two_books (k : ℕ) :
    Fits k k k k k k k 0 ∧ Fits k k k k k k k k := by
  rw [fits_iff, fits_iff]
  omega

end LightBridges.FourDoors
