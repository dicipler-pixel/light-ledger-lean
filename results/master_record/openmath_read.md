# Read of the Open Math record on Erdős Problem 30 (branch `handoff/erdos30`, repository dicipler-pixel/dicipler-pixel)

Read-only pass, 1 December 2026. Clone at `/home/claude/dp-erdos30` (head `01ff700`, 1 Dec 2026 10:21 UTC). Nothing was edited, committed or pushed.

**What was read in full:** `open_math_2/results/meeting01/MEETING_01_OPENMATH.md` (the ledger, 3,307 lines, Parts 1–88 plus Part 53a, the Round-1 verdict and a verification note); `results/BOARD.md`; `results/MASTER_PLAN.md`; `results/THE-PROBLEM.md`; `meeting01/STATUS.md`, `LIT_CHECK_v1.md`, `FINDINGS_v3.md`, `MEETING_01_PLAN.md`; `swarm_records/README.md`; the run orders (`run_orders_v1_1/staged/OPEN_MATH_ORDERS_v1_1.md`, `OPEN_MATH_ORDERS_v2.md`, `BREATHING_BALLS_01_NOTE.md`) and Open Math's order outputs (`BREATHING_BALLS_02_log.txt` and the report files beside it, by name and by the ledger's quotation).

**Swarm records:** 55 swarm directories. There is no single SUMMARY file per swarm; the closest are the swarm README and, per member, a headline report and sometimes small `*summary*.json` files (82 of them). I read the head (status and result lines) of each member's headline report, and opened deeper only where a summary made a headline claim I needed to check (the second-bridge definition, the smoothing-barrier proof scope, the Atlas audit rows for the "Weight between" cards). A one-line map of every swarm is in Appendix A.

**Abbreviations, spelled out once and used sparingly.**
- h(N) = largest Sidon set in {1,…,N}. A Sidon set on a line = a Golomb ruler; k = number of marks, D = diameter (span).
- G(k) = optimal (shortest) k-mark ruler length. "Deficit" = k² − G(k) (how far below k² the optimum sits).
- C(v) = largest Sidon set in the cyclic group of integers modulo v; B(v) or P(v) = the counting bound ⌊√(v − 3/4) + 1/2⌋; δ(v) = B(v) − C(v).
- COT = Carter–O'Bryant–Tao (arXiv 2610.36207, 2026). CHO = Carter–Hunter–O'Bryant (published 2025). HZ = Hou–Zhao (arXiv 2607.01169v3). BHP = Baker–Harman–Pintz (prime gaps p^0.525).
- LP = linear programme. SA = Sherali–Adams lift hierarchy. CP-SAT = Google's constraint-programming satisfiability solver. MILP = mixed-integer linear programme.
- "Rule R", "pair-slot", "model-3", "M4" = families of linear rows (inequalities) used to certify that no k-mark ruler of diameter D exists (defined in ledger Parts 9, 21, 24).
- "Atom" = one candidate mark configuration; "fiber" = all candidates sharing a fixed diameter and fixed central marks; "pairs to empty" = number of gap-pair rows needed before the zero-supplier closure deletes every candidate in a fiber.
- Status tags used below: **proved** (written proof, checked by a second worker), **Lean** (machine-checked), **exact replay** (exhaustive or exact-arithmetic computation reproduced by an independent second implementation), **numerical** (computed, finite, not a proof), **refuted**, **withdrawn** (the ledger itself retracted it), **admin** (process only).

---

## 1. Ledger map, Parts 1–88

Times in part headers from Part 66 on are estimates (Part 87); read the numbers as order, not clock.

