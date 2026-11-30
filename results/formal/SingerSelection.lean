import Mathlib

open MeasureTheory
open scoped Interval

/-- The almost-everywhere representative of the uniform density on an interval
of length one.  Endpoints are immaterial. -/
noncomputable def base (a x : ℝ) : ℝ :=
  (Set.Ioc a (a + 1)).indicator (fun _ => (1 : ℝ)) x

lemma base_intervalIntegrable (a c b : ℝ) :
    IntervalIntegrable (base a) volume c b := by
  have h : IntervalIntegrable (fun _ : ℝ => (1 : ℝ)) volume c b :=
    continuousOn_const.intervalIntegrable
  rw [intervalIntegrable_iff] at h ⊢
  exact h.indicator measurableSet_Ioc

lemma weighted_base_intervalIntegrable (a c b : ℝ) :
    IntervalIntegrable (fun x => x * base a x) volume c b := by
  have hx : IntervalIntegrable (fun x : ℝ => x) volume c b := by
    exact continuousOn_id.intervalIntegrable
  have hfun : (fun x => x * base a x) =
      (Set.Ioc a (a + 1)).indicator (fun x => x) := by
    funext x
    by_cases h : x ∈ Set.Ioc a (a + 1)
    · simp [base, h]
    · simp [base, h]
  rw [hfun]
  rw [intervalIntegrable_iff] at hx ⊢
  exact hx.indicator measurableSet_Ioc

lemma base_integral (a b : ℝ) (hab : a + 1 ≤ b) :
    (∫ x in a..b, base a x) = 1 := by
  have hleft : (∫ x in a..a+1, base a x) = 1 := by
    calc
      (∫ x in a..a+1, base a x) = ∫ _x in a..a+1, (1 : ℝ) := by
        apply intervalIntegral.integral_congr_ae
        filter_upwards [] with x
        intro hx
        rw [Set.uIoc_of_le (by linarith : a ≤ a + 1)] at hx
        simp [base, hx.1, hx.2]
      _ = 1 := by simp
  have hright : (∫ x in a+1..b, base a x) = 0 := by
    calc
      (∫ x in a+1..b, base a x) = ∫ _x in a+1..b, (0 : ℝ) := by
        apply intervalIntegral.integral_congr_ae
        filter_upwards [] with x
        intro hx
        rw [Set.uIoc_of_le (by linarith : a + 1 ≤ b)] at hx
        simp [base, not_le.mpr hx.1]
      _ = 0 := by simp
  rw [← intervalIntegral.integral_add_adjacent_intervals
    (base_intervalIntegrable a a (a+1)) (base_intervalIntegrable a (a+1) b)]
  rw [hleft, hright]
  norm_num

lemma weighted_base_integral (a b : ℝ) (hab : a + 1 ≤ b) :
    (∫ x in a..b, x * base a x) = a + 1/2 := by
  have hleft : (∫ x in a..a+1, x * base a x) = a + 1/2 := by
    calc
      (∫ x in a..a+1, x * base a x) = ∫ x in a..a+1, x := by
        apply intervalIntegral.integral_congr_ae
        filter_upwards [] with x
        intro hx
        rw [Set.uIoc_of_le (by linarith : a ≤ a + 1)] at hx
        simp [base, hx.1, hx.2]
      _ = a + 1/2 := by rw [integral_id]; ring
  have hright : (∫ x in a+1..b, x * base a x) = 0 := by
    calc
      (∫ x in a+1..b, x * base a x) = ∫ _x in a+1..b, (0 : ℝ) := by
        apply intervalIntegral.integral_congr_ae
        filter_upwards [] with x
        intro hx
        rw [Set.uIoc_of_le (by linarith : a + 1 ≤ b)] at hx
        simp [base, not_le.mpr hx.1]
      _ = 0 := by simp
  rw [← intervalIntegral.integral_add_adjacent_intervals
    (weighted_base_intervalIntegrable a a (a+1))
    (weighted_base_intervalIntegrable a (a+1) b)]
  rw [hleft, hright]
  norm_num

