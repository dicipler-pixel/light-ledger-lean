# Edit 12 — the "dimer limit" [V] number credits the script with a check it does not make

**Where:** *The Weight Between and the Exit Line* v4, §5.4 evidence (line 326) and `README.md` line 27.
**Applied** in commit `6b66aa3`, tightened in `7724651` (the sentence now points at Theorem 5.4(c) rather
than at an unshipped check).

**As printed (line 326):**

> Script `s15_exit_ladder_v2` returns `|θ−π/2| ≤ 6.7×10⁻¹⁶` on the line at six values of `v`, and the
> dimer limit to `2.2×10⁻¹⁶` [V].

**As printed (README, the `s15` row):** "… the in/out verdict, **the dimer limit**, the exit line, …"

**What the script does** (`s15_exit_ladder_v2.py`, the block after the 200-point loop):

```python
# exact dimer case v=0
md=0
for u in [0.1,0.3,0.5,0.6,0.7,0.75,0.9]:
    D,th,p=predict(0.0,1.0,u)
    md=max(md,abs(th-2*np.arcsin(u)))
```

It calls `predict` — the elliptic formula — at `v = 0` and compares its `θ` with `2 arcsin(u/w)`. That is
the formula's own `k → 0` limit, computed against itself: at `v = 0`, `k = 0`, `K = π/2`, `F(φ|0) = φ`,
`s = u/w`, so `θ = 2 arcsin(u/w)` identically. No `block`, no `measure`, no eigensolver, no occupation,
no logarithm, no count of levels off `{0,1}`, no `Γ`. **So `2.2×10⁻¹⁶` is an internal consistency test of
the implementation, not evidence for Theorem 5.4(c).**

**Repair — narrow the sentence, and keep the number for what it is:**

> Script `s15_exit_ladder_v2` returns `|θ−π/2| ≤ 6.7×10⁻¹⁶` on the line at six values of `v`; its dimer
> branch checks the `k = 0` reduction `θ = 2 arcsin(u/w)` to `2.2×10⁻¹⁶`. The dimer spectrum itself is
> checked separately: at `v = 0` the block is `C_R = [ν] ⊕ P_d ⊕ …` with `P_d² = P_d`, the single level has
> `Γ = iu/√(w²−u²)`, and it crosses the rim exactly at `w² = 2u²` [V].

and README: "… the in/out verdict, the `k = 0` phase identity, the exit line, …".

**Why the replacement is stronger, not weaker.** The dimer computation was carried out in full during this
pass (swarm member m16): the direct sum is exact, `P_d` is a projector, `Γ = iu/√(w²−u²)`, the crossing is
unique at `w² = 2u²`, and at `u = 1/√2` one gets `Γ = i` exactly with `E(0)E(π) = 1−u² = u²`. So the paper
can have a real check of (c) in place of a tautology, and the `[V]` badge would then be earned by the
computation it points at.

**Class.** This is the second evidence-scope defect in this paper (the first is the abstract's
"residual below `8×10⁻¹²`" against its own `8.37×10⁻¹²`). Both are cases where the printed sentence claims
more than the printed evidence shows, and both are fixed by narrowing the sentence to the evidence —
never by deleting the evidence.
