# The Operator-First Atlas read against Erdős Problem 30 — card-by-card notes

**Jeromie Beasley** · notes v1 · 1 December 2026 · Atlas v6 (B1–B212), every card read in full

How to read these notes. Each card gets one entry: what in Erdős 30 it can help with, and how. Tags:
- **T** — the true side: an upper bound with exponent below 1/4 (the $1000).
- **F** — the false side: the excess h(N) − √N unbounded (kills the strong form √N + O(1)), via Singer-set gaps.
- **I** — an instrument or eye to build.
- **M** — method, controls or hygiene for the work itself.
- **·** — no direct transfer found on this read (kept, with the reason, so it can be revisited).

Translation used throughout: a ruler is a set of marks; a window ("bubble") is a restriction; the two books are E⁻ (connection energy, from HH* − H*H) and E⁺ (its opposite, from H² − H*²) on a fixed budget; the offset is a log-odds across a cut; the Singer set's multiplier orbit is a group of phase turns; Frobenius (doubling for q = 2^m) is a symmetry of that orbit.

Today's state these notes are aimed at (from the builder/breaker rounds): pair counts and every even average over both walls are blind (they depend only on the difference multiset); push equals pull exactly on average; the signed flow is third order and flips in the mirror; the Erdős–Turán N^{1/4} error is exactly Cauchy–Schwarz slack; the Singer lower side reduces, at third order, to one sum S(h) measured at square-root size; the doubling fixed point explains why powers of two make the best rulers.

---

## Stratum: positivity, Gram matrices and bounds (B1–B5, B21–B23, B28, B32, B54, B60, B85, B91, B123, B129, B210–B211)

- **B1** (curvature cannot exceed what the metric affords; Cauchy–Schwarz on a 2×2 Gram). **T, M.** The Erdős–Turán bound *is* a Cauchy–Schwarz on window counts. B1 says the bound inherits its hypothesis (definiteness). Note: any improvement must either find a quantity the Gram misses or work where the pairing is not definite.
- **B2** (normality is exactly commutation of symmetric and skew parts). **I.** Split the ruler's window operator into symmetric and skew parts: the skew part is the directed (left-vs-right) flow, exactly the signed flow found today. Its commutator with the symmetric part is the non-normality that a symmetric average cannot see.
- **B3** (rigidity diverges as the fourth power near the wall). **·** Gram-eigenvalue scaling; possible use only if a ruler Gram (distance-pattern overlaps) is built and taken toward degeneracy.
- **B4** (one metric or five coincidences; audit where the square arrives). **M.** Same audit applies to every "square" in the window argument: in Erdős–Turán the square enters at the Cauchy–Schwarz step. Audit that step first.
- **B5** (without a boundary there is no list to count). **T, F.** A window is a boundary; with no cut every count is trivial. This is why everything lives in the wall terms (EDGE, LAG, INTERIOR ledger).
- **B21** (P² + V² + E² = 1; the census as third face). **I.** For a window: predictability (which side holds more marks), visibility (overlap), entanglement (shared across the wall). A three-way split of the wall budget; compare with B190.
- **B22** (leakage out of a channel is the capacity: Σ|⟨m|E|n⟩|² = ‖QEΠ‖²). **T.** This is the exact form of "weight between" ‖PH(1−P)‖². For a window P and a ruler operator H, the leakage is the cross-wall pair weight — measured today as blind when averaged evenly; B22 says it is the whole capacity, so the Sidon information must be in *which* pairs leak (B206, B197).
- **B23** (the bound breaks at any non-Hermiticity). **T.** Strong lead: Erdős–Turán is a bound of the B1 type. If the ruler's window operator is made non-Hermitian (directed: forward lags only), the two-band saturation fails and the bound changes. Test the directed (one-way) window operator in place of the symmetric one.
- **B28** (works for mixed states: Bures–Fisher Gram). **·** Allows noisy/weighted window states; no direct need yet.
- **B32** (two-band case saturates the bound). **T.** If the window question reduces to two bands (inside / outside), it sits *on* the bound with no slack — matches "Erdős–Turán is tight at the Cauchy–Schwarz step only when window counts are constant". Slack needs more than two bands: split the outside into near-wall and far.
- **B54** (three nested ways for a bound to fail). **M.** Classify any new certificate's failure: licence lapse, metric degeneracy, or coalescence. Use when a new bound breaks.
- **B60** (saturation flags hidden rank-one structure). **T, I.** Erdős–Turán is saturated only by "uniform window counts". Its equality case is a rank-one structure; finding which rank-one structure near-extremal rulers approach is a concrete question (perfect difference sets are the rank-one case).
- **B85** (real part of a rank-one complex form is never definite). **T.** The real part of a complex window form (cos and sin of a phase) has determinant minus a square: one real + one imaginary probe gives an indefinite form. Use: pair a cosine probe with a sine probe to escape the positivity barrier.
- **B91** (the licence lapses before the metric degenerates). **T.** There is a band of parameters where the metric exists but does not license its curvature. Analogue to look for: windows where the variance bound holds but the cross-wall term is no longer controlled.
- **B123** (leave orthogonal projectors and the overlap can exceed the rank). **T — important.** The positivity cap is a property of self-adjointness, not of idempotence. The Fejér barrier (positivity alone cannot beat N^{1/4}) is a self-adjoint statement; an oblique (non-orthogonal) window projector is not bound by it. Concrete test: oblique window projectors on the ruler.
- **B129** (which-path knowledge and visibility are two entries of one Gram). **I.** Two walls of a window as two paths: visibility = overlap of left and right wall content, distinguishability = its determinant. Push/pull as which-path.
- **B210** (without self-adjointness the bound fails and S stops being a norm). **T, M.** Same lesson as B123, with the warning: off the orthogonal locus the census is no longer a norm. Any oblique-window certificate must be re-proved, not imported.
- **B211** (off the orthogonal locus there is no quarter bound). **T, M.** Same: ν(1−ν) ≤ 1/4 is an orthogonality fact. Use as the guard rail when testing oblique windows.

