# Edit 11 — the [L] badges, reconciled with the package's own README

**Where:** two places in *The Weight Between and the Exit Line* v4 — Proposition 2.1 (line 59) and the
Status table (line 350). **Applied** in commit `6b66aa3`.

The package ships a table of exactly where each Lean grade lives (`README.md`, "Where each Lean grade
lives"), and the paper's badges disagree with it **in both directions**. That table is the authority; the
repair is to reconcile the two, not to add formality.

## The inventory (verified by reading the declarations)

| paper claim | in the package? | theorem |
|---|---|---|
| `Γ = 1 − 2ν` for the odds `z = (1−ν)/ν` | **yes** | `VOTKP.MatterDisk.bridge` (`g z = (z−1)/(z+1)`) |
| `Γ = tanh(ε/2)` | **no** — no `tanh` occurs in any of the five files | — (but `Fit.tanh_log_div_two` in *this* repository proves `tanh(log z / 2) = (z−1)/(z+1)`; citing it would restore the badge) |
| `ν(1−ν) = (1−Γ²)/4` | **yes** | `MatterDisk.census_square`; `MatterGas.square_offset_identity` |
| window `ν ∈ [δ,1−δ] ⇒ \|Γ\| ≤ 1−2δ` | **no** — no `δ` occurs anywhere; `gamma_bounds` gives only the strict `δ = 0` case `−1 < γ < 1` | — |
| Thm 3.1(1) | **yes** | `block_defect_identity` (Hermitian), `idempotent_cross` (no Hermiticity) |
| Thm 3.1(2) | **yes** | `boundary_bounds`, `boundary_le_local_defect`, `local_defect_le_quarter` |
| Thm 3.1(3), (4), (6) | **no** | — |
| Thm 3.1(5) | **yes** | `boundary_trace_zero_iff` |
| Thm 2.2 (Cayley domain), real cases | **yes** | `outside_rim`, `rim_distance`, `cayley_pole` |

## Repair 1 — Proposition 2.1, line 59

**As printed:** `… equivalently $|\Gamma|\le1-2\delta$ for real $\nu$. \grade{T}\grade{L}`

**Replace the grade by:** `\grade{T}` **and add, after the proposition,** either

> The algebraic identities `Γ = 1 − 2ν` and `ν(1−ν) = (1−Γ²)/4` are machine-checked
> (`MatterDisk.bridge`, `census_square`); the tangent form and the δ-window are proved here.

or, if the tanh half is to keep its badge, cite this repository's `Fit.tanh_log_div_two` and leave the
δ-window as [T]. Either way the window and the tanh must not share a badge with the odds identity.

## Repair 2 — the Status table, line 350

**As printed:**

> Weight between: split, order, two-sidedness, comparison, trace, local unitaries & [T][L] (Lean: algebraic subclaim)

**Replace by two rows:**

> Weight between: split, order, trace & [T][L] \\
> Weight between: two-sidedness, comparison, local unitaries & [T] \\

which is exactly what items 1, 2, 5 and items 3, 4, 6 already say at the item level.

## Repair 3 — the badge the table omits

The Cayley-domain row reads "Cayley domain (real cases also in Lean) & [T]" — no `[L]`, although the
README maps three theorems to it (`outside_rim`, `rim_distance`, `cayley_pole`). **Add `\grade{L}`.**

## Why bother

This is the one class of defect where the paper's own archive is the judge, and it is the class the author
has said matters most about formal credit: a badge should name what was checked. After repairs 1–3 the
status table can be checked line by line against `README.md`, and no reader has to guess which half of a
row the `[L]` covers.
