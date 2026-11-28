import Mathlib

namespace SidonCert

open Finset

/-- The usual Sidon condition: equal sums identify unordered pairs. -/
def SumSidon (A : Finset ℤ) : Prop :=
  ∀ a ∈ A, ∀ b ∈ A, ∀ c ∈ A, ∀ d ∈ A,
    a + b = c + d → (a = c ∧ b = d) ∨ (a = d ∧ b = c)

/-- An executable formulation: all ordered nonzero differences are distinct. -/
def DiffSidon (A : Finset ℤ) : Prop :=
  (A.offDiag.image (fun p : ℤ × ℤ => p.1 - p.2)).card = A.offDiag.card

instance : DecidablePred DiffSidon := fun A => by
  unfold DiffSidon
  infer_instance

private lemma diffSidon_iff_injOn (A : Finset ℤ) :
    DiffSidon A ↔ Set.InjOn (fun p : ℤ × ℤ => p.1 - p.2) A.offDiag := by
  exact Finset.card_image_iff

/-- The executable difference test is exactly the usual equal-sums property. -/
theorem diffSidon_iff_sumSidon (A : Finset ℤ) : DiffSidon A ↔ SumSidon A := by
  rw [diffSidon_iff_injOn]
  constructor
  · intro h a ha b hb c hc d hd habcd
    by_cases hac : a = c
    · left
      exact ⟨hac, by linarith⟩
    · right
      have hdb : d ≠ b := by
        intro heq
        apply hac
        rw [heq] at habcd
        linarith
      have hp : (a, c) ∈ A.offDiag := Finset.mem_offDiag.mpr ⟨ha, hc, hac⟩
      have hq : (d, b) ∈ A.offDiag := Finset.mem_offDiag.mpr ⟨hd, hb, hdb⟩
      have heq : (a, c) = (d, b) := by
        apply h hp hq
        dsimp
        linarith
      exact ⟨congrArg Prod.fst heq, (congrArg Prod.snd heq).symm⟩
  · intro h p hp q hq heq
    rcases Finset.mem_offDiag.mp hp with ⟨ha, hb, hab⟩
    rcases Finset.mem_offDiag.mp hq with ⟨hc, hd, hcd⟩
    have hsums : p.1 + q.2 = q.1 + p.2 := by
      dsimp at heq ⊢
      linarith
    rcases h p.1 ha q.2 hd q.1 hc p.2 hb hsums with hsame | hswap
    · exact Prod.ext hsame.1 hsame.2.symm
    · exact False.elim (hab hswap.1)

/-- All subsets of `{1, ..., N}`. Empty for `N = 0`. -/
def candidates (N : ℕ) : Finset (Finset ℤ) :=
  (Finset.Icc (1 : ℤ) (N : ℤ)).powerset

/-- The unpruned finite search contains exactly `2^N` subsets. -/
theorem card_candidates (N : ℕ) : (candidates N).card = 2 ^ N := by
  simp [candidates, Finset.card_powerset]

/-- The complete finite list of bounded Sidon candidates. -/
def certificates (N : ℕ) : Finset (Finset ℤ) :=
  (candidates N).filter (fun A => DiffSidon A)

/-- An executable definition of the finite maximum `h(N)`. -/
def h (N : ℕ) : ℕ := (certificates N).sup Finset.card

@[simp] theorem mem_candidates {N : ℕ} {A : Finset ℤ} :
    A ∈ candidates N ↔ A ⊆ Finset.Icc (1 : ℤ) (N : ℤ) := by
  simp [candidates]

@[simp] theorem mem_certificates {N : ℕ} {A : Finset ℤ} :
    A ∈ certificates N ↔ A ⊆ Finset.Icc (1 : ℤ) (N : ℤ) ∧ DiffSidon A := by
  simp [certificates]

/-- Upper-half soundness: every admissible Sidon set has size at most `h N`. -/
theorem card_le_h {N : ℕ} {A : Finset ℤ}
    (hsub : A ⊆ Finset.Icc (1 : ℤ) (N : ℤ)) (hA : DiffSidon A) :
    A.card ≤ h N := by
  exact Finset.le_sup (f := Finset.card) (mem_certificates.mpr ⟨hsub, hA⟩)

theorem certificates_nonempty (N : ℕ) : (certificates N).Nonempty := by
  refine ⟨∅, ?_⟩
  simp [DiffSidon]

/-- A sum-Sidon witness gives a lower bound without using the difference formulation. -/
theorem sumSidon_card_le_h {N : ℕ} {A : Finset ℤ}
    (hsub : A ⊆ Finset.Icc (1 : ℤ) (N : ℤ)) (hA : SumSidon A) :
    A.card ≤ h N :=
  card_le_h hsub ((diffSidon_iff_sumSidon A).mpr hA)

/-- Lower-half soundness: the computed value is attained by an actual set. -/
theorem h_attained (N : ℕ) :
    ∃ A ∈ certificates N, A.card = h N := by
  obtain ⟨A, hA, heq⟩ :=
    Finset.exists_mem_eq_sup (certificates N) (certificates_nonempty N) Finset.card
  exact ⟨A, hA, heq.symm⟩

/-- One packaged specification of both halves of an exact value of `h N`. -/
theorem h_spec (N : ℕ) :
    (∃ A, A ⊆ Finset.Icc (1 : ℤ) (N : ℤ) ∧ DiffSidon A ∧ A.card = h N) ∧
    (∀ A, A ⊆ Finset.Icc (1 : ℤ) (N : ℤ) → DiffSidon A → A.card ≤ h N) := by
  constructor
  · obtain ⟨A, hA, hcard⟩ := h_attained N
    exact ⟨A, (mem_certificates.mp hA).1, (mem_certificates.mp hA).2, hcard⟩
  · intro A hsub hs
    exact card_le_h hsub hs

/-- Monotonicity, proved by reusing the attaining set in the larger interval. -/
theorem h_monotone {M N : ℕ} (hMN : M ≤ N) : h M ≤ h N := by
  obtain ⟨A, hA, hcard⟩ := h_attained M
  rw [← hcard]
  apply card_le_h ?_ (mem_certificates.mp hA).2
  intro x hx
  have hx' := (mem_certificates.mp hA).1 hx
  rw [Finset.mem_Icc] at hx' ⊢
  exact ⟨hx'.1, hx'.2.trans (Int.ofNat_le.mpr hMN)⟩

end SidonCert
