import Mathlib

/-!
# Finite combinatorial input for Singer gap capacity

This file contains no analytic or compactness assumptions.
-/

namespace SingerGap

/-- The ordered pair obtained from root `i` and forward block length `r`. -/
def rootBlockMap {s : ℕ} {α : Type*} (p : Fin s → α) :
    Fin s × Fin s → α × α
  | (i, r) => (p i, p (i + r))

/-- No factor `h` is lost in the block-sum capacity: roots and block lengths
are together recoverable from their ordered support pair. -/
theorem rootBlockMap_injective {s : ℕ} [NeZero s] {α : Type*}
    (p : Fin s → α) (hp : Function.Injective p) :
    Function.Injective (rootBlockMap p) := by
  rintro ⟨i, r⟩ ⟨j, t⟩ h
  simp only [rootBlockMap, Prod.mk.injEq] at h ⊢
  have hij : i = j := hp h.1
  subst j
  have hrt : i + r = i + t := hp h.2
  exact ⟨rfl, add_left_cancel hrt⟩

/-- The same statement on `ZMod s`, often convenient for cyclic calculations. -/
theorem zmod_rootBlockMap_injective {s : ℕ} {α : Type*}
    (p : ZMod s → α) (hp : Function.Injective p) :
    Function.Injective (fun z : ZMod s × ZMod s => (p z.1, p (z.1 + z.2))) := by
  rintro ⟨i, r⟩ ⟨j, t⟩ h
  simp only [Prod.mk.injEq] at h ⊢
  have hij : i = j := hp h.1
  subst j
  have hrt : i + r = i + t := hp h.2
  exact ⟨rfl, add_left_cancel hrt⟩

namespace Fibre

open scoped BigOperators

variable {E F : Type*} [AddCommGroup E] [AddCommGroup F]
  [Fintype E] [Fintype F] [DecidableEq E] [DecidableEq F]

/-- Number of elements of `D` in a fibre of `pi`. -/
def fibreCard (pi : E →+ F) (D : Finset E) (y : F) : ℕ :=
  (D.filter fun a => pi a = y).card

/-- The set of fibres, as a finite set. -/
def kernelFinset (pi : E →+ F) : Finset E :=
  Finset.univ.filter fun h => pi h = 0

/-- Ordered pairs of elements of `D` with a prescribed difference. -/
def differenceReps (D : Finset E) (h : E) : ℕ :=
  ((D ×ˢ D).filter fun z => z.1 - z.2 = h).card

lemma kernel_zero_mem (pi : E →+ F) : (0 : E) ∈ kernelFinset pi := by
  simp [kernelFinset]

lemma sq_fibreCard_sum (pi : E →+ F) (D : Finset E) :
    ∑ y, (fibreCard pi D y) ^ 2 =
      ((D ×ˢ D).filter fun z => pi z.1 = pi z.2).card := by
  classical
  let T := (D ×ˢ D).filter fun z => pi z.1 = pi z.2
  have hy (y : F) :
      (fibreCard pi D y) ^ 2 = (T.filter fun z => pi z.1 = y).card := by
    rw [pow_two]
    have heq :
        (D.filter fun a => pi a = y) ×ˢ (D.filter fun b => pi b = y) =
          T.filter fun z => pi z.1 = y := by
      ext z
      simp [T, and_assoc, and_left_comm, and_comm]
      aesop
    rw [← heq, Finset.card_product]
    rfl
  simp_rw [hy]
  simpa [T] using
    (Finset.sum_card_fiberwise_eq_card_filter T Finset.univ (fun z => pi z.1))

lemma zero_differenceReps (D : Finset E) : differenceReps D 0 = D.card := by
  classical
  let diag : Finset (E × E) := D.image fun a => (a, a)
  have heq : (D ×ˢ D).filter (fun z => z.1 - z.2 = 0) = diag := by
    ext z
    simp [diag, sub_eq_zero]
    constructor
    · rintro ⟨⟨ha, hb⟩, hab⟩
      exact ⟨z.1, ha, Prod.ext rfl hab⟩
    · rintro ⟨a, ha, eq⟩
      subst eq
      exact ⟨⟨ha, ha⟩, rfl⟩
  rw [differenceReps, heq]
  exact Finset.card_image_of_injective D (fun a b hab => congrArg Prod.fst hab)