/-- Baseline moments on any enclosing interval, including possibly empty
zero pieces on either side. -/
lemma base_integral_extended (c a b : ℝ) (hca : c ≤ a) (hab : a + 1 ≤ b) :
    (∫ x in c..b, base a x) = 1 := by
  have hleft : (∫ x in c..a, base a x) = 0 := by
    calc
      (∫ x in c..a, base a x) = ∫ _x in c..a, (0 : ℝ) := by
        apply intervalIntegral.integral_congr_ae
        filter_upwards [] with x
        intro hx
        rw [Set.uIoc_of_le hca] at hx
        simp [base, not_lt.mpr hx.2]
      _ = 0 := by simp
  rw [← intervalIntegral.integral_add_adjacent_intervals
    (base_intervalIntegrable a c a) (base_intervalIntegrable a a b)]
  rw [hleft, base_integral a b hab]
  norm_num

lemma weighted_base_integral_extended (c a b : ℝ) (hca : c ≤ a)
    (hab : a + 1 ≤ b) : (∫ x in c..b, x * base a x) = a + 1/2 := by
  have hleft : (∫ x in c..a, x * base a x) = 0 := by
    calc
      (∫ x in c..a, x * base a x) = ∫ _x in c..a, (0 : ℝ) := by
        apply intervalIntegral.integral_congr_ae
        filter_upwards [] with x
        intro hx
        rw [Set.uIoc_of_le hca] at hx
        simp [base, not_lt.mpr hx.2]
      _ = 0 := by simp
  rw [← intervalIntegral.integral_add_adjacent_intervals
    (weighted_base_intervalIntegrable a c a) (weighted_base_intervalIntegrable a a b)]
  rw [hleft, weighted_base_integral a b hab]
  norm_num

