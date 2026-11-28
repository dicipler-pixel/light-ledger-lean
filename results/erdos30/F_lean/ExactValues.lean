import SidonCert

namespace SidonCert

-- Exact native evaluations of the complete powerset search. Unlike the
-- kernel-checked values through 9, these use Lean's native_decide axiom.
theorem h10_native : h 10 = 4 := by native_decide
theorem h11_native : h 11 = 4 := by native_decide
theorem h12_native : h 12 = 5 := by native_decide
theorem h13_native : h 13 = 5 := by native_decide
theorem h14_native : h 14 = 5 := by native_decide
theorem h15_native : h 15 = 5 := by native_decide
theorem h16_native : h 16 = 5 := by native_decide
theorem h17_native : h 17 = 5 := by native_decide
theorem h18_native : h 18 = 6 := by native_decide

#print axioms h18_native

end SidonCert
