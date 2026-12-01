# Erdős Problem 30 — Master Record and Cross-Reference

**Jeromie Beasley** · version 1 · 1 December 2026 · Central time

One place to see everything done so far on Erdős Problem 30, where it lives, who did each piece, what is proved, what failed and how, and where it goes next. Every row points to a file. Nothing in the original records was changed; this record only reads them.

---

## 0. The problem, in one paragraph

h(N) is the size of the largest Sidon set inside {1, …, N}. A Sidon set is a set whose pairwise differences are all different; on a line it is a Golomb ruler. Erdős Problem 30 asks: is h(N) = √N + O_ε(N^ε) for every ε > 0? In words, does the excess over √N grow more slowly than every power of N? Erdős also floated the stronger form h(N) = √N + O(1) (bounded excess) and called it "perhaps too optimistic".

**Where the world stands (fresh check, 1 Dec 2026):**
- Upper side, refereed: h(N) ≤ √N + 0.945·N^(1/4) + 0.447 (Carter–O'Bryant–Tao 2026). Unrefereed table value: 0.942809048611 on the N^(1/4) term (Nutz, Nov 2026, Tao's optimisation-constants page, entry 5a).
- Lower side: Singer's construction plus prime gaps. Unconditionally √N − O(N^0.2625). With the Riemann hypothesis (Alpöge's Claude-assisted proof, certified by the Lean and Mathlib communities on 21 Nov 2026; human review continuing) it becomes √N − O(N^(1/4) log N).
- Nobody has moved the exponent 1/4 on the upper side since 1941.

---

## 1. Where everything lives (the cross-reference map)

| Place | What it holds | Link or path |
|---|---|---|
| **Drive: Erdős 30 workbench** | Live boards v1–v23, lead notes, instrument notes, Open Math suggestions, reading notes | https://drive.google.com/drive/folders/1v0qcoMcQD-V2iQD-Q897h-HJwCPiTHd3 |
| Drive: Replay Queue (made 1 Dec, 02:47) | 00_START_HERE.md (three queue cards), Atlas v6 all-cards assumption audit, Cycle 13 replay files | https://drive.google.com/drive/folders/1zEUSrRong6CbSR_W4DSVEu2KhFHlZZDE |
| Drive: Singer-gaps package (30 Nov) | 35-page review, census of 114 prime powers to q = 500, 1,799,332 unit projections, evidence bundle | https://drive.google.com/drive/folders/1wKVZovB5P04-oPyIwokocnHTHZwHmFEU |
| Drive: Archive review (30 Nov) | Pinned source at commit 0ab51ce, archive review, FORMAL_SCOPE.md, ANALYTIC_CERTIFICATES.md | folder id 1PnH05wueRsNJm2_kTn9tTp1iOClYHUct |
| **GitHub: light-ledger-lean, branch handoff/erdos30** | The lanes A–G, L1 (analytic), L2 (instruments, Singer gaps), formal Lean files, swarm records smx3fol7a, smx3gqycu, smx3lznub, smx3m35vq, smx3m6grc; head 2278821 (30 Nov 19:05 UTC) | https://github.com/dicipler-pixel/light-ledger-lean/tree/handoff/erdos30 |
| Start files there | INDEX.md, results/STATE_OF_WORK.md, results/erdos30/BOARD.md, results/retry/INDEX.md | (STATE_OF_WORK and BOARD are stale; see section 8) |
| **GitHub: dicipler-pixel, branch handoff/erdos30, folder open_math_2** | Open Math meeting ledger (Parts 1–88, 251 KB), 877 swarm-record files, run orders, holdout, verify scripts | https://github.com/dicipler-pixel/dicipler-pixel/tree/handoff/erdos30/open_math_2 |
| This session's reads | Full-read reports of the branch, the Drive folder and the Open Math ledger | erdos30_reads/branch_read.md, drive_read.md, openmath_read.md (sent with this record) |
| Note | `main` on light-ledger-lean has not moved since October. All Erdős work is on the `handoff/erdos30` branches. | |

---

## 2. Credit — who did what

Ideas and lead: **Jeromie Beasley** (owner, leads Open Math; every instrument below marked "his" is his idea).