lemma equal_projection_pairs (pi : E →+ F) (D : Finset E)
    (hrep : ∀ h ∈ kernelFinset pi, h ≠ 0 → differenceReps D h = 1) :
    ((D ×ˢ D).filter fun z => pi z.1 = pi z.2).card =
      D.card + (kernelFinset pi).card - 1 := by
  classical
  let T := (D ×ˢ D).filter fun z => pi z.1 = pi z.2
  let K := kernelFinset pi
  have h0 : (0 : E) ∈ K := kernel_zero_mem pi
  have hfibre (h : E) (hhK : h ∈ K) :
      (T.filter fun z => z.1 - z.2 = h).card =
        if h = 0 then D.card else differenceReps D h := by
    by_cases hh : h = 0
    · subst h
      have heq : T.filter (fun z => z.1 - z.2 = 0) =
          (D ×ˢ D).filter (fun z => z.1 - z.2 = 0) := by
        ext z
        simp only [T, Finset.mem_filter, Finset.mem_product, sub_eq_zero]
        constructor
        · rintro ⟨⟨hz, _⟩, eq⟩
          exact ⟨hz, eq⟩
        · rintro ⟨hz, eq⟩
          exact ⟨⟨hz, by rw [eq]⟩, eq⟩
      simp only [if_pos]
      rw [heq]
      exact zero_differenceReps D
    · have heq : T.filter (fun z => z.1 - z.2 = h) =
          (D ×ˢ D).filter (fun z => z.1 - z.2 = h) := by
        ext z
        simp only [T, Finset.mem_filter, Finset.mem_product]
        constructor
        · rintro ⟨⟨hzD, hpi⟩, hdiff⟩
          exact ⟨hzD, hdiff⟩
        · rintro ⟨hzD, hdiff⟩
          refine ⟨⟨hzD, ?_⟩, hdiff⟩
          have hpih : pi h = 0 := by simpa [K, kernelFinset] using hhK
          have hk : pi z.1 - pi z.2 = 0 := by
            rw [← map_sub, hdiff, hpih]
          exact sub_eq_zero.mp hk
      simp [hh, heq, differenceReps]
  have hcalc := Finset.sum_card_fiberwise_eq_card_filter T K (fun z => z.1 - z.2)
  have hTK : (T.filter fun z => z.1 - z.2 ∈ K) = T := by
    ext z
    simp [T, K, kernelFinset, map_sub, sub_eq_zero]
  rw [hTK] at hcalc
  rw [← hcalc]
  rw [Finset.sum_congr rfl hfibre]
  have hothers : ∀ h ∈ K.erase 0, differenceReps D h = 1 := by
    intro h hh
    exact hrep h (Finset.mem_of_mem_erase hh) (Finset.ne_of_mem_erase hh)
  calc
    (∑ h ∈ K, if h = 0 then D.card else differenceReps D h) =
        D.card + ∑ h ∈ K.erase 0, differenceReps D h := by
      rw [← Finset.sum_erase_add K (fun h => if h = 0 then D.card else differenceReps D h) h0]
      have hif : ∀ h ∈ K.erase 0,
          (if h = 0 then D.card else differenceReps D h) = differenceReps D h := by
        intro h hh
        exact if_neg (Finset.ne_of_mem_erase hh)
      rw [Finset.sum_congr rfl hif]
      simp only [ite_true]
      exact Nat.add_comm _ _
    _ = D.card + (K.erase 0).card := by
      rw [Finset.sum_congr rfl hothers]
      simp
    _ = D.card + K.card - 1 := by
      have hkpos : 0 < K.card := Finset.card_pos.mpr ⟨0, h0⟩
      rw [Finset.card_erase_of_mem h0]
      omega

/-- Exact second-moment identity; no bound on fibre sizes is assumed. -/
theorem sq_fibreCard_sum_eq (pi : E →+ F) (D : Finset E)
    (hrep : ∀ h ∈ kernelFinset pi, h ≠ 0 → differenceReps D h = 1) :
    ∑ y, (fibreCard pi D y) ^ 2 =
      D.card + (kernelFinset pi).card - 1 := by
  rw [sq_fibreCard_sum]
  exact equal_projection_pairs pi D hrep


