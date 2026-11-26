# Edit 7 — Thm 3.1(1)'s "and this needs no Hermiticity" is false

**Where:** *The Weight Between and the Exit Line* v4, Theorem 3.1, item 1. **Applied** in commit
`6b66aa3`; the wording was corrected in `609ea34` after the check swarm found `B_CD_C` to be `a×b`.

**Current:**

> (defect split) `F_A = T_A + X_A`; with `C² = C`, `X_A = A_C − A_C²`, and this needs no Hermiticity.

**Why it fails.** Take the corpus's own oblique idempotent:

$$C=\begin{pmatrix}2&1\\-2&-1\end{pmatrix},\qquad C^2=C,\qquad C\neq C^*.$$

Then `A_C = 2` so `A_C − A_C² = −2`; `T_A = (C − C²)_{AA} = 0`; and with the paper's definition `X_A = B_C B_C^*`
we get `B_C = 1`, hence `X_A = 1`. The printed split asserts `−2 = 1`.

**What is true.** Write `C = [[A, B],[E, D]]` with `E` the `(2,1)` block — Theorem 4.1's naming.
Block multiplication gives

$$F_A = T_A + BE,$$

and for idempotents `BE = A − A²`. **Do not write `B_CD_C` here**: in §3 the paper's `D_C` is the `(2,2)`
block (the `(2,1)` block is written `B_C^*`), so `B_CD_C` is `a×b` and not an `a×a` object at all.
A first draft of this edit did write it that way; the check swarm caught it — on the paper's own witness
`C = [[2,1],[−2,−1]]`, `B_CD_C = −1` while `A_C − A_C² = BE = −2`.

**Replace with — this wording only.** An earlier draft of this edit offered a first alternative that
replaced `X_A` by `Y_A` *throughout* §3. It is inadmissible: items (2) and (4) are derived from item (1).
The paper's own proof says "Then (1) gives the two comparisons, and `F_A = ¼I − (A_C − ½)²`, so
`‖B_C‖² = ‖X_A‖ ≤ ¼`" and then "By min–max, `λ_j(X_A) ≤ λ_j(F_A)`". Deleting `X_A` from (1) removes the
object those two items are about. The second wording is the one to use:

> (defect split) `F_A = T_A + X_A` for `C = C^*`; for idempotents `X_A = A_C − A_C²`. (Off the Hermitian
> locus the split uses `B_C D_C`, not `B_C B_C^*` — see Thm 4.1.)

**Two cautions, both from checking.**

* **Every symbol here is a collision hazard.** Thm 4.1 writes the blocks `A, B, E, D`; the paper already
  spends `E` on an isometry (Thm 3.8) and `D_C` on the `(2,2)` block, so neither a fresh `E_C` nor a reused
  `D_C` works. The wording that was applied names the object by description and cross-refers to Theorem 4.1
  instead.
* **"`Y_A = X_A` exactly when `C = C^*`" is false** — it holds in one direction only. `C = [[1,0],[1,0]]`
  is idempotent and not Hermitian, yet `B_C = 0`, so `Y_A = X_A = 0`. The correct statement is that
  `Y_A = X_A` **when** `C = C^*`; the converse fails whenever `B_C = 0`.

**The Lean grades survive, but not for the reason an earlier draft gave.** `boundary_posSemidef` has no
hypothesis on `C` at all; `thermalDefect_projector` assumes only `C*C = C`; only
`boundary_le_quarter_C` carries `0 ≤ C ≤ 1`. So it is *not* true that all three are Hermitian-scoped —
two of them are stated more generally than the paper's setting. What matters for this edit is that
`boundary` in Lean *is* `B_C B_C^*`, so replacing `X_A` by `B_C D_C` anywhere would falsify
`boundary_posSemidef` (at the witness above, `B_C D_C = −2` is not positive semidefinite) while leaving
`Y ≤ ¼` true. That is a second, independent reason to take the small wording.

**And the corpus already reads `X_A` as `B_C D_C` where it matters.** Appendix B prints
`'oblique_projector':{'C':oblique,'X_A':-2.,'Gamma_b':3.}` for this very matrix, and the shipped
`incoming_exit_filter_results.json` carries the same pair. Since `Γ_b = √(1−4λ)` forces `λ = −2`, the
protocol's `X_A` *is* `Y_A`; under the paper's §3 definition it would be `1`. So the disagreement is not
only internal to §3 versus §4 — the shipped numerical artifact is on §4's side. That is worth a footnote
in the paper: in the non-Hermitian protocol, `X_A` means the `(1,2)·(2,1)` product.