/-- Minimum-mean selection lemma with uniqueness.  The measure represented by
`f` is a probability measure on the interval, and its density is at most one. -/
theorem eq_base_of_mass_mean_of_density_le_one
    (a b : ℝ) (f : ℝ → ℝ) (hab : a + 1 ≤ b)
    (hf : IntervalIntegrable f volume a b)
    (hxf : IntervalIntegrable (fun x => x * f x) volume a b)
    (hf0 : 0 ≤ᵐ[volume.restrict (Set.Ioc a b)] f)
    (hf1 : f ≤ᵐ[volume.restrict (Set.Ioc a b)] 1)
    (hmass : (∫ x in a..b, f x) = 1)
    (hmean : (∫ x in a..b, x * f x) = a + 1/2) :
    f =ᵐ[volume.restrict (Set.Ioc a b)] base a := by
  let F : ℝ → ℝ := fun x => (x - (a + 1)) * (f x - base a x)
  have hFf : IntervalIntegrable F volume a b := by
    have h1 : IntervalIntegrable (fun x => x * f x - (a+1) * f x) volume a b :=
      hxf.sub (hf.const_mul (a+1))
    have h2 : IntervalIntegrable (fun x => x * base a x - (a+1) * base a x) volume a b :=
      (weighted_base_intervalIntegrable a a b).sub ((base_intervalIntegrable a a b).const_mul (a+1))
    convert h1.sub h2 using 1 <;> ext x <;> simp [F] <;> ring
  have hF0 : 0 ≤ᵐ[volume.restrict (Set.Ioc a b)] F := by
    filter_upwards [hf0, hf1, ae_restrict_mem measurableSet_Ioc] with x hx0 hx1 hx
    rcases le_or_gt x (a+1) with hxa | hxa
    · have hmem : x ∈ Set.Ioc a (a+1) := ⟨hx.1, hxa⟩
      simp only [F, base, Set.indicator_of_mem hmem]
      exact mul_nonneg_of_nonpos_of_nonpos (sub_nonpos.mpr hxa) (sub_nonpos.mpr hx1)
    · have hnot : x ∉ Set.Ioc a (a+1) := fun hm => (not_le.mpr hxa) hm.2
      simp only [F, base, Set.indicator_of_notMem hnot, sub_zero]
      exact mul_nonneg (sub_nonneg.mpr (le_of_lt hxa)) hx0
  have hFint : (∫ x in a..b, F x) = 0 := by
    have heq : (fun x => F x) = fun x =>
        (x * f x - (a+1) * f x) - (x * base a x - (a+1) * base a x) := by
      funext x; simp [F]; ring
    rw [heq]
    rw [intervalIntegral.integral_sub
      (hxf.sub (hf.const_mul (a+1)))
      ((weighted_base_intervalIntegrable a a b).sub ((base_intervalIntegrable a a b).const_mul (a+1)))]
    rw [intervalIntegral.integral_sub hxf (hf.const_mul (a+1))]
    rw [intervalIntegral.integral_sub (weighted_base_intervalIntegrable a a b)
      ((base_intervalIntegrable a a b).const_mul (a+1))]
    rw [intervalIntegral.integral_const_mul, intervalIntegral.integral_const_mul]
    rw [hmass, hmean, base_integral a b hab, weighted_base_integral a b hab]
    ring
  have hFae0 : F =ᵐ[volume.restrict (Set.Ioc a b)] 0 :=
    (intervalIntegral.integral_eq_zero_iff_of_le_of_nonneg_ae
      (by linarith : a ≤ b) hF0 hFf).mp hFint
  have hne : ∀ᵐ x ∂(volume.restrict (Set.Ioc a b)), x ≠ a+1 := by
    rw [ae_restrict_iff' measurableSet_Ioc]
    have hglobal : ∀ᵐ x : ℝ ∂volume, x ≠ a + 1 := by simp [ae_iff]
    filter_upwards [hglobal] with x hx
    exact fun _ => hx
  filter_upwards [hFae0, hne, hf0, hf1, ae_restrict_mem measurableSet_Ioc]
    with x hxzero hxne hx0 hx1 hx
  by_cases hxa : x < a+1
  · have hmem : x ∈ Set.Ioc a (a+1) := ⟨hx.1, hxa.le⟩
    have hneg : x - (a+1) ≠ 0 := sub_ne_zero.mpr (ne_of_lt hxa)
    simp only [F] at hxzero
    have : f x - base a x = 0 := by
      exact (mul_eq_zero.mp hxzero).resolve_left hneg
    exact sub_eq_zero.mp this
  · have hxb : a+1 < x := lt_of_le_of_ne (le_of_not_gt hxa) (Ne.symm hxne)
    have hnot : x ∉ Set.Ioc a (a+1) := fun hm => (not_le.mpr hxb) hm.2
    simp only [F, base, Set.indicator_of_notMem hnot, sub_zero] at hxzero ⊢
    simpa [hnot] using (mul_eq_zero.mp hxzero).resolve_left (sub_ne_zero.mpr (ne_of_gt hxb))

/-- In particular, the mean cannot be below the minimum. -/
theorem mean_ge_of_mass_density_le_one
    (a b : ℝ) (f : ℝ → ℝ) (hab : a + 1 ≤ b)
    (hf : IntervalIntegrable f volume a b)
    (hxf : IntervalIntegrable (fun x => x * f x) volume a b)
    (hf0 : 0 ≤ᵐ[volume.restrict (Set.Ioc a b)] f)
    (hf1 : f ≤ᵐ[volume.restrict (Set.Ioc a b)] 1)
    (hmass : (∫ x in a..b, f x) = 1) :
    a + 1/2 ≤ ∫ x in a..b, x * f x := by
  let F : ℝ → ℝ := fun x => (x - (a + 1)) * (f x - base a x)
  have hFf : IntervalIntegrable F volume a b := by
    have h1 : IntervalIntegrable (fun x => x * f x - (a+1) * f x) volume a b :=
      hxf.sub (hf.const_mul (a+1))
    have h2 : IntervalIntegrable (fun x => x * base a x - (a+1) * base a x) volume a b :=
      (weighted_base_intervalIntegrable a a b).sub ((base_intervalIntegrable a a b).const_mul (a+1))
    convert h1.sub h2 using 1 <;> ext x <;> simp [F] <;> ring
  have hF0 : 0 ≤ᵐ[volume.restrict (Set.Ioc a b)] F := by
    filter_upwards [hf0, hf1, ae_restrict_mem measurableSet_Ioc] with x hx0 hx1 hx
    rcases le_or_gt x (a+1) with hxa | hxa
    · have hmem : x ∈ Set.Ioc a (a+1) := ⟨hx.1, hxa⟩
      simp only [F, base, Set.indicator_of_mem hmem]
      exact mul_nonneg_of_nonpos_of_nonpos (sub_nonpos.mpr hxa) (sub_nonpos.mpr hx1)
    · have hnot : x ∉ Set.Ioc a (a+1) := fun hm => (not_le.mpr hxa) hm.2
      simp only [F, base, Set.indicator_of_notMem hnot, sub_zero]
      exact mul_nonneg (sub_nonneg.mpr (le_of_lt hxa)) hx0
  have hnonneg : 0 ≤ ∫ x in a..b, F x := by
    rw [intervalIntegral.integral_of_le (by linarith : a ≤ b)]
    exact integral_nonneg_of_ae hF0
  have heq : (∫ x in a..b, F x) = (∫ x in a..b, x * f x) - (a+1/2) := by
    have hfun : (fun x => F x) = fun x =>
        (x * f x - (a+1) * f x) - (x * base a x - (a+1) * base a x) := by
      funext x; simp [F]; ring
    rw [hfun]
    rw [intervalIntegral.integral_sub
      (hxf.sub (hf.const_mul (a+1)))
      ((weighted_base_intervalIntegrable a a b).sub ((base_intervalIntegrable a a b).const_mul (a+1)))]
    rw [intervalIntegral.integral_sub hxf (hf.const_mul (a+1))]
    rw [intervalIntegral.integral_sub (weighted_base_intervalIntegrable a a b)
      ((base_intervalIntegrable a a b).const_mul (a+1))]
    rw [intervalIntegral.integral_const_mul, intervalIntegral.integral_const_mul]
    rw [hmass, base_integral a b hab, weighted_base_integral a b hab]
    ring
  rw [heq] at hnonneg
  linarith


/-- Maximum-mean selection with uniqueness, obtained by the reflected
pointwise-nonnegative integrand. -/
theorem eq_top_base_of_mass_mean_of_density_le_one
    (a b : ℝ) (f : ℝ → ℝ) (hab : a + 1 ≤ b)
    (hf : IntervalIntegrable f volume a b)
    (hxf : IntervalIntegrable (fun x => x * f x) volume a b)
    (hf0 : 0 ≤ᵐ[volume.restrict (Set.Ioc a b)] f)
    (hf1 : f ≤ᵐ[volume.restrict (Set.Ioc a b)] 1)
    (hmass : (∫ x in a..b, f x) = 1)
    (hmean : (∫ x in a..b, x * f x) = b - 1/2) :
    f =ᵐ[volume.restrict (Set.Ioc a b)] base (b-1) := by
  let F : ℝ → ℝ := fun x => (x - (b-1)) * (base (b-1) x - f x)
  have hbbase : (b-1) + 1 ≤ b := by simpa using (le_refl b)
  have hFf : IntervalIntegrable F volume a b := by
    have h1 : IntervalIntegrable
        (fun x => x * base (b-1) x - (b-1) * base (b-1) x) volume a b :=
      (weighted_base_intervalIntegrable (b-1) a b).sub
        ((base_intervalIntegrable (b-1) a b).const_mul (b-1))
    have h2 : IntervalIntegrable (fun x => x * f x - (b-1) * f x) volume a b :=
      hxf.sub (hf.const_mul (b-1))
    convert h1.sub h2 using 1 <;> ext x <;> simp [F] <;> ring
  have hF0 : 0 ≤ᵐ[volume.restrict (Set.Ioc a b)] F := by
    filter_upwards [hf0, hf1, ae_restrict_mem measurableSet_Ioc] with x hx0 hx1 hx
    rcases le_or_gt x (b-1) with hxb | hxb
    · have hnot : x ∉ Set.Ioc (b-1) ((b-1)+1) := fun hm => (not_lt.mpr hxb) hm.1
      simp only [F, base, Set.indicator_of_notMem hnot, zero_sub]
      have hnonpos : x - (b-1) ≤ 0 := sub_nonpos.mpr hxb
      exact mul_nonneg_of_nonpos_of_nonpos hnonpos (neg_nonpos.mpr hx0)
    · have hmem : x ∈ Set.Ioc (b-1) ((b-1)+1) := by
        constructor
        · exact hxb
        · convert hx.2 using 1 <;> ring
      simp only [F, base, Set.indicator_of_mem hmem]
      exact mul_nonneg (sub_nonneg.mpr (le_of_lt hxb)) (sub_nonneg.mpr hx1)
  have hFint : (∫ x in a..b, F x) = 0 := by
    have heq : (fun x => F x) = fun x =>
        (x * base (b-1) x - (b-1) * base (b-1) x) -
        (x * f x - (b-1) * f x) := by
      funext x; simp [F]; ring
    rw [heq]
    rw [intervalIntegral.integral_sub
      ((weighted_base_intervalIntegrable (b-1) a b).sub
        ((base_intervalIntegrable (b-1) a b).const_mul (b-1)))
      (hxf.sub (hf.const_mul (b-1)))]
    rw [intervalIntegral.integral_sub (weighted_base_intervalIntegrable (b-1) a b)
      ((base_intervalIntegrable (b-1) a b).const_mul (b-1))]
    rw [intervalIntegral.integral_sub hxf (hf.const_mul (b-1))]
    rw [intervalIntegral.integral_const_mul, intervalIntegral.integral_const_mul]
    rw [hmass, hmean, base_integral_extended a (b-1) b (by linarith) hbbase,
      weighted_base_integral_extended a (b-1) b (by linarith) hbbase]
    ring
  have hFae0 : F =ᵐ[volume.restrict (Set.Ioc a b)] 0 :=
    (intervalIntegral.integral_eq_zero_iff_of_le_of_nonneg_ae
      (by linarith : a ≤ b) hF0 hFf).mp hFint
  have hne : ∀ᵐ x ∂(volume.restrict (Set.Ioc a b)), x ≠ b-1 := by
    rw [ae_restrict_iff' measurableSet_Ioc]
    have hglobal : ∀ᵐ x : ℝ ∂volume, x ≠ b - 1 := by simp [ae_iff]
    filter_upwards [hglobal] with x hx
    exact fun _ => hx
  filter_upwards [hFae0, hne, ae_restrict_mem measurableSet_Ioc]
    with x hxzero hxne hx
  have hxe : x - (b-1) ≠ 0 := sub_ne_zero.mpr hxne
  simp only [F] at hxzero
  have hs : base (b-1) x - f x = 0 := (mul_eq_zero.mp hxzero).resolve_left hxe
  exact (sub_eq_zero.mp hs).symm

/-- This is the induction step for the r-th block law.  Joint capacity with the
previous tiled uniforms gives the displayed smaller interval; mass and mean
then force the next uniform density. -/
theorem block_law_eq_base (r : ℝ) (hr : 1 ≤ r) (f : ℝ → ℝ)
    (hf : IntervalIntegrable f volume (r-1/2) (3*r/2))
    (hxf : IntervalIntegrable (fun x => x * f x) volume (r-1/2) (3*r/2))
    (hf0 : 0 ≤ᵐ[volume.restrict (Set.Ioc (r-1/2) (3*r/2))] f)
    (hf1 : f ≤ᵐ[volume.restrict (Set.Ioc (r-1/2) (3*r/2))] 1)
    (hmass : (∫ x in (r-1/2)..(3*r/2), f x) = 1)
    (hmean : (∫ x in (r-1/2)..(3*r/2), x * f x) = r) :
    f =ᵐ[volume.restrict (Set.Ioc (r-1/2) (3*r/2))] base (r-1/2) := by
  apply eq_base_of_mass_mean_of_density_le_one
    (r-1/2) (3*r/2) f (by linarith) hf hxf hf0 hf1 hmass
  convert hmean using 1 <;> ring

/-- The first block law uses the maximum-mean version. -/
theorem first_law_eq_base (f : ℝ → ℝ)
    (hf : IntervalIntegrable f volume 0 (3/2))
    (hxf : IntervalIntegrable (fun x => x * f x) volume 0 (3/2))
    (hf0 : 0 ≤ᵐ[volume.restrict (Set.Ioc 0 (3/2))] f)
    (hf1 : f ≤ᵐ[volume.restrict (Set.Ioc 0 (3/2))] 1)
    (hmass : (∫ x in (0:ℝ)..(3/2), f x) = 1)
    (hmean : (∫ x in (0:ℝ)..(3/2), x * f x) = 1) :
    f =ᵐ[volume.restrict (Set.Ioc 0 (3/2))] base (1/2) := by
  have h := eq_top_base_of_mass_mean_of_density_le_one
    0 (3/2) f (by norm_num) hf hxf hf0 hf1 hmass (by convert hmean using 1 <;> norm_num)
  convert h using 1 <;> norm_num

-- Manifest exports (appended when this file joined results/formal).
#print axioms eq_base_of_mass_mean_of_density_le_one
#print axioms mean_ge_of_mass_density_le_one
#print axioms eq_top_base_of_mass_mean_of_density_le_one
#print axioms block_law_eq_base
#print axioms first_law_eq_base
