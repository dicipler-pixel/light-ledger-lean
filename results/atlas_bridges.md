# The Atlas, parsed

Generated from `results/atlas/operator_first_atlas_continuous_v5.html` by
`results/atlas/parse_atlas.py`. **Do not edit by hand** — regenerate.
The 48 cards whose reference was split carry `paper · plate · method · prior source · status`;
the rest carry the original string.

## B1 · L1 → L2 · theorem

SAY: Curvature cannot exceed what the metric affords.
EQ: 4 det g ≥ |Ω|²
The quantum geometric tensor of an occupied subspace splits into a metric and a curvature. Twisting is not separately budgeted: it is paid for out of the same capacity that measures distance between subspaces. The bound is Cauchy–Schwarz on a 2×2 Gram matrix, and it inherits that hypothesis: definiteness of the pairing is what makes it hold.
CLOSED: Drop self-adjointness and the guarantee goes: B23 and B54 measure where, and B91 finds the locus. Equality is a separate question (B60).
REF: Gravity Ledger Ed. 6 · Universal Projector Geometry v3.2 · Gravity Ledger Ed. 6 Theorem 3 · UPG v3.2 Theorem 6.1 · Dirac Time v3 Theorem P1 · random families, finite differences

## B2 · L2 → L2 · theorem

SAY: Normality is exactly commutation.
EQ: HHᵀ − HᵀH = −2[S, K]
Split any real operator into its symmetric and skew parts. They commute precisely when the operator is normal, and the departure from normality is exactly twice their commutator. Where they commute the eigenvalues are the whole story; where they do not, the operator can amplify enormously while every eigenvalue sits safely damped.
CLOSED: The identity measures non-normality; how much transient growth it buys depends also on the spectrum (B44).
REF: Operator-First Atlas v5 · FOFT v2 · Atlas v5 L2; FOFT v2 §8 · random matrices, matrix exponential

## B3 · L2 → L3 · measured

SAY: Rigidity diverges as the fourth power.
EQ: σ min ∼ cos²θ ⇒ R = σ min ⁻² ∼ 1/cos⁴θ
Approaching the wall the smallest Gram eigenvalue falls as the square of the cosine of the approach angle. Rigidity is its inverse square, so it diverges as the fourth power. Ratio tests settle on exponent 2.000 for the eigenvalue, and nothing beyond ordinary positive-semidefinite algebra is needed.
CLOSED: At a fold the same law reads as a Whitney normal form (B179); on the three-body sphere it is the exact sec⁴ϑ.
REF: Directional Transport Geometry · Ladder v4 · Directional Transport Geometry Lemma 10 · Ladder v4 Corollary 11.11 · ratio tests

## B4 · L1 → L3 · conjecture

SAY: One metric, or five coincidences.
EQ: R₁ sin²θ₁ = R₂ sin²θ₂ · ½‖Π₁ − Π₂‖² F = Σ sin²θ i
The squared sine in the refraction law may be the Grassmannian distance itself rather than the endpoint of five separate derivations. In each derivation ordinary stationarity yields a first power, √R sin θ, and the square arrives at a later step. That step is the one to audit; the conclusion has not failed a numerical test.
CLOSED: The identity on the right is a theorem; the identification of the two squares is the open conjecture.
REF: paper — · plate L1/L3 · method principal angles, path integration · prior source — · status (audit) own discovery — nothing earlier known to me

## B5 · L3 → L4 · reading

SAY: Without a boundary there is no list to count.
EQ: Π ↦ {ν k } requires ∂
The wall is what makes the census a definable object at all: with no interface there are no channels to enumerate. Restrict a gapped ground state to the whole system and every occupation is exactly 0 or 1; cut it and the shared channels appear, in a number set by the boundary. This rhymes with the rigorous statement that boundary charge is what makes the trace exist, and it is entered as a rhyme rather than as a derivation.
CLOSED: The rhyme with boundary charge is a reading; the count itself is computed (B141 for its area law).
REF: paper FOFT v2 §10.2 · plate L3/L4 · method free-fermion covariance · prior source — · status (audit) own discovery, cross-referenced to another of my papers

## B6 · L4 → L5 · theorem

SAY: Entropy is membership ambiguity, counted.
EQ: S = Σ k H(ν k )
Summing the binary entropy of the boundary-channel occupations gives the entanglement entropy of a free-fermion region; this is established mathematics, imported with its hypotheses. Channels near certainty contribute nothing. The entropy lives entirely in the ones that cannot decide which side of the boundary they are on.
CLOSED: For interacting states the reduced density matrix does not factorize and the formula is not exact.
REF: paper — · plate L4 · method Fock-space brute force · prior source I. Peschel, J. Phys. A 36 (2003) L205–L208, doi:10.1088/0305-4470/36/14/101 · status (audit) imported — the card itself names it as the source’s · in the card’s own words this is established mathematics, imported with its hypotheses.

## B7 · L5 → L5 · theorem

SAY: Unit-circle roots are where the integer may step.
EQ: σ K (ω) steps ⇒ Δ K (ω) = 0 and |ω| = 1
The Levine–Tristram signature is piecewise constant around the unit circle and can only change at roots of the Alexander polynomial lying on it. May, not must: the square knot has a double root there and a signature identically zero. Roots off the circle are irrelevant entirely, and no claim runs in the other direction.
CLOSED: A root on the circle permits a step; it does not force one.
REF: paper — · plate L5 · method signature scan · prior source J. Levine, Comment. Math. Helv. 44 (1969) 229–244, doi:10.1007/BF02564525; A. Tristram (1969) — citation not verified . The jump-locus statement itself is P. M. Gilmer, C. Livingston, Proc. Amer. Math. Soc. 144 (2016) 5407–5417, doi:10.1090/proc/13129: “the signature function can have discontinuities only at roots of the Alexander polynomial” · status (audit) own discovery; the same result is known and was rediscovered — source named

## B8 · L5 → L2 · measured

SAY: A spectral question becomes a lattice question.
EQ: λ min (α, β) = 2π · dist((α, β), ℤ²)
The peripheral gap is two pi times the distance from the holonomy point to the nearest integer point. Along a knot’s SU(2) arc the curve never touches the lattice; how close it comes is the whole of the answer, and an eigenvalue problem on the boundary torus reduces to a question about proximity.
CLOSED: The arc coordinates (α, β) = (θ, φ)/2π are this rebuild’s; the source used its own normalization.
REF: paper — · plate L5 · method finite-difference spectra · prior source — · status (audit) own discovery — nothing earlier known to me

## B9 · L1 → L5 · theorem

SAY: Around a defect, the winding is what survives.
EQ: wind = (1/2π) ∮ d arg Φ
Encircling a diabolical point, the stable invariant is the winding of the eigenvector phase rather than the spectral flow. The degeneracy locus has codimension two, so no eigenvalue crosses along a loop around it; the flow is zero on every such loop and cannot tell inside from outside. The phase winding can.
CLOSED: The winding is defined up to gauge; its value on a closed loop is not.
REF: paper — · plate L1/L5 · method 2000-point loops · prior source — · status (audit) own discovery — nothing earlier known to me

## B10 · L5 → L6 · measured

SAY: Memory is stored in the moduli space.
EQ: R K (s, 0) = unit · Δ K (s²)
The constant term in the deformation variable of the Riley polynomial is the Alexander polynomial itself, up to a unit. The vanishing loci agree because the polynomials agree, which is stronger than the roots merely lining up. The same test doubles as a referee: it rejects a wrong bridge fraction outright, which matters because the determinant alone does not identify a knot.
CLOSED: At u = 0 the representation is reducible; the identity is the reducible end of the curve.
REF: paper — · plate L5/L6 · method symbolic identity · prior source R. Riley, Quart. J. Math. Oxford 35 (1984) 191–208, doi:10.1093/qmath/35.2.191; locator for the recursive Riley/Alexander statement: K. Jo, H. Kim, arXiv:2601.17433 (2026), §4 · status (audit) own discovery; the same result is known and was rediscovered — source named

## B11 · L6 → L6 · theorem

SAY: Volume is a sum of dilogarithms.
EQ: Vol(M) = Σ j D(z j )
The hyperbolic volume of a cusped manifold is the sum of the Bloch–Wigner dilogarithm over its tetrahedron shapes. Which arithmetic field those shapes live in decides which volumes can possibly be related: the figure-eight sits over the Eisenstein field, the Whitehead link over the Gaussian one, and no small integer relation joins them.
CLOSED: Absence of a relation is checked up to a coefficient bound, not proved.
REF: paper — · plate L6 · method 70-digit arithmetic · prior source W. P. Thurston, Bull. Amer. Math. Soc. 6 (1982) 357–381, doi:10.1090/S0273-0979-1982-15003-0 D. Zagier, Invent. Math. 83 (1986), doi:10.1007/BF01388964 · status (audit) own discovery; the same result is known and was rediscovered — source named

## B12 · L3 → L7 · theorem

SAY: Entropy production is exported misalignment.
EQ: d‖K‖² F /dt = −8Φ
Along the stress-descending flow, the rate at which an operator sheds its squared norm is eight times its stress. Equilibrium is not rest but a normal operator, and a system held off that manifold is continuously paying. The total paid on the way down is exactly the initial departure from normality.
CLOSED: The reading as thermodynamic entropy production is an interpretation of the dissipation rate; the identity itself is algebra.
REF: FOFT v2 · FOFT v2 Theorems 8.1–8.2 · ODE integration

## B13 · L2 → L7 · measured

SAY: Going around swaps the pair; twice restores it.
EQ: (1/2π) Δ arg(λ₁ − λ₂)² = +1 per loop
Encircle an exceptional point once and the two eigenvalues have exchanged identities; encircle it twice and everything is home. The discriminant winds exactly once per loop, and any symmetric function of the pair, a contour ledger among them, returns single-valued. Nothing was measured and nothing was broken: the record lives in the going-around.
CLOSED: The labels are permuted; symmetric functions of the pair are not.
REF: paper — · plate L2/L7 · method continuity-tracked loops · prior source — · status (audit) own discovery — nothing earlier known to me

## B14 · L4 → L7 · reading

SAY: The budget is written on horizons.
EQ: S horizon ≫ S matter
Reckoned as a census of channels, the dominant entries in the cosmic entropy budget are horizons rather than matter, by a wide margin. A single galactic-centre black hole already outweighs every photon of the microwave background, and the cosmic event horizon outweighs both by thirty orders of magnitude. This is read as a consequence of counting channels rather than derived from it here, and it is entered at that grade.
CLOSED: The magnitudes are standard; reading them as a channel census is the interpretation.
REF: paper — · plate L4/L7 · method closed-form evaluation · prior source C. A. Egan, C. H. Lineweaver, Astrophys. J. 710 (2010) 1825, doi:10.1088/0004-637X/710/2/1825 · status (audit) imported — the card itself names it as the source’s · in the card’s own words Closed when The magnitudes are standard;

## B15 · L1 → L7 · measured

SAY: More does not buy proportionally more.
EQ: √S → d R /(2√2) locally · S(a ∪ b) ≤ S(a) + S(b) globally
Compare two states through the trace-log ledger and the comparison is locally Riemannian, a fixed multiple of the transport metric, but globally subadditive: summed small steps exceed the direct comparison, by more the larger the contrast. Small differences are noticed in full; large jumps are compressed. Diminishing returns are the shape of the geometry, not an approximation.
CLOSED: The comparison with human colour perception is a cited analogy.
REF: FOFT v2 · FOFT v2 §13.3 · rebuilt from the published script

## B16 · L1 → L4 · theorem

SAY: A direction costs one channel.
EQ: ½‖P u − P v ‖² F = sin²θ · distinct ⟺ sin²θ ≥ ε
Two directions are distinct trackable channels exactly when the squared sine of the angle between them clears the threshold. Angular resolution is therefore census depth: resolving directions separated by a small angle costs twice the logarithm of that angle. A hundred simultaneous directions cost a hundred channels, not seven bits.
CLOSED: Exact form 2 log(1/sin δ); the logarithm is leading order.
REF: Price of a Direction v4 · Price of a Direction v4 Lemma 2.1, Remark 2.2 · random directions

## B17 · L4 → L3 · measured

SAY: Overflow builds the wall it overflows.
EQ: overflow = forced coarse-graining: rank-one channels lost, the coarse subspace kept
Crowd more directions through a region than it can carry and it does not merely fail to resolve them: the fine rank-one channels lose trackability while a coarse subspace of the capacity’s size survives. In the source’s driven crossing model the dominant pseudomode then collects on one percent of the lattice, a rigidity interface grown in the interior, away from any material boundary.
CLOSED: The 0.992 concentration is the source’s finite prescribed-field model, not a self-consistent optical wall.
REF: Price of a Direction v4 · Light Ed. 7.2 · Price of a Direction v4 Proposition 5.2, KAKEYA-BULGE-01 · Light Ed. 7.2 §5.2 · rank count; the 0.992 is quoted

## B18 · L4 → L6 · theorem

SAY: A capped capacity forces full dimension.
EQ: n − d ≤ log C₀ / log(1/a)
Because the measured capacity does not move when the threshold moves, the comparison between directional demand and what a boundary can carry closes: the dimension deficit is bounded by the logarithm of that capacity over the cutoff depth, and vanishes as the cutoff refines. The alternative, multiplicity concentrating on a lower stratum, is wall-shaped, and in three dimensions that door is shut by cited input.
CLOSED: The concentration alternative (Proposition 5.1) is a structural hypothesis; three dimensions close it by Wang–Zahl, cited.
REF: Price of a Direction v4 · Price of a Direction v4 Theorem 4.1 · arithmetic of the bound

## B19 · L3 → L2 · theorem

SAY: The wall stiffens as fast as it is stressed.
EQ: ε* ∼ ΔI/|∂I|, independent of g
Onset at a crowded interface is gated by a ratio, not a product. The skew coupling and the diagonal detuning both rise with the drive, so the threshold in the skew strength is flat in the drive. Only the ratio turns the dial, and the mechanism is derived from a two-by-two rather than fitted to a scan; the source’s scan measured a near-flat exponent of 0.15 against 1 for a product gate.
CLOSED: At finite g the source finds a small square-root correction; a product gate would scale as 1/g.
REF: Price of a Direction v4 · Price of a Direction v4 Appendix B.7, KAKEYA-BULGE-02R · eigenvalue scan

## B20 · L0 → L7 · theorem

SAY: Some questions are closed to their own instrument.
EQ: corr(U₀, ΔU) independent of a uniform precision
Where two parameters enter through the same exponential, a larger starting value trades almost exactly against a smaller drift. For uniform precision the correlation between them is exactly independent of how precise the counting is, and every achievable precision profile leaves it near −1. No amount of counting separates them: the degeneracy is structural, and the answer is to change the measurement rather than buy more of it.
CLOSED: The theorem is the scale invariance; the near-collinearity is measured on this model.
REF: SCREEN-PROG-03 · SCREEN-PROG-03 §6.4 · Fisher information

## B21 · L1 → L4 · conjecture

SAY: The census is the third face.
EQ: V² + P² + E² = 1
Predictability, visibility and entanglement sum to one. The first two are the particle and wave faces of an object; the third is what a boundary can carry. On that reading a maximally particle-like probe explores a single shell and cannot spend the budget, which the source measures: a monochromatic family reaches rank fifteen where four carriers reach twenty.
CLOSED: The triality is a theorem for two-qubit pure states; the identification of E with the census, and the rank 15 vs 20 measurement, are the source’s.
REF: Price of a Direction v4 · Price of a Direction v4 §1 (Qian et al., cited) · random states

## B22 · L1 → L2 · theorem

SAY: Leakage out of a channel is the capacity.
EQ: Σ n∈Π, m∉Π |⟨m|E|n⟩|² = Tr(Π E † Q E)
Every geometric response is built from virtual transitions between the occupied subspace and its complement; the tangent constraint permits nothing else. Summing their squared strengths returns the transport capacity exactly, with the adjoint on the left factor. Geometry is reconstructed from perturbation theory rather than assumed underneath it.
CLOSED: For non-Hermitian E the order matters: Tr(Π E Q E † ) is a different number.
REF: Universal Projector Geometry v3.2 · UPG v3.2 Theorems 1.2–1.3, Corollary 1.4 · random channels

## B23 · L1 → L2 · measured

SAY: The bound breaks at any non-Hermiticity.
EQ: 4 det g − |Ω|² < 0
Positivity is what makes the geometric tensor obey a Cauchy–Schwarz bound, and a biorthogonal pairing gives positivity up. Two bands saturate the bound exactly, so there is no margin to absorb the change: any non-Hermiticity at all violates it. In the solvable family the curvature is exactly zero and the bound still fails, because the metric itself has gone indefinite.
CLOSED: With more than two bands the Hermitian bound has slack, and the violation waits for the licence wall of B91.
REF: paper — · plate L1 · method finite-difference biorthogonal QGT · prior source — · status (audit) own discovery — test gate moved to the witness

## B24 · L1 → L6 · measured

SAY: The gaps cancel in the ledger.
EQ: c₂ = −½ Tr(RERE) = −½ Σ n,m |E nm |²/((λ n + η)(λ m + η))
The ledger’s second-order correction carries product weights over channel pairs, not inverse-square gaps: once the two orderings of a pair are summed, the gaps cancel identically in the log-determinant. What was one theorem is two, and both survive apart: the ledger keeps the products, the susceptibility keeps the gaps (B25).
CLOSED: Inverse-square gaps are not wrong; they belong to a different object (B25).
REF: paper — · plate L1/L6 · method finite differences · prior source — · status (audit) own discovery — nothing earlier known to me

## B25 · L1 → L2 · theorem

SAY: The gaps belong to the susceptibility.
EQ: χ = Σ m≠n |⟨m|∂H|n⟩|²/(E n − E m )²
Inverse-square gap weights are not wrong: they are the susceptibility of the eigenstate under perturbation, a genuinely different quantity from the ledger expansion. Nearby levels dominate it, so it diverges as a gap closes while the ledger stays finite. Separating the two is what makes both usable.
CLOSED: At an exact degeneracy χ is undefined; the ledger (B24) and the block projector survive.
REF: Gravity Ledger Ed. 6 · Gravity Ledger Ed. 6 Proposition 15 · finite differences, slope fit

## B26 · L3 → L2 · theorem

SAY: Coalescence alone is not enough.
EQ: λ i = λ j and the eigenvectors coalesce with them
A degeneracy is exceptional when eigenvalues coalesce and the eigenvectors coalesce with them, so the operator stops being diagonalizable. Non-normality permits this but does not define it: a diagonalizable operator can be violently non-normal, and equal singular values are neither necessary nor sufficient. The family is tested by its discriminant going to zero while the eigenvector condition number diverges as the inverse root of the distance.
CLOSED: At an ordinary (diabolical) crossing κ stays bounded and the gap closes linearly (B70).
REF: Operator-First Atlas v5 · Directional Transport Geometry Theorem 3, repaired in Atlas v5 · condition numbers, counterexamples

## B27 · L1 → L7 · theorem

SAY: Turning costs, and the geometry says how much.
EQ: W diss ≈ ∫ λ̇ μ g μν λ̇ ν dt ≥ L²/τ
Any protocol that moves a system through its control space dissipates, and in the slow regime the dissipation is the path’s energy in a metric fixed by the system’s relaxation. By Cauchy–Schwarz that is at least the squared length over the duration. Slower is cheaper but never free, the cheapest protocol runs at constant speed, and the price is fixed by geometry rather than by the drive. Rigidity is not only a shape; it is a bill.
CLOSED: The identification of g with the transport metric of the occupied subspace is the atlas’s; here g is the friction of a dragged trap.
REF: paper — · plate L1/L7 · method exact linear dynamics · prior source P. Salamon, R. S. Berry, Phys. Rev. Lett. 51 (1983) 1127, doi:10.1103/PhysRevLett.51.1127 D. A. Sivak, G. E. Crooks, Phys. Rev. Lett. 108 (2012) 190602, doi:10.1103/PhysRevLett.108.190602 · status (audit) imported — the card itself names it as the source’s · in the card’s own words Closed when The identification of g with the transport metric of the occupied subspace is the atlas’s;

## B28 · L1 → L1 · theorem