/-- The support-deficit bounds behind `s = q + O_n(1)`.  In particular,
fibres of size three or more require no separate treatment. -/
theorem support_deficit_bounds (pi : E →+ F) (D : Finset E)
    (hrep : ∀ h ∈ kernelFinset pi, h ≠ 0 → differenceReps D h = 1) :
    (D.image pi).card ≤ D.card ∧
      2 * (D.card - (D.image pi).card) + 1 ≤ (kernelFinset pi).card := by
  classical
  let P := D.image pi
  let f : F → ℕ := fibreCard pi D
  let a : F → ℤ := fun y => f y
  have hle : P.card ≤ D.card := Finset.card_image_le
  have hmaps : ∀ a ∈ D, pi a ∈ P := by
    intro x hx
    exact Finset.mem_image.mpr ⟨x, hx, rfl⟩
  have hsumP : ∑ y ∈ P, f y = D.card := by
    exact (Finset.card_eq_sum_card_fiberwise (s := D) (t := P) hmaps).symm
  have hzero : ∀ y : F, f y ≠ 0 → y ∈ P := by
    intro y hy
    simp only [f, fibreCard, ne_eq, Finset.card_eq_zero, Finset.filter_eq_empty_iff] at hy
    push_neg at hy
    obtain ⟨x, hx, hxy⟩ := hy
    exact Finset.mem_image.mpr ⟨x, hx, hxy⟩
  have hsquareP : ∑ y ∈ P, (f y) ^ 2 =
      D.card + (kernelFinset pi).card - 1 := by
    rw [Fintype.sum_subset]
    · exact sq_fibreCard_sum_eq pi D hrep
    · intro y hy2
      apply hzero y
      intro hz
      apply hy2
      simp [hz]
  have hsum_int : ∑ y ∈ P, a y = (D.card : ℤ) := by
    have hh := congrArg (fun n : ℕ => (n : ℤ)) hsumP
    simpa only [Nat.cast_sum, a] using hh
  have hkpos : 0 < (kernelFinset pi).card :=
    Finset.card_pos.mpr ⟨0, kernel_zero_mem pi⟩
  have hkn : 1 ≤ D.card + (kernelFinset pi).card := by omega
  have hsquare_int : ∑ y ∈ P, (a y) ^ 2 =
      (D.card : ℤ) + (kernelFinset pi).card - 1 := by
    have hh := congrArg (fun n : ℕ => (n : ℤ)) hsquareP
    rw [Nat.cast_sub hkn, Nat.cast_add, Nat.cast_sum] at hh
    simpa only [Nat.cast_pow, a, Nat.cast_add, Nat.cast_one] using hh
  have hpoint : ∀ y ∈ P, 2 * (a y - 1) ≤ a y * (a y - 1) := by
    intro y hy
    have hypos : 0 ≠ f y := by
      intro hz
      have hz' : f y = 0 := by omega
      have hz0 : fibreCard pi D y = 0 := hz'
      simp only [f, fibreCard, Finset.card_eq_zero, Finset.filter_eq_empty_iff] at hz0
      have hyP : y ∈ D.image pi := hy
      obtain ⟨x, hx, hxy⟩ := Finset.mem_image.mp hyP
      exact hz0 hx (by rw [hxy])
    have hfne : f y ≠ 0 := Ne.symm hypos
    have hf1 : 1 ≤ f y := Nat.one_le_iff_ne_zero.mpr hfne
    have ha1 : 1 ≤ a y := by
      change (1 : ℤ) ≤ (f y : ℤ)
      exact_mod_cast hf1
    by_cases haone : a y = 1
    · simp [haone]
    · have ha2 : 2 ≤ a y := by omega
      nlinarith [mul_nonneg (sub_nonneg.mpr ha1) (sub_nonneg.mpr ha2)]
  have hsumineq := Finset.sum_le_sum hpoint
  simp only [Finset.sum_sub_distrib, ← Finset.mul_sum, mul_one,
   Finset.sum_const, nsmul_eq_mul, pow_two] at hsumineq
  rw [hsum_int] at hsumineq
  have hright : (∑ y ∈ P, a y * (a y - 1)) =
      (∑ y ∈ P, (a y) ^ 2) - ∑ y ∈ P, a y := by
    rw [← Finset.sum_sub_distrib]
    apply Finset.sum_congr rfl
    intro y hy
    ring
  rw [hright, hsquare_int, hsum_int] at hsumineq
  have hint : 2 * ((D.card : ℤ) - P.card) + 1 ≤ (kernelFinset pi).card := by
    nlinarith
  refine ⟨hle, ?_⟩
  have hcast : ((2 * (D.card - P.card) + 1 : ℕ) : ℤ) ≤ (kernelFinset pi).card := by
    rw [Nat.cast_add, Nat.cast_mul, Nat.cast_sub hle]
    exact hint
  exact_mod_cast hcast




lemma natCard_kernel_eq (pi : E →+ F) :
    Nat.card pi.ker = (kernelFinset pi).card := by
  classical
  rw [Nat.card_eq_fintype_card, Fintype.card_subtype]
  rfl

