# Edit 5 — the saturation sentence gets its scope

**Where:** *The Weight Between and the Exit Line* v4, abstract, and Proposition 3.9.

**Current:** "Two preparations with the same census, offset, cross weight and coupling saturate this
bound in opposite directions."

**Replace with:**

> Two preparations with the same census, offset, cross weight and coupling saturate this bound in
> opposite directions — **an example, not a consequence of the data**.

**Why.** Proposition 3.9 is an existence statement and it is correct: I verified the exhibit
independently (`τ± = ∓2 artanh(sin 2ωt)`, `τ̇²/(4gS) = 1` to `10⁻¹⁰` for both signs at three times,
`ω = 0.7`). What the sentence does *not* say — and a reader will hear — is that the four data force
the saturation. They do not, and the reason is structural: for fixed `P`, `[H,P]` depends only on the
off-diagonal block `B = PH(1−P)`, so the data see `(C, ‖B‖)` while the ratio `R = τ̇²/(4gS)` sees
the *pair* `(C, B)`. A norm does not fix a shape, and `C = E†PE` does not fix `P`.

A random collision search for a counterexample to the stronger reading failed for the right reason
(codimension six: 59,557 distinct data vectors from 59,558 samples), so the counterexample has to be
constructed, not found — see `results/saturation_hunt.md`. Adding the parenthesis costs one clause
and makes the claim exactly what the proof gives.