SAY: It does not need pure states.
EQ: Q SLD ij = ¼Tr(ρL i L j ) = ¼F ij − (i/8)Tr(ρ[L i , L j ])
Replace the tangent variations by symmetric logarithmic derivatives and the whole construction returns intact: the real part is the Bures–Fisher metric, the imaginary part the Uhlmann curvature. It is still a Gram matrix, so the same bound holds. Nothing in this stratum requires a closed system, which is why noisy realizations are allowed.
CLOSED: At rank changes the SLD can fail to exist; B112 says when.
REF: paper — · plate L1 · method SLD solved in the eigenbasis · prior source D. Bures, Trans. Amer. Math. Soc. 135 (1969) 199–212, doi:10.1090/S0002-9947-1969-0236719-2 A. Uhlmann, Rep. Math. Phys. 9 (1976) 273–279, doi:10.1016/0034-4877(76)90060-4 · status (audit) own discovery; the same result is known and was rediscovered — source named

## B29 · L2 → L6 · theorem

SAY: The coefficients meet the classical ones.
EQ: Tr e −tΔ ∼ Σ k a k t (k−d)/2
When the baseline operator degenerates to the Laplace–Beltrami operator, the coefficients derived on the operator side converge to the classical heat-kernel coefficients. The framework does not replace the classical expansion; it contains it, and the check that it does is the reason the operator-first route is allowed to claim the same territory. What is checked here is the classical target on a curved surface.
CLOSED: The reduction of the operator-derived coefficients is the source’s theorem; the classical coefficients are verified here.
REF: paper — · plate L2/L6 · method exact spectrum · prior source R. T. Seeley, Proc. Sympos. Pure Math. 10 (1967) 288–307, doi:10.1090/pspum/010/0237943 B. S. DeWitt, Dynamical Theory of Groups and Fields , Gordon & Breach (1965) — book, no DOI · status (audit) imported — the card itself names it as the source’s · in the card’s own words When the baseline operator degenerates to the Laplace–Beltrami operator, the coefficients derived on the operator side converge to the classical heat-kernel coefficients. The framework does not replace the classical expansion; What is checked here is the classical target on a curved surface. Closed when The reduction of the operator-derived coefficients is the source’s theorem; the classical coeff

## B30 · L3 → L3 · theorem

SAY: Refraction is kinematics, not force.
EQ: R₁ sin²θ₁ = R₂ sin²θ₂
Crossing an interface where the stiffness changes, the path bends by the squared-sine law, and no force appears anywhere in the derivation. At a collision hypersurface the stiffness goes block-triangular and the component of motion normal to the wall falls as the inverse root of the squeeze eigenvalue. The geometry is doing the work.
CLOSED: Past the critical angle the law has no real solution and the path is returned (B39).
REF: Four-Body Problem · UPG v3.2 · Four-Body Problem Theorem 2 · UPG v3.2 Proposition 6.2 · Light Ed. 7.2 Proposition 5.3 · ODE integration

## B31 · L1 → L1 · theorem

SAY: Change has only one place to go.
EQ: F(W, Π) = ΠW(1 − Π) + (1 − Π)WΠ
When something restructures a system, the part that matters is trace-free and lives entirely between the occupied subspace and its complement, never inside either. It vanishes exactly when the change commutes with what is occupied. Transport stays where it was or it crosses, and there is no third option.
CLOSED: For an oblique projector the two blocks are no longer orthogonal and the norm identity fails.
REF: Gravity Ledger Ed. 6 · Gravity Ledger Ed. 6 Theorem 5 · random trials

## B32 · L1 → L2 · theorem

SAY: The two-band case sits hard against the bound.
EQ: |Ω| = 2√det g
For a two-band operator the bound is not merely satisfied but saturated at every point, because the unit vector’s derivatives are orthogonal to it and the triple product collapses to a norm. Every drop of capacity is spent on curvature, with nothing held back. The smallest closed system has no geometric slack at all.
CLOSED: Three or more bands generically leave slack; symmetry can still force equality (B60).
REF: paper — · plate L1 · method random families · prior source — · status (audit) own discovery — nothing earlier known to me

## B33 · L1 → L7 · measured

SAY: It returns a measured topological number.
EQ: C = (1/4π) ∫ n̂ · (∂ x n̂ × ∂ y n̂) d²q
Run on someone else’s published condensate band, the winding currency returns the measured Chern number to three digits. Nothing was fitted: the spin textures are the data and the integral is the framework. What is rebuilt here is the instrument, on a model texture whose answer is known.
CLOSED: The −0.99931 is the source’s, on data not reproduced here.
REF: paper — · plate L1/L7 · method grid convergence; plaquette count · prior source an unnamed tomography paper · status (audit) imported — the card itself names it as the source’s · in the card’s own words Closed when The −0.99931 is the source’s, on data not reproduced here.

## B34 · L3 → L6 · derived

SAY: A shape space carries a state-space metric.
EQ: d B (ψ, φ) = arccos|⟨ψ|φ⟩| = ½Θ
Reduce the equal-mass problem and what remains carries the trace-one Bures–Wasserstein geometry: the metric of a state space, not of a Hilbert space of the same dimension. On the solvable two-level case the Bures distance is exactly half the Bloch angle, which is the Kendall sphere of radius one half.
CLOSED: The radius-½ check is a control on the solvable two-level case, not a verification of the four-body identification.
REF: Four-Body Problem · Four-Body Problem Theorem 1 · Ladder v4 Corollary 2.5 · random states

## B35 · L3 → L5 · measured

SAY: Phase crosses what amplitude cannot.
EQ: Tr Π blk = 2 exactly while ‖Π b ‖ diverges
Crossing a rigidity wall the individual eigenprojectors diverge and amplitude dies, while the block projector holds its trace exactly and the contour ledger evaluates cleanly at the defective point. Along the figure-eight three-body orbit the metric collapses at every syzygy, while the contour count stays at 2 and the ledger stays exact.
CLOSED: If the contour also encloses the branch point of the logarithm, the ledger fails, for exactly that reason.
REF: Paper XI v21 · Three-Body v3 · Paper XI v21 Propositions 6–7 · Three-Body v3 Theorem 10 · contour quadrature on an integrated orbit

## B36 · L3 → L3 · theorem

SAY: One fold, read three ways.
EQ: ds² = dw₃²/(4w₃) = dσ₃²
In the Gram coordinate the coplanar wall of four-body shape space looks like three failures at once: a metric coefficient that diverges, curvature that seems to, and a Jordan block. In the signed amplitude σ₃ = ±√w₃ all three are one fold. The wall lies at finite distance, the curvature stays finite, and the block is a plain double point on the oriented cover, where a tetrahedron meets its mirror image.
CLOSED: At the collinear stratum w₂ = w₃ = 0, where rotations about the common line act trivially: a genuine singular stratum.
REF: Black Hole v8.4 · §2 Theorems 1–2, §3 Theorems 6–8 · BH-WALL-CHECK-01, BH-LIFT-05; curvature by an independent 90-digit run

## B37 · L4 → L7 · theorem

SAY: A finite count makes it finite.
EQ: N ∼ (M P R)² ⇒ master operator in the trace class
Replace the continuum limit by a finite-rank projection bounded by a holographic count of channels and the master operator is trace class, so the vacuum sum converges instead of diverging. The smallness is not tuned. With the channel count set by the Hubble radius in Planck units, its inverse is the familiar 10⁻¹²² of the cosmological constant.
CLOSED: The identification of the result with Λ is a hypothesis of the source; the trace-class statement is elementary.
REF: FOFT v2 · FOFT v2 §10, Theorem 10.4 · arithmetic

## B38 · L2 → L7 · theorem

SAY: Stress relaxes without touching the spectrum.
EQ: K̇ = −2[[K, K † ], K] = [K, 2C]
The commutator flow descends on the stress functional and is isospectral in Lax form: the eigenvalues are frozen while the operator relaxes to a normal one carrying them. It does not run to a multiple of the identity; that is the equilibrium only when the conserved spectrum is already degenerate. Total stress dissipated equals the initial departure from normality exactly.
CLOSED: The isospectrality is exact; convergence to a normal limit is the generic case, cited.
REF: FOFT v2 · FOFT v2 Theorem 8.1, Corollary 8.3 · ODE integration

## B39 · L3 → L7 · theorem

SAY: Past the critical angle nothing gets through.
EQ: θ crit = arcsin√(1/κ) · θ₂ = π/2 + i arccosh(√κ sin θ₁)
Above the critical angle the refraction law asks for a squared sine greater than one, so the transmitted angle goes complex, the normal momentum turns imaginary and transmission decays into the interface. The path is returned whole to the loaded side. Integrated directly: stiffness falling four to one, incidence forty-five degrees against a critical thirty, the path turns inside the layer and exits at forty-five degrees.
CLOSED: Below the critical angle the path crosses (B30); for a wave, a thin layer allows tunnelling with the decay shown.
REF: FOFT v2 · FOFT v2 Theorem 12.1 · Directional Transport Geometry Theorem 16 · ODE integration

## B40 · L3 → L7 · measured

SAY: A prediction placed on the resolution floor.
EQ: λ/d = 13.96 and quench between 30° and 32.5°
The fastest-growing mode fixes the wavelength at fourteen half-widths, so the observed 65 km wavelength puts the lane width at 9 to 19 km, below what the instrument resolves. The same lane, with its field tilted into the shear, stops growing between 30° and 32.5°. That inclination curve is untested: binning the observed vortices by local field angle would test it in one pass.
CLOSED: Two-dimensional slice at one wavenumber; the quench angle moves with v A .
REF: Suns v1.5 · Suns v1.5 §2–3 · independent lane rebuild

## B41 · L2 → L7 · measured

SAY: A wave born at a defective collision.
EQ: α₀* = 3.8717, κ√δ → 1.853
Two real branches collide and an oscillatory pair is born. Not at the instability onset, which is steady and lies elsewhere, but at a genuine exceptional point. The eigenvector condition number follows the square-root law across a sixty-four-fold range, and the shifted contour ledger, gated by an enclosed-count integral reading exactly two, stays exact straight through the collision.
CLOSED: The wave is born damped; steady onset is at α₀ = 12.70.
REF: Suns v1.5 · Suns v1.5 §5 (BH-DYNAMO-01) · independent rebuild

## B42 · L2 → L3 · theorem

SAY: Interlacing keeps the interior real.
EQ: t (k) < λ k < t (k+1) ⇒ σ(A) ⊂ ℝ on the regular stratum
The secular roots interlace the entries of T, one in each gap, so the spectrum stays real throughout the regular interior even though the operator is plainly non-normal. Defectiveness cannot occur there; it is confined to the boundary divisor, which is why walls are rare and the interior is safe to compute in.
CLOSED: On the divisor some g i → 0 and the interlacing pins break (B86).
REF: Ladder v4 · Ladder v4 Theorems 5.6, 6.1, 6.2 · random matrices

## B43 · L6 → L1 · theorem

SAY: The last metric choice is removed.
EQ: tr A(H) = (2 − c) tr(TH) ⇒ c = 2 forced
The operator keeps the traceless tangent space only for one value of its coefficient, so that value is forced rather than chosen. It is built from the matrix product and trace alone, so its spectrum is the same in any basis. And on the cone of positive matrices the cubic form of the volume potential is exactly twice the connection: the cubic form becomes the connection rather than an addition to it.
CLOSED: The choice of T itself is fixed only by the canonical closure T = G; any other T needs its own derivation.
REF: Ladder v4 · Ladder v4 Lemma 5.2, Proposition 5.5, Theorems 11.2, 11.8 · sympy, basis change

## B44 · L2 → L2 · theorem

SAY: Five keeps the sectors apart; the small block drives the large one.
EQ: e tA | V = e tJ ⇒ max t ‖e tA ‖ ≥ max t ‖e tJ ‖
Five coordinates are what it takes to hold two shape modes, two shear modes and one interface mode apart; that count is a choice of profile, not a lower bound for the mechanism. A four-coordinate family carries the same block. What is forced is the lift: a defective two-by-two interface block sitting on an invariant subspace passes its transient growth to the whole operator, so the small block genuinely drives the large one.
CLOSED: Five dimensions are sufficient for the chosen 2 + 2 + 1 profile, not necessary for transient growth.
REF: Filament Operator rev. 4 · Filament Operator rev. 4 §2, Remark 2.2 · matrix exponential

## B45 · L1 → L6 · theorem

SAY: Curvature over a provably flat connection.
EQ: Σ b F b = 0 exactly
The spectral sub-bundles carry genuine curvature over an ambient connection that is flat, and it can be computed in closed form with neither an eigenvector derivative nor a gauge fixing: every quantity is built from polynomials in the operator. The band curvatures obey an exact sum rule, and the two outer amplitudes are equal and opposite, which is what makes the sum vanish rather than merely appear to.
CLOSED: The source’s amplitude A = −5√2/16 belongs to its own family; here the family is a spin-1 in a field.
REF: paper — · plate L1/L6 · method projector polynomials · prior source — · status (audit) imported — the card itself names it as the source’s · in the card’s own words Closed when The source’s amplitude A = −5√2/16 belongs to its own family;

## B46 · L1 → L3 · theorem

SAY: The failure to close is the mechanism.
EQ: (Π + hV)² − (Π + hV) = h²V²
Admissible motion is projection onto the tangent space of the Grassmannian, and projection never closes exactly: a step along the tangent leaves the manifold at second order. The defect is not an error term to discard; it feeds back. Obstruction, refraction and non-normal response are all what that feedback looks like, so one reflective step generates three phenomena that would otherwise need three assumptions.
CLOSED: Retracting back onto the manifold removes the defect at the cost of a normal correction; that correction is the feedback.
REF: paper — · plate L1/L3 · method finite steps · prior source — · status (audit) own discovery — nothing earlier known to me

## B47 · L3 → L7 · measured

SAY: The same operator rebuilds the choreography.
EQ: A intr → figure-eight orbit, five explicit steps
The two-by-two operator responsible for the rigidity divergence at the wall also reconstructs the figure-eight three-body choreography through an explicit five-step Newtonian map. That one object does both jobs is the strongest available evidence that the reduction is not throwing information away.
CLOSED: The five-step reconstruction from A intr is the source’s measurement; what is recomputed here is the orbit it must reproduce.
REF: Three-Body v3 · Three-Body v3 Proposition 18, Theorem 10 · ODE integration

## B48 · L3 → L2 · derived

SAY: The seam is a Schur complement.
EQ: det M = det D · det(A − BD⁻¹C)
Coupling two sectors across an interface is governed by a Schur complement. The determinant identity is textbook and cited as such. What carries our hypotheses is the claim that the interface operator takes this block form: then the seam retains loading from both sides through their inverses, and the bulge height and the resolvent bound follow.
CLOSED: The physical identification of an interface with this block form is the hypothesis, not a theorem.
REF: What Transport Keeps · UPG v3.2 · What Transport Keeps Proposition 10 · UPG v3.2 Theorem 4.3 · random blocks, finite differences

## B49 · L5 → L5 · conjecture

SAY: One locus, three names.
EQ: det Hess(potential) = adjoint torsion
A degenerate Hessian on the deformation variety, a pole of the adjoint torsion and a branch point of the character curve are three descriptions of the same locus. The identity is a standing conjecture, checked numerically far into the knot tables and proved for the two-bridge family computed on here, so it is cited as input rather than claimed. What is computed is the coincidence for the figure-eight.
CLOSED: The general identity is the cited conjecture; only the figure-eight factorization is checked here.
REF: paper — · plate L5 · method symbolic discriminant · prior source T. Dimofte, S. Garoufalidis, Geom. Topol. 17 (2013) 1253–1315, doi:10.2140/gt.2013.17.1253 — corrected : an earlier entry here cited their CNTP 12 (2018) Quantum modularity paper, which contains no Reidemeister torsion; T. Ohtsuki, Y. Takata, Geom. Topol. 19 (2015) 853–952, doi:10.2140/gt.2015.19.853; S. Garoufalidis, S. Yoon, arXiv:2411.03801 (2024) — proves the conjecture for hyperbolic 2-bridge knots , which is what the card’s “proved for the two-bridge family” refers to · status (audit) own discovery; the same result is known and was rediscovered — source named · in the card’s own words only the figure-eight factorization is checked here.

## B50 · L5 → L6 · measured

SAY: Which factor stops the arc sets the class.
EQ: τ = 2/√((t + 1/t + 1)(t + 1/t − 3))
The figure-eight’s adjoint torsion factors in two. When the Alexander part has a zero on the circle, the unitary arc runs to the abelian locus and terminates on the line β = 0. When it cannot, another factor stops the arc early, at a branch point off the line, and the arc never reaches the lattice line.
CLOSED: The two-factor form is the figure-eight’s; for other knots the branch factor is the discriminant of the Riley polynomial.
REF: paper — · plate L5/L6 · method SU(2) arcs, 4000 to 16000 points · prior source — · status (audit) own discovery — nothing earlier known to me

## B51 · L5 → L5 · theorem

SAY: The whole classification is one comparison.
EQ: at⁴ + bt³ + ct² + bt + a ↦ au² + bu + (c − 2a), u = t + 1/t
Reciprocal symmetry collapses the Alexander polynomial to a polynomial in u = t + 1/t of half the degree, and a root lies on the unit circle exactly when that reduction has a real root among the cosines. For the quadratic case this is one integer comparison of coefficients. It is the same unitarity condition that locates the arc in the first place, arriving for the third time, and it predicts which arcs reach the line before any arc is computed.
CLOSED: Holds for any reciprocal polynomial; for two-bridge knots it also decides whether the arc reaches β = 0.
REF: paper — · plate L5 · method reduction, roots and arcs agree 11/11 · prior source — · status (audit) own discovery — nothing earlier known to me

## B52 · L5 → L5 · measured

SAY: The endpoint decides, not the size.
EQ: class ⟺ an arc end on β = 0
What separates the two classes is where the unitary arc terminates: on the line β = 0, or only off it. That criterion is exact and follows from B51. The source reported that gap sizes overlap between the classes, so that a size threshold misclassifies; in this rebuild’s coordinates they do not overlap, though the margin is modest, and the overlap is entered as the source’s.
CLOSED: Gap sizes depend on the coordinate normalization; the endpoint criterion does not.
REF: paper — · plate L5 · method SU(2) arcs, 11 knots · prior source an unnamed source ("gap overlap") · status (audit) imported — the card itself names it as the source’s · in the card’s own words in this rebuild’s coordinates they do not overlap, though the margin is modest, and the overlap is entered as the source’s.

## B53 · L5 → L6 · conjecture

SAY: Two curves, one source.
EQ: J N → 1/Δ K (Melvin–Morton) and A(L, M) (AJ)
The polynomial whose roots decide the census class and the curve the arc lives on are not independent facts about a knot. Both are limits of one quantum invariant whose family parameter is colour: the leading asymptotic line returns the Alexander polynomial, and the classical limit of its recursion returns the holonomy curve. This stratum has been computing two shadows of one object.
CLOSED: MMR is a theorem; AJ is proved for many two-bridge knots and conjectured in general.
REF: paper — · plate L5/L6 · method 40-digit sums; A-polynomial residual · prior source S. Garoufalidis, T. T. Q. Le, Geom. Topol. 9 (2005) 1253–1295, doi:10.2140/gt.2005.9.1253 · status (audit) own discovery; the same result is known and was rediscovered — source named · in the card’s own words Both are limits of one quantum invariant whose family parameter is colour: the leading asymptotic line returns the Alexander polynomial, and the classical limit of its recursion returns the holonomy curve.

## B54 · L1 → L2 · measured

SAY: Three ways for the bound to fail, and they are nested.
EQ: 4 det g = |Ω|² · det g = 0 · coalescence
While the determinant stays positive the curvature can overrun it: the licence has lapsed but a metric remains. Past a further threshold the determinant crosses zero and the object is no longer a metric at all, and the bound fails with no curvature involved. Eigenvalue coalescence is a third event again, and in the family drawn here it never happens.
CLOSED: The nesting of the first two is forced; where the exceptional points sit depends on the family.
REF: paper — · plate L1 · method closed form and finite differences · prior source — · status (audit) own discovery — test gate moved to the witness