## Stratum: normality, books and connection energy (B12, B38, B64, B84, B137, B183–B195, B200–B203, B206)

- **B12** (entropy production is exported misalignment; total paid = initial departure from normality). **I.** A relaxation flow on a ruler's operator would drain its non-normality; the total drained is a single number per ruler. Candidate invariant to compare Sidon vs random.
- **B38** (the flow is isospectral; relaxes to a normal operator with the same spectrum). **I, M.** Separates spectral data (blind: difference multiset) from non-normal data (positional). Everything spectral is homometric-blind; the departure from normality is not necessarily.
- **B64** (departure from normality = stress = principal angle between image and coimage). **I.** For the window operator, the image/coimage angle is a positional reading. Cheap eye.
- **B84** (skew sector generates non-normality, leaves eigenvalues fixed to first order). **T, I.** The directed (skew) part of the ruler operator moves no eigenvalue at first order — so pair statistics cannot see it — but grows non-normality linearly. That is precisely the "invisible to pair counts, visible at third order" pattern found today.
- **B137** (non-normality is connection energy on a graph). **I.** Put each window (or each mark) on a graph vertex with transports along shifts; the self-commutator becomes an edge energy. This is the cleanest way to make "weight between" a graph quantity on rulers.
- **B183** (the opposite book: anti-parallel field). **I.** Measured today: at reach ≤ half the window E⁺ ≡ 0. The opposite only counts flow that crosses the whole bubble.
- **B184** (two books = halves of one product; fixed budget; difference is the indefinite trace form Re Tr X²). **T — important.** The only signed (non-positive) certificate in the toolkit. The Fejér barrier binds positive certificates; the book *difference* is not positive. Test E⁻ − E⁺ as a certificate.
- **B185** (both books are Born sums over the transport). **I.** Writes each book as a sum of transition probabilities between eigenstates at the two ends: a probabilistic reading of push and pull.
- **B186** (sector flip is a quarter turn that swaps the halves). **I.** Inside vs outside the window as two sectors: multiplying by the sector sign swaps the books exactly. Explains the measured symmetry push = pull; the shortfall 2Tr B² is the inside-only coupling.
- **B187** (odd loops frustrate the opposite; the double cover holds both books). **F, I.** Odd cycles matter. For Singer sets mod v = q²+q+1 (odd), the multiplier group has odd-order pieces; parity of loops in the orbit graph decides which book can vanish.
- **B188** (balancing both books on an odd loop needs a third dimension; pentagon reaches √5). **I.** Three-dimensionality is what an odd cycle needs: again, three-point data.
- **B189** (one scalar edge is one reflecting step; E⁻/E⁺ = Γ²). **I.** For two adjacent gaps g_i, g_j as a scalar edge: Γ = (g_i − g_j)/(g_i + g_j). A ruler is a chain of reflecting steps; its gap sequence is a ladder of reflection coefficients.
- **B190** (P² + V² + L² = 1 per edge). **I.** Each pair of adjacent gaps gets a predictability, visibility and concurrence. A per-edge eye on gap sequences.
- **B191** (a constant is invisible to the connection energy; the opposite records it). **I.** Uniform density is invisible to E⁻ and costs E⁺. A ruler's mean density goes into E⁺ only; subtracting it isolates positional structure.
- **B192** (the opposite has a gap exactly when every component holds an odd cycle). **F.** On the Singer orbit graph, odd cycles decide whether the opposite book has a floor. Check the cycle structure of the multiplier action.
- **B193** (on an odd ring the two books take turns and cut worst frustration to a quarter). **F.** Singer residues on the circle mod an odd v: whatever frustrates one book frees the other. A quantitative quarter-floor to test on dilates.
- **B194** (one loop never frustrates; two incompatible loops do). **F, T.** Frustration needs two non-commuting holonomies. For Singer sets: the two loops are the cyclic shift and the multiplier (dilation); they do not commute. This is the structural reason dilates and translates together carry information neither has alone.
- **B195** (the two ends of one zeta pencil are the two books; double cover zeta = ζ(u)ζ(−u)). **F.** Zeta of the orbit graph at u = ±1 gives the two books. A route to bring Singer-set spectral data into book form.
- **B200** (Koide as balanced centered books on one plane). **·** Mass relation; the "balance fixes the cone, not the point; the cubic invariant stays free" lesson transfers as B197.
- **B201** (along relaxation both books fall; total drained = departure from normality). **I.** Same as B12, both books.
- **B202** (both books are blind to direction; the resolvent is not). **T, I — important.** Exactly today's finding: push equals pull, symmetric averages are blind. Direction needs the resolvent. Concrete eye: the one-way window resolvent's off-diagonal transfer (left→right minus right→left).
- **B203** (book ratios fix the route; signs fix the endpoint). **I.** On a gap chain, |rapidities| sum to route length, signed sum to endpoint; difference = 4 × the smaller of forward/backward totals. A ruler's gap sequence read as rapidities: route vs endpoint is a mirror-sensitive reading.
- **B206** (three overlaps of two subspaces; books see only the mean; loop orientation needs the Bargmann phase). **T, I — important.** The precise third-order object: Tr(P₀P₁P₂) for three marks. Modulus is mirror-even, phase is orientation. Today's order-3 signed flow is of this kind. Build the Bargmann eye on mark triples.

