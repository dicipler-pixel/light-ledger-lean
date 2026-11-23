# Join 1, dictionary verdict: **COROLLARY, conditionally — not SAME**

## Scope of the verdict

The intended finite YM inertia argument is a corollary of the Schur dictionary **after adding the physical comparison data, the Schur-complement inertia hypothesis, and Haynsworth additivity**. It is not the same theorem as `LightBridges.boundary_lift_identity`, and the corpus lift does not imply the YM conclusion without those additions.

The three extracted YM Lean theorems are general-purpose lemmas, not individually special cases of the corpus identity:

* `positive_subspace_mono` and `negative_trial_antitone` transfer signs under **Loewner order**;
* `one_negative_index_of_opposite_subspaces` is an abstract finite-dimensional real quadratic-form criterion;
* `boundary_lift_identity` proves a rectangular matrix pullback equality and says nothing about order, dimension, signature, or radical.

No Haynsworth theorem is proved in this direction. The report identifies precisely where the separate SCHUR-LEAN result is required.

## Exact dictionary

Avoid the clash between the physical matrix `A` and the eliminated block called `A` in the corpus/Haynsworth formula. Write the finite-cutoff physical operator at energy `z` as

\[
H-zI=\begin{pmatrix}F&C\\C^\dagger&E\end{pmatrix},\qquad
F=A_{\rm phys}-zI_m,\quad E=D-zI_h,
\]
and suppose `E` is positive definite, with `R=E⁻¹`. The finite YM Schur complement is

\[
S(z)=F-C R C^\dagger=A_{\rm phys}-zI_m-B(D-zI_h)^{-1}B^\dagger,
\]
where physically `C=B`. The dimensions are finite in this join: `m` retained and `h` hidden.

Swap the two blocks before using the corpus formula, whose eliminated block is the upper-left block. The dictionary is:

| Corpus / Haynsworth notation | Finite YM object |
|---|---|
| full matrix `L` | `[[E,C†],[C,F]]`, i.e. `H-zI` after swapping blocks |
| eliminated positive block `A` | `E=D-zI_h`, **not** `A_phys` |
| coupling block `B` | `C†` |
| lower-right block `D` | `F=A_phys-zI_m` |
| explicit inverse `X` | `R=E⁻¹` |
| Schur complement `Z` | `S(z)=F-C R C†` |
| rectangular lift `W` | `U=[-R C†; I_m]` |
| selector `J` | `[0; I_m]` |
| retained index `k` | the finite `m`-dimensional retained space |

With these definitions,

\[
LU=JZ,\qquad U^\dagger J=I_m,
\]
so `LightBridges.boundary_lift_identity L U J Z` yields

\[
U^\dagger L U=Z=S(z).
\]

