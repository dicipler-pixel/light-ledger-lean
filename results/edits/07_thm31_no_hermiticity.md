# Edit 7 — Thm 3.1(1)'s "and this needs no Hermiticity" is false

**Where:** *The Weight Between and the Exit Line* v4, Theorem 3.1, item 1.

**Current:**

> (defect split) `F_A = T_A + X_A`; with `C² = C`, `X_A = A_C − A_C²`, and this needs no Hermiticity.

**Why it fails.** Take the corpus's own oblique idempotent, the one already in the shipped
exit-filter protocol:

$$C=\begin{pmatrix}2&1\\-2&-1\end{pmatrix},\qquad C^2=C,\qquad C\neq C^*.$$

Then `A_C = 2` so `A_C − A_C² = −2`; `T_A = (C − C²)_{AA} = 0`; and with the paper's own definition
`X_A = B_C B_C^*` we get `B_C = 1`, hence `X_A = 1`. The printed split therefore asserts `−2 = 1`.

**What is true.** Block multiplication gives `F_A = T_A + B_C E_C`, where `E_C` is the `(1,0)` block,
and for idempotents `B_C E_C = A_C − A_C²`. So the identity holds with `Y_A := B_C E_C`, and
`Y_A = X_A` exactly when `C = C*`. Thm 4.1 already uses `Y_A = BE` — the two sections disagree.

**Replace with either:**

> (defect split) `F_A = T_A + B_C E_C`, and for idempotents `B_C E_C = A_C − A_C²`.

or, keeping `X_A` as the Hermitian cross weight and dropping only the false claim:

> (defect split) `F_A = T_A + X_A` for `C = C^*`; for idempotents `X_A = A_C − A_C²`. (Off the
> Hermitian locus the split uses `B_C E_C`, not `B_C B_C^*` — see Thm 4.1.)

The second is smaller and keeps every later use of `X_A ≥ 0` and `X_A ≤ ¼` intact, since those are
already scoped to Hermitian `C`. The `[L]` grades stay valid: `boundary_posSemidef`,
`boundary_le_quarter_C` and `thermalDefect_projector` are all stated over Hermitian matrices.