## Stratum: walls, Jordan blocks and exceptional points (B9, B13, B26, B35, B41, B44, B57, B70, B73, B78–B79, B87, B90, B122, B140, B145, B167, B173, B177–B178, B199)

- **B9** (around a defect the winding survives, not spectral flow). **I.** Around a gap in the ruler, a phase winding (of e^{2πi a x}) is the stable record; counts are not.
- **B13** (going around swaps the pair; twice restores). **F.** The multiplier orbit is a loop; a fixed point (doubling) is where the loop returns. Swap structure of dilates around the Frobenius fixed point.
- **B26** (coalescence alone is not enough; test by κ ∝ δ^(−1/2)). **M.** Distinguish "two gaps coincide" from a genuinely defective configuration.
- **B35** (phase crosses what amplitude cannot; the block projector holds through a collision). **T, F, I.** "When amplitude fails, switch to phase": measured today, magnitudes are constant on the multiplier orbit (blind to which dilate is best), phases are not. Use block (contour) projectors over clusters of marks instead of individual marks.
- **B41** (a wave born at a defective collision; contour ledger exact through it). **·** Physics instance; the contour-ledger tool is B78.
- **B44** (a small defective block drives the large one: transient growth lifts). **T.** A local defect in a ruler (a short gap pair, a packed end) can lift to a global effect. Matches the shortest-window end law: a small end structure controls window behaviour.
- **B57** (zero length and still moving, once self-adjointness is dropped). **T.** Oblique windows can move with zero metric length — a direction the positive bound never charges.
- **B70** (two null-space questions: diabolical vs exceptional). **M.** When a gap closes, ask whether the multiplicity is kept (linear splitting) or lost (square-root splitting). Applies to near-coincident differences in near-Sidon sets.
- **B73** (an exponent derived, not fitted: Petermann). **M.** The rule for every exponent today (log vs power growth of the excess): derive the exponent's parts before fitting.
- **B78** (one contour, any function, no eigenvectors: Riesz–Dunford). **F, I.** Jeromie's Dunford contour. Today's assessment: on primes it reproduces Perron/RH √x limits; on rulers, a contour around a cluster of window eigenvalues gives block projectors that survive Jordan blocks. Use for windows, not for primes.
- **B79** (when the vector is unavailable, take the phase of a scalar: winding of a discriminant). **F, I.** For Singer dilates, a scalar built from the set (e.g. a character sum) and its winding around the orbit is an integer record defined where individual marks are not.
- **B87** (a symmetry that forbids linear coupling makes the degeneracy quadratic). **F.** At the doubling fixed point the symmetry forbids certain configurations (even positions forced): the measured fixed-point gap law 2p/(p−1) is a "symmetry fixes the order" statement.
- **B90** (clock exponent n/2 says whether a system is open). **·** No ruler clock defined yet.
- **B122** (a Jordan block grows before it decays exactly when κ > 2). **I.** The threshold κ = 2 appears in B199 too; any 2×2 transfer for adjacent gaps can be read through it.
- **B140** (projector Lipschitz while the gap holds; eigenvectors need not be). **M.** Use cluster projectors, not single marks, for stability of eyes.
- **B145** (pseudospectrum of a coupled block bulges like √(ε|μ|)). **I.** Sensitivity of a window operator to a one-mark change grows like a square root: a predicted fragility scale for near-extremal rulers.
- **B167** (dynamo wave born at an EP). **·** Physics instance.
- **B173** (Majorana stars fix Jordan form). **·** No transfer found.
- **B177** (ISCO as a Jordan block where force reaches the inverse cube). **·** Physics; see B170/B199 for the shared wall.
- **B178** (climb or swap: how loops permute a family of EPs). **F.** Loops around several fixed points of the multiplier group: do they swap separate pairs or climb? Classifies Frobenius orbits of gaps.
- **B199** (one wall where the trace form vanishes: T² = ½Tr(T²)I). **I.** Every traceless 2×2 transfer (adjacent-gap transfer matrix) sits on one of three sides of this wall. A cheap classifier for gap pairs.

