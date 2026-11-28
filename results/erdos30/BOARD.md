# Erdős 30 — the live board

**One lane is live. Everything else is closed, and says why.** The prize is `h(N) = √N + O_ε(N^ε)` for
every `ε > 0`; a finite certificate can never be a statement about all `N` — that is what a *bridge*
is for, and each line names its bridge or is marked as having none.

Last rewritten: 28 Nov 2026, after the `0.9428095` certificate was replayed from scratch.

## L1 — the analytic bound. LIVE.

`h(N) = F(N+1)` up to shift; `F(N) ≤ N^{1/2} + c·N^{1/4} + O(1)`.

| | |
|---|---|
| **bridge** | Hou–Zhao Theorem 2.1 (arXiv:2607.01169v3): a kernel–boundary system satisfying the finite covering inequalities (2) gives `F(N) ≤ N^{1/2} + √(ab) N^{1/4} + O(1)` with `a`, `b` from (3), (4). A rational object becomes a theorem about Sidon sets **only** through this transfer |
| **state of the art, verified here** | **`c ≤ 0.9428095`**, from a November certificate replayed by me in exact integer arithmetic: all 12,289 covering inequalities hold, `a = 349525/262144`, `γ = √(ab) = 0.9428094912` ([`L1_analytic/`](L1_analytic/README.md)) |
| **before it** | `0.9434925907` (Hou–Zhao, Sept 2026, certified), `0.94304` (Carter–O'Bryant–Tao, Oct 2026, large `k`), `0.98183` (CHO), `0.99703` (O'Bryant), `0.998` (BFR), `1` (Erdős–Turán 1941) |
| **the lane's own ceiling** | `γ² − 8/9 = 8.48×10⁻⁷`, i.e. `γ` is **within `4.5×10⁻⁷` of `2√2/3 = 0.9428090416…`**, which an unrefereed report states is the sharp floor of the whole vector-valued smoothing method |
| **closer to the prize?** | **No — and now provably not this way.** The best this family can give is `√N + 0.9428… N^{1/4}`. The prize needs the coefficient to go to **zero**. `2√2/3 > 0`, so the method is finished, near its own optimum |
| **what is left** | **nothing in this lane — it is closed.** A different instrument is required, and that is now the live lane (L2 below): prove a floor for the whole class of linear statistics, attack the pair-band uniformity directly, survey non-kernel methods honestly, or characterise extreme sets well enough to bound them without a test function |

## L2 — a genuinely different instrument. LIVE (opened 28 Nov).

| | |
|---|---|
| **why** | L1's ceiling is `2√2/3 > 0`; a positive coefficient cannot express the prize form. Tuning constants is over |
| **bridge** | none yet — that is the problem. Each candidate instrument must state what carries its object to a statement about `F(N)` |
| **open directions** | (i) a floor for the whole class of linear statistics `Σ t(d)·r(d)` — "what the averaging cannot see"; (ii) the pair-band uniformity `R ≤ C_η N^{1+η}`, attacked as a statement about the pair-count function rather than about test functions; (iii) non-kernel methods (entropy/compression, polynomial method, decoupling, higher-order Fourier, density increment) each with its first obstruction named; (iv) the structure of near-perfect difference sets, turned into a bound without evaluating a test function |
| **closer to the prize?** | unknown — this lane exists because the previous one provably cannot get there |

## Closed lanes, with the reason

| lane | why it is closed |
|---|---|
| weighted / signed / convolved / averaged windows | **proved empty**: `U/W² ≥ 1 + (k−1)/m` for any real signed window, equality exactly at uniform; Hou–Zhao prove the same for averaging systems. No re-weighting can beat flat |
| integer refinement of the second rung | real but `O(1)`: bounded correction against a `k²` main term. Keeps its numbers (`c=2` to 34, `c=3` to 79, `c=4` to 223, exact `h` to 375); cannot move a coefficient |
| negative rungs, inverse moments | Hölder: cannot strengthen the mass–energy–support interpolation |
| end-gap `(**)` ⇒ `h(588) = 28` | one value of `h`, not a uniform statement. Injective half closed mod 757; the rest reduced to forced cores and a parity split. **Stopped on the owner's instruction**; results in [`C_endpoint/end_gap_swarm.md`](C_endpoint/end_gap_swarm.md) |
| audits of the BFR / CHO constants | superseded by the `0.9428095` certificate. What survives: BFR's displayed formula optimises exactly to `[0.997939, 0.99794]` (two-sided bracket, both branches binding); CHO's binding cell `b* = 1.96364548408134…` was computed by one member and **independently replayed by another** (byte-identical); and **two members independently flag BFR Claim 4.3's pair count** as false inside its stated moderate hypotheses — a claim about a published paper, recorded as flagged, not established |
| constructions (Singer, Bose–Chowla, Ruzsa) | they are the known lower bound; the upper side is the difficulty |
| sixteen-matrix tree bound | a different conjecture of the owner's; separate board |

## How reports are handled

Every report ends with **(a) what it needs from whom**, **(b) one plain sentence for the owner**, **(c) how
its lane could reach the prize or that it cannot**. A result enters this board only after a second worker —
or I — has replayed it with independent code. A lane that cannot state a bridge is flagged, not run.
