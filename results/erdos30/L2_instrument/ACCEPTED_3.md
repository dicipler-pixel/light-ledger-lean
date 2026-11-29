# Swarm `smx1tu16z` — efficiency and concentration — 7 of 8 accepted (solved)

Model `deepseek/deepseek-v4.1-flash`, 180 minutes. Both targets were pushed; **five corrections came out,
three of them to my own published statements.**

| lane | result | my replay |
|---|---|---|
| d7, m7 | **the sharp LP, and a saturation theorem.** The constraints at `n > maxN` are vacuous for the objective but restrict the feasible set, so dropping them raises the value: `m*(25,5) = 8`, not 9. And `P(x) = Π_{j≤M'}(1−x/j)` with `M'` odd is feasible with `E[P(N)] = p_r` **exactly**, so `m_c ≤ √(2r)+2` for every difference set | `(25,5)` degree 8: `−5686/3427515` → `+1919/5524200`, reproduced to the digit; the polynomial argument re-derived by hand |
| d3, m1 | **a certificate for `λ_r` that reaches 98%.** `Pr(A=1,B=0) = λ_r/v` exactly, and the joint certificate `λ_r ≥ v(E[P₀(B)] + E[A·R(B)])` attains `3.4667` at `(25,2)` against a true `53/15` — **98.1%**, versus ~14% for the best ladder+telescoping bound | identity checked at three cells (`53/9765`, `41/19530`, `55/154413`); joint LP rebuilt from scratch, all three published values reproduced to the digit |
| d6, m3 | **a one-pass instrument, and the constants.** Gap histogram over `φ(v)/(3m)` images gives `λ_r` and `p_r` for every `r` in 21 s; `F₂ = r(r−1)/v` exactly hypergeometric, so no second-order proof of the vacancy bound exists; `p_r q^c ∈ [0.894, 0.992]` at `c = 0.5`; ~~min over images of `Γ ≥ 0.635 q ln q`~~ **CORRECTED 29 Nov: `0.635` is false.** The true minimum over images is `0.6347` at `q = 163`, `0.6315` at `q = 431`, `0.6262` at `q = 433`, global min `0.6261818` over 188 prime powers `q ≤ 2003` — so `λ_r ≥ 1` with no averaging at `c ≤ 0.626`, on that range only (swarm `smx22zblu` m8; I reproduced `q = 163, 431, 433` from a from-scratch finite-field construction) | instrument outputs match my exact `q=64` values; the min-`Γ` claim verified on nine `q` (`185 ≥ 169.0` at `q=64`, `990 ≥ 901.4` at `q=256`) — but those nine were not the extremum, and the claim as written was false |
| d1, m2 | **the efficiency curve, and my `0.596` was wrong.** `eff(m*)` median 0.389, `value(2t+3) ≥ 0.9555 p_r`; `m(eff ≥ 1/2) − m* ≤ 2`, flat in `t` and `q`. At `(64,559)` the certificate is `0.9109 p_559` and the telescoping is **exact** (`v p/(R−r) = 1/72 = λ_559`). `slack(m) = Σ p_n|P_m(n)|`. And `m_c = maxN + [maxN even]` exactly | three cells missing from my surface, computed from scratch: `(11,4) = 8`, `(13,4) = 9`, `(32,5) = 8` |
| d4, m8 | **the right benchmark, and the first data past `q = 256`.** `p_hyp = C(v−r,k)/C(v,k)` is the **exact** random-subset vacancy; `p_r/p_hyp` min/median/max `0.9756/1.0038/1.0471` at `c=0.5`, `0.8578/0.9783/1.4475` at `c=1`. Three new sets built at `q = 257, 263, 269` | I rebuilt `q = 263` myself: all **69432** differences distinct, 54432 images enumerated, `p_r/p_hyp = 0.9683` to the digit |
| d5, m6 | **the cross-review harness, and two constants of mine were artefacts.** It replayed the whole ledger digit for digit, then showed my `c₂ = 0.12` was measured where `r` is nearly the largest gap (`r/Γ` up to 0.96) rather than at the prize's `r/Γ ≈ c/2`, and that `eff_model(2t+1)` falls with `t` | recomputed at fixed `c`: the ratio is `0.8626–1.1112` (`c=0.5`), `0.8824–1.2344` (`c=0.75`), `0.9673–1.5776` (`c=1`), so `c₂ ≥ 0.86` ✓ |
| d2, m4 | **the exact concentration decomposition.** For `0<e<L`, `Σ_a I_L(a)I_L(a+e) = H_{L+e}` **exactly** — the overlap band is purely marginal, and **all four-point input sits in `|d| ≥ L`**, the band that is negative in **484 of 485** cells. `C = (1+2B)/A − P + D`, measured `max (1+2B)/A = 3.774380`, so `Var ≤ 3.78 A²` given `D ≤ 0`, against the measured `3.3434` | the set-identity verified directly at `(25,50)` for `e = 1,2,5,20,49`, exact on both sides |

**Net effect of the five corrections.** `m*` is overstated by the `n ≤ k` LP in about a fifth of cells; my
ladder "loses 40%" claim was wrong (it loses 9%); my chain constant was `0.019` where the right one is
`≈ 0.14`; my concentration attribution had the four-point information in the wrong band; and two of my
published ranges were partial sweeps rather than extrema.

**The two hard links, as they now stand.**
1. Target A: **`eff_model(2t+1) ≥ 0.6`** for the hypergeometric moment sequence, with the rate of decrease in
   `t`. Contains no difference-set content. Everything else in the chain is `≥ 0.86`.
2. Target B: **`D ≤ 0`** (the far band's negativity, measured 484/485) plus uniformity of `A ≥ c q` and
   `B ≤ C'q`.
