# Edit 13 — the signed offset needs `0 < C < I`

**Where:** *The Weight Between and the Exit Line* v4, §2, equation `eq:offset` and the sentence after it
(lines 64–68). **Applied** in commit `6b66aa3`.

**As printed:**

> Summed over the levels of the region, the rapidity is the signed offset
> `τ = Σ_ν ε_ν = Tr[log(I−C) − log C] = log det(I−C)/det C`,
> which for a number-conserving Gaussian state is `log P(N_A=0)/P(N_A=|A|)`. The reduced state is a product
> over the eigenmodes of `C`, so `P(0) = ∏(1−ν)` and `P(|A|) = ∏ν` [T].

**What fails.** `C = diag(0,1)` is a legitimate occupation list — one filled mode, one empty. Then
`det C = det(I−C) = 0` and `∏(1−ν) = ∏ν = 0`, so the printed identity is `0/0` and `log C`, `log(I−C)` are
both singular. The product formulas marked [T] are fine; it is the uncompensated ratio that is not.

**And there is no continuity repair.** Along `C_t = diag(at, 1−bt)` with `t` small,
`τ(C_t) = log(b/a) + log(1−at) − log(1−bt) → log(b/a)`: equal to `0` when `a = b` and to `log 2` when
`b = 2a`. Two admissible interior paths reach the same `C` with different limits, so no extended-real value
can be attached to the endpoint.

**Repair — one clause, and it is the hypothesis the paper already uses elsewhere.** Replace the opening of
the paragraph by

> For `0 < C < I` the rapidity, summed over the levels of the region, is the signed offset … which for a
> number-conserving Gaussian state is `log P(N_A=0)/P(N_A=|A|)`. (Thm 3.8 uses exactly this restriction.)
> Modes with `ν ∈ {0,1}` carry no offset; if they are present, remove them and require both probabilities
> to be nonzero.

Theorem 3.8 already says "Set `C = E†PE` with `0 < C < I`", so this is not a new hypothesis — it is the
same one carried three pages earlier, where the identity is first introduced.

Registered as **A12** in [`../formal/FAILURES.md`](../formal/FAILURES.md). Found by the v4 swarm's member
m7; verified here by sympy, including the two-path argument.
