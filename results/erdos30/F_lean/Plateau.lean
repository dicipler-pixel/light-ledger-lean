import SidonCert

namespace SidonCert

open Finset

/-- Translation of an integer finite set. -/
def shift (t : ℤ) (A : Finset ℤ) : Finset ℤ := A.image (fun a => a + t)

@[simp] theorem card_shift (t : ℤ) (A : Finset ℤ) : (shift t A).card = A.card := by
  apply Finset.card_image_of_injective
  intro a b hab
  dsimp at hab
  linarith

theorem sumSidon_shift {t : ℤ} {A : Finset ℤ} (hA : SumSidon A) :
    SumSidon (shift t A) := by
  intro a ha b hb c hc d hd habcd
  obtain ⟨a₀, ha₀, rfl⟩ := Finset.mem_image.mp ha
  obtain ⟨b₀, hb₀, rfl⟩ := Finset.mem_image.mp hb
  obtain ⟨c₀, hc₀, rfl⟩ := Finset.mem_image.mp hc
  obtain ⟨d₀, hd₀, rfl⟩ := Finset.mem_image.mp hd
  have heq : a₀ + b₀ = c₀ + d₀ := by linarith
  simpa using hA a₀ ha₀ b₀ hb₀ c₀ hc₀ d₀ hd₀ heq

theorem diffSidon_shift {t : ℤ} {A : Finset ℤ} (hA : DiffSidon A) :
    DiffSidon (shift t A) :=
  (diffSidon_iff_sumSidon _).mpr <|
    sumSidon_shift ((diffSidon_iff_sumSidon _).mp hA)

theorem diffSidon_of_subset {A B : Finset ℤ} (hsub : A ⊆ B) (hB : DiffSidon B) :
    DiffSidon A := by
  rw [diffSidon_iff_sumSidon] at hB ⊢
  intro a ha b hb c hc d hd heq
  exact hB a (hsub ha) b (hsub hb) c (hsub hc) d (hsub hd) heq

/-- Translate a nonempty bounded set so that its minimum is exactly one. -/
theorem exists_normalized {M : ℤ} {A : Finset ℤ} (hne : A.Nonempty)
    (hsub : A ⊆ Finset.Icc (1 : ℤ) M) (hA : DiffSidon A) :
    ∃ B : Finset ℤ, B ⊆ Finset.Icc (1 : ℤ) M ∧ DiffSidon B ∧
      B.card = A.card ∧ 1 ∈ B ∧ ∀ x ∈ B, 1 ≤ x := by
  let m := A.min' hne
  have hmA : m ∈ A := A.min'_mem hne
  have hm : 1 ≤ m := (Finset.mem_Icc.mp (hsub hmA)).1
  let B := shift (1 - m) A
  have hcard : B.card = A.card := by simp [B]
  have hsid : DiffSidon B := diffSidon_shift hA
  have hone : (1 : ℤ) ∈ B := by
    apply Finset.mem_image.mpr
    exact ⟨m, hmA, by ring⟩
  have hlower : ∀ x ∈ B, 1 ≤ x := by
    intro x hx
    obtain ⟨a, ha, rfl⟩ := Finset.mem_image.mp hx
    have hma := A.min'_le a ha
    linarith
  have hBsub : B ⊆ Finset.Icc (1 : ℤ) M := by
    intro x hx
    obtain ⟨a, ha, rfl⟩ := Finset.mem_image.mp hx
    have ha' := Finset.mem_Icc.mp (hsub ha)
    have hma := A.min'_le a ha
    rw [Finset.mem_Icc]
    constructor <;> linarith
  exact ⟨B, hBsub, hsid, hcard, hone, hlower⟩

