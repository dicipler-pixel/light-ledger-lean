# Erdős Problem 30 workbench: Drive read, 1 December 2026

Read-only pass over the Drive folder "Erdős 30" (folder id 1v0qcoMcQD-V2iQD-Q897h-HJwCPiTHd3). Nothing in Drive was changed.

**The problem.** h(N) is the size of the largest Sidon set in {1,...,N}. A Sidon set (also called a Golomb ruler when it sits on a line) is a set in which all differences between pairs of marks are different. Erdős Problem 30 asks whether h(N) = sqrt(N) + O_eps(N^eps) for every eps > 0, meaning the excess over sqrt(N) grows more slowly than any power of N.

**Files read in full:** 00_START_HERE.md (replay queue, 1 Dec); Erdos30_Atlas_v6_All_Cards_and_Assumption_Audit.md (all 118,226 characters, all 212 cards and the embedded extensions); 00_LIVE_BOARD_v23.md; the Singer-gaps package 00_START_HERE.md and 03_Singer_Gaps_Review.md (Parts I and II, Appendices A to D, plus the first 25 rows of the Appendix E table; the remaining rows of that table are census numbers only); 03_Archive_Review.md; FORMAL_SCOPE.md; ANALYTIC_CERTIFICATES.md.

**Other files dated 29 Nov to 1 Dec, read in full:** SINGER_COMPARISON.md; "Erdős #30: addressed-repeat replay control" (Google Doc, 30 Nov); DOT_IDEA_GAP08_ADDRESSED_HANDOFF_2026-11-30.md; S9_FIXED_BOX_LOSS_2026-11-29.md; BALL_MAPPER_FOURTH_READING_2026-11-29.md; S8_S9_CONTROL_ADDENDUM_2026-11-29.md; TEAM_NOTE_CADENCE_v1.md; OPEN_MATH_SUGGESTIONS_v6.md; 00_LEAD_NOTE_v23.md; TEAM_NOTES_READING_01, 03 and 08; BREATHING_BALLS_01_NOTE.md; ERDOS30_TWO_END_CLOCK_AND_COMPOSED_GAPS_2026-11-29.md; RIDE_RULER_01_NOTE.md; ORDERED_LIGHT_MEMORY_AND_V1_1.md; ORDERED_LIGHT_LINEAGE_AND_PROOF.md; ADAPTIVE_FACE_LAB_READ.md; BALL_LOOP_PLACEMENT_READS.md; SPITBALL_PHASE_DECISION_2026-11-29.md; CAPACITY_GAP_08_GLOBAL_DISK_REPLAY and SHUFFLED_CONTROLS_FINAL (29 Nov); "Start here: Erdős #30 team and replay handoff" (Google Doc); SCOUTING_NOTES_v1 and v2; OPEN_MATH_BIG_ORDERS_2026-11-29.md.

**Dated in range but not opened (their content is summarized on live board v23, or they are superseded or off-topic):** live boards v15 to v22 and lead notes v15 to v22; TEAM_NOTES_READING_02 and 04 to 07; OPEN_MATH_SUGGESTIONS_v4/v5 and ORDERS v1/v1_1/v2/v3; READING_PLAN_TONIGHT_v1; SPITBALL_A, B, C, D reports (only the SPITBALL phase decision was read); Continuous_Atlas_v5_211_Card_Notes (superseded by the v6 audit, which keeps its readings); GROUND_TRUTH_NOVELTY_PHYSICS, INK_NOVELTY_KNOT_PAPERS_v1, INK_NOTES_2215 (not Erdős-specific); the Singer sub-files 04 to 07 and 13 (their text is assembled inside 03_Singer_Gaps_Review.md); two large HTML reports (Exact Transfer Tests, Quantitative Capacity Adaptation, 30 Nov); all code, CSV, JSON and zip files.

Shorthand used below, written out once: "fiber" = all candidate rulers sharing a fixed diameter and fixed central marks; "zero-supplier closure" = repeatedly deleting any candidate that has a repeated distance which no surviving candidate in its group can supply, until nothing changes; "GAP-07 / GAP-08" = the gap-conditioned capacity runs at 14 marks and 15 marks; "S6 to S9" = the job labels in the 29 Nov "Big Orders" file (S6 = nine skipped 15-mark draws, S7 = composed sum/difference certificates, S8 = crowding ledger, S9 = adaptive smoothing proof); "Dot", "Codex", "Open Math", "DeepSeek" = the team's worker AIs or services; "lead" = Claude's hourly loop.

---

## 1. Atlas v6 cards and their assumption-audit status

**Source.** Jeromie's *Continuous Operator-First Atlas* v6 (3,195,292 bytes, recovered from the pinned archive commit 0ab51ce, path results/atlas/operator_first_atlas_continuous_v6.html). It adds card B212; cards B1 to B211 are byte-identical to v5. Coverage in the audit: 212 of 212 cards and the 30 embedded extension entries.

**How the audit grades.** Each card carries (a) the Atlas's own grade (theorem, measured, derived, conjecture, reading). The audit states these are the Atlas's labels, not an independent certification of the physics. (b) A disposition: which Erdős lane the card can feed, or that it does not transfer. The four lanes are: "Finite certificate / S8 capacity" (52 cards), "Ordered returns / next placement" (75), "Uniform scaling / S9 proof hygiene" (15), and "Outside this target (source-specific, no ruler law)" (69). B212 alone is "Composition / finite-record budget; audit the hypotheses". By grade: 154 theorem, 34 measured, 10 conjecture, 8 reading, 6 derived. The audit's standing transfer rule: start from raw ordered marks, signed direction and actual pair addresses. A physical or geometric identity supplies a question, not a ruler premise. No ruler projector or IQGT tensor construction exists in this audit, and no substitute metric is used. A lane is a filing suggestion, not a claim that the instrument works.

**Embedded extension entries** (repeated under several cards): I01 curvature deficit = departure from a complex line (B1, B60); I02 turning costs only through a declared bath (B27); I03 a degenerate interface can be polar or a fold (B74); I04 a narrow open gap can guide the path (B74); I05 retarded response is not a Hermitian tangent (B23, B54, B72); I06 a scalar curvature trace drops matrix information (B1, B67, B71); I07 spectral equality fixes the active couplings (B72); I08 redistribution is a gradient with fixed normalization (B31); X01 Schur memory as one channel measure (B48, B78); X02 absorption reads the quantum metric (B22, B25, B72); X04 cancellation is not removed path work (B27, B71); X05 wall parity has a representation window (B7); X06 a trace drops Jordan data the operator keeps (B35, B78); X08 entropy misses the signed Schur offset (B6, B48); AU "the audit's own derivation" (B208 to B212). Each carries a "transfer check" for rulers, for example: a regularized solver or Fourier transform may nominate rows but cannot reject a candidate (I05); a trace or histogram counts a defect without locating its suppliers (I06); keep signed increments beside unsigned totals (X04).