## B55 · L1 → L3 · theorem

SAY: Where the geometry fails is a wall of its own.
EQ: det g = (1/16) Re(1/s)[Re(1/s) − k² Re(1/s²)]
The set where the metric determinant vanishes is a wall in its own right, with two sides, and it is not where the spectrum degenerates. In this family the eigenvalues never meet, yet the metric vanishes on three circles. Between them the signature of g runs (−,−), (−,+), (+,+), (−,+): only one annulus carries a metric that deserves the name.
CLOSED: det g > 0 certifies nothing by itself: in the core both eigenvalues of g are negative.
REF: paper — · plate L1 · method closed form vs numerics · prior source — · status (audit) own discovery — test gate moved to the witness

## B56 · L1 → L3 · theorem

SAY: A curve and a point do not meet.
EQ: det g = 0: one real equation · coalescence: two
In two real parameters the vanishing of the determinant is a single equation and cuts a curve, while an eigenvalue coalescence is two equations and cuts isolated points. They do not generically intersect. Only the geometric locus has two sides, which is what wall was always reaching for, and it is codimension one only once the form can go indefinite, which a Hermitian system cannot do.
CLOSED: A Hermitian metric is semidefinite, so det g = 0 is touched, not crossed, and there is no two-sided wall (B90).
REF: paper — · plate L1 · method grid scan · prior source — · status (audit) own discovery — test gate moved to the witness

## B57 · L1 → L1 · theorem

SAY: Zero length, and still moving.
EQ: g(t, t) = 0 while ∂ t Π ≠ 0
A third class of stratum appears the moment the projector stops being self-adjoint. In the Hermitian case zero length forces the projector to be frozen, because the metric is half its squared derivative. Biorthogonally that identity is void, and a direction can have no length while the state moves steadily along it.
CLOSED: On the inner and outer walls of B55 the kernel is transverse instead: those are folds, not null strata.
REF: paper — · plate L1 · method finite differences · prior source — · status (audit) own discovery — test gate moved to the witness

## B58 · L3 → L7 · conjecture

SAY: A collective cone exceeds its parts.
EQ: O(A ∪ Σ B) = O(A) + O(B) + Σ k log(1 − μ k ) ≤ O(A) + O(B)
Because joining is subadditive, a composite carries less obstruction than its parts held apart, and the obstruction that cancels at the seam is obstruction that no longer narrows anything. The composite therefore has more admissible room than the pieces it was assembled from: an operator statement of a collective doing what none of its parts could.
CLOSED: Subadditivity is a theorem; the step from less obstruction to a larger admissible cone is the conjecture.
REF: UPG v3.2 · UPG v3.2 Theorem 4.3 · random gluings

## B59 · L3 → L3 · reading

SAY: Two cones, deliberately not identified.
EQ: goal scope ≠ admissible continuation
The scope of goals a system can pursue and the set of continuations a transport may take are both cones, and both concern what is reachable. They are not the same object and are kept apart on purpose. If a relation between them exists it must arrive as a crossing with stated hypotheses, never as a word that happens to fit. Even two cones drawn from one interface are different sets.
CLOSED: This is a rule of the atlas, graded as a reading.
REF: paper — · plate L3 · method set comparison · prior source — · status (audit) own discovery — nothing earlier known to me

## B60 · L1 → L1 · theorem

SAY: Saturation flags a hidden rank-one structure.
EQ: k(n − k) = 1 ⇒ |Ω|² = 4 det g (converse false)
The bound is tight exactly when the two projected tangent vectors are complex-parallel. When the tangent space is a single complex line that is automatic, so every two-level system saturates. The converse fails: a chiral three-band kagome model at flux π/2 per triangle saturates across the whole zone with curvature present. Saturation diagnoses rank-one structure, not a count of levels.
CLOSED: The forward statement needs the tangent space to be one complex line; at a special symmetry point equality can occur without it.
REF: paper — · plate L1 · method zone scan, finite differences · prior source — · status (audit) own discovery — test gate moved to the witness

## B61 · L0 → L6 · theorem

SAY: Size and mass cannot scale the same way.
EQ: a₀ = ħ/(αmc)
The scale dictionary is not a free list. Two of its entries are locked to each other by one dimensionless constant, and that constant is among the most tightly measured numbers in physics. Any scheme asserting that length and mass scale the same way is asserting that ħ or α moves. This is the calibration station reaching the scale layer: no absolute reference of size, but the dictionary implementing it has one rigid rod in it.
CLOSED: Exact within nonrelativistic quantum mechanics; relativistic and recoil corrections are parts per million.
REF: paper — · plate L0/L6 · method arithmetic · prior source E. Tiesinga, P. J. Mohr, D. B. Newell, B. N. Taylor, Rev. Mod. Phys. 93 (2021) 025010, doi:10.1103/RevModPhys.93.025010 · status (audit) own discovery; the same result is known and was rediscovered — source named

## B62 · L0 → L7 · conjecture

SAY: The station travels twice.
EQ: partial corr(compactness, surface density | mass) ≈ 1
The same structure the screening measurement found turns up in a field with no operators in it, found by someone else. After mass control two candidate galaxy parameters carry statistically indistinguishable information, so the data cannot say which one it is seeing. One regime keeps information, gas-dominated low-acceleration disks, so the source reads this as a floor with a door in it rather than a null.
CLOSED: The galaxy numbers are the source’s; what is computed is the mechanism on synthetic galaxies.
REF: paper — · plate L0/L7 · method synthetic mechanism · prior source an unnamed galaxy scaling study · status (audit) imported — the card itself names it as the source’s · in the card’s own words Closed when The galaxy numbers are the source’s;

## B63 · L6 → L7 · reading

SAY: A rescaling can only be seen as a running.
EQ: A = (c/π²) log(ξ/a) log(1/ε)
A global rescaling leaves every dimensionless observable untouched, which is the lemma, so it has no power-law channel to appear in. If a units-rescaling theory has content, the content is logarithmic. Entered as a reading rather than a result: the atlas’s logarithm is an entanglement census and not a coupling constant, so what transfers is the shape and not the coefficient.
CLOSED: The transfer to a units-rescaling cosmology is a reading.
REF: paper — · plate L6/L7 · method free-fermion spectra · prior source — · status (audit) own discovery — nothing earlier known to me

## B64 · L2 → L2 · theorem

SAY: One operator, five names.
EQ: [C, Cᵀ] = −2[S, K] ⇒ Φ = ½‖[C, Cᵀ]‖² = 2‖[S, K]‖² = sin²θ
Departure from normality, the stress functional, and the principal angle between the transport’s image and coimage are one measurement carried under several names. Writing the matrix as a symmetric plus a skew part makes the chain two lines. For the continued-fraction transports of the calibration the same angle also reads the value, which is the fifth name.
CLOSED: The value reading K = tan θ uses the calibration’s normalization of continued-fraction transports; the other links are general.
REF: Projector calibration · Projector calibration §8, Fact 3 · random matrices, rank-one sweep

## B65 · L2 → L1 · theorem

SAY: Two diagnostics, not two views.
EQ: R(z) = (zI − A)⁻¹ · Π = (1/2πi)∮ Γ (zI − A)⁻¹dz
One operator, two questions. The resolvent asks how sensitive the operator is; the contour projector asks what stays stable. They are not two views of one number: a scaled shift has an enormous resolvent and a trivial projector, while a close pair has a modest resolvent on the outer circle and a huge split projector. High sensitivity with low persistence reads as fragile and the reverse as robust, and that reading is guidance, not a theorem.
CLOSED: Neither number bounds the other in general; the quadrant reading is interpretive.
REF: paper — · plate L2 · method contour quadrature, resolvent norms · prior source — · status (audit) own discovery — nothing earlier known to me

## B66 · L3 → L1 · theorem

SAY: The wall is branched, and squareness is why.
EQ: det G = (det X)² · D = {det G = 0} = {det X = 0}
Most walls in this atlas are places where rank drops; this one also has two sheets. Because the Gram invariant is the square of the determinant, the sign of det X survives as a covering datum. For three bodies in the plane the cover is a sphere of radius one half, with the signed area as the third coordinate and the collinear configurations as the equator. It works because the body count is one more than the dimension.
CLOSED: For N ≠ d + 1 the Gram invariant is not a square of anything and the cover does not exist in this form.
REF: Ladder v4 · Ladder v4 Theorem 2.4, Corollary 2.5 · random configurations

## B67 · L1 → L5 · theorem

SAY: A record that is a group element.
EQ: closed loop in Σ ⇒ open lift in P, the gap ∈ SO(d)
Every other memory on these sheets is an integer or a phase. This one is neither: carry a closed curve of shapes and lift it with zero angular momentum, and the lift fails to close by an element of the rotation group. For small loops the rotation grows with the area enclosed. The transport operator does not notice, because it lives on the base and the connection lives on the total space.
CLOSED: On isotropy strata (collinear configurations in three dimensions) the lift is obstructed and the connection is undefined.
REF: paper Four-Body Problem Thm 1 · plate L1/L5 · method numerical lift · prior source — · status (audit) own discovery, cross-referenced to another of my papers

## B68 · L2 → L5 · theorem

SAY: Paired spectrum is where the integers come from.
EQ: λ ∈ spec(D) ⇒ −λ ∈ spec(D)
A chiral root operator has a spectrum symmetric about zero, and every integer the framework spends is a way of counting that symmetry: the index counts what the pairing cannot pair, the signature counts the imbalance on a circle, and the winding counts how the pairing turns as a parameter is carried around. Take the pairing away and none of the three is defined.
CLOSED: The finite ledger needs the spectral density only through symmetric functionals.
REF: paper — · plate L2/L5 · method random block; SSH chain · prior source — · status (audit) own discovery — nothing earlier known to me

## B69 · L2 → L0 · measured

SAY: A gap predicts a rate, and picks the route.
EQ: digits per step = −log₁₀|λ₂/λ₁| of the limiting step
One three-by-three eigenvalue computation on the limiting step operator predicts how fast a product transport collapses to rank one, without running it. In the source, scored over forty-two directions at a cost proxy of one matrix multiply per step, the ranking returned blind the trajectory the source problem itself chose as optimal. The cost proxy ignores coefficient growth, and the prediction is of rank-one collapse rather than of direction convergence, which are different quantities.
CLOSED: The 42-direction ranking is the source’s.
REF: paper — · plate L2/L0 · method high-precision products · prior source — · status (audit) imported — the card itself names it as the source’s · in the card’s own words Closed when The 42-direction ranking is the source’s.

## B70 · L1 → L2 · theorem

SAY: Two null-space questions, and confusing them costs a programme.
EQ: kernel along the locus vs kernel across it · diabolical gap ∼ r vs exceptional gap ∼ √r
When something degenerates there are two different questions and one word for both. For a metric: does the kernel point along the degenerate locus, so the projector is constant there and the locus is a coordinate pole; or across it, so the locus is a genuine stratum. For an operator: does the kernel keep its dimension, a diabolical point with a gap linear in the distance, or collapse, an exceptional point with a gap going as the square root.
CLOSED: Higher-order tangencies give other exponents (B90); the two shown are the generic ones.
REF: paper — · plate L1 · method exponent fits · prior source — · status (audit) own discovery — nothing earlier known to me

## B71 · L1 → L5 · measured

SAY: Distance is blind to orientation; holonomy is not.
EQ: √det g = |Ω|/2 (two bands)
The two-band identity ties the metric determinant to the size of the curvature, never its sign. On the two sides of a locus where the curvature vanishes, det g reads nearly the same and is useless for telling which side you are on, while the curvature flips. That is why a phase keeps tracing after the vectors are gone, and why what a surface leaves behind is a holonomy rather than a length.
CLOSED: With more bands the identity becomes an inequality and det g carries some independent information.
REF: paper — · plate L1 · method finite differences along a line · prior source — · status (audit) own discovery — nothing earlier known to me

## B72 · L2 → L1 · theorem

SAY: The gap is a stiffness.
EQ: dΣ ↦ dΠ, singular values 1/|λ in − λ out |
The map from a perturbation of the operator to the resulting rotation of the projector is linear, and its singular values are the reciprocal gaps between what is inside the block and what is outside. Each appears twice and everything else is exactly zero. Read as mechanics: the perturbation is a load, the rotation the deformation, the gap the modulus.
CLOSED: As a gap closes its compliance diverges; at an exceptional point the map is no longer linear (B70).
REF: paper — · plate L2 · method finite-difference Jacobian · prior source C. Davis, W. M. Kahan, SIAM J. Numer. Anal. 7 (1970) 1–46, doi:10.1137/0707001 · status (audit) own discovery; the same result is known and was rediscovered — source named

## B73 · L2 → L1 · theorem

SAY: An exponent derived, not fitted.
EQ: ⟨L|R⟩ ∼ gap ⇒ K ∼ gap⁻², F ∼ gap⁻³
At a square-root collision the biorthogonal overlap closes like the gap, so the Petermann factor diverges as the inverse square of the gap. The curvature counted naively would carry four powers; the antisymmetry of the sum-over-states numerator removes one, leaving three. The decomposition turns a fitted number into a derivation with named parts.
CLOSED: A higher-order exceptional point changes the counting.
REF: Paper XI v21 · What Transport Keeps · Paper XI v21 Theorem 3, Lemma 1, Proposition 5 · closed-form curvature, slope fits

## B74 · L3 → L3 · theorem

SAY: A degenerate stratum repels.
EQ: g ∥ sin²θ = C and sin²θ ≤ 1 ⇒ g ∥ ≥ C
The conserved quantity of the refraction law does the work by itself. Since the squared sine cannot exceed one, a path can only enter regions where the metric component along the interface is at least the conserved value. A path aimed at a stratum where that component falls has to turn before it arrives; only an exactly normal path reaches the degeneracy.
CLOSED: If the kernel of g is transverse rather than tangent, the stratum is a fold and the argument changes (B57, B179).
REF: IQGT v7.3.1 · IQGT v7.3.1 Propositions 8.1, 8.3 · ODE integration

## B75 · L2 → L5 · theorem

SAY: The middle of an ordered spectrum cancels.
EQ: extremal: partners on one side, terms add · middle: partners on both sides, terms cancel
In a sum over pairs indexed by an ordered spectrum, an extremal element has every partner on one side and its contributions accumulate; a middle element has partners on both sides and theirs cancel. That is why a middle band can decay a power faster than its neighbours while being made of terms an order larger. The bookkeeping is the tennis-racket theorem’s, with eigenvalues in place of moments of inertia.
CLOSED: The cancellation is leading-order; the size of what remains depends on the weights.
REF: paper — · plate L2 · method exact sums (named an internal "tripartite sheet"; no prior source) · prior source — · status (audit) own discovery — nothing earlier known to me

## B76 · L3 → L4 · conjecture

SAY: A degenerate point is a count in hiding.
EQ: 24 > (n − 1)² = 16 at n = 5
An external result of 2026: the long-standing bound on non-degenerate critical points of the potential of n sources fails already at five, by a mechanism this atlas uses everywhere. A degenerate equilibrium is not one feature: perturb it and it unfolds into a bounded family that persists, so the counts before and after are different numbers. A feature destroyed by a small perturbation is measure zero; a feature created by one was there, folded up.
CLOSED: The 24 > 16 counterexample is the cited external result; what is computed here is the unfolding mechanism.
REF: paper — · plate L3/L4 · method Newton search with Hessian check · prior source a 2026 counterexample to the Maxwell bound · status (audit) own discovery; an earlier source is named but not identified

## B77 · L4 → L6 · conjecture

SAY: The dictionary’s extremal limit is a packing number.
EQ: sin²θ ≥ ε with θ = 60° ⇒ ε = ¾
The census asks how many directions stay distinguishable at a threshold and answers with a depth, dimension-free. Fix the threshold at three quarters and the same question becomes extremal: the largest set of directions pairwise at sixty degrees or more, the kissing number, which is dimension-specific and open in most dimensions. The atlas’s capacity results are safe because they are threshold statements; sharpening one into an exact maximum would rest on records still being moved.
CLOSED: Kissing numbers are known exactly only in a few dimensions; the dimension-11 record is cited.
REF: paper — · plate L4/L6 · method explicit configurations · prior source "kissing records" (unnamed table) · status (audit) own discovery; an earlier source is named but not identified

## B78 · L2 → L1 · theorem

SAY: One contour, any function, no eigenvectors.
EQ: f(A) = (1/2πi)∮ Γ f(z)(zI − A)⁻¹dz
Take any function holomorphic near the spectrum, integrate it against the resolvent round a contour, and the result is an operator, with no eigenvector formed anywhere. That is why objects built this way survive what eigenvectors do not: a Jordan block inside the contour changes nothing about the integral. The block projector, the ledger and the mean are the same tool at three choices of f.
CLOSED: The contour must stay separated from the rest of the spectrum; as it is squeezed the integral’s conditioning worsens.
REF: Gravity Ledger Ed. 6 · Gravity Ledger Ed. 6 Theorem 13 · trapezoidal contour quadrature

## B79 · L5 → L1 · theorem

SAY: When the vector is unavailable, take the phase.
EQ: (1/2π) Δ arg d(λ) ∈ ℤ, no eigenvector at the collision
At a collision there is no eigenvector to carry, and normalising one is the step that fails. The move is to stop asking for the vector. Build a scalar from the operator that is blind to everything the vector is not, a discriminant, a determinant, the trace of a resolvent, and take the winding of its argument round the loop. It is an integer, it needs no basis, and it is defined where the eigenvector is not.
CLOSED: The integer says how many zeros the loop encloses (with multiplicity); it does not say which eigenvalue is which.
REF: Universal Projector Geometry v3.2 · UPG v3.2 Theorem 4.1 · unwrapped phase

## B80 · L4 → L6 · measured

SAY: The running is measured from two sides.
EQ: dN/dΛ ε = (6/π²) S
The number of resolvable channels rises with the depth of the threshold, and that rate is predicted independently, with no directions in the computation at all, by the region’s entanglement entropy. Counted against predicted on a critical free-fermion interval, the two agree to about one percent. The source measured the same in two cells, to seven and two percent.
CLOSED: The bridge assumes a uniform level density; it is asymptotic in the size of the region.
REF: Price of a Direction v4 · Price of a Direction v4 Lemma B.5 · free-fermion spectra

## B81 · L2 → L1 · theorem

SAY: The transport is flat; the bundle keeps the curvature.
EQ: F b = Σ c≠b [⟨L b |∂ n T|R c ⟩⟨L c |∂ k T|R b ⟩ − (n ↔ k)]/(λ b − λ c )²
A transport can be exactly flat, with every loop closing, while the eigenline bundle of its step operator carries genuine curvature. The curvature comes from a closed form with no eigenvector derivative and no gauge choice, and the bands sum to zero. Since the ambient connection has no curvature to give, the geometry belongs to the bands.
CLOSED: At a collision the individual band curvatures diverge (B73) while the block stays bounded (B35).
REF: Paper XI v21 · Paper XI v21 Proposition 1, Corollary 1 · finite differences, closed form

## B82 · L2 → L2 · derived

SAY: The recessive constant crosses the collision.
EQ: F b = Σ c≠b (ρ b − ρ c )β bc β cb
When one derivative of the transport is the other times an operator commuting with it, each band curvature factors into a rate difference times a gauge-invariant two-cycle. On the Catalan field the three rates have three causes: the dominant one is a closed form in √2, the middle one is forced down a power by the sum rule, and the recessive constant stays bounded straight through the exceptional point, where everything built on an eigenvector diverges.
CLOSED: The three Catalan rates are source measurements on that field; which closed form ρ c (λ c ) takes, and the Stokes cusp, stay open.
REF: Paper XI v21 · Paper XI v21 Propositions 2–4, Theorem 2 · closed form vs factorisation; source constants quoted

## B83 · L0 → L2 · measured

SAY: The frame is part of the instrument.
EQ: same trajectory, same data; only the frame changes
A transport read in a fixed reference frame accumulates apparent error that is smooth, growing and entirely convincing. It is drift of the frame, not of the physics: read in the frame matched to the trajectory, the same run holds to the adiabatic error from end to end. A gauge is an instrument setting. Every other control at L0 is a control on the data; this one is a control on the coordinates the data arrives in.
CLOSED: The source’s 2.7% → 25.8% and 1.7 × 10⁻⁵ are its own run.
REF: paper — · plate L0/L2 · method time-sliced propagation · prior source — · status (audit) imported — the card itself names it as the source’s · in the card’s own words Closed when The source’s 2.7% → 25.8% and 1.7 × 10⁻⁵ are its own run.