/-- Cardinality formula for the kernel of a surjective additive quotient. -/
theorem kernel_card_mul_of_surjective (pi : E →+ F)
    (hsurj : Function.Surjective pi) :
    (kernelFinset pi).card * Fintype.card F = Fintype.card E := by
  have hh := AddSubgroup.card_ker_mul_card_of_surjective (f := pi) hsurj
  rw [natCard_kernel_eq] at hh
  simpa only [Nat.card_eq_fintype_card] using hh

/-- Ordinary reduction of cyclic residues. -/
def zmodProjection {v d : ℕ} (hd : d ∣ v) : ZMod v →+ ZMod d :=
  (ZMod.castHom hd (ZMod d)).toAddMonoidHom

/-- The reduction modulo `d` has `v/d` elements in its kernel. -/
theorem zmodProjection_kernel_card {v d : ℕ} [NeZero v] [NeZero d]
    (hd : d ∣ v) :
    (kernelFinset (zmodProjection hd)).card = v / d := by
  have hh := kernel_card_mul_of_surjective (zmodProjection hd)
    (ZMod.castHom_surjective hd)
  simp only [ZMod.card] at hh
  apply Nat.mul_right_cancel (Nat.pos_of_neZero d)
  rw [hh]
  exact (Nat.div_mul_cancel hd).symm

#print axioms zmodProjection_kernel_card

/-- The defining ordered-difference property of a planar difference set. -/
def PerfectDifferences (D : Finset E) : Prop :=
  ∀ h : E, h ≠ 0 → differenceReps D h = 1

/-- Flat second moment of the multiset of projected Singer fibres. -/
theorem sq_fibreCard_sum_of_perfect (pi : E →+ F) (D : Finset E)
    (hD : PerfectDifferences D) :
    ∑ y, (fibreCard pi D y) ^ 2 =
      D.card + (kernelFinset pi).card - 1 := by
  apply sq_fibreCard_sum_eq pi D
  intro h hk hh
  exact hD h hh

/-- Singer support has deficit at most half the nonzero kernel size. -/
theorem support_deficit_bounds_of_perfect (pi : E →+ F) (D : Finset E)
    (hD : PerfectDifferences D) :
    (D.image pi).card ≤ D.card ∧
      2 * (D.card - (D.image pi).card) + 1 ≤ (kernelFinset pi).card := by
  apply support_deficit_bounds pi D
  intro h hk hh
  exact hD h hh

/-- Exact fibre second moment for a planar difference set reduced modulo `d`. -/
theorem singer_zmod_sq_fibreCard_sum {v d : ℕ} [NeZero v] [NeZero d]
    {D : Finset (ZMod v)} (hd : d ∣ v) (hD : PerfectDifferences D) :
    ∑ y, (fibreCard (zmodProjection hd) D y) ^ 2 = D.card + v / d - 1 := by
  rw [sq_fibreCard_sum_of_perfect (zmodProjection hd) D hD,
    zmodProjection_kernel_card hd]

/-- Exact support deficit for the same cyclic Singer projection. -/
theorem singer_zmod_support_deficit {v d : ℕ} [NeZero v] [NeZero d]
    {D : Finset (ZMod v)} (hd : d ∣ v) (hD : PerfectDifferences D) :
    (D.image (zmodProjection hd)).card ≤ D.card ∧
      2 * (D.card - (D.image (zmodProjection hd)).card) + 1 ≤ v / d := by
  have hh := support_deficit_bounds_of_perfect (zmodProjection hd) D hD
  rwa [zmodProjection_kernel_card hd] at hh

#print axioms singer_zmod_sq_fibreCard_sum
#print axioms singer_zmod_support_deficit

#print axioms rootBlockMap_injective
#print axioms zmod_rootBlockMap_injective
#print axioms sq_fibreCard_sum_of_perfect
#print axioms support_deficit_bounds_of_perfect

end Fibre

end SingerGap

-- Manifest exports (appended when this file joined results/formal).
#print axioms SingerGap.rootBlockMap_injective
#print axioms SingerGap.zmod_rootBlockMap_injective
#print axioms SingerGap.Fibre.sq_fibreCard_sum_eq
#print axioms SingerGap.Fibre.support_deficit_bounds
#print axioms SingerGap.Fibre.sq_fibreCard_sum_of_perfect
#print axioms SingerGap.Fibre.support_deficit_bounds_of_perfect
#print axioms SingerGap.Fibre.zmodProjection_kernel_card
#print axioms SingerGap.Fibre.singer_zmod_sq_fibreCard_sum
#print axioms SingerGap.Fibre.singer_zmod_support_deficit
