# Edit 8 — WITHDRAWN. The quadratic in the proof of Thm 5.4(b) is correct.

**Status: withdrawn 24 Nov 2026, before anything was applied to the paper.** Kept as a file so the
claim is not silently deleted and so nobody repeats the mistake.

**What this edit used to say.** That the proof of Theorem 5.4(b) printed a quadratic with an extra `u²`
and that the arithmetic after it did not close, so the proof needed reworking rather than a one-symbol
patch.

**Why it was wrong.** It misread two symbols.

1. The paper writes *"Put `W = w′` and `r = √(E₀E_π)`"*. The edit set `r := E₀E_π` — the square. With
   the paper's `r`, `w′² − v′² = r²`, and `2W² − r² = w′² + v′²`, `W²(W² − r²) = w′²v′²`.
2. The paper writes *"Lemma 5.1 makes `w²` and `v²` the roots"* — the **opened** hoppings. The edit
   evaluated the quadratic at `w′²` and `v′²` — the **hidden Hermitian** ones.

With the paper's own reading, every step of the proof of (b) is an exact identity:

* `v² + w² = 2W² − r² + u²` (the `+u²` belongs there: `v² + w² = W² + v′² + u²`) and
  `v²w² = W²(W² − r²)`, so the printed quadratic is `(x − w²)(x − v²)`;
* `w² − v′² = ½(u² + r² + D)` exactly, with `δ = u² − r²` and `D = √(4W²u² + δ²)`;
* `F(D)F(−D) = W r²u²(W+r)²(W−r)(u²−r²)` exactly, so `F(D) = 0` forces `u² = r²`;
* on `u² = r²`: `s² = W/(W+u) = 1/(1+k′)` — the converse closes.

**The two numbers the edit printed** (`−0.031515`, and `−0.178485` — an earlier draft of this note carried
`−0.178356`, a transposition, corrected by the check swarm) are what the *wrong-roots* misreading computes:
they are `−21/200 ± 3√6/100`. The paper's quadratic vanishes at its own roots `{9/100, 1} = {v², w²}`.
Run [`../scripts/exit_v4_thm54_check.py`](../scripts/exit_v4_thm54_check.py) to see both side by side.

**What this does not change.** A8 stands: Thm 3.1(1)'s clause "and this needs no Hermiticity" is false,
and the paper's own `VOTKP.MatterDisk.idempotent_cross` proves the sentence it should have had. The
record is corrected in [`../formal/FAILURES.md`](../formal/FAILURES.md) A9, which now reads as a
withdrawal rather than as a defect.

**Lesson to keep.** Both misreadings replaced a symbol standing for `√(E₀E_π)` by that quantity itself,
and a subscript `′` by its absence. A defect found by substituting into another author's symbols has to
be checked against that author's own definitions before it is written down — twice here, once for each
symbol. The audit's dominant failure mode is propagation; this one was manufacture, and it is worse,
because it cost the author a day of doubt about a correct proof.