## B84 · L2 → L3 · theorem

SAY: Two sectors say what, one says why.
EQ: H N (ε) = A + D₀ + εE
The symmetric part of the operator splits into a transport background and an obstruction sector of symmetric Hessians; together they account for everything the eigenvalues do. The skew sector is neither potential nor transport: it is the generator of non-normality. To first order it leaves every eigenvalue where it was while the departure from normality grows linearly. The generator is skew only to leading order in the gradient; at the next order it acquires a symmetric part and the sectors blend.
CLOSED: The decomposition is exact; the clean separation of roles is asymptotic.
REF: paper — · plate L2 · method slope fits (named an internal "tripartite sheet"; no prior source) · prior source — · status (audit) own discovery — nothing earlier known to me

## B85 · L1 → L1 · theorem

SAY: The real part of a rank-one complex form is never definite.
EQ: det Re(uuᵀ) = −[Im(ū₁u₂)]²
A rank-one complex symmetric matrix does not have a rank-one real part: its real part has determinant minus a square, never positive. This is the bilinear counterpart to B60. Saturation there needs the projected derivatives complex-parallel; degeneracy here needs them real-parallel, which is strictly stronger. A pair of real, parity-clean probes supplies it, which is why such a pair returns exactly zero.
CLOSED: For the sesquilinear form uu † the real part is semidefinite and the statement is different.
REF: Gravity Ledger Ed. 6 · Gravity Ledger Ed. 6 Corollary 11 · sympy, exact

## B86 · L1 → L3 · theorem

SAY: The pairing that pins the geometry shut degenerates on the divisor.
EQ: MᵀB = BM, B = diag(t/g), ‖B‖ = max t i /g i
The symmetrisation of the ladder is a statement about a pairing, not only a similarity: the transport is complex-symmetric under the bilinear form diag(t/g). Reciprocity then pins the probe geometry shut across the regular stratum. And the pairing’s norm diverges exactly where a Gram eigenvalue goes to zero, so it fails on the locus that already carries the Jordan blocks.
CLOSED: On the divisor B ceases to exist, which is where defective collisions can sit (B42).
REF: Ladder v4 · Three-Body v3 · Ladder v4 Theorem 6.5 · Three-Body v3 Theorem 9 · Gravity Ledger Theorem 10 · random matrices

## B87 · L2 → L3 · theorem

SAY: A symmetry that forbids the linear coupling makes the degeneracy quadratic; where it allows it, or is broken, the crossing is conical.
EQ: forbidden: gap ∼ ϑ², holonomy +1 · allowed or broken: gap ∼ r, holonomy −1
At a degenerate point fixed by a symmetry, what decides the order of the crossing is whether that symmetry allows a linear coupling between the degenerate pair and the displacement. On the equal-mass shape sphere the operator is invariant under every rotation about the pole: the traceless part turns twice as fast as the displacement, no linear term survives, and the gap closes quadratically with no Berry phase. A threefold symmetry alone would allow it, as in the Jahn–Teller cone; and unequal masses break the symmetry and leave genuine cones.
CLOSED: The weights must be read from the actual action; naming the group is not enough (Z₃ allows what SO(2) forbids).
REF: Three-Body v3 · Three-Body v3 Theorem 5, Proposition 13, Remark 7 (repaired) · three-body operator rebuilt; equivariance tests

## B88 · L3 → L7 · theorem

SAY: Shape space is a crystal: uniaxial when protected, biaxial when not.
EQ: equal masses: 2 points, one axis · m = (1, 2, 3): 4 points, two axes
The two eigenvalues of the relational operator are two index sheets, so their touchings are optic axes. With equal masses they touch at the poles: one axis meeting the sphere twice, the uniaxial case. Unequal masses split the touching into four isolated conical points on two axes, the biaxial case, confined to the plane of the residual symmetry. At such a point the lower sheet has no single normal: a circle of ray directions, conical refraction in shape space.
CLOSED: Positions depend on how distances are weighted by mass; the uniaxial–biaxial split does not.
REF: Three-Body v3 · Three-Body v3 Propositions 14, 16 · operator rebuilt; minimisation

## B89 · L5 → L7 · theorem

SAY: Reciprocity breaks at first order; conductance can only see it at second.
EQ: ‖S − Sᵀ‖ ∼ b · ΔG/G ∼ b²
Time reversal makes the scattering matrix symmetric; a magnetic field breaks it, since S(b) = Sᵀ(−b). The antisymmetric part then grows linearly in the field. Conductance is a modulus squared protected by Onsager, so it responds only at second order. The two observables see one physical change at different orders, and at weak field the asymmetry carries orders of magnitude more signal.
CLOSED: Two-terminal conductance only; multi-terminal resistances can be odd in the field.
REF: paper — · plate L5/L7 · method scattering calculation · prior source C. Mahaux, H. A. Weidenmüller, Shell-Model Approach to Nuclear Reactions , North-Holland (1969) — book, no DOI · status (audit) own discovery; the same result is known and was rediscovered — source named

## B90 · L1 → L7 · theorem

SAY: The clock exponent says whether a system is open.
EQ: Hermitian → 1 · non-Hermitian → ½
Arc length in the quantum metric is distinguishability, so a direction of zero length is a stopped clock. The exponent with which the clock stops is n/2, where n is the order of the zero. A Hermitian metric is semidefinite and can only touch zero, so generically n = 2 and arc length vanishes linearly; a biorthogonal metric can cross, so n = 1 and it vanishes as a square root. The two generic values are the two horizon lapses, ½ Schwarzschild and 1 extremal [H].
CLOSED: Tuned tangencies give larger exponents; the horizon reading is an analogy, graded H inside a T card.
REF: Gravity Ledger Ed. 6 · Gravity Ledger Ed. 6 Proposition 17 · exponent fits over 2.5 decades

## B91 · L1 → L2 · theorem

SAY: The licence lapses before the metric degenerates.
EQ: Q ⪰ 0 ⟺ g₁₁ ≥ 0 and 4 det g ≥ |Ω|²
The bound of B1 is not a consequence that might fail later; it is exactly the condition for the geometric tensor to be positive. Where non-Hermiticity grows it gives way on its own curve, the licence wall, while the metric is still nondegenerate. Only further on does det g reach zero. Between the two, a metric exists that no longer licenses the curvature it carries.
CLOSED: A two-band family has zero slack and no interval between the walls (B23). The scope is a two-parameter plane; inside a larger perturbation space the restriction to a plane is not the full object.
REF: paper — · plate L1 · method threshold roots, eigenvalue check · prior source — · status (audit) own discovery — test gate moved to the witness

## B92 · L2 → L5 · theorem

SAY: The determinant discards exactly one wrap.
EQ: det R = 1 identically · w = (1/2π)Σ arg λ j ∈ ℤ
For a transport with unit determinant, the summed principal arguments of its eigenvalues are always an integer multiple of 2π, and that integer can change while the determinant stays exactly one. The determinant is the exponential of the trace of a logarithm, and the exponential forgets whole turns. The wrap is the information the determinant throws away.
CLOSED: The integer depends on the branch convention; its changes, not its value, carry the information.
REF: Gravity Ledger Ed. 6 · Gravity Ledger Ed. 6 Proposition 20 · eigenvalue arguments along a path

## B93 · L4 → L5 · conjecture

SAY: A branch condition is not a positivity condition.
EQ: η = #{right of the cut} − #{left of the cut}
The eta invariant counts the spectrum on one side of a cut against the other side. For a non-self-adjoint operator the cut is a choice of ray, and the value does not depend on which ray inside a gap of the spectrum is used. It changes only when the ray sweeps an eigenvalue. That is a statement about branches, not about positivity, and it sits in the phase B92 says the determinant throws away.
CLOSED: For the full zeta-regularised eta of an unbounded operator the finite count is the leading piece; the regularisation is cited, not rebuilt here.
REF: paper — · plate L4/L5 · method argument principle, ray sweep · prior source M. F. Atiyah, V. K. Patodi, I. M. Singer, Math. Proc. Cambridge Philos. Soc. 77 (1975) 43–69 (I), 78 (1975) 405–432 (II), 79 (1976) 71–99 (III) — no DOI checked S. Agmon, Lectures on Exponential Decay of Solutions of Second-Order Elliptic Equations , Princeton Univ. Press (1982), doi:10.1515/9781400853076 · status (audit) own discovery; the same result is known and was rediscovered — source named

## B94 · L5 → L3 · theorem

SAY: A ledger that is Lipschitz in the forgiving metric cannot mark a wall.
EQ: |Δ (1/n) log det η | = C K · d H
Feed a finite permutation representation into the transported package — the Alexander polynomial, the colored Jones tower and the twisted Reidemeister torsion — and every two-bridge knot tested returns a non-unit twisted polynomial. Then perturb: one transposition costs 2/n in normalized Hamming, the map stops being a homomorphism, and only a regularized determinant survives. Its normalized response is exactly proportional to the Hamming cost, with the constant flat in n. A Lipschitz intensive observable falls to zero with the defect, so the estimate that makes the functional well defined on approximate systems is the estimate that stops it obstructing them.
CLOSED: A Lipschitz observable cannot be bounded below while the defect is not — it can never mark a wall.
REF: Sofic trace · COLTOR-GATE-01 · ten two-bridge knots, n = 6 to 96 · η-plateau 1.863×10⁻² unchanged from η = 10⁻² to 10⁻⁵

## B95 · L4 → L5 · theorem

SAY: The threshold profile reads the cycle type.
EQ: C(ε) = Σ j #{ k : sin²(πk/L j ) ≥ ε }
Each moved point of a permutation defect carries one unit displacement, and that is a direction; two directions stay apart at threshold ε when sin²θ ≥ ε. The Gram matrix of the family splits over the cycles, so the number of resolvable directions is fixed by the cycle type and by nothing else — half the demand at every threshold when the cycles are transpositions, running with ε as soon as they are longer.
CLOSED: The profile is blind to placement; the per-cell demand reads placement and is blind to cycle type.
REF: k/3 permutation paper · §5, Theorem 7 and Corollary 9 · n = 96, 24 moved points: twelve transpositions hold 12 at every ε from 0.02 to 0.90; longer cycles swing 12–18 · no two cycle types share a Gram spectrum up to 40 moved points

## B96 · L5 → L7 · reading

SAY: The gap between the rails is the supply.
EQ: out on the phase · back on the count · Δ around the loop
Light is the high-side reference: massless, one speed, no rest frame, so it cannot drift and everything is measured against it. Matter is the low-side return: it has a rest frame, it can be held, and it forms and evaporates. Nothing is measured against one rail alone — the potential exists because the two run at different rates, which is why the ledger lives on the high side and the census on the low. A finite approximation is a completed circuit: out along the phase, through a body that will not survive, back along the count, closing on the reference it started from.
CLOSED: This is a reading: it orders the picture, it does not supply the mechanism.
REF: Sofic trace · the two-rail reading · a reading; no numerical claim

## B97 · L7 → L6 · theorem

SAY: A threshold ratio is a Smith coordinate.
EQ: Γ = (I′ − I)/(I′ + I) = tanh(τ/2)
Move a pair of positive ionization thresholds into the same Cayley coordinate used for impedance mismatch. The coordinate is reversible: it retains the ratio, while a separate anchor retains the energy scale. Its value is a reusable interface between an atomic ladder and a familiar geometric chart.
CLOSED: A point on the chart is not a measured electromagnetic reflection coefficient.
REF: VOTKP v2.9 · §8.1, Theorem 8.1 · elementary algebra

## B98 · L7 → L7 · theorem

SAY: The atom and the film share an addition law.
EQ: u ⊕ v = (u + v)/(1 + uv)
Compose successive positive threshold ratios by adding their logarithms. The film’s front reflection and back-surface echo have the same rational composition law. The real atomic walk carries a hyperbolic distance; the complex optical formula shares its algebraic form. Keeping that distinction makes the bridge usable.
CLOSED: A complex film map needs a conjugate in the denominator before it is a disk isometry.
REF: VOTKP v2.9 · §15.2, Theorem 15.1, Corollaries 15.2–15.3 · optical composition law is prior art · exact composition 0.25 ⊕ 0.50 = 2/3

## B99 · L7 → L3 · theorem

SAY: A shell wall separates into two contributions.
EQ: τ = 2 Δln Z eff − 2 Δln n
Declare a shell assignment and write I = Ry Z eff ²/n². A threshold jump then splits exactly into an index change and an effective-charge change. Compose those parts in the same Cayley law. The split makes shell geometry and screening independently visible without pretending that a threshold alone fixes an orbital.
CLOSED: With inferred Z eff this is a parametrization, not an independent prediction.
REF: VOTKP v2.9 · §8.4 and §15.2 · algebraic decomposition; shell terms 3/5 … 11/61 exact

## B100 · L7 → L3 · theorem

SAY: The echo crosses a circle, not a radius cutoff.
EQ: |r|² > |a|² ⇔ |x − x c | > |x c |
Set a to the front-surface reflection and x to the returning back-surface echo. The sign of the change from bulk reflection is decided by a circle through the origin. Its shape comes from the front surface; the substrate and thickness move the echo. Two echoes of equal size can fall on opposite sides.
CLOSED: A finite detection threshold moves the boundary; the identity is not a measured reflectance law.
REF: VOTKP v2.9 · §6.4, Theorem 6.2, Appendix A.11 · a = ½: R = 49/121 and 1/9 around bulk ¼

## B101 · L7 → L0 · theorem

SAY: The thin end is a shunt with a reference plane.
EQ: y = −ikd(N² − n₀²) + O(d²)
Replace a sufficiently thin homogeneous film by its first-order shunt at the substrate face. Subtract the displacement current of the ambient that the film replaces. The reference plane matters: moving to the film’s top face changes both the phase convention and the subtraction term.
CLOSED: DC conductance or threshold energies do not supply the optical response this needs.
REF: VOTKP v2.9 · §6.4, Theorem 6.3, Appendix A.15 · thin_end.py (symbolic and numerical)

## B102 · L6 → L5 · theorem

SAY: Ratios need an anchor to recover binding.
EQ: I k+1 = I k (1 + Γ k )/(1 − Γ k )
Reverse the peel by retaining one absolute threshold and the ordered ratios. Sum the remaining thresholds to obtain the binding energy of the ion relative to the bare nucleus and free electrons. With a separately specified nuclear mass, this ledger supplies the electronic binding correction to atomic mass.
CLOSED: Threshold reconstruction does not rebuild a wavefunction or optical matrix elements.
REF: VOTKP v2.9 · §§20.1.3–20.1.4 and the reverse-peel records · ladder 1, 2, 4, 8 at Γ = ⅓

## B103 · L4 → L2 · theorem

SAY: Three cumulants recover three transmissions.
EQ: p₁ = c₁ · p₂ = c₁ − c₂
In the independent Bernoulli-channel counting model, the first three normalized cumulants determine the first three power sums. Newton identities turn those sums into a cubic whose roots are the transmission probabilities. Conductance and shot noise leave an ambiguity that the third cumulant removes.
CLOSED: Near-repeated roots make the inversion ill-conditioned; more channels need more cumulants.
REF: VOTKP v2.9 · §5.8 · Newton identities are standard · T = (0.2, 0.5, 0.8): c = (1.5, 0.57, 0), p₃ = 0.645

## B104 · L5 → L0 · theorem

SAY: Silence is certified by finitely many moments.
EQ: B(zI − D)⁻¹C ≡ 0
To certify that a q-dimensional hidden block never transfers a signal between the declared input and output, test its first q matrix moments. Cayley–Hamilton propagates those zeros to every later moment. Checking fewer can miss a delayed response: the finite bound is sharp.
CLOSED: Silence is relative to these input and output maps; it does not say the hidden state is absent.
REF: VOTKP v2.9 · §5.5 · resolvent expansion and Cayley–Hamilton · q = 5 nilpotent shift first speaks at j = 4

## B105 · L1 → L5 · theorem

SAY: Discarded products return as an associator.
EQ: (x ⋆ y) ⋆ z − x ⋆ (y ⋆ z)
Define x ⋆ y = P(xy) in an associative algebra with a linear projection P. The two orders differ exactly by discarded pieces that re-enter the retained record. The formula names the information that must be carried if repeated reduction is to remain associative.
CLOSED: A reduced calculus is associative only where the displayed defect vanishes on the intended domain.
REF: VOTKP v2.9 · §15.2, reduced-product calculation · exact expansion; random-matrix checks to 10⁻¹⁵

## B106 · L4 → L4 · measured

SAY: One more color resolves this blind census.
EQ: J₂(K) = J₂(K′) · J₃(K) = J₃(K′)
For 21 computable volume-different pairs in the 11–12 crossing census, colors 2 and 3 have identical Laurent coefficient lists, with the declared mirror convention. Color 4 gives a differing modular evaluation in every pair. A finer representation separates distinctions that the coarser record erased.
CLOSED: An equal residue would not certify equality; this is a finite census, not completeness of the colored Jones hierarchy.
REF: VOTKP v2.9 · §13.4 · certify_ladder.py · exact_validate.py · certify_ladder_selftest.py

## B107 · L5 → L7 · derived

SAY: A knot does not fix its field loading.
EQ: W = z α w β / (z p + w q )
Keep the denominator knot fixed and vary the numerator in the admissible rational-map construction on S³. The knot and field charge are separate records: T(3,4) supports the five loading values shown. Conversely, different denominator knots can share a charge. Energy minimization is a further operation that can change topology.
CLOSED: Independence of the initial map does not survive relaxation; minimization can change topology.
REF: VOTKP v2.9 · §12 · standard rational-map construction · eight exact elimination cases

## B108 · L5 → L7 · measured

SAY: The same local record can lead to opposite futures.
EQ: |ψ±⟩ = (|10⟩ ± i|01⟩)/√2
The two states have identical local density matrices and opposite correlation phases. Under the same exchange Hamiltonian, their later population imbalance has opposite sign. A local summary adequate for the present is insufficient for the future; the missing correlation record is a reusable witness of that failure.
CLOSED: Dephasing changes the global state; it is not a cost-free intervention.
REF: VOTKP v2.9 · §§20.5.2–20.5.3, collective-phase witnesses · g = 0.7, t = 0.4: sin(0.56) = 0.531186

## B109 · L1 → L0 · theorem

SAY: The moving subspace has a Fisher speed.
EQ: ρ = P/k · L = 2Ṗ · F Q = 4g/k
Normalize the rank-k projector into a density operator. The tangent identity supplies its symmetric logarithmic derivative, and the Fisher information becomes the Grassmannian speed with the correct rank factor. Moving the subspace can therefore be read as distinguishability without identifying distinguishability with dissipated work.
CLOSED: The state stays uniform on its support, so its entropy stays ln k; a bath is needed to assign a cost.
REF: IQGT v7.3.1 · §5.1, Lemma 5.1 · Lean: sld_two_tangent, two_trace_PVV

## B110 · L1 → L2 · theorem

SAY: A silent direction can change the next response.
EQ: ∂ b P = 0 does not imply ∂ b g aa = 0
A block-diagonal change leaves the present spectral subspace unmoved at first order. It can still shift the cross-gap energies or rotate states inside each sector, changing how another perturbation moves the subspace. Silence is a statement at one order and for one readout; retaining the operator records the conditions for the next response.
CLOSED: Freezing the eigenbasis can erase the three-state terms that carry the effect.
REF: IQGT v7.3.1 · §§4.2–4.3 and 7.1 · s4_checks_v2.py 11/11 · silent witness ∂ b g₀₀ ≈ 0.1130

## B111 · L2 → L7 · theorem