/-- A normalized `(k+1)`-set cannot occur two points after a jump from
`k-1` to `k`: its first and last gaps would both have difference one. -/
theorem no_normalized_large {N k : ℕ} (hN : 1 ≤ N) (hk : 2 ≤ k)
    (hprev : h N = k - 1) (hcur : h (N + 1) = k)
    {B : Finset ℤ} (hsub : B ⊆ Finset.Icc (1 : ℤ) ((N : ℤ) + 2))
    (hsid : DiffSidon B) (hcard : B.card = k + 1)
    (hone : (1 : ℤ) ∈ B) (hlower : ∀ x ∈ B, 1 ≤ x) : False := by
  have htop : (N : ℤ) + 2 ∈ B := by
    by_contra htop
    have hle : B.card ≤ h (N + 1) := by
      apply card_le_h ?_ hsid
      intro x hx
      rw [Finset.mem_Icc]
      have hu := (Finset.mem_Icc.mp (hsub hx)).2
      have hxne : x ≠ (N : ℤ) + 2 := by
        intro heq
        exact htop (heq ▸ hx)
      have hxlt : x < (N : ℤ) + 2 := lt_of_le_of_ne hu hxne
      constructor
      · exact hlower x hx
      · norm_num
        linarith
    rw [hcard, hcur] at hle
    omega
  have htwo : (2 : ℤ) ∈ B := by
    by_contra htwo
    let C := B.erase 1
    have hCsub : C ⊆ B := Finset.erase_subset _ _
    have hCcard : C.card = k := by
      dsimp [C]
      rw [Finset.card_erase_of_mem hone, hcard]
      simp
    have hCsid : DiffSidon C := diffSidon_of_subset hCsub hsid
    have hle : k ≤ h N := by
      rw [← hCcard, ← card_shift (-2) C]
      apply card_le_h ?_ (diffSidon_shift hCsid)
      intro x hx
      obtain ⟨a, ha, rfl⟩ := Finset.mem_image.mp hx
      have haB := hCsub ha
      have hane1 : a ≠ 1 := Finset.ne_of_mem_erase ha
      have hal : 1 ≤ a := hlower a haB
      have hau := (Finset.mem_Icc.mp (hsub haB)).2
      have hane2 : a ≠ 2 := by
        intro heq
        exact htwo (heq ▸ haB)
      have ha3 : 3 ≤ a := by omega
      rw [Finset.mem_Icc]
      constructor <;> linarith
    rw [hprev] at hle
    omega
  have hpen : (N : ℤ) + 1 ∈ B := by
    by_contra hpen
    let C := B.erase ((N : ℤ) + 2)
    have hCsub : C ⊆ B := Finset.erase_subset _ _
    have hCcard : C.card = k := by
      dsimp [C]
      rw [Finset.card_erase_of_mem htop, hcard]
      simp
    have hCsid : DiffSidon C := diffSidon_of_subset hCsub hsid
    have hle : k ≤ h N := by
      rw [← hCcard]
      apply card_le_h ?_ hCsid
      intro a ha
      have haB := hCsub ha
      have hal : 1 ≤ a := hlower a haB
      have hau := (Finset.mem_Icc.mp (hsub haB)).2
      have hanetop : a ≠ (N : ℤ) + 2 := Finset.ne_of_mem_erase ha
      have hanepen : a ≠ (N : ℤ) + 1 := by
        intro heq
        exact hpen (heq ▸ haB)
      rw [Finset.mem_Icc]
      constructor
      · exact hal
      · omega
    rw [hprev] at hle
    omega
  have hinj : Set.InjOn (fun p : ℤ × ℤ => p.1 - p.2) B.offDiag :=
    Finset.card_image_iff.mp hsid
  have hp : ((2 : ℤ), (1 : ℤ)) ∈ B.offDiag :=
    Finset.mem_offDiag.mpr ⟨htwo, hone, by norm_num⟩
  have hq : ((N : ℤ) + 2, (N : ℤ) + 1) ∈ B.offDiag :=
    Finset.mem_offDiag.mpr ⟨htop, hpen, by linarith⟩
  have heq : (2, 1) = ((N : ℤ) + 2, (N : ℤ) + 1) := by
    apply hinj hp hq
    dsimp
    ring
  have hfst := congrArg Prod.fst heq
  have hNzero : (N : ℤ) = 0 := by
    dsimp at hfst
    linarith
  have : N = 0 := by exact_mod_cast hNzero
  omega

/-- If `h` jumps from `k-1` at `N` to `k` at `N+1`, it cannot also jump
at `N+2`. This is the exact finite deletion lemma behind `h(587) = 28`
when used with the published order-28 optimum. -/
theorem h_eq_after_jump {N k : ℕ} (hN : 1 ≤ N) (hk : 2 ≤ k)
    (hprev : h N = k - 1) (hcur : h (N + 1) = k) : h (N + 2) = k := by
  apply le_antisymm
  · obtain ⟨D, hD, hcardD⟩ := h_attained (N + 2)
    rw [← hcardD]
    by_contra hnot
    have hkD : k + 1 ≤ D.card := by omega
    obtain ⟨A, hAD, hAcard⟩ := Finset.exists_subset_card_eq hkD
    have hDcert := mem_certificates.mp hD
    have hAsub : A ⊆ Finset.Icc (1 : ℤ) ((N + 2 : ℕ) : ℤ) := hAD.trans hDcert.1
    have hAsid : DiffSidon A := diffSidon_of_subset hAD hDcert.2
    have hAne : A.Nonempty := Finset.card_pos.mp (by omega)
    have hAsub' : A ⊆ Finset.Icc (1 : ℤ) ((N : ℤ) + 2) := by simpa using hAsub
    obtain ⟨B, hBsub, hBsid, hBcard, hone, hlower⟩ :=
      exists_normalized hAne hAsub' hAsid
    exact no_normalized_large hN hk hprev hcur hBsub hBsid
      (hBcard.trans hAcard) hone hlower
  · have hm := h_monotone (show N + 1 ≤ N + 2 by omega)
    rwa [hcur] at hm

/-- Conditional on the published order-28 optimal-ruler values translated
into `h`: the next value is proved exactly, without a search at `N = 587`. -/
theorem h587_of_tabulated (h585 : h 585 = 27) (h586 : h 586 = 28) : h 587 = 28 := by
  have ht := h_eq_after_jump (N := 585) (k := 28) (by norm_num) (by norm_num)
    (by simpa using h585) (by simpa using h586)
  norm_num at ht
  exact ht

#print axioms h_eq_after_jump
#print axioms h587_of_tabulated

end SidonCert
