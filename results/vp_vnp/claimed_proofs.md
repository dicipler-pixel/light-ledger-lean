# Claimed proofs of the tree bound that do not stand up

Two adversarial runs (13 + 8 members, two model families) produced three submissions claiming to
settle the tree bound `R ≤ 5/3`. None does. Recording them and exactly where each fails, so the
same argument is not re-attempted from scratch.

## Claim A — "$k \le 5$ suffices, checked exhaustively"

**Claim made.** `rank₋(G) ≤ 6`, hence a minimal counterexample (smallest support of a weight vector
`w ≥ 0` with `wᵀGw < 0`) has support `≤ 7`; "leaf-sibling splitting refines any family to a
dangerous minimal one without increasing `min Q`"; so `k ≤ 5` suffices, and exhaustive KKT
enumeration over cuts with `Φ ≤ 48` (181 partitions) gives `Q ≥ 0` for `k = 4` (1,918,852
families) and `k = 5` (14,466,948 families).

**Where it fails.**
1. *Arithmetic of the conclusion.* Support `≤ 7` requires ruling out `k = 6` and `k = 7`. The
   submission checks only `k = 4, 5`.
2. *The refinement step is asserted, not proved.* Splitting an edge changes the family, the Gram
   matrix and `min Q`; "without increasing `min Q`" is precisely what needs proof. The neighbouring
   operation starification can *increase* `Q` here (by 20/261), so the claim is not obvious.
3. *`rank₋(G) ≤ 6` is false for `G` itself.* `G = 10A₁ − 9A₂` with `A₁, A₂` Gram matrices of
   separation vectors, so `rank₋(G) ≤ rank(A₂) ≤ 48`. Computed: the Gram of 40 random splits has
   **14** negative eigenvalues, and 20 random splits already give 7.

**What survives.** The `Φ ≤ 48` restriction itself is unproved, so the `k = 4, 5` results are
conditional. But there is a real hint in the failure mode: over laminar families of size 6–20 the
Gram had **at most 3** negative eigenvalues in every sample, against 14 for arbitrary splits. A
"sparse certificate" lemma for laminar families (if `wᵀG_F w < 0` with `w ≥ 0` then some such `w`
has small support *within `F`*) may well be true and would be the natural repair.

## Claim B — "(*) reduced to a finite five-value case analysis"

**Claim made.** `Q = ⅛⟨L, 2WK − K∘K⟩`, hence `R ≤ 5/3 ⟺ 2W·tr(LK) ≥ tr(L(K∘K))`; this is reduced to
a `4×4` row/column formula with a finite case analysis, stated as a lemma.

**Status.** The identity is correct (see `kernel_form.py`), and so is the observation that `(*)`
fails outside the laminar world — the `5/2` cube placement has `Q = −720`, which is a useful check
that laminarity is essential. But the "finite five-value case analysis" is a restatement of the
missing `k`-wise step, not a reduction of it: the cases are indexed by quantities that range over
the laminar family, and no argument is given that the index set is finite of size five.

## Claim C — "identity Q = L²E[σ] closes it"

The coarea identity is correct (`check.md`), and the sharp case is understood: at the star
`σ = −24` at probability `2/3` and `+48` at `1/3`. But an identity is not an inequality:
`E[σ] ≥ 0` is the conjecture, restated.

## The pattern

All three fail the same way: a correct reformulation, then a step that assumes the reformulation is
closer to an inequality than it is. The two genuinely new verified facts to come out of the runs
were both *negative* (the cross term reaches `−68`; `2WK − K∘K` is not PSD, with minimum eigenvalue
`−31.6` at the star) plus one sharp positive at `k = 2` (ratio `≤ 0.9455`, equality only for
coincident splits).