SAY: The bath reads a response at its own rate.
EQ: ζ rot = τ[α(0) − α(i/τ)]
For the zero-temperature ground-state model with coherent precession and relaxation time τ, evaluate the same spectral response at zero and at the imaginary frequency set by the bath. Their difference supplies the pairwise friction weights. This converts a response record into a cost within a declared relaxation model.
CLOSED: Other baths need their own weights; no finite-rate exact work equality is asserted.
REF: IQGT v7.3.1 · §§5.3 and 7.2 · s7_checks_v2.py 9/9 · identity error 1.16×10⁻¹³ · Lean: friction_response_pair

## B112 · L1 → L3 · theorem

SAY: The kernel decides whether the SLD exists.
EQ: (p i + p j ) L ij = 2V ij
In the eigenbasis of a density operator, the symmetric logarithmic derivative is an entrywise Sylvester solve. Support-to-kernel motion is allowed. A kernel-to-kernel component cannot be produced by the equation. The same off-diagonal constraint that moves a projector becomes the solvability condition for mixed-state information geometry.
CLOSED: A γ-regularized solve is not an exact solution at finite γ.
REF: IQGT v7.3.1 · §9, Remark 9.2 · s9_checks_v2.py 11/11 incl. incompatible-block control · Lean: sld_kernel_block

## B113 · L2 → L1 · theorem

SAY: The outer gap holds what the inner gap cannot.
EQ: A′ Q X − XA P = Q′EP
Treat an unresolved cluster as one subspace. The finite Sylvester identity compares the old cluster with the new complement. Its cross-gap denominators control the cluster’s motion even while eigenvectors inside it trade identity. This is the classical subspace-stability bridge expressed as a rule for choosing the retained object.
CLOSED: The constant-one operator-norm version needs spectral-order or interval hypotheses.
REF: IQGT v7.3.1 · §10.2, Proposition 10.1 · Davis–Kahan is prior art · s12_checks.py inner/outer-gap control · Lean: gap_identity

## B114 · L1 → L1 · theorem

SAY: The first surviving derivative is still tangent.
EQ: P (1) = ⋯ = P (m−1) = 0
Differentiate idempotence until the first nonzero projector derivative appears. Every lower product vanishes, so that derivative obeys the original tangent law. The chordal distance begins at order |ε| m , and its square at order |ε| 2m . The metric’s first-order kernel can therefore contain motion visible only at a higher resolution.
CLOSED: Odd m separates the two sides; t = ε m is not a local diffeomorphism at zero.
REF: IQGT v7.3.1 · §8.5, Proposition 8.6 · silent_order_check.py m = 2–5 · Lean: m = 2 identity

## B115 · L7 → L3 · theorem

SAY: Three distances lose the triangle’s orientation.
EQ: P = ψψ†/‖ψ‖² · ψ = (ρ₁, ρ₂)
The Jacobi-vector projector keeps triangle shape after removing size and planar rotation. Normalized squared mutual distances retain two components of its shape-sphere vector and lose the sign of the oriented area. A triangle and its mirror then share a record. Their sheets meet at the collinear circle, where the distance pullback has a transverse kernel.
CLOSED: The distance-record metric is not the round mass metric that drives the motion.
REF: IQGT v7.3.1 · §8.5, Example 8.8 · rigidity_checks.py · Lean: mirror_same_distance

## B116 · L4 → L1 · theorem

SAY: A permutation count is a projector distance.
EQ: P U = ½ [ I U† ; U I ]
Embed a permutation in the graph of its unitary matrix. The fraction of moved points becomes a chordal distance between orthogonal projectors. The principal angles then supply a second reading: the intrinsic geodesic length sees how those moved points are arranged into cycles, information that the count alone discards.
CLOSED: The two vanish together, so the bridge gives no obstruction to soficity.
REF: IQGT v7.3.1 · §12.4, equations (12.2)–(12.3) · sofic_bridge.py 6/6 · Lean: angle sandwich

## B117 · L1 → L4 · theorem

SAY: Swaps are the extremal shuffle.
EQ: d H /2 ≤ L²/n ≤ (π²/8) d H
Compare squared angle with squared sine on every principal angle of the graph projectors. The upper bound is reached exactly when every angle is zero or a right angle. For a permutation, that means only fixed points and swaps. Any cycle of length at least three makes the upper inequality strict.
CLOSED: Lower equality only when U = V; a rigidity statement about finite distance, not non-soficity.
REF: IQGT v7.3.1 · §12.4, Proposition 12.3 · rigidity_checks.py extremal controls · Lean: sandwich_upper_eq_iff, half_phase_right_iff, involution_eigenvalue

## B118 · L1 → L1 · derived

SAY: Every spin gives a larger saturated band.
EQ: g = (j/2) h · |Ω θφ | = j sin θ
The lowest band of d·S in the spin-j representation is a coherent state: the degree-2j Veronese sphere in complex projective space. Its conformal metric and curvature meet both geometric bounds at every point. Larger Hilbert spaces can therefore saturate through structured maps; equality does not count the number of levels.
CLOSED: Generic multilevel perturbations need not saturate; match orientation before signing the Chern integer.
REF: IQGT v7.3.1 · Appendix C, Proposition 6.4 · spinj_check.py six spins and five symmetry-breaking controls

## B119 · L1 → L7 · theorem

SAY: The metric dipole also bends the path.
EQ: Γ ij,k = ½(G ik,j + G jk,i − G ij,k )
Read the derivative of the projector metric in two ways. It is the quantum metric dipole in response theory and the first-kind Christoffel data of the geodesic equation. For a metric with a tangential Killing direction, the transverse coefficient is −½∂ y g xx . The bridge joins a response gradient to geometric bending without equating geodesics with measured transport.
CLOSED: At a fold the inverse metric fails and continuation needs extra structure; not every Hall tensor is a geodesic force.
REF: IQGT v7.3.1 · §7.1 and §8.4, Remark 8.4 · rigidity_checks.py: projector-derived coefficient agrees to 3×10⁻⁸

## B120 · L0 → L1 · measured

SAY: The data decide which grain can be named.
EQ: individual mode ⇐ resolved inner gap
Compare independent halves before naming an eigenvector. In the condensate analysis, near-tied eigen-images rotate between halves while the subspace that closes the pair remains stable. In the heat-engine population windows, the large vector jumps fail the recurrence control. Both outcomes guide the retained record: report the grain that the data actually resolve.
CLOSED: PCA stability does not measure Berry curvature or establish a physical transition.
REF: IQGT v7.3.1 · §§10.3–10.4 and 12.3 · s12_checks.py on packaged BEC summaries and synthetic controls

## B121 · L3 → L2 · theorem

SAY: At the coplanar wall the transport splits into a shape pair and three shears.
EQ: A| w₃=0 = A shape ⊕ diag(t₁ + t₂, t₁ + t₃, t₂ + t₃)
At the coplanar wall of four-body shape space the shape–shear coupling of the transport vanishes identically. The three shear directions are eigenvectors with eigenvalues tᵢ + tⱼ, and everything that happens at the wall happens in the two shape directions. That pair is diagonalisable everywhere on the wall except along one curve, the joint condition, where the Gram frame shows a Jordan block.
CLOSED: At the collinear stratum w₂ = w₃ = 0, where a second eigenvalue of G vanishes.
REF: BH v8.4 · 4-Body · Directional · BH v8.4 Theorems 3 and 6 · 4-Body Theorem 3 · Directional Theorem 2 · BH-CORE-02; block structure recomputed on 200 random points

## B122 · L2 → L7 · theorem

SAY: A Jordan block grows before it decays exactly when κ = |μ|/b > 2.
EQ: ‖e −Jt ‖ = e −bt (√(4 + μ²t²) + |μ|t)/2
A 2×2 Jordan block with decay rate b and coupling μ has a single eigenvalue and still amplifies for a while. Its semigroup norm has a closed form, and the transient rises above one exactly when the coupling beats twice the decay. An input confined to the interface direction, rather than the optimal state, needs more: κ above 2.48527.
CLOSED: In a metric where the operator is normal there is no transient at all; the bound belongs to the norm.
REF: Filament rev. 4 · Theorem 4.1, eqs. (4.1)–(4.3) · norm checked against the matrix exponential

## B123 · L1 → L1 · theorem

SAY: Leave the orthogonal projectors and the overlap can exceed the rank.
EQ: Re Tr(P(0)P(t)) = k − ½ Re Tr(D²) t² + o(t²)
For orthogonal projectors the overlap Tr(P R) never exceeds the rank. On all rank-k idempotents of Mₙ(ℂ) the natural form q(D) = ½ Re Tr(D²) is neutral: half its directions are negative. Move along a negative direction and the overlap rises above k at second order; the cap is a property of self-adjointness, not of idempotence.
CLOSED: On orthogonal projectors (P = P†) q is positive and the cap holds; a restricted family carries its own inertia.
REF: Gravity Ledger ed. 6 · Theorems 1, 6 and 8, Corollaries 7 and 9 · signature counted by eigenvalues of the form on a real basis

## B124 · L1 → L3 · theorem

SAY: A metric wall can sit where no eigenvalues meet.
EQ: g(0, y) = diag(1, −2y)/(1 − y³)²
An analytic family of rank-one idempotents can have a tangent form that is positive definite on one side of a line, null on it and indefinite beyond, while the generator’s two eigenvalues stay three units apart. The contour count and the trace-log stay regular through it. A wall in the metric is therefore not evidence of an exceptional point; the two loci have to be found separately.
CLOSED: This is an oblique family; for orthogonal projectors the form cannot change sign.
REF: Gravity Ledger ed. 6 · Theorem 16, Corollary 16A · idempotency, metric and overlaps verified symbolically

## B125 · L2 → L6 · conjecture

SAY: The trace-log of the imported form-space operator starts with the Einstein term.
EQ: −Tr₁₁ log(I − βℝ) = 3βR + (β²/2)(R² + R μν R μν + R μνρσ R μνρσ ) + O(β³ℝ³)
Place the trace-log ledger on the eleven-dimensional form space Λ⁰ ⊕ Λ¹ ⊕ Λ² with the curvature operator ℝ. On its analytic branch the first term is three times the scalar curvature, so one choice of β reproduces the Einstein–Hilbert coefficient, and the second order is the Gauss–Bonnet density plus 5R μν R μν . The action is imported, and G enters through ℓ P ; this is a recovery within that action, not a derivation of gravity.
CLOSED: The covariant variation, the branch and the form-space normalisation are further inputs; the projector metric of B1 is a different object.
REF: Gravity Ledger ed. 6 · §13, Proposition 23 · action of Bianconi, branch of Pereira · series and coefficient checked symbolically

## B126 · L2 → L0 · theorem

SAY: The selected trace-log answers every source probe; finitely many fix it.
EQ: ∂ t Z C (K + tB)|₀ = Tr(P C K⁻¹B)
Select a spectral cluster with a contour and record Z C = Σ log λ over it. Its response to a rank-one source b b† is a positive quadratic form whose null space is exactly the complement of the cluster: a source can be silent to a record that exists. Probing along eᵢ, eᵢ + eⱼ and eᵢ + ieⱼ recovers P C K⁻¹ entry by entry, and its support is the selected subspace.
CLOSED: The unperturbed number Z C alone does not determine the subspace; without positivity the response is not a measure.
REF: Gravity Ledger ed. 6 · Theorem 26, Corollaries 27–28 · derivative, tomography and support checked numerically

## B127 · L1 → L7 · theorem

SAY: Regularised response caps at 1/η and saturates only on a kernel.
EQ: R η (A) = ‖(A†A + ηI)⁻¹‖ = 1/(σ min (A)² + η)
The regularised weak-transport response is set by the weakest singular value and is bounded by 1/η, reached exactly when the operator has a kernel. A power-law divergence of σ min is visible only while η is small against it. Identifying R η with an optical coefficient has one exact scalar condition, and the natural field-Jacobian choice fails it: the two move in opposite directions.
CLOSED: As η → 0 the bound becomes poorly conditioned; the specified field-Jacobian identification is excluded.
REF: Light ed. 7.2 · Proposition 2.1, Propositions 5.4–5.4a · bounds and monotonicity checked numerically

## B128 · L5 → L5 · theorem

SAY: The defect and the branch guard share one budget: δ + g² ≤ 4.
EQ: δ + g² ≤ 4
The commutator of two unitaries has determinant one, so its principal phases sum to an integer winding, as long as no eigenvalue sits at −1. The guard against −1 and the defect away from the identity share a fixed budget of four. An integer record also has an amplitude floor: a nonzero winding needs δ ≥ 16/d². Clock and shift sit exactly on the edge of the budget at every dimension.
CLOSED: At g = 0 (R has −1 in its spectrum, as at δ = 4) the principal branch selects nothing.
REF: UPG v3.2 · Light ed. 7.2 · UPG Theorems 4.5, 4.6, 4.8, Proposition 4.9 · Light Proposition 3.1 · random unitaries and clock–shift families checked

## B129 · L1 → L7 · theorem

SAY: Which-path knowledge and visibility are two entries of one Gram.
EQ: D² + V² = 1
Tag the two paths of an interferometer with marker states. Their overlap v is the off-diagonal entry of a 2×2 Gram matrix: its modulus is the fringe visibility and its determinant is the squared distinguishability of the paths. For pure markers the two exhaust the budget exactly; mixed markers sit inside it. This is Englert’s duality, read as positivity of one Gram.
CLOSED: A loss of visibility alone is not a negative direction of any Gram; it can be mixedness.
REF: Light ed. 7.2 · Propositions 4.1–4.2 · reproduces Englert 1996 · random markers checked numerically

## B130 · L1 → L7 · theorem

SAY: Below the gap, the optical response and the quantum metric share a null space.
EQ: α s (x) = Σ m [2Δ m ³/(Δ m ² − x²)] g (m)
Resolve the lossless polarisability by transition and each term is the transition’s own quantum-metric contribution times a positive weight set by its gap. Below the lowest gap every weight is positive, so the response is squeezed between two multiples of the metric and the two vanish in exactly the same field directions. Between resonances that fails: two transitions can cancel in the response while the metric stays positive.
CLOSED: Between poles: H₀ = diag(0, 1, 2) with couplings 1 and 2 has α = 0 at y = x² = 4/3 while g = 2.
REF: Light ed. 7.2 · Theorem 4.3, Corollary 4.4, Theorem 4.6 · bounds checked; control exact

## B131 · L0 → L1 · theorem

SAY: Two optical readings bound the metric from both sides.
EQ: B/β(a) ≤ g ≤ F 1/4 (B/2) 3/4
Take the subgap response at two frequencies and form its divided difference. Between resonances that single number keeps exactly the metric’s silent subspace, and with an oscillator-strength budget it bounds the quantum metric from below and above. The static response is bracketed by the metric too, so two optical readings and a sum rule pin the geometry to an interval.
CLOSED: Without the budget F only the lower bound survives; an empty interval means the hypotheses fail.
REF: Light ed. 7.2 · Proposition 4.5a, Corollaries 4.7–4.8 · bounds checked on random spectral measures

## B132 · L0 → L1 · theorem

SAY: A probe set either certifies the target or leaves an invisible perturbation.
EQ: F ∈ span ℝ {uᵢuᵢᵀ} ⇒ Tr(RF) = Σ aᵢ q R (uᵢ)
Read a quadratic form R only through probe directions uᵢ. A target linear functional Tr(RF) is determined for every R exactly when F lies in the span of the probe outer products; then the readings combine into it with fixed coefficients. Otherwise there is a symmetric perturbation that every probe misses and the target sees, even among positive-definite R. Finitely many signed responses at non-pole frequencies recover the support of a change.
CLOSED: Special observed values (exact zeros on a positive boundary) can carry extra information this uniform statement ignores.
REF: Light ed. 7.2 · Propositions 4.5b and 4.5e · span test and invisible direction checked

## B133 · L1 → L4 · theorem

SAY: The off-diagonal block counts the mixed channels.
EQ: C A − C A ² = BB†
Restrict an orthogonal projector to a region A. The eigenvalues of the restricted block measure how much each channel lives inside, and the off-diagonal block B across the cut measures how much leaks out; the two are tied exactly by C A − C A ² = BB†. Channels that are genuinely shared across the cut are counted by the singular values of B, and their number is bounded by the cut’s Frobenius norm.
CLOSED: For an oblique (Riesz) projector or a generic thermal correlation matrix the identity needs modification.
REF: Light ed. 7.2 · Theorem 5.1, Corollary 5.2 · identity and bound checked on random projectors

## B134 · L2 → L1 · theorem

SAY: A gapped Gram limit selects a line; the minimal solution is that line.
EQ: 1 − Tr(Q N Q) ≤ 2η N /δ
If a sequence of positive Gram matrices converges and its limit has a simple top eigenvalue, the top line of each matrix converges to the limit’s, with an explicit error. Applied to a transport product, the line it selects is fixed by the slowest-growing solution: for a second-order recurrence the top singular direction converges to the Casoratian dual of the minimal solution’s seed, whatever complementary solution is used.
CLOSED: Without a gap the top line need not be unique; a line is selected, not an arbitrary subspace.
REF: What Transport Keeps · Projector calibration · WTK Theorems 1–2 · calibration Theorem 1, Proposition 4 · bound and recurrence checked numerically

## B135 · L5 → L0 · theorem

SAY: Dual transport conserves the pairing, not the Euclidean metric.
EQ: ℓ n+1 z n+1 = ℓ n z n
Move a row covector forward by a transport and a column vector by its inverse, and their pairing is conserved exactly at every step, for any invertible transport, with no gap and no basis choice. Euclidean lengths are not conserved and depend on the coordinates. Reading a ratio from a selected mode has two separate costs: how far the mode is from the true one, and how close the readout’s denominator is to zero.
CLOSED: A coordinate change with an untransformed Euclidean metric changes the instrument; conservation alone does not identify a number.
REF: What Transport Keeps · Projector calibration · WTK Theorems 3–4 · calibration Proposition 1 · exact rational arithmetic; readout bound checked

## B136 · L2 → L1 · theorem

SAY: The eigenline curvature is certified from the spectrum, and the bands sum to zero.
EQ: F b = Σ c≠b [(ℓ b T n r c )(ℓ c T k r b ) − (ℓ b T k r c )(ℓ c T n r b )]/(λ b − λ c )²
Over a two-parameter matrix family with simple spectrum, each eigenline carries a curvature that can be computed from the left and right eigenvectors and the two parameter derivatives of the matrix — no eigenvector derivatives needed. The curvature of all bands sums to zero, because each pair of bands contributes equal and opposite terms. Rescaling eigenvectors leaves every F b unchanged.
CLOSED: At a degeneracy the denominators vanish; an arbitrary parameter-dependent change of basis is not a gauge transformation here.
REF: What Transport Keeps · Theorem 6 · established spectral geometry; the certificate is the application · formula against finite-difference projectors

## B137 · L2 → L5 · theorem

SAY: Non-normality is connection energy.
EQ: ⅛‖[H, H*]‖² F = Σ {i,j}∈E ‖Dᵢ − A ij D j A ij *‖² F
Place Hermitian blocks Dᵢ on the vertices of a graph and unitary couplings on its edges. The squared self-commutator of the whole transport is exactly the energy of the field D under the induced edge transport X ↦ A ij XA ij *. So the operator is normal exactly when D is parallel; on a connected graph that holds exactly when the base block commutes with every loop holonomy.
CLOSED: Non-unitary edge blocks break the identity; the scalar case reduces to the weighted Dirichlet identity.
REF: Non-normality v7 · One-page note, eqs. (1)–(3) · self-commutator and graph-connection framework classical · identity and loop test checked numerically

## B138 · L4 → L4 · theorem

SAY: Join edges force thickness three: C₇[K₄] is not biplanar.
EQ: Θ(Cₙ[K r ]) ≥ 3 (n, r ≥ 4)
A planar triangle-free graph has at most 2N − 4 edges, so a triangle-free subgraph of a graph drawn in two planes has at most 4N − 8. In the blow-up Cₙ[K r ] the edges joining neighbouring blobs form a triangle-free subgraph when n ≥ 4, and for r ≥ 4 there are more of them than any two planes can hold. Three planes suffice for r = 4, so the thickness is exactly three, and C₇[K₄] is not biplanar.
CLOSED: At r = 3 the join edges (63 for n = 7) fit under the budget (76): the count proves nothing there.
REF: Earth–Moon note v1 · Lemma 1, Theorem 1, Corollary 1 · upper bound via Albertson, Boutin and Gethner · edge counts and triangle-freeness recomputed