| Contributor (as named in the records) | Contribution |
|---|---|
| Jeromie Beasley | The problem choice; the instruments: "where the marks sit" gap-conditioned rows, moving cut / overlapping triangles, ordered light reader, two-end clock, Face Lab, ride ruler with arms, breathing balls, One Tree / Every Shape ball mapper and placement loop, prime ladder (from his Sidon Reciprocal Atlas), reflection ruler / peel wall Γ² = 1/2, two books, rails, the bubble / weight-between idea, the "tail controls the tip" feedback reading from his Kakeya work |
| Dot (team worker) | GAP-07 byte-for-byte reproduction (144 cells); GAP-08 disk-backed exact global run that unblocked 15 marks; two-end clock results; the measurement theorem (k − 2 rank gaps needed and enough); adaptive Face Lab; addressed-row proposal |
| Codex (GPT, team worker) | Nine-mark overlapping-triangle test; replays; its own Drive work log |
| Claude, hourly lead loop | Live boards v15–v23, reading night (papers 01–08 read against the problem), S7/S8/S9 pilots, kill-line bookkeeping, lead checks |
| Open Math swarms (members m1–m8 per swarm) | smx3fol7a (gap lane, 8/8), smx3gqycu (floor lane, 8/8), smx3lznub (diameter lane, 6/6), smx3m35vq and smx3m6grc (database and constants audits, 8/8 each); see section 5 for which member proved what |
| External 35-page review (Singer gaps) | The 3/2 + ε strict improvement (six-phase argument, 6 − 20/π < 0); the projection transfer; blocking-set correspondence |
| DeepSeek V4.1 Flash | Checker on the light-ledger-lean swarms; accepted and rebuilt the q = 64 moment-swarm values; built and linked the branch maps on 1 Dec |
| Open Math (SAIR; ledger Parts 1–88, 55 swarm records) | Certificate families forcing optimal lengths at 6–11 marks; 10-mark prime-parity kill; nine skipped 15-mark draws run; degree-4 theorem; deletion bridge; Singer largest-gap measurements to q = 4096 (section 10) |
| Moment swarm smx4e04ys (members m2, m4, m6, m7) | Exact q = 64 occupancy table and moment escalation (section 4c) |
| Published work used | Erdős–Turán 1941; Lindström 1969; Singer 1938; Bose–Chowla; Balogh–Füredi–Roy 2021; O'Bryant 2022; Carter–Hunter–O'Bryant 2025; Hou–Zhao 2026; Carter–O'Bryant–Tao 2026; Nutz 2026 (table); "Mad26" (table); Akwei 2026 (unrefereed floor); Varlamov (512-kernel input); Rokicki–Dogon ruler constructions (cube20.org/golomb); Banakh (MathOverflow 265085); Blokhuis, Bruen, Blokhuis–Brouwer, Blokhuis–Brouwer–Szőnyi–Weiner; Dimitromanolakis 2002 |

---

## 3. Status grades used everywhere below

- **Lean checked** — kernel-checked, axioms propext, Classical.choice, Quot.sound unless stated.
- **Exact replay** — recomputed exactly by an independent program.
- **Measured** — computed, not proved for all sizes.
- **Proposed** — stated, not yet checked.
- **Failed this way** — a kill line fired in one setup; the idea stays open for other setups, the opposite, other sizes.
- **Withdrawn / refuted** — shown false, with the witness.

---

## 4. What is established

### 4a. The constant on the N^(1/4) term (upper side)

