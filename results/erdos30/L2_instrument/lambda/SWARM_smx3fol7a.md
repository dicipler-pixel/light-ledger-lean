# Swarm `smx3fol7a` — what it settled, and three routes it closed

Eight members, `moonshotai/kimi-k3.1-pro`, max effort. The brief was to break, confirm or exploit the
external review's `3/2 + ε` claim, with exact rational certification for anything claiming to beat `2√2/3`.
Five submissions accepted, three directions abandoned by their own members with reasons that agree with the
accepted work, two Lean lanes still open when the record was made.

Every submission below was checked here against **independent code**, not against the member's own checker.
The independent checks are in this directory: `mycheck_m1m8.py`, `mycheck_m3.py`. The members' own
replayable files are in `m1/`, `m3/`, `m8/` and all three re-run clean from here. The two Lean lanes (m4, m6)
are not kept here: their files were re-checked from independent copies and now build as
`results/formal/SingerSelection.lean`, `SingerFourier.lean` and `SingerFibre.lean` — see §6 of
[`../../../formal/VERIFICATION_LOG.md`](../../../formal/VERIFICATION_LOG.md), and `./build.sh` there compiles them
(exit 0, 75 axiom lines, 0 `sorryAx`, nothing beyond `[propext, Classical.choice, Quot.sound]`).

## Accepted

| member | what it proves | how I checked it |
|---|---|---|
| **m2** | the block-sum capacity has **no factor `h`** — `(root, root+r)` determines the support pair and back, so the `h` families give disjoint ordered pairs | 1981 cyclic sets, exhaustive (earlier; recorded in `CORRECTION_3HALVES.md`) |
| **m5** | the `3/2 + ε` contradiction is **effective**: `M_d > (3/2+δ)d/s` with `δ = 10⁻⁷¹` for `q ≥ 24n/δ` | probed the boundary: `δ = 10⁻⁷¹` passes, `2×10⁻⁷¹` fails (earlier) |
| **m1** | the exponential test's **global optimum**: `λ = 2x*`, `tan x* = x*`, `c_min = cos x* = −0.21723362821122166`; energies `(h+1)(1+h c_min)`; **`h ≤ 4` cannot contradict, `h = 5` (six terms) is the minimum**; and `L_* ≤ 2` for the abstract relaxation | quadrature vs `sinc`; direct double sum vs `(h+1)(1+hc)` at `h = 4,5,8,12`; triangular-hat tiling over 20 001 points; global-min argument checked against `|C(x)| ≤ 1/(2π)` for `x ≥ 2π` |
| **m8** | the support-level degree-two route **cannot reach `3/2`**: exact unit average, `M(q) ≥ m+2 = (q+5)/3` for `q = 3m+1` prime power, and a **ceiling** — the basic binary quadratic certifies at most `d/s + 1 + o(1)` | re-derived `(avg)` and matched it in 240 random exact cases; reproduced every q=7 number (F,Q)=(14,18)/(14,20), threshold 27 vs Q=35, and the `r = m+2` collapse: threshold 64 = ceiling 64, actual max 58 |
| **m3** | **the exact residual is gap excess**: `L_0 := #{lines disjoint from S_u(r)} = n·E_u(r)`, `b(S_u(r)) = nr(q+1) − v + n·E_u(r)`, `χ_A(q) = (q−1)nE_u(r)` | built Singer sets by backtracking (**not** via GF(q³)), counted all `v` line intersections by brute force: 328 cases at q=7 and 40 at q=4, every identity holds; m3's three q=7 table rows reproduce exactly |

## What these change

1. **The finite-geometry reformulation is a restatement, not a reduction.** With `E_u(r) = Σ_i (g_i − r)_+`
   over the cyclic forward gaps of `uP`, the target `b(S_u(r)) > nr(q+1) − v` is *exactly* `E_u(r) > 0`,
   i.e. exactly "some unit image has a cyclic gap exceeding `r`". So the blocking-set route has no power of
   its own: geometry can only enter through *coarse* size or blocking bounds, which is precisely how
   Blokhuis's `3(p+1)/2` produced `3/2`. Any future use of that route must be read as a gap bound in
   disguise. (Convention, because it has bitten this lane twice: with point-to-point forward gaps the
   target is `G > r`; with `(g−1)`-style empty runs it is `G ≥ r`.)
2. **The support second moment is closed, not open.** The `q=7, d=19` counterexample to unit-invariance
   (`18` vs `20`) opened a real route; m8 closed it in the negative direction with a proof that no
   capacity-only quadratic can exceed `d/s + 1 + o(1)`, whose ratio to `μ = d/s` tends to `1`, against the
   established `3/2`. Do not reopen it as a route to the wall. A *smaller-than-capacity* geometric bound on
   the maximum window coverage would be new input and is not ruled out.
3. **The floor of the whole relaxation is not 2.** `L_* ≤ 2` from m1's triangular-jitter process
   (`T_n = n + U + ε_n`, gaps `1 + ε_{n+1} − ε_n ∈ [0,2]`, `Σ_r ν_r ≤ Leb` for every `h`) shows the
   block-sum capacity by itself cannot force an unbounded gap, and cannot exclude a factor anywhere near
   `2`. So `ε` is real but bounded, and the logarithm still needs algebraic or incidence information — the
   review said this; m1 now has an explicit witness for it.
4. **The two second-moment objects are different and must not be conflated.** The line-intersection moments
   `Σ_x C_x = rk`, `Σ_x C_x(C_x−1) = r(nr−1)`, `Σ_x C_x² = r(q+nr)` are unit-independent (m3, exact).
   The support *coverage* moments are unit-dependent (m8, `18` vs `20`). Both are true; they are moments of
   different statistics. Every past error in this lane came from treating a computed quantity of one chosen
   object as intrinsic.

## Abandoned by their own members, with reasons that agree

* **d6 (m6)** "direct combinatorial counterexample sequence … keeping the normalised maximum gap close to
  `3/2`": fails capacity at every period attempted; the accepted audit proves the capacity step.
* **d7 (m4)** "actual full Singer sets for prime `q ≤ 31`": no counterexample exists under the capacity
  hypothesis, and the scans agree.
* **d10 (m6)** "finite-geometry stability and spectrum theorems for small line-free sets": every
  primary-source stability and size-interval theorem found stops **strictly below** `3(q+1)/2`, so none of
  them can improve the gap scale. Recorded in [`m6_d10/stability_notes.md`](swarm_smx3fol7a/m6_d10/stability_notes.md);
  its quotation of Blokhuis–Brouwer–Szönyi–Weiner Theorem 3.5 was verified verbatim from the survey PDF
  (`q = p` prime, `|B| ≤ 3(q+1)/2 − β`, `δ < (2/3(β+1))²/2`), and Remark 3.6 there confirms that the
  projective triangle attains `3(q+1)/2`, so size-only theorems stop exactly where the question starts.

## Not proved by this run, and still not

`ε` from the review's `10⁻⁶⁰`; any `ε` from a longer horizon (`h = 8, 12` strengthen the obstruction but
give no quantitative stability, and m1 says so); a positive lower bound on `E_u(r)` at
`r ≈ c(d*/k)ln k`; the floor `√(ab) ≥ 2√2/3`; `inf ab(m)` for `m ≥ 5`.