**What B212 adds.** "Copies are not independent blocks." For two ordered blocks L and R, the count of distance d in their union is m_L(d) + m_R(d) + m_cross(d). Example: L=(0,2), R=(6,8) are each Sidon but distance 2 and distance 6 are each used twice. Sidon capacities do not add or multiply. Second warning: a square-root noise envelope needs a null model (N identical copies of one binary outcome deviate by N/2, not sqrt(N)).

### All 212 cards

| Card | Claim (one line) | Atlas grade | Audit disposition (lane or non-transfer) |
|---|---|---|---|
| B1 | Curvature cannot exceed what the metric affords. | theorem | Finite certificate / S8 capacity |
| B2 | Normality is exactly commutation. | theorem | Uniform scaling / S9 proof hygiene |
| B3 | Rigidity diverges as the fourth power. | measured | Uniform scaling / S9 proof hygiene |
| B4 | One metric, or five coincidences. | conjecture | Uniform scaling / S9 proof hygiene |
| B5 | Without a boundary there is no list to count. | reading | Finite certificate / S8 capacity |
| B6 | Entropy is membership ambiguity, counted. | theorem | Finite certificate / S8 capacity |
| B7 | Unit-circle roots are where the integer may step. | theorem | Ordered returns / next placement |
| B8 | A spectral question becomes a lattice question. | measured | Uniform scaling / S9 proof hygiene |
| B9 | Around a defect, the winding is what survives. | theorem | Ordered returns / next placement |
| B10 | Memory is stored in the moduli space. | measured | Ordered returns / next placement |
| B11 | Volume is a sum of dilogarithms. | theorem | Outside this target (source-specific, no ruler law) |
| B12 | Entropy production is exported misalignment. | theorem | Outside this target (source-specific, no ruler law) |
| B13 | Going around swaps the pair; twice restores it. | measured | Ordered returns / next placement |
| B14 | The budget is written on horizons. | reading | Outside this target (source-specific, no ruler law) |
| B15 | More does not buy proportionally more. | measured | Uniform scaling / S9 proof hygiene |
| B16 | A direction costs one channel. | theorem | Finite certificate / S8 capacity |
| B17 | Overflow builds the wall it overflows. | measured | Ordered returns / next placement |
| B18 | A capped capacity forces full dimension. | theorem | Finite certificate / S8 capacity |
| B19 | The wall stiffens as fast as it is stressed. | theorem | Uniform scaling / S9 proof hygiene |
| B20 | Some questions are closed to their own instrument. | theorem | Ordered returns / next placement |
| B21 | The census is the third face. | conjecture | Outside this target (source-specific, no ruler law) |
| B22 | Leakage out of a channel is the capacity. | theorem | Finite certificate / S8 capacity |
| B23 | The bound breaks at any non-Hermiticity. | measured | Uniform scaling / S9 proof hygiene |
| B24 | The gaps cancel in the ledger. | measured | Ordered returns / next placement |
| B25 | The gaps belong to the susceptibility. | theorem | Ordered returns / next placement |
| B26 | Coalescence alone is not enough. | theorem | Ordered returns / next placement |
| B27 | Turning costs, and the geometry says how much. | theorem | Outside this target (source-specific, no ruler law) |
| B28 | It does not need pure states. | theorem | Finite certificate / S8 capacity |
| B29 | The coefficients meet the classical ones. | theorem | Outside this target (source-specific, no ruler law) |
| B30 | Refraction is kinematics, not force. | theorem | Outside this target (source-specific, no ruler law) |
| B31 | Change has only one place to go. | theorem | Ordered returns / next placement |
| B32 | The two-band case sits hard against the bound. | theorem | Uniform scaling / S9 proof hygiene |
| B33 | It returns a measured topological number. | measured | Outside this target (source-specific, no ruler law) |
| B34 | A shape space carries a state-space metric. | derived | Outside this target (source-specific, no ruler law) |
| B35 | Phase crosses what amplitude cannot. | measured | Finite certificate / S8 capacity |
| B36 | One fold, read three ways. | theorem | Ordered returns / next placement |
| B37 | A finite count makes it finite. | theorem | Uniform scaling / S9 proof hygiene |
| B38 | Stress relaxes without touching the spectrum. | theorem | Ordered returns / next placement |
| B39 | Past the critical angle nothing gets through. | theorem | Outside this target (source-specific, no ruler law) |
| B40 | A prediction placed on the resolution floor. | measured | Outside this target (source-specific, no ruler law) |
| B41 | A wave born at a defective collision. | measured | Ordered returns / next placement |
| B42 | Interlacing keeps the interior real. | theorem | Finite certificate / S8 capacity |
| B43 | The last metric choice is removed. | theorem | Uniform scaling / S9 proof hygiene |
| B44 | Five keeps the sectors apart; the small block drives the large one. | theorem | Finite certificate / S8 capacity |
| B45 | Curvature over a provably flat connection. | theorem | Ordered returns / next placement |
| B46 | The failure to close is the mechanism. | theorem | Finite certificate / S8 capacity |
| B47 | The same operator rebuilds the choreography. | measured | Ordered returns / next placement |
| B48 | The seam is a Schur complement. | derived | Finite certificate / S8 capacity |
| B49 | One locus, three names. | conjecture | Outside this target (source-specific, no ruler law) |
| B50 | Which factor stops the arc sets the class. | measured | Ordered returns / next placement |
| B51 | The whole classification is one comparison. | theorem | Ordered returns / next placement |
| B52 | The endpoint decides, not the size. | measured | Ordered returns / next placement |
| B53 | Two curves, one source. | conjecture | Ordered returns / next placement |
| B54 | Three ways for the bound to fail, and they are nested. | measured | Finite certificate / S8 capacity |
| B55 | Where the geometry fails is a wall of its own. | theorem | Uniform scaling / S9 proof hygiene |
| B56 | A curve and a point do not meet. | theorem | Ordered returns / next placement |
| B57 | Zero length, and still moving. | theorem | Ordered returns / next placement |
| B58 | A collective cone exceeds its parts. | conjecture | Finite certificate / S8 capacity |
| B59 | Two cones, deliberately not identified. | reading | Ordered returns / next placement |
| B60 | Saturation flags a hidden rank-one structure. | theorem | Finite certificate / S8 capacity |
| B61 | Size and mass cannot scale the same way. | theorem | Outside this target (source-specific, no ruler law) |
| B62 | The station travels twice. | conjecture | Ordered returns / next placement |
| B63 | A rescaling can only be seen as a running. | reading | Uniform scaling / S9 proof hygiene |
| B64 | One operator, five names. | theorem | Ordered returns / next placement |
| B65 | Two diagnostics, not two views. | theorem | Ordered returns / next placement |
| B66 | The wall is branched, and squareness is why. | theorem | Ordered returns / next placement |
| B67 | A record that is a group element. | theorem | Ordered returns / next placement |
| B68 | Paired spectrum is where the integers come from. | theorem | Finite certificate / S8 capacity |
| B69 | A gap predicts a rate, and picks the route. | measured | Outside this target (source-specific, no ruler law) |
| B70 | Two null-space questions, and confusing them costs a programme. | theorem | Finite certificate / S8 capacity |
| B71 | Distance is blind to orientation; holonomy is not. | measured | Ordered returns / next placement |
| B72 | The gap is a stiffness. | theorem | Ordered returns / next placement |
| B73 | An exponent derived, not fitted. | theorem | Uniform scaling / S9 proof hygiene |
| B74 | A degenerate stratum repels. | theorem | Outside this target (source-specific, no ruler law) |
| B75 | The middle of an ordered spectrum cancels. | theorem | Finite certificate / S8 capacity |
| B76 | A degenerate point is a count in hiding. | conjecture | Finite certificate / S8 capacity |
| B77 | The dictionary’s extremal limit is a packing number. | conjecture | Outside this target (source-specific, no ruler law) |
| B78 | One contour, any function, no eigenvectors. | theorem | Ordered returns / next placement |
| B79 | When the vector is unavailable, take the phase. | theorem | Ordered returns / next placement |
| B80 | The running is measured from two sides. | measured | Outside this target (source-specific, no ruler law) |
| B81 | The transport is flat; the bundle keeps the curvature. | theorem | Finite certificate / S8 capacity |
| B82 | The recessive constant crosses the collision. | derived | Outside this target (source-specific, no ruler law) |
| B83 | The frame is part of the instrument. | measured | Ordered returns / next placement |
| B84 | Two sectors say what, one says why. | theorem | Finite certificate / S8 capacity |
| B85 | The real part of a rank-one complex form is never definite. | theorem | Finite certificate / S8 capacity |
| B86 | The pairing that pins the geometry shut degenerates on the divisor. | theorem | Finite certificate / S8 capacity |
| B87 | A symmetry that forbids the linear coupling makes the degeneracy quadratic; where it allows it, or is broken, the crossing is conical. | theorem | Ordered returns / next placement |
| B88 | Shape space is a crystal: uniaxial when protected, biaxial when not. | theorem | Ordered returns / next placement |
| B89 | Reciprocity breaks at first order; conductance can only see it at second. | theorem | Ordered returns / next placement |
| B90 | The clock exponent says whether a system is open. | theorem | Outside this target (source-specific, no ruler law) |
| B91 | The licence lapses before the metric degenerates. | theorem | Finite certificate / S8 capacity |
| B92 | The determinant discards exactly one wrap. | theorem | Ordered returns / next placement |
| B93 | A branch condition is not a positivity condition. | conjecture | Finite certificate / S8 capacity |
| B94 | A ledger that is Lipschitz in the forgiving metric cannot mark a wall. | theorem | Ordered returns / next placement |
| B95 | The threshold profile reads the cycle type. | theorem | Ordered returns / next placement |
| B96 | The gap between the rails is the supply. | reading | Ordered returns / next placement |
| B97 | A threshold ratio is a Smith coordinate. | theorem | Outside this target (source-specific, no ruler law) |
| B98 | The atom and the film share an addition law. | theorem | Ordered returns / next placement |
| B99 | A shell wall separates into two contributions. | theorem | Ordered returns / next placement |
| B100 | The echo crosses a circle, not a radius cutoff. | theorem | Ordered returns / next placement |
| B101 | The thin end is a shunt with a reference plane. | theorem | Ordered returns / next placement |
| B102 | Ratios need an anchor to recover binding. | theorem | Ordered returns / next placement |
| B103 | Three cumulants recover three transmissions. | theorem | Ordered returns / next placement |
| B104 | Silence is certified by finitely many moments. | theorem | Finite certificate / S8 capacity |
| B105 | Discarded products return as an associator. | theorem | Finite certificate / S8 capacity |
| B106 | One more color resolves this blind census. | measured | Ordered returns / next placement |
| B107 | A knot does not fix its field loading. | derived | Ordered returns / next placement |
| B108 | The same local record can lead to opposite futures. | measured | Ordered returns / next placement |
| B109 | The moving subspace has a Fisher speed. | theorem | Outside this target (source-specific, no ruler law) |
| B110 | A silent direction can change the next response. | theorem | Ordered returns / next placement |
| B111 | The bath reads a response at its own rate. | theorem | Outside this target (source-specific, no ruler law) |
| B112 | The kernel decides whether the SLD exists. | theorem | Finite certificate / S8 capacity |
| B113 | The outer gap holds what the inner gap cannot. | theorem | Finite certificate / S8 capacity |
| B114 | The first surviving derivative is still tangent. | theorem | Ordered returns / next placement |
| B115 | Three distances lose the triangle’s orientation. | theorem | Ordered returns / next placement |
| B116 | A permutation count is a projector distance. | theorem | Outside this target (source-specific, no ruler law) |
| B117 | Swaps are the extremal shuffle. | theorem | Ordered returns / next placement |
| B118 | Every spin gives a larger saturated band. | derived | Uniform scaling / S9 proof hygiene |
| B119 | The metric dipole also bends the path. | theorem | Outside this target (source-specific, no ruler law) |
| B120 | The data decide which grain can be named. | measured | Finite certificate / S8 capacity |
| B121 | At the coplanar wall the transport splits into a shape pair and three shears. | theorem | Finite certificate / S8 capacity |
| B122 | A Jordan block grows before it decays exactly when κ = |μ|/b > 2. | theorem | Uniform scaling / S9 proof hygiene |
| B123 | Leave the orthogonal projectors and the overlap can exceed the rank. | theorem | Finite certificate / S8 capacity |
| B124 | A metric wall can sit where no eigenvalues meet. | theorem | Ordered returns / next placement |
| B125 | The trace-log of the imported form-space operator starts with the Einstein term. | conjecture | Outside this target (source-specific, no ruler law) |
| B126 | The selected trace-log answers every source probe; finitely many fix it. | theorem | Ordered returns / next placement |
| B127 | Regularised response caps at 1/η and saturates only on a kernel. | theorem | Finite certificate / S8 capacity |
| B128 | The defect and the branch guard share one budget: δ + g² ≤ 4. | theorem | Outside this target (source-specific, no ruler law) |
| B129 | Which-path knowledge and visibility are two entries of one Gram. | theorem | Ordered returns / next placement |
| B130 | Below the gap, the optical response and the quantum metric share a null space. | theorem | Finite certificate / S8 capacity |
| B131 | Two optical readings bound the metric from both sides. | theorem | Finite certificate / S8 capacity |
| B132 | A probe set either certifies the target or leaves an invisible perturbation. | theorem | Finite certificate / S8 capacity |
| B133 | The off-diagonal block counts the mixed channels. | theorem | Finite certificate / S8 capacity |
| B134 | A gapped Gram limit selects a line; the minimal solution is that line. | theorem | Ordered returns / next placement |
| B135 | Dual transport conserves the pairing, not the Euclidean metric. | theorem | Finite certificate / S8 capacity |
| B136 | The eigenline curvature is certified from the spectrum, and the bands sum to zero. | theorem | Outside this target (source-specific, no ruler law) |
| B137 | Non-normality is connection energy. | theorem | Outside this target (source-specific, no ruler law) |
| B138 | Join edges force thickness three: C₇[K₄] is not biplanar. | theorem | Finite certificate / S8 capacity |
| B139 | A traceless perturbation enters the zeta ledger at second order. | theorem | Outside this target (source-specific, no ruler law) |
| B140 | The projector is Lipschitz while the gap holds; its eigenvectors need not be. | theorem | Ordered returns / next placement |
| B141 | A gapped census obeys an area law and ignores the region size. | measured | Outside this target (source-specific, no ruler law) |
| B142 | The cubic form of the volume metric is its Christoffel data; geodesics close in form. | theorem | Outside this target (source-specific, no ruler law) |
| B143 | Boundary rates split on the smooth divisor and merge at its corner. | theorem | Ordered returns / next placement |
| B144 | Gluing keeps the resolvent bound when the coupling is small. | theorem | Finite certificate / S8 capacity |
| B145 | The pseudospectrum of a coupled block bulges like √(ε|μ|), not ε. | theorem | Outside this target (source-specific, no ruler law) |
| B146 | The permutation coboundary constant of the complete complex is k/3. | theorem | Finite certificate / S8 capacity |
| B147 | A cycle’s entropy deficit scales to 2ζ(3). | theorem | Outside this target (source-specific, no ruler law) |
| B148 | Under a tensor product the misses multiply. | theorem | Outside this target (source-specific, no ruler law) |
| B149 | Apéry’s polynomial sits inside the Catalan transport. | measured | Outside this target (source-specific, no ruler law) |
| B150 | The constant is recovered, not chosen. | theorem | Outside this target (source-specific, no ruler law) |
| B151 | The offset is the log-odds of empty against full. | theorem | Finite certificate / S8 capacity |
| B152 | A particle–hole symmetry pins the offset at zero. | theorem | Ordered returns / next placement |
| B153 | The offset is a rapidity: τ = 2 artanh a. | theorem | Outside this target (source-specific, no ruler law) |
| B154 | One temperature exactly when the entanglement Hamiltonian is the physical one plus a constant. | theorem | Outside this target (source-specific, no ruler law) |
| B155 | On the shape sphere the Gram spectrum is cos²ϑ and 1. | theorem | Outside this target (source-specific, no ruler law) |
| B156 | No global most-rigid direction on the shape sphere: the poles sum to χ(S²). | theorem | Ordered returns / next placement |
| B157 | Knot complements carry an integer record; a mirror-symmetric knot records zero. | theorem | Outside this target (source-specific, no ruler law) |
| B158 | A large weak value is paid for in success probability. | theorem | Outside this target (source-specific, no ruler law) |
| B159 | A path ledger is a potential exactly when every loop is silent. | theorem | Finite certificate / S8 capacity |
| B160 | Common time is a covariant generator equivalence; projector geometry cannot set the seconds. | theorem | Outside this target (source-specific, no ruler law) |
| B161 | A hidden preservation shows as a finite return. | theorem | Ordered returns / next placement |
| B162 | Entropy produced = correlation built + heat exported. | theorem | Outside this target (source-specific, no ruler law) |
| B163 | A torus knot’s Dirac-time arcs are its eta window. | theorem | Outside this target (source-specific, no ruler law) |
| B164 | A static magnetic zero mode cannot source its own field. | theorem | Outside this target (source-specific, no ruler law) |
| B165 | Tilting the field into the shear trades amplification for stored stress. | measured | Outside this target (source-specific, no ruler law) |
| B166 | One ratio, λ/d = 13.96, predicts the vortex growth rates. | measured | Outside this target (source-specific, no ruler law) |
| B167 | The dynamo wave is born at an exceptional point. | measured | Outside this target (source-specific, no ruler law) |
| B168 | A constant fit to an evolving target overshoots its campaign mean. | measured | Ordered returns / next placement |
| B169 | No counting precision separates the evolving-state parameters. | measured | Ordered returns / next placement |
| B170 | Russell’s universe is the inverse-cube world. | reading | Outside this target (source-specific, no ruler law) |
| B171 | The transport is normal in its own metric; its non-normality belongs to the frame. | theorem | Outside this target (source-specific, no ruler law) |
| B172 | The cover keeps a sign the Gram observer cannot see. | theorem | Ordered returns / next placement |
| B173 | Majorana stars fix the Jordan form of the Weyl operator; Kerr is type D. | theorem | Outside this target (source-specific, no ruler law) |
| B174 | A mirror-fixed object keeps only its even readings. | measured | Finite certificate / S8 capacity |
| B175 | A boundary that returns nothing is a matched load; the horizon is one. | theorem | Outside this target (source-specific, no ruler law) |
| B176 | The outside half of a Hawking pair is thermal and blind to the pair; its offset is ω/TH. | theorem | Outside this target (source-specific, no ruler law) |
| B177 | The ISCO is a spectral wall: a Jordan block where gravity reaches the inverse cube. | theorem | Outside this target (source-specific, no ruler law) |
| B178 | Climb or swap: how loops permute a family of exceptional points labels the family. | measured | Ordered returns / next placement |
| B179 | A horizon’s static base and the coplanar wall share one fold normal form; only κ differs. | reading | Outside this target (source-specific, no ruler law) |
| B180 | Fisher information is eight times the shape kinetic energy. | theorem | Outside this target (source-specific, no ruler law) |
| B181 | Gravity holds a flat configuration flat: ω² = 2 ∂V/∂w₃. | measured | Outside this target (source-specific, no ruler law) |
| B182 | Delay is not trapping: a slow return and no return differ only in the limit. | theorem | Ordered returns / next placement |
| B183 | Non-normality has an opposite: the energy of the anti-parallel field. | theorem | Outside this target (source-specific, no ruler law) |
| B184 | The two books are the halves of one product: a fixed budget and a signed trace form. | theorem | Finite certificate / S8 capacity |
| B185 | Both books are Born sums over the transport. | theorem | Outside this target (source-specific, no ruler law) |
| B186 | The sector flip is a quarter turn, and it swaps the two halves. | theorem | Outside this target (source-specific, no ruler law) |
| B187 | Odd loops frustrate the opposite; the double cover holds both books as one. | theorem | Finite certificate / S8 capacity |
| B188 | Balancing both books on an odd loop needs a third dimension; then the pentagon reaches √5. | theorem | Outside this target (source-specific, no ruler law) |
| B189 | One scalar edge is one reflecting step. | theorem | Outside this target (source-specific, no ruler law) |
| B190 | Every edge obeys a complementarity relation, P² + V² + L² = 1. | theorem | Ordered returns / next placement |
| B191 | A constant is invisible to the connection energy; the opposite records it. | theorem | Ordered returns / next placement |
| B192 | The opposite has a gap exactly when every component holds an odd cycle. | theorem | Finite certificate / S8 capacity |
| B193 | On an odd ring the two books take turns, and together they cut the worst frustration to a quarter. | theorem | Finite certificate / S8 capacity |
| B194 | One loop never frustrates a complex subspace field; two incompatible loops do. | theorem | Finite certificate / S8 capacity |
| B195 | The two ends of one zeta pencil are the two books. | theorem | Outside this target (source-specific, no ruler law) |
| B196 | A zeta zero leaves the circle exactly when its prime-trace recurrence has a minimal solution. | theorem | Outside this target (source-specific, no ruler law) |
| B197 | The triangle’s first prime keeps the cubic record that both books erase. | theorem | Ordered returns / next placement |
| B198 | At a good prime the Frobenius edge keeps ap² and erases its sign; the twist count keeps it. | theorem | Outside this target (source-specific, no ruler law) |
| B199 | One wall where the trace form vanishes: the spinning key, critical damping, the ISCO. | theorem | Outside this target (source-specific, no ruler law) |
| B200 | Koide’s relation is the balance of the centered books on one plane. | derived | Outside this target (source-specific, no ruler law) |
| B201 | Along the relaxation flow both books fall, and the total drained is the departure from normality. | theorem | Finite certificate / S8 capacity |
| B202 | Both books are blind to which way an edge runs; the resolvent is not. | theorem | Ordered returns / next placement |
| B203 | The book ratios fix the route; the signs fix the endpoint. | theorem | Ordered returns / next placement |
| B204 | The boundary sets the sign of the offset: it flips when the two residuals trade places. | theorem | Ordered returns / next placement |
| B205 | Rice–Mele and Kitaev are opposite chains for the self-dual mode. | measured | Outside this target (source-specific, no ruler law) |
| B206 | Three overlaps of two subspaces, and the books see only the first. | theorem | Ordered returns / next placement |
| B207 | The doubled Schwarzschild slice reads as the two books of one scalar edge. | reading | Outside this target (source-specific, no ruler law) |
| B208 | A record moves no faster than twice the square root of the weight. | theorem | Ordered returns / next placement |
| B209 | The bound is tight exactly when the velocity lies along the projected gradient. | theorem | Ordered returns / next placement |
| B210 | Without self-adjointness the bound fails, and S stops being a norm. | theorem | Finite certificate / S8 capacity |
| B211 | Off the orthogonal locus the census has no quarter bound, and an eigenvalue is not a level. | theorem | Finite certificate / S8 capacity |
| B212 | One system’s budget is many systems’ law: copies compose, and the record is priced. | theorem | Composition / finite-record budget; audit the hypotheses |

