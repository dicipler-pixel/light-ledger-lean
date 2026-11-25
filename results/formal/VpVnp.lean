/-
  VpVnp.lean — the finite content of the "16-matrix test", machine-checked.

  The test (as the note states it): over `S = M₂(F₂)`, with the 16 matrices indexed by
  `x : ℕ`, `0 ≤ x < 16`, whose four bits are `(a₁₁, a₁₂, a₂₁, a₂₂)`, put

      R = [ mean over pairs with rank(A − B) = 2 of d(A,B)² ]
        / [ mean over pairs with rank(A − B) = 1 of d(A,B)² ].

  There are 72 rank-1 pairs and 48 rank-2 pairs, so `R = (S₂/48)/(S₁/72)` where
  `S_k` is the sum of squared distances over the class-`k` pairs.

  Checked here, all by kernel computation (`decide`), with no `sorry` and no
  optimisation: the pair counts; the three-legged star at exactly 5/3; the same star
  drawn flat at 120° at exactly 3/2; the code `A ↦ (ΣA, a₁₁, a₂₂)` in the 3-cube at
  exactly 5/2; the rank metric at exactly 4; and the ℓ¹ product (star × segment at
  length 4/5) at exactly 2101/1219.

  NOT checked here (and not claimed): the *upper* bound 3/2 over all Euclidean
  placements (that is the character/Laplacian argument, outside this file), and
  anything about "prices". See `results/vp_vnp/check.md`.
-/
import Mathlib

namespace VpVnp

/-! ### The sixteen matrices -/

/-- Bit `k` of `x`. -/
def b (x k : ℕ) : ℕ := x / 2 ^ k % 2

/-- Rank of the matrix encoded by `x`: `a₁₁ = b 3`, `a₁₂ = b 2`, `a₂₁ = b 1`, `a₂₂ = b 0`,
so `det = a₁₁a₂₂ − a₁₂a₂₁`, which is `a₁₁a₂₂ + a₁₂a₂₁` in `F₂`. -/
def rnk (x : ℕ) : ℕ :=
  if x = 0 then 0
  else if (b x 3 * b x 0 + b x 2 * b x 1) % 2 = 1 then 2 else 1

/-- Unordered pairs of distinct matrices. -/
def pairs : Finset (ℕ × ℕ) :=
  ((Finset.range 16).product (Finset.range 16)).filter (fun p => p.1 < p.2)

/-- The pairs whose difference has rank `k` (the difference over `F₂` is bitwise xor). -/
def cls (k : ℕ) : Finset (ℕ × ℕ) :=
  pairs.filter (fun p => rnk (p.1 ^^^ p.2) = k)

/-- Sum of squared distances over the class-`k` pairs.  The kernel `D` is the **squared**
distance (so that `√3` never appears), and nothing is squared again. -/
def sumSq (D : ℕ → ℕ → ℕ) (k : ℕ) : ℕ := (cls k).sum (fun p => D p.1 p.2)

/-- The ratio the test asks for, for a squared-distance kernel `D` (distances squared,
so `D` is already `d²`). -/
def ratioSq (D : ℕ → ℕ → ℕ) : ℚ := ((sumSq D 2 : ℚ) / 48) / ((sumSq D 1 : ℚ) / 72)

/-! ### Pair counts -/

theorem card_rank1 : (cls 1).card = 72 := by decide
theorem card_rank2 : (cls 2).card = 48 := by decide
theorem card_rank1_matrices : ((Finset.range 16).filter (fun x => rnk x = 1)).card = 9 := by decide
theorem card_rank2_matrices : ((Finset.range 16).filter (fun x => rnk x = 2)).card = 6 := by decide

/-! ### The three-legged star -/

/-- Which leg a matrix sits on: `3` for the centre (the zero matrix and the six
invertible ones, i.e. every matrix of rank ≠ 1), and `0,1,2` for the three legs,
indexed by the nonzero column vector of a rank-1 matrix. -/
def leg (x : ℕ) : ℕ :=
  if rnk x ≠ 1 then 3
  else
    let c0 := 2 * b x 3 + b x 1      -- first column (a₁₁, a₂₁)
    let c1 := 2 * b x 2 + b x 0      -- second column (a₁₂, a₂₂)
    (if c0 ≠ 0 then c0 else c1) - 1

/-- Squared distances of the tree: centre-to-leg `L`, leg-to-leg `2L`, within a leg `0`. -/
def starSq (i j : ℕ) : ℕ :=
  if leg i = 3 ∧ leg j = 3 then 0
  else if leg i = 3 ∨ leg j = 3 then 1
  else if leg i = leg j then 0
  else 4

