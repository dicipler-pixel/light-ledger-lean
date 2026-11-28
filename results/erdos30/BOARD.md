# Erdős 30 — the live board

**The prize:** `h(N) = √N + O_ε(N^ε)` for every `ε > 0`.

**The one missing quantity:** for a Sidon set `A ⊆ {0,…,N−1}` with positive difference set `Δ(A)`, let

$$C_N(A)=\#\{\,d\in\Delta(A)\ :\ N-d\in\Delta(A)\,\}$$

— the number of differences that reflection `d ↦ N−d` sends to another difference. Then

$$k(k-1)=N-1+C_N-Z_N,\qquad D_N=2C_N,\qquad k(k-1)\le N-1+\tfrac{D_N}{2},$$

so **`C_N(A) ≤ C_η N^{1/2+η}` for every `η > 0`, uniformly in `A`, gives the prize.** Nothing in this
project bounds `C_N`. Everything below is either a route to it, or a proof that a route cannot reach it.
([The quantity](L2_instrument/THE_QUANTITY.md) — definition, the requirement, and the six blind instruments.)

*Identity verified here on all 372 Sidon subsets with `N ≤ 9`, 0 mismatches; derived independently three
times. The prize needs `C_N` itself, **not** `C_N − Z_N`.*

## Live: L2 — a genuinely different instrument

| | |
|---|---|
| **bridge** | `C_N` (above). Equivalently `D_N = O_ε(N^{1/2+ε})`, or `k² − N = O_ε(N^{1/2+ε})`, or oriented-gap control `k² − D = O_ε(D^{1/2+ε})`. Three independent formulations agree |
| **verified here** | the identities; the homometric witness (`R = {0,2,7,18,22,31}`, `S = {0,2,15,20,24,31}`, identical difference sets, triple data differs); the `0.9428095` L1 certificate replay; the fixed-prime equidistribution at Ruzsa sets |
| **running now** | a six-member swarm whose only acceptable output is a bound, a sharpening or a refutation of `C_N`: exact `C_N` for the Singer/BC/Ruzsa families, the quadruple form `a+c = b+e+N`, structural bounds conditional on `k ≥ √N`, and a sharpness hunt for sets with large `C_N`. **Cross-reviews required** — every report names another member and replays one of their results, and a result whose only check is its author's is not accepted. No blind-spot surveys |
| **ranked next steps** | 1. **bound `C_N` itself** — the only target that reaches the prize. 2. A **degree-sensitive Mahler/zero inequality**, the one unnamed instrument left. 3. Prove a **floor** for the whole class of linear statistics, which would end the search honestly. 4. Relate `C_N` exactly to the oriented-gap object `P_T, Q_T` and see whether either is easier |
| **what would be a real result here** | an instrument that distinguishes the homometric pair above *and* scales; or a proof that `C_N` cannot be bounded by anything of a stated class |

## Closed: L1 — the analytic bound, at its own ceiling

`F(N) ≤ N^{1/2} + c·N^{1/4} + O(1)`. State of the art **`c ≤ 0.9428095`**, a November certificate I
replayed from scratch (all 12,289 covering inequalities, `a = 349525/262144`, `γ = √(ab) = 0.9428094912`).
It sits **within `4.5×10⁻⁷` of `2√2/3 = 0.9428090416…`**, the reported sharp floor of the whole
vector-valued smoothing method. Before it: `0.9434925907` (Hou–Zhao), `0.94304` (Carter–O'Bryant–Tao),
`0.98183` (CHO), `0.99703` (O'Bryant), `0.998` (BFR), `1` (Erdős–Turán).

**Closed because `2√2/3 > 0`:** a positive coefficient cannot express `√N + O(N^ε)`. Tuning constants in
this family is over. Evidence in [`L1_analytic/`](L1_analytic/README.md).

## Closed, with the reason

| lane | why |
|---|---|
| test functions: windows, weights, signs, convolutions, averages | **proved empty** — `U/W² ≥ 1+(k−1)/m`, equality exactly at uniform; and the homometric pair shows the whole pair-count view is blind |
| raw higher moments / triple windows | `k ≤ (1+o)D^{2/3}` — weaker than what we have |
| Fourier, any order | the fourth moment **already contains** `D_N`; re-norming cannot help |
| low-order polynomial norms | flat at Singer sets for every order `< 4`; `p = 4` is the only critical order |
| fixed-prime sieves | exact equidistribution at near-optimal Ruzsa sets — the signal is absent |
| algebraic construction gaps | control `C_N − Z_N`, not `C_N`; Shakan's `g ≳ 2k` misses by `√k` |
| count-only relaxations | a relaxed support exists with every short difference present (missing mass `0`) |
| integer refinement of the second rung | `O(1)` gain; cannot move a coefficient. Numbers kept: `c=2` to 34, `c=3` to 79, `c=4` to 223, exact `h` to 375 |
| end gap `(**) ⇒ h(588)=28` | one value, not a uniform statement. Stopped on the owner's instruction; [`C_endpoint/end_gap_swarm.md`](C_endpoint/end_gap_swarm.md) |
| constructions (Singer, Bose–Chowla, Ruzsa) | they are the known lower bound |
| sixteen-matrix tree bound | a different conjecture; separate board |

## Rules this board runs on

Every report ends with **(a) what it needs from whom**, **(b) one plain sentence for the owner**, **(c) how
its lane could reach the prize or that it cannot**. A result enters only after a second worker — or I — has
replayed it with independent code. A lane that cannot state a bridge is flagged, not run.
