# Formalization targets — the seam theorems

Goal: turn the seam statements of the fit audit into Lean 4 theorems, and keep an exact register of
whatever will not go through, with the failing goal and the reason, for a later retry.

## Environment (already set up; do not rebuild it)

* Lean 4.35.0 on PATH; Mathlib built at /opt/mathlib. `LEAN_PATH` is preset.
* Two sibling libraries are already compiled to oleans:
  * `<repo>/.scratch/build/` — `LightBridges`, `LightBridges.Census`, `LightSpectral`, …
  * `<repo>/.scratch/mg/` — `MatterGas`, `MatterGas.Boundary`, `MatterGas.Scalar`
  Use `LEAN_PATH=$PWD:<repo>/.scratch/build:<repo>/.scratch/mg:$LEAN_PATH` and compile with
  `lean file.lean` (never `lake build`; /opt/mathlib is root-owned).
* A Mathlib import costs about 3 s and ~7 GB RSS, but the pages are shared: four concurrent `lean`
  runs are fine, six are not. Run at most two at a time yourself.
* Every theorem must compile with `lean` and be followed in your report by `#print axioms` output
  showing only `propext`, `Classical.choice`, `Quot.sound` (or none).

## Targets

Each target names the paper claim it formalizes. Prove it as stated; if it is false as stated, say
so with an exact counterexample and prove the corrected form under a new name.

### Batch A — the peel/Γ chart (Light ↔ MTOD ↔ VOTKP)
```lean
-- A1. Light's smithPower IS |Γ|².  Link: LightBridges.smithPower, MTOD p.5.
theorem smithPower_eq_normSq (x y : ℝ) :
    LightBridges.smithPower x y
      = Complex.normSq (((x : ℂ) + Complex.I * y - 1) / ((x : ℂ) + Complex.I * y + 1))

-- A2. |Γ| < 1 ⟺ Re z > 0  (MTOD §5 "half-turn"), for z ≠ −1. Note z = 0 is included:
--     there ‖Γ‖ = 1 and Re z = 0, so both sides are false.
theorem gamma_norm_lt_one_iff (z : ℂ) (hz : z ≠ -1) :
    ‖(z - 1) / (z + 1)‖ < 1 ↔ 0 < z.re

-- A3. the rim: |Γ| = 1 ⟺ Re z = 0.
theorem gamma_norm_eq_one_iff (z : ℂ) (hz : z ≠ -1) :
    ‖(z - 1) / (z + 1)‖ = 1 ↔ z.re = 0
```

### Batch B — the exit line (MTOD §6.2, Prop. 3)
```lean
-- B1. the quadratic that the condition E(0)E(π) = u² turns into.
theorem exit_quadratic (u v : ℝ) :
    (v^2 + 1 - u^2)^2 - 4*v^2 = u^4 ↔ v^4 - 2*(1+u^2)*v^2 + (1 - 2*u^2) = 0

-- B2. the closed form solves it (needs v² ≥ 0, i.e. u ≤ 1/√2).
theorem exit_closed_form (u : ℝ) (hu0 : 0 < u) (hu : u < 1 / Real.sqrt 2) :
    let v := Real.sqrt (1 + u^2 - u * Real.sqrt (u^2 + 4))
    (v^2 + 1 - u^2)^2 - 4*v^2 = u^4

-- B3. the exit lies strictly inside the gapped phase.
theorem exit_lt_critical (u : ℝ) (hu0 : 0 < u) (hu : u < 1 / Real.sqrt 2) :
    Real.sqrt (1 + u^2 - u * Real.sqrt (u^2 + 4)) < 1 - u
```