/-- Squared distances of the same star drawn in the plane with 120° between legs:
leg-to-leg distance is `√3·L`, so squared `3L²`. -/
def starFlatSq (i j : ℕ) : ℕ :=
  if leg i = 3 ∧ leg j = 3 then 0
  else if leg i = 3 ∨ leg j = 3 then 1
  else if leg i = leg j then 0
  else 3

theorem star_S1 : sumSq starSq 1 = 81 := by decide
theorem star_S2 : sumSq starSq 2 = 90 := by decide

/-- **The tree star is exactly 5/3.** -/
theorem star_ratio : ratioSq starSq = 5 / 3 := by
  rw [ratioSq, star_S1, star_S2]; norm_num

theorem starFlat_S1 : sumSq starFlatSq 1 = 72 := by decide
theorem starFlat_S2 : sumSq starFlatSq 2 = 72 := by decide

/-- **The flat 120° star is exactly 3/2**, the Euclidean value. -/
theorem star_flat_ratio : ratioSq starFlatSq = 3 / 2 := by
  rw [ratioSq, starFlat_S1, starFlat_S2]; norm_num

/-! ### The 3-cube code `A ↦ (ΣA, a₁₁, a₂₂)` -/

/-- The three coordinates: total sum of entries, `a₁₁`, `a₂₂`. -/
def code (x : ℕ) : ℕ × ℕ × ℕ := ((b x 3 + b x 2 + b x 1 + b x 0) % 2, b x 3, b x 0)

/-- Hamming distance between codes (to be squared by the caller). -/
def cubeSq (i j : ℕ) : ℕ :=
  (if (code i).1 = (code j).1 then 0 else 1)
  + (if (code i).2.1 = (code j).2.1 then 0 else 1)
  + (if (code i).2.2 = (code j).2.2 then 0 else 1)

theorem cube_S1 : sumSq (fun i j => cubeSq i j ^ 2) 1 = 144 := by decide
theorem cube_S2 : sumSq (fun i j => cubeSq i j ^ 2) 2 = 240 := by decide

/-- **The 3-cube code gives exactly 5/2**, in a metric space (`F₂³` with Hamming
distance, isometric to a subset of `(ℝ³, ℓ¹)`, a product of three lines, hence CAT(0)). -/
theorem cube_ratio : ratioSq (fun i j => cubeSq i j ^ 2) = 5 / 2 := by
  rw [ratioSq, cube_S1, cube_S2]; norm_num

/-! ### The rank metric -/

theorem rank_S1 : sumSq (fun i j => rnk (i ^^^ j) ^ 2) 1 = 72 := by decide
theorem rank_S2 : sumSq (fun i j => rnk (i ^^^ j) ^ 2) 2 = 192 := by decide

/-- **The metric `d(A,B) = rank(A − B)` gives exactly 4.** -/
theorem rank_ratio : ratioSq (fun i j => rnk (i ^^^ j) ^ 2) = 4 := by
  rw [ratioSq, rank_S1, rank_S2]; norm_num

/-! ### The ℓ¹ product of the star with a segment of length 4/5 -/

/-- Squared distances scaled by `25` (i.e. `(5·d)²`), so the kernel is integer-valued:
`5·d = 5·d_star + 4·δ`, where `δ` says whether `a₁₁` differs. -/
def prodSq (i j : ℕ) : ℕ :=
  (5 * (if leg i = 3 ∧ leg j = 3 then 0
        else if leg i = 3 ∨ leg j = 3 then 1
        else if leg i = leg j then 0
        else 2)
   + 4 * (if b i 3 = b j 3 then 0 else 1)) ^ 2

theorem prod_S1 : sumSq prodSq 1 = 3657 := by decide
theorem prod_S2 : sumSq prodSq 2 = 4202 := by decide

/-- **The ℓ¹ product of the star and a segment of length 4/5 gives exactly 2101/1219**,
which is greater than 5/3. -/
theorem prod_ratio : ratioSq prodSq = 2101 / 1219 := by
  rw [ratioSq, prod_S1, prod_S2]; norm_num

theorem prod_beats_tree : (5 : ℚ) / 3 < 2101 / 1219 := by norm_num

/-- And 5/3 exceeds the flat value 3/2, which exceeds 1. -/
theorem ladder : (1 : ℚ) < 3 / 2 ∧ (3 : ℚ) / 2 < 5 / 3 ∧ (5 : ℚ) / 3 < 2101 / 1219 := by
  norm_num

#print axioms star_ratio
#print axioms star_flat_ratio
#print axioms cube_ratio
#print axioms rank_ratio
#print axioms prod_ratio

end VpVnp