| Part | What was tried | Result | Status |
|---|---|---|---|
| 1 | Count missing short distances below w = ⌊k^(3/2)⌋ on 61 rulers | Singer cuts: 0 missing for every q ≥ 11; Bose 1–8; Ruzsa 4–23; optimal 0–6 | numerical (Ruzsa fit corrected in Part 14) |
| 2 | Q(w) = ‖BBᵀ − BᵀB‖² (non-normality / self-commutator) excess over a Cauchy–Schwarz floor | Meeting's floor false (Q = 4 < 40/7); corrected binary floor proved; max over w of the excess = k(k−2)(k²−1)/6 for every ruler (arrangement-blind); optimal rulers *less* non-normal than random (−0.62 median, 2/70 positive) → Q closed as a prize route | floor proved; "unique maximiser" withdrawn (Part 13); closure is a judgement, not a theorem |
| 3 | Replay of the 9-mark endpoint-weighted benchmark; extend to k = 10, 11 | 80 rulers at (9,48), true max 32 vs mean-feasible 36; separation grows (k = 11 later corrected 52 → 41.6) | exact replay; Θ(D) reading withdrawn (Part 14) |
| 4 | E-INTEGER: distinctness only as an averaged inequality | Collapses: D_bound = k − 1 + √((k−1)/2), deficit Θ(k²) | proved; "cannot express distinctness at any level" overstated (distinctness is linear in occupancy) |
| 5 | Target A: two-channel moment-recovery fence in Lean | Kernels identical for all t ⟺ moments agree for all n < q₁ + q₂; sharp by a rational pair | Lean; "any capacity certificate" reading downgraded to heuristic (Part 14) |
| 6 | Lead's v7 lifted assignment LP (triangle lift) | (8,33) lift-feasible (true minimum 34); (9,48) optimum exactly 83/2 = mean model — lift adds nothing at calibration | exact replay |
| — | Round-1 verdict | No signal above baseline; no k^(3/2) law; integer-additivity separation real but not chargeable | summary |
| 7 | Cross-check of GPT Cycle 1 | k = 8 ladder 32 / 33 / 34 (Farkas prices checked over all 736,281 and 906,192 configurations); one-mark-conditioned model = true optimum at k = 8 and on 14 (9,D) cells | exact replay (census counts later found wrong, maxima stand) |
| 8 | Lead note v10, GPT Cycle 2, square-root-depth proof audit | k = 11 one conditioned bit → 72; k = 13 certificate D ≥ 106; failures recorded (D = 126 atom; 399-atom law with every atom non-Sidon: "optimisation ≠ support recovery"); SA lift obstruction to depth √(k/32) − 4 stands | proved in scope; exact replay |
| 9 | Rule R defined (condition only marks 2..k−3, lengths ≤ D/2); independent replay machinery built | Calibration under way | admin |
| 10 | v7 replay closed | D_V7(6..10) = 17, 24, 33, 43, 54; lift moves the floor only at k = 8; kill fires (deficit tracks k^1.6) | exact replay; v7 refuted as the escape |
| 11 | Lower-side audit (m10) | BHP gives h(N) ≥ √N − O(N^(21/80)) and diameter excess k^(61/40) for every k; real open target is the "for every η > 0" quantifier; Li v8 θ = 0.52 would give 13/50 (unverified source) | proved (transfer); Li input unverified |
| 12 | 16-member audit wave | Three coordinator errors: census counts (off-by-one, recounted 2, 8, 8, 42, 80, …), deficit panel labels, truncated Atlas JSON (170 of 211 cards cut at 2,000 characters). Third SA audit clean. Rule R (8,33) margin 0.00069 reproduced | corrections; exact replay |
| 13 | Q audit (m8) | "Max uniquely at w = D+1 for every ruler" downgraded to computation; literal Round-1 growth kill did *not* fire | partial withdrawal |
| 14 | Owner removes the lead; Atlas + balls/shapes/trees become the centre; ledger audit | Ruzsa fit 1.2586·k^0.6331; k = 11 separation 41.6; Target B nonzero-denominator hypothesis essential (new Lean file) | corrections |
| 15 | Atlas + instruments wave | Collision core C = T(3-term progressions) + F(parallelograms); tail row C_tail; U = 0 ∧ C_tail = 0 ∧ E[N₂₇] ≤ 1 forces D ≥ 106 at k = 13; real (non-integer) collision-free rulers are generic, so continuous geometry gives no integer floor | proved / exact |
| 16 | One Tree Every Shape kit run end to end | Byte-for-byte reproduction; order-free representations cannot see Sidon (gaps 1,2,3 vs 1,3,2) | exact replay + proved no-go |
| 17 | Four Methods ledger | S = T + P, E = T + 2P, S = 0 exactly on Sidon; ledger coordinates do *not* predict Rule R scores (16,962 atoms, scores 2–754) | proved; numerical negative |
| 18 | Arity classification | C₂ = T_AP + 2P; no common degree-≤3 occupancy polynomial separates Sidon from the parallelogram class; quartic P̂ completes: U = T_AP = P̂ = 0 ⟺ Sidon | proved (exhaustive check 8,191 subsets) |
| 19 | Rule R at (9,43) | Infeasible: two certificates (min scores 167,863 and 8) over 26,978,328 configurations; true optimum 44 forced | exact replay |
| 20 | Rule R at (10,54) | Infeasible over 886,322,710 configurations; threshold 55 = true optimum; margin "breaks upward" (normalisation caveat) | exact replay; margin trend not comparable (Part 27) |
| 21 | Conditioned-budget and audit swarms close | Model-3 min-D = 44, 55; pair-slot row E[R_d + R_e − R_dR_e − 1] ≤ 0 hits true optimum k = 5..9 with ~10–100× Rule R margins | exact replay |
| 22 | MEETING-02 launched (8 fronts) | — | admin |
| 23 | Dual-mining trap; collaborator Cycle 6 | 99.5% of lifted weight does no scoring; "strip before fitting"; collaborator 13-mark reduction 33.6M → 27.3M | verified (trap); collaborator work noted, unchecked |
| 24 | M4 = model-3 + pair-slot + C_tail + interior P̂ at k = 11 | Infeasible at D = 67..71, witness at 72 → true optimum; quartic P̂ load-bearing | exact (fully re-streamed Part 33) |
| 25 | Pair-slot alone at k = 11 | Floor 60 vs true 72 — conditioning adds 12 | exact replay |
| 26 | Capacity multi-supplier swarm | α₃ = C_R on 199,432 rows; multi-window and multi-seed fenced; slack split 99/3/0; bridge theorem: deficit k^(1+δ) ⇒ h(N) ≤ √N + O(N^(δ/2)) | proved / numerical |
| 27 | Two-Books (owner's song) 5/5 + α₃ answer | Signed C matrix = support only; cubic record sign hidden by reflection; three margin conventions must not be merged; no family has a proved uniform positive margin; forward–backward mismatch is a tautology; α₃ budget scaling *fails* (Behrend construction) and α₄ = C_R: the local hierarchy terminates at quartic | proved no-gos |
| 28 | Moment Ladder (owner's card) 5/5 | Three ladders are different objects; Q = 2(T₂ − P₂); ladder and Q complementary both ways; negative rungs carry weak diameter correlation (−0.27), no law | proved / numerical |
| 29 | Tau Ceti octet theorem (owner's other programme) | Two disjoint SL₃ octets, Lean, commit d0f293b; method template only | Lean (not Erdős) |
| 30 | Owner process review; DeepSeek Fano run filed; BOARD v1 | — | admin |
| 31 | Owner's bridge song as acceptance test; bridge swarm launched | — | admin |
| 32 | Bridge swarm 5/5 | Second bridge h(N) ≤ C(M) + R(N,M); h(7) = 4 > C(7) = 3; quartic aggregate flagged; Eye 3 = lossless re-encoding; lower coefficient −2 conditional; D₁₁ = 72 by CP-SAT; h(N) exact for N ≤ 72 | proved / exact; the ledger's "⟺" is overstated (see §6) |
| 33 | Verifier bug found and fixed | All five k = 11 M4 certificates full-stream verified | exact replay |
| 34 | k = 12 | M4 infeasible for D = 72..84, witness at 85 | exact replay (D = 66..71 untested) |
| 35 | R(N) attack 5/5 | ρ = vertex-cover number; g ≥ 2q+2 ⇒ ρ ≥ 2; 397 Singer cuts: max ρ up to 21 at q = 53 (≈ 0.4q); R(N) ≤ h − (3/4)√h + 1; scalar statistics cannot determine ρ (N = 24 pair); Bose control ρ = 21 at N = 2670; R(N) exact to N = 85 | proved / exact |
| 36 | Lead note v10 | Dot: plain rules need a growing number of rows; position-aware rules break the construction | collaborator claim, key step checked by lead |
| 37 | Modulus-tradeoff swarm 4/5 | Natural deletion already position-aware; half-retention R(N,M) ≤ ⌊h/2⌋; C(134) = 10; per-ruler tightness min_M = q+1 at the Singer modulus | proved / exact |
| — | Verification note | √(2+√3)/2 verified; prior art confirmed; GitHub push blocked | admin |
| 38 | Ball mapper round 2 | Ordered Light Reader certified; frozen OLR-8 rule loses 39/64 vs fixed list 44/64; one new pre-count discovery (B08) | exact; negative |
| 39 | Run orders v1.1 | 15-mark fibers empty in 4–6 pairs (kill not met); replays pass; prefix (first-repeat) row empties 14-mark fibers one pair earlier | exact / numerical |
| 40 | Two-lamp clock report; nine skipped fibers | 117/117 cells reproduced; skipped fibers "7–9 pairs" | exact; skipped-fiber counts later −1 (Part 57) |
| 41 | 16-mark kill line frozen; Order 5 built | Control fiber 212,484,296 candidates, optimum alone from pair 12 | setup |
| 42 | Order 5 calibration | Gate C1 fails (V5o 21 vs 29): chaotic float runs are machine-dependent; halted | calibration failure |
| 43 | S6 manifest; first 16-mark fibers | Stop/go "fired 9/9" (later flipped); first four 16-mark fibers below the size law | numerical; partly corrected |
| 44 | 16-mark verdict | SIZE-STABLE: 0 of 8 fibers above +2; pairs grow additively with marks | numerical (frozen kill line) |
| 45 | Dispatch; S8 pilot | Tabulated Singer q ≥ 7 and all Bose candidates failed verification, dropped | admin |
| 46 | Order 2, prime-parity ladder at k = 10, L = 54 | All 4,431,613,550 lists killed; deepest prime 13 | exact computation |
| 47 | S8 crowding pilot | Union and incident budgets proved; four boundary witnesses; bucket lane cannot show association (Theorem 4) → stop | proved; lane stopped |
| 48 | Clock arm at 16 marks | 7 of 9 fibers: 2 better, 4 ties, 1 worse; control 2 pairs earlier | numerical |
| 49 | Giants deferred (disk); S9 launched against Hou–Zhao | — | admin |
| 50 | S9: mark-dependent (crowding-label) two-kernel smoothing | Scoped no-go: no certifiable label-driven gain over the fixed kernel (majority adversary) | proved (scoped) |
| 51 | Scoping memo; Try-2 discrepancy | Memo drafted, not dispatched; discrepancy blamed on the five-tries agent (wrongly) | admin; corrected Part 57 |
| 52 | Try-2 reconciliation request | — | admin (superseded) |
| 53 | 20–60-mark holdout | 20 Singer/Bose cuts built from finite fields and verified | exact |
| 54 | Two eyes on the holdout | Crowding slack explained by density (residual 0.02–0.06); near-collision first comparator | numerical |
| 55 | Standing rules | Start from raw ordered data, use IQGT as defined; where no IQGT construction exists, say so; five-lane separation | rule |
| 53a | Disk cleanup | — | admin |
| 56 | Adaptive-order swarm; GPT S,K coupling / Dunford theory | Theory assessed: correct algebra, does not help Erdős 30 | assessment, no computation |
| 57 | Erratum | Skipped-fiber column was +1; true 6,7,6,6,7,7,6,8,6 → 4 of 9 above six; five-tries agent right; adaptive order TIE; 16-mark verdict unchanged under refit | correction |
| 58–61 | Figure swarms; owner's visual grammar; "no graphs" rule | Plates accepted with one caption defect | admin |
| 62 | Idea swarm launched | Moment rungs dominated (k ≲ 1.565√D vs trivial 1.414√D) | launch + computation |
| 63 | Mixed-slack product rung | 17,633 pooled atoms → 0 | **withdrawn** as a gain (Part 69) |
| 64 | Signed prices | Collapse to nonnegative (Farkas) | proved; its "gain is non-linearity" sentence refuted by Part 69 |
| 65 | Random null for eye 1 | Matched-(k,D) null ill-posed (only 2–18 rulers per cell at k ≤ 8) | argument + computation |
| 66 | Zenodo papers; Apéry twice; priced-ladder swarm | 43 records; 21/21 identities; squaring law T ↦ T² − 2; pools (7,24), (8,33) verified Sidon-free | exact algebra; Sidon transfer a guess |
| 67 | Ladder injection; B147/B149; Atlas B95–B115 | Prices cannot change the deleted set (proof); B149 grades two propositions; "locality substitution" | proved; locality **withdrawn** (Part 69) |
| 68 | Half-distance theorem | Any repeated distance forces a repeat at d ≤ D/2 | proved + exhaustive check |
| 69 | Closure theorem | Every product-row deletion is a linear deletion; Parts 63 and 67a corrected | proved |
| 70 | Algebra lane | Squaring law in any commutative ring; Apéry recurrence for all n; 35 is not a ladder parameter | proved (classical) |
| 71 | Band theorem | Linear rows with D/3 < d ≤ D/2 clear the residual; unit-weight sums ≠ cone | proved |
| 72 | Hostile review | No canonical optimal dual exists | proved by counterexample |
| 73 | Idea swarm closes | ρ-cores (measurement); mixed-slack (superseded); fixed-cardinality sparse separator at (6,17), margin 2 | numerical |
| 74 | Eye-1 comparator jobs | Dead; confirms Part 65 | numerical |
| 75 | Priced-quadratic swarm 6/6 | Lane dead by theorem and measurement; LP 67/9, 629/56; no constant ladder parameter | proved / exact |
| 76 | ρ-core gate and B110/B114 order invariant launched | — | admin |
| 77 | Order invariant | "Function of the difference multiset" | **withdrawn** (Part 78) |
| 78 | Correction | (7,25) homometric quartet splits; the N = 24 pair are two rulers; invariant infinite on rulers | proved |
| 79 | Structure | Invariant = max over rulers of first-difference level | proved |
| 80 | Order-invariant swarm 4/4 | Dead: infinite on rulers, coarse elsewhere; reversal-invariant | proved |
| 81 | Session bundle | No Drive or GitHub write path from the VM | admin |
| 82 | ρ-core gate | Calibration never met (0 of 20); one-sided reading: o(k) cores impossible | proved (one-sided); computation (both-required) |
| 83 | ρ-core swarm exhausted | Proof e_min ≥ L/[16(k−1)]; true minimum cores 4 and 7 edges (Part 73 corrected) | proved; correction |
| 84 | Singer-gap 35-page review launched | Framed as lower-side only | assessment |
| 85 | Singer-gap swarm 6/8 | 3/2 is not a ceiling (proof); 3/2 + 10⁻⁶⁰ exact; seven repairs; census; raw gap dominates projected gap; q = 1024 row verified | proved / exact |
| 86 | Raw-gap swarm 7/8 | Question made precise; four routes shut; normalised max gap 1.58 → 3.31 (q = 16..4096); open | proved no-gos; numerical; open |
| 87 | Timestamp correction | Part times from 66 on were estimates | admin |
| 88 | q = 64 moment experiment 8/8 | Moment route is a fixed-q instrument (orders 5, 7, 11 ≈ q^0.57); first two moments blind; order 19 uniform at q = 64 | numerical; negative |

---

## 2. Strongest established results (exact numbers, status)

**Finite certificates (exact replay, mostly by two or three independent routes).**
- No-tuning row families force the true optimum G(k): Rule R at k = 6..10 (infeasible at (9,43) over 26,978,328 configurations, at (10,54) over 886,322,710); pair-slot at k = 5..9; model-3 at k = 8..10; the composition M4 at k = 11 (infeasible D = 67..71, clean minima 839, 552, 396, 244, 112; witness 0,1,4,13,28,33,47,54,64,70,72) — three routes agree on G(11) = 72 (M4 certificates fully re-streamed, CP-SAT, member chain). k = 12: M4 infeasible for D = 72..84 (minima 44, 72, 49, 44, 48, 37, 28, 77, 117, 21, 61, 22, 15), feasible at 85. Status: exact replay; scope finite; no family has a proved uniform-in-k positive margin (Part 27).
- Prime-parity ladder: every one-below-optimum distance list killed at k = 7, 8, 9, 10 (k = 10: 4,431,613,550 lists, 11,033 survive positivity, deepest prime 13). Exact computation.
- Gap-conditioned capacity rows: 15-mark fibers (17 measured) empty in 4–8 pairs; 16-mark (8 fibers, 46M–306M candidates) empty in 6–13 pairs; control optimum alone from pair 12 (212,484,296 candidates). Frozen verdict SIZE-STABLE, 0 of 8 above +2. Numerical.

**Theorems (proved, second-worker checked).**
- Arity theorem: no common degree-≤3 occupancy polynomial separates Sidon from the parallelogram class; U = T_AP = P̂ = 0 ⟺ Sidon (Part 18). α₄ = C_R exactly: any additive collision uses ≤ 4 new marks, so local hierarchies terminate at quartic; α₃ budget fails (≥ t^(1−o(1)) on scaled seeds) (Part 27).
- Second bridge: h(N) ≤ C(M) + R(N,M) for every M; R(N,2N−1) = 0; h(N) ≤ C(N) false at N = 7. Half-retention R(N,M) ≤ ⌊h(N)/2⌋. ρ = vertex-cover number of the wrap hypergraph; g ≥ 2q+2 ⇒ ρ ≥ 2 on Singer cuts (Parts 32, 35, 37).
- Bridge theorem: deficit O(k^(1+δ)) ⇒ h(N) ≤ √N + O(N^(δ/2)); deficit exponent 3/2 ⟺ the N^(1/4) term (Parts 12, 26).
- Half-distance and band theorems, closure theorem (product rows ⊆ linear cone), signed-price collapse (Parts 64, 68, 69, 71).
- S8 budgets: |U||V| ≤ |I ∩ Z| ≤ 4R+1 and ΣL = ΣRt = short ≤ R (Part 47). S9 no-go for label-driven two-kernel smoothing (Part 50).
- Singer-gap package: projected-gap ratio exceeds 3/2 (lim inf ≥ 3/2 + ε; quantified 3/2 + 10⁻⁶⁰); transfer: a cyclic gap G gives k = q+1 marks in v − G + 1 integers (Parts 85, 86).
- λ = 1 alone caps the max Singer gap at ⌊3q/2⌋ + 1 (Part 86).
- Target A (Lean): identifiability threshold n < q₁ + q₂, sharp (Part 5).

**Pre-ledger results recorded in MASTER_PLAN (swarms of 26–27 Nov).**
- Akwei's smoothing barrier ab ≥ 8/9 (√(ab) ≥ 2√2/3 ≈ 0.942809) graded PROOF for "any finite number of symmetric probability kernels, arbitrary real boundary weights" (smwzjx2ve m1), with exact optimum a = 4/3 − 1/(3n²), b = 2/3 + 1/(3n²); Varlamov's n = 512 certificate 0.942809491151629 replayed (12,289 inequalities). **See §6 — the branch disputes the scope.**
- Endpoint-charging family sharp constant √(2+√3)/2 ≈ 0.965926; one-charge coupling cannot beat it (smwzm5vgu, four derivations).
- δ(v) ≤ 2 for all v ≤ 306 (by citation + witnesses, attribution disputed); C(134) = 10 (prior art OEIS A260999, Buratti–Stinson); δ(314) ≤ 2 with Lean witness; no 18-mark Sidon set modulo 308 (proof).
- n = 3 "tree bound" refuted for both kernels (THE-PROBLEM.md; this is the sixteen-matrix side question, not Erdős 30).

---

## 3. Bearing on the four questions (kept separate)

### (a) The constant on the N^(1/4) term

- Literature as confirmed in LIT_CHECK_v1 (27 Nov): CHO 0.98183 (published); COT Corollary 1.1: 0.945·N^(1/4) + 0.447 for all N; COT Corollary 1.2: 0.94304·N^(1/4) + 0.44466 for k ≥ 483 (diameter form k² − 1.88607k^(3/2)); HZ 0.94349; Akwei/Varlamov 0.9428095 (certificate value 0.942809491151629, Varlamov authored; the team's own earlier jointly-optimised certificate is listed on Tao's page 5a as 0.94325*).
- smwyex7ua m4 (pre-ledger): diameter form b∞ ≤ 1.95265 (AlphaEvolve point, independently re-verified) ⇒ 0.976325 — superseded by the above.
- Fences on methods (proved): HZ smoothing class floored at 2√2/3 (scope disputed, §6); unweighted higher moments, mass-augmented projection and p > 2 norms cannot improve it (smwzjx2ve m3, m5; L³ certificate 0.9591 > 8/9); charging-rule families floored at √(2+√3)/2 ≈ 0.9659; mean-only relaxations fenced; S9: mark-dependent label assignment between two kernels gives no certifiable gain (majority adversary), so the crowding labels do not lower the constant through that relaxation.
- The one door named for the constant (MASTER_PLAN §11): location-sensitive arithmetic input of order N^(3/4) (V + SΔ ≥ ηN^(3/4) lowers γ by η/2). No instrument in the ledger produced such an input.
- Open Math never produced a new N^(1/4) constant. Its own BOARD says the strongest proved upper *bridge* it names is the classical 2k^(3/2) − k (coefficient 1); that is a statement about its own bridges, not about the literature.

### (b) The exponent 1/4 on the upper side

- Exact equivalence (smwyex7ua m4, re-derived): Erdős 30 ⟺ b∞ = 0 where b∞ = limsup (k² − G(k))/k^(3/2); more generally deficit k^α ⇒ exponent (α−1)/2 (Part 12, m16; Part 26 m5). An exponent gain needs deficit O(k^(3/2−η)); the prize needs deficit k^(1+o(1)).
- Measured deficits on finite panels: slopes 1.60–1.72 (k ≤ 14); m16 proved the mean model's deficit is exactly Θ(k^(3/2)), and that a finite panel cannot separate 3/2 from 1.6 (nonidentifiability).
- Proved obstructions to relaxations reaching a smaller exponent: SA pairwise lift dead below depth √k (three independent audits); averaged distinctness collapses (deficit Θ(k²)); v7 lift adds nothing at k ≠ 8; mean-assignment relaxation admits D = k² − (2/√3)k^(3/2); α₃ capacity support Ω(N) on scaled obstruction families; local arity hierarchy terminates at quartic; Dot's theorem: plain (position-blind) rules need growing row counts.
- Second bridge: R(N) = O_ε(N^ε) would give the prize (proved direction only). Measured: R(N) = 5 at N = 78, 82, 84 (≈ 0.55–0.6√N); Singer and Bose cut families force ρ ≈ 0.4q, up to 21 at N ≈ 2700. So at M = N the deletion budget grows like √N on two infinite families (computation, q ≤ 53); the tradeoff over M is tight per ruler (min_M = q+1), so the global tradeoff curve T(N) = min_M[C(M) + R(N,M)] is the open object. Nothing proves an exponent below 1/4.
- Verdict across the ledger: no exponent improvement; every upper-side mechanism found is either a finite certificate or a fence.

### (c) The lower side

- Proved transfer (Part 11, smwzjx2ve m6): Singer + BHP gives h(N) ≥ √N − O(N^(21/80)) and G(k) ≤ k² + O(k^(61/40)) for every k; any uniform prime-gap exponent θ gives θ/2. Li's claimed θ = 0.52 would give 13/50 (source assertion unverified; the shipped numerical checks are commented out).
- The cyclic bridge h(N) ≥ C(N): the "−2" coefficient (√N − 2) is conditional on universal δ(v) ≤ 2, which is certified only for finite ranges (v ≤ 306 by citation and witnesses); C(v) ≥ B(v) − 1 is false at v = 134 (prior art). Lane parked as having no prize path.
- Singer-gap lane (Parts 84–88): proved that the projected-gap ratio exceeds 3/2; the raw-gap transfer is exact; if A_v ≥ c(v/k) ln k were proved, h(N) ≥ √N + Ω(log N) along a sequence — a lower-order gain, not the prize. Measured A_v: q = 2..47 coordinator-verified (e.g. q = 41 → 326, q = 47 → 342), q = 64, 256, 1024, 4096 → 568, 3454, 22134, 112664 (second-worker only); normalised ratio 1.58, 2.13, 2.43, 3.12, 3.31 — rising, neither bounded nor divergent established. λ = 1 alone gives only 3q/2. Moment route is fixed-q only. Singer family is statistically ordinary at q = 64 (mean max gap 21953/72 ≈ 304.90 vs random 302.78).
- None of this touches the prize's upper statement; the ledger says so each time.

### (d) Finite values

- h(N) exact for N ≤ 72 (h = 10 on [56,72]) (Part 32); pre-ledger smwyex7ua m1: certified h(N) for N ≤ 128. G(9..16) = 44, 55, 72, 85, 106, 127, 151, 177 used as truths; G(11) = 72 and the k = 12 band certified here.
- Census at (9,D): counts 2, 8, 8, 42, 80, 192, 334, 796, 1398, 2850, 4194 for D = 44..54 (corrected Part 12); exact-(k,D) ruler counts at k ≤ 8 are 2–18 (Part 65); (6,19) has 40 rulers; (6,17) has 8; (7,24) and (8,33) have 0.
- R(N) exact through N = 85; C(M) exact through M = 156 (C(134) = 10 = P − 2, C(136) = 11); per-q max ρ over all 397 Singer cuts at q = 2..53: 1, 1, 2, 3, 4, 5, 6, 7, 8, 11, 12, 14, 16, 17, 18, 21.
- Singer-gap census through q = 500 (document-reported; ends verified) plus q = 1024 (M = 5391, T = 94,832,040).
- Prime-parity ladder closes at k = 10; sixteen-mark capacity fibers all emptied.

---

## 4. No-go and kill results, stated precisely

1. **Q(w) non-normality**: max over w of the corrected excess equals k(k−2)(k²−1)/6 at w = D+1 for every ruler (proved identity), so it carries no location signal; at the natural width optimal rulers sit below random (lead's 70-ruler baseline). Closed as a prize route by judgement; the literal growth kill did not fire.
2. **Averaged distinctness** (E-INTEGER): relaxation diameter k − 1 + √((k−1)/2).
3. **v7 triangle lift**: equals the mean model except at k = 8; deficit tracks k^1.6 on the panel.
4. **SA pairwise position hierarchy**: obstruction up to depth ⌊√(k/32)⌋ − 4 (no capacity rows, no positive-semidefinite rows) — proved, three audits.
5. **Bounded-support price transfer**: a price family with bounded position or length support scores 0 on all scalings of a fixed non-Sidon ruler — no bounded-support rule separates universally (Part 8).
6. **Cubic arity**: no common degree-≤3 occupancy polynomial; quartic P̂ is necessary and sufficient with U, T_AP.
7. **Local arity terminates**: α₄ = C_R; unqualified α₃ scaling false.
8. **Continuous geometry** (Face Lab): collision-free real rulers generic at every real D — no integer floor from continuous geometry.
9. **Order-free representations** (One Tree kit, ball end scalar): cannot see Sidon.
10. **Ledger coordinates** (Four Methods T, P, E): do not predict Rule R scores.
11. **Scalar/counting statistics** cannot determine the deletion coefficient ρ (N = 24 pair: identical vectors, ρ = 1 vs 2).
12. **Projection-side position-aware deletion** adds nothing: deletion is already a minimum over all subsets; per-mark relabelling is tautological.
13. **Multi-window and multi-seed capacity**: telescoping identity and common-capacity inequality — no new tightening.
14. **Nonlocal quartic aggregate** (canonical unit weight): support Θ(N³), converts only to pigeonhole — flagged.
15. **Eye 3 charge reader**: lossless re-encoding of the distance profile.
16. **Signed C matrix, cubic record, singleton channels, forward–backward books**: support-only / sign hidden / no signal / tautology.
17. **S8 bucket association**: joint shuffles preserve every bucket cell (Theorem 4) — cannot show a gain.
18. **S9**: quota-respecting majority adversary achieves at least the fixed-kernel value; label-graph adversary strengthens it; envelope trap's correct form 2Σ M(δ) ≥ 1 − c_s; incident budget redundant.
19. **Signed prices**: valid only if nonnegative (Farkas completeness).
20. **Product (quadratic) rows**: Q = −R₁R₂ > 0 forces a positive constituent row — product rows add nothing at any cutoff, event set or price; prices change only search cost; cutoff ≥ D/2 complete; band (D/3, D/2] clears the rest; residual-only LP infeasible; no canonical dual.
21. **Ladder/Apéry price injection**: deleted set independent of every positive price; no constant per-step ladder parameter (13 and 32 distinct values); Apéry recurrence fails at the first nontrivial step on both pools.
22. **B110/B114 order invariant m***: infinite on every ruler (cannot rank rulers); maximum of small first-difference levels elsewhere.
23. **ρ-cores**: one-sided reading e_min ≥ L/[16(k−1)] ≈ k/32 — o(k) cores impossible (proved); both-required ν/k ≥ 0.18 on 155 larger rulers (non-calibrated computation).
24. **Singer max-gap routes**: λ = 1 alone caps at 3q/2; Fourier/Gauss completion vacuous (needs q^(5/2) log q > v); two moments insufficient; symmetric Minkowski vacuous for q ≥ 5; first two window moments equal the random model's (λ = 1), first separation at order 3; Bonferroni order grows ≈ q^0.57.
25. **Matched-(k,D) random null**: ill-posed at near-optimal sizes.
26. **Ordered Light rule OLR-8 / DIG-8**: lose to the fixed inspection list (39/64 vs 44/64; 19/64 vs 30/64).
27. **Adaptive test ordering**: tie (2 better, 2 worse, 5 equal of 9).
28. **Breathing balls 01** (staged note, not Open Math's run): kill fired at 8 and 9 marks; Order 5 (02) halted at its calibration gate.
29. Pre-ledger: smoothing barrier ab ≥ 8/9; one-charge coupling ≥ 0.9659; E-ATLAS: 24 narrow applies, 37 refuted transfers, 324 no-link over 385 card-stratum rows.

---

## 5. Jeromie's named ideas and instruments: tested or not

**Tested, with outcome numbers.**
- **Non-normality / self-commutator reading Q(w)** (his "location-aware reading"): closed — optimal rulers less non-normal than random (−0.62 median, 2/70 positive); max excess arrangement-blind; separates all 31 homometric pairs but carries no diameter law (Parts 2, 13, 28).
- **Balls (late-echo wall, seam), trees (ring defect, tail-and-tip, U statistic)**: exact identities (S = H − T, C_R ≤ S ≤ H, sharp at 4 marks; total-hole identity D = C(k,2) + H); U enters the k = 13 certificate (U = 0 ∧ C_tail = 0 ∧ E[N₂₇] ≤ 1 ⇒ D ≥ 106); ring-defect picture corrected by counterexamples (Part 15). Round-trip echo separates 27/31 pairs (MEETING_01_PLAN).
- **Breathing balls 01** (lead's run, staged): 512 trials, share reaching optimum at 8 marks: baseline 14, flow 1, breathing 3, breathing + vibrating 8, cross below a third 3, cross above two-thirds 11, outer kicks 3, inner kicks 29 (2.1× baseline); all 0–1 at 9 marks. Kill fired; each requested rule lost to its opposite. Clock lag in V2 was 0.7 rad.
- **Breathing balls 02 (Order 5)**: calibration C1 failed (V5o 21 vs 29; V3 6 vs 8 passed); C2, C3 passed (peel addition error 2.6×10⁻¹⁵); driver stopped. Pre-declared observation confirmed: the peel sum along the outer shell telescopes to ½·ln(g_{j+1}/g_{i+1}), so the outer-shell field depends only on boundary-gap ratios.
- **One Tree Every Shape kit**: run end to end, byte-for-byte; no-go for order-free views.
- **Four Methods ledger**: exact; coordinates do not predict certificate scores.
- **Moment Ladder card**: mapped exactly (Q = 2(T₂ − P₂); complementarity both ways; even/odd split is not ruler algebra); rungs dominated as a bound (k ≲ 1.565√D, weaker than 1.414√D).
- **Two-Books song tricks, Bridge song**: five tricks each tested (no diameter signal); the bridge test produced the second bridge.
- **Eye 3 charge reader** (two-charge trace 2 − 4(b−a)²): lossless re-encoding.
- **Face Lab, Reciprocal Atlas, Ordered Light Reader**: Face Lab WALL18 pair separated by labelled walls (5/16 vs 5/14); continuous geometry gives no floor; Ordered Light Reader certified (637 prefixes, 248 rejections all witnessed), its rules lose to the fixed list.
- **Gap-conditioned rows / moving cut / two-lamp clock / prefix row**: 15- and 16-mark fibers emptied; clock arm mixed at 16 marks (2 better, 4 ties, 1 worse; control 2 pairs earlier, 44% pre-count cut); prefix row one pair earlier on all eight 14-mark fibers; shuffled keys never help (geometric effect).
- **Crowding labels (S8) and the five tries**: budgets proved, bucket lane stopped; Try 2 (pairs to empty) confirmed (4 of 9 above six); Try 4 (crowding at k^1.5) explained by density on 20–60 marks; Try 3 (near-collision spread) first reading 0.214/1.76 vs random 0.333/0.98, null ill-posed; Tries 1 and 5 routed, not run.
- **Prime-parity ladder (SCOUT_FP_PARITY)**: closes at k = 10.
- **Apéry twice / trace ladder (Count Me as One, Zenodo 24403983)**: algebra 21/21 exact, mechanism T ↦ T² − 2; as a Sidon price ladder: dead (Parts 66–75).
- **Atlas** (211 cards): E-ATLAS 24 narrow applies / 37 refuted / 324 no-link; dwelling reads of B95–B115; B37 → ρ-cores (dead); B110/B114 → order invariant (dead); B102, B103, B104, B105, B108, B115 read as support for existing fences.
- **Tau Ceti octet template** (action/character separator): stated as the method shape; no separating action on law space was ever constructed.
- **Connection-energy Targets A and B**: Lean fences (identifiability threshold; Chebyshev/Pincherle trichotomy, c = 0 tail zero).

**Never tested (or only named).**
- **"The Weight Between"** (Zenodo 23690415, 27 Oct): appears only as an entry in the Zenodo index (Part 66a) and as the source line ("Weight between and exit line v4") of Atlas cards B208–B211. The E-ATLAS audit graded B208, B209, B211 NO-LINK and B210 "applies" only as a no-go (a difference-census-only functional cannot determine the wall map; 31 homometric pairs, 27 with different scalar counts). The paper itself was never read or tested against Sidon sets.
- **State-dependent weights**: the closest test is S9 (mark-dependent crowding labels choosing between two fixed kernels) → scoped no-go in the relaxation. Weights that depend on each element's state in a richer way (the Drive board's lead) were not tested; the position–label–separation lemma that S9 left open was scoped in a memo (four candidate lemma classes) and never dispatched.
- **Outer shell**: tested only as "outer kicks" in Breathing Balls 01 (3/512 vs inner 29/512, likely mis-mapped to the end marks); the proper outer-shell peel-sum reading (Order 5 row R2) and its combination with breathing room (R5) **never ran** (C1 gate).
- **Breathing room** (L(t) swinging between best and best + 3, R4): never ran.
- **Phase / lag**: one setting (0.7 rad, Breathing Balls 01 V2: 3/512); the lag sweep {0, 0.35, 0.7, 1.4, π} (R6) **never ran**. "Shared phase" appears only in the cyclic 314 construction (a different lane). Moment-ladder "rung −3 first measures lag" was given to the idea swarm; no test resulted.
- **Bubbles**: the word appears nowhere in the Erdős record — never tested.
- **Dunford contour**: the GPT S,K-coupling / Dunford projector theory was assessed in words as not helping Erdős 30 (Part 56; no computation); Atlas B78 (Riesz–Dunford contours) graded NO-LINK in E-ATLAS ("no resolvent of the extension hypergraph is defined"). Never built.
- **IQGT**: Part 55 records that no IQGT construction exists for this problem; none was built, so the absence is stated rather than substituted.
- **RIDE_RULER_02 (arms from each ruler's own faces, Order 3)**: queued, never started (RIDE_RULER_01's 37 readings had failed; best AUC 0.637).
- **Two deferred 16-mark clock-arm fibers**: need ≥ 42 GB disk; not run.
- **Eyes-on-primes / Balls B twin-prime track**: staged, not scoped.

---

## 6. Contradictions with the light-ledger-lean branch and the Drive board, and inconsistencies inside the ledger

Cross-checked against the earlier reads of light-ledger-lean `handoff/erdos30` (`/home/claude/erdos30_reads/branch_read.md`) and the Drive folder (`drive_read.md`).

**Against the branch and the Drive.**
1. **The smoothing floor ab ≥ 8/9.** Open Math (smwzjx2ve m1; MASTER_PLAN §11 "twice-verified theorem for the whole certificate class"; MEETING_01_PLAN) grades Akwei's barrier PROOF for any number of symmetric probability kernels and any real boundary weights. The branch says the floor is proved only for m ≤ 4 kernel entries and unproved for every m ≥ 5 ("the largest open item in the tree"); the Drive says "the universal smoothing floor itself is unproved". STATUS.md (27 Nov) adds that the barrier needs nonnegative autocorrelation (signed kernels pass every covering inequality with ab ≈ 0.1). Possible reconciliation: the classes differ (probability kernels vs a wider admissible class), but the branch's m ≤ 4 statement says "all symmetric kernels", so this needs a direct check of smwzjx2ve m1's dual-lemma proof against the branch's FLOOR_STRUCTURE file.
2. **The nine skipped 15-mark fibers.** The Drive (live board v23) says "Not run. No held-out draw was run." Open Math ran all nine with the exact global closure (Parts 40, 43, 57): first-zero pairs 6,7,6,6,7,7,6,8,6 — 4 of 9 need more than six. Under the Drive's stated stop rule (5 of 9 kills the transfer) it does not fire. The Drive is stale because Open Math has no Drive write path (Part 81).
3. **"Weight between" / state-dependent weights untested** (Drive). Partly overlaps Open Math's S9 no-go (mark-dependent labels in two-kernel smoothing), which the Drive records only as the fixed 7/5 box-pair kill and the crowding control.
4. **3/2 + ε constant.** Open Math verifies 3/2 + 10⁻⁶⁰ (Part 85); the branch says the improvement was made effective with δ = 10⁻⁷¹. Probably two versions of the review; cite one.
5. **Diameter constant.** The branch reports three improvements of COT's 1.88607 (for example 1.885843 and 1.885868, k ≥ 1000). Open Math never mentions them and its board calls 2k^(3/2) − k "the best proved upper coefficient".
6. **Atlas versions.** Ledger uses 207 bridges (Part 62, v4), 211 (v5, Parts 14, 67c); the Drive audit uses v6 with 212 cards (B212 "copies are not independent blocks").

**Inside the ledger.**
7. **Second bridge "⟺".** Part 32 and BOARD lane 1 state R(N) = O_ε(N^ε) for every ε ⟺ the prize. The member report (smx0krovu m2) proves only the forward direction ("if one proves R(N) = O_ε(N^ε) … then …"). The reverse direction is unsupported, and it matters: Part 35 measures R(N) ≈ 0.55–0.6√N at N = 78–84 and Singer/Bose cuts forcing ρ ≈ 0.4√N up to N ≈ 2700. If the equivalence held, that data would point against the prize. Read the bridge as one-directional.
8. Part 2's "attained uniquely at w = D+1 for every ruler" → computation only (Part 13).
9. Part 3's k = 11 separation 52 → 41.6 (Part 14); Part 7's census counts retracted (Part 12).
10. Part 20's "margin collapse breaks upward at k = 10" mixes normalisation conventions; Part 27 says the three conventions must never be merged and no family has a proved uniform positive margin.
11. Part 43's S6 stop/go "fired 9/9" → 4/9 after the +1 erratum (Part 57); Part 51's blame of the five-tries agent reversed. The 16-mark size law was fitted on the erroneous column (refit post hoc; verdict unchanged).
12. Part 63 "first positive result" and Part 64 "the gain is non-linearity" → refuted by Part 69; Part 67a "locality substitution" withdrawn (69c); Part 73's promotion of mixed-slack rows withdrawn.
13. Part 73's ρ-cores were necessary, not minimum (Bose q19: 9 → 7 edges; Singer q19: 6 → 4) (Part 83c).
14. Part 77's reasons wrong (Part 78).
15. Part 82b says m4 built "81 Singer + 64 Bose" (= 145) dilated rulers; Part 83b says "90 Singer + 65 Bose" and both parts refer to "155 rulers".
16. Part 85 says the raw gap tracks "~1.7·(v/k)·ln k"; Part 86's normalised ratio rises 1.58 → 3.31 and withdraws an earlier "[1.6, 1.9] range".
17. Bookkeeping slips owned in the ledger: m3 certificate JSON Q field 100,000 vs actual 100,010 (Part 19); 992,791 vs 994,791 rows (Part 77); caption SHA naming v1 for v1_1 (Part 60).
18. Part order and times: Part 23 (06:40) sits after Part 22 (07:45); Part 53a after Part 55; Part 66 (~12:50) after Part 65 (~16:40); all part times from 66 on were estimated (Part 87).
19. BOARD.md is stale: its filing note says Parts 1–29, the v2 note runs to Part 66, and lane 11 still reads "RUNNING" although Part 75 closed it. Lane 3 says the k = 11 caveat is retired; lane 4 (collaborators' 13-mark case) still unchecked under the second-worker rule.
20. Part 62 lists "15,116 unresolved" as a fence; Part 69 shows the 15,116 were an artefact of a weak baseline.

---

## 7. Sharpest open questions, as the ledger names them

1. **Raw Singer gap (Part 86):** is A_v = max over units of the largest cyclic gap of the dilate ≥ c·(v/k)·ln k for an absolute c > 0? It would give h(N) ≥ √N + Ω(log N) on a sequence (lower-order, not the prize). Next experiment: full occupancy and factorial-moment structure at q = 64.
2. **The exact zero-free finite-support moment LP and its dual at log-scale lengths (Part 88):** zero closes the moment class; positive gives the true least certifying order. General-q growth of the order is open.
3. **Second bridge and the tradeoff (Parts 32, 35, 37):** the exact curve T(N)/√N with T(N) = min_M [C(M) + R(N,M)]; the global-versus-per-ruler gap; whether any weighting of quartic classes bounds R.
4. **Position–label–separation lemma (Part 50, scoping memo):** which separations can realise which label pairs, beyond arbitrary assignment — the one route the S9 no-go leaves open.
5. **A quadratic certificate term that is not a product of two repeated-distance rows (Parts 69, 71, 75).**
6. **An order-sensitive invariant that is a function on rulers (Part 80);** the ρ-hypergraph is the only such object; a universal proof for the both-required ρ-core reading and a calibrated reproduction of the staged 20 cuts (Part 83d).
7. **A nonlocal aggregate of quartic information that passes the bridge test (Parts 27, 29, 32)** — the octet template suggests a separating action, not more rows.
8. **Location-sensitive arithmetic input of order N^(3/4)** — the only named way under the smoothing floor (MASTER_PLAN §11, §14).
9. **Uniform-in-k margins for any certificate family (Part 27);** open cells: (11,70/71) pair-slot, M4 at k = 12 for D = 66..71, (14,126) full support, the collaborators' 13-mark case.
10. **Fixed-cardinality sparse separators (Part 73):** a compressed all-size family.
11. **α₃ at critical size k = ⌊√N⌋ (Part 27):** the owner's conjecture, not refuted.
12. Pending process items: the lead's C1 ruling for Order 5 (so the outer-shell, breathing-room and lag runs can proceed); the two deferred 16-mark clock-arm fibers; RIDE_RULER_02; a size-shifted null for eye 1; the Singer-gap census middle (q = 60–280, 380–500) and q = 4096 independent replay.

---

## Appendix A. Swarm records, one line each

Pre-ledger (26–27 Nov):
- smwyd799j — DeepSeek Fano/168 twin: 30 labelled Fano planes × 168 = 7! (filed Part 30; not Erdős).
- smwyex7pt — 3×3 rank-kernel tree bound: refuted at n = 3 by exact trees (not Erdős).
- smwyex7ua — Erdős 30 terrain: certified h(N) for N ≤ 128; cyclic analogue within 1/2 (C(v) ≤ ⌊√(v−3/4) + 1/2⌋, C exact for v ≤ 91, C not monotone); upper-constant chain re-verified (b∞ ≤ 1.95265); B₂[g] hierarchy; lower-side terrain.
- smwyjgfng, smwyl8dmm — sixteen-matrix tree question: partial reductions, obstructions (not Erdős).
- smwymw7g6 — C(v) ≥ B(v) − 1 refuted at v = 134; Singer puncturing family.
- smwyoayz4, smwyod3eg — δ(v) ≤ 2 certified through v = 272/306 (witnesses + cited classifications); ruler/seed route stops at k = 13.
- smwypcif2 — band 307–342: Singer-lift at 307 (18 marks), 16-mark searches.
- smwz22pbt, smwz2kkiw — One Tree kit copies.
- smwz2wff1 — Atlas read of all 211 cards against the open band (zero Sidon content).
- smwz3j208 — Z₃₀₈: no 18-mark Sidon set (proof), divisibility rigidity, Delsarte relaxation = counting bound.
- smwz9o0gn, smwzajjww — modulus 319: doubled class cannot be split by ≤ 3 changes; Fourier-only relaxation feasible; Lean checks.
- smwzciamz — cyclic expedition (314 witness, C(v) for v ≤ 100, affine-symmetry obstruction, transport theorem).
- smwzekmh7 — compatible capacity: double-counting criteria, no-go bounds, certificate zoo.
- smwzhz6tf — outside-wall theorem (Lean), wall signature injective at padding 23.
- smwzizbh3 — E-ATLAS: 211 cards by stratum: 24 applies / 37 refuted / 324 no-link.
- smwzjx2ve — E-BARRIER: smoothing barrier 2√2/3 (proof claim), finer moments and L^p closed, lower-side 21/80 accounted.
- smwzk834a, smwzl6xpo — Target A/B Lean fences.
- smwzm5vgu — one-charge coupling fenced at √(2+√3)/2 ≈ 0.9659.

Ledger-era: smwzp2jg5, smwzpet0d (Q excess, Parts 1–2); smwzqh2mk (E-INTEGER); smwzrqtyr (v7 replay); smwzsqfzc (conditioned budgets, SA audit); smwzuxrns (16-member audit); smwzvubie (Atlas + instruments 8/8); smwzzz6qe (MEETING-02 6/8); smx00kk0v (pair-slot dual mining); smx0ep4c6 (capacity 5/5); smx0gillp (α₃, (11,71), k = 12, 6/6); smx0gwujx (Two-Books 5/5); smx0h3pmc (Moment Ladder 5/5); smx0krovu (bridge 5/5); smx0te1lv (R(N) 5/5); smx123kk2 (tradeoff 4/5); smx19l9cf (Ball mapper round 1: DIG-8 loses 19/64 vs 30/64); smx1bpf5n (round 2: OLR-8 loses 39/64 vs 44/64); smx1u3jh7 (S8 2/2); smx1zmf8u (S9 no-go); smx2zpw44 (adaptive order tie); smx31va8y, smx31xy47, smx32xlgx (figures); smx36z3p1 (idea swarm 5/6); smx39goqy (priced quadratic 6/6, closed); smx3c9alf (order invariant 4/4, dead); smx3c9adt (ρ-core gate, exhausted, dead); smx3fpocp (Singer-gap package 6/8); smx3h8wol (raw gap 7/8, open); smx4e04ys (q = 64 moments 8/8). The README also names smx4i343b (atlas-as-index, stopped by the owner at launch), which has no directory here.
