# Swarm `smx1ia8oo` — "make (I) uniform in q" — 8 of 8 accepted

Model `moonshotai/kimi-k3.1-pro`, 180 minutes, eight directions. Copied here from `.ultramath/` so the
record has durable paths. My replay of each is in the last column; nothing here is accepted on a member's
word alone.

| lane | what it establishes | my replay |
|---|---|---|
| d8, m6 | **the sharp one-inequality reduction, and the first no-go.** `V < (1−δ)λ ⟹ λ > δ` and `Pr(W>0) > δ` (Bernoulli-sharp, degenerate `λ=V=0` excluded by the strict form). And: the ensemble `{1,2,4,…,2k−2}` satisfies gap sum, distinctness, the Lipschitz bound and the whole telescoping chain, yet has `λ_r = 0` above `2k−2` | chain re-derived by hand; ensemble sums checked at `k = 4,10,42,132,257` (`13,91,1723,17293,65793` all exactly `v`) |
| d3, m4 | **a proved gap ceiling.** `|Ê(n)|² = q` and a Fejér kernel give every window of `2h−1` a point of `E`, hence **every gap ≤ `R_q = 2⌊√q v/(k+√q)⌋+1 < 2q^{3/2}+2`**; with telescoping, `(I)` at `c ≤ 1/2` follows from `P₀ ≥ A q^{−c}`. Plus `λ_3 = k−2` exactly | Fejér argument checked line by line; bound verified on 14 `q` (`3454 ≤ 7713` at `q=256`); `λ_3 = k−2` on all 14 |
| d4, m1 | **the best reduction: existence free.** `Y = H_{r−1} = Σ_{s≥r}W_s`, `A = EY = vP₀(r−1)`; `Var(Y) ≤ C A²` gives `Pr(Γ≥r) ≥ 1/(1+C)` **and** `λ_r ≥ 1/(1+C)`, with the strict form forcing `A > 0` | `Y`'s moments computed exactly over the distinct images: `C = 0.015–0.094` at `c=0.5`, `0.62–3.34` at `c=1` over `q = 25…256` |
| d2, m2 | **the second-order no-go.** `E S₂ = v(1+2Σp_s)`, `Σ r λ_r = (v+E S₂)/2`, `S₂ ≥ v²/k + k(k²−1)/12`; and a rational **mixture matching the random-subset `S₂` exactly** (`(7/15)·63 + (8/15)·57 = 299/5` at `t=1`) with `λ_r = 0` above `3k−5` | verifier run (all `t = 1..60` pass); the `t=1` mixture checked by hand |
| d5, m5 | **independent re-derivation** of the Fejér cap and Theorem A, plus a `q=4` obstruction: the pair-pattern sum exceeds the independent model by `19/6`, so no termwise Bonferroni or negative-association comparison can give the vacancy bound | verifier run (`ALL CHECKS PASSED`, six `q=4` witnesses, total `36/19`); histogram consistent |
| d7, m7 | **the composition executed.** `λ_r ≥ vV/(R_q−r)` with the ladder's certificate `V ≤ p_r`; at `(64,559)`, `V = 179365/6554773368` gives `λ ≥ 179365/14177592 = 0.012651` against a true `1/72` — ratio **0.911** | reproduced the whole row (`Γ_max=568`, `p_558=5/149796`, `p_559=1/33288`, `λ_559=1/72` exactly) |
| d6, m3 | **where the higher moments live.** For prime `v`, `F_j` reduces to unit-restricted **multi-ratio intersections**; pairwise is exactly `j=2`. Witness: on `[0,1,3,8,12,18] ⊂ Z₃₁` the triples `(1,6,17)` and `(1,3,8)` both have unit pairs `(1,2,2)` with triple counts `0` and `1` | witness reproduced; **and its scope corrected**: on the certified representation `[1,5,17,22,23,25]` all 4495 triples show **zero** such classes, so the claim holds only uniformly in the representation |
| d1, m8 | **the independent surface** for `q ∈ (128,256]`, `t ≤ 10`, 260 cells, with explicit KKT optimality certificates (468 nontrivial optima + 26 degree-one) | **260 of 260 cells agree with my own independent surface, zero disagreements**; deviation histograms identical `{−2:9, −1:3, 0:245, +1:2, +2:1}`; the three cells it asked me to replay — `(169,10)=21`, `(256,2)=4`, `(163,9)=15` — all confirmed |

## What (I) now is, in one place

**Two proved no-gos.** First-order data (gap sum, distinctness, Lipschitz, telescoping) is insufficient
(m6). Second-order data — including the random-subset `S₂` matched exactly — is insufficient (m2). So
**third-order or genuinely cross-image input is necessary**, and m3's multi-ratio tensors are where it
lives.

**Three reductions, with measured constants.**

1. Fano margin `Var(W_r) < (1−δ)EW_r`: `δ = 0.11` at `c = 1`. Needs `(I)`-adjacent positivity (supplied
   only because `EW_r > 0` is not automatic).
2. Vacancy + Fejér cap: `(I)` at `c ≤ 1/2` ⟸ `P₀ ≥ A q^{−c}`, with `R_q < 2q^{3/2}+2` **proved**. Unproved:
   the vacancy bound. For `c ∈ (1/2,1)` the standing target is the local-decay alternative
   `p_{r+L} ≤ (1−θ)p_r` with `L ≤ Bq`.
3. Concentration `Var(H) ≤ C A²`: `C ≤ 3.4` measured, and **no positivity hypothesis is needed** because
   `A > 0` is what the ladder certifies anyway.

**The diagnostic that decides where to work.** At `(64,559)` the certificate contributes `V/p_r = 0.596`
and the telescoping `0.911`. The summation is not the lossy step; **the ladder's certificate is**. So the
next move is to improve the ladder's efficiency `value(m*)/P₀` (median `0.352` over 108 cells, `0.31–0.41`
in the `t = 4…8` window, collapsing to `0.003` at `t = 12`), not to sharpen any inequality downstream.

**And the surface.** 446 rows to `q = 256`, 437 decided on both sides: `m* = 2t−1` **exactly for `t ≤ 5`,
180 rows of 180**, with the deviation a function of `t` alone and growing to `−4` by `t = 12`.