## B139 · L2 → L5 · theorem

SAY: A traceless perturbation enters the zeta ledger at second order.
EQ: Z λ = M log(η − Λ) + Σ k≥2 (−1) k−1 Tr X k /k
Shift an isotropic background −ΛI by a traceless perturbation and regularise. The zeta-regularised ledger is the log-determinant, and its Mercator series loses its first-order term to the tracelessness: the perturbation is invisible at first order and enters at second. If the perturbation is skew and chiral, all odd moments vanish and the ledger collapses to the even sector in closed form.
CLOSED: Without tracelessness a first-order term returns; outside the convergence radius the series fails.
REF: FOFT v2 · Theorems 6.1–6.2 · Directional Theorem 8, Proposition 2 · series, chiral collapse and integral checked

## B140 · L2 → L1 · theorem

SAY: The projector is Lipschitz while the gap holds; its eigenvectors need not be.
EQ: ‖P′ − P‖ ≤ ℓ(Γ) C Γ ² ε / [2π δ(δ − εC Γ )]
A spectral cluster isolated by a contour has a Riesz projector that moves at a bounded rate under perturbation, for any operator, normal or not, as long as the margin holds. The individual eigenvectors inside the cluster enjoy no such guarantee: near a Jordan block a single eigenprojector diverges like the inverse square root of the detuning, while the pair projector stays exactly the same.
CLOSED: When the margin closes (a cluster member meets the contour) the bound becomes vacuous.
REF: FOFT v2 · BH v8.4 · UPG v3.2 · FOFT Theorems 5.2, 7.1 · BH v8.4 Lemma 18, Theorem 19 · UPG Theorem 8.1 · bound and divergence checked numerically

## B141 · L4 → L6 · measured

SAY: A gapped census obeys an area law and ignores the region size.
EQ: N ε ∝ |∂A| (gapped)
Count the mixed channels of a gapped free-fermion vacuum across the boundary of a region. In one dimension the count is flat as the interval grows; in two dimensions it grows with the perimeter, not the area. Close the gap and the count grows faster. The gap is the load-bearing hypothesis: it sets a correlation length, and nothing deeper than that length from the cut is counted.
CLOSED: At a gapless point (an extended Fermi surface or a Dirac node) the area law fails.
REF: FOFT v2 · Matter v5 · FOFT Theorem 10.4 · Matter Theorem 3 · census recomputed on a stated two-band model

## B142 · L6 → L6 · theorem

SAY: The cubic form of the volume metric is its Christoffel data; geodesics close in form.
EQ: Γ ijk = ½ C ijk
On the cone of positive Gram matrices the volume metric is the Hessian of −log det G. In the flat coordinates of symmetric matrices its Christoffel symbols are exactly half the third derivative of that potential, the cubic form. The geodesic equation G̈ = ĠG⁻¹Ġ then integrates in closed form. The cubic form exists only because the metric has a potential; in the Frobenius setting there is nothing to differentiate a third time.
CLOSED: Off the open cone, at det G = 0, the potential and the metric diverge.
REF: Ladder v4 · §11, Theorem 11.8 · Hessian geometry (Shima) · derivatives and geodesic checked numerically

## B143 · L6 → L3 · theorem

SAY: Boundary rates split on the smooth divisor and merge at its corner.
EQ: λ max = 1/ε − 1 + O(ε), λ frame ≍ ε −1/2
Let one eigenvalue of the Gram matrix go to zero and the congruence operator built from the volume metric sends exactly one eigenvalue off like 1/ε and d − 1 others like ε −1/2 ; no Jordan block forms. Let two vanish together, at the corner where the divisor det G = 0 is itself singular, and the two rates collide into one. The operator sees the difference between a smooth wall and its corner as a change of exponent.
CLOSED: The singularity class of the corner in Arnold’s hierarchy is not settled; the Lyapunov operator A₀ has a single rate everywhere.
REF: Ladder v4 · §11, Theorem 11.10, Corollary 11.11, Proposition 11.13 · slopes recomputed

## B144 · L3 → L2 · theorem

SAY: Gluing keeps the resolvent bound when the coupling is small.
EQ: ‖(z − H A∪B )⁻¹‖ ≤ 2K/δ for Re z ≥ δ
Two pieces with resolvents bounded on the half-plane Re z ≥ δ can be glued along a coupling block, and the glued operator keeps a resolvent bound of the same kind, at most doubled, as long as the seam is small against δ/K. The interface variation controls the coupling norm, so gluing preserves sectorial stability up to the size of the seam. A large coupling between non-normal pieces can push the spectrum across.
CLOSED: Beyond the smallness condition there is no guarantee; a non-normal block amplifies a large seam.
REF: Obstruction interfaces · Theorem 8.1, Corollaries 8.2 and 10.4 · Directional Theorem 15 · bound and destabilising example checked

## B145 · L3 → L2 · theorem

SAY: The pseudospectrum of a coupled block bulges like √(ε|μ|), not ε.
EQ: σ ε (J μ ) = {|λ − b| < √(ε|μ| + ε²)}
Perturb an operator by ε and a normal one moves its spectrum by at most ε. A coupled block moves much further: its ε-pseudospectrum is exactly a disk whose radius grows like the square root of ε times the coupling. Where the interface coupling is largest the bulge is largest, which is why obstruction hotspots show up first in the pseudospectrum, long before the eigenvalues move.
CLOSED: For a normal operator the radius is ε; the square-root law is the signature of the coupling.
REF: Obstruction interfaces · Filament rev. 4 · Obstruction paper Lemma 9.1, Corollary 9.2 · exact disk in BH v8.4 §3.7 · circle verified by singular values

## B146 · L4 → L5 · theorem

SAY: The permutation coboundary constant of the complete complex is k/3.
EQ: h₁ count (K k , Sym) = k/3 for every k ≥ 4
For permutation coefficients with the normalised Hamming metric, the first coboundary constant of the complete two-complex equals Chapman and Lubotzky’s lower bound k/3 at every k, including the powers of two where the binary constant is strictly larger. The attaining cochains take values in Sym(3): the four-vertex seed is one triangle carrying the three distinct transpositions, and a balanced replication carries it to every multiple of four.
CLOSED: For F₂ coefficients the constant is larger at k = 4 (2) and 8 (20/7); whether F₂ reaches k/3 at larger powers of two is open.
REF: Coboundary v7 · Theorems 4 and 8, Proposition 5, Lemma 6 · lower bound Chapman–Lubotzky · independent exhaustive gauge search

## B147 · L4 → L5 · theorem

SAY: A cycle’s entropy deficit scales to 2ζ(3).
EQ: ℓ³ D ℓ → 2ζ(3) (ℓ even), ζ(3)/4 (ℓ odd)
Read a permutation through its displacement Gram, scaled by the universal bound, and take the binary entropy of its spectrum. The entropy vanishes exactly on involutions. On a long cycle the entropy per point tends to 2 ln 2 − 1, and the shortfall at finite length is an exact lattice sum whose ℓ³-scaled limit is 2ζ(3) on even cycles and ζ(3)/4 on odd ones, with every further correction an odd zeta value.
CLOSED: Normalising by λ max loses the reading: a 3-cycle would then score zero.
REF: Coboundary v7 · Propositions 17–18 · entropy and lattice sum recomputed

## B148 · L5 → L5 · theorem

SAY: Under a tensor product the misses multiply.
EQ: 1 − Φ A⊗B = (1 − Φ A )(1 − Φ B )
The rank-one stress of a normalised uv* is one minus the squared overlap of its left and right vectors. Overlaps multiply under tensor products, so the parts that are not missed multiply too, and the condition number’s logarithm adds. A Kronecker product is normal only if both factors are. The limiting directions of two transports compose into the limiting direction of their product.
CLOSED: This is not a finite-depth composition law for arbitrary full-rank commutator stress.
REF: Projector calibration · What Transport Keeps · Calibration Proposition 3 · WTK Proposition 7 · closed forms and random tensor products checked

## B149 · L2 → L2 · measured

SAY: Apéry’s polynomial sits inside the Catalan transport.
EQ: χ G (λ) = (λ − 1)(λ² − 34λ + 1)
The order-3 transport that the Ramanujan Machine challenge uses for Catalan’s constant has the limiting companion polynomial (λ − 1)(λ² − 34λ + 1), and λ² − 34λ + 1 is the characteristic polynomial of Apéry’s recurrence for ζ(3), verbatim. The Catalan transport is spectrally the Apéry transport with a λ = 1 mode adjoined; π + e sits on the first power of the same unit of ℚ(√2).
CLOSED: This is an observation about spectra; whether it reflects a relation between the constructions is not settled.
REF: Projector calibration · Observation 3 · Catalan polynomial from the official proof (Lemma 17 there) · Apéry side recomputed exactly

## B150 · L6 → L7 · theorem

SAY: The constant is recovered, not chosen.
EQ: ∂ ν (R + κT) = 0
Keep only the trace-free part of Einstein’s equations and add conservation of matter. The contracted Bianchi identity then forces the combination R + κT to be the same everywhere on a connected spacetime. Naming that constant 4Λ gives back the full equations with a cosmological constant. Λ is not a parameter of the trace-free theory: it enters as an integration constant, fixed by the solution and not by the law.
CLOSED: The value of the constant is not predicted: a trace-free law with matter conservation admits every Λ. This is the unimodular-gravity reading (classical), quoted here with its hypotheses.
REF: Offset v31 · Offset v31 Proposition 1; unimodular gravity (classical) · sympy, exact

## B151 · L4 → L5 · theorem

SAY: The offset is the log-odds of empty against full.
EQ: τ A = Σ i ε i = log det(I − C A ) − log det C A = log P(N A = 0)/P(N A = L)
For a Gaussian fermion state restricted to a region of L modes, the trace of the one-particle entanglement Hamiltonian is a finite number with a plain meaning: the log of the probability that the region is empty over the probability that it is full. No translation invariance, filling or gap is needed. A shift K → K + kI is not a harmless constant: it adds kN̂ to the many-body operator and moves the offset by kL.
CLOSED: Exact 0 or 1 occupations make the trace undefined; a regulator must then be stated.
REF: Offset v31 · Offset v31 Theorems 2–3 · Fock-space brute force

## B152 · L4 → L5 · theorem

SAY: A particle–hole symmetry pins the offset at zero.
EQ: UC A U † = I − C A ⇒ τ A = 0
If a unitary carries the regional covariance to its complement I − C, the occupations pair as ν and 1 − ν, the entanglement energies pair as ε and −ε, and the offset is exactly zero. In the Rice–Mele chain, reflection plus sublattice conjugation does this for every even interval. An odd interval is not protected: moving it one site negates its offset.
CLOSED: The protection is a property of the region and the symmetry together; an odd interval has an unpaired sublattice and carries a nonzero offset.
REF: Offset v31 · Offset v31 Theorem 5, Proposition 6 · exact covariance, 40 digits

## B153 · L5 → L7 · theorem

SAY: The offset is a rapidity: τ = 2 artanh a.
EQ: τ = log(m/p) = 2 artanh a, a = (m − p)/(m + p)
For an odd interval the offset reduces to the log-ratio of one positive boundary prediction error and its reflected partner. Any such ratio is 2 artanh of a normalized asymmetry a in (−1, 1), so offsets compose like rapidities. In the gapped Rice–Mele chain the asymmetry tends to γ = |v|/√(E min E max ), which is always below one, and the offset to the finite value 2 artanh γ.
CLOSED: The endpoint is a large-size limit, not a finite-L identity; the sign alternates with (−1) n and is a separate statement from the magnitude.
REF: Offset v31 · Offset v31 Theorems 9, 11, Proposition 10, Eq. (89) · 40-digit covariance; identity symbolic

## B154 · L4 → L5 · theorem

SAY: One temperature exactly when the entanglement Hamiltonian is the physical one plus a constant.
EQ: Tr(K A δC) = β Tr(h A δC) ∀ traceless δC ⟺ K A − βh A = λI
Ask whether a region looks thermal at one inverse temperature: every admissible small change of its state should cost entropy β times energy. If all traceless directions are admissible, this holds exactly when the entanglement Hamiltonian equals β times the physical one up to a multiple of the identity. The identity part is the offset, which this test cannot see. A gapped chain’s interval fails the test: its local temperature varies from the edges to the middle.
CLOSED: The test fixes K A up to λI; the offset (B151) needs the empty/full ratio, a separate calibration.
REF: Offset v31 · Offset v31 Proposition 12 · least squares; local profile

## B155 · L3 → L1 · theorem

SAY: On the shape sphere the Gram spectrum is cos²ϑ and 1.
EQ: M = diag(cos²ϑ, 1)
Read the three-body shape sphere through its three mutual distances. The Gram operator of that reading has eigenvalues cos²ϑ and 1, with no dependence on φ and no free constant. At the collinear syzygy the smaller one vanishes and the gap is widest, so a Riesz projector passes straight through; only at the equilateral poles do the two spectral subspaces stop being separable.
CLOSED: At the poles the gap closes: invertibility (det M → 1) does not supply a projector.
REF: Three-Body v3 · Theorem 1, Propositions 3–4, Theorem 5, Proposition 8 · spectrum recomputed on a grid

## B156 · L3 → L5 · theorem

SAY: No global most-rigid direction on the shape sphere: the poles sum to χ(S²).
EQ: ind(N) + ind(S) = 1 + 1 = 2 = χ(S²)
The soft eigendirection of the shape sphere is the meridian direction e ϑ . Around each equilateral pole it returns to itself, with no sign change, but as a line field it has index +1 there. Two poles of index +1 add up to the Euler characteristic of the sphere, so no smooth global choice of “most rigid direction” exists; the obstruction is topological, not tied to any stratum.
CLOSED: With unequal masses the poles are no longer protected and the degeneracy becomes a genuine cone, with half-integer index and eigenvector holonomy −1.
REF: Three-Body v3 · Theorem 5, Corollary 6, Remark 7 · index computed numerically

## B157 · L5 → L7 · theorem

SAY: Knot complements carry an integer record; a mirror-symmetric knot records zero.
EQ: σ ω (K) = sign[(1 − ω)V + (1 − ω̄)Vᵀ]
The rigidity class the framework asks of a boundary record — an integer, locally constant in the holonomy, jumping only on a discrete wall set — is realised by knot complements: the Levine–Tristram signature on the unit circle. The mirror image reverses it, so an amphichiral knot such as the figure-eight carries the zero record everywhere. A persistent nonzero record needs a chiral substrate or a trajectory that breaks the mirror symmetry.
CLOSED: Seifert-fibred pieces carry fractional values (excluded at conjecture grade); torus bundles are excluded by the rigidity axiom, not proved absent.
REF: UPG v3.2 · Corollary 5.1, Theorems 5.4–5.5, Lemmas 5.6–5.7 · signature functions computed on 600 points of the circle

## B158 · L0 → L7 · theorem

SAY: A large weak value is paid for in success probability.
EQ: p₀|A w |² ≤ ⟨i|A²|i⟩
A weak value can lie far outside the spectrum of the observable, but only when the postselection rarely succeeds. Weighted by the success probability, its square never exceeds the second moment of the observable in the initial state. An anomalous weak value is a conditional response, not a free resource.
CLOSED: The bound concerns the weak value itself; whether a finite-strength pointer reads it is a separate question.
REF: Dirac Time v3 · Dirac Time v3 Theorem P2 · random and one-parameter family

## B159 · L5 → L5 · theorem

SAY: A path ledger is a potential exactly when every loop is silent.
EQ: ℓ(γ: x → y) = n(y) − n(x) ⟺ ℓ(λ) = 0 for every loop λ
An additive ledger on paths, such as spectral flow, defines a state number at each point exactly when every closed loop reads zero. Then the ledger of any path is the difference of the end labels. If some loop reads nonzero, no labelling exists and the honest object is the path ledger itself. A positive ledger is also not a time order: with r on x → y and a loop N > r at y, there is a positive path back from y to x.
CLOSED: Silence on loops gives a label, not an orientation; antisymmetry of reachability needs separate hypotheses.
REF: Dirac Time v3 · Dirac Time v3 Theorem P3 · graph, exact integers

## B160 · L2 → L0 · theorem

SAY: Common time is a covariant generator equivalence; projector geometry cannot set the seconds.
EQ: R † HR − iħR † Ṙ = τ̇(t)H₀ + a(t)I
A time-dependent system runs on the clock of a fixed reference H₀ exactly when, in a stated moving frame, its generator is the reference times one positive rate plus a scalar. Every internal gap must then scale by the same rate; matching one transition proves nothing. For non-scalar H₀ the rate and the shift are unique. Rescaling H leaves every spectral projector unchanged while all gaps scale, so projector geometry alone cannot calibrate seconds.
CLOSED: The criterion is relative to the chosen frame; without a frame any two generators can be related.
REF: Dirac Time v3 · Dirac Time v3 Theorem P4, Corollaries P4.1–P4.3 · ODE solve; eigenvalues

## B161 · L5 → L0 · theorem

SAY: A hidden preservation shows as a finite return.
EQ: ∃t: 𝓡e t𝓛 Δ ≠ 0 ⟺ ∃j ≤ d T ² − 1: 𝓡𝓛 j Δ ≠ 0
Two states that give identical present readings become distinguishable later exactly when some finite derivative of their difference reaches the observed sector. The check is finite: d T ² − 1 derivatives suffice. Two qubits prepared in (|01⟩ ± i|10⟩)/√2 have identical marginals and energy, yet an exchange coupling makes them perfectly distinguishable at t = π/4g. A ZZ coupling with a nonzero memory kernel never does.
CLOSED: A nonzero kernel is not enough; only a nonzero 𝓡𝓛 j Δ counts.
REF: Dirac Time v3 · Dirac Time v3 Theorem P5, P5a · exact evolution, 4×4

## B162 · L5 → L7 · theorem

SAY: Entropy produced = correlation built + heat exported.
EQ: ΔS S − Σ r β r Q r = ΔI(S:H:C) + Σ r ΔD(ρ r ‖τ r )
For any unitary process on a system and finite reservoirs, the entropy produced splits exactly into the correlations created among the parts and the reservoirs’ displacement from their reference thermal states. Starting uncorrelated with thermal reservoirs, both terms on the right are nonnegative and the second law follows in integrated form. Starting correlated, the left side can go negative: correlation is spent as a resource.
CLOSED: It is an integrated statement; it does not assert a nonnegative instantaneous rate in a finite recurrent model.
REF: Dirac Time v3 · Dirac Time v3 Theorem P6, Corollary P6.1 · exact density matrices

## B163 · L5 → L7 · theorem

SAY: A torus knot’s Dirac-time arcs are its eta window.
EQ: N(α) = ½|σ K (e 4πiα )| = ½|ρ(S K , χ e 4πiα )|
The irreducible SU(2) representations of a torus-knot group form (p − 1)(q − 1)/2 open arcs, each covering an interval of meridian phases whose ends sit on roots of the Alexander polynomial. Over any phase, the number of arcs equals half the Levine–Tristram signature, which is the rho-invariant of a twisted Dirac-type operator on the zero-surgery. The boundary family and the bulk spectral ledger count the same thing.
CLOSED: The link to ρ uses three cited results (Burde–de Rham–Klassen, Lin–Herald, Atiyah–Patodi–Singer) on their own hypotheses; non-torus knots need their own computation.
REF: Dirac Time v3 · Dirac Time v3 Theorems 13.1–13.2; Klassen 1991, Herald 1997, APS 1975, Litherland 1979 · SU(2) sweep vs independent signature

## B164 · L2 → L7 · theorem

SAY: A static magnetic zero mode cannot source its own field.
EQ: σ·πψ = 0 ⇒ Re ψ † πψ + ½∇×(ψ † σψ) = 0
For any spinor, the Pauli current is the real part of ψ † σ k (σ·π)ψ. A zero mode of σ·π therefore carries no current: its convective part is exactly minus its spin-magnetization part. So it cannot be the source of the magnetic field that binds it: magnetostatics would give ∇×B = 0, hence B = 0, and then no square-integrable zero mode exists. Gauss’s law rules out a static electric source as well. A self-consistent candidate needs a non-static electric potential.
CLOSED: Stationary Maxwell–Dirac solutions with E ≠ 0 exist (Esteban–Georgiev–Séré); whether any carries linked field lines is open.
REF: Dirac Time v3 · Dirac Time v3 Lemma 15.1, Corollary 15.2, Proposition 15.3 · sympy, exact