## Stratum: cuts, census, offsets, entropy (B6, B16–B18, B133, B141, B151–B154, B176, B204–B205)

- **B6** (entropy = membership ambiguity of boundary channels). **I.** Marks near a window wall are "ambiguous channels"; a window-entropy built from fractional membership of marks within a smoothing width.
- **B16** (a direction costs one channel; resolution costs 2 log(1/sin δ)). **T.** Each distinct difference is a "direction"; a Sidon set uses each once. Capacity counting is the Erdős–Turán count; B16's logarithm is the depth cost — a possible source of a log factor.
- **B17** (overflow builds the wall it overflows). **T.** Crowd more differences through a window than it can carry and a coarse subspace survives: the window's rank caps the distinct pairs it can hold.
- **B18** (a capped capacity forces full dimension; deficit ≤ log(capacity)/depth). **T — candidate.** A Kakeya-type capacity argument: demand (distinct differences) against a capped capacity (window counts) gives a dimension statement with a logarithmic deficit. Jeromie's Kakeya "tail controls the tip" idea for Erdős 30 lives here. Worth a direct attempt: state the ruler version.
- **B133** (C_A − C_A² = BB†; the off-diagonal block counts mixed channels). **T, I.** Restrict the ruler's projector to a window: ν(1 − ν) = cross-wall leakage, exactly. The number of genuinely shared channels is bounded by the cut's Frobenius norm. The exact algebra of the bubble wall.
- **B141** (a gapped census obeys an area law). **·/F.** If a ruler's window census followed an area law (flat in window length), that is "regularity"; the measured interior Fano factor fixed to three digits fits this.
- **B151** (offset = log-odds of empty against full). **F — important.** An empty window is exactly the "empty" event: the offset of a window region is log P(empty)/P(full). For the Singer lower side, the object is the probability that a long window is empty across dilates — the offset is that quantity directly.
- **B152** (a particle–hole symmetry pins the offset at zero). **F.** A symmetry (here Frobenius / doubling) pins a value. The fixed-point gap is pinned by the doubling symmetry; B152 is the same mechanism.
- **B153** (offset is a rapidity, τ = 2 artanh a). **I.** Window asymmetries compose as rapidities: push/pull asymmetry a = (push − pull)/(push + pull), offset 2 artanh a.
- **B154** (one temperature iff the entanglement Hamiltonian is the physical one plus a constant). **·** No ruler Hamiltonian defined.
- **B176** (outside half of a pair is thermal and blind to the pair's phase). **T.** A marginal is blind to correlation phase: the window marginal (counts) cannot see the triple phase. Same lesson as B108/B206.
- **B204** (the boundary sets the offset's sign; it flips when the two residuals trade places). **I.** Matched today: adding one mark changes the energy by 2k + 1 − g_new (record event law). B204 adds the sign-flip condition: track when the two end residuals trade places.
- **B205** (Rice–Mele vs Kitaev opposite chains). **·** Physics instance.

## Stratum: transport, recurrences, products, zeta (B8, B11, B24–B25, B69, B81–B82, B92–B93, B134–B136, B148–B149, B196–B198)

- **B8** (a spectral question becomes a lattice-distance question). **F.** Gap of a Singer dilate ↔ distance of a point to a lattice: the largest gap across the orbit is a "how close does the orbit come to the lattice" question.
- **B11** (volume = sum of dilogarithms; arithmetic field decides relations). **·** No transfer found.
- **B24** (gaps cancel in the ledger; ledger keeps products) / **B25** (gaps belong to the susceptibility). **M.** Two different quantities: a log-det over windows keeps products; a susceptibility keeps inverse gaps. Choose which one a ruler eye is.
- **B69** (a gap predicts a rate and picks the route). **I.** Ratio of top singular values of a ruler transfer product predicts collapse rate; cheap.
- **B81** (transport flat; bundle keeps curvature) / **B82** (recessive constant crosses the collision). **·** Transport instances.
- **B92** (the determinant discards exactly one wrap). **F.** Windings lost by a determinant: a log-det of a window forgets whole turns. For Singer character sums, the integer wrap is extra information.
- **B93** (a branch condition is not a positivity condition). **T.** Eta-type counts depend on a cut ray, not positivity: a non-positive certificate route.
- **B134** (a gapped Gram limit selects a line; minimal solution). **F.** With B196: the minimal solution of a three-term recurrence is selected by the transport. Recurrence form of the triple sum.
- **B135** (dual transport conserves the pairing). **·**
- **B136** (eigenline curvature from the spectrum; bands sum to zero). **·**
- **B148** (under a tensor product the misses multiply). **F.** Product constructions (Bose × Singer, CRT/Ruzsa products): non-normality/overlap multiplies under products. Relevant to Ruzsa's product Sidon sets.
- **B149** (Apéry inside Catalan). **·** Tested by Open Math as a Sidon price ladder; failed that way.
- **B196** (a zeta zero leaves the circle exactly when its prime-trace recurrence has a minimal solution; Ramanujan bound). **F — central.** The third rung of the lower side is a Ramanujan-bound statement: max|S(h)| ≈ 6–7·q^{1.5} is square-root cancellation. Tool: Deligne–Katz on the character sum over F_{q³}. Sent to the false-side builder.
- **B197** (the triangle's first prime keeps the cubic record both books erase). **T, F — central.** Books are quadratic and blind; the cubic invariant on the primitive triangle carries what they erase. This is the third-order joint data all three team records name.
- **B198** (at a good prime the Frobenius edge keeps a_p² and erases its sign; the twist keeps it). **F.** Frobenius again: a sign that the plain edge loses is kept by the twisted edge. For Singer sets, the Frobenius (multiplier p) action and its "twist" (−1 times it) may separate dilates the plain orbit merges.

## Stratum: refraction, Smith chart, echoes and ladders (B4, B30, B39, B74, B96–B102, B189, B207)

- **B30** (refraction is kinematics: R sin²θ conserved). **·/I.** A conserved quantity across an interface; a ruler analogue needs a "stiffness" per region (local density).
- **B39** (past the critical angle nothing gets through). **T.** If local density jumps (packed end then hole), some lag directions cannot cross the interface: a total-internal-reflection reading of "unused short lags" (LAG term).
- **B74** (a degenerate stratum repels). **T.** Paths aimed at a degenerate region turn back before reaching it: near-extremal rulers avoid configurations that would force repeated differences. Qualitative.
- **B96** (the gap between the rails is the supply). **I.** Ruler and its mirror as the two rails (Open Math read this: their product is the difference book). The supply is the difference between rails — the mirror-odd (orientation) part.
- **B97** (a threshold ratio is a Smith coordinate: Γ = tanh(τ/2)). **I.** Adjacent gap ratio r = g_{i+1}/g_i as a Smith coordinate. A gap sequence becomes a walk on the Smith disk.
- **B98** (atom and film share an addition law: (a + x)/(1 + ax)). **F — important.** The doubling fixed point: front push (halved density) and the forced echo at 2b compose like a reflection and its echo. Map the measured push/echo law onto this addition law.
- **B99** (a shell wall splits into two contributions). **F.** Split the fixed-point gap into a "shell" part (symmetry-forced) and a "screening" part (Sidon-specific). Matches the breaker's question: which part of the gap is symmetry, which is Sidon.
- **B100** (an echo's sign is decided by a circle through the origin). **F — important.** Two echoes of equal size can fall on opposite sides: measured today, the echo wins half the time (0.496, 0.498). B100's circle gives the exact condition for which side.
- **B101** (thin end as a shunt with a reference plane). **T.** A thin packed end of a ruler as a first-order shunt; the reference plane (which end the window is measured from) changes the subtraction term. Matches the edge (EDGE) term of the ledger.
- **B102** (ratios need an anchor). **M.** Gap ratios recover the ruler only with one absolute anchor (one gap or the span).
- **B207** (doubled slice as two books of one scalar edge; inversion swaps the books). **F.** Inversion ρ ↦ a²/ρ swaps the books. On Singer sets, the multiplier −1 (mirror) and the doubling map are inversions of the orbit; their fixed points are where the books swap.

## Stratum: permutations, cocycles, ledgers (B94–B95, B105, B116–B117, B146–B147, B159)

- **B94** (a Lipschitz ledger cannot mark a wall). **T — warning.** Any eye that changes by O(1) per moved mark, normalised, tends to zero with the defect. Many smooth window statistics are of this kind; a wall-marking certificate must be non-Lipschitz (or third order).
- **B95** (the threshold profile reads the cycle type). **F.** The multiplier action on Singer residues is a permutation; its cycle type (orbits under doubling, Frobenius) is readable by a threshold profile. Directly relevant to the fixed-point mechanism.
- **B105** (discarded products return as an associator). **I.** Window truncation as a projection P: the discarded parts re-enter. Explains why a window-local count misses cross-wall pairs and what must be carried.
- **B116** (a permutation count is a projector distance; L² keeps cycle structure). **F.** Distance between a Singer set and its dilate as a projector distance; principal angles keep how the moved points are grouped (orbits) — more than the count.
- **B117** (swaps are the extremal shuffle). **F.** Involutions (the mirror, multiplier −1) are extremal; longer cycles (doubling orbits) sit strictly inside.
- **B146** (permutation coboundary constant k/3; Sym(3) triangles). **T, F.** Jeromie's coboundary result: the extremal cochains live on triangles carrying three transpositions. Triangle (three-point) structure again; the star-gauge averaging argument (each triangle counted three times) is a template for averaging over a mark's star of differences.
- **B147** (cycle entropy deficit scales to 2ζ(3)). **·**
- **B159** (a path ledger is a potential iff every loop is silent). **T.** A ruler is a coboundary on the complete graph (positions are potentials; differences are the ledger). Sidon = every difference appears once. Triangle-closure certificates (proposed, untested in the Drive) come from here.

## Stratum: probes, response and finite certification (B103–B104, B126–B127, B130–B132, B161)

- **B103** (three cumulants recover three transmissions). **I.** The first three window-count cumulants recover three "channel" parameters; third cumulant breaks the ambiguity the first two leave. Again: order 3 is where the information is.
- **B104** (silence certified by finitely many moments; Cayley–Hamilton). **F — important.** The moment-order question at q = 64 (order 11 reaches the log threshold, 19 the true gap): B104 says a q-dimensional hidden block is decided by its first q moments. For the multiplier-orbit average, the needed order is bounded by the dimension of the relevant block. A route to bound the moment order.
- **B126** (selected trace-log answers every source probe; finitely many fix it). **I.** Probing a window record with rank-one sources recovers it entry by entry; a probe design for window operators.
- **B127** (regularised response caps at 1/η, saturates only on a kernel). **M.** Use as the regulariser rule when inverting window Gram matrices.
- **B130–B131** (response and metric share a null space; two readings bound the metric). **·** Optical; the "two readings bound from both sides" pattern could bound a window variance from two window lengths.
- **B132** (a probe set either certifies the target or leaves an invisible perturbation). **T — important.** Exactly the homometric lesson: if the target functional is not in the span of the probes, an invisible perturbation exists. For Erdős 30: pair-count probes leave the homometric perturbation invisible; any certificate must have the target in the span of its probes. A test to run on every proposed certificate.
- **B161** (a hidden difference shows as a finite return; d_T² − 1 derivatives suffice). **F, T.** Two configurations with identical present readings become distinguishable at a finite order. Homometric pairs are separated at order 3; B161 gives the finite bound on how far one must go.

## Stratum: dynamics, delay, memory (B10, B20, B108, B110, B162, B168–B169, B182)

- **B10** (memory stored in the moduli space). **·**
- **B20** (some questions are closed to their own instrument). **M — important.** Two parameters through the same exponential: no counting precision separates them. The T2 question (log vs small power growth of the excess) may be exactly this: with growth data alone, (ln N)^c and N^ε trade off; change the measurement (e.g. measure a derivative or a second family) rather than buy more data.
- **B108** (same local record, opposite futures). **T.** Identical local density (window counts) with opposite correlation phases. The homometric pair is a ruler instance; the memory arrow is a "future" reading.
- **B110** (a silent direction can change the next response). **T.** A change invisible at first order (pair counts) changes the response at the next order. Same pattern as B84 and B161.
- **B162** (entropy produced = correlation built + heat exported). **·**
- **B168–B169** (a constant fit to an evolving target overshoots; no counting precision separates the parameters). **M.** Applies to fitting the excess growth law across record rulers built by different methods (the "target" changes between Singer, Bose, affine-minimised records).
- **B182** (delay is not trapping). **F.** A slow return and no return are indistinguishable at finite size: a gap that looks logarithmic at q ≤ 4096 may be "slow growth" or "bounded". Use as a caution on the rising-ratio data.

## Stratum: geometry of shape spaces, rigidity, folds (B34, B36, B47, B66–B67, B88, B115, B121, B155–B156, B171–B172, B179–B181)

- **B36** (one fold read three ways; signed amplitude resolves it). **I.** Read through a square, a fold looks like three failures. Ruler analogue: differences are a "squared" reading of positions (the difference multiset loses orientation); the signed amplitude is the position itself.
- **B66** (the wall is branched, and squareness is why; det X survives as a covering datum). **T — important.** The Gram (difference) data is the square of the configuration; the sign of the orientation survives as a two-sheeted cover. Homometric pairs and mirrors are the two sheets. Any positional certificate is a function on the cover, not on the Gram.
- **B67** (a record that is a group element: holonomy grows with area). **I.** A loop of window positions lifts with a rotation proportional to enclosed area: a geometric-phase eye on the slide.
- **B115** (three distances lose orientation). **T.** Today's homometric blindness, in its smallest form.
- **B172** (the cover keeps a sign the Gram observer cannot see). **T.** Same as B66.
- **B180** (Fisher information = 8 × shape kinetic energy). **·**
- **B34, B47, B88, B121, B155, B156, B171, B179, B181.** **·** Body-problem specifics; the shared lessons are B36, B66, B172.

## Stratum: dimension, packing and composition (B37, B58, B77, B138, B212)

- **B37** (finite count makes it finite). **·**
- **B58** (a collective cone exceeds its parts: joining is subadditive). **T.** Two blocks joined at a seam carry less obstruction than apart (Schur complement). For rulers: B212 says capacities of copies do not add; B58 says the joined obstruction is smaller. A two-block (left half / right half) Schur decomposition of the ruler's window Gram.
- **B77** (the dictionary's extremal limit is a packing number). **T, M.** A threshold statement is safe; the exact extremal number rests on records still moving. h(N) is a packing number; bounds safe, exact values move.
- **B138** (join edges force thickness three). **·** Graph thickness; a counting-by-triangle-free-subgraph template only.
- **B212** (one system's budget is many systems' law; copies do not compose independently). **F, M.** Confirmed today: unions of doubling orbits (not Sidon) beat Singer on best excess. A square-root noise envelope needs a null model: the random-Sidon baseline the breaker built.

## Stratum: physics instances with no ruler transfer found on this read

B14, B19, B27, B29, B31 (change has only one place to go — note: [W,Π] lives between subspaces; this is B22 again and transfers there), B33, B40, B42 (interlacing keeps the interior real — possible use for window Gram eigenvalues), B43, B45, B46 (the failure to close is the mechanism — the projection defect h²V² feeds back: a model for back-reaction), B48 (the seam is a Schur complement — used under B58), B49–B53, B55–B56, B59, B61–B63 (B63: a rescaling can only be seen as a running — content of a scale theory is logarithmic; matches "the excess grows like a logarithm"), B65 (resolvent vs contour projector — two diagnostics; use both on windows), B68 (paired spectrum gives integers — chiral pairing of a ruler and its mirror), B71–B72 (B71 used above; B72 gap as stiffness: inverse gaps weight the response of a window projector), B75 (the middle of an ordered spectrum cancels — used for the fixed point: an extremal element accumulates, a middle one cancels), B76 (a degenerate point is a count in hiding — perturbing a perfect difference set unfolds it into a family), B80, B83 (the frame is part of the instrument — measure windows in the ruler's own frame), B86, B89 (reciprocity breaks at first order; conductance sees it at second — the signed flow is first order in direction, any even observable sees it at second), B106 (one more colour resolves a blind census — one more moment order resolves the homometric blind spot), B107, B109, B111–B114 (B113: the outer gap holds what the inner gap cannot — cluster stability; B114: the first surviving derivative is still tangent — a flow invisible at first order shows at order m), B118–B120 (B120 used above), B124–B125, B128 (defect and branch guard share one budget δ + g² ≤ 4), B139 (a traceless perturbation enters at second order — mean density removed, positional perturbations enter at second order), B142–B144 (B144: gluing keeps the resolvent bound when the coupling is small — two ruler halves glued), B150, B157–B158 (B158: a large weak value is paid for in success probability — conditional readings on rare windows), B160, B163–B166, B170, B174 (mirror-fixed objects keep only even readings — a mirror-symmetric ruler has zero signed flow), B175 (a boundary that returns nothing is a matched load — a window wall with zero net flow), B177.

---

## What the full read says, in one place

1. **Third order is where the information is — the atlas says it nine ways:** B84, B103, B106, B110, B114, B161, B176, B197, B206. Every one says a quantity invisible at the first or quadratic level shows at the next order. This is the same wall the three team records found, now with tools attached: the Bargmann phase (B206), the cubic primitive-cycle invariant (B197), the third cumulant (B103), a finite order bound (B104, B161).
2. **Positivity is the cage; the atlas has keys out:** B23, B57, B93, B123, B184, B210, B211. The proved barrier (positivity alone cannot beat N^{1/4}) is a self-adjoint statement. Oblique windows (B123), the signed book difference (B184), directed operators (B23, B202) and branch (cut-ray) counts (B93) are non-positive certificates. None has been tried on rulers.
3. **Direction needs the resolvent:** B202, B89, B96, B66, B172. Push equals pull for every even reading; the orientation lives on the two-sheeted cover and in the resolvent's one-way transfer.
4. **The lower side is a Ramanujan question with a moment-order bound:** B196 (square-root cancellation of S(h)), B104 (the needed moment order is bounded by the block dimension), B151 (the empty-window probability is an offset), B8 (largest gap as lattice distance), B194 (dilates and translates are two non-commuting loops).
5. **The doubling fixed point is an echo law:** B98, B100, B152, B75, B87, B95, B207 — push and echo compose by the film addition law; the echo's side is decided by a circle; a symmetry pins the value.
6. **Hygiene the atlas imposes on today's work:** B20 (log vs small power may be closed to growth data alone — change the measurement), B94 (Lipschitz eyes cannot mark a wall), B132 (a certificate must have its target in the span of its probes — run this on every proposal), B182 (slow return vs no return), B212 (null models for every noise envelope).

## Things to run from these notes (not yet run; Jeromie decides)

- **B132 probe-span test** on every certificate proposed so far (Erdős–Turán windows, the two books, push × pull, the Bargmann eye): is the target functional in the span of the probes, or is there an invisible perturbation?
- **B123 oblique windows:** replace the orthogonal window projector with an oblique one and test whether the variance bound changes.
- **B184 signed certificate:** E⁻ − E⁺ as the certificate, against the Fejér barrier.
- **B206 Bargmann eye** on mark triples (sent to the true-side round-3 builder).
- **B196 Deligne–Katz on S(h)** (sent to the false-side round-2 builder).
- **B104 moment-order bound** for the multiplier-orbit average: is the order needed bounded by a fixed block dimension?
- **B18 capacity–dimension (Kakeya) statement** for rulers: demand (distinct differences) against a capped window capacity, with its logarithmic deficit.
- **B20 measurement change** for the log-vs-power question: a second observable whose dependence on (c, ε) is not collinear with the excess.
