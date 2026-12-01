import Mathlib

/-- Atlas card B210 (present in results/atlas_bridges.md and the HTML render, but absent
from results/atlas_bridges.json): the numerical inequality `625/16 > 5009/200`,
i.e. `τ̇² = 625/16 > 4gS = 5009/200`. -/
example : (625 : ℚ) / 16 > 5009 / 200 := by norm_num
example : (625 : ℝ) / 16 > 5009 / 200 := by norm_num