The two premises are not optional. The first uses `E R=I` (the corpus's `schur_interior_residual`) and the definition of the complement (`schur_boundary_residual`). In finite dimension `E.PosDef` supplies invertibility (`Matrix.PosDef.isUnit`), but the code still has to provide the inverse identities and the block/permutation bookkeeping.

The YM objects dictionary is then:

| YM notation | Object in this join |
|---|---|
| `K` in `positive_subspace_mono` | lower comparison matrix `K(z)` |
| `S` in `positive_subspace_mono` | the Schur complement `S(z)` |
| `T` | coordinate matrix of the certified `(m-1)`-dimensional positive trial subspace for `K(z)` |
| lower `S` in `negative_trial_antitone` | `S(z)` |
| upper `A` in `negative_trial_antitone` | `F=A_phys-zI_m` |
| `x` | negative upper-comparison trial vector |
| `Q` in `one_negative_index_of_opposite_subspaces` | the real quadratic form of `S(z)` |
| `V` | `range T` |
| `W` | the line spanned by `x` |

In particular, `Q` is initially the form of the **finite Schur complement**, not the form of the full `H-zI`. Applying the count theorem directly to the full operator would require a codimension-one positive subspace of the full `m+h` dimensions, which `U ∘ T` does not generally provide.

## How the conditional corollary works

Assume the following finite real data (the real-symmetric restriction is discussed below):

1. `E=D-zI_h` is positive definite.
2. `K(z) ≤ S(z) ≤ F` in the scoped `MatrixOrder`, equivalently both differences are positive semidefinite by `Matrix.le_iff`.
3. `T : Matrix m c ℝ` is injective, `c` has finrank `m-1`, and `(Tᵀ K(z) T).PosDef`.
4. `x` is a trial vector with `xᵀ (F *ᵥ x) < 0`.

Then:

* `positive_subspace_mono K(z) S(z) T` proves `(Tᵀ S(z) T).PosDef`.
* `negative_trial_antitone S(z) F x` proves `xᵀ (S(z) *ᵥ x) < 0`.
* Interpreting the first conclusion on `V=range T`, and taking `W=span {x}`, gives the inputs to `one_negative_index_of_opposite_subspaces` for `Q=S(z).toQuadraticForm'`.

That last interpretation needs small but genuine glue: matrix `PosDef` on `TᵀST` gives positive-definiteness of the restricted quadratic form, injectivity of `T` gives its finrank, and a strictly negative vector gives a one-dimensional negative-definite line. In particular `x ≠ 0`, since the zero vector has value zero. These routines are not stated in the three extracts.

The YM count theorem now gives

\[
\operatorname{sigNeg} Q_{S(z)}=1,
\qquad \operatorname{finrank}\operatorname{radical}Q_{S(z)}=0.
\]

Since `E>0`, its positive, negative, and radical counts are respectively `h`, `0`, and `0`. **This is exactly where Haynsworth is needed:** full block congruence and inertia additivity, after undoing the block swap, give

\[
\operatorname{sigNeg} Q_{H-zI}=0+1=1,
\qquad \operatorname{finrank}\operatorname{radical}Q_{H-zI}=0.
\]
The inertia sum identity then gives `sigPos Q_(H-zI)=m+h-1`. At the level of the physical written argument, this is one simple eigenvalue below `z` and no kernel at `z`; the spectral wording additionally requires the usual finite Hermitian eigenvalue/inertia interpretation.

Thus the join is: **corpus Schur dictionary + YM finite certificate + Haynsworth**, not merely corpus lift = YM certificate.

## Why the extra hypothesis is necessary

Take scalar blocks `A=(1)`, `B=(0)`, `D=(0)`. Then `A` is positive definite, all Schur-lift equations hold, `S=(0)`, and Haynsworth is true. But the full form `diag(1,0)` has zero negative directions and a one-dimensional radical. It does **not** satisfy the YM conclusion `sigNeg=1 ∧ radical=0`.

Equivalently, one must assume the YM subspace hypotheses (or directly `sigNeg S=1` and zero radical for `S`). Positive-definiteness of the eliminated block and the Schur identity alone cannot manufacture a negative direction.

## What must be true of the physical matrices

For the extracted finite real YM theorems to instantiate this corpus theorem, one needs all of the following.

1. **Finite cutoff.** The corpus theorem and the proposed Haynsworth target are finite-dimensional. The physical written YM setup allows an unbounded `D` on an infinite hidden space; that is not instantiated by this finite Lean join. It needs either a finite hidden cutoff or a separate operator-domain theorem.
2. **Positive eliminated hidden block.** On a finite cutoff, `D ≥ dI` and `z<d` (in Loewner/spectral order) must give `(D-zI).PosDef` and an explicit inverse. All resolvent denominators used to prove the comparison must be positive.
3. **Hermitian/real compatibility.** The corpus identity is over `ℂ`, while the extracted comparison and signature theorems are over `ℝ`. A direct joint Lean assembly needs real symmetric finite matrices, with a real-to-complex map for the corpus theorem, or a complex-Hermitian inertia/count analogue. Realifying a complex vector space doubles real dimension, so `sigNeg=1` must not silently be identified with one complex negative eigenvalue.
4. **Actual Loewner comparisons.** The physical estimate must prove `K(z)≤S(z)≤A_phys-zI`, including `K_res(z)≤S(z)`. These are not consequences of `boundary_lift_identity`. `MatrixOrder` must be open; otherwise `≤` on matrices can be misread as the entrywise order.
5. **Certified trial geometry.** The LDL certificate must provide an injective coordinate matrix `T` of rank `m-1` and `(TᵀKT).PosDef`; the upper trial must provide the strictly negative vector. The range/line and finrank conversions described above must be supplied.
6. **Full hidden-space floor where used.** The pinned YM source explicitly says that the spatial `K_res≤S` estimate uses the entire hidden-space floor; an estimate only on states reached by `B†` is insufficient.

The pinned YM document itself states that assembly from the actual gauge matrices and exact LDL witnesses into one real quadratic form, the operator domains, and the full physical `K_res≤S(z)` hypothesis remain outside the public Lean statements. This report therefore does not claim a completed physical-gauge instantiation.

## Missing lemmas, in order

1. **Principal missing theorem:** finite Haynsworth additivity `inertia_add_schur`, including Sylvester invariance and the radical consequence. The rectangular corpus identity alone is only the Schur restriction, not full block diagonalization or an inertia theorem.
2. **Assembly glue:** the real/complex and block-permutation adapter; the identification of `UᵀLU` with restriction of the quadratic form; range finrank from injectivity; and construction of a negative-definite line from one negative trial vector.
3. **Physical inputs (not universal lemmas):** finite cutoff and domain management, positive `D-zI`, and the actual comparison/trial witnesses.

## Lean verification performed

No new theorem is claimed by this dictionary direction. The supplied source signatures and the exact current Mathlib API were checked with `Checks.lean`; the complete output is in `Checks.out`.

Command:

```bash
LEAN_PATH="../../../.scratch/build:${LEAN_PATH}" lean Checks.lean
```

Result: exit code `0`, no diagnostics. Relevant output (abridged only by omitting universe parameters and repeated signature lines):

```text
LightBridges.boundary_lift_identity ... :
  Wᴴ * L * W = Z
Matrix.le_iff ... : A ≤ B ↔ (B - A).PosSemidef
Matrix.PosDef.isUnit ... (hM : M.PosDef) : IsUnit M
Matrix.toQuadraticForm' ... : QuadraticForm R (n → R)
QuadraticForm.sigPos_add_sigNeg_add_radical ... :
  sigPos Q + sigNeg Q + Module.finrank 𝕜 Q.radical = Module.finrank 𝕜 M

'LightBridges.boundary_lift_identity' depends on axioms: [propext, Classical.choice, Quot.sound]
'LightBridges.schur_interior_residual' depends on axioms: [propext, Classical.choice, Quot.sound]
'LightBridges.schur_boundary_residual' depends on axioms: [propext, Classical.choice, Quot.sound]
'Matrix.PosDef.isUnit' depends on axioms: [propext, Classical.choice, Quot.sound]
'QuadraticForm.sigPos_add_sigNeg_add_radical' depends on axioms: [propext, Classical.choice, Quot.sound]
'QuadraticMap.Equivalent.sigPos_eq' depends on axioms: [propext, Classical.choice, Quot.sound]
'QuadraticMap.Equivalent.sigNeg_eq' depends on axioms: [propext, Classical.choice, Quot.sound]
```

Current-version API note: `#check Matrix.toQuadraticForm` and `#check QuadraticForm.sigPos` fail; the installed names are `Matrix.toQuadraticForm'` and root `sigPos`/`sigNeg`. This is a naming correction, not a weakened target.

The YM declarations were read from the verbatim extracts specified by the task, not rebuilt locally. The compiled checks above cover the corpus and Mathlib side only.

## Sources

* `LightBridges/Boundary.lean`, especially `schur_interior_residual`, `schur_boundary_residual`, and `boundary_lift_identity`.
* The task's verbatim extracts `.scratch/fit/ym/SchurInertiaComparison.lean.txt` and `SchurInertiaCount.lean.txt` (YM commit `e81bbc7`).
* Pinned YM scope document: <https://raw.githubusercontent.com/dicipler-pixel/yang-mills-lean/e81bbc75f839b8a856afc89d4713b5e2a7e78358/SCHUR_INERTIA_BRIDGE.md>. It supplies the physical orientation `S(z)=A-z-B(D-z)⁻¹B†`, the Loewner comparisons, and the explicit formalization boundary quoted above.
* Installed Mathlib sources `Mathlib.Analysis.Matrix.Order` and `Mathlib.LinearAlgebra.QuadraticForm.Signature`; their active signatures were checked by Lean rather than inferred from the spec.
