# Erdős 30 — the live board

**Rewritten at every check. One line per lane. The question each line answers: does this lane have a
path to the prize, and is it closer than last time?** The prize is `h(N) = √N + O_ε(N^ε)` for every
`ε > 0` — an assertion about *all* `N`, so a finite certificate can only ever be evidence about the
lane's method, never about the prize.

Last rewritten: 2026-11-28, after the end-gap and tree runs closed.

| lane | last found | checked by | closer to the prize? | next |
|---|---|---|---|---|
| **L1 analytic bound** — `h(N) ≤ √N + c·N^{1/4} + O(1)`. State of the art **`c < 0.9435`** (Hou–Zhao, arXiv:2607.01169v3, 4 Sep 2026: `γ₀ = 0.94349…`; verified by me at the arXiv abstract). Before it: `0.98183` (Carter–Hunter–O'Bryant 2025), `0.998` (Balogh–Füredi–Roy), `1` (Erdős–Turán 1941). **Structural barrier, three independent proofs**: averaging systems that satisfy the inequalities individually cannot beat their best constituent — proved by Hou–Zhao for their kernels, by m2 for CHO's four bound functions (all equal at `b* = 1.963645484081340716744488…`, four constraints binding), and by m4 in this project for every non-negative ET window (uniform is the unique optimiser). **So the way forward is a new kernel, not a combination.** **Signed weights are closed too**: `U/W² ≥ 1 + (k−1)/m` for any real signed window, equality at uniform.  Also established: the plain window family is capped at `c = 1` (`N = t⁴`, `k = t²+ct`, any `0<c<1`, every `m` admits `k`), and `b_∞ = 0` gives only `h ≤ √N + o(N^{1/4})`, not the prize form | Hou–Zhao abstract read directly by me; the barrier re-derived here; `b*` and the BFR 4.3 flag are members' claims, unverified by me | **has a path.** Next: what new kernel would beat `0.9435`, and can the required uniformity (`D₊ = O_ε(k^{1+2ε})`, equivalently pair-band `R ≤ C_η N^{1+η}`) be obtained? **⚠ One claim to replay before it travels:** a member certifies `0.942809491151629`, which is `2√2/3 + 4.50e-7` and therefore **0.072% better than the published `0.94349`** — either an improvement on the state of the art or a convention mismatch. Unverified by me; the top item for a second worker. | keep L1 running; the `0.9428095` claim is the one thing to replay first |
| L2 integer refinement of the second rung | `c=2` to `N ≤ 34` (SAT, DRAT-verified), `c=3` to 79, `c=4` to 223; exact `h` to `h(375)=23` | three members, three independent implementations, plus mine | **no.** The gain is `O(1)`: the integer correction is bounded by `L/4` while the main term is `k²`, so it cannot move a coefficient | closed; keep the numbers, stop the lane |
| L3 weighted / Fourier probes | every non-negative window, every positive convolution, every non-negative even trig probe is **no stronger than uniform** (proved) | two members + my own re-derivation | no — proved empty | closed |
| L4 negative rungs, inverse moments | Hölder: finite negative rungs cannot strengthen the mass–energy–support interpolation (proved) | one member, second mechanism found independently | no — proved empty | closed |
| L5 end gap: `(**)` ⇒ `h(588) = 28` | injective class **closed** (mod 757 multiplier: only the published optimum and its mirror); `(**)` ⟺ uniqueness of the optimum up to reflection; `G1(12) = G1(13) = 0` | seven members, one of whom found a bug in my own count | **no** — one value of `h`. It is a testbed for the overlap method, not a route to the prize | flagged as testbed; open question stays open |
| L6 overlap / moving cut (owner's method) | the non-injective half is now **forced structure**: two differences summing to 757 force a core of at most four marks, `(B−A)+(D−C)=757`, `x+z=2E−757` with `379 ≤ E ≤ 585`. Enumerated: **2,999,568 cores, 2,654,238 Golomb-compatible** (40,601 triples, 2,613,637 quadruples) | **replayed by me**, exact to the digit (my first run was 21,528 short from an endpoint convention) | **still unproven** — this is forced structure in the testbed, not a uniform constraint | keep the lane flagged; the open question `(**)` is unchanged. Second verified reduction on the same lane: **parity split** — even marks `/2` and odd marks `(odd−1)/2` turn Golomb-ness into `ν_A(q)+ν_B(q) ≤ 1` and `#{b−a=q}+#{a−b=q+1} ≤ 1`, keeping which class supplies each distance; **replayed by me** on all 8,178 sets with `0,1,L` for `L ≤ 14` (71 Golomb), 0 mismatches  **Third**: **critical-subruler lemma**, proof checked line by line by me — a `j`-mark ruler with every distance `≤ L < j(j−1)+1` and no unit distance must contain distinct `d, e` with `d+e = j(j−1)+1`; deleting the unique unit-distance edge forces `703`/`651`/`601`-cores (`j = 27,26,25`). **And the census is not monotone**: end gap 1 occurs at optimal length for `k = 10, 11, 22, 26` and not at `12, 13`.|
| L7 sixteen-matrix tree bound | `R = (3/2)(S₂/S₁)`; copositive-not-PSD proved; every edge is one quadratic; 7 vertices = `K_{1,6}` + one inequality; 2 of 11 shapes closed | four members, one self-corrected after my rejection | **not this problem** — a different conjecture of the owner's | separate board; do not count it here |
| L8 constructions (Singer, Bose–Chowla, Ruzsa) | 140 sets with exact affine minima; Ruzsa exactly minimised to `p ≤ 499` | two members + my recomputation | no — these are the known lower bound, and they are not the difficulty; the upper side is | closed |

## What this board says plainly

**No lane we are running can reach the prize.** L2–L5 and L8 are closed or single-value, L6 is a method
whose prize relevance is unargued, L7 is a different problem. L1 is the only lane with a path, and it
is the one nobody has worked. That is the honest state after two days of certificates.

**The one thing worth doing next** is L1: not another table, but the analytic question — what binds the
`N^{1/4}` coefficient, and can it be moved. A report on that lane must say what would have to be true for
it to touch the prize, or say that it cannot.

## How reports are handled from here

Every report must end with three short parts: **what it needs from whom**, **one plain sentence for the
owner**, and **how this lane could reach the prize**. A result goes on this board only after a second
worker has replayed it with their own code and filed a review that answers the report directly. Lanes
that cannot state a prize path are flagged, not left to run.
