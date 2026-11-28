import SidonCert

namespace SidonCert

set_option maxRecDepth 1000000

-- These equalities are checked by Lean's kernel reduction of the complete
-- powerset computation, rather than by native_decide.
theorem h0_kernel : h 0 = 0 := by decide
theorem h1_kernel : h 1 = 1 := by decide
theorem h2_kernel : h 2 = 2 := by decide
theorem h3_kernel : h 3 = 2 := by decide
theorem h4_kernel : h 4 = 3 := by decide
theorem h5_kernel : h 5 = 3 := by decide
theorem h6_kernel : h 6 = 3 := by decide
theorem h7_kernel : h 7 = 4 := by decide
theorem h8_kernel : h 8 = 4 := by decide
theorem h9_kernel : h 9 = 4 := by decide

/-- Minimal-interval representatives for the first positive values. -/
def witness1 : Finset ℤ := {1}

example : witness1 ⊆ Finset.Icc (1 : ℤ) (1 : ℤ) := by decide
example : DiffSidon witness1 := by decide
example : witness1.card = 1 := by decide

def witness2 : Finset ℤ := {1, 2}

example : witness2 ⊆ Finset.Icc (1 : ℤ) (2 : ℤ) := by decide
example : DiffSidon witness2 := by decide
example : witness2.card = 2 := by decide

def witness4 : Finset ℤ := {1, 2, 4}

example : witness4 ⊆ Finset.Icc (1 : ℤ) (4 : ℤ) := by decide
example : DiffSidon witness4 := by decide
example : witness4.card = 3 := by decide

/-- The order-five optimal Golomb ruler `{0,1,4,9,11}`, translated by one. -/
def witness12 : Finset ℤ := {1, 2, 5, 10, 12}

example : witness12 ⊆ Finset.Icc (1 : ℤ) (12 : ℤ) := by decide
example : DiffSidon witness12 := by decide
example : witness12.card = 5 := by decide

/-- An order-four ruler attaining `h 7`. -/
def witness7 : Finset ℤ := {1, 2, 5, 7}

example : witness7 ⊆ Finset.Icc (1 : ℤ) (7 : ℤ) := by decide
example : DiffSidon witness7 := by decide
example : witness7.card = 4 := by decide

/-- An order-six ruler of length 17, translated into `{1, ..., 18}`. -/
def witness18 : Finset ℤ := {1, 2, 5, 11, 13, 18}

example : witness18 ⊆ Finset.Icc (1 : ℤ) (18 : ℤ) := by decide
example : DiffSidon witness18 := by decide
example : witness18.card = 6 := by decide

#print axioms h9_kernel
#print axioms diffSidon_iff_sumSidon
#print axioms h_spec
#print axioms witness12

end SidonCert