### Batch C — the two books and the wall form (Atlas B189, B199)
```lean
-- C1. E⁻/E⁺ = Γ² on a scalar edge, H = [[d1, a], [−a, d2]].
theorem books_ratio_scalar_edge (d1 d2 a : ℝ) (hsum : d1 + d2 ≠ 0) (ha : a ≠ 0) :
    bookMinus (edge d1 d2 a) / bookPlus (edge d1 d2 a) = ((d1 - d2) / (d1 + d2))^2

-- C2. traceless 2×2: T² = q(T)·1 with q = ½(‖Herm‖² − ‖Skew‖²).
theorem traceless_sq_eq_q_smul_one (T : Matrix (Fin 2) (Fin 2) ℝ)
    (htr : T 0 0 + T 1 1 = 0) : T * T = q T • (1 : Matrix (Fin 2) (Fin 2) ℝ)

-- C3. the wall: q = 0 with T ≠ 0 exactly for a nonzero nilpotent.
theorem q_eq_zero_iff_sq_eq_zero (T : Matrix (Fin 2) (Fin 2) ℝ)
    (htr : T 0 0 + T 1 1 = 0) : q T = 0 ↔ T * T = 0
```

### Batch D — the explicit wall chart (WPMK Thm 13 / Prop 14, Atlas B124)
```lean
def wallChart (z w : ℂ) : Matrix (Fin 2) (Fin 2) ℂ := (1 + z*w)⁻¹ • !![1, w; z, z*w]

-- D1. idempotent
theorem wallChart_idem (z w : ℂ) (h : 1 + z*w ≠ 0) : wallChart z w * wallChart z w = wallChart z w
-- D2. trace one
theorem wallChart_trace (z w : ℂ) (h : 1 + z*w ≠ 0) : (wallChart z w).trace = 1
-- D3. self-adjoint exactly on y = 0  (z = x+iy, w = x+iy², |y| < 1/4)
theorem wallChart_selfAdjoint_iff (x y : ℝ) (hy : |y| < 1/4) :
    (wallChart ((x:ℂ) + Complex.I*y) ((x:ℂ) + Complex.I*y^2))ᴴ
      = wallChart ((x:ℂ) + Complex.I*y) ((x:ℂ) + Complex.I*y^2) ↔ y = 0
-- D4. (optional, harder) the metric is diag(1, −2y)/(1−y³)² at x = 0. Needs a derivative of a
--     matrix-valued function; if it does not go through, register it with the exact obstruction.
```

### Batch E — the ladder inequalities (WPMK Prop. 5, Cor. 7)
```lean
-- E1. the (−2, 0) Cauchy–Schwarz rung.
theorem ladder_cauchy {ι : Type*} [Fintype ι] (w t : ι → ℝ)
    (ht : ∀ i, 0 < t i) (hw : ∀ i, 0 ≤ w i) :
    (∑ i, w i / t i)^2 ≤ (∑ i, w i / t i^2) * (∑ i, w i)

-- E2. (attempt) the cube-root bound α₀ ≤ 2(g²F)^{1/3} for the finite ground row:
--     2·Σ w/t ≤ 2·((Σ w/t²)² · (Σ w·t))^{1/3}.
theorem alpha0_cube_bound {ι : Type*} [Fintype ι] (w t : ι → ℝ)
    (ht : ∀ i, 0 < t i) (hw : ∀ i, 0 ≤ w i) (hne : ∃ i, 0 < w i) :
    2 * (∑ i, w i / t i)
      ≤ 2 * (((∑ i, w i / t i^2)^2 * (∑ i, w i * t i)) ^ ((1:ℝ)/3))
```
E2 is expected to be hard (real cube roots and Hölder with non-integer exponents). If it resists,
register: the exact goal state, what was tried, and the smallest provable weakening.

## What "keep the failures" means

For every target that does not compile, record in your report:
1. the exact statement attempted,
2. the exact Lean error or unsolved goal (`lean file.lean 2>&1 | head -40`),
3. the smallest true statement nearby that did compile,
4. one sentence on what a retry would need (a Mathlib lemma you could not find, a hypothesis, a
   different encoding).
Do not silently weaken a statement: a weakened theorem gets a new name and a note saying which
target it replaces.