| Result | Grade | Where |
|---|---|---|
| γ = √(ab) ≤ 0.942809491151628931 (512-kernel certificate, 12,289 covering inequalities, minimum exactly 1) | Exact replay | light-ledger-lean L1_analytic; ANALYTIC_CERTIFICATES.md |
| The 512-kernel certificate is one member of an explicit family whose limit is exactly 2√2/3 = 0.9428090416 | Exact | FLOOR_STRUCTURE.md |
| Self-built certificate γ ≤ 0.9432684124591 (16 kernels, 129 inequalities) | Exact replay | small_cert/ |
| **Effective bound h(N) ≤ √N + 0.9428094912·N^(1/4) + 0.4483 for N ≥ 1,500,625**; constant drops to 0.4455 at N ≥ 10^8, 0.4446 at N ≥ 10^12 | Proved (Bernstein-certified rounds) | effective/README.md |
| Diameter form: 1.8860636456 (k ≥ 483, team's own triple); 1.88606 (m5, k ≥ 483); 1.885868 (m1, k ≥ 1000, new 257-inequality certificate); 1.8859 (k ≥ 20,000) | Exact replay | swarm_smx3lznub/NOTES.md, cot_wt/ |
| The floor ab ≥ 8/9 (smoothing cannot go below 2√2/3): proved for m ≤ 4 only; b > 0 is a theorem; ab does not increase with L | Proved (m ≤ 4) | SWARM_smx3gqycu.md |
| Two-branch law for the infimum: even m 8/9 + 8/(9m(m+2)) (attained family), odd m 8/9 + 2/(9m(m+1)) | Conjecture (even branch is an upper bound) | SWARM_smx3gqycu.md |

**Reading:** every number here is a constant in front of N^(1/4). None touches the exponent.

### 4b. The exponent 1/4 (upper side)

Nothing proved lowers it. What exists:
- Exact equivalence: Erdős 30 holds exactly when the ruler saving s_k = k² − G(k) is k^(1 + o(1)) (G(k) = shortest k-mark ruler). A construction with s_k ≥ k^(1+δ) would refute it. (THE_NEXT_MOVE.md)
- Both known frameworks are stuck at exponent 1/4 with a positive constant (Carter–O'Bryant–Tao Theorem 5.4 for theirs; the 2√2/3 floor, if true, for Hou–Zhao smoothing).
- Quarter-power Fejér barrier (from Jeromie's Sidon Reciprocal Atlas): positivity-only proofs cannot beat N^(1/4). (Scouting v1)

### 4c. The lower side

| Result | Grade | Where |
|---|---|---|
| Projection theorem: the largest Singer gap Γ ≥ the largest projected gap M_d, for every proper divisor d of v = q² + q + 1 | Proved | Singer review, PROJECTION_TABLE.md |
| Exact census of M(q) for all 114 prime powers q ≤ 500 (98 with composite v); logarithmic threshold passes in all 98; d* the unique maximiser in all 98 | Exact replay (finite) | Singer-gaps package, 07_CENSUS_COVERAGE.md |
| M(277) = 1612 > 277·ln 277: saving ≥ k·ln k proved at q = 277 (and 409) | Exact | PROJECTION_TABLE.md |
| 3/2 + ε strict improvement over the packing bound; effective with δ = 10^-71 for q ≥ 72×10^71 | Proved | CORRECTION_3HALVES.md; Appendix B |
| Lean: block-sum capacity has no factor h; Σf² = k + n − 1; 0 ≤ k − s ≤ (n − 1)/2; 6 − 20/π < 0; no six-vector Gram | Lean checked (build exits 0, 75 axiom lines, 0 sorry) | results/formal/Singer*.lean |
| Smallest gap over all images ≥ 0.6262·q·ln q for all 188 prime powers q ≤ 2003 | Measured | lambda/STATE.md §21 |
| Everything left on the Singer route reduces to one incidence inequality: find a unit u with b(S_u(r)) > n·r·(q+1) − v at r ≈ c·(d/k)·log k | Exact reduction | 05_GEOMETRY.md |

**Read this carefully:** the 3/2 + ε result gives a projected gap of about q/2 when d = v/3. The trivial bound already gives about q, and Banakh gives q + √q − 1. So 3/2 + ε breaks a barrier of one method; it says nothing new about h(N). The prize content on this side is the missing factor ln k.

**This session's check (Claude, 1 Dec): Jeromie's "bigger bubble, turned in phase".** Take the Singer set of the next prime up, multiply by every unit (turn the phase), cut the fullest window of length N. For every N between consecutive Singer moduli up to N ≈ 8,000 (primes to 89), the count never fell below √N: worst excess +0.43 to +0.50. The old method (smaller prime) loses 1.5 to 5.5. Prior art: the same rotate-and-cut method was used by Dimitromanolakis (2002) to verify Erdős's conjecture h(N) > √N computationally to a large bound. Grade: measured; reproduces known work, does not extend it.

**Moment swarm smx4e04ys at q = 64 (1 Dec, 01:51–01:53; accepted by DeepSeek V4.1 Flash as checker).**
- m2 (direction d8): exact occupancy table for the Singer set at q = 64 (v = 4161, 65 marks, all 2,592 units, 274,626 cells), built from a trace-zero Singer set over GF(2^18). Largest gap over all dilates G_max = 568; empty-window counts N0(268) = 129,996, N0(567) = 36, N0(568) = 0. Matched cell for cell by m7 and m4, and the three decisive values rebuilt by the checker. A planted false certificate (G = 569) is caught. Grade: exact replay, four-way.
- m6 (direction d2): transfer — an empty window of length L gives h(N) − √N ≥ (q + L)/(q + 1 + √(v − L)). At q = 64: N = 3,893 gives surplus 2.606090; the full gap gives N = 3,594, surplus 5.050021. Moment escalation: the order of moments needed to certify a window of length L is 1→64, 3→104, 5→147, 7→197, 9→246, 11→316, 13→388, 15→479, 17→556, 19→567. The log threshold (L = 268) is reached at order 11; the true gap is reached at order 19. Wording fix by the checker: order 11 reaches 316, not "268 only". Conditional surplus along the log threshold: (1/4)·ln N + 1/2 + o(1), selected N only. Grade: exact replay.
- Ratio at q = 64: true gap 568 against q·ln q = 266.2, so 2.13 times the log target.
- **Live question:** does the moment order needed to reach the log threshold stay bounded as q grows? Bounded, a moment proof of the log gap (and of unbounded excess) is possible; growing like log q, it needs moments of order log q, the "third-order joint data at logarithmic order" of wall 14, taken further. The q = 16 and q = 32 arms are pending.
- Location: `.ultramath/smx4e04ys/m2/`, `.ultramath/smx4e04ys/m6/` (MEETING_Q64MOMENTS_m2.md, occupancy_q64.csv, verify_occupancy.py, MEETING_Q64MOMENTS_m6.md, moment_transfer_q64.csv/.json, SHA256SUMS).

### 4d. Finite values

- Exact h(N) to h(375) = 23; exhaustive to N = 40; Lean h(0..18).
- h(587) = 28 (Lean plateau theorem: h(N) = k − 1 and h(N+1) = k force h(N+2) = k), conditional on tabulated h(585), h(586).
- h(588) ∈ {28, 29}: reduces to uniqueness of the optimal 28-mark ruler up to reflection; search stopped by Jeromie.
- **Excess records:** certified h(N) − ⌊√N⌋ records for every value 0 to 17, last at h(4,118,064) ≥ 2046 (Rokicki–Dogon rulers, each re-verified). So the excess certifiably grows past every value up to 17. (G_excess/README.md)
- 15-mark capacity exclusions at diameter 150: 17,633 atoms, 4,161 independently verified; another package replays 2,517 fully.
- Cycle 13 (12 marks, diameter 84, one fibre): 69 → 24 → 0 records; exact replay passed 1 Dec; Lean target written (a, b, c ≥ 0, 2a + 2c ≤ b, 3b ≤ a + c ⇒ a = b = c = 0), not yet proved.

---

## 5. The walls (proved no-go results) — the most important section

A wall says a whole class of methods cannot win. Each one tells you what any winning idea must use.

**Upper side, diameter form (γ = 2 is Erdős–Turán / Lindström):**
1. Cartesian packing caps at γ = 2 (m3; multi-dimensional step attributed, one-dimensional chain checked).
2. Weighted first-moment certificates cap at γ = 2 by a different route (m7).
3. Ordered-gap / contiguous-window relaxations pass γ through unchanged (m8; checked to k = 3000).
4. Uniform-window family: no re-weighting beats Erdős–Turán.
5. Fourier at any order, fixed-prime sieves, count-only relaxations, raw higher moments, pair-count statistics: each closed with an obstruction.
6. Homometric pair {0,2,7,18,22,31} / {0,2,15,20,24,31}: same difference sets, so any instrument that only reads the pair-count function is blind.
7. Fejér positivity barrier: positivity alone cannot beat N^(1/4) (Jeromie's Sidon Reciprocal Atlas).
8. Carter–O'Bryant–Tao Theorems 5.4 and 5.5: their framework cannot remove the N^(1/4) term.

**Recorded conclusion of these walls:** "a successful gap argument has to use genuine positional information." Counting how many differences exist is exhausted; *where the marks sit* is what is left.

**Lower side:**
9. Single-image arguments cannot work (a fake gap vector satisfies every identity); information across images is necessary.
10. No second-order proof of the vacancy bound exists; order 2 is exhausted.
11. The block-sum capacity relaxation tops out at gap 2 (a stationary process satisfies every constraint), so capacity alone can never force a logarithmic gap.
12. Size-only blocking-set and stability theorems stop below 3(q+1)/2.
13. Spectral-magnitude instruments are constant on the multiplier orbit, so they cannot see which dilate is best. **Phase can; magnitude cannot.**
14. Five routes agree: the missing input is *third-order joint data at logarithmic order*: information about three points at once.

**S8 / S9 (instrument lanes):**
15. S8 crowding ledger is exactly saturated at radius ⌊D/k⌋ (tight on 606/858, 294/326, 56/60 rulers); union ledger saturates too. Failed this way; double radius does not saturate (max ratios 10/11, 15/16, 6/7) and needs a scale-dependent proof.
16. S9 frozen 7/5 box pair always loses to all-wide once three or more marks are narrow.

---

## 6. Jeromie's instruments — tested, untested, and how each did

| Instrument | Result | Next |
|---|---|---|
| **Where the marks sit** (gap-conditioned rows), the main live lane | 13 marks: 2 pairs empty all 20 fibres. 14 marks: all 8 fibres empty in 3–4 pairs, optimum survives, shuffled labels remove 0.02–0.4%. 15 marks: all 8 eligible fibres empty in 4–6 pairs; diameter-151 control keeps the optimum; shuffles remove at most 43 per fibre against >99% for real pairs | Nine skipped draws now run by Open Math: 4 of 9 above six, stop rule not fired, transfer survives (section 10). 16 marks: rows grow a few per mark. Next: the size law at 17+ marks |
| Moving cut / overlapping triangles | Cycle 13 closes one fibre | Lean the small lemma; bind coverage to the enumeration |
| Ordered light reader | Theorem: distinct (rank gap, distance) tags fix a ruler up to reflection; checked on 858 seven-mark and 66,457 six-mark rulers; nine-mark same-tag pair separated by clock 8 vs 9 | Does the clock give a new row? |
| Two-end clock | Complements the fixed reader (689 vs 780 unique catches); neither better | Like-for-like baseline first |
| Face Lab (adaptive) | Exact on all 72,188 five- and six-mark rulers with ≤ 34 probe directions | Pruning use untested |
| Ride ruler with arms | Failed this way (best AUC 0.637, under margin) | Arms from each ruler's own adaptive faces |
| Breathing balls | Failed this way at 8–9 marks; inner kicks 29/512 vs baseline 14; probable mapping error (outer layer at ruler ends, not each ball's shell) | Outer-shell peel-sum jump, breathing room, clock-lag sweep, 9–11 marks |
| Ball mapper / placement loop | Third reading beats pair count (3,840 vs 2,548 seeds); any new repeat involves ≤ 4 new marks | Replay third_read.js |
| Prime ladder | Kills every list one below optimum at 7, 8, 9 marks (deepest prime 7, 7, 23) and at 10 marks (Open Math, 4,431,613,550 lists) | Prior-art check (phase retrieval, Buratti); does the deepest prime keep growing? |
| Peel wall Γ² = 1/2 | Failed as a pruning rule; the wall is rung T = 6 of his trace ladder | Optimal vs random outside-step comparison, fairly matched |
| Two books | Identity checked: two books = additive energy; Sidon is the minimum 2k² − k | Not yet a filter |
| Rails | Ruler and mirror are the two rails; their product is the difference book | Anti-palindromic root-at-1 filter |
| **The Weight Between / state-dependent weights** | **Untested** | The one door the walls leave open (section 7) |
| Bubble wall / Dunford contour (1 Dec) | Phase-turned big bubble: measured above √N to N ≈ 8,000 (reproduces Dimitromanolakis). Dunford/Perron contour on primes reproduces the RH √x wall, cannot pass it | Weight-across-the-wall eye (section 7) |
| Triangle closure (atlas B159), fold-modulus scan, pistons, kept signed defect, null cone on gap space | Untested | Listed in Scouting v1/v2 |

**His methods that this problem has already used** (from his research method record): the restriction move (bound a restriction so interference cancels; the bubble is this); phase when amplitude fails (wall 13 says magnitude is blind, and the phase-turned window was the one that worked); two independent methods on one number; kill = "failed this way"; data and ideas kept separate.

---

## 7. How it could be false, and how to prove it

There are two statements, and they are not equally reachable.

**7a. The strong form h(N) = √N + O(1) — this one can be proved false.**
Erdős himself doubted it. Showing the excess is unbounded kills it.
- Evidence now (lane G): certified excess records 0, 1, …, 17, the last at N = 4,118,064. The excess keeps climbing.
- **Eye run this session on those 16 records (N = 7 to 4,118,064):**
  - Excess divided by ln N rises steadily: 0.74 (N = 217) → 1.12 (N = 4,118,064).
  - Excess divided by N^(1/4) falls steadily: 1.04 → 0.38.
  - Fitted power law: the exponent drifts down as small N are dropped, 0.156 (all records) → 0.140 (N ≥ 2,374) → 0.129 (N ≥ 80,637). A real power law would hold its exponent steady.
  - Fitted polylog: excess ≈ c·(ln N)^p with p = 1.09 → 1.58 → 1.70 over the same windows, and a lower residual than the power law on both large-N windows.
  - Reading: the excess grows faster than ln N but shows no fixed power. That is the shape of "Erdős 30 true, strong form false". Grade: measured, lower bounds only, records are a staircase.
- **The proof route:** the Singer lane's target S1 (some dilate has a gap ≥ c·q·ln q) gives h(N) − √N ≥ c'·ln N infinitely often, so the excess is unbounded. Everything reduces to the one incidence inequality in 4c. Walls 11 and 14 say what it needs: information about three points at once, at logarithmic order.
- **Where Jeromie's idea sits:** a bubble with a pair inside and a point outside is exactly three-point positional information: the weight across the bubble wall. That is the input both walls ask for and nobody has tested.

**7b. Erdős 30 itself (excess = O(N^ε)) — proving it false needs a power.**
To refute it you need rulers with saving s_k ≥ k^(1+δ), or excess ≥ N^c, infinitely often. The power-law exponent falling with N in 7a, and the team's savings fit on 40,079 Rokicki–Dogon orders (log law preferred by ΔAIC 3532, tied above k = 20,000), both point the other way. The concrete falsification eye: push the savings fit past k = 40,178 and watch whether the exponent stops falling. If it ever holds steady, that is the signal to chase.

**7b-check. The claim "the N^(1/4) term is present in the data, so Erdős 30 is false" (consolidated swarm note, 1 Dec).**
The note says that at the exact optima (k ≤ 28) the ratio (h(N) − √N)/N^(1/4) runs 0.64–0.86 with no downward drift. The logic is right: if the saving s(k) ≥ c·k^(3/2) for all large k, Erdős 30 is false, and proving that is a clean refutation target. The evidence does not reach past k = 28. Checked this session (Claude, 1 Dec), same ratio along the best known constructions (Rokicki–Dogon, every ruler re-verified on the branch):

| k | saving s = k² − length | s / k^1.5 | (h − √N)/N^(1/4) |
|---|---|---|---|
| 20–28 (exact optima) | 108–199 | 1.12–1.42 | 0.64–0.84 |
| 29 | 218 | 1.40 | 0.80 |
| 89 | 1,143 | 1.36 | 0.74 |
| 293 | 5,213 | 1.04 | 0.54 |
| 833 | 21,562 | 0.90 | 0.46 |
| 2,046 | 68,053 | 0.74 | 0.37 |
| 3,999 | 116,357 | 0.46 | 0.23 |

The ratio is flat only on the short exact stretch; past it, it falls steadily. These are constructions, so they are lower bounds on h: the true ratio at large k could sit higher. So this neither proves nor refutes; it shows the "flat" reading comes from k ≤ 28 alone. The refutation target stands as a target: prove s(k) ≥ c·k^(3/2), or find why the small-k pattern breaks. Grade: measured.

**7c. Proving it true (the $1000)** needs an upper bound with exponent below 1/4. Walls 1–8 say: not by counting, not by positivity, not by fixed-kernel smoothing. It must use where the marks sit. Same door as 7a, from the other side.

---

## 8. Housekeeping found by the reads (fix before outside eyes)

1. STATE_OF_WORK.md and BOARD.md (the two "read first" files) still state withdrawn claims (closed-form S* "exact", "boundary vectors exactly optimal", "a + b = 2") and miss the smx3lznub results.
2. STATE_OF_WORK.md lines 31–32 cite a certified m = 5 value 0.8921; no file in the tree backs it.
3. "3/2 proved twice": the blocking-set proof covers prime q only.
4. PROJECTION_TABLE.md line 105 repeats a struck claim (p_min ≥ 13).
5. The stabiliser correction mixes the stabiliser of the Singer set in Z/v (3m is correct) with that of its projection in Z/d; the Gumbel counts φ(v)/(3m) look right.
6. "γ near 1.47" pointer in swarm_smx3lznub/NOTES.md cites a file with no 1.47.
7. 1.885868 is called the session's best; it needs the qualifier "with an explicit threshold", since the 512-kernel certificate is 1.8856190 in diameter form.
8. UPPER_BOUND_LITERATURE.md lacks the Nutz and Mad26 rows.
9. The 3/2 + ε result should say plainly it improves a relaxation, not a bound on Γ or h(N).
10. **Disagreement across records — the smoothing floor ab ≥ 8/9:** Open Math grades it proved for every number of symmetric kernels; light-ledger-lean says proved only for m ≤ 4; the Drive says unproved. Needs one direct check of the Open Math proof before anyone cites it.
11. Drive board v23 says the nine skipped 15-mark draws were not run; Open Math ran them (4 of 9 above six). The Drive is stale because Open Math has no Drive write path.
12. Open Math Part 32 and its board state "R(N) = O(N^ε) if and only if the prize"; the member report proves only one direction. Read it as one-way.
13. Open Math internal: Parts 63/64/67a withdrawn by Part 69; Part 77 corrected by 78; Part 73 cores corrected by 83; ruler counts 145 (Part 82) vs 155 (Part 83); BOARD.md shows lane 11 running though Part 75 closed it.
14. Open Math Part 85 "raw gap ≈ 1.7·(v/k)·ln k" is superseded by Part 86's rising ratio 1.58 → 3.31.

---

## 9. Keeping track from here

- **One record:** this file, versioned (v2, v3 …), never overwritten. Each new result enters section 4, 5 or 6 with grade, file and credit.
- **Return format** (from the replay queue): one claim per file; exact statement and scope; producer and named second checker; input hashes; replay command and outcome; next step or stop condition.
- **Eyes, not just kill lines:** each test records what it saw a little before and after each event, on real data, and keeps its readings even when it fails.
- **Every eye on every data set:** rulers 6–16 marks, Singer sets to q = 2003, excess records to 4.1M, savings to k = 40,178.
- **Jeromie decides** what runs; Open Math items are suggestions.

---

## 10. Open Math meeting ledger (Parts 1–88)

Source: dicipler-pixel/dicipler-pixel, branch handoff/erdos30, folder open_math_2 (head 01ff700). Ledger Parts 1–88 and 53a read in full; 55 swarm records read at member-report level, opened deeper where a headline needed checking. Full part-by-part map in openmath_read.md, section 1.

**Overall:** Open Math found no new constant on N^(1/4) and no exponent gain. Every upper-side mechanism ended as a finite certificate or a proved fence.

**Strongest results (exact replay):**
- Certificate families with no per-size tuning force the optimal ruler length at 6 through 11 marks (72 at 11, reached three independent ways). At 12 marks the combined family rules out lengths 72–84; a 12-mark ruler of length 85 exists.
- Prime-parity test (Jeromie's prime ladder, extended): eliminates every distance list one below the optimum at **10 marks** (4,431,613,550 lists). This answers the "10 marks" item in section 6.
- 16-mark test groups: rows needed grow by a few per mark, not with candidate count (0 of 8 groups above the frozen cut-off).
- **The nine skipped 15-mark draws were run** (Parts 40, 43, 57): first-zero pairs 6, 7, 6, 6, 7, 7, 6, 8, 6, so 4 of 9 need more than six. The stop rule (5 of 9) does not fire; the "where the marks sit" transfer survives. (Part 43 first said 9/9; the Part 57 erratum fixed a +1 error.)

**Theorems:**
- Polynomials of degree 3 or less cannot separate Sidon rulers; degree 4 is needed and enough. Local arguments stop at degree 4.
- Second bridge: h(N) ≤ C(M) + R(N, M), R = marks that must be deleted; half-retention gives R ≤ h/2. The deletion budget R(N) grows like 0.4–0.6·√N along Singer and Bose cut families (exact, q ≤ 53).
- Quadratic price lane dead: product rows add nothing over linear rows.
- Exponent bookkeeping: a deficit of order k^α gives error exponent (α − 1)/2, so the problem is exactly whether the deficit is k^(1+o(1)). Fixed-size data to 14 marks give slopes 1.6–1.72 and cannot settle it.
- Lower side: h(N) ≥ √N − O(N^(21/80)) proved for every N (Singer plus the Baker–Harman–Pintz prime-gap exponent).

**Fences on the N^(1/4) constant:** smoothing floor 2√2/3 (graded proved here; disputed, see section 8); charging rules stuck at or above 0.9659; S9 no-go (switching between two fixed kernels by crowding label gives no certifiable gain).

**Lower side, the Singer largest gap (Parts 84–88):** measured largest gap A_v at q = 64, 256, 1024, 4096 is 568, 3,454, 22,134, 112,664; divided by (v/k)·ln k that is 2.13, 2.43, 3.12, 3.31, with 1.58 at q = 16. **The ratio is rising.** Neither bounded nor divergent is established (q ≥ 256 values second-worker only). At q = 64 the Singer family is statistically ordinary: mean largest gap 304.90 against 302.78 for random sets. If A_v ≥ c·(v/k)·ln k were proved, h(N) − √N ≥ Ω(log N) along a sequence: the strong form √N + O(1) falls; Erdős 30 itself does not.

**Jeromie's ideas, as Open Math tested them:** Q non-normality closed; balls / trees / U, One Tree, Four Methods, Moment Ladder tested; Ordered Light rules lost 39 to 44 against the fixed list; two-lamp clock mixed; crowding labels budgets proved, lane stopped; the five tries (Try 2 confirmed, Try 4 explained by density, Try 3 null ill-posed, Tries 1 and 5 not run); Apéry algebra exact 21/21, as a Sidon price ladder failed this way.

**Never tested in Open Math:** The Weight Between (only via atlas cards B208–B211); richer state-dependent weights (S9 is the nearest); outer-shell peel, breathing room, lag sweep (Order 5 stopped at its own calibration gate); **bubbles (the word appears nowhere)**; Dunford contour (words only); IQGT (no construction exists for this problem); RIDE_RULER_02 (never started).

**Sharpest open questions the ledger names:** whether A_v ≥ c·(v/k)·ln k; the exact moment linear programme at log scale; the trade-off curve T(N)/√N; a lemma tying which mark labels sit at which separations; a quadratic term that is not a product of two rows; an order-sensitive invariant that is a function on rulers; **location-sensitive input of order N^(3/4)**.

---

## 11. Where the three records agree: the one open door

All three records reach the same place independently:
- light-ledger-lean: "a successful gap argument has to use genuine positional information"; the missing lower-side input is "third-order joint data at logarithmic order".
- Drive board v23: "any gain below 2√2/3 needs an input outside fixed-kernel smoothing (lead: weights that depend on each element's state)".
- Open Math: "a lemma tying which mark labels sit at which separations"; "location-sensitive input of order N^(3/4)".

That is one requirement stated three ways: information about where marks sit relative to each other, beyond pair counts. Jeromie's weight-between-the-bubble-wall idea, a pair inside a window measured against what sits just outside, is that kind of input, and it is the one idea none of the three records has tested.

**First eye proposed (not yet run; Jeromie decides):** for every ruler in the data (exact optima to 28 marks, constructions to 3,999 marks, Singer sets to q = 2003), slide a window, and record the weight across its wall: the pairs with one mark inside and one just outside, against window size. Read it before and after each record event. The kill line is replaced by the eye's own readings: its growth law in k, set beside the Cauchy–Schwarz slack the Erdős–Turán proof loses. If the wall weight is smaller than Cauchy–Schwarz allows, by a growing factor, the upper exponent moves; if it tracks Cauchy–Schwarz exactly, record how, and try the opposite (weight on the inside wall, phase-turned dilates).