---

## 2. The Singer-gaps package: what is proved on the lower side, and what is not

**Setting.** q is a prime power, v = q^2+q+1, k = q+1. A Singer set D in the integers mod v has k elements and represents every nonzero difference exactly once. Take a proper divisor d of v (so v must be composite), n = v/d, project D to the integers mod d, and let P be the occupied residues (s = |P| points). G_d(uP) is the largest cyclic forward gap of the dilate uP (u a unit mod d). M_d is its maximum over units, M(q) the maximum over proper divisors. d* = v / (smallest prime factor of v).

**Why it matters for Erdős 30 (the lower side).** The geometry appendix proves the transfer: a projected gap g lifts to a gap of at least g in some Singer dilate mod v; cutting there gives an integer Sidon set of q+1 marks inside N = v - g + 1 integers. Hence

  h(N) - sqrt(N) >= (q - 1 + g) / (q + 1 + sqrt(v - g + 1)).

Along q = 4^m (where d* = v/3), a uniform bound M(q) >= c (d*/k) log k with an absolute c > 0 would give an unbounded excess of order log q over sqrt(N). That is what "logarithmic lower excess" means: h(N) - sqrt(N) would be at least a constant times log N infinitely often, so the excess is not bounded. This is compatible with the conjecture h(N) = sqrt(N) + O_eps(N^eps) and would not settle it; it would be a substantive lower-construction result only.