## B165 · L3 → L7 · measured

SAY: Tilting the field into the shear trades amplification for stored stress.
EQ: G max = max t ‖e tL̃ ‖² · K = sup Re z>0 Re z ‖(z − L̃)⁻¹‖
A tanh shear layer with a magnetic field tilted by θ into the flow direction is Kelvin–Helmholtz unstable until the field component along the shear is large enough, then every mode is damped. Beyond that quench the layer can still amplify disturbances transiently. That transient budget, measured by the peak energy growth and by the Kreiss constant, falls steadily as the field tilts further. This is the curve an inclination-binned analysis of solar vortex lanes can test.
CLOSED: Fixed k, two-dimensional slice: optimizing over wavenumber and 3D mechanisms gives larger transient growth. The stress reading of the commutator is an interpretation [H]; its size depends on the norm.
REF: Suns v1.5 · Suns v1.5 §2 (SHEAR-LANE-01); nonmodal growth literature · independent discretization

## B166 · L7 → L0 · measured

SAY: One ratio, λ/d = 13.96, predicts the vortex growth rates.
EQ: λ/d = 2π/(k max d) = 13.96
The fastest-growing mode of a tanh shear layer fixes the ratio of wavelength to half-width with no free parameter. Feeding in only the observed peak wavelength of 65 km and the observed apparent speeds of 0.67–3.0 km/s, the classical peak growth rate predicts 0.0137–0.0612 s⁻¹. The DKIST measurement is 0.014–0.054 s⁻¹. The growth rate is never an input and no width convention enters.
CLOSED: The ratio depends on which k max is used: 0.450 (paper), 0.4446 (Michalke) or this lane’s own value, a spread of a few percent. This checks the classical premise, not the inclination results.
REF: Suns v1.5 · Suns v1.5 §3 (DKIST-COMPARE-02); Michalke 1964 · arithmetic and sensitivity

## B167 · L2 → L7 · measured

SAY: The dynamo wave is born at an exceptional point.
EQ: κ ≈ 1.853/√δ, δ = α₀* − α₀
In the minimal Parker αΩ dynamo, raising the α-effect brings two damped real modes together until they collide and leave as a complex pair: the oscillating dynamo wave is born. The collision is a genuine exceptional point: the eigenvector condition number blows up as the inverse square root of the distance to it. The individual eigenvectors are lost there, but a contour ledger of the pair stays exact straight through.
CLOSED: The wave is born damped; this variant onsets steadily at α₀ = 12.70, so all cyclic behaviour here is subcritical and transient.
REF: Suns v1.5 · Suns v1.5 §5 (BH-DYNAMO-01) · independent rebuild, all four constants reproduced

## B168 · L0 → L7 · measured

SAY: A constant fit to an evolving target overshoots its campaign mean.
EQ: R(E i , U fit ) ≃ (1/ΔΦ i )∫R(E i , U inst (Φ))dΦ
When the screening energy of a target drifts during the measurement, a constant-U e fit does not return the average. The averaging happens in yield, which depends exponentially on U e , and the lowest energies, measured last on the most altered target, carry the most leverage. The fitted value lands above the campaign mean in every evolving case, and above the endpoint for linear drift. A residual test does not flag it.
CLOSED: The size of the bias depends on the evolution law and the acquisition order. It does not by itself explain the elevenfold ZrD₂ disagreement.
REF: SCREEN-PROG-03 · SCREEN-PROG-03 §6.2–6.3 · synthetic campaign, least squares

## B169 · L0 → L0 · measured

SAY: No counting precision separates the evolving-state parameters.
EQ: corr(U₀, ΔU) ≈ −0.99 for every precision profile
Fit an evolving target with a starting value and a drift. Both parameters act through the same exponential, so a higher start trades almost exactly against a smaller drift. The correlation between them stays near −1 under every counting-precision profile. For uniform precision it is exactly independent of the precision. Target-state evolution cannot be recovered from a spanning yield curve; fluence has to be varied as a controlled variable.
CLOSED: The fix is a different measurement, a two-energy interleaved ratio against controlled fluence, not a better fit.
REF: SCREEN-PROG-03 · SCREEN-PROG-03 §6.4 · Fisher information

## B170 · L7 → L7 · reading

SAY: Russell’s universe is the inverse-cube world.
EQ: v ∝ a⁻¹, T ∝ a² ⟺ U ∝ r⁻², F ∝ r⁻³
Walter Russell’s planet laws, speed falling as the inverse of distance and period growing as its square, are wrong for the solar system. They are not random: by mechanical similarity they belong together, and together they describe an inverse-cube force. In that world a nudged circular orbit never returns to its far point; it spirals. General relativity has exactly that steepness at six gravitational radii, the innermost stable circular orbit. His cosmic-pendulum wheel is, separately, the phase portrait of an oscillator.
CLOSED: The mathematics is exact; the claim that this is what Russell saw is a reading (H). His masses, charge sign and periodic table fail.
REF: What Russell Saw · What Russell Saw §§2, 5; Newton, Principia I.45 · orbit integration; symbolic scaling

## B171 · L1 → L2 · theorem

SAY: The transport is normal in its own metric; its non-normality belongs to the frame.
EQ: A = P W D T P W
The four-body transport looks non-normal in the Frobenius frame. It is the free scaling TH + HT, which is self-adjoint in the kinetic metric, compressed onto trace-zero tangents by a projection that is orthogonal in that same metric. So its spectrum is real and its eigenprojectors are orthogonal with norm one; the Frobenius commutator measures the frame, not the operator.
CLOSED: At the wall, where g W stops being a metric on the Gram tangent space.
REF: Black Hole v8.4 · §3.2, Theorem 4 · BH-LIFT-05, BH-NONNORMAL-04, BH-SPINE-09

## B172 · L3 → L5 · theorem

SAY: The cover keeps a sign the Gram observer cannot see.
EQ: a G = a reg + ½ dσ₃/σ₃
Two eigenvector signs live at the wall point, in different places. A complex loop of σ₃ flips the eigenvectors in the Gram frame, through a residue ½ that comes from the singular frame, and leaves them unchanged on the cover. A real loop in (σ₃, t₃) has to pass through the mirror configurations; there the self-adjoint lift turns its eigenline half a turn, a chart-free conical sign that no loop in w₃ ≥ 0 can reach.
CLOSED: A loop that does not encircle the wall point returns +1 in every chart.
REF: Black Hole v8.4 · §3.3, Theorem 10 · BH-EP-SPINOR-04, BH-LIFT-05

## B173 · L7 → L2 · theorem

SAY: Majorana stars fix the Jordan form of the Weyl operator; Kerr is type D.
EQ: ψ Q (z) = n(z)ᵀ Q n(z)
A Weyl tensor acts on self-dual bivectors as a traceless complex symmetric 3×3 matrix Q, and its four principal null directions are the roots of one binary quartic. How the stars coincide fixes how Q fails to diagonalise. A double star is a Jordan block, unfolded linearly when the star splits; two double stars — Kerr — are a diagonalisable degeneracy that splits quadratically.
CLOSED: Beside a transport operator the comparison is of Jordan structure and unfolding exponents only; a Weyl tensor is not a transport operator.
REF: Black Hole v8.4 · §3.4, Proposition 11 · the correspondence is classical · BH-PETROV-06; stars-to-Q map rebuilt independently

## B174 · L5 → L7 · measured

SAY: A mirror-fixed object keeps only its even readings.
EQ: ⟨K⟩ N (q⁻¹) = conj ⟨K⟩ N (q)
Replacing q by q⁻¹ mirrors a knot and conjugates its quantum invariant at a root of unity. The amphichiral figure-eight is its own mirror: its Kashaev invariant is real and grows at the rate of its hyperbolic volume. The chiral torus knots are carried to their conjugates, with signatures of opposite sign, and grow only like N 3/2 ; for 8₁₉ the constant in front repeats with period 16 in N.
CLOSED: Readings odd under the mirror — signature, imaginary part, the handed part — vanish on a fixed object and say nothing there.
REF: Black Hole v8.4 · §3.6, Proposition 12 · 8₁₉ period-16 constant measured there · BH-KNOT-08, BH-KNOT-14; 4₁ and trefoil recomputed

## B175 · L3 → L7 · theorem

SAY: A boundary that returns nothing is a matched load; the horizon is one.
EQ: I − S b *S b = 4(WV b )* Herm L (WV b )
Eliminate the interior of any passive operator and the boundary impedance inherits passivity, with no normality assumed. Its Cayley map is a contraction, and the deficit is exactly the interior’s dissipation pulled back to the boundary. Zero reflection is the matched load Z b = I. The membrane horizon carries a surface resistivity equal to the impedance of empty space, so in this calculus it returns nothing.
CLOSED: No reflection is not full absorption, and an impedance says nothing about causality; the horizon reading is structural.
REF: Black Hole v8.4 · §4.2, Proposition 13 · membrane resistivity from Damour; Thorne, Price and Macdonald · BH-SPINE-09, BH-MATCHED-12

## B176 · L5 → L7 · theorem

SAY: The outside half of a Hawking pair is thermal and blind to the pair; its offset is ω/T H .
EQ: τ = log P(empty)/P(full) = ħω/k B T H
Trace the inside partner out of a Hawking pair and the outside mode is exactly thermal, whatever phase sits on the pair. The pair itself beats the CHSH bound at every frequency, so no locally carried record could reproduce it. For a fermion pair the outside record has an exact zero point: its log-odds of empty against full is ω/T H for every pair phase.
CLOSED: The offset fixes only the ratio ω/T H , never an absolute scale; a bosonic mode has no “full” state.
REF: Black Hole v8.4 · §5, Proposition 14 and eq. (offset) · CHSH value from Chen et al. 2002 · BH-BELL-11, BH-OFFSET-15

## B177 · L2 → L7 · theorem

SAY: The ISCO is a spectral wall: a Jordan block where gravity reaches the inverse cube.
EQ: ½V″(r₀) = (r₀ − 6)/(r₀³(r₀ − 3))
Nudge a circular orbit of the Schwarzschild exterior and the wobble generator squares to −½V″ times the identity. Outside six gravitational radii its eigenvalues are an imaginary pair; inside they are a real pair, growth and decay; at the innermost stable circular orbit the generator is nonzero with square zero. Read through the Newtonian ratio ω r ²/Ω² = 3 − p, that is exactly where gravity’s effective power reaches the inverse cube.
CLOSED: This is the orbit family’s generator, not the horizon; the horizon is a geometric fold (B179).
REF: Black Hole v8.4 · §6.1, Proposition 15 and eq. (cube) · BH-ISCO-10, BH-ISCO-CUBE-17

## B178 · L2 → L5 · measured

SAY: Climb or swap: how loops permute a family of exceptional points labels the family.
EQ: loop around the first n: (1 2)(3 4) ··· (2n−1 2n)
Every square-root exceptional point exchanges one pair under one loop. A family of them can connect in two ways. In the Sun’s dynamo ladder each birth point joins its own pair, so a loop around several gives separate swaps and the least-damped mode never moves. In the near-extremal Kerr cascade neighbouring points share modes, so a loop carries the fundamental up the overtones.
CLOSED: A mode leaving the tracked window breaks the labelling; only labelled modes are counted.
REF: Black Hole v8.4 · §6.1 · Kerr cascade: Cavalcante, Richartz and Carneiro da Cunha 2025 · BH-SUNLADDER-16b, rerun

## B179 · L3 → L7 · reading

SAY: A horizon’s static base and the coplanar wall share one fold normal form; only κ differs.
EQ: ds² = dX²/(4c²X) = dλ²/c²
Written in the lapse N, the static base of a Schwarzschild exterior has a metric coefficient diverging like 1/(4κ²N); written in λ = √N it is finite and even. The coplanar wall of four-body shape space does the same with c = 1. Both are the fold normal form, the generic look of any smooth metric read through a square, so the match is structural: κ is physical, our c is a normalisation, and nothing on our side goes null.
CLOSED: At an extremal horizon proper distance diverges logarithmically and the lapse is exponential in it: there is no fold.
REF: Black Hole v8.4 · §7.3 · the doubling across the horizon follows the spacetime Penrose-inequality manuscript · BH-FOLD-PARALLEL-01, BH-ISCO-CUBE-17

## B180 · L1 → L0 · theorem

SAY: Fisher information is eight times the shape kinetic energy.
EQ: F Q = 4 g(Ġ, Ġ) = 8K
With its kinetic metric, four-body shape space is the state space of a real qutrit, ρ = G. Read that way, the quantum Fisher information of a moving configuration is eight times its shape kinetic energy, the distance to the coplanar wall is a Bures angle, and fidelity is the Gram observer: a configuration and its mirror image have fidelity exactly one.
CLOSED: Fidelity, like every function of G, cannot tell a configuration from its mirror image; only the oriented cover can.
REF: Black Hole v8.4 · §3.8 · BH-QUTRIT-18

## B181 · L3 → L7 · measured

SAY: Gravity holds a flat configuration flat: ω² = 2 ∂V/∂w₃.
EQ: ω² = ∂²V/∂σ₃²|₀ = 2 ∂V/∂w₃|₀
Any potential built from mutual distances is a function of the Gram matrix, so through the fold it depends on σ₃ only through w₃ = σ₃²: the coplanar wall is always a transverse critical point, with stiffness twice the slope in w₃. For four equal masses Newtonian gravity stiffens toward the plane at every sampled flat configuration, while like charges push out. A thin disk held by a vertical field gives the disk’s own frequency exactly.
CLOSED: The sign for gravity is measured on samples, not proved; at a collision the slope diverges.
REF: Black Hole v8.4 · §3.7, eq. (stiff) · BH-QUTRIT-18; null-lift stiffness recomputed

## B182 · L5 → L7 · theorem

SAY: Delay is not trapping: a slow return and no return differ only in the limit.
EQ: ẋ = 𝒫 − (κ + a)x + by, ẏ = ax − by
A slow return and no return look identical over any finite observation. With any return rate b > 0, all of an impulse eventually leaves, after a mean residence time (1 + a/b)/κ that grows without bound as b shrinks. At b = 0 a fixed share a/(κ + a) never leaves. Storage decides how long; the return channel decides whether.
CLOSED: This is a conditional energy model, not a simulation of a star or a black hole.
REF: Black Hole v8.4 · §4.5 · BH-SPINE-09

## B183 · L2 → L5 · theorem

SAY: Non-normality has an opposite: the energy of the anti-parallel field.
EQ: ⅛‖H² − H*²‖² F = Σ E ‖D i + A ij D j A ij *‖² F
The connection energy compares HH* with H*H. The other natural comparison is H² against H*², and on the same graph operator it is exactly a second edge energy with a plus sign where the first has a minus. It vanishes when the field is anti-parallel: flipped across every edge by the transport. Same carry, same proof, opposite zero.
CLOSED: With non-unitary edges the factor A ij no longer leaves the norm; the edge sum then carries weights and orientation.
REF: Connection Energy v16 · §1 eq. (4) · random graphs, full-matrix comparison

## B184 · L2 → L6 · theorem

SAY: The two books are the halves of one product: a fixed budget and a signed trace form.
EQ: E⁻ + E⁺ = 2Σ i deg(i)‖D i ‖² = 2‖DA‖² · E⁻ − E⁺ = 2 Re Tr (DA)²
Put X = DA. Its Hermitian half is ½[D, A] and its skew half is ½{D, A}, so the connection energy and its opposite are twice the squared norms of the two halves. They add to a budget that does not depend on the transport at all. Their difference is the indefinite trace form Re Tr X², the same split as the gravity ledger’s positive and negative books, and its sign says which half wins.
CLOSED: The budget is an identity of a fixed field, not a conservation law: when the field itself changes, the budget changes with it.
REF: Connection Energy v16 · §2 eqs. (budget), (diff); Gravity Ledger ed. 6 Proposition 15 · random graphs, full-matrix comparison

## B185 · L1 → L0 · theorem

SAY: Both books are Born sums over the transport.
EQ: E ∓ e = Σ a,b W ab (λ a ∓ μ b )², W ab = |⟨a|A ij |b⟩|²
Diagonalise the two ends of an edge. The connection energy is the squared jump of the eigenvalue across the edge, weighted by the Born probability that an eigenstate carried by the transport lands in each eigenstate at the far end; the opposite is the same sum of squared sums. On fields of rank-k subspaces the two books are 2k times the improbability and the probability of the transition. Balanced books mean a zero cross-moment, not independence.
CLOSED: For a non-unitary edge map the weights are not stochastic and the reading has no probabilistic meaning.
REF: Connection Energy v16 · §1 “The Born reading”, eqs. (born), (pborn) · random edges

## B186 · L2 → L2 · theorem

SAY: The sector flip is a quarter turn, and it swaps the two halves.
EQ: ΓA = i UAU*, U = e −iπΓ/4 · Tr X² + Tr(ΓX)² = 2Tr B²
Let a sign Γ be +1 on one sector and −1 on the other. On coupling that crosses the sectors, multiplying by Γ exchanges the Hermitian and skew halves exactly, keeps the self-commutator as a matrix, and reverses the trace form. It is not a reflection: it is a unitary change of frame followed by a right-angle turn of the spectrum. What it cannot move is the coupling inside a sector, and 2Tr B² is exactly the shortfall.
CLOSED: No single sign need exist for a family: σ z , σ x and J have no common anticommuting sign.
REF: Connection Energy v16 · §2 “The sector flip”, eqs. (defect), (quarter) · random matrices

## B187 · L5 → L3 · theorem

SAY: Odd loops frustrate the opposite; the double cover holds both books as one.
EQ: ker E⁺ ≅ {X : (−1) ℓ(C) W C XW C * = X for every loop C}
The opposite book is the connection energy of the transport with every edge negated, so a loop of length ℓ picks up the sign (−1) ℓ . An even loop asks what the connection energy asks; an odd loop with trivial holonomy admits no anti-parallel field at all. On a bipartite graph a sign flip on one side swaps the two books. On the bipartite double cover, even fields feel the connection energy and odd fields feel the opposite, with no cross term.
CLOSED: A holonomy that carries its own sign rescues an odd loop: a half-turn σ z leaves a two-dimensional set of anti-parallel fields.
REF: Connection Energy v16 · §3 eqs. (antikernel), (swap), (cover) · cycles, kernels, random cover

## B188 · L1 → L7 · theorem

SAY: Balancing both books on an odd loop needs a third dimension; then the pentagon reaches √5.
EQ: min Σ e p e = (N/2)(1 − cos π/N) in ℂ² · 0 in ℝ³
For rank-one projector fields, an edge has equal books exactly when the two lines are orthogonal. Around an odd cycle with trivial transport that is impossible in ℂ², whose floor is the ground state of the antiferromagnetic ring, and possible in ℝ³. On the triangle the three lines are one complete measurement, whose Born weights add to one; on the pentagon they are the Klyachko–Can–Binicioğlu–Shumovsky configuration, whose weights reach √5, above the bound 2 of any non-contextual assignment.
CLOSED: A prescribed nontrivial transport changes the odd-cycle obstruction; the structural link to contextuality is a comparison, not one theorem with Gleason’s.
REF: Connection Energy v16 · §3 “Balance on every edge, and the third dimension”; KCBS 2008 · minimisation; exact pentagon

## B189 · L3 → L7 · theorem

SAY: One scalar edge is one reflecting step.
EQ: E⁻/E⁺ = Γ², Γ = (d i − d j )/(d i + d j ) = tanh(½ ln d i /d j )
On a scalar edge the two books are (d i − d j )² and (d i + d j )². Their ratio is the square of the coefficient of a wave meeting a step between impedances d i and d j , and their difference is the transmitted part of the flux balance. A matched edge has no connection energy; a positive semidefinite field can never have more connection energy than opposite on any edge.
CLOSED: Exchanging the ends negates Γ and leaves both books unchanged: the books do not say which end is larger.
REF: Connection Energy v16 · §4 eqs. (gamma), (boost), (passive) · random edges

