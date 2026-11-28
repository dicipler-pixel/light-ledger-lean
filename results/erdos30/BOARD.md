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
| **what the averaging discards, named** | the HZ energy is `E = 1 + a(k−1)/H − 2M(A)` with `M(A)` a weighted **missing-difference mass**; at the balancing scale a lower bound of coefficient `c₀` on `M` subtracts exactly `c₀` from the coefficient `√(ab)`. So removing the `N^{1/4}` term this way needs the **whole** `0.9428`, not a fraction. And a **no-go**: every admissible odd `N`, `k` has a relaxed support with every short difference present, so `M = 0` in the bare count-only relaxation — the new information must come from realizability, PSD or incidence |
| **closer to the prize?** | **No — and now provably not this way.** The best this family can give is `√N + 0.9428… N^{1/4}`. The prize needs the coefficient to go to **zero**. `2√2/3 > 0`, so the method is finished, near its own optimum |
| **what is left** | **nothing in this lane — it is closed.** A different instrument is required, and that is now the live lane (L2 below): prove a floor for the whole class of linear statistics, attack the pair-band uniformity directly, survey non-kernel methods honestly, or characterise extreme sets well enough to bound them without a test function |

## L2 — a genuinely different instrument. LIVE (opened 28 Nov).

| | |
|---|---|
| **why** | L1's ceiling is `2√2/3 > 0`; a positive coefficient cannot express the prize form. Tuning constants is over |
| **bridge** | none yet — that is the problem. Each candidate instrument must state what carries its object to a statement about `F(N)` |
| **open directions** | (i) a floor for the whole class of linear statistics `Σ t(d)·r(d)` — "what the averaging cannot see"; (ii) the pair-band uniformity `R ≤ C_η N^{1+η}`, attacked as a statement about the pair-count function rather than about test functions; (iii) non-kernel methods (entropy/compression, polynomial method, decoupling, higher-order Fourier, density increment) each with its first obstruction named; (iv) the structure of near-perfect difference sets, turned into a bound without evaluating a test function |
| **first result (verified here)** | **the wraparound bridge.** For `A ⊆ {0..N−1}` Sidon, `k = |A|`, let `n_x` = ordered pairs with `a−b ≡ x (mod N)`, `D_N = Σ_{x≠0} n_x(n_x−1)`, `C = #{x : n_x = 2}`, `Z = #{x : n_x = 0}`. Then `k(k−1) = N−1+C−Z`, `D_N = 2C`, and `k(k−1) ≤ N−1 + D_N/2`, so **`D_N ≤ C_η N^{1/2+η} ⟹ k ≤ √N + O_η(N^η)` — the prize form.** I re-derived both identities and checked them on all 372 Sidon configurations with `N ≤ 9`, 0 mismatches. The target is *wraparound collisions*, a property of the set's own reduction, not a statistic against any test function |
| **obstructions named** | global difference entropy caps at `√(2N)` and is saturated by perfect difference sets; the Sidon 4-tensor's `2k(k−1)` off-diagonal ones kill 3AP slice-rank relaxations (Behrend); and `E_M = (1/M)Σ|Â(χ)|⁴` shows the fourth moment **already contains** `D_N`, so higher-order Fourier fails not for want of a norm but because the information is inside the second-moment object already |
| **blindness proved by witness (verified here)** | `R = {0,2,7,18,22,31}` and `S = {0,2,15,20,24,31}` are **both Sidon with identical difference sets** `{2,4,5,7,9,11,13,15,16,18,20,22,24,29,31}`, so no function of `r(d)` separates them; their triple data does (triple sums differ; span² is `11118` vs `11126` while span¹ is `452` both). Checked by me |
| **and a no-go for raw higher moments** | naive cubic/support estimation gives `k ≤ (1+o(1))D^{2/3}` at `T ≈ D^{3/4}` — **weaker**, not stronger. The surviving target is centred/oriented gap control implying `k² − D = O_ε(D^{1/2+ε})`, which is the same shape as the wraparound target |
| **order four is the critical order (third route)** | for a Singer set every nontrivial Fourier magnitude is pinned at `√q`, so **all moments of order `< 4` are flat and see nothing**; `p = 4` is the unique critical order, and above it the quantity diverges. Three reports, three objects, one conclusion: the information is at order four, or in the *order* of the gaps rather than their sizes. The named missing instrument is a **degree-sensitive Mahler/zero inequality** |
| **cross-checks** | the wraparound bridge now has **two independent derivations and two independent exhaustive verifications** (`N ≤ 9`), by m2 and m3. Source discipline: el Abdalaoui's `Q(2)` explicitly leaves Singer Mahler convergence **open**, so nothing here extrapolates low-`p` flatness to `p = 0` |
| **obstructions, four more (all named, none hand-waved)** | **fixed primes:** Ruzsa's set at `N = q(q−1)` has `|A| = q−1` with `0 < √N − |A| < 1/2`, and if `p | q−1` it is *exactly equidistributed* mod `p`; Dirichlet gives infinitely many near-optimal sets flat mod every prime of any fixed list, so the large-sieve hypothesis `|A_p| ≤ αp` is **unavailable**. **Algebraic cuts:** `g = v − k² + 2kδ − δ²`, so the prize forces `g = o(v^{3/4})` in every Singer/BC/Ruzsa affine-cut family, while Shakan's `g ≳ 2k` misses by `√k`. **And the sharpest:** algebraic gaps control `C − Z`, not `C` — the prize needs `D_N = 2C` alone, and every construction-side theorem leaves `Z` free |
| **closer to the prize?** | **no, but the lane now has a target that could reach it** — which the previous lane provably could not |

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