**Proved (all stated with their hypotheses):**
- Exact projection identities for the multiplicity function f (not for the support indicator): sum of f = k; f's autocorrelation is q+n at 0 and n at every nonzero shift; |Fourier f|^2 = q at nonzero frequencies. Support bounds k - (n-1)/2 <= s <= k and s >= k^2/(q+n).
- Sharp one-step packing (uses only "each gap value occurs at most n times"): G_d(u) >= ceil((d + L_n(s)) / s), with s = na + b, L_n(s) = n a(a-1)/2 + ab. For n = 3 this gives G_d(u) >= ceil(q/2) for every unit, i.e. about (3/2)(d/k). Safe general form: G_d(u) >= (3/2)(d/k) - 3/4 + 1/(4n).
- **The 3/2 bound is not a ceiling; strict improvement theorem.** For any sequence of cyclic sets with all nonzero difference counts at most n_j, mean gap mu_j = d_j/s_j -> infinity and n_j d_j / s_j^2 -> 1, one cannot have G(P_j)/mu_j -> 3/2. There is an absolute eps > 0 with liminf G(P_j)/mu_j >= 3/2 + eps. Proof: sums of 1 to 5 consecutive gaps are also differences and share the same capacity; saturation at 3/2 would force the r-step sum laws to be uniform on [r-1/2, r+1/2], and then six unit phases Z_j = exp(3 pi i (S_j - j)) would satisfy 0 <= E|sum Z_j|^2 = 6 - 20/pi < 0, a contradiction. Applies to fixed-index Singer families (fixed n), e.g. n = 3: G_d(u) >= (3/2 + eps') d/q for all sufficiently large q = 1 mod 3.
- **The +eps made explicit (Appendix B):** eventually G(P_j) > (3/2 + 10^-60) d_j/s_j. Checked with exact rational arithmetic (total-variation bounds delta_1 <= 2e-30 ... delta_5 <= 19/250, error < 4/11 against 6 - 20/pi). No effective threshold for "eventually" is given. Described as a correction to an alleged barrier, not a numerically useful estimate; novelty not established.
- **Limit of this method (also proved):** the stationary process X_i = 1 + U_{i+1} - U_i (U_i independent uniform) satisfies every limiting block-sum capacity constraint yet has maximum normalized gap at most 2. So the aggregate block-sum relaxation alone can never force an unbounded (hence never a logarithmic) gap. Extra finite incidence or algebraic information is needed.
- Exact empty-window / blocking-set correspondence: lines of PG(2,q) missing S_u(r) number n times the empty r-windows of uP; G_d(uP) >= r+1 iff S_u(r) is not a blocking set. Line-freeness for 2r - 1 < d. Classical blocking-set bounds (Bruen q + sqrt(q) + 1; Blokhuis 3(p+1)/2 for prime p, 1994) give G_d(uP) >= ceil(beta(q)/n) — constant-factor only.
- Exact cubic characteristic polynomial of the dual line arrangement: chi(t) = (t-1)[t^2 - (N-1)t + b(S) - N + 1], with b(S) = sum over lines with >= 2 points of (m - 1). The whole remaining question reduces to one inequality: find u with b(S_u(r)) > nr(q+1) - v at r about c (d/k) log k.
- Monotonicity: d1 | d2 implies M_d1 <= M_d2, so the maximizer is among the maximal proper divisors.
- Corrected unit-covering dual on gcd strata; exact counting formula #{u : up = t} = phi(d)/phi(d/g) when gcd(t,d) = gcd(p,d) = g, else 0 (31,394 cells pass; the archive's divisibility-only version fails in 6,890).
- Conditional variance-margin lemma (from the archive, checked): for a nonnegative integer W, Var(W) < (1 - delta) E W implies E W > delta and Pr(W > 0) > delta.

**Finite census (exact, not a theorem for all q):** all 114 prime powers q <= 500 constructed; all 98 composite-v cases, all 488 proper-divisor projections; independent unreduced replay of 1,799,332 unit projections (648,165,408 points sorted). In all 98 cases the average condition T_{d*}(ceil((d*/k) ln k)) >= phi(d*) holds (logarithm ceilings certified with rational bounds), and d* is the unique maximizing divisor. Ratios M/L (L = (d*/k) ln k): min 1.2196 at q = 47, median 2.16, max 3.10 at q = 277. Newly completed cases q = 289, 343, 361 (M = 1,152, 1,466, 1,601).

**Refuted or narrowed (with witnesses):** support formula s = k - (n-1)/2 in general (q = 32, d* = 151 has s = 31 with a triple fiber); "flat spectrum for the support" (q = 7, d = 19 support windows distinguish dilates: 18 vs 20); the 3/2 ceiling for all pair information; stabilizer always of size 3m (q = 4: size 3) or generated by p (q = 9: size 6 vs order 3); Ramanujan-sum bound |c_d(t)| <= tau(d) (c_91(13) = -12); "every unit image has gap >= M(q)" (q = 277: Gamma(2D) = 1507 < 1612); the argmax-of-a-lower-bound argument for d*; blocking-set citation scopes.

**Still unproved:** the uniform logarithmic bound M(q) >= c (d*/k) log k for an absolute c > 0; its per-image version; a uniform theorem that d* is the maximizing divisor; and of course Erdős 30 itself.

**Upper-side numbers recorded alongside (archive review and analytic certificates):** three stored certificates pass exact checks: 16-kernel gamma < 0.943268413 (129 inequalities); 512-kernel (attributed Varlamov input) gamma < 0.9428094912 (12,289 inequalities); WT witness 2 sqrt(alpha beta) < 1.886063646 with threshold k0 <= 483 (the printed 1.8860636 rounds down and is not a valid upper bound). Effective bound repaired and proved: h(N) <= sqrt(N) + 0.9428094912 N^(1/4) + 0.4483 for N >= 35^4 = 1,500,625 (three exact Bernstein rounds, scale condition made non-circular). Live board v23 lists the published record sqrt(N) + 0.945 N^(1/4) + 0.447 (Carter, O'Bryant and Tao 2026) and an unrefereed 0.942809 / 0.942809048611 coefficient on Tao's constants page, about 7e-9 above the claimed 2 sqrt(2)/3 barrier of the Hou–Zhao smoothing framework. None of these moves the N^(1/4) exponent.

---

## 3. Replay queue (00_START_HERE.md, 1 Dec) and status

The queue states Jeromie decides what is dispatched; the cards are not assignments already sent.

| Item | What | Status |
|---|---|---|
| 01 Replay the Cycle 13 transfer | One central fiber: 12 marks, diameter 84, x0 = 0, (x4, x5, x6) = (27, 30, 50), x11 = 84. 106,392,000 coordinate choices; 69 initial records, 24 after baseline closure, 0 after the two-row contradiction (rows 2a + 2c <= b and 3b <= a + c at distances 5 and 1, multipliers (1,1)) and zero-supplier closure. Binary SHA-256 80087ddc...42d36. | **Exact executable replay passed 1 December.** Second team-worker review and Lean proof not recorded. The old Python checker did not assert zero final counts and accepted altered display metadata; fixed in the independent replay. First Lean target: from nonnegative a, b, c with 2a + 2c <= b and 3b <= a + c prove a = b = c = 0 (this would not verify the enumeration or that such rows appear at all sizes). Scope: not the whole diameter, not a new ruler record, not the asymptotic bound. |
| 02 S8/S9: a new bound needs a new constraint | Count the union of actual mark-pair addresses before charging distance capacity. Keep the saturated S8 example and the S9 shuffle-versus-fixed control. Do not rerun or tune the frozen 7/5 smoothing boxes. | **Open, with recorded obstructions.** Continue only if a proposed repair proves an extra constraint and improves an actual diameter bound; otherwise record the obstruction or label the finding diagnostic. |
| 03 GAP-08: keep the nine skipped draws frozen | The nine draws skipped by the size rule (3.7 to 7.2 million candidates each). Addressed-row proposal (Dot, 30 Nov) may choose which exact check runs next but may not reject from sampled counts. Diameter-151 optimum stays as positive control. | **Not run.** "No held-out draw was run." A small addressed-repeat replay control (the 9-mark same-tag pair: pooled tags agree, only 18 of 36 exact (left, right, distance) triples match) is to be run first. Report as finite calibration. |

Return format required for any new result: one claim per file; exact statement and scope; producer and named second checker; input hashes; replay command and outcome; next step or stop condition; status one of proposed / exact replay passed / Lean checked / refuted. New returns get new filenames; no bot repo access or dispatch without Jeromie's direction.

The Atlas audit adds three "next tickets": (A) meeting place versus travel time — a new exact counterexample to one older grouping: A = (0,2,6,8) (not Sidon) and B = (0,1,5,8) (Sidon) at half weight each pass every pooled gap-conditioned multiplicity, but conditioning on the doubled midpoint 8 isolates A and its distance-2 row fails; next is to find a rational old-feasible/new-infeasible witness on a still-feasible baseline; (B) shared-middle S8: three ordered blocks U < V < W, test separately from four-endpoint collisions; seek the extra constraint that prevents saturation or record a no-go; (C) S9 proof transfer: state both sides of one energy inequality with one Sidon budget per nonzero lag; equally spaced fake rulers are a required adversarial control.

---

## 4. Every no-go or kill result recorded

**Proved no-go statements (mathematics):**
1. Aggregate block-sum capacity relaxation cannot force unbounded normalized Singer gaps (stationary process with gaps in [0,2]). (Singer review.)
2. The single-gap packing constant 3/2 is not a ceiling for full pair-difference information (strict improvement theorem) — kills the archive's "3/2 ceiling" claim.
3. Quarter-power Fejér barrier (from Jeromie's Sidon Reciprocal Atlas, quoted in Scouting v1): fractional difference profiles from two Fejér kernels satisfy every Fourier sign, every cap and total mass yet reach about sqrt(N) + (1/2) N^(1/4). No positivity-only proof can beat the N^(1/4) exponent.
4. S9 frozen 7/5 box pair: for the seven-site and five-site centered box kernels, every Sidon ruler with at least 3 narrow labels has strictly higher energy than all-wide: E_adapt - E_all-wide >= (70m - 206)/1225 >= 4/1225 for m >= 3. General two-kernel inequality given. Kills that kernel pair as an energy route (not a general no-go for adaptation).
5. S9 control: the crowding assignment on A = (0,1,3,12) beats the shuffle mean (9/4 vs 19/8) but loses to the mean kernel (139/64) and all-wide (7/4). A shuffle win can be a loss to a fixed shape.
6. S8 saturation: at radius floor(D/k) the incident budget is exactly tight on 606/858 (7 marks), 294/326 (8), 56/60 (9) rulers; the cross-block budget reaches ratio 1.0 at 7, 8, 9 marks (witness U = {0,1}, V = {25,27} in (0,1,4,9,15,25,27)); the union-of-intervals ledger is still exactly saturated on (0,1,7,12,16,26,29) (8 distances fill a union of size 8). Kill line fired: "S8 at this radius fails in this setup". Union rule at double radius: no exact saturation (max ratios 10/11, 15/16, 6/7) — needs a scale-dependent proof, not more examples.
7. Width obstructions (28 Nov, in the handoff doc): real short-distance ruler rows can force arbitrarily many distinct distances in an elimination even after singleton closure; at diameter k^2 - Theta(k^{3/2}) the shared-window model can need arbitrarily many rows.
8. One-site counterexample: four invalid rulers jointly pass every single-mark budget.
9. Finite-depth smoothing optimum S*(n) = 24n - n/3 + 1/(3n) at L = 12 refuted by an exact rational primal/dual witness (true optimum exceeds 47.5 by about 1.99e-23); stored n = 512 boundary not exactly optimal (unused entries can be zeroed, energy drops by about 1.98e-25). Neither proves or refutes the 2 sqrt(2)/3 floor.
10. CAT(0) claim for the l^1 Hamming example false (midpoint inequality 1 <= 0 fails); the 5/2 ratio itself stands.
11. Ball Mapper hierarchy: any new repeat involves at most four new marks, so legality is decided by subsets of size <= 4 (complete finite description, no asymptotic saving). Four-mark collision (-14, 29, 56, 99) on seed (0,1,7,9,12,25) is missed by triple-only rules.
12. Measurement theorem (Dot): k - 2 measured signed rank gaps are necessary and sufficient to witness some repeat of length <= D/2 for every non-Sidon k-mark ruler in the path-sum class. A count of measurements, not a bound.
13. Two-row Cycle 13 contradiction (finite, one fiber) — a kill of that fiber, not of a diameter.

**Kill lines that fired on experiments (setup-specific; recorded "fails in this setup", not dead):**
- BREATHING_BALLS_01 (no variant beat baseline by 1.5x at both 8 and 9 marks).
- RIDE_RULER_01: K1 pruning, K2 short-versus-long, K3 Golomb-versus-near-miss failed in all 37 readings.
- PEEL_GAP_WALL_01: optimal rulers at 9, 10, 12 to 16 marks have 1 to 3 consecutive-gap steps beyond 3 + 2 sqrt(2) (largest ratio 19.5 at 16 marks).
- R1 projector eye on gap step matrices: AUC 0.565 vs 0.547 shuffled band.
- S7 pilot at 14 marks: position sums lose to composed gaps.
- Phase-only misplaced-mark reader: about 23% top-1 vs 39% mark incidence, 34% deletion loss (missed its +5 point gate).
- Midpoint-only rows: emptied 1 of 6 live fibers (vs 6 of 6 for two extra gap rows).
- Anchored rank-gap scoring (D = 105, 13 marks): fixed six-gap list caught 19,254/19,264, anchor-only rule 18,356; fixed seventh query recovered 16 of 23 misses vs 8.
- Bose intermediate frequency band: 77 of 287 broken one-residue replacements keep the whole band, so it measures coarse occupancy, not Sidon-ness.
- Q / non-normality statistic: parked. Echo / extension capacity: set aside after four setups (kept in the equation file).

**Kill line NOT met:** GAP-08 (all 8 eligible 15-mark fibers emptied in 4 to 6 pairs; none needed more than six).

---

## 5. Jeromie's named instruments: tested or not, with numbers

| Instrument (his idea) | Tested? | Outcome |
|---|---|---|
| **"Where the marks sit"** — gap-conditioned (location-aware) capacity rows; main live lane | Yes, finite | 13 marks: 2 pairs empty all 20 fibers. 14 marks (GAP-07, diameter 126): all 8 fibers empty in 3 or 4 pairs; optimum (diameter 127) survives; shuffled labels remove 0.02 to 0.4%; reproduced byte for byte by Dot (144 cells). 15 marks (GAP-08, diameter 150): all 8 eligible fibers empty in 4 to 6 pairs; diameter-151 control (7,904,486 candidates) keeps the known optimum; shuffled labels remove at most 43 extra candidates per fiber (max 0.002855%) vs over 99% for real pairs. Nine larger draws untested. Calibration, not a bound. |
| **Moving cut / overlapping triangles** | Yes | Gave the 9-mark test (consistency of overlapping triangle lengths before averaging), implemented by Codex. Cycle 13 transfer (12 marks, diameter 84) closes one fiber. Addressed-row (tip-tail, moving cut) ranking proposal for GAP-08: proposed, not run. |
| **Ordered light reader** | Yes | Theorem: distinct (rank gap, distance) tags fix a ruler up to translation and reflection (via Bekir–Golomb, with a parity lift at 6 marks). Checked on all 858 seven-mark rulers up to length 30 and 66,457 six-mark rulers (31 ordinary-distance matches all separate after tagging). Nine-mark same-tag pair A = (0,1,3,7,8,10,18,19,21), B = (0,2,3,7,9,10,18,20,21): non-congruent, first repeat at clock 8 vs 9. Fixed-end two-interior placement: 291,126 trials agree with an independent oracle; 667 of 8,822 cases completable; nearest-first would strand 260 of 667. Reconstruction fact, not a bound. |
| **Two-end clock** (ordered light plus moving cut) | Yes | On 6 live 15-mark fibers (62,919 candidates after 4 pairs): clock alone catches 689, fixed reader alone 780 — complementary, neither better; no new final exclusion. Midpoint rows alone empty 1 of 6. |
| **Face Lab** (adaptive) | Yes | Five-mark mesh 58 vertices / 90 edges / 34 faces reproduced. Six-mark panel of 60,010 rulers: fixed shells need all 76 aligned faces to be exact everywhere. Adaptive reading (consecutive labelled distances plus gap collapses) is exact on all 72,188 five- and six-mark rulers with at most 34 probe directions (median 22); optimal 13-mark ruler uses 98, 14-mark uses 116. Exact local reading, no pruning, no bound. |
| **Ride ruler** (RIDE_RULER_01, One Tree One Ball ride frame with arms) | Yes | 37 readings; Smith and Snell charts calibrated on 25,694 faces (worst miss 8e-16). All three kill lines failed: every variant has 2 to 8 of the 9 optimal rulers (8 to 16 marks) with an open loop; best short-vs-long AUC 0.637 (start mark mod 3, icosahedral, fixed frame), below the 0.15 margin; Golomb-vs-near-miss best departure AUC 0.404. Untested: arms taken from each ruler's own adaptive faces. |
| **Breathing balls** (breathing, pump/suck room, clock lag, Bruggeman third, outer layer) | Yes, one setup | 512 trials each, share reaching optimum length: baseline 14/512 at 8 marks, 1/512 at 9. Flow 1, breathing 3, breathing plus vibrating 8, cross below a third 3, cross above two-thirds 11, outer kicks 3, inner kicks 29 (2.1x baseline) at 8 marks; all 0 to 1 at 9. Kill line fired; each requested rule lost to its opposite (3 vs 11; 3 vs 29). Likely mapping error: outer layer put at ruler ends instead of each ball's shell. Untested: outer-shell peel-sum jump, breathing room (L itself breathing), clock-lag sweep, 9 to 11 marks (Open Math suggestion S5b). |
| **Ball Mapper / placement loop** (One Tree, Every Shape v2.1) | Yes, partly | Second reading (FFT of walls) and third reading (carry surviving right pairs): on 16,366 oriented six-mark seeds (diameters 25 to 31) the third reading picks an x supporting a right pair on 3,840 seeds vs 2,548; continuations 4,681 vs 3,083; agreed with direct enumeration on 572,444 triples. Fourth reading: pair count picks the wrong left mark (x = -23, zero triples) where triple count picks x = -15. Lead has not replayed third_read.js. Untested: native v2.1 instrument copy with click-through. |
| **Prime ladder** (from the reciprocal polynomial in his Sidon Reciprocal Atlas) | Yes, finite | Positivity plus mod-p reciprocal-factor parity rejects every distance list one below the optimum at 7 (1,771 lists, 41 pass positivity), 8 (201,376 / 565) and 9 marks (26,978,328 / 4,588); deepest prime needed 7, 7, 23. Optimal rulers at 6 to 9 marks pass all primes 2 to 13. Prior art (phase retrieval, Buratti) not yet cleared; not called new. Untested: 10 marks, partial-ruler version, norm-density argument. |
| **Reflection ruler / peel wall** (Gamma^2 = 1/2, z = 3 + 2 sqrt(2)) | Yes as pruning | Failed as a gap-step pruning rule (see section 4). Checked: the wall is the T = 6 rung of his trace ladder (z + 1/z = 6). Seen but untested: optimal rulers have fewer outside steps (0 to 25%) than random Sidon sets (about 27%), unfair comparison. |
| **Two books** (from Non-Normality Is Connection Energy) | Checked as identity | His two books for a set are its additive energy; sum book = difference book on 500 of 500 sets; Sidon means the minimum 2k^2 - k. No test as a filter. |
| **Rails** (The Angle Between the Rails) | Reading only | A ruler and its mirror are the two rails; their product is the difference book the prime ladder factors; Sidon rulers with 4 or more marks never equal their mirror. Untested: odd-degree anti-palindromic root-at-1 filter. |
| **Count Me as One / k/3 coboundary** | Partly | The 9-mark same-tag pair is homometric but sum multisets and sum-matrix spectra differ (checked). R1 projector eye failed (AUC 0.565). |
| **Two Trees in One Ball** | Reading | Never-closing tree = Sidon = no 4-cycle in the sum graph (classical). |
| **Price of a Direction** (spread or concentrate) | Feeds S8 | S8 crowding pilots: signal mostly boundary position; small residual survives at 7 to 9 marks (diagnostic only); then S8 saturated (section 4). |
| **Ground / light (twin-path phases)** | Pilot | Phase localizer lost (23% vs 39%); clock locks in 5/11 optimal vs 7/72 longer rulers (lead only); closure angle separates the 9-mark pair (-2.21028701 vs -2.20536245). On valid Sidon sets repeat load is zero, so it cannot select modes for a bound. |
| **Echo / extension capacity** | Yes | Set aside after four setups. |
| **Q / non-normality** | Yes | Parked. |
| **"The Weight Between"** | No | Named as the next paper to read on board v23; no test recorded. The board's own lead for the upper side is "weights that depend on each element's state" (spitball file D), also untested. |
| **Triangle-closure certificates** (from Peel Keeps / atlas B159: a ruler is a coboundary on the complete graph) | No | Proposed; kill line written (must beat prime certificates at 9 marks). |
| **Fold modulus scan, clip-level window, 2-and-3 window events, ruler-as-pistons torque ripple (R2), kept signed defect (R3), Lorentzian null cone on gap space** | No | Listed as untested ideas in Scouting v1/v2 and Reading 01. |

---

## 6. Open questions named as sharpest

1. **What stops everything (board v23):** every strong certificate recognizes near-misses at specific sizes or coordinates; none forces a better diameter bound for all large k. A rule is needed that works without refitting per cell.
2. **Singer lower side:** prove b(S_u(r)) > nr(q+1) - v for some unit at r about c (d/k) log k — equivalently a uniform logarithmic projected gap. The block-sum relaxation provably cannot do it; extra finite incidence or algebraic information is required (the variance-margin lemma is one conditional route). Also open: uniform theorem that d* maximizes.
3. **Upper side constant:** any gain below 2 sqrt(2)/3 needs an input outside fixed-kernel smoothing (lead: state-dependent weights); an exponent gain (D >= k^2 - O(k^{3/2 - eta})) needs more. The universal smoothing floor itself is unproved.
4. **S8:** which extra constraint prevents saturation of the union ledger as size grows (shared-middle blocks U < V < W), or a written no-go; double-radius needs a scale-dependent proof.
5. **S9:** one energy inequality, both sides, one Sidon budget per lag, that couples kernel labels to separations and actually improves a diameter bound; fake equally-spaced rulers as the required control.
6. **GAP-08:** do the nine skipped draws still empty within six pairs (stop rule: 5 of 9 needing more than six kills transfer)? Does an addressed-row ranking gain two extra held-out clears at equal charged work?
7. **Cycle 13:** second independent review and Lean proof of the small lemma; separately, bind the coverage certificate to the enumeration.
8. **Finite ladder:** h(588) (forced anchors 0, 1, 585, 587; needs exclusion of length-585 optima with a unit end gap). h(587) = 28 confirmed (the Lean theorem is conditional on tabulated h(585) = 27, h(586) = 28).
9. **Meeting place versus travel time (Atlas ticket A):** a rational old-feasible/new-infeasible distribution, or an exact nonnegative combination implying the midpoint row, on a still-feasible baseline.
10. **Prime ladder:** prior-art check and whether the deepest needed prime grows (7, 7, 23 so far).

---

## Notes for the main session

- No text in the files read tried to direct an agent outside the task. The cadence note (29 Nov, from Jeromie) says only Claude's lead loop runs hourly, others work continuously, and lead notes are suggestions, not instructions; Jeromie decides what runs.
- Formal status: no fresh Lean kernel replay was possible in the auditing environment (lean not installed); archived logs retained as prior records. Erdős finite values h(0..18) reproduced by exhaustive enumeration (3,694 Sidon subsets of [1,18]).