## B190 · L1 → L1 · theorem

SAY: Every edge obeys a complementarity relation, P² + V² + L² = 1.
EQ: P e = (‖a‖² − ‖b‖²)/s, V e = (E⁺ − E⁻)/(E⁺ + E⁻), L e ² = 4(‖a‖²‖b‖² − ⟨a,b⟩²)/s²
Read the two ends of an edge as the two paths of a which-way experiment. Then P says which end carries more, V is the normalised difference of the two books, and L is the Gram determinant of the two blocks, the concurrence of the path with the field; the three square to one. Scalar edges sit on the circle P² + V² = 1. Matrix edges fill the disc, and the depth below the circle is internal dimension.
CLOSED: P and V are invariant under a common scaling of both ends; the relation does not fix absolute size.
REF: Connection Energy v16 · §4 eq. (duality); Jakob–Bergou 2010 · random edges

## B191 · L2 → L5 · theorem

SAY: A constant is invisible to the connection energy; the opposite records it.
EQ: [H + cI, (H + cI)*] = [H, H*] · (H + cI)² − (H + cI)*² = H² − H*² + 4cA
Split each block into its trace and trace-free parts. Transport keeps both, so each book splits with no cross term, and a uniform constant costs nothing in the connection energy while adding 4rc² per edge to the opposite. At the level of the operator the commutator is blind to H + cI, and the opposite moves by exactly 4cA. This is why the opposite was introduced: it gives the offset a book to be written in.
CLOSED: Centering moves the balance point: centered rank-k projectors in ℂ r balance at ρ = k/r, uncentered ones at ρ = 0. The background must be declared before balances are compared.
REF: Connection Energy v16 · §5 eqs. (const), (shift), (onesite), (centered) · exact identities, random fields

## B192 · L4 → L4 · theorem

SAY: The opposite has a gap exactly when every component holds an odd cycle.
EQ: ⅛‖H² − H*²‖² = dᵀQ w d ≥ λ min (Q w )‖d‖² · λ min (Q w ) = 0 ⇔ a bipartite component
With one number per vertex the connection energy is the Laplacian form and the opposite is the signless Laplacian form. The first needs the constants projected away before it has a gap; the second needs nothing, and its least eigenvalue is zero exactly on bipartite components. The same incidence structure decides what the edge books fix: on a graph with an odd loop they return every vertex norm, on a bipartite graph one alternating direction stays invisible.
CLOSED: On a bipartite component the opposite has a zero mode, the alternating field, and gives no bound.
REF: Connection Energy v16 · §6 eq. (scalar); signless Laplacian (Desai–Rao, Cvetković) · random graphs

## B193 · L3 → L5 · theorem

SAY: On an odd ring the two books take turns, and together they cut the worst frustration to a quarter.
EQ: min E⁻ = min w 4N(1 − cos((d − 2πw)/N)) · min E⁺: the same with d ↦ d + Nπ
Put an in-plane field on a ring of N sites and turn the plane by d/N on each edge. The opposite book is the same ring with the twist shifted by Nπ. For even N that shift is whole turns and the floors coincide; for odd N it is a half turn, so whatever twist frustrates one book leaves the other nearly free.
CLOSED: The frustration comes from the real plane: a complex rank-one field escapes a single loop entirely (B194).
REF: Connection Energy v16 · §7 eqs. (ring), (ringborn) · closed form and minimisation

## B194 · L3 → L1 · theorem

SAY: One loop never frustrates a complex subspace field; two incompatible loops do.
EQ: bow tie at a vertex: min E⁻ = 6 − 3√3 · sharing an edge: 4 − 2√2
A single unitary holonomy has invariant subspaces of every rank, so transporting one of them around the graph makes the connection energy vanish. Two loops frustrate only when their holonomies share no invariant subspace. With σ x and σ z on two triangles the least energies of rank-one fields in ℂ² are 6 − 3√3 at a shared vertex and 4 − 2√2 along a shared edge; make both holonomies σ z and the floor is zero again.
CLOSED: This is distinct from the first obstruction, a holonomy that is not diagonalisable with unimodular spectrum.
REF: Connection Energy v16 · §7 eq. (bowtie) · minimisation

## B195 · L5 → L2 · theorem

SAY: The two ends of one zeta pencil are the two books.
EQ: K ρ (u) = I − uA ρ + u²(Deg − I) · K(+1) = L⁻, K(−1) = L⁺
The twisted Ihara zeta of a graph has poles at u = ±1 whenever there are more edges than vertices, so the zeta itself is not the energy at either end. Its Bass pencil is: with the transport induced on End(E), the pencil at +1 is the connection-energy operator and at −1 its opposite. Replacing u by −u multiplies every prime’s holonomy by (−1) length , the parity of B187, and the double cover’s zeta is ζ(u)ζ(−u).
CLOSED: These are graph primes, closed non-backtracking walks, not prime integers.
REF: Connection Energy v16 · §8 eqs. (bass), (ends), (endforms), (signflip), (coverzeta) · random graphs

## B196 · L2 → L5 · theorem

SAY: A zeta zero leaves the circle exactly when its prime-trace recurrence has a minimal solution.
EQ: t ℓ = c t ℓ−1 − t ℓ−2 , c = λ/√q · minimal solution ⇔ |λ| > 2√q
Each eigenvalue of the twisted adjacency leaves its share of the prime counts as a three-term recurrence. Off the Ramanujan bound the recurrence has a geometrically minimal solution, and by Pincherle’s theorem its continued fraction converges to the dominant root; on the bound it creeps in like 1/n; inside it never settles. So a zero of the zeta leaves the circle |u| = 1/√q exactly when its eigenvalue’s recurrence has a minimal solution, and at the coalescence the recurrence’s companion is a nonzero nilpotent.
CLOSED: This restates the graph Riemann hypothesis; it proves no case of any Riemann hypothesis.
REF: Connection Energy v16 · §8 eqs. (circle), (primetrace), (pincherle), (companion); Pincherle, Gautschi · continued fractions on graph spectra

## B197 · L5 → L4 · theorem

SAY: The triangle’s first prime keeps the cubic record that both books erase.
EQ: ζ φ (u) −1 = 1 − C₃u³ + u⁶, C₃ = 2cos3φ · e₃ = d³ − 3dt² + t³C₃
The two books are quadratic. A Hermitian circulant on a triangle has its quadratic data in d and t, and its third invariant only through cos 3φ, the coefficient of the triangle’s primitive cycle. So (d, t, C₃) recover the spectrum, and two fields with the same books can carry different spectra. A scalar phase on the edges is lost to the induced transport; a noncentral rank-two transport keeps it.
CLOSED: No prime here generates masses; the triangle supplies a coefficient, not a selection rule.
REF: Connection Energy v16 · §8 Theorem 3, Proposition 4; Brannen’s circulant · random circulants, exact

## B198 · L7 → L5 · theorem

SAY: At a good prime the Frobenius edge keeps a p ² and erases its sign; the twist count keeps it.
EQ: E⁻ p = 4p − a p ², E⁺ p = a p ² · Γ p = a p /(p + 1) = tanh(τ p /2)
Put normalised Frobenius on one edge with the field √(p/2)σ x at both ends: the books are 4p − a p ² and a p ² on the budget 4p. At an odd prime they never balance, since a p ² = 2p has no integer solution. The books depend on a p ² only, because U and −U induce the same transport; the curve and its local quadratic twist are the two ends of a scalar edge whose coefficient a p /(p + 1) keeps the sign.
CLOSED: U p is a representative of a conjugacy class, not a physical inner product or time evolution; nothing here bears on rank or on the Birch–Swinnerton-Dyer conjecture.
REF: Connection Energy v16 · §9 Theorems 5–6, Proposition 7; Hasse, Sato–Tate, LMFDB 37a1 · point counts at every good prime < 1000

## B199 · L3 → L3 · theorem

SAY: One wall where the trace form vanishes: the spinning key, critical damping, the ISCO.
EQ: T² = q(T)I, q = ½(‖Herm T‖² − ‖Skew T‖²) · q = 0, T ≠ 0 ⇔ a nonzero nilpotent
Every real traceless 2×2 matrix squares to a multiple of the identity, and that multiple is the trace form: positive gives a growing and a decaying mode, negative gives turning, zero with T ≠ 0 gives a Jordan block. The spinning key, the damped oscillator at critical damping, the circular orbit at the ISCO, the four-body block in its Gram chart and the companion of the prime-trace recurrence all meet the same wall. For the oscillator, the asymptotic decay rate has its single maximum exactly there.
CLOSED: Equal books on a graph are not the wall: σ z and σ x on one edge have E⁻ = E⁺ = 4 and four distinct eigenvalues. At a finite tolerance an underdamped response can finish first.
REF: Connection Energy v16 · §10 eqs. (qwall), (key), (osc), (rate), (finitenorm) · exact; matrix exponentials

## B200 · L3 → L7 · derived

SAY: Koide’s relation is the balance of the centered books on one plane.
EQ: Q = Σm/(Σ√m)² · h²/s² = 3Q − 1 · (E⁻ W , E⁺ W ) = (2(1 − ρ K ), 2ρ K ) = (1, 1) at Q = ⅔
Write the square-root masses as a democratic part s and a spread h. Koide’s Q = ⅔ is exactly h = s: a null cone, a nonzero nilpotent Z, a damped oscillator at critical damping, and a pair of centered books (1, 1) on the plane of √m and (1, 1, 1). The measured pole masses sit on it within the τ-mass uncertainty. The balance fixes the cone, not the point: the cubic invariant e₃, the triangle’s C₃, stays free.
CLOSED: This is a conditional reformulation, not a derivation: generator, shift, resource and objective are all assumptions. Full dephasing gives ρ = ⅓ for every triple, and running masses are a different object.
REF: Connection Energy v16 · §10 eqs. (koideq), (koidebooks), (koideosc), (e3); Koide 1982–83, Foot, Brannen; PDG masses · exact algebra; measured masses

## B201 · L2 → L7 · theorem

SAY: Along the relaxation flow both books fall, and the total drained is the departure from normality.
EQ: dE⁻/dt = −‖[C, K]‖², dE⁺/dt = −‖CK + KC‖² · 32∫E⁻ dt = ‖K(0)‖² − Σ|λ|²
The author’s relaxation flow drives an operator toward normality without moving its eigenvalues. Both books are nonincreasing along it, with exact squared-norm derivatives. The connection energy drains to zero, and its time integral is Henrici’s departure from normality; the opposite falls to the part the spectrum itself keeps, ½Σ(Im λ²)².
CLOSED: The flow leaves the graph class with unitary edges at once; it does not force E⁻ = E⁺, select a wall, or bound physical transient gain.
REF: Connection Energy v16 · §2 Theorem (two monotone defects), Proposition (global existence, normal limit set, exact budget); FOFT Theorems 8.1–8.2 · ODE integration, finite differences

## B202 · L1 → L7 · theorem

SAY: Both books are blind to which way an edge runs; the resolvent is not.
EQ: E ∓ (Hᵀ) = E ∓ (H)
Transposing an operator reverses the direction every coupling carries signal, and changes neither book: both self-commutator and opposite are transposed, so their norms are equal. The resolvent sees the difference at once: a one-way block transfers from site 1 to 2 and not back, and its transpose does the opposite. Direction is a record the books do not keep.
CLOSED: The books are not a transfer measurement; reciprocity and its breaking are read from the resolvent or the response.
REF: Connection Energy v16 · §11 eq. (transpose) · exact; random matrices

## B203 · L5 → L5 · theorem

SAY: The book ratios fix the route; the signs fix the endpoint.
EQ: L rec = 2Σ|r j | = 2Σ artanh √(E⁻ j /E⁺ j ) · D end = 2|Σr j |
Along a chain of scalar edges the ratio of the two books on each edge fixes the size of each step but not its direction. The sizes add to the route length; the endpoint distance needs the signs, and the two differ by exactly four times the smaller of the forward and backward totals. Out by 0.4 and back by 0.4 has route 1.6 and endpoint 0.
CLOSED: Full absolute book pairs carry more than the ratios: for positive vertices they fix the path up to the stated exchanges.
REF: Connection Energy v16 · §11 eqs. (route), (routebooks); VOTKP Proposition 19.2 · exact; random chains

## B204 · L4 → L5 · theorem

SAY: The boundary sets the sign of the offset: it flips when the two residuals trade places.
EQ: e τ B+x = e τ B s₀/s₁ · protected interior: τ B+x = log(s₀/s₁)
Add one site to a block. The offset changes by the log of two Schur residuals of that site, the empty-side one over the full-side one. When the interior is protected, so its full and empty determinants are equal, the whole offset is that one ratio: the interior has no say, and the sign flips exactly when the two residuals trade places. In the Rice–Mele chain this happens every time the block grows by two sites.
CLOSED: Without protection the interior offset τ B carries over; the identity still holds but the sign is shared.
REF: Connection Energy v16 · §11 eq. (boundaryflip); Offset v31 Theorem 8 · 50-digit covariance

## B205 · L5 → L7 · measured

SAY: Rice–Mele and Kitaev are opposite chains for the self-dual mode.
EQ: Rice–Mele: ν = ½ in odd blocks only · Kitaev: two modes → ½ at every length
In the Rice–Mele chain particle number is kept, and a mode sits exactly at the self-dual point ν = ½ only in odd blocks; a small staggering tips it and the offset appears. In Kitaev’s chain part of the hopping is replaced by pairing, which the phase turn c ↦ ic reverses: the sign-twisted transport of the opposite book. There the Nambu spectrum is always paired, two modes approach ½ at every length in the topological phase, and the offset can never show.
CLOSED: Only the doubled (Nambu) form of the Kitaev log-odds is computed here; its many-body version is open.
REF: Connection Energy v16 · §11 “The self-dual mode and its opposite”; Kitaev 2001; Rice–Mele 1982 · exact diagonalisation

## B206 · L1 → L4 · theorem

SAY: Three overlaps of two subspaces, and the books see only the first.
EQ: ρ = (1/k)Σc a , F = ((1/k)Σ√c a )², D = Πc a · D 1/k ≤ F ≤ ρ
For two rank-k subspaces with squared principal cosines c a , the two books read only the mean ρ. The squared Uhlmann fidelity F and the squared Slater overlap D are further records, ordered below it, and the gap ρ − F is exactly the variance of the cosines. Even all pairwise overlaps miss the orientation of a loop: three lines with every overlap ½ can carry Bargmann invariants (1 + i)/4 or (1 − i)/4.
CLOSED: The first k power sums Tr(PR) j fix every c a , so the hierarchy is complete at that order; the books stop at j = 1.
REF: Connection Energy v16 · §11 eqs. (overlaps3), (hierarchy), (bargmann); Uhlmann, Bargmann · exact; random

## B207 · L3 → L7 · reading

SAY: The doubled Schwarzschild slice reads as the two books of one scalar edge.
EQ: (1 + λ)ψ/2 = 1, (1 − λ)ψ/2 = a/ρ · λ = tanh(½ log ρ/a)
To prove rigidity, the Penrose-inequality argument doubles the static slice with the conformal factors ((1 ± λ)/2)⁴. On the isotropic Schwarzschild slice one sheet is flat space and the other is its image under the inversion ρ ↦ a²/ρ. Read (1, λ) as a scalar edge: (1 ± λ)/2 are the half-amplitudes of its two books, λ is the tanh of half a log-ratio, and the inversion is the sign flip that swaps the books.
CLOSED: A doubled metric is not a field on a graph: no Penrose-type inequality follows, and no identification of the geometries is made.
REF: Connection Energy v16 · §12 eq. (bml); Bunting–Masood-ul-Alam 1987 · exact

## B208 · L4 → L5 · theorem

SAY: A record moves no faster than twice the square root of the weight.
EQ: τ̇² ≤ 4gS, S = Tr[(C(I−C))⁻¹]
The offset is the log-odds of a cut, and its rate is the Hilbert–Schmidt inner product of the velocity with the projected gradient of the offset. The bound is therefore Cauchy–Schwarz and nothing else: for an orthogonal projector the velocity is P-off-diagonal, so only T = [P,[P,F]] can pair with it, and ‖T‖² = 2S. Two preparations sit on it, in opposite directions — the two signs of the alignment.
CLOSED: Drop orthogonality (P ≠ P*) and the bound fails — B210 measures where. Equality is a separate question (B209).
REF: Operator-First Atlas v5 · Weight between and exit line v4, Thm 3.8 and Prop 3.9 · WPMK thm:osl · audit: results/scripts/sat_converse.py

## B209 · L4 → L4 · theorem

SAY: The bound is tight exactly when the velocity lies along the projected gradient.
EQ: R = ⟨Ṗ,T⟩² / (‖Ṗ‖²‖T‖²) = cos² ∠(Ṗ,T)
Saturation is not a property of the census, the offset or the coupling; it is the statement that the velocity is aligned with [P,[P,F]]. In two levels with a transverse Hamiltonian the alignment is forced by the data, which is why the exhibit looks canonical rather than curated. With an oblique component it is not forced: two states with identical four data give 44/93 and 4/31.
CLOSED: The data determine the ratio when the data-fibre carries a single value: v_z = 0 (transverse), nu = 1/2, maximal coupling g = |v|^2, or a fibre with only one admissible branch. They do not in general — and an oblique H is not automatically a failure: with v = (1,0,1) at nu = 3/4, g = 1 both fibre states give R = 2/3. At n >= 3 failure is generic but not universal (transverse H at nu = 1/4 gives R = (4g - |chi|^2)/(3g) for every state). All statements need g > 0, 0 < nu < 1 and H Hermitian.
REF: Operator-First Atlas v5 · Weight between and exit line v4, Prop 3.9 · audit: results/saturation_hunt.md, results/scripts/sat_converse.py

## B210 · L5 → L3 · theorem

SAY: Without self-adjointness the bound fails, and S stops being a norm.
EQ: τ̇² = 625/16 > 4gS = 5009/200
The proof needs S = ‖PFQ‖² = ‖QFP‖², a fact about orthogonal projectors. Off that locus S and the norm of the off-diagonal part of F are unrelated — median discrepancy 4.1 over 300 random idempotent cases — and the bound fails. What survives is Cauchy–Schwarz against the whole velocity space V, not against the two blocks separately: their ranges are not mutually orthogonal once P ≠ P*, and the cross terms carry the constant. K is not a function of C, so no census-only functional can be sharp.
CLOSED: Sharp off the locus but not computable from the census; the best C-only repair is K ≤ ‖[C(I−C)]⁻¹‖ F ², valid and loose. On the orthogonal locus K = 2S and the two agree; in the family P(c,b) with b REAL the exact constant is K = (b⁴+t²)/(t²Δ). For complex b that form fails — it can exceed ‖F‖² — and the repair is β = |b|² in place of b².
REF: Operator-First Atlas v5 · MTOD eq. (4) / WPMK Thm 8 · FAILURES A1 · audit: results/nonnormal_speed_limit.md, results/scripts/nonnormal_bound.py, nn_sharp.py

## B211 · L3 → L4 · theorem

SAY: Off the orthogonal locus the census has no quarter bound, and an eigenvalue is not a level.
EQ: λ = ν(1−ν): every λ ∈ ℂ is attained
With an idempotent cut, Y A = A − A² = ν(1−ν) and the eigenvalues of Y A are the image of those of A, with algebraic multiplicity; no positivity is used. But the image of ℂ under ν ↦ ν(1−ν) is all of ℂ, so there is no quarter bound to inherit: the boundary coordinate √(1−4λ) leaves the disk, and past λ = ¼ it is imaginary. Orthogonality is what restores λ ∈ [0,¼] and |Γ b | ≤ 1. What survives opening is the algebraic-multiplicity statement, which is weaker than it sounds: a defective block can carry two counted levels and one eigenvector.
CLOSED: Sharp as stated: every λ is attained by the dilation C(A) for arbitrary A, so no further restriction exists. On the orthogonal locus λ ∈ [0,¼] and the wall chart of B124 applies.
REF: Operator-First Atlas v5 · Weight between and exit line v4, Thm 4.1 · audit: results/scripts/nn_census.py, results/wall_exact.md

