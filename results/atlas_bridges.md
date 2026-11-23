## B1 [theorem] L1 → L2
Curvature cannot exceed what the metric affords.
EQ: 4 det g ≥ |Ω|²
SUB: Q ij = Tr(Π∂ i Π∂ j Π) = g ij − (i/2)Ω ij · Π = Π †
CAP: 
say: The quantum geometric tensor of an occupied subspace splits into a metric and a curvature. Twisting is not separately budgeted: it is paid for out of the same capacity that measures distance between subspaces. The bound is Cauchy–Schwarz on a 2×2 Gram matrix, and it inherits that hypothesis: definiteness of the pairing is what makes it hold.
closed: Closed when Drop self-adjointness and the guarantee goes: B23 and B54 measure where, and B91 finds the locus. Equality is a separate question (B60).
why: For an orthogonal projector Q ij = ⟨v i , v j ⟩ with v i = (1 − Π)∂ i Π·Π, so Q is a Hermitian positive semidefinite 2×2 matrix. Its determinant is g₁₁g₂₂ − |g₁₂ − (i/2)Ω₁₂|² = det g − Ω²/4 ≥ 0.
witness: 300 random Hermitian families of sizes 2–5, a random band each: no violation (smallest relative margin -3e-15). The 62 two-band points sit on the line; larger systems fall below it.
REF: Gravity Ledger Ed. 6 · Universal Projector Geometry v3.2 · Gravity Ledger Ed. 6 Theorem 3 · UPG v3.2 Theorem 6.1 · Dirac Time v3 Theorem P1 · random families, finite differences

## B2 [theorem] L2 → L2
Normality is exactly commutation.
EQ: HHᵀ − HᵀH = −2[S, K]
SUB: H = S + K, S = ½(H + Hᵀ), K = ½(H − Hᵀ)
CAP: 
say: Split any real operator into its symmetric and skew parts. They commute precisely when the operator is normal, and the departure from normality is exactly twice their commutator. Where they commute the eigenvalues are the whole story; where they do not, the operator can amplify enormously while every eigenvalue sits safely damped.
closed: Closed when The identity measures non-normality; how much transient growth it buys depends also on the spectrum (B44).
why: With Hᵀ = S − K: HHᵀ − HᵀH = (S + K)(S − K) − (S − K)(S + K) = 2(KS − SK) = −2[S, K]. The symmetric and skew parts commute exactly when H is normal.
witness: 100 random real matrices of sizes 2–12 satisfy the identity to machine precision. Two operators with eigenvalues −0.3 and −0.5: the diagonal one never exceeds 1; the one with ‖[S, K]‖ = 25.5 reaches ‖e tH ‖ = 5.60 at t = 2.5.
REF: Operator-First Atlas v5 · FOFT v2 · Atlas v5 L2; FOFT v2 §8 · random matrices, matrix exponential

## B3 [measured] L2 → L3
Rigidity diverges as the fourth power.
EQ: σ min ∼ cos²θ ⇒ R = σ min ⁻² ∼ 1/cos⁴θ
SUB: ratio tests converge to exponent 2.000 · Gram of two directions meeting at the wall
CAP: 
say: Approaching the wall the smallest Gram eigenvalue falls as the square of the cosine of the approach angle. Rigidity is its inverse square, so it diverges as the fourth power. Ratio tests settle on exponent 2.000 for the eigenvalue, and nothing beyond ordinary positive-semidefinite algebra is needed.
closed: Closed when At a fold the same law reads as a Whitney normal form (B179); on the three-body sphere it is the exact sec⁴ϑ.
why: The Gram matrix [[1, sin θ], [sin θ, 1]] has smallest eigenvalue 1 − sin θ = cos²θ/(1 + sin θ), so σ min ∼ ½cos²θ as θ → π/2 and σ min ⁻² ∼ 4/cos⁴θ.
witness: Twelve approach distances from 0.3 to 10⁻⁴ radians: successive log-ratio exponents settle at 2.0000; the rigidity slope over the last six is -4.00000.
REF: Directional Transport Geometry · Ladder v4 · Directional Transport Geometry Lemma 10 · Ladder v4 Corollary 11.11 · ratio tests

## B4 [conjecture] L1 → L3
One metric, or five coincidences.
EQ: R₁ sin²θ₁ = R₂ sin²θ₂ · ½‖Π₁ − Π₂‖² F = Σ sin²θ i
SUB: the same squared sine in two places, or one metric in both
CAP: 
say: The squared sine in the refraction law may be the Grassmannian distance itself rather than the endpoint of five separate derivations. In each derivation ordinary stationarity yields a first power, √R sin θ, and the square arrives at a later step. That step is the one to audit; the conclusion has not failed a numerical test.
closed: Closed when The identity on the right is a theorem; the identification of the two squares is the open conjecture.
why: ½‖Π₁ − Π₂‖² = k − Tr(Π₁Π₂) = Σ(1 − cos²θ i ). The refraction law comes from Snell for the conformal metric R(dx² + dy²): √R sin θ is conserved, and the square is a choice of reading.
witness: 200 random 3-planes in ℝ⁷: ½‖Π₁ − Π₂‖² = Σ sin²θ i to 2e-15. The Euler–Lagrange paths of B30 conserve R sin²θ to 2e-11.
REF: Operator-First Atlas v5 · Atlas v5 L1/L3 · principal angles, path integration

## B5 [reading] L3 → L4
Without a boundary there is no list to count.
EQ: Π ↦ {ν k } requires ∂
SUB: C A = 1 A P1 A · census N(ε, A) = #{ν ∈ (ε, 1 − ε)}
CAP: 
say: The wall is what makes the census a definable object at all: with no interface there are no channels to enumerate. Restrict a gapped ground state to the whole system and every occupation is exactly 0 or 1; cut it and the shared channels appear, in a number set by the boundary. This rhymes with the rigorous statement that boundary charge is what makes the trace exist, and it is entered as a rhyme rather than as a derivation.
closed: Closed when The rhyme with boundary charge is a reading; the count itself is computed (B141 for its area law).
why: If A is everything, C A = P is a projector and its eigenvalues are 0 and 1, so the census is empty. A channel with ν strictly between needs support on both sides of a cut, and in a gapped state such channels are exponentially localized at the cut.
witness: Gapped ring of 200 sites (hoppings 1, 0.5), ε = 10⁻⁸: the whole ring has 0 channels (largest min(ν, 1 − ν) below 10⁻¹⁴); one interval has 8; two separate intervals, four ends, have 16.
REF: Operator-First Atlas v5 · Atlas v5 L3/L4; FOFT v2 §10.2 · free-fermion covariance

## B6 [theorem] L4 → L5
Entropy is membership ambiguity, counted.
EQ: S = Σ k H(ν k )
SUB: H(ν) = −ν log ν − (1 − ν) log(1 − ν) · channels near certainty contribute nothing
CAP: 
say: Summing the binary entropy of the boundary-channel occupations gives the entanglement entropy of a free-fermion region; this is established mathematics, imported with its hypotheses. Channels near certainty contribute nothing. The entropy lives entirely in the ones that cannot decide which side of the boundary they are on.
closed: Closed when For interacting states the reduced density matrix does not factorize and the formula is not exact.
why: In the eigenbasis of C A the reduced state of a Gaussian state is a product over channels, each a two-level system occupied with probability ν k ; entropy adds over a product.
witness: A ten-site chain at half filling, brute force on the 1024-dimensional Fock space: the Schmidt spectrum of the five-site half gives S = 0.810775752428; the five occupations give Σ H(ν k ) = 0.810775752428.
REF: Operator-First Atlas v5 · Atlas v5 L4 (Peschel 2003, cited) · Fock-space brute force

## B7 [theorem] L5 → L5
Unit-circle roots are where the integer may step.
EQ: σ K (ω) steps ⇒ Δ K (ω) = 0 and |ω| = 1
SUB: σ K (ω) = sign((1 − ω)V + (1 − ω̄)V T ) · the implication runs this way only
CAP: 
say: The Levine–Tristram signature is piecewise constant around the unit circle and can only change at roots of the Alexander polynomial lying on it. May, not must: the square knot has a double root there and a signature identically zero. Roots off the circle are irrelevant entirely, and no claim runs in the other direction.
closed: Closed when A root on the circle permits a step; it does not force one.
why: The signature of a continuous Hermitian family changes only where an eigenvalue crosses zero, that is where the determinant vanishes; det((1 − ω)V + (1 − ω̄)V T ) is a unit multiple of Δ(ω).
witness: Trefoil: σ = 0 then −2, stepping at θ/π = 0.3339 and 1.6668, the roots e ±iπ/3 of t² − t + 1. Figure-eight: roots off the circle, σ ≡ 0. Square knot: a double root on the circle and σ ≡ 0 over all 3000 sample points.
REF: Operator-First Atlas v5 · Atlas v5 L5 (Levine, Tristram) · signature scan

## B8 [measured] L5 → L2
A spectral question becomes a lattice question.
EQ: λ min (α, β) = 2π · dist((α, β), ℤ²)
SUB: √ of the twisted Laplacian on the unit torus · exact, not asymptotic
CAP: 
say: The peripheral gap is two pi times the distance from the holonomy point to the nearest integer point. Along a knot’s SU(2) arc the curve never touches the lattice; how close it comes is the whole of the answer, and an eigenvalue problem on the boundary torus reduces to a question about proximity.
closed: Closed when The arc coordinates (α, β) = (θ, φ)/2π are this rebuild’s; the source used its own normalization.
why: The twisted eigenfunctions are e 2πi((n + α)x + (m + β)y) with eigenvalue 4π²|(n + α, m + β)|²; the minimum over (n, m) is 4π² dist².
witness: Six random holonomies: √λ min of the 400 × 400 five-point Laplacian matches 2π · dist to 10⁻⁵ (e.g. 2.111638 against 2.111637); a dense real-space twisted matrix agrees with the Fourier form to 3e-12. On the figure-eight arc the closest approach gives a gap of 1.5330.
REF: Operator-First Atlas v5 · Atlas v5 L5 · finite-difference spectra

## B9 [theorem] L1 → L5
Around a defect, the winding is what survives.
EQ: wind = (1/2π) ∮ d arg Φ
SUB: stable where the spectral flow is not · the degeneracy has codimension two
CAP: 
say: Encircling a diabolical point, the stable invariant is the winding of the eigenvector phase rather than the spectral flow. The degeneracy locus has codimension two, so no eigenvalue crosses along a loop around it; the flow is zero on every such loop and cannot tell inside from outside. The phase winding can.
closed: Closed when The winding is defined up to gauge; its value on a closed loop is not.
why: H = xσ x + yσ y has eigenvalues ±√(x² + y²), which vanish only at the origin; the upper eigenvector is (1, e iφ )/√2 with φ the polar angle, so its relative phase winds once around the origin and zero times around any loop that misses it.
witness: Loop of radius 1 about the degeneracy: winding 1. Same loop shifted off it: winding 0. The gap is at least 2.0000 on both, so the spectral flow is 0 on both.
REF: Operator-First Atlas v5 · Atlas v5 L1/L5 · 2000-point loops

## B10 [measured] L5 → L6
Memory is stored in the moduli space.
EQ: R K (s, 0) = unit · Δ K (s²)
SUB: the constant term in u of the Riley polynomial; the unit is ±s 2k
CAP: 
say: The constant term in the deformation variable of the Riley polynomial is the Alexander polynomial itself, up to a unit. The vanishing loci agree because the polynomials agree, which is stronger than the roots merely lining up. The same test doubles as a referee: it rejects a wrong bridge fraction outright, which matters because the determinant alone does not identify a knot.
closed: Closed when At u = 0 the representation is reducible; the identity is the reducible end of the curve.
why: At u = 0, ρ(b) is diagonal and ρ(a) upper triangular, so the relation reduces to the abelian one; its residue is the Fox-calculus derivative of the relator, which is Δ(s²).
witness: Eleven two-bridge knots, Δ computed independently by Fox calculus: the ratio is the unit 1 for 3₁, −s² for 5₂, s⁴ for 7₂, and so on, exact in sympy; numerically to 5e-16. The fraction 7/1 has the same determinant as 5₂ and leaves a ratio that is not a unit.
REF: Operator-First Atlas v5 · Atlas v5 L5/L6 (Riley 1984) · symbolic identity

## B11 [theorem] L6 → L6
Volume is a sum of dilogarithms.
EQ: Vol(M) = Σ j D(z j )
SUB: D(z) = Im Li₂(z) + arg(1 − z) log|z| · the shapes solve the gluing equations
CAP: 
say: The hyperbolic volume of a cusped manifold is the sum of the Bloch–Wigner dilogarithm over its tetrahedron shapes. Which arithmetic field those shapes live in decides which volumes can possibly be related: the figure-eight sits over the Eisenstein field, the Whitehead link over the Gaussian one, and no small integer relation joins them.
closed: Closed when Absence of a relation is checked up to a coefficient bound, not proved.
why: The volume of an ideal tetrahedron with shape z is D(z); volumes add over a triangulation.
witness: Figure-eight gluing z² − z + 1 = 0 gives z = e iπ/3 to 60 digits and Vol = 2D(z) = 2.02988321281930725004240510855. Whitehead link: 4D(i) = 3.66386237670887606021841405973 = 4G. PSLQ at 70 digits finds no relation a·Vol(4₁) + b·Vol(W) = 0 with |a|, |b| ≤ 10⁶, nor one with a constant term up to 10⁴.
REF: Operator-First Atlas v5 · Atlas v5 L6 (Thurston, Zagier) · 70-digit arithmetic

## B12 [theorem] L3 → L7
Entropy production is exported misalignment.
EQ: d‖K‖² F /dt = −8Φ
SUB: K̇ = −2[[K, K † ], K] · Φ = ½‖[K, K † ]‖² F · ∫8Φ dt = ‖K₀‖² − Σ|λ|²
CAP: 
say: Along the stress-descending flow, the rate at which an operator sheds its squared norm is eight times its stress. Equilibrium is not rest but a normal operator, and a system held off that manifold is continuously paying. The total paid on the way down is exactly the initial departure from normality.
closed: Closed when The reading as thermodynamic entropy production is an interpretation of the dissipation rate; the identity itself is algebra.
why: With C = [K, K † ] Hermitian, d‖K‖²/dt = 2 Re Tr(K † K̇) = −4 Re Tr(K † [C, K]) = −4 Tr(C(KK † − K † K)) = −4‖C‖² = −8Φ. The flow is isospectral (B38), so the limit is the normal matrix with norm² = Σ|λ|², and the integral of the export is the difference.
witness: A random 4×4: d‖K‖²/dt + 8Φ = 0 to 1e-8 at all 241 times. ‖K₀‖² − Σ|λ|² = 0.99758255; the flow exports 0.99758255.
REF: FOFT v2 · FOFT v2 Theorems 8.1–8.2 · ODE integration

## B13 [measured] L2 → L7
Going around swaps the pair; twice restores it.
EQ: (1/2π) Δ arg(λ₁ − λ₂)² = +1 per loop
SUB: H(z) = [[0, 1], [z, 0]], λ = ±√z · the exceptional point at z = 0
CAP: 
say: Encircle an exceptional point once and the two eigenvalues have exchanged identities; encircle it twice and everything is home. The discriminant winds exactly once per loop, and any symmetric function of the pair, a contour ledger among them, returns single-valued. Nothing was measured and nothing was broken: the record lives in the going-around.
closed: Closed when The labels are permuted; symmetric functions of the pair are not.
why: λ = ±√z and √z changes sign when z goes once around 0; the discriminant (λ₁ − λ₂)² = 4z winds once.
witness: 2000 steps per loop, continuity tracking: after one loop λ₁ = -1.000000, after two +1.000000. Discriminant winding 1.0000 and 2.0000.
REF: Operator-First Atlas v5 · Atlas v5 L2/L7 · continuity-tracked loops

## B14 [reading] L4 → L7
The budget is written on horizons.
EQ: S horizon ≫ S matter
SUB: S/k = A/4ℓ P ² · photon gas s/k = (4π²/45)(kT/ħc)³
CAP: 
say: Reckoned as a census of channels, the dominant entries in the cosmic entropy budget are horizons rather than matter, by a wide margin. A single galactic-centre black hole already outweighs every photon of the microwave background, and the cosmic event horizon outweighs both by thirty orders of magnitude. This is read as a consequence of counting channels rather than derived from it here, and it is entered at that grade.
closed: Closed when The magnitudes are standard; reading them as a channel census is the interpretation.
why: Horizon entropy grows as area in Planck units, which for cosmological radii dwarfs any volume entropy of matter or radiation at accessible temperatures.
witness: Cosmic event horizon of radius 16 Gly: S/k = 2.8 × 10¹²². One black hole of 4.3 × 10⁶ solar masses: 1.9 × 10⁹⁰. All CMB photons in the observable universe: 5.3 × 10⁸⁹.
REF: Operator-First Atlas v5 · Atlas v5 L4/L7; Egan–Lineweaver (cited) · closed-form evaluation

## B15 [measured] L1 → L7
More does not buy proportionally more.
EQ: √S → d R /(2√2) locally · S(a ∪ b) ≤ S(a) + S(b) globally
SUB: S(A, B) = log det((A + B)/2) − ½ log det A − ½ log det B
CAP: 
say: Compare two states through the trace-log ledger and the comparison is locally Riemannian, a fixed multiple of the transport metric, but globally subadditive: summed small steps exceed the direct comparison, by more the larger the contrast. Small differences are noticed in full; large jumps are compressed. Diminishing returns are the shape of the geometry, not an approximation.
closed: Closed when The comparison with human colour perception is a cited analogy.
why: Expanding the log-det divergence to second order gives S ≈ ⅛ d R ², so √S ≈ d R /(2√2). The divergence is not a squared metric globally, so its square root is not additive along a geodesic.
witness: Rebuilt (COLOR-LEDGER-01): local ratio √S/d R = 0.353552 against 1/(2√2) = 0.353553. Accumulated/direct at log κ = 1, 2, 4, 6, 8: 1.005, 1.017, 1.062, 1.124, 1.192, with the Riemannian control at 1.000 every time.
REF: FOFT v2 · FOFT v2 §13.3 · rebuilt from the published script

## B16 [theorem] L1 → L4
A direction costs one channel.
EQ: ½‖P u − P v ‖² F = sin²θ · distinct ⟺ sin²θ ≥ ε
SUB: Λ δ = 2 log(1/sin δ) = 2 log(1/δ) + O(δ²)
CAP: 
say: Two directions are distinct trackable channels exactly when the squared sine of the angle between them clears the threshold. Angular resolution is therefore census depth: resolving directions separated by a small angle costs twice the logarithm of that angle. A hundred simultaneous directions cost a hundred channels, not seven bits.
closed: Closed when Exact form 2 log(1/sin δ); the logarithm is leading order.
why: Tr(P u P v ) = (u·v)² = cos²θ and ‖P u − P v ‖² = 2 − 2cos²θ. Reading the census at ε = sin²δ gives depth log(1/ε) = 2 log(1/sin δ).
witness: 500 random pairs in ℝ⁶: both identities to 10⁻¹⁵. At δ = 10⁻⁴, 2 log(1/sin δ) and 2 log(1/δ) agree to 1e-8. A hundred orthonormal directions give a Gram matrix with 100 eigenvalues above ½: a hundred channels.
REF: Price of a Direction v4 · Price of a Direction v4 Lemma 2.1, Remark 2.2 · random directions

## B17 [measured] L4 → L3
Overflow builds the wall it overflows.
EQ: overflow = forced coarse-graining: rank-one channels lost, the coarse subspace kept
SUB: source: ‖ψ‖²| cell = 0.992 on 1% of the area, against a uniform 0.0115
CAP: 
say: Crowd more directions through a region than it can carry and it does not merely fail to resolve them: the fine rank-one channels lose trackability while a coarse subspace of the capacity’s size survives. In the source’s driven crossing model the dominant pseudomode then collects on one percent of the lattice, a rigidity interface grown in the interior, away from any material boundary.
closed: Closed when The 0.992 concentration is the source’s finite prescribed-field model, not a self-consistent optical wall.
why: Directions in a space of dimension C span at most C dimensions, so their Gram matrix has at most C nonzero eigenvalues; individual pairs can be arbitrarily close (untrackable) while the span stays C-dimensional, the rank-one form of the trackability loss of B35.
witness: 40 random directions in ℝ¹³: the Gram matrix has exactly 13 nonzero eigenvalues (40 → 13, as in the source’s census gate) while the closest pair sits at sin²θ = 0.409.
REF: Price of a Direction v4 · Light Ed. 7.2 · Price of a Direction v4 Proposition 5.2, KAKEYA-BULGE-01 · Light Ed. 7.2 §5.2 · rank count; the 0.992 is quoted

## B18 [theorem] L4 → L6
A capped capacity forces full dimension.
EQ: n − d ≤ log C₀ / log(1/a)
SUB: demand e (n−d)t against capacity C₀ at depth t = log(1/a)
CAP: 
say: Because the measured capacity does not move when the threshold moves, the comparison between directional demand and what a boundary can carry closes: the dimension deficit is bounded by the logarithm of that capacity over the cutoff depth, and vanishes as the cutoff refines. The alternative, multiplicity concentrating on a lower stratum, is wall-shaped, and in three dimensions that door is shut by cited input.
closed: Closed when The concentration alternative (Proposition 5.1) is a structural hypothesis; three dimensions close it by Wang–Zahl, cited.
why: At depth t the direction count grows as e (n−d)t while the capacity stays C₀; resolvability at the terminal scale needs e (n−d)t max ≤ C₀, which is the bound after taking logarithms.
witness: With C₀ = 13: the bound on n − d is 1.114 at a = 10⁻¹, 0.557 at 10⁻², 0.278 at 10⁻⁴, 0.139 at 10⁻⁸ and 0.0696 at 10⁻¹⁶.
REF: Price of a Direction v4 · Price of a Direction v4 Theorem 4.1 · arithmetic of the bound

## B19 [theorem] L3 → L2
The wall stiffens as fast as it is stressed.
EQ: ε* ∼ ΔI/|∂I|, independent of g
SUB: wall link: skew εg∂I, detuning gΔI, both proportional to the drive
CAP: 
say: Onset at a crowded interface is gated by a ratio, not a product. The skew coupling and the diagonal detuning both rise with the drive, so the threshold in the skew strength is flat in the drive. Only the ratio turns the dial, and the mechanism is derived from a two-by-two rather than fitted to a scan; the source’s scan measured a near-flat exponent of 0.15 against 1 for a product gate.
closed: Closed when At finite g the source finds a small square-root correction; a product gate would scale as 1/g.
why: H = g[[ΔI, ε∂I], [−ε∂I, −ΔI]] has eigenvalues ±g√(ΔI² − ε²∂I²), which go complex at ε* = ΔI/∂I whatever g is.
witness: ΔI = 1, ∂I = 4: onset at ε* = 0.2501 for every g from 0.4 to 1.4 (log–log slope zero to machine precision); with the detuning held fixed instead, the onset falls as 1/g, log–log slope −0.9993.
REF: Price of a Direction v4 · Price of a Direction v4 Appendix B.7, KAKEYA-BULGE-02R · eigenvalue scan

## B20 [theorem] L0 → L7
Some questions are closed to their own instrument.
EQ: corr(U₀, ΔU) independent of a uniform precision
SUB: σ i → sσ i scales the Fisher matrix by s⁻² and leaves every correlation fixed
CAP: 
say: Where two parameters enter through the same exponential, a larger starting value trades almost exactly against a smaller drift. For uniform precision the correlation between them is exactly independent of how precise the counting is, and every achievable precision profile leaves it near −1. No amount of counting separates them: the degeneracy is structural, and the answer is to change the measurement rather than buy more of it.
closed: Closed when The theorem is the scale invariance; the near-collinearity is measured on this model.
why: The Fisher matrix is JᵀΣ⁻²J. Multiplying every σ i by s multiplies it by s⁻², the covariance by s², and leaves the correlation coefficient unchanged.
witness: Normalization free: correlation -0.9987, -0.9995, -0.9995, -0.9995, -0.9993, -0.9998 for the realistic, uniform 18%, 5%, 2%, flattened and inverted profiles. For uniform precision 30%, 10%, 2% and 0.1% it is -0.9994754209 each time.
REF: SCREEN-PROG-03 · SCREEN-PROG-03 §6.4 · Fisher information

## B21 [conjecture] L1 → L4
The census is the third face.
EQ: V² + P² + E² = 1
SUB: the conservation relation is established; naming E the census is ours
CAP: 
say: Predictability, visibility and entanglement sum to one. The first two are the particle and wave faces of an object; the third is what a boundary can carry. On that reading a maximally particle-like probe explores a single shell and cannot spend the budget, which the source measures: a monochromatic family reaches rank fifteen where four carriers reach twenty.
closed: Closed when The triality is a theorem for two-qubit pure states; the identification of E with the census, and the rank 15 vs 20 measurement, are the source’s.
why: For a pure two-qubit state with reduced matrix ρ: P = |ρ₀₀ − ρ₁₁|, V = 2|ρ₀₁|, and the concurrence E = 2|det M| where M is the coefficient matrix. Then P² + V² = 1 − 4 det ρ and E² = 4|det M|² = 4 det ρ.
witness: 500 random two-qubit pure states: V² + P² + E² = 1 to 10⁻¹⁵.
REF: Price of a Direction v4 · Price of a Direction v4 §1 (Qian et al., cited) · random states

## B22 [theorem] L1 → L2
Leakage out of a channel is the capacity.
EQ: Σ n∈Π, m∉Π |⟨m|E|n⟩|² = Tr(Π E † Q E)
SUB: Q = 1 − Π · Hermitian E: = ½‖[E, Π]‖² F
CAP: 
say: Every geometric response is built from virtual transitions between the occupied subspace and its complement; the tangent constraint permits nothing else. Summing their squared strengths returns the transport capacity exactly, with the adjoint on the left factor. Geometry is reconstructed from perturbation theory rather than assumed underneath it.
closed: Closed when For non-Hermitian E the order matters: Tr(Π E Q E † ) is a different number.
why: Insert Q = Σ m∉Π |m⟩⟨m| and Π = Σ n∈Π |n⟩⟨n|: Tr(Π E † Q E) = Σ ⟨n|E † |m⟩⟨m|E|n⟩ = Σ|⟨m|E|n⟩|². For Hermitian E, [E, Π] = QEΠ − ΠEQ and the two blocks are orthogonal, so ‖[E, Π]‖² = 2‖QEΠ‖².
witness: 200 random channels of sizes 3–6 with non-Hermitian E: the sum equals the trace to 1e-9 every time; the swapped order misses by a median 46%. The Hermitian commutator form holds to 1e-9.
REF: Universal Projector Geometry v3.2 · UPG v3.2 Theorems 1.2–1.3, Corollary 1.4 · random channels

## B23 [measured] L1 → L2
The bound breaks at any non-Hermiticity.
EQ: 4 det g − |Ω|² < 0
SUB: two bands · H = [[0, 1], [z, 0]]: Q = (1/16z²)[[−1, −i], [−i, 1]], Ω ≡ 0, det g = −|1/16z²|²
CAP: 
say: Positivity is what makes the geometric tensor obey a Cauchy–Schwarz bound, and a biorthogonal pairing gives positivity up. Two bands saturate the bound exactly, so there is no margin to absorb the change: any non-Hermiticity at all violates it. In the solvable family the curvature is exactly zero and the bound still fails, because the metric itself has gone indefinite.
closed: Closed when With more than two bands the Hermitian bound has slack, and the violation waits for the licence wall of B91.
why: At γ = 0 two bands give 4 det g = |Ω|² identically. The first-order change in γ moves the projector off self-adjointness, and the Gram structure that held the inequality is gone; in the solvable family Q is complex symmetric, so its antisymmetric part vanishes while the real symmetric part has determinant −|c|².
witness: 200 of 200 random two-band families are broken at γ = 0.01; four families tracked from γ = 10⁻³ to 0.3 stay negative throughout. For z = 0.7 + 0.3i, −0.4 + 0.9i, 1.3 − 0.2i the finite-difference Q matches (1/16z²)[[−1, −i], [−i, 1]] to 1e-6 and Ω vanishes.
REF: Operator-First Atlas v5 · Atlas v5 L1 (B23-GATE-01/02) · finite-difference biorthogonal QGT

## B24 [measured] L1 → L6
The gaps cancel in the ledger.
EQ: c₂ = −½ Tr(RERE) = −½ Σ n,m |E nm |²/((λ n + η)(λ m + η))
SUB: log det(H + η + εE) = log det(H + η) + ε Tr(RE) + ε²c₂ + … · R = (H + η)⁻¹
CAP: 
say: The ledger’s second-order correction carries product weights over channel pairs, not inverse-square gaps: once the two orderings of a pair are summed, the gaps cancel identically in the log-determinant. What was one theorem is two, and both survive apart: the ledger keeps the products, the susceptibility keeps the gaps (B25).
closed: Closed when Inverse-square gaps are not wrong; they belong to a different object (B25).
why: d² log det(A + εE)/dε² = −Tr(A⁻¹EA⁻¹E). In the eigenbasis of A this is −Σ|E nm |²/(a n a m ): each pair (n, m) appears with product weights and no difference a n − a m anywhere.
witness: A random 5×5 with η = 3 − λ min : the finite-difference second derivative gives c₂ = -0.344663041; the product-weight sum gives -0.344662982 (relative 1.7e-07); −½Tr(RERE) agrees to 1e-12.
REF: Operator-First Atlas v5 · Atlas v5 L1/L6 · finite differences

## B25 [theorem] L1 → L2
The gaps belong to the susceptibility.
EQ: χ = Σ m≠n |⟨m|∂H|n⟩|²/(E n − E m )²
SUB: the metric of the eigenstate |n⟩, a different object from the ledger
CAP: 
say: Inverse-square gap weights are not wrong: they are the susceptibility of the eigenstate under perturbation, a genuinely different quantity from the ledger expansion. Nearby levels dominate it, so it diverges as a gap closes while the ledger stays finite. Separating the two is what makes both usable.
closed: Closed when At an exact degeneracy χ is undefined; the ledger (B24) and the block projector survive.
why: First-order perturbation theory gives ∂|n⟩ = Σ m≠n |m⟩⟨m|∂H|n⟩/(E n − E m ); its norm squared, with the component along |n⟩ removed, is χ.
witness: Three levels with the gap to the ground state swept from 10⁻³ to 1: χ matches the finite-difference fidelity metric to 10⁻⁴ at every gap and falls with slope -1.99999; the corresponding ledger term stays between 0.0133 and 0.0168.
REF: Gravity Ledger Ed. 6 · Gravity Ledger Ed. 6 Proposition 15 · finite differences, slope fit

## B26 [theorem] L3 → L2
Coalescence alone is not enough.
EQ: λ i = λ j and the eigenvectors coalesce with them
SUB: working test: discriminant → 0 with κ√δ → const
CAP: 
say: A degeneracy is exceptional when eigenvalues coalesce and the eigenvectors coalesce with them, so the operator stops being diagonalizable. Non-normality permits this but does not define it: a diagonalizable operator can be violently non-normal, and equal singular values are neither necessary nor sufficient. The family is tested by its discriminant going to zero while the eigenvector condition number diverges as the inverse root of the distance.
closed: Closed when At an ordinary (diabolical) crossing κ stays bounded and the gap closes linearly (B70).
why: At a Jordan block the left and right eigenvectors become orthogonal as the eigenvalues split as ±√δ, so κ = ‖l‖‖r‖/|l·r| ∼ δ −1/2 . In real 2×2, equal singular values mean KKᵀ = σ²I = KᵀK, so the matrix is normal and cannot be defective.
witness: [[0, 1], [δ, 0]] for δ = 10⁻⁸ … 10⁻¹: κ√δ = 0.500000 → ½. 2000 real 2×2 matrices with equal singular values are all normal. A 3×3 with singular values (1, 1, 0.35) has ‖[K, Kᵀ]‖ = 0.987 but eigenvalue gap 0.695 and cond(V) = 2.32: diagonalizable. The Jordan block [[1, 1], [0, 1]] has singular values 1.6180, 0.6180.
REF: Operator-First Atlas v5 · Directional Transport Geometry Theorem 3, repaired in Atlas v5 · condition numbers, counterexamples

## B27 [theorem] L1 → L7
Turning costs, and the geometry says how much.
EQ: W diss ≈ ∫ λ̇ μ g μν λ̇ ν dt ≥ L²/τ
SUB: slow driving · L the length of the path in the metric g · equality at constant speed
CAP: 
say: Any protocol that moves a system through its control space dissipates, and in the slow regime the dissipation is the path’s energy in a metric fixed by the system’s relaxation. By Cauchy–Schwarz that is at least the squared length over the duration. Slower is cheaper but never free, the cheapest protocol runs at constant speed, and the price is fixed by geometry rather than by the drive. Rigidity is not only a shape; it is a bill.
closed: Closed when The identification of g with the transport metric of the occupied subspace is the atlas’s; here g is the friction of a dragged trap.
why: Linear response gives W diss = ∫λ̇ᵀgλ̇ dt + O(τ⁻²); Cauchy–Schwarz gives (∫‖λ̇‖ g dt)² ≤ τ∫‖λ̇‖² g dt, so W ≥ L²/τ.
witness: Overdamped particle (γ = 1) in a trap of stiffness 4 dragged a quarter turn of a unit circle, exact mean dynamics. Constant speed: Wτ/γL² = 0.8514, 0.9666, 0.9920, 0.9980 at τ = 2, 8, 32, 128, approaching 1 as 1 − γ/kτ. Uneven speed: 1.1862, 1.4186, 1.4424, 1.4440, approaching ∫ṡ² = 1.4441.
REF: Operator-First Atlas v5 · Atlas v5 L1/L7 (Salamon–Berry; Sivak–Crooks, cited) · exact linear dynamics

## B28 [theorem] L1 → L1
It does not need pure states.
EQ: Q SLD ij = ¼Tr(ρL i L j ) = ¼F ij − (i/8)Tr(ρ[L i , L j ])
SUB: ∂ i ρ = ½(ρL i + L i ρ) · real part Bures–Fisher, imaginary part Uhlmann
CAP: 
say: Replace the tangent variations by symmetric logarithmic derivatives and the whole construction returns intact: the real part is the Bures–Fisher metric, the imaginary part the Uhlmann curvature. It is still a Gram matrix, so the same bound holds. Nothing in this stratum requires a closed system, which is why noisy realizations are allowed.
closed: Closed when At rank changes the SLD can fail to exist; B112 says when.
why: Tr(ρL i L j ) = ⟨√ρL i , √ρL j ⟩ in the Hilbert–Schmidt pairing, so the 2×2 matrix is a Gram matrix and positive semidefinite. For ρ = |ψ⟩⟨ψ| one has L i = 2∂ i ρ and ¼Tr(ρL i L j ) reduces to ⟨∂ i ψ|(1 − ρ)|∂ j ψ⟩.
witness: A three-level band mixed with ε of the identity: ‖Q SLD − Q‖ = 2.2e-02, 2.3e-03, 2.3e-04, 2.3e-05 at ε = 10⁻¹ … 10⁻⁴. 100 random thermal families: 4 det g − |Ω|² never negative (smallest 9.8e-03).
REF: Operator-First Atlas v5 · Atlas v5 L1; Bures–Fisher and Uhlmann (classical) · SLD solved in the eigenbasis

## B29 [theorem] L2 → L6
The coefficients meet the classical ones.
EQ: Tr e −tΔ ∼ Σ k a k t (k−d)/2
SUB: the operator-derived coefficients reduce to these when the baseline is Laplace–Beltrami
CAP: 
say: When the baseline operator degenerates to the Laplace–Beltrami operator, the coefficients derived on the operator side converge to the classical heat-kernel coefficients. The framework does not replace the classical expansion; it contains it, and the check that it does is the reason the operator-first route is allowed to claim the same territory. What is checked here is the classical target on a curved surface.
closed: Closed when The reduction of the operator-derived coefficients is the source’s theorem; the classical coefficients are verified here.
why: On the unit sphere the spectrum is l(l + 1) with multiplicity 2l + 1; Euler–Maclaurin gives Σ(2l + 1)e −tl(l+1) = 1/t + 1/3 + t/15 + 4t²/315 + t³/315 + …, matching a₀ = 1 (area 4π) and a₁ = χ/6 = 1/3.
witness: Exact sums to l = 4000: the remainder after 1/t is 0.347202054, 0.340130280, 0.336698817, 0.334671772, 0.334001273 at t = 0.2, 0.1, 0.05, 0.02, 0.01, against the series 0.347200000, 0.340130159, 0.336698810, 0.334671771, 0.334001273.
REF: Operator-First Atlas v5 · Atlas v5 L2/L6 (Seeley–DeWitt, cited) · exact spectrum

## B30 [theorem] L3 → L3
Refraction is kinematics, not force.
EQ: R₁ sin²θ₁ = R₂ sin²θ₂
SUB: L = ½R(w)|ẇ|² · p ∥ = Rẇ ∥ and E = ½R|ẇ|² conserved · |v ⊥ | ∝ 1/√(2λ)
CAP: 
say: Crossing an interface where the stiffness changes, the path bends by the squared-sine law, and no force appears anywhere in the derivation. At a collision hypersurface the stiffness goes block-triangular and the component of motion normal to the wall falls as the inverse root of the squeeze eigenvalue. The geometry is doing the work.
closed: Closed when Past the critical angle the law has no real solution and the path is returned (B39).
why: The Lagrangian does not depend on the coordinate along the interface, so p ∥ = Rẇ ∥ is conserved; energy gives |ẇ| = √(2E/R). Then sin θ = ẇ ∥ /|ẇ| = p ∥ /√(2ER), and R sin²θ = p ∥ ²/2E is the same on both sides.
witness: Euler–Lagrange integration through a smooth tanh step from R = 1 to R = 4, incident at 50°: R sin²θ conserved to 2e-11; the path leaves at 22.5210°. Normal speed against stiffness at fixed energy: slope -0.5000.
REF: Four-Body Problem · UPG v3.2 · Four-Body Problem Theorem 2 · UPG v3.2 Proposition 6.2 · Light Ed. 7.2 Proposition 5.3 · ODE integration

## B31 [theorem] L1 → L1
Change has only one place to go.
EQ: F(W, Π) = ΠW(1 − Π) + (1 − Π)WΠ
SUB: Tr F = 0 · F = 0 ⟺ [W, Π] = 0 · ‖F‖ F = ‖[W, Π]‖ F
CAP: 
say: When something restructures a system, the part that matters is trace-free and lives entirely between the occupied subspace and its complement, never inside either. It vanishes exactly when the change commutes with what is occupied. Transport stays where it was or it crosses, and there is no third option.
closed: Closed when For an oblique projector the two blocks are no longer orthogonal and the norm identity fails.
why: [W, Π] = (1 − Π)WΠ − ΠW(1 − Π): the same two blocks as F with one sign flipped. The blocks are Frobenius-orthogonal, so the norms agree, and F = 0 exactly when both blocks vanish. Each block maps one subspace into the other, so its trace is zero.
witness: 200 random restructurings, sizes 2–6: Tr F < 10⁻¹² and ‖F‖ = ‖[W, Π]‖ to 10⁻¹⁰ in every trial. A W diagonal in Π’s own frame gives ‖F‖ = 3e-16.
REF: Gravity Ledger Ed. 6 · Gravity Ledger Ed. 6 Theorem 5 · random trials

## B32 [theorem] L1 → L2
The two-band case sits hard against the bound.
EQ: |Ω| = 2√det g
SUB: H = d·σ · n̂ = d/|d| · ∂n̂ ⊥ n̂ · g = ¼∂n̂·∂n̂, Ω = ½n̂·(∂ x n̂ × ∂ y n̂)
CAP: 
say: For a two-band operator the bound is not merely satisfied but saturated at every point, because the unit vector’s derivatives are orthogonal to it and the triple product collapses to a norm. Every drop of capacity is spent on curvature, with nothing held back. The smallest closed system has no geometric slack at all.
closed: Closed when Three or more bands generically leave slack; symmetry can still force equality (B60).
why: With a = ∂ x n̂ and b = ∂ y n̂ both orthogonal to n̂, they span the tangent plane and |n̂·(a × b)| = |a × b|. Lagrange’s identity gives |a × b|² = |a|²|b|² − (a·b)², which is 16 det g; and Ω² = ¼|a × b|².
witness: 200 random two-band families: |Ω|²/4 det g = 1 to 8e-12. The three-to-five-band points of B1 spread below one.
REF: Operator-First Atlas v5 · Atlas v5 L1 · random families

## B33 [measured] L1 → L7
It returns a measured topological number.
EQ: C = (1/4π) ∫ n̂ · (∂ x n̂ × ∂ y n̂) d²q
SUB: source: −0.99931 on a published condensate tomography, against −1.00 ± 0.02
CAP: 
say: Run on someone else’s published condensate band, the winding currency returns the measured Chern number to three digits. Nothing was fitted: the spin textures are the data and the integral is the framework. What is rebuilt here is the instrument, on a model texture whose answer is known.
closed: Closed when The −0.99931 is the source’s, on data not reproduced here.
why: The integrand is the solid-angle density of the map q ↦ n̂(q); over a closed surface it integrates to 4π times the degree.
witness: Qi–Wu–Zhang texture at m = 1, midpoint rule on N × N: C = -0.97062, -0.99247, -0.99811, -0.99953 for N = 12, 24, 48, 96. The plaquette count of Fukui et al. for the lower band is an exact integer already at N = 24: -0, -1, +1, +0 at m = −3, −1, 1, 3, the band carrying the orientation opposite to n̂.
REF: Operator-First Atlas v5 · Atlas v5 L1/L7 (published tomography, quoted) · grid convergence; plaquette count

## B34 [derived] L3 → L6
A shape space carries a state-space metric.
EQ: d B (ψ, φ) = arccos|⟨ψ|φ⟩| = ½Θ
SUB: trace-one Bures–Wasserstein geometry · radius one half, curvature four
CAP: 
say: Reduce the equal-mass problem and what remains carries the trace-one Bures–Wasserstein geometry: the metric of a state space, not of a Hilbert space of the same dimension. On the solvable two-level case the Bures distance is exactly half the Bloch angle, which is the Kendall sphere of radius one half.
closed: Closed when The radius-½ check is a control on the solvable two-level case, not a verification of the four-body identification.
why: For pure qubits |⟨ψ|φ⟩| = cos(Θ/2), where Θ is the angle between Bloch vectors, so arccos|⟨ψ|φ⟩| = Θ/2: the Bloch sphere of radius 1 with distances halved is a sphere of radius ½.
witness: 500 random pairs of qubit states: |arccos|⟨ψ|φ⟩| − Θ/2| ≤ 3e-15.
REF: Four-Body Problem · Four-Body Problem Theorem 1 · Ladder v4 Corollary 2.5 · random states

## B35 [measured] L3 → L5
Phase crosses what amplitude cannot.
EQ: Tr Π blk = 2 exactly while ‖Π b ‖ diverges
SUB: Π blk = (1/2πi)∮(z − A)⁻¹dz round both colliding eigenvalues
CAP: 
say: Crossing a rigidity wall the individual eigenprojectors diverge and amplitude dies, while the block projector holds its trace exactly and the contour ledger evaluates cleanly at the defective point. Along the figure-eight three-body orbit the metric collapses at every syzygy, while the contour count stays at 2 and the ledger stays exact.
closed: Closed when If the contour also encloses the branch point of the logarithm, the ledger fails, for exactly that reason.
why: The block projector is a contour integral of the resolvent, analytic through a collision inside the contour, so its trace counts algebraic multiplicity, 2. Each rank-one projector carries the factor 1/⟨L|R⟩, which vanishes at the collision.
witness: A 3×3 approaching a Jordan collision from δ = 10⁻² to 10⁻⁸: one eigenprojector’s norm rises to 5025, the block projector stays at 1.010 with trace 2 to 1e-10. Along the figure-eight, λ min falls to 4e-33 at a syzygy, yet the contour count stays 2 to 3e-15 and log(1 + λ₁) + log(1 + λ₂) to 2e-15.
REF: Paper XI v21 · Three-Body v3 · Paper XI v21 Propositions 6–7 · Three-Body v3 Theorem 10 · contour quadrature on an integrated orbit

## B36 [theorem] L3 → L3
One fold, read three ways.
EQ: ds² = dw₃²/(4w₃) = dσ₃²
SUB: σ₃ = sign(det X) √w₃ · K finite at w₃ = 0 · B(0) = λ * I
CAP: 
say: In the Gram coordinate the coplanar wall of four-body shape space looks like three failures at once: a metric coefficient that diverges, curvature that seems to, and a Jordan block. In the signed amplitude σ₃ = ±√w₃ all three are one fold. The wall lies at finite distance, the curvature stays finite, and the block is a plain double point on the oriented cover, where a tetrahedron meets its mirror image.
closed: Closed when At the collinear stratum w₂ = w₃ = 0, where rotations about the common line act trivially: a genuine singular stratum.
why: In σᵢ = √wᵢ the eigenvalue block Σdwᵢ²/(4wᵢ) becomes Σdσᵢ², the round metric of the octant of the unit sphere, so along w₁ = w₂ the length from the wall to w₃ = ε is arcsin√ε. Rotations act freely on rank-two configurations, so the oriented quotient is a smooth Riemannian manifold through the wall, and its curvatures are finite there. The Gram coordinate vector ∂ σ₃ = −√6 σ₃E₂ vanishes at the wall, so the lift B = J⁻¹AJ cancels the σ₃² in A₂₁ and is analytic, with B(0) = λ * I on the joint condition. A cone read through a singular change of frame becomes a Jordan block.
witness: Along w₁ − w₂ = 0.4 the metric-normalised sectional curvature K(E₂, E₅) is 10.721, 10.997, 11.000 at w₃ = 10⁻², 10⁻⁴, 10⁻⁸, and K(E₄, E₅) → 4.000, with corrections of order w₃. At t = (2, 1, 1.3) the lift has B(0) = 2.6 I and gap / |σ₃| = 2√0.84 = 1.833030.
REF: Black Hole v8.4 · §2 Theorems 1–2, §3 Theorems 6–8 · BH-WALL-CHECK-01, BH-LIFT-05; curvature by an independent 90-digit run

## B37 [theorem] L4 → L7
A finite count makes it finite.
EQ: N ∼ (M P R)² ⇒ master operator in the trace class
SUB: the continuum limit replaced by a bounded finite-rank projection · Λ ∼ M P ²/R²
CAP: 
say: Replace the continuum limit by a finite-rank projection bounded by a holographic count of channels and the master operator is trace class, so the vacuum sum converges instead of diverging. The smallness is not tuned. With the channel count set by the Hubble radius in Planck units, its inverse is the familiar 10⁻¹²² of the cosmological constant.
closed: Closed when The identification of the result with Λ is a hypothesis of the source; the trace-class statement is elementary.
why: A bounded operator composed with a finite-rank projection is finite rank, hence trace class, whatever the spectrum it came from. The holographic count gives N = R²/ℓ P ².
witness: Partial sums of the divergent Σ 1/n at N = 10, 10², 10⁴, 10⁶: 2.929, 5.187, 9.788, 14.393, finite at every cut. R H = c/H₀ with H₀ = 67.7 km/s/Mpc gives N = 7.1 × 10¹²¹ and 1/N = 1.4 × 10⁻¹²².
REF: FOFT v2 · FOFT v2 §10, Theorem 10.4 · arithmetic

## B38 [theorem] L2 → L7
Stress relaxes without touching the spectrum.
EQ: K̇ = −2[[K, K † ], K] = [K, 2C]
SUB: C = [K, K † ] · Φ̇ = −4‖[C, K]‖² ≤ 0 · Lax form ⇒ isospectral
CAP: 
say: The commutator flow descends on the stress functional and is isospectral in Lax form: the eigenvalues are frozen while the operator relaxes to a normal one carrying them. It does not run to a multiple of the identity; that is the equilibrium only when the conserved spectrum is already degenerate. Total stress dissipated equals the initial departure from normality exactly.
closed: Closed when The isospectrality is exact; convergence to a normal limit is the generic case, cited.
why: K̇ = [K, M] with M = 2C, so K(t) = U(t)K₀U(t)⁻¹ with U̇ = −MU: a similarity, so the spectrum is constant. The Frobenius gradient of Φ is 2[C, K], so Φ̇ = −4‖[C, K]‖².
witness: Random 4×4, t ∈ [0, 6]: Φ falls from 5.1702 to 1e-20; the eigenvalues drift by at most 3e-12; Φ̇ matches −4‖[C, K]‖² to 2e-3 relative.
REF: FOFT v2 · FOFT v2 Theorem 8.1, Corollary 8.3 · ODE integration

## B39 [theorem] L3 → L7
Past the critical angle nothing gets through.
EQ: θ crit = arcsin√(1/κ) · θ₂ = π/2 + i arccosh(√κ sin θ₁)
SUB: κ = R₁/R₂ > 1 · transmission decays as e −|p⊥|w⊥
CAP: 
say: Above the critical angle the refraction law asks for a squared sine greater than one, so the transmitted angle goes complex, the normal momentum turns imaginary and transmission decays into the interface. The path is returned whole to the loaded side. Integrated directly: stiffness falling four to one, incidence forty-five degrees against a critical thirty, the path turns inside the layer and exits at forty-five degrees.
closed: Closed when Below the critical angle the path crosses (B30); for a wave, a thin layer allows tunnelling with the decay shown.
why: R₁ sin²θ₁ = R₂ sin²θ₂ gives sin²θ₂ = κ sin²θ₁ > 1. No real angle exists, so the conserved p ∥ exceeds what the soft side allows at that energy and the normal velocity reverses inside the transition layer.
witness: Euler–Lagrange path from R = 4 into R = 1 at 45° (critical 30.0°): it penetrates 0.0173 into the layer, turns, and exits at 45.000000000°; the invariant holds to 2e-11.
REF: FOFT v2 · FOFT v2 Theorem 12.1 · Directional Transport Geometry Theorem 16 · ODE integration

## B40 [measured] L3 → L7
A prediction placed on the resolution floor.
EQ: λ/d = 13.96 and quench between 30° and 32.5°
SUB: observed λ = 65 km ⇒ lane width 2d … 4d = 9 … 19 km, below what the instrument resolves
CAP: 
say: The fastest-growing mode fixes the wavelength at fourteen half-widths, so the observed 65 km wavelength puts the lane width at 9 to 19 km, below what the instrument resolves. The same lane, with its field tilted into the shear, stops growing between 30° and 32.5°. That inclination curve is untested: binning the observed vortices by local field angle would test it in one pass.
closed: Closed when Two-dimensional slice at one wavenumber; the quench angle moves with v A .
why: The dispersion relation depends only on kd, so λ = 2πd/(k max d). Field tension along the shear stabilizes Kelvin–Helmholtz once B ∥ is comparable to the velocity jump.
witness: λ/d = 13.963, d = 4.66 km, so 2d, 2.94d, 4d = 9.3, 13.7, 18.6 km. Growth at k = 0.45: +0.0283 at 30°, -0.0007 at 32.5°.
REF: Suns v1.5 · Suns v1.5 §2–3 · independent lane rebuild

## B41 [measured] L2 → L7
A wave born at a defective collision.
EQ: α₀* = 3.8717, κ√δ → 1.853
SUB: square-root law over a sixty-four-fold range · contour count exactly two at the collision
CAP: 
say: Two real branches collide and an oscillatory pair is born. Not at the instability onset, which is steady and lies elsewhere, but at a genuine exceptional point. The eigenvector condition number follows the square-root law across a sixty-four-fold range, and the shifted contour ledger, gated by an enclosed-count integral reading exactly two, stays exact straight through the collision.
closed: Closed when The wave is born damped; steady onset is at α₀ = 12.70.
why: At a defective double eigenvalue the splitting is ±c√δ and left and right eigenvectors become orthogonal at the same rate, so κ ∝ δ −1/2 ; the contour ledger depends only on the enclosed spectrum with multiplicity.
witness: α₀* = 3.871725; κ√δ = 1.8418, 1.8504, 1.8529, 1.8535 at δ = 0.2, 0.05, 0.0125, 0.003125. Contour count 2.000000000; ledger error 6e-13; steady onset at 12.696.
REF: Suns v1.5 · Suns v1.5 §5 (BH-DYNAMO-01) · independent rebuild

## B42 [theorem] L2 → L3
Interlacing keeps the interior real.
EQ: t (k) < λ k < t (k+1) ⇒ σ(A) ⊂ ℝ on the regular stratum
SUB: eigenvalue block 2(D t − g tᵀ) · secular equation Σ g i t i /(t i − λ) = 1 · eigenframe block t i + t j
CAP: 
say: The secular roots interlace the entries of T, one in each gap, so the spectrum stays real throughout the regular interior even though the operator is plainly non-normal. Defectiveness cannot occur there; it is confined to the boundary divisor, which is why walls are rare and the interior is safe to compute in.
closed: Closed when On the divisor some g i → 0 and the interlacing pins break (B86).
why: The eigenvalue block is twice a rank-one modification of a diagonal matrix; its nonzero eigenvalues solve Σ g i t i /(t i − λ) = 1. The left side runs from −∞ to +∞ on each interval between consecutive t’s, so each interval holds exactly one root.
witness: 200 random cases with d = 3 … 6: every nonzero eigenvalue is real and interlaced between consecutive t’s, and MᵀB = BM with B = diag(t/g), while the median non-normality is 1.64.
REF: Ladder v4 · Ladder v4 Theorems 5.6, 6.1, 6.2 · random matrices

## B43 [theorem] L6 → L1
The last metric choice is removed.
EQ: tr A(H) = (2 − c) tr(TH) ⇒ c = 2 forced
SUB: A(H) = TH + HT − c tr(TH)G · no inner product enters · cubic form of −log det = 2 × Christoffel data
CAP: 
say: The operator keeps the traceless tangent space only for one value of its coefficient, so that value is forced rather than chosen. It is built from the matrix product and trace alone, so its spectrum is the same in any basis. And on the cone of positive matrices the cubic form of the volume potential is exactly twice the connection: the cubic form becomes the connection rather than an addition to it.
closed: Closed when The choice of T itself is fixed only by the canonical closure T = G; any other T needs its own derivation.
why: tr(TH + HT) = 2tr(TH) and tr(G) = 1, so tr A(H) = (2 − c)tr(TH), which vanishes for all H only at c = 2. For the Hessian metric g = ∂²φ, the Christoffel symbols of the first kind are ½∂³φ, so the cubic form ∂³φ is twice them.
witness: One traceless H: |tr A(H)| = 0.030 at c = 1 and 6e-17 at c = 2. The spectrum of A in a skewed basis matches a plain one to 5e-15. For φ = −log det on 2×2 positive matrices, ∂³φ − 2Γ vanishes symbolically in all 27 components.
REF: Ladder v4 · Ladder v4 Lemma 5.2, Proposition 5.5, Theorems 11.2, 11.8 · sympy, basis change

## B44 [theorem] L2 → L2
Five keeps the sectors apart; the small block drives the large one.
EQ: e tA | V = e tJ ⇒ max t ‖e tA ‖ ≥ max t ‖e tJ ‖
SUB: 2 shape + 2 shear + 1 interface = 5 by construction · J defective 2×2 on an invariant subspace V
CAP: 
say: Five coordinates are what it takes to hold two shape modes, two shear modes and one interface mode apart; that count is a choice of profile, not a lower bound for the mechanism. A four-coordinate family carries the same block. What is forced is the lift: a defective two-by-two interface block sitting on an invariant subspace passes its transient growth to the whole operator, so the small block genuinely drives the large one.
closed: Closed when Five dimensions are sufficient for the chosen 2 + 2 + 1 profile, not necessary for transient growth.
why: The power series for e tA restricts to V, so e tA v = e tJ v for v ∈ V; taking the supremum over unit v ∈ V bounds ‖e tA ‖ below by ‖e tJ ‖.
witness: J = [[−0.2, 4], [0, −0.2]] alone peaks at 8.119. Embedded with three further damped modes (5×5) the whole operator peaks at 9.138; with two (4×4) at 8.343. All eigenvalues are negative in every case.
REF: Filament Operator rev. 4 · Filament Operator rev. 4 §2, Remark 2.2 · matrix exponential

## B45 [theorem] L1 → L6
Curvature over a provably flat connection.
EQ: Σ b F b = 0 exactly
SUB: P b = Π c≠b (H − λ c )/(λ b − λ c ) · no eigenvector derivative, no gauge choice
CAP: 
say: The spectral sub-bundles carry genuine curvature over an ambient connection that is flat, and it can be computed in closed form with neither an eigenvector derivative nor a gauge fixing: every quantity is built from polynomials in the operator. The band curvatures obey an exact sum rule, and the two outer amplitudes are equal and opposite, which is what makes the sum vanish rather than merely appear to.
closed: Closed when The source’s amplitude A = −5√2/16 belongs to its own family; here the family is a spin-1 in a field.
why: F b = i Tr(P b [∂₁P b , ∂₂P b ]); Σ b P b = 1 is constant, so the curvatures of a complete set sum to the curvature of the flat ambient connection, zero.
witness: Spin-1 in a unit field at polar angle θ, 40 random points: the projector formula matches the closed form F = ∓sin θ, 0, ±sin θ to 10⁻⁹, and the three sum to zero to 10⁻¹¹. Chern numbers -2, +0, +2.
REF: Operator-First Atlas v5 · Atlas v5 L1/L6 · projector polynomials

## B46 [theorem] L1 → L3
The failure to close is the mechanism.
EQ: (Π + hV)² − (Π + hV) = h²V²
SUB: V tangent: V = ΠV(1 − Π) + (1 − Π)VΠ · the defect δ backreacts
CAP: 
say: Admissible motion is projection onto the tangent space of the Grassmannian, and projection never closes exactly: a step along the tangent leaves the manifold at second order. The defect is not an error term to discard; it feeds back. Obstruction, refraction and non-normal response are all what that feedback looks like, so one reflective step generates three phenomena that would otherwise need three assumptions.
closed: Closed when Retracting back onto the manifold removes the defect at the cost of a normal correction; that correction is the feedback.
why: For V tangent, ΠV + VΠ = V, so (Π + hV)² = Π + h(ΠV + VΠ) + h²V² = Π + hV + h²V². The residue h²V² points out of the manifold: V² is block-diagonal, the normal directions.
witness: A rank-2 projector in ℝ⁶ and a random tangent V: the idempotency defect divided by h² equals ‖V²‖ = 15.723180 at every step from 10⁻¹ to 10⁻⁵.
REF: Operator-First Atlas v5 · Atlas v5 L1/L3 · finite steps

## B47 [measured] L3 → L7
The same operator rebuilds the choreography.
EQ: A intr → figure-eight orbit, five explicit steps
SUB: the operator that gives the rigidity divergence, run forward
CAP: 
say: The two-by-two operator responsible for the rigidity divergence at the wall also reconstructs the figure-eight three-body choreography through an explicit five-step Newtonian map. That one object does both jobs is the strongest available evidence that the reduction is not throwing information away.
closed: Closed when The five-step reconstruction from A intr is the source’s measurement; what is recomputed here is the orbit it must reproduce.
why: The figure-eight is the Chenciner–Montgomery orbit; its signed area changes sign six times per period because the orbit crosses the collinear equator of the shape sphere at evenly spaced times.
witness: Integrated from the standard data over T = 6.32591398: closes to 8e-08, choreography to 3e-08; the signed area vanishes at t/T = 0.000000, 0.166667, 0.333333, 0.500000, 0.666667, 0.833333.
REF: Three-Body v3 · Three-Body v3 Proposition 18, Theorem 10 · ODE integration

## B48 [derived] L3 → L2
The seam is a Schur complement.
EQ: det M = det D · det(A − BD⁻¹C)
SUB: K Σ = D Σ − CA⁻¹B − GE⁻¹F · δK Σ = GE⁻¹(δE)E⁻¹F
CAP: 
say: Coupling two sectors across an interface is governed by a Schur complement. The determinant identity is textbook and cited as such. What carries our hypotheses is the claim that the interface operator takes this block form: then the seam retains loading from both sides through their inverses, and the bulge height and the resolvent bound follow.
closed: Closed when The physical identification of an interface with this block form is the hypothesis, not a theorem.
why: Eliminate the outer variables: u I = −A⁻¹Bu Σ , u O = −E⁻¹Fu Σ ; substituting gives K Σ u Σ = 0. Differentiating E⁻¹ gives −E⁻¹(δE)E⁻¹.
witness: 200 random block matrices: the determinant identity holds to 9e-15 relative. A three-block interface: the first-order response to a change of the exterior block matches finite differences to 2e-10.
REF: What Transport Keeps · UPG v3.2 · What Transport Keeps Proposition 10 · UPG v3.2 Theorem 4.3 · random blocks, finite differences

## B49 [conjecture] L5 → L5
One locus, three names.
EQ: det Hess(potential) = adjoint torsion
SUB: the 1-loop conjecture; a theorem for the hyperbolic two-bridge family
CAP: 
say: A degenerate Hessian on the deformation variety, a pole of the adjoint torsion and a branch point of the character curve are three descriptions of the same locus. The identity is a standing conjecture, checked numerically far into the knot tables and proved for the two-bridge family computed on here, so it is cited as input rather than claimed. What is computed is the coincidence for the figure-eight.
closed: Closed when The general identity is the cited conjecture; only the figure-eight factorization is checked here.
why: Where two solutions u of R(s, u) = 0 collide, ∂R/∂u = 0: the one-variable Hessian degenerates exactly on the discriminant locus.
witness: Figure-eight (5/3): the discriminant of the Riley polynomial in u is (t² − 3t + 1)(t² + t + 1) with t = s², exactly the two factors of the torsion τ = 2/√((t + 1/t + 1)(t + 1/t − 3)). At t = e 2πi/3 the Jacobian ∂R/∂u vanishes (|∂R/∂u| = 1e-125).
REF: Operator-First Atlas v5 · Atlas v5 L5 (Dimofte–Garoufalidis; Ohtsuki–Takata, cited) · symbolic discriminant

## B50 [measured] L5 → L6
Which factor stops the arc sets the class.
EQ: τ = 2/√((t + 1/t + 1)(t + 1/t − 3))
SUB: a cyclotomic factor and an Alexander factor · the pole that ends the arc decides
CAP: 
say: The figure-eight’s adjoint torsion factors in two. When the Alexander part has a zero on the circle, the unitary arc runs to the abelian locus and terminates on the line β = 0. When it cannot, another factor stops the arc early, at a branch point off the line, and the arc never reaches the lattice line.
closed: Closed when The two-factor form is the figure-eight’s; for other knots the branch factor is the discriminant of the Riley polynomial.
why: An arc of irreducible SU(2) characters ends either where it meets the reducible (abelian) characters, which happens at roots of Δ(s²) on the circle with longitude 1, or at a branch point of the curve, where two real roots u collide and leave the real line.
witness: Trefoil: the arc ends at α = 0.0833 = 1/12, on β = 0, where Δ(e iπ/3 ) = 0. Figure-eight: it ends at α = 0.1667 = 1/6, the cyclotomic pole t = e 2πi/3 , with |β| = 0.500000, that is ½ (longitude −1). 6₁ ends at |β| = 0.4220.
REF: Operator-First Atlas v5 · Atlas v5 L5/L6 · SU(2) arcs, 4000 to 16000 points

## B51 [theorem] L5 → L5
The whole classification is one comparison.
EQ: at⁴ + bt³ + ct² + bt + a ↦ au² + bu + (c − 2a), u = t + 1/t
SUB: a root sits on the circle iff the reduced polynomial has a real root in [−2, 2] · quadratic case: |b| ≤ 2|a|
CAP: 
say: Reciprocal symmetry collapses the Alexander polynomial to a polynomial in u = t + 1/t of half the degree, and a root lies on the unit circle exactly when that reduction has a real root among the cosines. For the quadratic case this is one integer comparison of coefficients. It is the same unitarity condition that locates the arc in the first place, arriving for the third time, and it predicts which arcs reach the line before any arc is computed.
closed: Closed when Holds for any reciprocal polynomial; for two-bridge knots it also decides whether the arc reaches β = 0.
why: t = e iθ ⟺ u = 2 cos θ ∈ [−2, 2]; conversely a real u in [−2, 2] gives t + 1/t = u with |t| = 1. For a t + b + a/t the root is u = −b/a.
witness: Eleven two-bridge knots: the reduction puts 3₁, 5₁, 5₂, 6₂, 7₂, 7₄ on the circle and 4₁, 6₁, 6₃, 8₁, 8₃ off it; numpy root moduli agree in every case, and so does the computed SU(2) arc: an end on β = 0 exactly for the first group.
REF: Operator-First Atlas v5 · Atlas v5 L5 · reduction, roots and arcs agree 11/11

## B52 [measured] L5 → L5
The endpoint decides, not the size.
EQ: class ⟺ an arc end on β = 0
SUB: not a threshold on λ min · the endpoint is the criterion, the gap a consequence
CAP: 
say: What separates the two classes is where the unitary arc terminates: on the line β = 0, or only off it. That criterion is exact and follows from B51. The source reported that gap sizes overlap between the classes, so that a size threshold misclassifies; in this rebuild’s coordinates they do not overlap, though the margin is modest, and the overlap is entered as the source’s.
closed: Closed when Gap sizes depend on the coordinate normalization; the endpoint criterion does not.
why: An end on β = 0 is an abelian character, which exists iff Δ(s²) has a root on the circle (B51). The gap is 2π times a distance in normalized coordinates and moves with the normalization.
witness: Eleven knots. With an end on β = 0: gaps 0.253 to 0.689. Every end off the line, closest at |β| = 0.196: gaps 0.951 to 1.533. The on-line class also has branch ends off the line (5₂ at |β| = 0.249), so “where the arc ends” means the closest end.
REF: Operator-First Atlas v5 · Atlas v5 L5 (gap overlap quoted from source) · SU(2) arcs, 11 knots

## B53 [conjecture] L5 → L6
Two curves, one source.
EQ: J N → 1/Δ K (Melvin–Morton) and A(L, M) (AJ)
SUB: one quantum invariant, indexed by colour; proved for a wide two-bridge class including all twist knots
CAP: 
say: The polynomial whose roots decide the census class and the curve the arc lives on are not independent facts about a knot. Both are limits of one quantum invariant whose family parameter is colour: the leading asymptotic line returns the Alexander polynomial, and the classical limit of its recursion returns the holonomy curve. This stratum has been computing two shadows of one object.
closed: Closed when MMR is a theorem; AJ is proved for many two-bridge knots and conjectured in general.
why: At q = e a/N with N → ∞ the Habiro sum of the figure-eight becomes Σ k (2 cosh a − 2) k = 1/(3 − 2 cosh a) = 1/Δ(e a ).
witness: Figure-eight, Habiro’s formula: at a = 0.3 the relative distance from 1/Δ(e a ) falls from 2.1e-04 at N = 25 to 5.1e-08 at N = 1600. The longitudes computed from the Riley curve satisfy A(L, M) = L²M⁴ + L(−M⁸ + M⁶ + 2M⁴ + M² − 1) + M⁴ = 0 to 2e-12.
REF: Operator-First Atlas v5 · Atlas v5 L5/L6 (Garoufalidis; Le, cited) · 40-digit sums; A-polynomial residual

## B54 [measured] L1 → L2
Three ways for the bound to fail, and they are nested.
EQ: 4 det g = |Ω|² · det g = 0 · coalescence
SUB: {4 det g − |Ω|² < 0} ⊇ {det g < 0}; the exceptional point is a further, isolated event
CAP: 
say: While the determinant stays positive the curvature can overrun it: the licence has lapsed but a metric remains. Past a further threshold the determinant crosses zero and the object is no longer a metric at all, and the bound fails with no curvature involved. Eigenvalue coalescence is a third event again, and in the family drawn here it never happens.
closed: Closed when The nesting of the first two is forced; where the exceptional points sit depends on the family.
why: 4 det g − |Ω|² ≤ 4 det g always, so wherever the metric has degenerated the licence has already lapsed. Coalescence is two real equations against one, so it is not on either curve generically (B56).
witness: On d = (k x , k y , 0.35 + i), along 260 radii: 4 det g − |Ω|² ≤ 4 det g at every point; det g crosses zero at |k| = 0.7352, 0.9367, 1.5269, while |s| never falls below 0.70, so there is no exceptional point.
REF: Operator-First Atlas v5 · Atlas v5 L1 (B54 revision, GEOWALL-01) · closed form and finite differences

## B55 [theorem] L1 → L3
Where the geometry fails is a wall of its own.
EQ: det g = (1/16) Re(1/s)[Re(1/s) − k² Re(1/s²)]
SUB: s = k² + (m + iγ)² · walls at |k| = 0.735162, √(γ² − m²) = 0.936750, 1.526875 (m = 0.35, γ = 1)
CAP: 
say: The set where the metric determinant vanishes is a wall in its own right, with two sides, and it is not where the spectrum degenerates. In this family the eigenvalues never meet, yet the metric vanishes on three circles. Between them the signature of g runs (−,−), (−,+), (+,+), (−,+): only one annulus carries a metric that deserves the name.
closed: Closed when det g > 0 certifies nothing by itself: in the core both eigenvalues of g are negative.
why: The band projector depends on d/√s, so every derivative carries powers of 1/s; collecting terms gives the closed form, whose factor Re(1/s) vanishes on |k| = √(γ² − m²) and whose bracket vanishes on the roots of a quadratic in k².
witness: Closed form against finite differences at four radii: agreement to 1e-9. Roots 0.735162, 0.936750, 1.526875; the middle one equals √(1 − 0.35²) to 1e-10. Signature (−,−) at 0.4, (−,+) at 0.85, (+,+) at 1.2, (−,+) at 2.0. Smallest |s| = 0.7000.
REF: Operator-First Atlas v5 · Atlas v5 L1 (GEOWALL-01/02) · closed form vs numerics

## B56 [theorem] L1 → L3
A curve and a point do not meet.
EQ: det g = 0: one real equation · coalescence: two
SUB: codimension one against codimension two in a two-parameter family
CAP: 
say: In two real parameters the vanishing of the determinant is a single equation and cuts a curve, while an eigenvalue coalescence is two equations and cuts isolated points. They do not generically intersect. Only the geometric locus has two sides, which is what wall was always reaching for, and it is codimension one only once the form can go indefinite, which a Hermitian system cannot do.
closed: Closed when A Hermitian metric is semidefinite, so det g = 0 is touched, not crossed, and there is no two-sided wall (B90).
why: det g is one real function of two parameters; its zero set is generically a curve. Coalescence needs the complex discriminant to vanish, two real conditions, so it is generically a set of points, and a point lies on a given curve only by coincidence.
witness: On an 81×81 grid of d = (k, 0.35 + i) the sign of det g changes across three circles. After adding a random non-Hermitian perturbation the sign changes 130 times along grid rows, still on curves, and the smallest discriminant on the grid is 2.75: no exceptional point anywhere.
REF: Operator-First Atlas v5 · Atlas v5 L1 (GEOWALL-02) · grid scan

## B57 [theorem] L1 → L1
Zero length, and still moving.
EQ: g(t, t) = 0 while ∂ t Π ≠ 0
SUB: Hermitian: g(t, t) = ½‖∂ t Π‖² · biorthogonal: Π² = Π, Π ≠ Π †
CAP: 
say: A third class of stratum appears the moment the projector stops being self-adjoint. In the Hermitian case zero length forces the projector to be frozen, because the metric is half its squared derivative. Biorthogonally that identity is void, and a direction can have no length while the state moves steadily along it.
closed: Closed when On the inner and outer walls of B55 the kernel is transverse instead: those are folds, not null strata.
why: For Π = Π † , g(t, t) = Tr(Π∂ t Π∂ t Π) = ½Tr((∂ t Π)²) = ½‖∂ t Π‖², so zero length means ∂ t Π = 0. For an oblique projector Tr((∂ t Π)²) is not a norm, and it can vanish while ∂ t Π does not.
witness: Twelve points round |k| = 0.936750: g(t, t) ≤ 10⁻⁷ throughout while ½‖∂ t Π‖² = 0.357143 and ‖Π − Π † ‖ = 1.3628. Hermitian control on a lattice band: g(t, t) = ½‖∂ t Π‖² to 4e-11 in 20 random directions.
REF: Operator-First Atlas v5 · Atlas v5 L1 (GEOWALL-02) · finite differences

## B58 [conjecture] L3 → L7
A collective cone exceeds its parts.
EQ: O(A ∪ Σ B) = O(A) + O(B) + Σ k log(1 − μ k ) ≤ O(A) + O(B)
SUB: ⇒ C(A ∪ B) ⊇ C(A) ∪ C(B) · the obstruction cancelled at the seam narrows nothing thereafter
CAP: 
say: Because joining is subadditive, a composite carries less obstruction than its parts held apart, and the obstruction that cancels at the seam is obstruction that no longer narrows anything. The composite therefore has more admissible room than the pieces it was assembled from: an operator statement of a collective doing what none of its parts could.
closed: Closed when Subadditivity is a theorem; the step from less obstruction to a larger admissible cone is the conjecture.
why: The Schur complement gives det(I + R M ) = det(I + R A ) det(I + R B − ε † (I + R A )⁻¹ε); factoring out det(I + R B ) leaves Σ log(1 − μ k ) with μ k ∈ [0, 1), each term ≤ 0.
witness: 148 random positive gluings: the identity holds to 10⁻¹²; the interface term is never positive (largest -0.300, mean -1.662).
REF: UPG v3.2 · UPG v3.2 Theorem 4.3 · random gluings

## B59 [reading] L3 → L3
Two cones, deliberately not identified.
EQ: goal scope ≠ admissible continuation
SUB: any relation arrives as a numbered crossing with hypotheses
CAP: 
say: The scope of goals a system can pursue and the set of continuations a transport may take are both cones, and both concern what is reachable. They are not the same object and are kept apart on purpose. If a relation between them exists it must arrive as a crossing with stated hypotheses, never as a word that happens to fit. Even two cones drawn from one interface are different sets.
closed: Closed when This is a rule of the atlas, graded as a reading.
why: A cone is fixed by its defining inequality. The transmission cone at an interface is |θ| < arcsin√(1/κ); the resolvability cone from the normal is sin²θ ≥ ε. Neither inequality implies the other.
witness: At κ = 4 and ε = sin²10°, over whole degrees from −89° to 89°: 42 directions lie in both cones, 19 only in the transmission cone, 118 only in the resolvable one.
REF: Operator-First Atlas v5 · Atlas v5 L3 · set comparison

## B60 [theorem] L1 → L1
Saturation flags a hidden rank-one structure.
EQ: k(n − k) = 1 ⇒ |Ω|² = 4 det g (converse false)
SUB: equality ⟺ (1 − Π)∂ x ψ and (1 − Π)∂ y ψ complex-parallel
CAP: 
say: The bound is tight exactly when the two projected tangent vectors are complex-parallel. When the tangent space is a single complex line that is automatic, so every two-level system saturates. The converse fails: a chiral three-band kagome model at flux π/2 per triangle saturates across the whole zone with curvature present. Saturation diagnoses rank-one structure, not a count of levels.
closed: Closed when The forward statement needs the tangent space to be one complex line; at a special symmetry point equality can occur without it.
why: det Q = |v₁|²|v₂|² − |⟨v₁, v₂⟩|², which is zero exactly when v₁ and v₂ are complex-parallel (Cauchy–Schwarz equality). With k(n − k) = 1 the tangent space is a single complex line, so they always are.
witness: Kagome at 3φ = π/2: bands 1 and 3 saturate at 100% of 440 zone points with curvature, band 2 carries none; at 3φ = 0.9 only 1% saturate. At one point the projected derivatives of band 1 are complex-parallel to 1 − 0e+00.
REF: Operator-First Atlas v5 · Atlas v5 L1 (CHECK-B60-01, PUBLISHED-BANDS-02) · zone scan, finite differences

## B61 [theorem] L0 → L6
Size and mass cannot scale the same way.
EQ: a₀ = ħ/(αmc)
SUB: with ħ, c and α fixed, a₀ ∝ 1/m exactly · no coefficient to argue about
CAP: 
say: The scale dictionary is not a free list. Two of its entries are locked to each other by one dimensionless constant, and that constant is among the most tightly measured numbers in physics. Any scheme asserting that length and mass scale the same way is asserting that ħ or α moves. This is the calibration station reaching the scale layer: no absolute reference of size, but the dictionary implementing it has one rigid rod in it.
closed: Closed when Exact within nonrelativistic quantum mechanics; relativistic and recoil corrections are parts per million.
why: Balancing kinetic ħ²/ma² against Coulomb αħc/a fixes a = ħ/(αmc); with ħ, c, α constant, a·m is constant.
witness: a₀ = 5.291772e-11 m (CODATA 5.29177210903 × 10⁻¹¹). Hydrogen (reduced mass) 5.294654e-11 m; muonic hydrogen 2.847475e-13 m. Their ratio 185.942047 equals the inverse reduced-mass ratio 185.942047.
REF: Operator-First Atlas v5 · Atlas v5 L0/L6 (CODATA 2018) · arithmetic

## B62 [conjecture] L0 → L7
The station travels twice.
EQ: partial corr(compactness, surface density | mass) ≈ 1
SUB: source: any real secondary parameter must clear 0.080 dex per galaxy; one regime keeps information, r = 0.46
CAP: 
say: The same structure the screening measurement found turns up in a field with no operators in it, found by someone else. After mass control two candidate galaxy parameters carry statistically indistinguishable information, so the data cannot say which one it is seeing. One regime keeps information, gas-dominated low-acceleration disks, so the source reads this as a floor with a door in it rather than a null.
closed: Closed when The galaxy numbers are the source’s; what is computed is the mechanism on synthetic galaxies.
why: log C = log M − log R and log Σ = log M − 2 log R − log π. Once mass is removed, both residuals are linear in the residual of log R alone, so their partial correlation is exactly one; only noise on the proxies themselves lowers it.
witness: 4000 synthetic galaxies: partial correlation 1.000000 noise-free, 0.976 with 0.03 dex measurement noise on each proxy.
REF: Operator-First Atlas v5 · Atlas v5 L0/L7 (galaxy scaling study, quoted) · synthetic mechanism

## B63 [reading] L6 → L7
A rescaling can only be seen as a running.
EQ: A = (c/π²) log(ξ/a) log(1/ε)
SUB: exact on the projector layer and in the infrared; logarithmic in the ultraviolet
CAP: 
say: A global rescaling leaves every dimensionless observable untouched, which is the lemma, so it has no power-law channel to appear in. If a units-rescaling theory has content, the content is logarithmic. Entered as a reading rather than a result: the atlas’s logarithm is an entanglement census and not a coupling constant, so what transfers is the shape and not the coefficient.
closed: Closed when The transfer to a units-rescaling cosmology is a reading.
why: Dimensionless observables are invariant under a common rescaling. The entropy of a gapped interval grows as (c/6) log(ξ/a) per cut, and the census rate is (6/π²)S (B80), giving A.
witness: Infinite SSH chain, interval of 1200 cells, two cuts: S = 1.270, 1.580, 1.859, 2.117, 2.365, 2.605 at ξ ≈ 9, 19, 39, 79, 159, 319; the local slope dS/d log ξ falls 0.430, 0.394, 0.370, 0.355, 0.346 toward 1/3. Rescaling both hoppings by 3.7 leaves the correlation matrix unchanged to 10⁻¹⁶.
REF: Operator-First Atlas v5 · Atlas v5 L6/L7 · free-fermion spectra

## B64 [theorem] L2 → L2
One operator, five names.
EQ: [C, Cᵀ] = −2[S, K] ⇒ Φ = ½‖[C, Cᵀ]‖² = 2‖[S, K]‖² = sin²θ
SUB: C normalized and rank one in the limit · θ the angle between its image and coimage · K = tan θ in the calibration’s normalization
CAP: 
say: Departure from normality, the stress functional, and the principal angle between the transport’s image and coimage are one measurement carried under several names. Writing the matrix as a symmetric plus a skew part makes the chain two lines. For the continued-fraction transports of the calibration the same angle also reads the value, which is the fifth name.
closed: Closed when The value reading K = tan θ uses the calibration’s normalization of continued-fraction transports; the other links are general.
why: B2 gives [C, Cᵀ] = −2[S, K]. For P = uvᵀ with unit u, v: PPᵀ − PᵀP = uuᵀ − vvᵀ, whose squared Frobenius norm is 2 − 2(u·v)² = 2 sin²θ.
witness: Random matrices at n = 2, 3, 4, 5, 8, 12: the ratio ‖[C, Cᵀ]‖/‖[S, K]‖ = 2.000000000000 and Φ/2‖[S, K]‖² = 1 to 1e-12. Rank-one P at twelve angles: Φ = sin²θ exactly. The 2×2 transport [[2, 3], [1, 0]] after 30 steps: Φ = 0.200000000000 = sin²θ.
REF: Projector calibration · Projector calibration §8, Fact 3 · random matrices, rank-one sweep

## B65 [theorem] L2 → L1
Two diagnostics, not two views.
EQ: R(z) = (zI − A)⁻¹ · Π = (1/2πi)∮ Γ (zI − A)⁻¹dz
SUB: pseudospectral analysis and Kato theory are complementary, not equivalent
CAP: 
say: One operator, two questions. The resolvent asks how sensitive the operator is; the contour projector asks what stays stable. They are not two views of one number: a scaled shift has an enormous resolvent and a trivial projector, while a close pair has a modest resolvent on the outer circle and a huge split projector. High sensitivity with low persistence reads as fragile and the reverse as robust, and that reading is guidance, not a theorem.
closed: Closed when Neither number bounds the other in general; the quadrant reading is interpretive.
why: ‖R(z)‖ on Γ is the inverse distance to the pseudospectrum; ‖Π‖ is the condition of the enclosed invariant subspace. A nilpotent shift has all its spectrum at 0, so the projector onto all of it is I while its resolvent grows with the shift. A close pair split by a small contour has a projector of norm ∼ 1/gap.
witness: Scaled 4×4 shift (8 on the superdiagonal), |z| = 1: max‖R‖ = 520.1, ‖Π‖ = 1.000. Pair [[0, 1], [0, 0.05]]: max‖R‖ on |z| = 1 is 1.68, the projector round the eigenvalue 0 has norm 20.02.
REF: Operator-First Atlas v5 · Atlas v5 L2 · contour quadrature, resolvent norms

## B66 [theorem] L3 → L1
The wall is branched, and squareness is why.
EQ: det G = (det X)² · D = {det G = 0} = {det X = 0}
SUB: the rotation-reduced shape space is the double cover of Σ branched over D · three planar bodies: |W| = ½, W₃ = det X
CAP: 
say: Most walls in this atlas are places where rank drops; this one also has two sheets. Because the Gram invariant is the square of the determinant, the sign of det X survives as a covering datum. For three bodies in the plane the cover is a sphere of radius one half, with the signed area as the third coordinate and the collinear configurations as the equator. It works because the body count is one more than the dimension.
closed: Closed when For N ≠ d + 1 the Gram invariant is not a square of anything and the cover does not exist in this form.
why: (RX)ᵀ(RX) = XᵀX for every orthogonal R, and det(RX) = det R det X: the two orientations give the same G and opposite det X. With g₁₁ + g₂₂ = 1, ((g₁₁ − g₂₂)/2)² + g₁₂² + det G = ¼.
witness: 500 random planar triangles: |W|² = ¼ and det G = (det X)² to 2e-16; reflecting each one leaves G unchanged and flips the sign of det X in 500 of 500.
REF: Ladder v4 · Ladder v4 Theorem 2.4, Corollary 2.5 · random configurations

## B67 [theorem] L1 → L5
A record that is a group element.
EQ: closed loop in Σ ⇒ open lift in P, the gap ∈ SO(d)
SUB: obstructed exactly on the isotropy strata r ≤ d − 2
CAP: 
say: Every other memory on these sheets is an integer or a phase. This one is neither: carry a closed curve of shapes and lift it with zero angular momentum, and the lift fails to close by an element of the rotation group. For small loops the rotation grows with the area enclosed. The transport operator does not notice, because it lives on the base and the connection lives on the total space.
closed: Closed when On isotropy strata (collinear configurations in three dimensions) the lift is obstructed and the connection is undefined.
why: Zero angular momentum gives φ̇ = −Σ(s i × ṡ i )/Σ|s i |², a one-form on shape space. Its integral round a loop is, by Stokes, the curvature integrated over the enclosed area, so small loops give rotations proportional to area.
witness: Three equal masses, one vertex driven round a loop of size a: net rotations 0.003386, 0.013533, 0.053952 rad at a = 0.05, 0.1, 0.2; doubling a multiplies it by 3.9967. A retraced loop gives 1e-16.
REF: Operator-First Atlas v5 · Atlas v5 L1/L5; Four-Body Problem Theorem 1 · numerical lift

## B68 [theorem] L2 → L5
Paired spectrum is where the integers come from.
EQ: λ ∈ spec(D) ⇒ −λ ∈ spec(D)
SUB: D = [[0, A], [A†, 0]] · index, signature and winding are three readings of one symmetry
CAP: 
say: A chiral root operator has a spectrum symmetric about zero, and every integer the framework spends is a way of counting that symmetry: the index counts what the pairing cannot pair, the signature counts the imbalance on a circle, and the winding counts how the pairing turns as a parameter is carried around. Take the pairing away and none of the three is defined.
closed: Closed when The finite ledger needs the spectral density only through symmetric functionals.
why: ΓDΓ = −D maps a λ-eigenvector to a −λ-eigenvector; nonzero eigenvalues pair, zero modes need not, and dim ker A − dim ker A† is invariant.
witness: Random 5 × 7 block: the spectrum is symmetric to 4e-15 with exactly 2 zero modes = 7 − 5. SSH chain of 120 sites: winding of t₁ + t₂e ik is 0, 1, 1 and the open chain has 0, 2, 2 zero modes.
REF: Operator-First Atlas v5 · Atlas v5 L2/L5 · random block; SSH chain

## B69 [measured] L2 → L0
A gap predicts a rate, and picks the route.
EQ: digits per step = −log₁₀|λ₂/λ₁| of the limiting step
SUB: one 3 × 3 eigenvalue computation, without running the transport
CAP: 
say: One three-by-three eigenvalue computation on the limiting step operator predicts how fast a product transport collapses to rank one, without running it. In the source, scored over forty-two directions at a cost proxy of one matrix multiply per step, the ranking returned blind the trajectory the source problem itself chose as optimal. The cost proxy ignores coefficient growth, and the prediction is of rank-one collapse rather than of direction convergence, which are different quantities.
closed: Closed when The 42-direction ranking is the source’s.
why: Products of M ∞ are dominated by λ₁ n ; the ratio of the top two singular values grows as |λ₁/λ₂| n up to a fixed conditioning factor that cancels in the per-step rate.
witness: Eight random limiting operators with predicted rates from 1.17 to 6.84 digits per step, products in 120-digit arithmetic: worst relative error 1.2e-05. The source measured 0.94% over 1.05 to 7.21 digits.
REF: Operator-First Atlas v5 · Atlas v5 L2/L0 · high-precision products

## B70 [theorem] L1 → L2
Two null-space questions, and confusing them costs a programme.
EQ: kernel along the locus vs kernel across it · diabolical gap ∼ r vs exceptional gap ∼ √r
SUB: metric: along ⇒ Π constant on the locus, a coordinate pole · across ⇒ Π varies, a genuine stratum
CAP: 
say: When something degenerates there are two different questions and one word for both. For a metric: does the kernel point along the degenerate locus, so the projector is constant there and the locus is a coordinate pole; or across it, so the locus is a genuine stratum. For an operator: does the kernel keep its dimension, a diabolical point with a gap linear in the distance, or collapse, an exceptional point with a gap going as the square root.
closed: Closed when Higher-order tangencies give other exponents (B90); the two shown are the generic ones.
why: A diabolical point has a two-dimensional eigenspace, so first-order perturbation theory splits it linearly. An exceptional point is a Jordan block: the characteristic polynomial is λ² − δ, so the eigenvalues are ±√δ.
witness: Over distances 10⁻⁶ … 10⁻¹: a symmetric 2×2 crossing gives gap slope 1.000000; the Jordan family [[0, 1], [δ, 0]] gives 0.500000.
REF: Operator-First Atlas v5 · Atlas v5 L1 · exponent fits

## B71 [measured] L1 → L5
Distance is blind to orientation; holonomy is not.
EQ: √det g = |Ω|/2 (two bands)
SUB: across Ω = 0: det g agrees, Ω changes sign
CAP: 
say: The two-band identity ties the metric determinant to the size of the curvature, never its sign. On the two sides of a locus where the curvature vanishes, det g reads nearly the same and is useless for telling which side you are on, while the curvature flips. That is why a phase keeps tracing after the vectors are gone, and why what a surface leaves behind is a holonomy rather than a length.
closed: Closed when With more bands the identity becomes an inequality and det g carries some independent information.
why: B32 gives 4 det g = Ω², a function of Ω² only. Any two points with |Ω| equal have equal det g whatever the sign; the sign is the orientation of the triple product n̂·(∂ x n̂ × ∂ y n̂), which the metric never sees.
witness: Lattice H = sin k x σ x + sin k y σ y + (1 + cos k x + cos k y )σ z along k y = 0.4: Ω vanishes at k x = 2.0708. At ±0.05 from it det g = 1.43e-05 and 1.90e-05, while Ω = +0.0076 and -0.0087.
REF: Operator-First Atlas v5 · Atlas v5 L1 · finite differences along a line

## B72 [theorem] L2 → L1
The gap is a stiffness.
EQ: dΣ ↦ dΠ, singular values 1/|λ in − λ out |
SUB: each of multiplicity two, the rest exactly zero · dΠ = Σ a∈in, b∈out (|a⟩⟨a|dΣ|b⟩⟨b| + h.c.)/(λ a − λ b )
CAP: 
say: The map from a perturbation of the operator to the resulting rotation of the projector is linear, and its singular values are the reciprocal gaps between what is inside the block and what is outside. Each appears twice and everything else is exactly zero. Read as mechanics: the perturbation is a load, the rotation the deformation, the gap the modulus.
closed: Closed when As a gap closes its compliance diverges; at an exceptional point the map is no longer linear (B70).
why: First-order perturbation theory gives the formula for dΠ. Each in–out pair (a, b) contributes a real and an imaginary off-diagonal direction, both mapped with gain 1/|λ a − λ b |; perturbations inside either block, and diagonal ones, do not move Π.
witness: Five levels (−2, −1.3 | 0.4, 1.1, 2.7), two inside: the finite-difference Jacobian on the 25-dimensional space of Hermitian perturbations has 12 nonzero singular values, matching the six reciprocal gaps each twice to 2e-09; the other 13 are zero.
REF: Operator-First Atlas v5 · Atlas v5 L2; Davis–Kahan bounds (classical) · finite-difference Jacobian

## B73 [theorem] L2 → L1
An exponent derived, not fitted.
EQ: ⟨L|R⟩ ∼ gap ⇒ K ∼ gap⁻², F ∼ gap⁻³
SUB: naive count four; antisymmetry of the numerator removes one
CAP: 
say: At a square-root collision the biorthogonal overlap closes like the gap, so the Petermann factor diverges as the inverse square of the gap. The curvature counted naively would carry four powers; the antisymmetry of the sum-over-states numerator removes one, leaving three. The decomposition turns a fitted number into a derivation with named parts.
closed: Closed when A higher-order exceptional point changes the counting.
why: Each colliding mode, normalised by ⟨L|R⟩ = 1, carries gap −1/2 ; the four vector factors and the squared denominator give gap⁻⁴. Approaching the collision R b → R c and L b → L c , so the antisymmetrised numerator vanishes at leading order and one power is lost.
witness: A 3×3 family with a square-root collision, curvature from the closed form over gaps 0.2 … 0.002: slope -2.99999; Petermann factor slope -1.99730; the three band curvatures sum to zero to 1e-16 of the largest.
REF: Paper XI v21 · What Transport Keeps · Paper XI v21 Theorem 3, Lemma 1, Proposition 5 · closed-form curvature, slope fits

## B74 [theorem] L3 → L3
A degenerate stratum repels.
EQ: g ∥ sin²θ = C and sin²θ ≤ 1 ⇒ g ∥ ≥ C
SUB: Clairaut: the along-interface momentum is conserved · turning point where g ∥ = C
CAP: 
say: The conserved quantity of the refraction law does the work by itself. Since the squared sine cannot exceed one, a path can only enter regions where the metric component along the interface is at least the conserved value. A path aimed at a stratum where that component falls has to turn before it arrives; only an exactly normal path reaches the degeneracy.
closed: Closed when If the kernel of g is transverse rather than tangent, the stratum is a fold and the argument changes (B57, B179).
why: For a unit-speed geodesic of dx² + g ∥ (x)dy², p = g ∥ ẏ is conserved and sin²θ = g ∥ ẏ² = p²/g ∥ ≤ 1, so g ∥ ≥ p². The path turns where equality holds.
witness: Metric dx² + x²dy² with C = 0.10878: the integrated geodesic turns at g ∥ = 0.108780000000.
REF: IQGT v7.3.1 · IQGT v7.3.1 Propositions 8.1, 8.3 · ODE integration

## B75 [theorem] L2 → L5
The middle of an ordered spectrum cancels.
EQ: extremal: partners on one side, terms add · middle: partners on both sides, terms cancel
SUB: Σ c≠b w bc /(λ b − λ c ) · tennis-racket signs (I b − I a )(I b − I c )
CAP: 
say: In a sum over pairs indexed by an ordered spectrum, an extremal element has every partner on one side and its contributions accumulate; a middle element has partners on both sides and theirs cancel. That is why a middle band can decay a power faster than its neighbours while being made of terms an order larger. The bookkeeping is the tennis-racket theorem’s, with eigenvalues in place of moments of inertia.
closed: Closed when The cancellation is leading-order; the size of what remains depends on the weights.
why: The sign of λ b − λ c is the same for all partners of an extremal b and splits for a middle b. With symmetric spacing the middle sum vanishes exactly; with weights it vanishes at leading order. For the racket, the squared growth rate about axis b has the sign of (I b − I a )(I b − I c ), negative only for the middle axis.
witness: Nine equally spaced levels: Σ1/(λ b − λ c ) runs -2.7179 at the bottom to 2.7179 at the top and is 3e-16 at the middle. Moments 1, 2, 3: signs [2.0, -1.0, 2.0], so only the middle axis is unstable.
REF: Operator-First Atlas v5 · Atlas v5 L2 (tripartite sheet) · exact sums

## B76 [conjecture] L3 → L4
A degenerate point is a count in hiding.
EQ: 24 > (n − 1)² = 16 at n = 5
SUB: three equal charges and two small axial ones; the central equilibrium unfolds into twenty-one [C]
CAP: 
say: An external result of 2026: the long-standing bound on non-degenerate critical points of the potential of n sources fails already at five, by a mechanism this atlas uses everywhere. A degenerate equilibrium is not one feature: perturb it and it unfolds into a bounded family that persists, so the counts before and after are different numbers. A feature destroyed by a small perturbation is measure zero; a feature created by one was there, folded up.
closed: Closed when The 24 > 16 counterexample is the cited external result; what is computed here is the unfolding mechanism.
why: A degenerate critical point has a vanishing Hessian determinant; a perturbation splits it into nondegenerate points whose number is bounded by the local multiplicity of the gradient map, and nondegenerate points persist under further small perturbation.
witness: The monkey saddle x³ − 3xy² has one degenerate critical point at the origin. Adding 0.1(x² + y²) gives 4 nondegenerate critical points, each with nonzero Hessian; at 0.05 it is again 4.
REF: Operator-First Atlas v5 · Atlas v5 L3/L4 (2026 counterexample to the Maxwell bound, cited) · Newton search with Hessian check

## B77 [conjecture] L4 → L6
The dictionary’s extremal limit is a packing number.
EQ: sin²θ ≥ ε with θ = 60° ⇒ ε = ¾
SUB: at that one threshold the census count is the kissing number; the eleven-dimensional record moved to 604 this year [C]
CAP: 
say: The census asks how many directions stay distinguishable at a threshold and answers with a depth, dimension-free. Fix the threshold at three quarters and the same question becomes extremal: the largest set of directions pairwise at sixty degrees or more, the kissing number, which is dimension-specific and open in most dimensions. The atlas’s capacity results are safe because they are threshold statements; sharpening one into an exact maximum would rest on records still being moved.
closed: Closed when Kissing numbers are known exactly only in a few dimensions; the dimension-11 record is cited.
why: sin²θ ≥ ¾ ⟺ |cos θ| ≤ ½ ⟺ θ ≥ 60° for lines; the largest such set of vectors around a sphere is the kissing configuration.
witness: Checked pairwise: the hexagon gives 6 in d = 2, the icosahedron 12 in d = 3, the 24-cell 24 in d = 4, and the E8 roots 240 in d = 8, every pair at least 60° apart.
REF: Operator-First Atlas v5 · Atlas v5 L4/L6 (kissing records, cited) · explicit configurations

## B78 [theorem] L2 → L1
One contour, any function, no eigenvectors.
EQ: f(A) = (1/2πi)∮ Γ f(z)(zI − A)⁻¹dz
SUB: f = 1: the block projector · f = log: the ledger · f = z: the block’s weighted mean
CAP: 
say: Take any function holomorphic near the spectrum, integrate it against the resolvent round a contour, and the result is an operator, with no eigenvector formed anywhere. That is why objects built this way survive what eigenvectors do not: a Jordan block inside the contour changes nothing about the integral. The block projector, the ledger and the mean are the same tool at three choices of f.
closed: Closed when The contour must stay separated from the rest of the spectrum; as it is squeezed the integral’s conditioning worsens.
why: The Riesz–Dunford calculus: the resolvent is analytic off the spectrum, so the integral depends only on the enclosed spectral part and agrees with f applied to it, Jordan blocks included. Taking the trace gives the sum of f over the enclosed eigenvalues with algebraic multiplicity.
witness: A 3×3 with a Jordan block at 1 and an eigenvalue at 3, contour |z − 1| = 0.5: Tr Π = 2.000000000000 with ‖Π² − Π‖ = 2e-14; Tr log(2 + A) over the block = 2.197224577336 = 2 log 3; Tr AΠ = 2.000000000000.
REF: Gravity Ledger Ed. 6 · Gravity Ledger Ed. 6 Theorem 13 · trapezoidal contour quadrature

## B79 [theorem] L5 → L1
When the vector is unavailable, take the phase.
EQ: (1/2π) Δ arg d(λ) ∈ ℤ, no eigenvector at the collision
SUB: d = discriminant, a scalar built from the operator alone
CAP: 
say: At a collision there is no eigenvector to carry, and normalising one is the step that fails. The move is to stop asking for the vector. Build a scalar from the operator that is blind to everything the vector is not, a discriminant, a determinant, the trace of a resolvent, and take the winding of its argument round the loop. It is an integer, it needs no basis, and it is defined where the eigenvector is not.
closed: Closed when The integer says how many zeros the loop encloses (with multiplicity); it does not say which eigenvalue is which.
why: A nonvanishing continuous function on a loop has a well-defined change of argument, a multiple of 2π by continuity; the discriminant of [[0, 1], [z, 0]] is 4z, which winds once round z = 0. The eigenvalues ±√z are not single-valued on the loop, which is why they swap.
witness: Loop |z| = 0.3 round the exceptional point of [[0, 1], [z, 0]]: winding 1.000000000000. The eigenvalue √z tracked continuously once round returns as −√z (miss 7e-17).
REF: Universal Projector Geometry v3.2 · UPG v3.2 Theorem 4.1 · unwrapped phase

## B80 [measured] L4 → L6
The running is measured from two sides.
EQ: dN/dΛ ε = (6/π²) S
SUB: Λ ε = log(1/ε) · ∫H(ν(ε))dε = π²/3 · the census counted and the entropy computed share no machinery
CAP: 
say: The number of resolvable channels rises with the depth of the threshold, and that rate is predicted independently, with no directions in the computation at all, by the region’s entanglement entropy. Counted against predicted on a critical free-fermion interval, the two agree to about one percent. The source measured the same in two cells, to seven and two percent.
closed: Closed when The bridge assumes a uniform level density; it is asymptotic in the size of the region.
why: With ν = 1/(1 + e ε ), ∫H(ν(ε))dε = π²/3, so a uniform density ρ per unit ε carries S = (π²/3)ρ. The census counts levels with |ε| < Λ, so dN/dΛ = 2ρ = (6/π²)S.
witness: Critical half-filled chain, intervals of L = 100, 400, 1600: counted rate 1.3560, 1.6645, 1.9643 against (6/π²)S = 1.3746, 1.6555, 1.9364.
REF: Price of a Direction v4 · Price of a Direction v4 Lemma B.5 · free-fermion spectra

## B81 [theorem] L2 → L1
The transport is flat; the bundle keeps the curvature.
EQ: F b = Σ c≠b [⟨L b |∂ n T|R c ⟩⟨L c |∂ k T|R b ⟩ − (n ↔ k)]/(λ b − λ c )²
SUB: Σ b F b = 0 · flat ambient connection, curved spectral sub-bundle
CAP: 
say: A transport can be exactly flat, with every loop closing, while the eigenline bundle of its step operator carries genuine curvature. The curvature comes from a closed form with no eigenvector derivative and no gauge choice, and the bands sum to zero. Since the ambient connection has no curvature to give, the geometry belongs to the bands.
closed: Closed when At a collision the individual band curvatures diverge (B73) while the block stays bounded (B35).
why: The closed form is the biorthogonal sum-over-states Berry curvature, obtained from ∂R b = Σ c≠b R c ⟨L c |∂T|R b ⟩/(λ b − λ c ). Each pair (b, c) enters F b and F c with opposite signs, so the sum vanishes. A gauge-generated transport M = G(x + h)G(x)⁻¹ closes every plaquette identically.
witness: A 3×3 transport built from a smooth gauge field: plaquette defect 5e-16. Its step matrix’s eigenlines carry curvature -0.4329, -0.4329, +0.8658 (real parts), summing to 0e+00.
REF: Paper XI v21 · Paper XI v21 Proposition 1, Corollary 1 · finite differences, closed form

## B82 [derived] L2 → L2
The recessive constant crosses the collision.
EQ: F b = Σ c≠b (ρ b − ρ c )β bc β cb
SUB: ∂ n T = (∂ k T)Λ + D, [Λ, T] = 0 · ρ dom = −4(2 + √2), ρ mid = 5/n, ρ rec = −4(2 − √2) on the Catalan field
CAP: 
say: When one derivative of the transport is the other times an operator commuting with it, each band curvature factors into a rate difference times a gauge-invariant two-cycle. On the Catalan field the three rates have three causes: the dominant one is a closed form in √2, the middle one is forced down a power by the sum rule, and the recessive constant stays bounded straight through the exceptional point, where everything built on an eigenvector diverges.
closed: Closed when The three Catalan rates are source measurements on that field; which closed form ρ c (λ c ) takes, and the Stokes cusp, stay open.
why: With ⟨L b |∂ n T|R c ⟩ = ρ c ⟨L b |∂ k T|R c ⟩ for b ≠ c, the (b, c) term of the closed form becomes −β bc β cb (ρ c − ρ b ), the squared gap cancelling against the two factors of λ b − λ c .
witness: A 3×3 family built with Λ having eigenvalues −4(2 + √2), 0.05, −4(2 − √2): the closed form and the factorised sum agree to 1e-8 in magnitude for all three bands, and the bands sum to zero. The transverse ratios g dom , g rec = −7 ∓ 4√2 are the roots -12.656854, -1.343146 of x² + 14x + 17.
REF: Paper XI v21 · Paper XI v21 Propositions 2–4, Theorem 2 · closed form vs factorisation; source constants quoted

## B83 [measured] L0 → L2
The frame is part of the instrument.
EQ: same trajectory, same data; only the frame changes
SUB: source: fixed frame 2.7% → 25.8% · matched frame 1.7 × 10⁻⁵
CAP: 
say: A transport read in a fixed reference frame accumulates apparent error that is smooth, growing and entirely convincing. It is drift of the frame, not of the physics: read in the frame matched to the trajectory, the same run holds to the adiabatic error from end to end. A gauge is an instrument setting. Every other control at L0 is a control on the data; this one is a control on the coordinates the data arrives in.
closed: Closed when The source’s 2.7% → 25.8% and 1.7 × 10⁻⁵ are its own run.
why: Adiabatic evolution keeps ψ in the instantaneous ground state up to O((θ̇/gap)²); the starting basis vector differs from it by sin² of the angle turned, which grows with the run whatever the physics does.
witness: A two-level field turned by 1.2 rad over T = 40 (gap 1): the fixed-frame loss reads 0.57% at a tenth of the run and 30.9% at the end; in the matched frame it never exceeds 9.0e-04, the adiabatic error.
REF: Operator-First Atlas v5 · Atlas v5 L0/L2 · time-sliced propagation

## B84 [theorem] L2 → L3
Two sectors say what, one says why.
EQ: H N (ε) = A + D₀ + εE
SUB: transport · obstruction · generator · eigenvalue shift O(ε²), non-normality O(ε)
CAP: 
say: The symmetric part of the operator splits into a transport background and an obstruction sector of symmetric Hessians; together they account for everything the eigenvalues do. The skew sector is neither potential nor transport: it is the generator of non-normality. To first order it leaves every eigenvalue where it was while the departure from normality grows linearly. The generator is skew only to leading order in the gradient; at the next order it acquires a symmetric part and the sectors blend.
closed: Closed when The decomposition is exact; the clean separation of roles is asymptotic.
why: For symmetric S with eigenvector v, the first-order eigenvalue shift is vᵀEv = 0 for skew E, so eigenvalues move at O(ε²). Meanwhile HHᵀ − HᵀH = 2ε[E, S] + O(ε²) by B2, which is first order.
witness: A random symmetric 5×5 plus a skew ε-term, ε = 10⁻⁴ … 10⁻¹: the largest eigenvalue shift has slope 2.0001; ‖[H, Hᵀ]‖ has slope 1.000000.
REF: Operator-First Atlas v5 · Atlas v5 L2 (tripartite sheet) · slope fits

## B85 [theorem] L1 → L1
The real part of a rank-one complex form is never definite.
EQ: det Re(uuᵀ) = −[Im(ū₁u₂)]²
SUB: = −|u₁|²|u₂|² sin²Δφ · zero only when the two amplitudes share a phase
CAP: 
say: A rank-one complex symmetric matrix does not have a rank-one real part: its real part has determinant minus a square, never positive. This is the bilinear counterpart to B60. Saturation there needs the projected derivatives complex-parallel; degeneracy here needs them real-parallel, which is strictly stronger. A pair of real, parity-clean probes supplies it, which is why such a pair returns exactly zero.
closed: Closed when For the sesquilinear form uu † the real part is semidefinite and the statement is different.
why: Write u₁ = x + iy, u₂ = s + it. Then Re(u₁²)Re(u₂²) − Re(u₁u₂)² = (x² − y²)(s² − t²) − (xs − yt)² = −(xt − ys)², and xt − ys = Im(ū₁u₂).
witness: Symbolic expansion in sympy: det Re(uuᵀ) + (xt − ys)² = 0 identically, and Im(ū₁u₂) = xt − ys.
REF: Gravity Ledger Ed. 6 · Gravity Ledger Ed. 6 Corollary 11 · sympy, exact

## B86 [theorem] L1 → L3
The pairing that pins the geometry shut degenerates on the divisor.
EQ: MᵀB = BM, B = diag(t/g), ‖B‖ = max t i /g i
SUB: M = 2(D t − g tᵀ) · reciprocity forces det g ≤ 0 for symmetric probes
CAP: 
say: The symmetrisation of the ladder is a statement about a pairing, not only a similarity: the transport is complex-symmetric under the bilinear form diag(t/g). Reciprocity then pins the probe geometry shut across the regular stratum. And the pairing’s norm diverges exactly where a Gram eigenvalue goes to zero, so it fails on the locus that already carries the Jordan blocks.
closed: Closed when On the divisor B ceases to exist, which is where defective collisions can sit (B42).
why: B g = t, so B(g tᵀ) = t tᵀ = (g tᵀ)ᵀB, and B D t = D t B because both are diagonal. Hence MᵀB = BM. Its entries t i /g i diverge as g i → 0.
witness: 200 random cases: MᵀB = BM to machine precision. With t = (1, 0.8, 0.6) and g min from 0.2 to 10⁻⁶, ‖B‖ grows from 5.0 to 1.0e+06.
REF: Ladder v4 · Three-Body v3 · Ladder v4 Theorem 6.5 · Three-Body v3 Theorem 9 · Gravity Ledger Theorem 10 · random matrices

## B87 [theorem] L2 → L3
A symmetry that forbids the linear coupling makes the degeneracy quadratic; where it allows it, or is broken, the crossing is conical.
EQ: forbidden: gap ∼ ϑ², holonomy +1 · allowed or broken: gap ∼ r, holonomy −1
SUB: selection rule: a linear term needs the displacement’s symmetry type inside the symmetric square of the degenerate pair’s
CAP: 
say: At a degenerate point fixed by a symmetry, what decides the order of the crossing is whether that symmetry allows a linear coupling between the degenerate pair and the displacement. On the equal-mass shape sphere the operator is invariant under every rotation about the pole: the traceless part turns twice as fast as the displacement, no linear term survives, and the gap closes quadratically with no Berry phase. A threefold symmetry alone would allow it, as in the Jahn–Teller cone; and unequal masses break the symmetry and leave genuine cones.
closed: Closed when The weights must be read from the actual action; naming the group is not enough (Z₃ allows what SO(2) forbids).
why: Under a rotation by α about the fixed point the displacement turns by α and the traceless symmetric tensor by 2α. A linear map between them is equivariant for all α only if it vanishes, so continuous rotation symmetry forces the quadratic term. For α = 2π/3 alone, turning by 2α equals turning by −α, so the conjugate linear map is allowed: the Jahn–Teller cone.
witness: Equal masses: gap/ϑ² = 0.996671, 0.999967, 0.9999997, 0.99999998 at ϑ = 10⁻¹ … 10⁻⁴; holonomy +1; the operator is rotation-invariant about the pole to 2e-15. Masses 1, 2, 3: gap/r → 0.40062 at the conical point, holonomy -1. The linear coupling [[x, −y], [−y, −x]] is equivariant under the 120° rotation to 8e-16 and fails under a generic rotation by 1.22; its cone has gap/r = 2.0.
REF: Three-Body v3 · Three-Body v3 Theorem 5, Proposition 13, Remark 7 (repaired) · three-body operator rebuilt; equivariance tests

## B88 [theorem] L3 → L7
Shape space is a crystal: uniaxial when protected, biaxial when not.
EQ: equal masses: 2 points, one axis · m = (1, 2, 3): 4 points, two axes
SUB: M = diag(cos ϑ, 1)R φ ᵀQR φ diag(cos ϑ, 1) · axes at φ along Q’s eigenvectors, cos²ϑ = q min /q max
CAP: 
say: The two eigenvalues of the relational operator are two index sheets, so their touchings are optic axes. With equal masses they touch at the poles: one axis meeting the sphere twice, the uniaxial case. Unequal masses split the touching into four isolated conical points on two axes, the biaxial case, confined to the plane of the residual symmetry. At such a point the lower sheet has no single normal: a circle of ray directions, conical refraction in shape space.
closed: Closed when Positions depend on how distances are weighted by mass; the uniaxial–biaxial split does not.
why: In the orthonormal frame (e ϑ , e φ ), dΦ = L R φ diag(cos ϑ, 1), so M is that product. It is a multiple of the identity only when R φ ᵀQR φ is diagonal (φ along an eigenvector of Q) and cos²ϑ q max = q min : two φ’s and two hemispheres, four points on two axes. Equal masses give Q ∝ I and only the poles.
witness: Rebuilt for masses 1, 2, 3 on the mass-weighted sphere: q min /q max = 36/49 exactly, so the axes sit at cos²ϑ = 0.734694, sin²ϑ = 0.265306; all four points found by minimisation to 1e-9, and the pole now has a gap of 0.1204. Near an axis the lower sheet’s gradient points in 12 distinct directions over 12 approaches.
REF: Three-Body v3 · Three-Body v3 Propositions 14, 16 · operator rebuilt; minimisation

## B89 [theorem] L5 → L7
Reciprocity breaks at first order; conductance can only see it at second.
EQ: ‖S − Sᵀ‖ ∼ b · ΔG/G ∼ b²
SUB: S(b) = Sᵀ(−b) · two-terminal G is even in the field, so the linear term is forbidden
CAP: 
say: Time reversal makes the scattering matrix symmetric; a magnetic field breaks it, since S(b) = Sᵀ(−b). The antisymmetric part then grows linearly in the field. Conductance is a modulus squared protected by Onsager, so it responds only at second order. The two observables see one physical change at different orders, and at weak field the asymmetry carries orders of magnitude more signal.
closed: Closed when Two-terminal conductance only; multi-terminal resistances can be odd in the field.
why: S(b) − Sᵀ(b) = S(b) − S(−b) is odd in b, hence linear at small b. G(b) = G(−b) by Onsager, so G is even and its leading change is quadratic.
witness: Random 12-site region, two leads of two channels: slopes 1.0000 for ‖S − Sᵀ‖ and 2.0000 for ΔG/G over b = 10⁻⁴ … 10⁻². Onsager holds to 10⁻¹⁵ in G and 10⁻¹⁵ in S; unitarity to 10⁻¹⁵. At b = 10⁻⁴ the asymmetry exceeds ΔG/G by a factor 2.7e+05.
REF: Operator-First Atlas v5 · Atlas v5 L5/L7 · Mahaux–Weidenmüller scattering

## B90 [theorem] L1 → L7
The clock exponent says whether a system is open.
EQ: Hermitian → 1 · non-Hermitian → ½
SUB: arc length ∼ dist n/2 for a zero of order n of the soft eigenvalue; definiteness fixes the minimal n
CAP: 
say: Arc length in the quantum metric is distinguishability, so a direction of zero length is a stopped clock. The exponent with which the clock stops is n/2, where n is the order of the zero. A Hermitian metric is semidefinite and can only touch zero, so generically n = 2 and arc length vanishes linearly; a biorthogonal metric can cross, so n = 1 and it vanishes as a square root. The two generic values are the two horizon lapses, ½ Schwarzschild and 1 extremal [H].
closed: Closed when Tuned tangencies give larger exponents; the horizon reading is an analogy, graded H inside a T card.
why: A smooth function that stays ≥ 0 and vanishes on a curve has a zero of even order, generically 2. One allowed to change sign has a simple zero. Distance along the soft direction is the integral of √(soft eigenvalue), giving exponents n/2.
witness: Hermitian two-band lattice approaching its Ω = 0 curve: det g falls with slope 2.012 (arc 1.006); its minimum over the zone is never negative. Non-Hermitian family at the wall |k| = 0.7352: slope 0.9999 (arc 0.4999).
REF: Gravity Ledger Ed. 6 · Gravity Ledger Ed. 6 Proposition 17 · exponent fits over 2.5 decades

## B91 [theorem] L1 → L2
The licence lapses before the metric degenerates.
EQ: Q ⪰ 0 ⟺ g₁₁ ≥ 0 and 4 det g ≥ |Ω|²
SUB: {4 det g = |Ω|²} is its own codimension-one locus, strictly inside {det g > 0}
CAP: 
say: The bound of B1 is not a consequence that might fail later; it is exactly the condition for the geometric tensor to be positive. Where non-Hermiticity grows it gives way on its own curve, the licence wall, while the metric is still nondegenerate. Only further on does det g reach zero. Between the two, a metric exists that no longer licenses the curvature it carries.
closed: Closed when A two-band family has zero slack and no interval between the walls (B23). The scope is a two-parameter plane; inside a larger perturbation space the restriction to a plane is not the full object.
why: The 2×2 form g − (i/2)Ω is Hermitian, so it is positive semidefinite exactly when its (1,1) entry and its determinant are nonnegative, and its determinant is det g − |Ω|²/4. Since 4 det g − |Ω|² ≤ 4 det g, the licence fails at or before the metric does.
witness: Three-band family at one point, slack 91% at γ = 0: the licence lapses at γ = 0.684693, the metric at γ = 0.717298. Midway, det g = +3.09e-05 while 4 det g − |Ω|² = -1.13e-04. The positivity criterion was checked against the eigenvalues of g − (i/2)Ω at three values of γ.
REF: Operator-First Atlas v5 · Atlas v5 L1 (B91) · threshold roots, eigenvalue check

## B92 [theorem] L2 → L5
The determinant discards exactly one wrap.
EQ: det R = 1 identically · w = (1/2π)Σ arg λ j ∈ ℤ
SUB: det = exp Tr log, and exp forgets 2πi
CAP: 
say: For a transport with unit determinant, the summed principal arguments of its eigenvalues are always an integer multiple of 2π, and that integer can change while the determinant stays exactly one. The determinant is the exponential of the trace of a logarithm, and the exponential forgets whole turns. The wrap is the information the determinant throws away.
closed: Closed when The integer depends on the branch convention; its changes, not its value, carry the information.
why: det R = Πλ j = exp(iΣ arg λ j ) for |λ j | = 1. If this is 1, the sum is in 2πℤ. Along a path the individual principal arguments jump by 2π when an eigenvalue crosses the cut, and the integer steps then.
witness: A one-parameter path in SU(3): |det R − 1| ≤ 3e-15 at all 451 points while (1/2π)Σ arg λ j takes the integer values [-1, 0].
REF: Gravity Ledger Ed. 6 · Gravity Ledger Ed. 6 Proposition 20 · eigenvalue arguments along a path

## B93 [conjecture] L4 → L5
A branch condition is not a positivity condition.
EQ: η = #{right of the cut} − #{left of the cut}
SUB: Agmon ray in a spectral gap · value independent of the ray within that gap
CAP: 
say: The eta invariant counts the spectrum on one side of a cut against the other side. For a non-self-adjoint operator the cut is a choice of ray, and the value does not depend on which ray inside a gap of the spectrum is used. It changes only when the ray sweeps an eigenvalue. That is a statement about branches, not about positivity, and it sits in the phase B92 says the determinant throws away.
closed: Closed when For the full zeta-regularised eta of an unbounded operator the finite count is the leading piece; the regularisation is cited, not rebuilt here.
why: Each eigenvalue contributes ±1 according to which side of the directed cut it sits on. Moving the cut changes a contribution only when the cut passes through an eigenvalue’s direction, so the count is locally constant in the ray.
witness: A random 7×7: the argument principle on a large half-disc counts 4.000000 eigenvalues in the right half-plane, and η = 1 with the cut along the imaginary axis. Sweeping the cut direction, the count jumps only at the 7 eigenvalue directions (each within 0.01 rad).
REF: Operator-First Atlas v5 · Atlas v5 L4/L5 (B93); Atiyah–Patodi–Singer, Agmon (cited) · argument principle, ray sweep

## B94 [theorem] L5 → L3
A ledger that is Lipschitz in the forgiving metric cannot mark a wall.
EQ: |Δ (1/n) log det η | = C K · d H
SUB: one transposition costs 2/n in normalized Hamming
CAP: 
say: Feed a finite permutation representation into the transported package — the Alexander polynomial, the colored Jones tower and the twisted Reidemeister torsion — and every two-bridge knot tested returns a non-unit twisted polynomial. Then perturb: one transposition costs 2/n in normalized Hamming, the map stops being a homomorphism, and only a regularized determinant survives. Its normalized response is exactly proportional to the Hamming cost, with the constant flat in n. A Lipschitz intensive observable falls to zero with the defect, so the estimate that makes the functional well defined on approximate systems is the estimate that stops it obstructing them.
closed: Closed when A Lipschitz observable cannot be bounded below while the defect is not — it can never mark a wall.
why: Padding with trivial points block-diagonalizes the twisted Fox matrix, so one transposition changes a block of fixed size. The regularized determinant response is then a fixed amount per moved point, and dividing by n gives a response proportional to the Hamming fraction with a knot-dependent constant. Anything with that Lipschitz bound tends to zero with the defect.
witness: Ten two-bridge knots, n = 6 to 96: response ÷ Hamming cost constant in n for each knot; regularization plateau 1.863×10⁻² unchanged from η = 10⁻² to 10⁻⁵.
REF: Sofic trace · COLTOR-GATE-01 · ten two-bridge knots, n = 6 to 96 · η-plateau 1.863×10⁻² unchanged from η = 10⁻² to 10⁻⁵

## B95 [theorem] L4 → L5
The threshold profile reads the cycle type.
EQ: C(ε) = Σ j #{ k : sin²(πk/L j ) ≥ ε }
SUB: Gram spectrum on a cycle of length L: 2 sin²(πk/L) · a long cycle holds 1 − (2/π) arcsin √ε
CAP: 
say: Each moved point of a permutation defect carries one unit displacement, and that is a direction; two directions stay apart at threshold ε when sin²θ ≥ ε. The Gram matrix of the family splits over the cycles, so the number of resolvable directions is fixed by the cycle type and by nothing else — half the demand at every threshold when the cycles are transpositions, running with ε as soon as they are longer.
closed: Closed when The profile is blind to placement; the per-cell demand reads placement and is blind to cycle type.
why: Unit displacements on one cycle of length L have Gram matrix I − ½(S + Sᵀ), with S the cycle shift — half the cycle-graph Laplacian — with eigenvalues 2 sin²(πk/L). For a transposition the two neighbour terms coincide and add, giving [[1, −1], [−1, 1]], with eigenvalues 0 and 2: one direction at every threshold. A long cycle keeps the fraction of k with sin²(πk/L) ≥ ε, which tends to 1 − (2/π) arcsin √ε.
witness: n = 96, 24 moved points: twelve transpositions hold 12 directions at every ε from 0.02 to 0.90; arrangements with longer cycles swing by 12 to 18.
REF: k/3 permutation paper · §5, Theorem 7 and Corollary 9 · n = 96, 24 moved points: twelve transpositions hold 12 at every ε from 0.02 to 0.90; longer cycles swing 12–18 · no two cycle types share a Gram spectrum up to 40 moved points

## B96 [reading] L5 → L7
The gap between the rails is the supply.
EQ: out on the phase · back on the count · Δ around the loop
SUB: Δ → 0 at every size, or an offset no enlargement removes
CAP: 
say: Light is the high-side reference: massless, one speed, no rest frame, so it cannot drift and everything is measured against it. Matter is the low-side return: it has a rest frame, it can be held, and it forms and evaporates. Nothing is measured against one rail alone — the potential exists because the two run at different rates, which is why the ledger lives on the high side and the census on the low. A finite approximation is a completed circuit: out along the phase, through a body that will not survive, back along the count, closing on the reference it started from.
closed: Closed when This is a reading: it orders the picture, it does not supply the mechanism.
why: A reading built on B94 and B95: it gives the circuit picture of an approximation sequence, not a new mechanism.
witness: —
REF: Sofic trace · the two-rail reading · a reading; no numerical claim

## B97 [theorem] L7 → L6
A threshold ratio is a Smith coordinate.
EQ: Γ = (I′ − I)/(I′ + I) = tanh(τ/2)
SUB: τ = ln(I′/I) · I′/I = (1 + Γ)/(1 − Γ)
CAP: 
say: Move a pair of positive ionization thresholds into the same Cayley coordinate used for impedance mismatch. The coordinate is reversible: it retains the ratio, while a separate anchor retains the energy scale. Its value is a reusable interface between an atomic ladder and a familiar geometric chart.
closed: Closed when A point on the chart is not a measured electromagnetic reflection coefficient.
why: Put r = I′/I = e τ . Then Γ = (r − 1)/(r + 1) = (e τ − 1)/(e τ + 1) = tanh(τ/2), and solving back gives r = (1 + Γ)/(1 − Γ). The map is one-to-one, so nothing in the ratio is lost; the absolute scale was never in it.
witness: r = 2 → Γ = ⅓; r = ½ → Γ = −⅓; r = 4 → Γ = 0.6.
REF: VOTKP v2.9 · §8.1, Theorem 8.1 · elementary algebra

## B98 [theorem] L7 → L7
The atom and the film share an addition law.
EQ: u ⊕ v = (u + v)/(1 + uv)
SUB: Γ k→l = Γ k ⊕ ··· ⊕ Γ l−1 · r = Γ ⊕ x
CAP: 
say: Compose successive positive threshold ratios by adding their logarithms. The film’s front reflection and back-surface echo have the same rational composition law. The real atomic walk carries a hyperbolic distance; the complex optical formula shares its algebraic form. Keeping that distinction makes the bridge usable.
closed: Closed when A complex film map needs a conjugate in the denominator before it is a disk isometry.
why: Log-ratios add along a ladder, and tanh turns addition into tanh(a + b) = (tanh a + tanh b)/(1 + tanh a tanh b) — exactly u ⊕ v. The two-interface film sums its front reflection a and returning echo x into r = (a + x)/(1 + ax), the same rational law.
witness: 0.25 ⊕ 0.50 = 0.75/1.125 = 2/3; artanh(2/3) = 0.8047 = 0.2554 + 0.5493.
REF: VOTKP v2.9 · §15.2, Theorem 15.1, Corollaries 15.2–15.3 · optical composition law is prior art · exact composition 0.25 ⊕ 0.50 = 2/3

## B99 [theorem] L7 → L3
A shell wall separates into two contributions.
EQ: τ = 2 Δln Z eff − 2 Δln n
SUB: Γ = Γ screen ⊕ Γ shell · Γ shell (n→n−1) = (2n−1)/(n² + (n−1)²)
CAP: 
say: Declare a shell assignment and write I = Ry Z eff ²/n². A threshold jump then splits exactly into an index change and an effective-charge change. Compose those parts in the same Cayley law. The split makes shell geometry and screening independently visible without pretending that a threshold alone fixes an orbital.
closed: Closed when With inferred Z eff this is a parametrization, not an independent prediction.
why: With I = Ry Z eff ²/n², ln I = ln Ry + 2 ln Z eff − 2 ln n, so a jump τ = Δ ln I splits exactly into a screening part and a shell part. Each part is a Cayley coordinate, and the two compose by ⊕ . At fixed Z the shell part for n → n−1 is (1/(n−1)² − 1/n²)/(1/(n−1)² + 1/n²) = (2n−1)/(n² + (n−1)²).
witness: n = 2…6: 3/5, 5/13, 7/25, 9/41, 11/61.
REF: VOTKP v2.9 · §8.4 and §15.2 · algebraic decomposition; shell terms 3/5 … 11/61 exact

## B100 [theorem] L7 → L3
The echo crosses a circle, not a radius cutoff.
EQ: |r|² > |a|² ⇔ |x − x c | > |x c |
SUB: r = (a + x)/(1 + ax) · x c = −C̄/A, A = 1 − |a|⁴, C = ā(1 − a²)
CAP: 
say: Set a to the front-surface reflection and x to the returning back-surface echo. The sign of the change from bulk reflection is decided by a circle through the origin. Its shape comes from the front surface; the substrate and thickness move the echo. Two echoes of equal size can fall on opposite sides.
closed: Closed when A finite detection threshold moves the boundary; the identity is not a measured reflectance law.
why: For real a, |a + x|² − a²|1 + ax|² = (1 − a⁴)|x|² + 2a(1 − a²) Re x = A|x|² + 2C Re x. This is positive exactly when |x + C/A|² > (C/A)², i.e. outside the circle of centre x c = −C/A through the origin.
witness: a = ½: A = 15/16, C = 3/8, x c = −2/5. Echo x = +⅕ gives R = 49/121 (above bulk ¼); x = −⅕ gives R = 1/9 (below).
REF: VOTKP v2.9 · §6.4, Theorem 6.2, Appendix A.11 · a = ½: R = 49/121 and 1/9 around bulk ¼

## B101 [theorem] L7 → L0
The thin end is a shunt with a reference plane.
EQ: y = −ikd(N² − n₀²) + O(d²)
SUB: Y = n s + y · r = (n₀ − Y)/(n₀ + Y)
CAP: 
say: Replace a sufficiently thin homogeneous film by its first-order shunt at the substrate face. Subtract the displacement current of the ambient that the film replaces. The reference plane matters: moving to the film’s top face changes both the phase convention and the subtraction term.
closed: Closed when DC conductance or threshold energies do not supply the optical response this needs.
why: Expand the film’s characteristic matrix to first order in kd: the admittance seen at the film’s top face is Y = n s − ikd(N² − n s ²). Moving the reference plane down through the ambient by d multiplies r by e −2ikn₀d , which trades the subtraction for n₀²: y = −ikd(N² − n₀²). Both forms differ from the exact film by O(d²).
witness: N = 2 + 0.3i, n₀ = 1, n s = 1.5: error 3.9×10⁻⁵ at d = 10⁻³λ and 3.9×10⁻⁷ at d = 10⁻⁴λ — second order in d.
REF: VOTKP v2.9 · §6.4, Theorem 6.3, Appendix A.15 · thin_end.py (symbolic and numerical)

## B102 [theorem] L6 → L5
Ratios need an anchor to recover binding.
EQ: I k+1 = I k (1 + Γ k )/(1 − Γ k )
SUB: B q = Σ j=q+1…Z I j · E q = −B q
CAP: 
say: Reverse the peel by retaining one absolute threshold and the ordered ratios. Sum the remaining thresholds to obtain the binding energy of the ion relative to the bare nucleus and free electrons. With a separately specified nuclear mass, this ledger supplies the electronic binding correction to atomic mass.
closed: Closed when Threshold reconstruction does not rebuild a wavefunction or optical matrix elements.
why: Invert the Cayley coordinate rung by rung: I k+1 = I k (1 + Γ k )/(1 − Γ k ). Every rung is fixed relative to the anchor, so one absolute threshold fixes all of them, and the sum of the remaining thresholds is the energy to strip the ion bare.
witness: Ladder 1, 2, 4, 8 at Γ = ⅓ on every rung: total 15 with anchor 1, total 7.5 with anchor ½.
REF: VOTKP v2.9 · §§20.1.3–20.1.4 and the reverse-peel records · ladder 1, 2, 4, 8 at Γ = ⅓

## B103 [theorem] L4 → L2
Three cumulants recover three transmissions.
EQ: p₁ = c₁ · p₂ = c₁ − c₂
SUB: p₃ = (c₃ + 2c₁ − 3c₂)/2
CAP: 
say: In the independent Bernoulli-channel counting model, the first three normalized cumulants determine the first three power sums. Newton identities turn those sums into a cubic whose roots are the transmission probabilities. Conductance and shot noise leave an ambiguity that the third cumulant removes.
closed: Closed when Near-repeated roots make the inversion ill-conditioned; more channels need more cumulants.
why: For independent channels the normalized cumulants are c₁ = ΣT, c₂ = ΣT(1 − T), c₃ = ΣT(1 − T)(1 − 2T). Solving gives p₁ = ΣT, p₂ = ΣT², p₃ = ΣT³ as on the band. Newton’s identities then give e₁ = p₁, e₂ = (p₁² − p₂)/2, e₃ = (p₁³ − 3p₁p₂ + 2p₃)/6, and the T are the roots of t³ − e₁t² + e₂t − e₃.
witness: T = (0.2, 0.5, 0.8): c = (1.5, 0.57, 0) → p = (1.5, 0.93, 0.645) → t³ − 1.5t² + 0.66t − 0.08, roots 0.2, 0.5, 0.8.
REF: VOTKP v2.9 · §5.8 · Newton identities are standard · T = (0.2, 0.5, 0.8): c = (1.5, 0.57, 0), p₃ = 0.645

## B104 [theorem] L5 → L0
Silence is certified by finitely many moments.
EQ: B(zI − D)⁻¹C ≡ 0
SUB: ⇔ BD j C = 0 for j = 0, …, q−1
CAP: 
say: To certify that a q-dimensional hidden block never transfers a signal between the declared input and output, test its first q matrix moments. Cayley–Hamilton propagates those zeros to every later moment. Checking fewer can miss a delayed response: the finite bound is sharp.
closed: Closed when Silence is relative to these input and output maps; it does not say the hidden state is absent.
why: Expand (zI − D)⁻¹ = Σ j≥0 D j /z j+1 : the transfer vanishes identically exactly when every moment BD j C vanishes. By Cayley–Hamilton, D q is a combination of I, D, …, D q−1 , so the first q moments decide all the rest.
witness: A five-site shift with input at site 0 and output at site 4: BD j C = 0, 0, 0, 0, 1. Checking four moments would have called it silent.
REF: VOTKP v2.9 · §5.5 · resolvent expansion and Cayley–Hamilton · q = 5 nilpotent shift first speaks at j = 4

## B105 [theorem] L1 → L5
Discarded products return as an associator.
EQ: (x ⋆ y) ⋆ z − x ⋆ (y ⋆ z)
SUB: = P[x Q(yz) − Q(xy) z] · x ⋆ y = P(xy), Q = I − P
CAP: 
say: Define x ⋆ y = P(xy) in an associative algebra with a linear projection P. The two orders differ exactly by discarded pieces that re-enter the retained record. The formula names the information that must be carried if repeated reduction is to remain associative.
closed: Closed when A reduced calculus is associative only where the displayed defect vanishes on the intended domain.
why: Write P(xy) = xy − Q(xy). Then (x ⋆ y) ⋆ z = P(xyz) − P(Q(xy) z) and x ⋆ (y ⋆ z) = P(xyz) − P(x Q(yz)). Subtracting, the full products cancel and only the discarded parts remain: P[x Q(yz) − Q(xy) z].
witness: Random matrices with a rank-deficient projection: the defect matches P[x Q(yz) − Q(xy) z] to 10⁻¹⁵.
REF: VOTKP v2.9 · §15.2, reduced-product calculation · exact expansion; random-matrix checks to 10⁻¹⁵

## B106 [measured] L4 → L4
One more color resolves this blind census.
EQ: J₂(K) = J₂(K′) · J₃(K) = J₃(K′)
SUB: J₄(K; s = 3) ≠ J₄(K′; s = 3) mod (2³¹ − 1)
CAP: 
say: For 21 computable volume-different pairs in the 11–12 crossing census, colors 2 and 3 have identical Laurent coefficient lists, with the declared mirror convention. Color 4 gives a differing modular evaluation in every pair. A finer representation separates distinctions that the coarser record erased.
closed: Closed when An equal residue would not certify equality; this is a finite census, not completeness of the colored Jones hierarchy.
why: Equal integer polynomials have equal residues at every evaluation point modulo every prime. So a single differing residue certifies that the polynomials differ; an equal residue certifies nothing.
witness: 21 volume-different pairs at 11–12 crossings: colors 2 and 3 identical coefficient for coefficient; color 4 at s = 3 differs modulo 2³¹ − 1 in every pair.
REF: VOTKP v2.9 · §13.4 · certify_ladder.py · exact_validate.py · certify_ladder_selftest.py

## B107 [derived] L5 → L7
A knot does not fix its field loading.
EQ: W = z α w β / (z p + w q )
SUB: Q Hopf = αq + βp
CAP: 
say: Keep the denominator knot fixed and vary the numerator in the admissible rational-map construction on S³. The knot and field charge are separate records: T(3,4) supports the five loading values shown. Conversely, different denominator knots can share a charge. Energy minimization is a further operation that can change topology.
closed: Closed when Independence of the initial map does not survive relaxation; minimization can change topology.
why: On T(p,q) = {z p + w q = 0} ⊂ S³, z winds q times and w winds p times along the knot. The numerator z α w β therefore links the denominator knot αq + βp times, and that linking count is the Hopf charge of the map.
witness: T(3,4): (α, β) = (1,1), (1,2), (2,1), (1,3), (3,1) give charges 7, 10, 11, 13, 15.
REF: VOTKP v2.9 · §12 · standard rational-map construction · eight exact elimination cases

## B108 [measured] L5 → L7
The same local record can lead to opposite futures.
EQ: |ψ±⟩ = (|10⟩ ± i|01⟩)/√2
SUB: ρ₁ = ρ₂ = I/2 · later imbalance = ±sin(2gt)
CAP: 
say: The two states have identical local density matrices and opposite correlation phases. Under the same exchange Hamiltonian, their later population imbalance has opposite sign. A local summary adequate for the present is insufficient for the future; the missing correlation record is a reusable witness of that failure.
closed: Closed when Dephasing changes the global state; it is not a cost-free intervention.
why: On the pair {|10⟩, |01⟩} the Hamiltonian is gσ x , and d⟨σ z ⟩/dt = 2g⟨σ y ⟩. The states |ψ±⟩ start with ⟨σ z ⟩ = 0 and ⟨σ y ⟩ = ±1, so the imbalance is ⟨σ z ⟩(t) = ±sin(2gt). Tracing out either site leaves I/2 for both states.
witness: g = 0.7, t = 0.4: imbalance ±sin(0.56) = ±0.531186.
REF: VOTKP v2.9 · §§20.5.2–20.5.3, collective-phase witnesses · g = 0.7, t = 0.4: sin(0.56) = 0.531186

## B109 [theorem] L1 → L0
The moving subspace has a Fisher speed.
EQ: ρ = P/k · L = 2Ṗ · F Q = 4g/k
SUB: g = ½ Tr(Ṗ²) · Bures speed² = g/k
CAP: 
say: Normalize the rank-k projector into a density operator. The tangent identity supplies its symmetric logarithmic derivative, and the Fisher information becomes the Grassmannian speed with the correct rank factor. Moving the subspace can therefore be read as distinguishability without identifying distinguishability with dissipated work.
closed: Closed when The state stays uniform on its support, so its entropy stays ln k; a bath is needed to assign a cost.
why: For ρ = P/k, the SLD equation ρ̇ = ½(Lρ + ρL) is solved by L = 2Ṗ, because ṖP + PṖ = Ṗ on the tangent space. Then F Q = Tr(ρL²) = (4/k) Tr(PṖ²) = (4/k)·½ Tr(Ṗ²) = 4g/k.
witness: At subspace speed g = 1: F Q = 4, 2, 1.33, 1, 0.8, 0.67 for rank 1 to 6.
REF: IQGT v7.3.1 · §5.1, Lemma 5.1 · Lean: sld_two_tangent, two_trace_PVV

## B110 [theorem] L1 → L2
A silent direction can change the next response.
EQ: ∂ b P = 0 does not imply ∂ b g aa = 0
SUB: g aa = ½ Tr[(∂ a P)²]
CAP: 
say: A block-diagonal change leaves the present spectral subspace unmoved at first order. It can still shift the cross-gap energies or rotate states inside each sector, changing how another perturbation moves the subspace. Silence is a statement at one order and for one readout; retaining the operator records the conditions for the next response.
closed: Closed when Freezing the eigenbasis can erase the three-state terms that carry the effect.
why: Write H = (1 + b)σ z + aσ x . At a = 0 the ground projector is the same for every b, so ∂ b P = 0. But the two-level metric is g aa = ¼|∂ a n|², with n the unit Bloch vector, and ∂ a n = 1/(1 + b) at a = 0, so g aa = 1/[4(1 + b)²] still moves with b.
witness: b from 0 to 0.7: g aa falls from 0.25 to 0.0865 while ∂ b P stays exactly zero.
REF: IQGT v7.3.1 · §§4.2–4.3 and 7.1 · s4_checks_v2.py 11/11 · silent witness ∂ b g₀₀ ≈ 0.1130

## B111 [theorem] L2 → L7
The bath reads a response at its own rate.
EQ: ζ rot = τ[α(0) − α(i/τ)]
SUB: α(x) = Σ n 2Δ n ³ g n / (Δ n ² − x²)
CAP: 
say: For the zero-temperature ground-state model with coherent precession and relaxation time τ, evaluate the same spectral response at zero and at the imaginary frequency set by the bath. Their difference supplies the pairwise friction weights. This converts a response record into a cost within a declared relaxation model.
closed: Closed when Other baths need their own weights; no finite-rate exact work equality is asserted.
why: α(0) − α(i/τ) = Σ 2Δg[1 − Δ²/(Δ² + τ⁻²)], so ζ rot = Σ n 2Δ n g n τ/(1 + Δ n ²τ²): each pair is weighted by how fast the bath looks at it. Pure relaxation is the other limit, ζ = τα(0).
witness: τ = 1: relaxation weight 2Δ grows without limit; precession weight 2Δ/(1 + Δ²) peaks at Δ = 1 with value 1.
REF: IQGT v7.3.1 · §§5.3 and 7.2 · s7_checks_v2.py 9/9 · identity error 1.16×10⁻¹³ · Lean: friction_response_pair

## B112 [theorem] L1 → L3
The kernel decides whether the SLD exists.
EQ: (p i + p j ) L ij = 2V ij
SUB: p i = p j = 0 ⇒ V ij must vanish
CAP: 
say: In the eigenbasis of a density operator, the symmetric logarithmic derivative is an entrywise Sylvester solve. Support-to-kernel motion is allowed. A kernel-to-kernel component cannot be produced by the equation. The same off-diagonal constraint that moves a projector becomes the solvability condition for mixed-state information geometry.
closed: Closed when A γ-regularized solve is not an exact solution at finite γ.
why: In the eigenbasis of ρ the SLD equation reads V ij = ½(p i + p j ) L ij , one entry at a time. Wherever p i + p j > 0 it is solved by division. Where both weights vanish the left side must already be zero, or no L exists.
witness: Support (0.7, 0.3, 0): denominators 1.4, 1, 0.7, 1, 0.6, 0.3, 0.7, 0.3 and one 0 — the kernel–kernel entry.
REF: IQGT v7.3.1 · §9, Remark 9.2 · s9_checks_v2.py 11/11 incl. incompatible-block control · Lean: sld_kernel_block

## B113 [theorem] L2 → L1
The outer gap holds what the inner gap cannot.
EQ: A′ Q X − XA P = Q′EP
SUB: X = Q′P · ‖X‖ F ≤ ‖Q′EP‖ F / δ
CAP: 
say: Treat an unresolved cluster as one subspace. The finite Sylvester identity compares the old cluster with the new complement. Its cross-gap denominators control the cluster’s motion even while eigenvectors inside it trade identity. This is the classical subspace-stability bridge expressed as a rule for choosing the retained object.
closed: Closed when The constant-one operator-norm version needs spectral-order or interval hypotheses.
why: Project the perturbed eigen-equation onto the new complement and the old cluster: X = Q′P satisfies A′ Q X − XA P = Q′EP. If the two spectra are separated by δ, this Sylvester equation is invertible with norm at most 1/δ, so ‖X‖ F ≤ ‖Q′EP‖ F /δ — whatever the members of the cluster do among themselves.
witness: Two near-tied levels inside a cluster separated by δ: the members rotate freely into each other while the cluster moves by at most ‖Q′EP‖ F /δ.
REF: IQGT v7.3.1 · §10.2, Proposition 10.1 · Davis–Kahan is prior art · s12_checks.py inner/outer-gap control · Lean: gap_identity

## B114 [theorem] L1 → L1
The first surviving derivative is still tangent.
EQ: P (1) = ⋯ = P (m−1) = 0
SUB: P (m) = PP (m) + P (m) P
CAP: 
say: Differentiate idempotence until the first nonzero projector derivative appears. Every lower product vanishes, so that derivative obeys the original tangent law. The chordal distance begins at order |ε| m , and its square at order |ε| 2m . The metric’s first-order kernel can therefore contain motion visible only at a higher resolution.
closed: Closed when Odd m separates the two sides; t = ε m is not a local diffeomorphism at zero.
why: Differentiate P² = P m times. All the lower derivatives vanish, so only P (m) P + PP (m) survives, which is the tangent law again. Taylor then gives P(ε) − P(0) = ε m P (m) /m! + O(ε m+1 ). Even m makes the two sides agree to leading order (a fold); odd m makes them separate (the family passes through).
witness: d = ε m /m! for m = 1, 2, 3: log–log slopes 1, 2, 3. At m = 4 the two sides meet (a fold); at m = 5 the family passes through.
REF: IQGT v7.3.1 · §8.5, Proposition 8.6 · silent_order_check.py m = 2–5 · Lean: m = 2 identity

## B115 [theorem] L7 → L3
Three distances lose the triangle’s orientation.
EQ: P = ψψ†/‖ψ‖² · ψ = (ρ₁, ρ₂)
SUB: distance record: (w₁, w₂, w₃) ↦ (w₁, w₂)
CAP: 
say: The Jacobi-vector projector keeps triangle shape after removing size and planar rotation. Normalized squared mutual distances retain two components of its shape-sphere vector and lose the sign of the oriented area. A triangle and its mirror then share a record. Their sheets meet at the collinear circle, where the distance pullback has a transverse kernel.
closed: Closed when The distance-record metric is not the round mass metric that drives the motion.
why: For equal masses the three normalized squared distances are (1 + w·u ij )/3, with u ij three unit vectors at 120° in the (w₁, w₂) plane. The oriented area lives in w₃ alone, so the distances keep w₁, w₂ and lose its sign. The map (w₁, w₂, w₃) ↦ (w₁, w₂) drops rank on the circle w₃ = 0.
witness: A labelled scalene triangle and its mirror image: identical side lengths, opposite area, w₃ = ±.
REF: IQGT v7.3.1 · §8.5, Example 8.8 · rigidity_checks.py · Lean: mirror_same_distance

## B116 [theorem] L4 → L1
A permutation count is a projector distance.
EQ: P U = ½ [ I U† ; U I ]
SUB: d H (U, V) = ‖P U − P V ‖ F ² / n · L² = Σθ j ²
CAP: 
say: Embed a permutation in the graph of its unitary matrix. The fraction of moved points becomes a chordal distance between orthogonal projectors. The principal angles then supply a second reading: the intrinsic geodesic length sees how those moved points are arranged into cycles, information that the count alone discards.
closed: Closed when The two vanish together, so the bridge gives no obstruction to soficity.
why: The graph subspaces of U and V meet at angles θ with cos θ = |cos(φ/2)|, one for each eigenvalue e iφ of U†V, so sin²θ = (1 − cos φ)/2. Over a cycle of length k ≥ 2 the cosines sum to zero, so the cycle contributes k/2. Hence ‖P U − P V ‖ F ² = 2Σ sin²θ = number of moved points, and dividing by n gives the Hamming fraction. L² = Σθ² also keeps how the moved points are grouped into cycles.
witness: 20 points: five swaps give L = 3.512407, one 10-cycle gives L = 2.896405; both have Hamming fraction ½.
REF: IQGT v7.3.1 · §12.4, equations (12.2)–(12.3) · sofic_bridge.py 6/6 · Lean: angle sandwich

## B117 [theorem] L1 → L4
Swaps are the extremal shuffle.
EQ: d H /2 ≤ L²/n ≤ (π²/8) d H
SUB: upper equality ⇔ (U†V)² = I
CAP: 
say: Compare squared angle with squared sine on every principal angle of the graph projectors. The upper bound is reached exactly when every angle is zero or a right angle. For a permutation, that means only fixed points and swaps. Any cycle of length at least three makes the upper inequality strict.
closed: Closed when Lower equality only when U = V; a rigidity statement about finite distance, not non-soficity.
why: On [0, π/2], sin²θ ≤ θ² ≤ (π²/4) sin²θ. The left equality holds only at θ = 0; the right only at θ = 0 or π/2. Summed over all angles this is the sandwich, and θ = π/2 means the eigenvalue −1 — every cycle of length 1 or 2, i.e. (U†V)² = I.
witness: One cycle of length k = 2…8: ratio 1, 0.593, 0.750, 0.640, 0.704, 0.653, 0.688; at k = 5000 it is 0.6666667.
REF: IQGT v7.3.1 · §12.4, Proposition 12.3 · rigidity_checks.py extremal controls · Lean: sandwich_upper_eq_iff, half_phase_right_iff, involution_eigenvalue

## B118 [derived] L1 → L1
Every spin gives a larger saturated band.
EQ: g = (j/2) h · |Ω θφ | = j sin θ
SUB: 4 det g = Ω² · Chern number = 2j
CAP: 
say: The lowest band of d·S in the spin-j representation is a coherent state: the degree-2j Veronese sphere in complex projective space. Its conformal metric and curvature meet both geometric bounds at every point. Larger Hilbert spaces can therefore saturate through structured maps; equality does not count the number of levels.
closed: Closed when Generic multilevel perturbations need not saturate; match orientation before signing the Chern integer.
why: The lowest band of d·S is the spin coherent state. Its metric is (j/2)(dθ² + sin²θ dφ²) and its curvature 2-form is j sin θ dθ∧dφ. So 2√det g = j sin θ = |Ω|: equality at every point. The total flux is (1/2π)∫ j sin θ dθ dφ = 2j.
witness: j = ½, 1, 3/2, 2, 3, 4: Chern magnitude 1, 2, 3, 4, 6, 8, saturated at every point.
REF: IQGT v7.3.1 · Appendix C, Proposition 6.4 · spinj_check.py six spins and five symmetry-breaking controls

## B119 [theorem] L1 → L7
The metric dipole also bends the path.
EQ: Γ ij,k = ½(G ik,j + G jk,i − G ij,k )
SUB: G ij,k = ∂ k g ij · transverse coefficient −½∂ y g xx
CAP: 
say: Read the derivative of the projector metric in two ways. It is the quantum metric dipole in response theory and the first-kind Christoffel data of the geodesic equation. For a metric with a tangential Killing direction, the transverse coefficient is −½∂ y g xx . The bridge joins a response gradient to geometric bending without equating geodesics with measured transport.
closed: Closed when At a fold the inverse metric fails and continuation needs extra structure; not every Hall tensor is a geodesic force.
why: The first-kind Christoffel symbols are Γ ij,k = ½(∂ j g ik + ∂ i g jk − ∂ k g ij ), built from the same metric derivatives that response theory calls the metric dipole. If x is a Killing direction and g xy = 0, only one term survives: Γ xx,y = −½ ∂ y g xx .
witness: g xx = (9/4) sin² y: Γ xx,y = −(9/4) sin y cos y, deepest at y = π/4 with −9/8.
REF: IQGT v7.3.1 · §7.1 and §8.4, Remark 8.4 · rigidity_checks.py: projector-derived coefficient agrees to 3×10⁻⁸

## B120 [measured] L0 → L1
The data decide which grain can be named.
EQ: individual mode ⇐ resolved inner gap
SUB: cluster record ⇐ resolved outer gap
CAP: 
say: Compare independent halves before naming an eigenvector. In the condensate analysis, near-tied eigen-images rotate between halves while the subspace that closes the pair remains stable. In the heat-engine population windows, the large vector jumps fail the recurrence control. Both outcomes guide the retained record: report the grain that the data actually resolve.
closed: Closed when PCA stability does not measure Berry curvature or establish a physical transition.
why: An eigenvector is only defined up to the vectors it can mix with. When its eigenvalue nearly ties a neighbour, any small change of data rotates it within the pair, while the pair’s span stays put. Comparing two independent halves of the data measures exactly that: the vector angle reads the inner gap, the subspace angle the outer gap.
witness: Condensate image sets, closing rank 3, 8, 11: single-vector turn 40.7°, 29.9°, 78.9° against subspace turn 5.2°, 11.4°, 12.8°.
REF: IQGT v7.3.1 · §§10.3–10.4 and 12.3 · s12_checks.py on packaged BEC summaries and synthetic controls

## B121 [theorem] L3 → L2
At the coplanar wall the transport splits into a shape pair and three shears.
EQ: A| w₃=0 = A shape ⊕ diag(t₁ + t₂, t₁ + t₃, t₂ + t₃)
SUB: A shape = [[A₁₁, A₁₂], [0, 2t₃]] · Jordan iff t₁ + t₂ − 2t₃ = (t₁ − t₂)(w₁ − w₂)
CAP: 
say: At the coplanar wall of four-body shape space the shape–shear coupling of the transport vanishes identically. The three shear directions are eigenvectors with eigenvalues tᵢ + tⱼ, and everything that happens at the wall happens in the two shape directions. That pair is diagonalisable everywhere on the wall except along one curve, the joint condition, where the Gram frame shows a Jordan block.
closed: Closed when At the collinear stratum w₂ = w₃ = 0, where a second eigenvalue of G vanishes.
why: A(E (ij) ) = (tᵢ + tⱼ)E (ij) , because Tr(TE (ij) ) = 0 and TE (ij) + E (ij) T = (tᵢ + tⱼ)E (ij) ; and a diagonal H maps to a diagonal matrix, so no shape direction feeds a shear. On the shape pair, A₂₁ = √3(t₁ − t₂)w₃ vanishes at the wall, leaving an upper-triangular block. It is defective exactly when its diagonal entries agree with A₁₂ ≠ 0, which is the joint condition.
witness: At t = (2, 1, 1.3) the shears are 3.0, 3.3, 2.3 and the shape–shear block is 0 to 10⁻¹⁴ on 100 random wall points. Along the wall, the shape pair’s discriminant vanishes only at δ = w₁ − w₂ = 0.4, where A₁₁ = 2t₃ = 2.6 and A₁₂ = 0.485.
REF: BH v8.4 · 4-Body · Directional · BH v8.4 Theorems 3 and 6 · 4-Body Theorem 3 · Directional Theorem 2 · BH-CORE-02; block structure recomputed on 200 random points

## B122 [theorem] L2 → L7
A Jordan block grows before it decays exactly when κ = |μ|/b > 2.
EQ: ‖e −Jt ‖ = e −bt (√(4 + μ²t²) + |μ|t)/2
SUB: J = [[b, μ], [0, b]] · M max = exp[arsinh(√(κ² − 4)/2) − √(κ² − 4)/κ] at t * = √(κ² − 4)/|μ|
CAP: 
say: A 2×2 Jordan block with decay rate b and coupling μ has a single eigenvalue and still amplifies for a while. Its semigroup norm has a closed form, and the transient rises above one exactly when the coupling beats twice the decay. An input confined to the interface direction, rather than the optimal state, needs more: κ above 2.48527.
closed: Closed when In a metric where the operator is normal there is no transient at all; the bound belongs to the norm.
why: N² = 0 for N = [[0, 1], [0, 0]], so e −Jt = e −bt (I − μtN). The top singular value of [[1, s], [0, 1]] is (√(4 + s²) + |s|)/2 = e arsinh(|s|/2) , so log‖e −Jt ‖ = arsinh(|μ|t/2) − bt. The first term is concave with slope |μ|/2 at t = 0, so the norm exceeds 1 for some t > 0 exactly when |μ|/2 > b. Setting the derivative to zero gives t * .
witness: κ = 3: t * = √5/3 = 0.745356 (b = 1) and M max = 1.242428, both matched by a direct scan. The interface-only input overshoots only for κ > κ r = 2.485267513, from x = bt solving 1 − x = e −2x (x = 0.796812). The closed form matches ‖expm(−Jt)‖ to 10⁻¹⁰.
REF: Filament rev. 4 · Theorem 4.1, eqs. (4.1)–(4.3) · norm checked against the matrix exponential

## B123 [theorem] L1 → L1
Leave the orthogonal projectors and the overlap can exceed the rank.
EQ: Re Tr(P(0)P(t)) = k − ½ Re Tr(D²) t² + o(t²)
SUB: q(D) = ½ Re Tr(D²) has signature (2k(n − k), 2k(n − k)) on idempotent tangents
CAP: 
say: For orthogonal projectors the overlap Tr(P R) never exceeds the rank. On all rank-k idempotents of Mₙ(ℂ) the natural form q(D) = ½ Re Tr(D²) is neutral: half its directions are negative. Move along a negative direction and the overlap rises above k at second order; the cap is a property of self-adjointness, not of idempotence.
closed: Closed when On orthogonal projectors (P = P†) q is positive and the cap holds; a restricted family carries its own inertia.
why: Put P = diag(I k , 0). The tangent equation forces D = [[0, X], [Y, 0]] with X and Y independent, and q(D) = Re Tr(XY). With U = (X + Y†)/2 and V = (X − Y†)/2 the form becomes ‖U‖² − ‖V‖², each with 2k(n − k) real coordinates. Differentiating P² = P twice gives Tr(PD) = 0 and Tr(PP″) = −Tr(D²), which is the overlap expansion.
witness: The tangent signature is (2, 2, 0) at n = 2, k = 1; (8, 8, 0) at n = 4, k = 2; (12, 12, 0) at n = 5, k = 2. For P(t) = e tA P₀e −tA with A = [[0, −1], [−1, 0]] (q = −1), the overlap is 1.010033 at t = 0.1 and 1.168717 at t = 0.4; for 50 unitary rotations of a rank-2 orthogonal projector it never exceeds 2.
REF: Gravity Ledger ed. 6 · Theorems 1, 6 and 8, Corollaries 7 and 9 · signature counted by eigenvalues of the form on a real basis

## B124 [theorem] L1 → L3
A metric wall can sit where no eigenvalues meet.
EQ: g(0, y) = diag(1, −2y)/(1 − y³)²
SUB: P = (1, z)ᵀ(1, w)/(1 + zw), z = x + iy, w = x + iy² · H = (2 + y/10)P + (5 + y/5)(I − P)
CAP: 
say: An analytic family of rank-one idempotents can have a tangent form that is positive definite on one side of a line, null on it and indefinite beyond, while the generator’s two eigenvalues stay three units apart. The contour count and the trace-log stay regular through it. A wall in the metric is therefore not evidence of an exceptional point; the two loci have to be found separately.
closed: Closed when This is an oblique family; for orthogonal projectors the form cannot change sign.
why: The numerator of P is the column (1, z)ᵀ times the row (1, w), whose contraction is 1 + zw, so P² = P and Tr P = 1. Differentiating gives g = Re{dz dw/(1 + zw)²}; on x = 0 this is the displayed diagonal form, with det g = −2y/(1 − y³)⁴. The eigenvalues of H are 2 + y/10 and 5 + y/5 by construction.
witness: Exact overlaps: Re Tr(P(0, y)P(0, y + h)) − 1 = h²(2y + h)/[(1 − y³)(1 − (y + h)³)]. At the wall the first nonzero term is cubic and changes sign with h; at y = −1/10, h = 1/4 the excess is 25000/7980973 > 0, above the rank cap even on the locally positive side.
REF: Gravity Ledger ed. 6 · Theorem 16, Corollary 16A · idempotency, metric and overlaps verified symbolically

## B125 [conjecture] L2 → L6
The trace-log of the imported form-space operator starts with the Einstein term.
EQ: −Tr₁₁ log(I − βℝ) = 3βR + (β²/2)(R² + R μν R μν + R μνρσ R μνρσ ) + O(β³ℝ³)
SUB: S B = −ℓ P ⁻⁴ ∫ √−h Tr₁₁ log(I − βℝ) · β = ℓ P ²/(48π) gives 1/(16πG)
CAP: 
say: Place the trace-log ledger on the eleven-dimensional form space Λ⁰ ⊕ Λ¹ ⊕ Λ² with the curvature operator ℝ. On its analytic branch the first term is three times the scalar curvature, so one choice of β reproduces the Einstein–Hilbert coefficient, and the second order is the Gauss–Bonnet density plus 5R μν R μν . The action is imported, and G enters through ℓ P ; this is a recovery within that action, not a derivation of gravity.
closed: Closed when The covariant variation, the branch and the form-space normalisation are further inputs; the projector metric of B1 is a different object.
why: −log(I − X) = X + X²/2 + …. The curvature trace is R on Λ⁰, Tr R μ ν = R on Λ¹, and the normalised Riemann endomorphism has trace R on Λ², so the first order is 3βR. The squared traces are R², R μν R μν and R μνρσ R μνρσ . With the prefactor ℓ P ⁻⁴, matching 3β/ℓ P ⁴ to 1/(16πℓ P ²) fixes β.
witness: On constant curvature the form-sector eigenvalues are R once, R/4 four times and R/6 six times, and −log(1 − βR) − 4 log(1 − βR/4) − 6 log(1 − βR/6) = 3βR + (17/24)β²R² + O(β³), matching the general expansion. Solving 3β/ℓ P ⁴ = 1/(16πℓ P ²) gives β = ℓ P ²/(48π) symbolically.
REF: Gravity Ledger ed. 6 · §13, Proposition 23 · action of Bianconi, branch of Pereira · series and coefficient checked symbolically

## B126 [theorem] L2 → L0
The selected trace-log answers every source probe; finitely many fix it.
EQ: ∂ t Z C (K + tB)|₀ = Tr(P C K⁻¹B)
SUB: q C (b) = b†P C K⁻¹b = Σ λ∈J λ⁻¹‖P λ b‖² ≥ 0
CAP: 
say: Select a spectral cluster with a contour and record Z C = Σ log λ over it. Its response to a rank-one source b b† is a positive quadratic form whose null space is exactly the complement of the cluster: a source can be silent to a record that exists. Probing along eᵢ, eᵢ + eⱼ and eᵢ + ieⱼ recovers P C K⁻¹ entry by entry, and its support is the selected subspace.
closed: Closed when The unperturbed number Z C alone does not determine the subspace; without positivity the response is not a measure.
why: With R(z) = (z − K)⁻¹, ∂ t R = RBR, so ∂ t Z C = (1/2πi)∮ log z Tr(RBR) dz = −(1/2πi)∮ log z ∂ z Tr(BR) dz. Integrating by parts around the closed contour gives (1/2πi)∮ z⁻¹Tr(BR) dz = Tr(BP C K⁻¹). For positive K, P C K⁻¹ = Σλ⁻¹P λ is positive with range Ran P C ; polarisation recovers each entry.
witness: A random 5×5 positive K with the two lowest eigenvalues selected: the finite-difference derivative 11.801369063 against Tr(P C K⁻¹B) = 11.801369063. 25 probes recover P C K⁻¹ to 10⁻¹², whose support equals P C ; a probe along an unselected eigenvector reads 2e-17.
REF: Gravity Ledger ed. 6 · Theorem 26, Corollaries 27–28 · derivative, tomography and support checked numerically

## B127 [theorem] L1 → L7
Regularised response caps at 1/η and saturates only on a kernel.
EQ: R η (A) = ‖(A†A + ηI)⁻¹‖ = 1/(σ min (A)² + η)
SUB: 0 < R η ≤ 1/η · equality ⇔ ker A ≠ 0 · R η = c * r(s) ⇔ σ min ² = 1/(c * r) − η
CAP: 
say: The regularised weak-transport response is set by the weakest singular value and is bounded by 1/η, reached exactly when the operator has a kernel. A power-law divergence of σ min is visible only while η is small against it. Identifying R η with an optical coefficient has one exact scalar condition, and the natural field-Jacobian choice fails it: the two move in opposite directions.
closed: Closed when As η → 0 the bound becomes poorly conditioned; the specified field-Jacobian identification is excluded.
why: The eigenvalues of A†A + ηI are σⱼ² + η, and the norm of a positive inverse is the reciprocal of the smallest. With σ min ² = g and R opt = 1 + kg, R η /R opt = 1/[(g + η)(1 + kg)], whose denominator difference between h > g is (h − g)[1 + k(h + g + η)] > 0: strictly decreasing, so no fixed constant matches both at two metric values.
witness: For 100 random 4×4 operators at η = 0.05, 0 < R η ≤ 20; giving the operator a kernel makes R η = 20 exactly. With g ∈ [0, 3], η = 0.1, k = 0.7 the ratio R η /R opt is strictly decreasing at every step.
REF: Light ed. 7.2 · Proposition 2.1, Propositions 5.4–5.4a · bounds and monotonicity checked numerically

## B128 [theorem] L5 → L5
The defect and the branch guard share one budget: δ + g² ≤ 4.
EQ: δ + g² ≤ 4
SUB: R = UVU†V† · δ = mean |λⱼ − 1|² · g² = min |λⱼ + 1|² · w = (1/2π) Σ Arg λⱼ ∈ ℤ · |w| ≤ (d/4)√δ
CAP: 
say: The commutator of two unitaries has determinant one, so its principal phases sum to an integer winding, as long as no eigenvalue sits at −1. The guard against −1 and the defect away from the identity share a fixed budget of four. An integer record also has an amplitude floor: a nonzero winding needs δ ≥ 16/d². Clock and shift sit exactly on the edge of the budget at every dimension.
closed: Closed when At g = 0 (R has −1 in its spectrum, as at δ = 4) the principal branch selects nothing.
why: For λ on the unit circle, |λ − 1|² + |λ + 1|² = 4. Averaging gives δ + mean|λ + 1|² = 4, and g² is the minimum of what is averaged. With λⱼ = e iϑⱼ , |ϑⱼ| ≤ (π/2)|λⱼ − 1|, so 2π|w| ≤ Σ|ϑⱼ| ≤ (π/2)√(d Σ|λⱼ − 1|²) = (π/2)d√δ.
witness: 3000 random pairs with d = 2 … 6 all obey δ + g² ≤ 4, with w an integer and |w| ≤ (d/4)√δ. Clock and shift give δ = 4 sin²(π/d), g² = 4 cos²(π/d), w = 1 (e.g. δ = 1.381966, g² = 2.618034 at d = 5). Clock with shift (d−1)/2 reaches |w|/((d/4)√δ) = 0.841 at d = 5 and 0.985 at d = 65: the constant ¼ is sharp.
REF: UPG v3.2 · Light ed. 7.2 · UPG Theorems 4.5, 4.6, 4.8, Proposition 4.9 · Light Proposition 3.1 · random unitaries and clock–shift families checked

## B129 [theorem] L1 → L7
Which-path knowledge and visibility are two entries of one Gram.
EQ: D² + V² = 1
SUB: G = [[1, v], [v̄, 1]] · v = ⟨m₊|m₋⟩ · D² = det G = 1 − |v|² · mixed: D² + V² ≤ 1
CAP: 
say: Tag the two paths of an interferometer with marker states. Their overlap v is the off-diagonal entry of a 2×2 Gram matrix: its modulus is the fringe visibility and its determinant is the squared distinguishability of the paths. For pure markers the two exhaust the budget exactly; mixed markers sit inside it. This is Englert’s duality, read as positivity of one Gram.
closed: Closed when A loss of visibility alone is not a negative direction of any Gram; it can be mixedness.
why: The difference of two pure-state projectors lives on their span with eigenvalues ±√(1 − |v|²), so its half trace norm is D = √(1 − |v|²) = √det G. Positivity of the Gram is D² ≥ 0; mixing replaces equality by inequality.
witness: On 200 random pure markers in ℂ³, D² + V² = 1 to 10⁻¹² and det G = D²; on 200 mixed markers D² + V² ≤ 1. A Gaussian momentum kick gives V = e −2η² : V = 0.6065, D = 0.7951 at η = ½.
REF: Light ed. 7.2 · Propositions 4.1–4.2 · reproduces Englert 1996 · random markers checked numerically

## B130 [theorem] L1 → L7
Below the gap, the optical response and the quantum metric share a null space.
EQ: α s (x) = Σ m [2Δ m ³/(Δ m ² − x²)] g (m)
SUB: w min g ⪯ α s (x) ⪯ w max g · ker α s (x) = ker g for |x| < min Δ m
CAP: 
say: Resolve the lossless polarisability by transition and each term is the transition’s own quantum-metric contribution times a positive weight set by its gap. Below the lowest gap every weight is positive, so the response is squeezed between two multiples of the metric and the two vanish in exactly the same field directions. Between resonances that fails: two transitions can cancel in the response while the metric stays positive.
closed: Closed when Between poles: H₀ = diag(0, 1, 2) with couplings 1 and 2 has α = 0 at y = x² = 4/3 while g = 2.
why: Symmetrising the response replaces each transition numerator by its real part; the two denominators sum to 2Δ m /(Δ m ² − x²), and the real numerator is Δ m ²g (m) . Below the gap every weight is positive, and a sum of positive-semidefinite forms with positive weights vanishes exactly when every summand does.
witness: 50 random three-transition systems satisfy the two-sided bound at x = 0, 0.5, 0.9. The negative control: 2/(1 − y) + 16/(4 − y) = 0 at y = 4/3, with neither denominator zero — a response zero, not a metric null.
REF: Light ed. 7.2 · Theorem 4.3, Corollary 4.4, Theorem 4.6 · bounds checked; control exact

## B131 [theorem] L0 → L1
Two optical readings bound the metric from both sides.
EQ: B/β(a) ≤ g ≤ F 1/4 (B/2) 3/4
SUB: B = [R(y₂) − R(y₁)]/(y₂ − y₁) · β(a) = 2a³/[(a² − y₁)(a² − y₂)] · F = ⟨K⟩ (oscillator budget)
CAP: 
say: Take the subgap response at two frequencies and form its divided difference. Between resonances that single number keeps exactly the metric’s silent subspace, and with an oscillator-strength budget it bounds the quantum metric from below and above. The static response is bracketed by the metric too, so two optical readings and a sum rule pin the geometry to an interval.
closed: Closed when Without the budget F only the lower bound survives; an empty interval means the hypotheses fail.
why: In spectral form g = ∫t⁻²dμ, B = ∫2t dμ/[(t² − y₁)(t² − y₂)], F = ∫t dμ. The ratio of the B kernel to the g kernel decreases in t, so B ≤ β(a)g. Also B ≥ 2∫t⁻³dμ, and Hölder on t⁻² = t 1/4 (t⁻³) 3/4 gives g ≤ F 1/4 (∫t⁻³dμ) 3/4 .
witness: Gap a = 1, three transitions at 1, 1.5, 3 with weights 0.5, 0.3, 0.2, readings at y = 0 and 0.5: 0.5611 ≤ g = 0.6556 ≤ 1.2165. On 300 random spectra the lower and upper bounds and the static bounds 2ag ≤ α₀ ≤ 2(g²F) 1/3 , α₀² ≤ 2FB all hold.
REF: Light ed. 7.2 · Proposition 4.5a, Corollaries 4.7–4.8 · bounds checked on random spectral measures

## B132 [theorem] L0 → L1
A probe set either certifies the target or leaves an invisible perturbation.
EQ: F ∈ span ℝ {uᵢuᵢᵀ} ⇒ Tr(RF) = Σ aᵢ q R (uᵢ)
SUB: otherwise ∃ H = Hᵀ: uᵢᵀHuᵢ = 0 ∀i, Tr(HF) ≠ 0 · Q = Σⱼ D(yⱼ)² has ker Q = ∩ ker A m
CAP: 
say: Read a quadratic form R only through probe directions uᵢ. A target linear functional Tr(RF) is determined for every R exactly when F lies in the span of the probe outer products; then the readings combine into it with fixed coefficients. Otherwise there is a symmetric perturbation that every probe misses and the target sees, even among positive-definite R. Finitely many signed responses at non-pole frequencies recover the support of a change.
closed: Closed when Special observed values (exact zeros on a positive boundary) can carry extra information this uniform statement ignores.
why: If F = Σaᵢuᵢuᵢᵀ, linearity gives Tr(RF) = Σaᵢ q R (uᵢ). If not, the Frobenius-orthogonal component H of F to the span has uᵢᵀHuᵢ = ⟨H, uᵢuᵢᵀ⟩ = 0 and ⟨H, F⟩ = ‖H‖² ≠ 0; R and R + tH read the same. For the support: multiplying D(y)v by Π(p m − y) gives a vector polynomial of degree below ℓ with r ≥ ℓ zeros, so it vanishes.
witness: Probes e₁, e₂, (e₁ + e₂) in ℝ³: the target [[2, 1.5, 0], [1.5, −1, 0], [0, 0, 0]] is certified with a = (0.5, −2.5, 1.5); the target with an e₁e₃ entry is not, and H = F itself is invisible to all three probes with Tr(HF) = 2. Two poles sampled at two frequencies give rank Q = 2 with the untouched direction in its kernel.
REF: Light ed. 7.2 · Propositions 4.5b and 4.5e · span test and invisible direction checked

## B133 [theorem] L1 → L4
The off-diagonal block counts the mixed channels.
EQ: C A − C A ² = BB†
SUB: N ε (A) = #{ν ∈ [ε, 1 − ε]} = #{s(B)² ≥ ε(1 − ε)} ≤ ‖B‖² F /[ε(1 − ε)]
CAP: 
say: Restrict an orthogonal projector to a region A. The eigenvalues of the restricted block measure how much each channel lives inside, and the off-diagonal block B across the cut measures how much leaks out; the two are tied exactly by C A − C A ² = BB†. Channels that are genuinely shared across the cut are counted by the singular values of B, and their number is bounded by the cut’s Frobenius norm.
closed: Closed when For an oblique (Riesz) projector or a generic thermal correlation matrix the identity needs modification.
why: The upper-left block of P² = P gives C A ² + BB† = C A . Since 0 ≤ C A ≤ I, the eigenvalues of BB† are ν(1 − ν), and ν(1 − ν) − ε(1 − ε) = (ν − ε)(1 − ε − ν) is non-negative exactly on the window. Each counted channel contributes at least ε(1 − ε) to ‖B‖² F .
witness: A random rank-5 projector on ℂ¹², cut 6 | 6: ‖B‖² F = 0.6997; at ε = 0.1 the window holds 3 eigenvalues against the bound 7.77. The identity holds to 10⁻¹² on 100 random cuts.
REF: Light ed. 7.2 · Theorem 5.1, Corollary 5.2 · identity and bound checked on random projectors

## B134 [theorem] L2 → L1
A gapped Gram limit selects a line; the minimal solution is that line.
EQ: 1 − Tr(Q N Q) ≤ 2η N /δ
SUB: η N = ‖H N − H‖ · δ = λ₁ − λ₂ · order 2: v₁(N) → normalize(−f₋₁, f₀)
CAP: 
say: If a sequence of positive Gram matrices converges and its limit has a simple top eigenvalue, the top line of each matrix converges to the limit’s, with an explicit error. Applied to a transport product, the line it selects is fixed by the slowest-growing solution: for a second-order recurrence the top singular direction converges to the Casoratian dual of the minimal solution’s seed, whatever complementary solution is used.
closed: Closed when Without a gap the top line need not be unique; a line is selected, not an arbitrary subspace.
why: For unit top eigenvectors u of H and v of H N , the variational principle gives v*Hv ≥ λ₁ − 2η, while expanding v in the eigenbasis of H gives v*Hv ≤ λ₁ − δ(1 − |u*v|²); together, 1 − |u*v|² ≤ 2η/δ. For the recurrence, any seed splits as αf + βd; forward growth is dominated by β, so maximising ‖Φ N v‖ on the unit circle maximises the fixed functional β(v) ∝ −f₋₁v₁ + f₀v₂, whose maximiser is (−f₋₁, f₀).
witness: 200 random 5×5 perturbations obey the bound. For u n+1 = 2u n + 3u n−1 the minimal solution is (−1)ⁿ against 3ⁿ, seed (1, −1), dual (1, 1)/√2 at angle π/4. The top right singular vector of Φ N misses it by 1 − |v·dual| = 1.29e-02 at N = 1, 1.36e-06 at N = 5 and 2.3e-11 at N = 10.
REF: What Transport Keeps · Projector calibration · WTK Theorems 1–2 · calibration Theorem 1, Proposition 4 · bound and recurrence checked numerically

## B135 [theorem] L5 → L0
Dual transport conserves the pairing, not the Euclidean metric.
EQ: ℓ n+1 z n+1 = ℓ n z n
SUB: ℓ n+1 = ℓ n M(n), z n+1 = M(n)⁻¹z n · |py/qy − K| ≤ ‖p − Kq‖‖r‖/(|qx| − ‖q‖‖r‖)
CAP: 
say: Move a row covector forward by a transport and a column vector by its inverse, and their pairing is conserved exactly at every step, for any invertible transport, with no gap and no basis choice. Euclidean lengths are not conserved and depend on the coordinates. Reading a ratio from a selected mode has two separate costs: how far the mode is from the true one, and how close the readout’s denominator is to zero.
closed: Closed when A coordinate change with an untransformed Euclidean metric changes the instrument; conservation alone does not identify a number.
why: ℓ n+1 z n+1 = ℓ n M(n)M(n)⁻¹z n = ℓ n z n ; under a moving frame x′ = S⁻¹x, ℓ′ = ℓS the value is unchanged. For the readout, the scalar c cancels and py/qy − K = (p − Kq)r/(qx + qr); bound the numerator by the operator norm and the denominator by the reverse triangle inequality.
witness: Twelve random 3×3 rational transports in exact arithmetic: ℓz = 3/2 at every step, while ‖z‖ runs 0.402, 0.168, 0.098, … . 500 random readout errors stay below the bound (largest ratio 0.966).
REF: What Transport Keeps · Projector calibration · WTK Theorems 3–4 · calibration Proposition 1 · exact rational arithmetic; readout bound checked

## B136 [theorem] L2 → L1
The eigenline curvature is certified from the spectrum, and the bands sum to zero.
EQ: F b = Σ c≠b [(ℓ b T n r c )(ℓ c T k r b ) − (ℓ b T k r c )(ℓ c T n r b )]/(λ b − λ c )²
SUB: F b = Tr P b [∂ n P b , ∂ k P b ] · Σ b F b = 0
CAP: 
say: Over a two-parameter matrix family with simple spectrum, each eigenline carries a curvature that can be computed from the left and right eigenvectors and the two parameter derivatives of the matrix — no eigenvector derivatives needed. The curvature of all bands sums to zero, because each pair of bands contributes equal and opposite terms. Rescaling eigenvectors leaves every F b unchanged.
closed: Closed when At a degeneracy the denominators vanish; an arbitrary parameter-dependent change of basis is not a gauge transformation here.
why: Differentiate Tr b = λ b r b and pair with ℓ c , c ≠ b: ℓ c ∂r b = ℓ c (∂T)r b /(λ b − λ c ). Insert the complete eigenbasis into dα b = dℓ b ∧ dr b ; the b-term cancels by normalisation and the rest give the sum. Exchanging b and c flips the sign of each summand, so the bands sum to zero. Under r b → fr b , ℓ b → f⁻¹ℓ b , the connection shifts by f⁻¹df and its curvature does not change.
witness: A random real three-band family at one point: F = (-0.6156, +0.5896, +0.0259); the spectral formula agrees with Tr P b [∂ n P b , ∂ k P b ] by finite differences, and the sum is 6e-17.
REF: What Transport Keeps · Theorem 6 · established spectral geometry; the certificate is the application · formula against finite-difference projectors

## B137 [theorem] L2 → L5
Non-normality is connection energy.
EQ: ⅛‖[H, H*]‖² F = Σ {i,j}∈E ‖Dᵢ − A ij D j A ij *‖² F
SUB: H = D + A · Dᵢ Hermitian · A* = −A, A ij unitary on edges · U ij (X) = A ij XA ij *
CAP: 
say: Place Hermitian blocks Dᵢ on the vertices of a graph and unitary couplings on its edges. The squared self-commutator of the whole transport is exactly the energy of the field D under the induced edge transport X ↦ A ij XA ij *. So the operator is normal exactly when D is parallel; on a connected graph that holds exactly when the base block commutes with every loop holonomy.
closed: Closed when Non-unitary edge blocks break the identity; the scalar case reduces to the weighted Dirichlet identity.
why: H* = D − A, so [H, H*] = −2[D, A], and [D, A] ij = DᵢA ij − A ij D j = (Dᵢ − A ij D j A ij *)A ij . Unitary invariance removes the trailing A ij , and the two orientations of each edge give equal terms, so ‖[H, H*]‖² = 4 · 2 Σ edges . Each term vanishes exactly when Dᵢ is the transport of D j .
witness: Four vertices, five edges, 2×2 blocks: ⅛‖[H, H*]‖² = 106.3563335634 against the edge sum 106.3563335634. With holonomies sharing an eigenbasis with D₀ and D transported along a tree, ‖[H, H*]‖ = 6e-15; adding an off-parallel part 0.3σ x at one vertex gives 2.0785.
REF: Non-normality v7 · One-page note, eqs. (1)–(3) · self-commutator and graph-connection framework classical · identity and loop test checked numerically

## B138 [theorem] L4 → L4
Join edges force thickness three: C₇[K₄] is not biplanar.
EQ: Θ(Cₙ[K r ]) ≥ 3 (n, r ≥ 4)
SUB: triangle-free H ⊆ biplanar G on N vertices: |E(H)| ≤ 4N − 8 · join edges: nr² > 4nr − 8
CAP: 
say: A planar triangle-free graph has at most 2N − 4 edges, so a triangle-free subgraph of a graph drawn in two planes has at most 4N − 8. In the blow-up Cₙ[K r ] the edges joining neighbouring blobs form a triangle-free subgraph when n ≥ 4, and for r ≥ 4 there are more of them than any two planes can hold. Three planes suffice for r = 4, so the thickness is exactly three, and C₇[K₄] is not biplanar.
closed: Closed when At r = 3 the join edges (63 for n = 7) fit under the budget (76): the count proves nothing there.
why: Each planar layer restricted to a triangle-free H has at most 2N − 4 edges (Euler with faces of length ≥ 4), so two layers hold at most 4N − 8. The join edges link blob i only to blobs i ± 1; three mutually joined vertices would need three pairwise adjacent blobs on a cycle of length ≥ 4, which do not exist. They number nr² and nr² ≥ 4nr > 4nr − 8 when r ≥ 4. The upper bound: Cₙ[K₄] is the closed 2-blow-up of the 5-regular Cₙ[K₂], whose arboricity is 3 (Nash-Williams), and closed 2-blow-ups have thickness at most the arboricity.
witness: C₇[K₄]: 28 vertices, 42 fibre edges, 112 join edges against the budget 4·28 − 8 = 104; among all 3 276 vertex triples none spans a join triangle. Nash-Williams’ count for C₇[K₂] is ⌈35/13⌉ = 3.
REF: Earth–Moon note v1 · Lemma 1, Theorem 1, Corollary 1 · upper bound via Albertson, Boutin and Gethner · edge counts and triangle-freeness recomputed

## B139 [theorem] L2 → L5
A traceless perturbation enters the zeta ledger at second order.
EQ: Z λ = M log(η − Λ) + Σ k≥2 (−1) k−1 Tr X k /k
SUB: X = ΔK/(η − Λ), Tr X = 0 · chiral: Z λ = ½ Σⱼ log(1 + λⱼ²)
CAP: 
say: Shift an isotropic background −ΛI by a traceless perturbation and regularise. The zeta-regularised ledger is the log-determinant, and its Mercator series loses its first-order term to the tracelessness: the perturbation is invisible at first order and enters at second. If the perturbation is skew and chiral, all odd moments vanish and the ledger collapses to the even sector in closed form.
closed: Closed when Without tracelessness a first-order term returns; outside the convergence radius the series fails.
why: Tr log[(η − Λ)(I + X)] = M log(η − Λ) + Tr log(I + X), and Tr log(I + X) = Σ(−1) k−1 Tr Xᵏ/k loses k = 1 because Tr X = 0. With spectrum ±λⱼ in pairs, det(I + iY) = Π(1 + iλ)(1 − iλ) = Π(1 + λ²), and every odd trace cancels.
witness: M = 6, ‖X‖ = 0.8: direct log-determinant 3.968504024354 against the series 3.968504024354. A chiral 8×8 block gives ½Σlog(1 + λ²) to 10⁻¹² with odd traces below 10⁻¹⁰. The continuum integral (2/π)∫₀^∞ λ⁻¹log(1 + λ²) arctan(1/λ) dλ = 1.6449340668482 = π²/6.
REF: FOFT v2 · Theorems 6.1–6.2 · Directional Theorem 8, Proposition 2 · series, chiral collapse and integral checked

## B140 [theorem] L2 → L1
The projector is Lipschitz while the gap holds; its eigenvectors need not be.
EQ: ‖P′ − P‖ ≤ ℓ(Γ) C Γ ² ε / [2π δ(δ − εC Γ )]
SUB: δ = dist(Γ, σ(A)) · C Γ = δ sup Γ ‖(z − A)⁻¹‖ · ε C Γ < δ
CAP: 
say: A spectral cluster isolated by a contour has a Riesz projector that moves at a bounded rate under perturbation, for any operator, normal or not, as long as the margin holds. The individual eigenvectors inside the cluster enjoy no such guarantee: near a Jordan block a single eigenprojector diverges like the inverse square root of the detuning, while the pair projector stays exactly the same.
closed: Closed when When the margin closes (a cluster member meets the contour) the bound becomes vacuous.
why: z − A′ = (z − A)(I − (z − A)⁻¹E), and the Neumann series bounds ‖(z − A′)⁻¹‖ by ‖(z − A)⁻¹‖/(1 − ε‖(z − A)⁻¹‖). The resolvent identity gives P′ − P = (1/2πi)∮(z − A′)⁻¹E(z − A)⁻¹dz. For K(δ) = [[b, μ], [δ, b]] the eigenvalues are b ± √(μδ), the left–right overlap tends to zero, and ‖P±‖ = 1/|⟨L|R⟩| ∼ ½√(μ/δ).
witness: K(δ) with b = μ = 1: max ‖P±‖ = 5.05, 50.00, 500.00 at δ = 10⁻², 10⁻⁴, 10⁻⁶, while the Riesz projector over |z − b| = ½ equals I to 10⁻¹⁵. On a random 4×4 non-normal example, 40 perturbations stay below the bound (largest ratio 0.0028).
REF: FOFT v2 · BH v8.4 · UPG v3.2 · FOFT Theorems 5.2, 7.1 · BH v8.4 Lemma 18, Theorem 19 · UPG Theorem 8.1 · bound and divergence checked numerically

## B141 [measured] L4 → L6
A gapped census obeys an area law and ignores the region size.
EQ: N ε ∝ |∂A| (gapped)
SUB: 1D: N constant in L · 2D: N linear in the side · gapless: N grows faster
CAP: 
say: Count the mixed channels of a gapped free-fermion vacuum across the boundary of a region. In one dimension the count is flat as the interval grows; in two dimensions it grows with the perimeter, not the area. Close the gap and the count grows faster. The gap is the load-bearing hypothesis: it sets a correlation length, and nothing deeper than that length from the cut is counted.
closed: Closed when At a gapless point (an extended Fermi surface or a Dirac node) the area law fails.
why: Correlations of a gapped projector decay exponentially, so only channels within about ξ of the cut can be shared across it; their number scales with the size of the cut. Without a gap the decay is algebraic and the count picks up the familiar logarithm.
witness: Two-band chain h(k) = sin k σ x + (m + 1 − cos k)σ z at ε = 10⁻³: m = 0.5 gives N = 4 at L = 25, 50, 100, 200; the gapless m = 0 gives 8, 8, 10, 10. The two-band plane at m = 1 gives N = 24, 40, 56, 72, 88 for sides 4 to 12, exactly 8(L − 1).
REF: FOFT v2 · Matter v5 · FOFT Theorem 10.4 · Matter Theorem 3 · census recomputed on a stated two-band model

## B142 [theorem] L6 → L6
The cubic form of the volume metric is its Christoffel data; geodesics close in form.
EQ: Γ ijk = ½ C ijk
SUB: ψ = −log det G · g = d²ψ = tr(G⁻¹HG⁻¹K) · C = d³ψ = −2tr(G⁻¹HG⁻¹KG⁻¹L) · G(t) = G₀ 1/2 e tV G₀ 1/2
CAP: 
say: On the cone of positive Gram matrices the volume metric is the Hessian of −log det G. In the flat coordinates of symmetric matrices its Christoffel symbols are exactly half the third derivative of that potential, the cubic form. The geodesic equation G̈ = ĠG⁻¹Ġ then integrates in closed form. The cubic form exists only because the metric has a potential; in the Frobenius setting there is nothing to differentiate a third time.
closed: Closed when Off the open cone, at det G = 0, the potential and the metric diverge.
why: Since g = d²ψ, the coordinate derivative ∂ᵢg jk = ∂ᵢ∂ⱼ∂ k ψ = C ijk is fully symmetric, so Γ ijk = ½(∂ᵢg jk + ∂ⱼg ik − ∂ k g ij ) = ½C ijk . For G(t) = G₀ 1/2 e tV G₀ 1/2 , Ġ G⁻¹Ġ = G₀ 1/2 V e tV e −tV V e tV G₀ 1/2 = G₀ 1/2 V²e tV G₀ 1/2 = G̈, because V commutes with e tV .
witness: At a 3×3 G₀: the finite-difference derivative of g matches C on all 216 basis triples to 2e-08; the closed-form geodesic satisfies G̈ = ĠG⁻¹Ġ to 3e-09, with speed tr(G⁻¹ĠG⁻¹Ġ) = 0.315000 at t = 0, 0.5, 1, 1.5.
REF: Ladder v4 · §11, Theorem 11.8 · Hessian geometry (Shima) · derivatives and geodesic checked numerically

## B143 [theorem] L6 → L3
Boundary rates split on the smooth divisor and merge at its corner.
EQ: λ max = 1/ε − 1 + O(ε), λ frame ≍ ε −1/2
SUB: C₀(H) = G −1/2 HG −1/2 − tr(G⁻¹H)G · g k = ε (smooth) · g k = g l = ε (corner): all rates ε⁻¹
CAP: 
say: Let one eigenvalue of the Gram matrix go to zero and the congruence operator built from the volume metric sends exactly one eigenvalue off like 1/ε and d − 1 others like ε −1/2 ; no Jordan block forms. Let two vanish together, at the corner where the divisor det G = 0 is itself singular, and the two rates collide into one. The operator sees the difference between a smooth wall and its corner as a change of exponent.
closed: Closed when The singularity class of the corner in Arnold’s hierarchy is not settled; the Lyapunov operator A₀ has a single rate everywhere.
why: The eigenvalue block of C₀ satisfies a secular equation; writing λ = 1/g k − δ shows one root escapes as 1/ε − 1. On the frame direction E (jk) , C₀ acts by 1/√(g j g k ), which diverges as ε −1/2 when only g k = ε. At the corner g k = g l = ε, the frame pair (k, l) gives 1/√(ε·ε) = 1/ε, and e k − e l carries an exact 1/ε. The gradient of det G is adj(G), which vanishes exactly where two eigenvalues vanish.
witness: d = 3, g = (0.6, 0.4)(1 − ε), ε: log–log slopes -1.0001 and -0.4999 over ε ∈ [10⁻⁶, 10⁻³], with λ max = 999999.0000 at ε = 10⁻⁶ against 1/ε − 1. At the corner g = (1 − 2ε, ε, ε) the top three slopes are -1.0000, -1.0000, -1.0003.
REF: Ladder v4 · §11, Theorem 11.10, Corollary 11.11, Proposition 11.13 · slopes recomputed

## B144 [theorem] L3 → L2
Gluing keeps the resolvent bound when the coupling is small.
EQ: ‖(z − H A∪B )⁻¹‖ ≤ 2K/δ for Re z ≥ δ
SUB: ‖(z − H X )⁻¹‖ ≤ K/δ (X = A, B) · ‖C‖ ≤ δ/(2K) · H A∪B = [[H A , C], [C*, H B ]]
CAP: 
say: Two pieces with resolvents bounded on the half-plane Re z ≥ δ can be glued along a coupling block, and the glued operator keeps a resolvent bound of the same kind, at most doubled, as long as the seam is small against δ/K. The interface variation controls the coupling norm, so gluing preserves sectorial stability up to the size of the seam. A large coupling between non-normal pieces can push the spectrum across.
closed: Closed when Beyond the smallness condition there is no guarantee; a non-normal block amplifies a large seam.
why: Write z − H A∪B = D − E with D = diag(z − H A , z − H B ) and E the off-diagonal coupling. Then (z − H A∪B )⁻¹ = (I − D⁻¹E)⁻¹D⁻¹ with ‖D⁻¹‖ ≤ K/δ and ‖D⁻¹E‖ ≤ K‖C‖/δ ≤ ½, so the Neumann series gives ‖(z − H A∪B )⁻¹‖ ≤ (K/δ)/(1 − ½) = 2K/δ.
witness: 60 random gluings of non-normal 4×4 and 3×3 stable blocks at the critical coupling stay within the bound on Re z = 0.2 (largest ratio 0.674). A block [[−1, 8], [0, −1]] glued to −1 turns unstable once the coupling passes the value marked in the figure.
REF: Obstruction interfaces · Theorem 8.1, Corollaries 8.2 and 10.4 · Directional Theorem 15 · bound and destabilising example checked

## B145 [theorem] L3 → L2
The pseudospectrum of a coupled block bulges like √(ε|μ|), not ε.
EQ: σ ε (J μ ) = {|λ − b| < √(ε|μ| + ε²)}
SUB: J μ = [[b, μ], [0, b]] · normal: radius ε
CAP: 
say: Perturb an operator by ε and a normal one moves its spectrum by at most ε. A coupled block moves much further: its ε-pseudospectrum is exactly a disk whose radius grows like the square root of ε times the coupling. Where the interface coupling is largest the bulge is largest, which is why obstruction hotspots show up first in the pseudospectrum, long before the eigenvalues move.
closed: Closed when For a normal operator the radius is ε; the square-root law is the signature of the coupling.
why: The singular values of z − J μ = [[w, −μ], [0, w]], w = z − b, have product |w|² and satisfy (σ max − σ min )² = μ². Setting σ min = ε gives σ max = ε + |μ| and |w|² = ε(ε + |μ|), a circle; inside it σ min < ε.
witness: μ = 2: radius 0.001414, 0.014142, 0.141774 at ε = 10⁻⁶, 10⁻⁴, 10⁻²; on that circle σ min (z − J) = ε to 10⁻⁹ at twelve angles each for μ = 0.5, 2, 8.
REF: Obstruction interfaces · Filament rev. 4 · Obstruction paper Lemma 9.1, Corollary 9.2 · exact disk in BH v8.4 §3.7 · circle verified by singular values

## B146 [theorem] L4 → L5
The permutation coboundary constant of the complete complex is k/3.
EQ: h₁ count (K k , Sym) = k/3 for every k ≥ 4
SUB: lower bound: (1/k)Σ x ‖δβₓ − α‖ = ((k − 2)/k)‖δα‖ · upper: Sym(3) witnesses, and N(α[q]) = q³N, D(α[q]) = q²D
CAP: 
say: For permutation coefficients with the normalised Hamming metric, the first coboundary constant of the complete two-complex equals Chapman and Lubotzky’s lower bound k/3 at every k, including the powers of two where the binary constant is strictly larger. The attaining cochains take values in Sym(3): the four-vertex seed is one triangle carrying the three distinct transpositions, and a balanced replication carries it to every multiple of four.
closed: Closed when For F₂ coefficients the constant is larger at k = 4 (2) and 8 (20/7); whether F₂ reaches k/3 at larger powers of two is open.
why: Gauge by the star at x: every non-star edge then carries exactly the holonomy of its triangle with x, so averaging over x counts each triangle three times and the mean star cost is 3N/k; the minimum is at most the mean, so D ≤ 3N/k, i.e. N/D ≥ k/3. A cochain attains it exactly when every star gauge is optimal. Replicating each vertex into q identity-joined copies multiplies N by q³ and D by exactly q², so the ratio scales by q.
witness: Recomputed exhaustively over all gauges: N/D = 8/6, 10/6, 36/18, 28/12, 72/27 at k = 4, …, 8, each k/3. Over all Sym(3)-cochains on K₄ the minimum ratio is 4/3; restricted to F₂ it is 2, to ℤ/3 it is 3/2. At k = 6 every star gauge costs 18 = 3N/k.
REF: Coboundary v7 · Theorems 4 and 8, Proposition 5, Lemma 6 · lower bound Chapman–Lubotzky · independent exhaustive gauge search

## B147 [theorem] L4 → L5
A cycle’s entropy deficit scales to 2ζ(3).
EQ: ℓ³ D ℓ → 2ζ(3) (ℓ even), ζ(3)/4 (ℓ odd)
SUB: D ℓ = 2 ln 2 − 1 − S ℓ /ℓ = Σ m≥1, ℓ|2m 1/(m(4m² − 1)) · S ℓ = Σⱼ h(sin²(πj/ℓ))
CAP: 
say: Read a permutation through its displacement Gram, scaled by the universal bound, and take the binary entropy of its spectrum. The entropy vanishes exactly on involutions. On a long cycle the entropy per point tends to 2 ln 2 − 1, and the shortfall at finite length is an exact lattice sum whose ℓ³-scaled limit is 2ζ(3) on even cycles and ζ(3)/4 on odd ones, with every further correction an odd zeta value.
closed: Closed when Normalising by λ max loses the reading: a 3-cycle would then score zero.
why: On an ℓ-cycle the eigenvalues of K U are sin²(πj/ℓ). Expanding −ln|sin πx| and −ln|cos πx| in Fourier series turns h(sin²πx) into 2 ln 2 − 1 plus a cosine series with coefficients 1/(m(4m² − 1)); averaging over the ℓ-th roots of unity keeps exactly the terms with ℓ | 2m. Rescaling the sum gives the zeta limits.
witness: The direct entropy and the lattice sum agree to 10⁻¹⁰ for ℓ = 3 … 201; ℓ³D ℓ = 2.404166 at ℓ = 200 against 2ζ(3) = 2.404114, and 0.300516 at ℓ = 201 against ζ(3)/4 = 0.300514. A 3-cycle has Tr h(K U ) = 2h(¾) = 1.1246702892.
REF: Coboundary v7 · Propositions 17–18 · entropy and lattice sum recomputed

## B148 [theorem] L5 → L5
Under a tensor product the misses multiply.
EQ: 1 − Φ A⊗B = (1 − Φ A )(1 − Φ B )
SUB: S(uv*) = 1 − |u*v|² · v₁ A⊗B = v₁ A ⊗ v₁ B · log κ additive
CAP: 
say: The rank-one stress of a normalised uv* is one minus the squared overlap of its left and right vectors. Overlaps multiply under tensor products, so the parts that are not missed multiply too, and the condition number’s logarithm adds. A Kronecker product is normal only if both factors are. The limiting directions of two transports compose into the limiting direction of their product.
closed: Closed when This is not a finite-depth composition law for arbitrary full-rank commutator stress.
why: BB* = uu* and B*B = vv*, so ½‖uu* − vv*‖² = 1 − |u*v|². For tensor products (u ⊗ u′)*(v ⊗ v′) = (u*v)(u′*v′), so 1 − S multiplies. The idempotent uv*/(v*u) has norm κ = 1/|v*u|, hence S = 1 − κ⁻² and log κ adds.
witness: Closed forms from the e and π recurrences: Φ e = 1/(1 + (e − 1)²) = 0.25300491137, Φ π = (4 − π)²/(π² + (4 − π)²) = 0.06947300477, and Φ e⊗π = 0.30490090473312 = 1 − (1 − Φ e )(1 − Φ π ). The rank-one law holds to 10⁻¹² on 100 random complex pairs.
REF: Projector calibration · What Transport Keeps · Calibration Proposition 3 · WTK Proposition 7 · closed forms and random tensor products checked

## B149 [measured] L2 → L2
Apéry’s polynomial sits inside the Catalan transport.
EQ: χ G (λ) = (λ − 1)(λ² − 34λ + 1)
SUB: λ² − 34λ + 1 = 0 ⇔ λ = (√2 ± 1)⁴ = 17 ± 12√2 · Apéry: n³u n = (34n³ − 51n² + 27n − 5)u n−1 − (n − 1)³u n−2
CAP: 
say: The order-3 transport that the Ramanujan Machine challenge uses for Catalan’s constant has the limiting companion polynomial (λ − 1)(λ² − 34λ + 1), and λ² − 34λ + 1 is the characteristic polynomial of Apéry’s recurrence for ζ(3), verbatim. The Catalan transport is spectrally the Apéry transport with a λ = 1 mode adjoined; π + e sits on the first power of the same unit of ℚ(√2).
closed: Closed when This is an observation about spectra; whether it reflects a relation between the constructions is not settled.
why: Divide Apéry’s recurrence by n³ and let n → ∞: the ratio of consecutive terms satisfies λ² − 34λ + 1 = 0, whose roots multiply to 1 and sum to 34; (√2 + 1)⁴ = 17 + 12√2 and (√2 − 1)⁴ = 17 − 12√2. The Catalan transport’s polynomial factors with exactly this quadratic beside λ − 1.
witness: Apéry numbers b n = Σ C(n, k)²C(n + k, k)² satisfy the recurrence exactly for n = 2 … 29; b n /b n−1 = 32.713, 33.653, 33.843 at n = 40, 160, 400, approaching (√2 + 1)⁴ = 33.97056. (λ − 1)(λ² − 34λ + 1) = λ³ − 35λ² + 35λ − 1.
REF: Projector calibration · Observation 3 · Catalan polynomial from the official proof (Lemma 17 there) · Apéry side recomputed exactly

## B150 [theorem] L6 → L7
The constant is recovered, not chosen.
EQ: ∂ ν (R + κT) = 0
SUB: R μν − ¼g μν R = κ(T μν − ¼g μν T) · ∇ μ T μν = 0 ⇒ R + κT = 4Λ
CAP: 
say: Keep only the trace-free part of Einstein’s equations and add conservation of matter. The contracted Bianchi identity then forces the combination R + κT to be the same everywhere on a connected spacetime. Naming that constant 4Λ gives back the full equations with a cosmological constant. Λ is not a parameter of the trace-free theory: it enters as an integration constant, fixed by the solution and not by the law.
closed: Closed when The value of the constant is not predicted: a trace-free law with matter conservation admits every Λ. This is the unimodular-gravity reading (classical), quoted here with its hypotheses.
why: Divergence of the trace-free equations: the left side gives ∇ μ R μν − ¼∂ ν R = ½∂ ν R − ¼∂ ν R = ¼∂ ν R by the contracted Bianchi identity; the right side gives −¼κ∂ ν T by conservation. So ∂ ν (R + κT) = 0, and on a connected spacetime R + κT is one constant. Writing κT = 4Λ − R inside the trace-free equations restores R μν − ½Rg μν + Λg μν = κT μν .
witness: Symbolic, flat FRW with dust and Λ, a(t) = sinh 2/3 (3t√(Λ/3)/2): R and −κT both vary, but R + κT = 4Λ exactly (sampled spread 4e-16 at κ = Λ = 1). De Sitter a = e Ht satisfies the trace-free equations for every H; Λ never appears in them.
REF: Offset v31 · Offset v31 Proposition 1; unimodular gravity (classical) · sympy, exact

## B151 [theorem] L4 → L5
The offset is the log-odds of empty against full.
EQ: τ A = Σ i ε i = log det(I − C A ) − log det C A = log P(N A = 0)/P(N A = L)
SUB: K A = log(I − C A ) − log C A · 0 < C A < I
CAP: 
say: For a Gaussian fermion state restricted to a region of L modes, the trace of the one-particle entanglement Hamiltonian is a finite number with a plain meaning: the log of the probability that the region is empty over the probability that it is full. No translation invariance, filling or gap is needed. A shift K → K + kI is not a harmless constant: it adds kN̂ to the many-body operator and moves the offset by kL.
closed: Closed when Exact 0 or 1 occupations make the trace undefined; a regulator must then be stated.
why: Diagonalize C A : each mode is occupied with probability ν i independently, so P(empty) = Π(1 − ν i ) = det(I − C A ) and P(full) = Πν i = det C A . Their log-ratio is Σ log((1 − ν i )/ν i ) = Σε i = Tr K A . Under K → K + kI each occupation configuration b gains kN(b): zero for empty, kL for full.
witness: Four modes with a random complex covariance: Tr K = 2.5056907874, and brute force on the 16-state Fock space gives log P(0)/P(4) = 2.5056907874. Shifting K by k = 0.7 moves the log-ratio by 2.800000 = 4k.
REF: Offset v31 · Offset v31 Theorems 2–3 · Fock-space brute force

## B152 [theorem] L4 → L5
A particle–hole symmetry pins the offset at zero.
EQ: UC A U † = I − C A ⇒ τ A = 0
SUB: spectrum of C A invariant under ν ↦ 1 − ν · ε ↦ −ε · Rice–Mele: one-site translation sends τ ↦ −τ
CAP: 
say: If a unitary carries the regional covariance to its complement I − C, the occupations pair as ν and 1 − ν, the entanglement energies pair as ε and −ε, and the offset is exactly zero. In the Rice–Mele chain, reflection plus sublattice conjugation does this for every even interval. An odd interval is not protected: moving it one site negates its offset.
closed: Closed when The protection is a property of the region and the symmetry together; an odd interval has an unpaired sublattice and carries a nonzero offset.
why: Unitary conjugation keeps the spectrum and transposition keeps the characteristic polynomial, so C and I − C have the same eigenvalues, and Σε pairs to zero. In Rice–Mele, a one-site shift swaps t₁ ↔ t₂ and v → −v; sublattice conjugation flips every ε and restores v; reflection about the centre of an odd interval swaps the hoppings back. For an even interval the reflection itself swaps sublattices, so the composite is a particle–hole map of the interval.
witness: Infinite Rice–Mele chain (0.6, 1, 0.4), 40-digit arithmetic: every even interval L = 2 … 16 has |τ| ≤ 3e-26; every odd interval starting on site 1 has exactly minus the offset of the one starting on site 0. At v = 0 every interval gives τ = 0.
REF: Offset v31 · Offset v31 Theorem 5, Proposition 6 · exact covariance, 40 digits

## B153 [theorem] L5 → L7
The offset is a rapidity: τ = 2 artanh a.
EQ: τ = log(m/p) = 2 artanh a, a = (m − p)/(m + p)
SUB: |τ L | → 2 artanh γ · γ = |v|/√(E min E max ) < 1 · E min/max = √((t₁ ∓ t₂)² + v²)
CAP: 
say: For an odd interval the offset reduces to the log-ratio of one positive boundary prediction error and its reflected partner. Any such ratio is 2 artanh of a normalized asymmetry a in (−1, 1), so offsets compose like rapidities. In the gapped Rice–Mele chain the asymmetry tends to γ = |v|/√(E min E max ), which is always below one, and the offset to the finite value 2 artanh γ.
closed: Closed when The endpoint is a large-size limit, not a finite-L identity; the sign alternates with (−1) n and is a separate statement from the magnitude.
why: With d = (m + p)/2 and a = (m − p)/(m + p), m = d(1 + a), p = d(1 − a), so log(m/p) = log((1 + a)/(1 − a)) = 2 artanh a; since m + p > |m − p|, |a| < 1. The odd-block offset is τ = log m − log p by an exact Schur reduction; the limit |a| → γ comes from a determinant transfer and an equal-hopping Hankel asymptotic (Szegő-type), and continuity of artanh on (−1, 1) carries it to τ.
witness: Reference point (0.6, 1, 0.4): γ = 0.414123876567, 2 artanh γ = 0.881157076037. The 17-site interval gives τ = 0.881157076037163155, below the endpoint by 6.6e-15; the odd-L errors fall geometrically, with signs +−+−+−+−+.
REF: Offset v31 · Offset v31 Theorems 9, 11, Proposition 10, Eq. (89) · 40-digit covariance; identity symbolic

## B154 [theorem] L4 → L5
One temperature exactly when the entanglement Hamiltonian is the physical one plus a constant.
EQ: Tr(K A δC) = β Tr(h A δC) ∀ traceless δC ⟺ K A − βh A = λI
SUB: the identity spans the orthogonal complement of the traceless matrices
CAP: 
say: Ask whether a region looks thermal at one inverse temperature: every admissible small change of its state should cost entropy β times energy. If all traceless directions are admissible, this holds exactly when the entanglement Hamiltonian equals β times the physical one up to a multiple of the identity. The identity part is the offset, which this test cannot see. A gapped chain’s interval fails the test: its local temperature varies from the edges to the middle.
closed: Closed when The test fixes K A up to λI; the offset (B151) needs the empty/full ratio, a separate calibration.
why: On Hermitian matrices with the trace pairing, the functional δC ↦ Tr((K − βh)δC) vanishes on the traceless subspace exactly when K − βh lies in its orthogonal complement, which is spanned by I.
witness: A random 5×5 Gibbs case K = 1.7h + 0.3I passes; adding a traceless δ fails on δ itself. For the 11-site Rice–Mele interval the best single fit K ≈ βh + λI has β = 10.46 and leaves 39% of the trace-free part unexplained; the bond ratios K i,i+1 /h i,i+1 range by more than a factor 1.5.
REF: Offset v31 · Offset v31 Proposition 12 · least squares; local profile

## B155 [theorem] L3 → L1
On the shape sphere the Gram spectrum is cos²ϑ and 1.
EQ: M = diag(cos²ϑ, 1)
SUB: dΦ(e ϑ ) = (cos ϑ cos φ, cos ϑ sin φ) · dΦ(e φ ) = (−sin φ, cos φ) · gap = sin²ϑ
CAP: 
say: Read the three-body shape sphere through its three mutual distances. The Gram operator of that reading has eigenvalues cos²ϑ and 1, with no dependence on φ and no free constant. At the collinear syzygy the smaller one vanishes and the gap is widest, so a Riesz projector passes straight through; only at the equilateral poles do the two spectral subspaces stop being separable.
closed: Closed when At the poles the gap closes: invertibility (det M → 1) does not supply a projector.
why: Substituting the embedding derivatives into M = dΦᵀdΦ gives diagonal entries cos²ϑ(cos²φ + sin²φ) = cos²ϑ and sin²φ + cos²φ = 1, and cross term −cos ϑ cos φ sin φ + cos ϑ sin φ cos φ = 0.
witness: On a 30 × 9 grid of the sphere the eigenvalues equal {cos²ϑ, 1} to machine precision. Near a pole, gap/ϑ² = 0.996671, 0.999967, 1.000000 at ϑ = 10⁻¹, 10⁻², 10⁻³.
REF: Three-Body v3 · Theorem 1, Propositions 3–4, Theorem 5, Proposition 8 · spectrum recomputed on a grid

## B156 [theorem] L3 → L5
No global most-rigid direction on the shape sphere: the poles sum to χ(S²).
EQ: ind(N) + ind(S) = 1 + 1 = 2 = χ(S²)
SUB: soft eigenline e ϑ : monodromy +1 around each pole · gap ∼ ϑ²
CAP: 
say: The soft eigendirection of the shape sphere is the meridian direction e ϑ . Around each equilateral pole it returns to itself, with no sign change, but as a line field it has index +1 there. Two poles of index +1 add up to the Euler characteristic of the sphere, so no smooth global choice of “most rigid direction” exists; the obstruction is topological, not tied to any stratum.
closed: Closed when With unequal masses the poles are no longer protected and the degeneracy becomes a genuine cone, with half-integer index and eigenvector holonomy −1.
why: The meridian field points away from each pole, so along a small circle around it the line turns once: index +1. By Poincaré–Hopf the indices of a line field’s singularities on a closed surface sum to its Euler characteristic, here 2. The ℤ₃ relabelling symmetry at each pole forces the leading anisotropy to vanish, which is why the gap closes quadratically and the index is integer rather than half-integer.
witness: Along a loop around the pole the field direction (cos φ, sin φ) winds 1 time, so the two poles give 2. Transported once around a circle of latitude, e ϑ returns as +1; the gap closes as ϑ² (B155).
REF: Three-Body v3 · Theorem 5, Corollary 6, Remark 7 · index computed numerically

## B157 [theorem] L5 → L7
Knot complements carry an integer record; a mirror-symmetric knot records zero.
EQ: σ ω (K) = sign[(1 − ω)V + (1 − ω̄)Vᵀ]
SUB: steps only where Δ K (ω) = 0, |ω| = 1 · σ ω (K̄) = −σ ω (K)
CAP: 
say: The rigidity class the framework asks of a boundary record — an integer, locally constant in the holonomy, jumping only on a discrete wall set — is realised by knot complements: the Levine–Tristram signature on the unit circle. The mirror image reverses it, so an amphichiral knot such as the figure-eight carries the zero record everywhere. A persistent nonzero record needs a chiral substrate or a trajectory that breaks the mirror symmetry.
closed: Closed when Seifert-fibred pieces carry fractional values (excluded at conjecture grade); torus bundles are excluded by the rigidity axiom, not proved absent.
why: The Hermitian form (1 − ω)V + (1 − ω̄)Vᵀ is nondegenerate unless Δ(ω) = 0, so its signature is locally constant off the roots and changes by even integers across them. Mirroring replaces V by −Vᵀ, which negates the form; an amphichiral knot is equivalent to its mirror, so its signature function equals its own negative.
witness: Trefoil V = [[−1, 1], [0, −1]]: σ ω = 0 for |arg ω| < π/3 and −2 beyond, stepping exactly at the roots e ±iπ/3 of t² − t + 1. Figure-eight V = [[−1, 1], [0, 1]]: σ ω = 0 at every ω, its Alexander roots (3 ± √5)/2 lying off the circle.
REF: UPG v3.2 · Corollary 5.1, Theorems 5.4–5.5, Lemmas 5.6–5.7 · signature functions computed on 600 points of the circle

## B158 [theorem] L0 → L7
A large weak value is paid for in success probability.
EQ: p₀|A w |² ≤ ⟨i|A²|i⟩
SUB: A w = ⟨f|A|i⟩/⟨f|i⟩ · p₀ = |⟨f|i⟩|²
CAP: 
say: A weak value can lie far outside the spectrum of the observable, but only when the postselection rarely succeeds. Weighted by the success probability, its square never exceeds the second moment of the observable in the initial state. An anomalous weak value is a conditional response, not a free resource.
closed: Closed when The bound concerns the weak value itself; whether a finite-strength pointer reads it is a separate question.
why: p₀|A w |² = |⟨f|A|i⟩|² ≤ ⟨f|f⟩⟨i|A † A|i⟩ = ⟨i|A²|i⟩ by Cauchy–Schwarz and Hermiticity.
witness: 2000 random cases in dimensions 2–5 satisfy the bound (largest ratio 0.9996). For σ z with |i⟩ = (1,1)/√2 the weak value passes 100 once p₀ drops below 7.9e-05, and p₀|A w |² = (1 + sin 2β)/2 stays at most 1.
REF: Dirac Time v3 · Dirac Time v3 Theorem P2 · random and one-parameter family

## B159 [theorem] L5 → L5
A path ledger is a potential exactly when every loop is silent.
EQ: ℓ(γ: x → y) = n(y) − n(x) ⟺ ℓ(λ) = 0 for every loop λ
SUB: ℓ(γ₁ ∗ γ₂) = ℓ(γ₁) + ℓ(γ₂) · ℓ(γ̄) = −ℓ(γ)
CAP: 
say: An additive ledger on paths, such as spectral flow, defines a state number at each point exactly when every closed loop reads zero. Then the ledger of any path is the difference of the end labels. If some loop reads nonzero, no labelling exists and the honest object is the path ledger itself. A positive ledger is also not a time order: with r on x → y and a loop N > r at y, there is a positive path back from y to x.
closed: Closed when Silence on loops gives a label, not an orientation; antisymmetry of reachability needs separate hypotheses.
why: If n exists, a loop reads n(x) − n(x) = 0. Conversely fix x₀, define n(x) = ℓ(p x ) along any path from x₀; two choices differ by a loop, so n is well defined; and p x ∗ γ ∗ p̄ y is a loop, giving ℓ(γ) = n(y) − n(x).
witness: A random connected graph with 16 edges and a 8-cycle basis: integer edge ledgers from a potential sum to zero on every basis cycle and the potential is rebuilt from a spanning tree. One unit added to one edge makes the cycle sums [1, 0, -1, 0, 0, 0, 0, -1], and the best least-squares potential leaves residual 0.784. With r = 1 and N = 3, the return path reads +2.
REF: Dirac Time v3 · Dirac Time v3 Theorem P3 · graph, exact integers

## B160 [theorem] L2 → L0
Common time is a covariant generator equivalence; projector geometry cannot set the seconds.
EQ: R † HR − iħR † Ṙ = τ̇(t)H₀ + a(t)I
SUB: ⟺ χ(t) = e −(i/ħ)∫a e −(i/ħ)H₀τ(t) χ(0) · gaps μ j − μ k = τ̇(E j − E k )
CAP: 
say: A time-dependent system runs on the clock of a fixed reference H₀ exactly when, in a stated moving frame, its generator is the reference times one positive rate plus a scalar. Every internal gap must then scale by the same rate; matching one transition proves nothing. For non-scalar H₀ the rate and the shift are unique. Rescaling H leaves every spectral projector unchanged while all gaps scale, so projector geometry alone cannot calibrate seconds.
closed: Closed when The criterion is relative to the chosen frame; without a frame any two generators can be related.
why: Substitute ψ = Rχ in iħψ̇ = Hψ and multiply by R † : iħχ̇ = (R † HR − iħR † Ṙ)χ. If the bracket is τ̇H₀ + aI, the two terms commute and integrate to (B); differentiating (B) returns (A). Equal generators cH₀ + aI = c′H₀ + a′I force c = c′, a = a′ because H₀ and I are independent.
witness: Three levels, H₀ = diag(0, 1, 3), a random frame, τ = t + 0.3 sin 2t, a = ½cos t: the lab-frame Schrödinger solution matches the propagator formula to 1.5e-11 at t = 4. Both gaps of the frame generator equal τ̇(t) at all 120 sampled times. Scaling a random H by 2.5 keeps all three projectors and multiplies both gaps by 2.5.
REF: Dirac Time v3 · Dirac Time v3 Theorem P4, Corollaries P4.1–P4.3 · ODE solve; eigenvalues

## B161 [theorem] L5 → L0
A hidden preservation shows as a finite return.
EQ: ∃t: 𝓡e t𝓛 Δ ≠ 0 ⟺ ∃j ≤ d T ² − 1: 𝓡𝓛 j Δ ≠ 0
SUB: 𝓛 = −i[H, ·] · 𝓡Δ = 0 now
CAP: 
say: Two states that give identical present readings become distinguishable later exactly when some finite derivative of their difference reaches the observed sector. The check is finite: d T ² − 1 derivatives suffice. Two qubits prepared in (|01⟩ ± i|10⟩)/√2 have identical marginals and energy, yet an exchange coupling makes them perfectly distinguishable at t = π/4g. A ZZ coupling with a nonzero memory kernel never does.
closed: Closed when A nonzero kernel is not enough; only a nonzero 𝓡𝓛 j Δ counts.
why: f(t) = 𝓡e t𝓛 Δ is analytic with Taylor coefficients 𝓡𝓛 j Δ/j!; the j = 0 term vanishes. If some coefficient is nonzero the first one dominates for small t. If the first d T ² of them vanish, Cayley–Hamilton writes every higher power of 𝓛 through them, so f ≡ 0.
witness: Exchange g = 0.3, ε = 1: the trace distance of the working qubit equals |sin 2gt| to 1e-12 at 200 times, the local energies always sum to ε, and the first nonzero order is j = 1. For H = gZ⊗Z and two diagonal correlated histories with equal marginals, no order up to 15 is nonzero and the marginals agree for all t.
REF: Dirac Time v3 · Dirac Time v3 Theorem P5, P5a · exact evolution, 4×4

## B162 [theorem] L5 → L7
Entropy produced = correlation built + heat exported.
EQ: ΔS S − Σ r β r Q r = ΔI(S:H:C) + Σ r ΔD(ρ r ‖τ r )
SUB: I = S S + S H + S C − S SHC · Q r = −ΔE r
CAP: 
say: For any unitary process on a system and finite reservoirs, the entropy produced splits exactly into the correlations created among the parts and the reservoirs’ displacement from their reference thermal states. Starting uncorrelated with thermal reservoirs, both terms on the right are nonnegative and the second law follows in integrated form. Starting correlated, the left side can go negative: correlation is spent as a resource.
closed: Closed when It is an integrated statement; it does not assert a nonnegative instantaneous rate in a finite recurrent model.
why: With τ r fixed, ΔD(ρ r ‖τ r ) = β r ΔE r − ΔS r . Unitarity keeps S SHC , so ΔI = ΔS S + ΔS H + ΔS C . Adding, the reservoir entropies cancel and what is left is ΔS S + Σβ r ΔE r .
witness: Three qubits, β H = 0.5, β C = 2, sixty random unitaries from ρ S ⊗ τ H ⊗ τ C : the identity holds to 1e-15 and the left side is never negative. From a correlated start one unitary gives -0.216 = -0.327 (correlation spent) +0.111.
REF: Dirac Time v3 · Dirac Time v3 Theorem P6, Corollary P6.1 · exact density matrices

## B163 [theorem] L5 → L7
A torus knot’s Dirac-time arcs are its eta window.
EQ: N(α) = ½|σ K (e 4πiα )| = ½|ρ(S K , χ e 4πiα )|
SUB: arc (a, b): α between ‖(ua/p ± vb/q)/2‖ · ends at roots of Δ T(p,q) (e 4πiα ) · L = (−1) a M −pq
CAP: 
say: The irreducible SU(2) representations of a torus-knot group form (p − 1)(q − 1)/2 open arcs, each covering an interval of meridian phases whose ends sit on roots of the Alexander polynomial. Over any phase, the number of arcs equals half the Levine–Tristram signature, which is the rho-invariant of a twisted Dirac-type operator on the zero-surgery. The boundary family and the bulk spectral ledger count the same thing.
closed: Closed when The link to ρ uses three cited results (Burde–de Rham–Klassen, Lin–Herald, Atiyah–Patodi–Singer) on their own hypotheses; non-torus knots need their own computation.
why: x p is central, so an irreducible representation sends it to ±I and fixes eigenvalue labels (a, b); the axis angle ϑ runs the half-trace of μ = X u Y v monotonically between cos(ϕ₁ + ϕ₂) and cos(ϕ₁ − ϕ₂), which gives the arc. At an end ω is a pq-th root of unity that is neither a p-th nor a q-th root, which are exactly the roots of Δ. The count is Herald’s signed count, and APS identifies the signature with −ρ.
witness: SU(2) matrices swept over the axis angle reproduce every arc of T(2,3), T(2,5), T(3,4), T(3,5), T(2,7) to 2×10⁻⁴; every end is an Alexander root; over 997 phases per knot the arc count equals half of |σ| from Litherland’s lattice-point formula. Trefoil: one arc, α ∈ (1/12, 5/12), σ = −2 inside.
REF: Dirac Time v3 · Dirac Time v3 Theorems 13.1–13.2; Klassen 1991, Herald 1997, APS 1975, Litherland 1979 · SU(2) sweep vs independent signature

## B164 [theorem] L2 → L7
A static magnetic zero mode cannot source its own field.
EQ: σ·πψ = 0 ⇒ Re ψ † πψ + ½∇×(ψ † σψ) = 0
SUB: Re[ψ † σ k (σ·π)ψ] = Re ψ † π k ψ + ½[∇×(ψ † σψ)] k · π = −i∇ − A
CAP: 
say: For any spinor, the Pauli current is the real part of ψ † σ k (σ·π)ψ. A zero mode of σ·π therefore carries no current: its convective part is exactly minus its spin-magnetization part. So it cannot be the source of the magnetic field that binds it: magnetostatics would give ∇×B = 0, hence B = 0, and then no square-integrable zero mode exists. Gauss’s law rules out a static electric source as well. A self-consistent candidate needs a non-static electric potential.
closed: Closed when Stationary Maxwell–Dirac solutions with E ≠ 0 exist (Esteban–Georgiev–Séré); whether any carries linked field lines is open.
why: σ k σ l = δ kl + iε klm σ m splits ψ † σ k (σ·π)ψ into ψ † π k ψ plus iε klm ψ † σ m π l ψ, whose potential part is imaginary and whose derivative part has real part ½(∇×ψ † σψ) k . If σ·πψ = 0 the left side is zero. Then ∇×B = 0 and ∇·B = 0 with B ∈ L² give B = 0, A is pure gauge, and σ·p has no L² zero mode.
witness: Symbolic Loss–Yau seed ψ = (1 + r²) −3/2 (1 + ix·σ)(1, 0): σ·πψ = 0, B = 12ψ † σψ, ψ † ψ = (1 + r²) −2 with total charge π². At (1, 0, 0) the convective current is (0, -1/4, 1/8) and the spin current (0, 1/4, -1/8). The identity also holds at random points for a generic polynomial spinor and potential.
REF: Dirac Time v3 · Dirac Time v3 Lemma 15.1, Corollary 15.2, Proposition 15.3 · sympy, exact

## B165 [measured] L3 → L7
Tilting the field into the shear trades amplification for stored stress.
EQ: G max = max t ‖e tL̃ ‖² · K = sup Re z>0 Re z ‖(z − L̃)⁻¹‖
SUB: L̃ = FLF⁻¹ in the energy norm · B ∥ = v A sin θ
CAP: 
say: A tanh shear layer with a magnetic field tilted by θ into the flow direction is Kelvin–Helmholtz unstable until the field component along the shear is large enough, then every mode is damped. Beyond that quench the layer can still amplify disturbances transiently. That transient budget, measured by the peak energy growth and by the Kreiss constant, falls steadily as the field tilts further. This is the curve an inclination-binned analysis of solar vortex lanes can test.
closed: Closed when Fixed k, two-dimensional slice: optimizing over wavenumber and 3D mechanisms gives larger transient growth. The stress reading of the commutator is an interpretation [H]; its size depends on the norm.
why: Below quench some eigenvalue has positive real part. Above it the spectral abscissa is negative, but L̃ is non-normal, so ‖e tL̃ ‖ can exceed one; G max and K measure how far. Tension from B ∥ couples the velocity and field blocks, which damps the shear-driven transient as θ grows.
witness: Rebuilt independently: hydrodynamic control σ max = 0.1863 at k = 0.441 (Michalke 0.1897 at 0.445), neutral at k = 1.01. At k = 0.45 growth is +0.0283 at 30° and -0.0007 at 32.5°. Beyond quench, θ = 35 … 90°: G max = 8.8, 5.4, 4.0, 3.3, 2.7, 2.4, 2.3; Kreiss = 1.81, 1.39, 1.26, 1.20, 1.13, 1.10, 1.09 (paper 8.8 → 2.3, 1.80 → 1.08). Meanwhile ‖[L̃, L̃ † ]‖ F rises 0.90 → 1.48 (paper 0.37 → 1.48).
REF: Suns v1.5 · Suns v1.5 §2 (SHEAR-LANE-01); nonmodal growth literature · independent discretization

## B166 [measured] L7 → L0
One ratio, λ/d = 13.96, predicts the vortex growth rates.
EQ: λ/d = 2π/(k max d) = 13.96
SUB: d = 65 km/13.96 = 4.66 km · σ max ≈ 0.19 ΔU/2d
CAP: 
say: The fastest-growing mode of a tanh shear layer fixes the ratio of wavelength to half-width with no free parameter. Feeding in only the observed peak wavelength of 65 km and the observed apparent speeds of 0.67–3.0 km/s, the classical peak growth rate predicts 0.0137–0.0612 s⁻¹. The DKIST measurement is 0.014–0.054 s⁻¹. The growth rate is never an input and no width convention enters.
closed: Closed when The ratio depends on which k max is used: 0.450 (paper), 0.4446 (Michalke) or this lane’s own value, a spread of a few percent. This checks the classical premise, not the inclination results.
why: For U = ΔU/2 tanh(y/d) the dimensionless dispersion relation depends only on kd, so the fastest mode has a fixed k max d and λ = 2πd/(k max d). Inverting the observed λ gives d; the peak rate then scales as ΔU/d.
witness: 2π/0.450 = 13.963; d = 4.655 km; predicted 0.0137–0.0612 s⁻¹ against 0.014–0.054 (2% and 13%). A 12 km layer read as 2d…4d gives λ = 41.9–83.8 km, containing 65. With this lane’s own k max = 0.441 the band is 0.0139–0.0624.
REF: Suns v1.5 · Suns v1.5 §3 (DKIST-COMPARE-02); Michalke 1964 · arithmetic and sensitivity

## B167 [measured] L2 → L7
The dynamo wave is born at an exceptional point.
EQ: κ ≈ 1.853/√δ, δ = α₀* − α₀
SUB: ∂ t A = α₀cos x B + ∂ x ²A · ∂ t B = G∂ x A + ∂ x ²B · (1/2πi)∮log(c + z)Tr R(z)dz = Σ log(c + λ)
CAP: 
say: In the minimal Parker αΩ dynamo, raising the α-effect brings two damped real modes together until they collide and leave as a complex pair: the oscillating dynamo wave is born. The collision is a genuine exceptional point: the eigenvector condition number blows up as the inverse square root of the distance to it. The individual eigenvectors are lost there, but a contour ledger of the pair stays exact straight through.
closed: Closed when The wave is born damped; this variant onsets steadily at α₀ = 12.70, so all cyclic behaviour here is subcritical and transient.
why: At a defective double eigenvalue the eigenvalues split as ±c√δ and left and right eigenvectors become orthogonal at the same rate, so κ = ‖l‖‖r‖/|l·r| ∝ δ −1/2 . The contour integral of log(c + z)Tr(z − L)⁻¹ depends only on the enclosed spectrum with multiplicity, which is analytic through the collision.
witness: α₀* = 3.871725; κ√δ = 1.842, 1.850, 1.853, 1.853 at δ = 0.2, 0.05, 0.0125, 0.003125. At the EP the contour count is 2.000000000 and the ledger matches log(3 + λ₁) + log(3 + λ₂) to 6e-13. Steady onset at α₀ = 12.696.
REF: Suns v1.5 · Suns v1.5 §5 (BH-DYNAMO-01) · independent rebuild, all four constants reproduced

## B168 [measured] L0 → L7
A constant fit to an evolving target overshoots its campaign mean.
EQ: R(E i , U fit ) ≃ (1/ΔΦ i )∫R(E i , U inst (Φ))dΦ
SUB: R ∝ E⁻¹exp(−√(E G /(E + U e ))) · E G = 986 keV
CAP: 
say: When the screening energy of a target drifts during the measurement, a constant-U e fit does not return the average. The averaging happens in yield, which depends exponentially on U e , and the lowest energies, measured last on the most altered target, carry the most leverage. The fitted value lands above the campaign mean in every evolving case, and above the endpoint for linear drift. A residual test does not flag it.
closed: Closed when The size of the bias depends on the evolution law and the acquisition order. It does not by itself explain the elevenfold ZrD₂ disagreement.
why: The fitted value solves the constant model against yields that are fluence-averages of exp(−√(E G /(E + U))); the integrand is increasing and convex in U, so the average pulls toward the high end. Because energy and fluence are correlated in the sequence, the fit also absorbs the drift into the energy dependence, which can push it past the endpoint.
witness: Eight points 6000 → 1250 eV, point i at fluence i/7. Linear rows reproduce the paper’s 415, 482, 550 to under 3 eV. linear 300 → 400: mean 350, fit 416; linear 250 → 450: mean 350, fit 483; linear 200 → 500: mean 350, fit 552; saturating, Φ₀ = 0.2: mean 427, fit 532; saturating, Φ₀ = 1.0: mean 308, fit 418. The paper’s saturating fits (607, 394) are not reproduced from the stated recipe: here the excess over the mean is +25% and +36% (paper: 28–42%), and the Φ₀ = 1 fit lies below its 500 eV endpoint.
REF: SCREEN-PROG-03 · SCREEN-PROG-03 §6.2–6.3 · synthetic campaign, least squares

## B169 [measured] L0 → L0
No counting precision separates the evolving-state parameters.
EQ: corr(U₀, ΔU) ≈ −0.99 for every precision profile
SUB: U e (Φ) = U₀ + ΔU·Φ · normalization free · Fisher information
CAP: 
say: Fit an evolving target with a starting value and a drift. Both parameters act through the same exponential, so a higher start trades almost exactly against a smaller drift. The correlation between them stays near −1 under every counting-precision profile. For uniform precision it is exactly independent of the precision. Target-state evolution cannot be recovered from a spanning yield curve; fluence has to be varied as a controlled variable.
closed: Closed when The fix is a different measurement, a two-energy interleaved ratio against controlled fluence, not a better fit.
why: The Fisher correlation depends on the precisions only through their ratios: scaling every σ i by s scales the information matrix by s⁻² and leaves the correlation unchanged. Here the U₀ and ΔU columns of the Jacobian are s i and s i Φ i , nearly collinear once the normalization column is projected out.
witness: Fisher correlation with normalization free: -0.999, -0.999, -0.999, -0.999, -0.999, -1.000 for the realistic, uniform 18%, 5%, 2%, flattened and inverted profiles (paper, Monte Carlo: −0.979 to −0.997). For uniform precision 30%, 10%, 2% and 0.1% the correlation is -0.999475 each time.
REF: SCREEN-PROG-03 · SCREEN-PROG-03 §6.4 · Fisher information

## B170 [reading] L7 → L7
Russell’s universe is the inverse-cube world.
EQ: v ∝ a⁻¹, T ∝ a² ⟺ U ∝ r⁻², F ∝ r⁻³
SUB: apsidal angle ψ = π/√(3 − p) · GR: p eff = 2 + 6GM/c²r = 3 at r = 6GM/c²
CAP: 
say: Walter Russell’s planet laws, speed falling as the inverse of distance and period growing as its square, are wrong for the solar system. They are not random: by mechanical similarity they belong together, and together they describe an inverse-cube force. In that world a nudged circular orbit never returns to its far point; it spirals. General relativity has exactly that steepness at six gravitational radii, the innermost stable circular orbit. His cosmic-pendulum wheel is, separately, the phase portrait of an oscillator.
closed: Closed when The mathematics is exact; the claim that this is what Russell saw is a reading (H). His masses, charge sign and periodic table fail.
why: If U ∝ rⁿ, scaling lengths by λ and times by τ keeps solutions when λ/τ² = λ n−1 , so τ = λ 1−n/2 and speed ∝ λ n/2 ; v ∝ a⁻¹ needs n = −2 and then T ∝ a². Linearizing Binet’s equation for force ∝ r −p about a circle gives δ″ + (3 − p)δ = 0, so ψ = π/√(3 − p), infinite at p = 3. GR’s 3Mu² term gives δ″ + (1 − 6Mu₀)δ = 0, i.e. p eff = 2 + 6M/r.
witness: Integrated Binet orbits: ψ = 3.141593 (p = 2), 4.442884 (p = 2.5), 9.9346 and 9.9347 for 0.2% and 1% nudges at p = 2.9, against π/√0.1 = 9.9346. Mercury: p eff − 2 = 1.60e-07, precession 43.0″ per century. ISCO for one solar mass: 8.9 km.
REF: What Russell Saw · What Russell Saw §§2, 5; Newton, Principia I.45 · orbit integration; symbolic scaling

## B171 [theorem] L1 → L2
The transport is normal in its own metric; its non-normality belongs to the frame.
EQ: A = P W D T P W
SUB: D T (H) = TH + HT · P W (Z) = Z − Tr(Z) W · g W (H, K) = ½ Σ H ij K ij /(w i + w j )
CAP: 
say: The four-body transport looks non-normal in the Frobenius frame. It is the free scaling TH + HT, which is self-adjoint in the kinetic metric, compressed onto trace-zero tangents by a projection that is orthogonal in that same metric. So its spectrum is real and its eigenprojectors are orthogonal with norm one; the Frobenius commutator measures the frame, not the operator.
closed: Closed when At the wall, where g W stops being a metric on the Gram tangent space.
why: g W (D T H, K) = ½Σ(tᵢ + tⱼ)H ij K ij /(wᵢ + wⱼ) is symmetric in H and K. Also g W (W, H) = ¼Tr H, so trace-zero matrices are g W -orthogonal to W and P W is the orthogonal projection onto them. Then P W D T (H) = TH + HT − 2Tr(TH)W = A(H). A compression of a self-adjoint operator by an orthogonal projection is self-adjoint, and P W D T ²P W − A² = (Q W D T P W )*(Q W D T P W ) ⪰ 0 has rank one because Q W = I − P W does.
witness: At t = (2, 1, 1.3), w = (0.5, 0.3, 0.2): ‖[A, Aᵀ]‖ F = 0.231425 in the Frobenius frame and 0 in a g W -orthonormal frame; it is 0 in both when T ∝ I or W = I/3. The hidden block has one nonzero eigenvalue, 0.8176, and four zeros.
REF: Black Hole v8.4 · §3.2, Theorem 4 · BH-LIFT-05, BH-NONNORMAL-04, BH-SPINE-09

## B172 [theorem] L3 → L5
The cover keeps a sign the Gram observer cannot see.
EQ: a G = a reg + ½ dσ₃/σ₃
SUB: complex loop: −1 in the Gram frame, +1 on the cover · real loop through the mirror: eigenline −1
CAP: 
say: Two eigenvector signs live at the wall point, in different places. A complex loop of σ₃ flips the eigenvectors in the Gram frame, through a residue ½ that comes from the singular frame, and leaves them unchanged on the cover. A real loop in (σ₃, t₃) has to pass through the mirror configurations; there the self-adjoint lift turns its eigenline half a turn, a chart-free conical sign that no loop in w₃ ≥ 0 can reach.
closed: Closed when A loop that does not encircle the wall point returns +1 in every chart.
why: On the joint condition λ − A₁₁ = σ₃p and u·v = 2σ₃²√Q p, so a G has a simple pole at σ₃ = 0 with residue p(0)/(2√Q(0)) = ½, and e −∮a = e −iπ = −1. Under A = JBJ⁻¹ the connection shifts by (u₂v₂/u·v) dσ₃/σ₃. At the wall point the linear part of B has zero diagonal, so each eigenvector puts exactly half its pairing across the fold. On the cover B is analytic and a reg holomorphic, so the same loop returns +1. A real loop in (σ₃, ε) sees −εσ z + κσ₃σ x , whose eigenvector turns half as fast as the parameter point: one turn reverses it.
witness: At t = (2, 1, 1.3), δ = 0.4, a complex loop of radius 0.02 returns -1.001 in the Gram frame and +1.000 on the cover; the folded share at the wall point is 0.500000000000. A real loop of radius 0.05 about (0, 1.3) returns -1; the same loop centred at σ₃ = 0.2 returns +1.
REF: Black Hole v8.4 · §3.3, Theorem 10 · BH-EP-SPINOR-04, BH-LIFT-05

## B173 [theorem] L7 → L2
Majorana stars fix the Jordan form of the Weyl operator; Kerr is type D.
EQ: ψ Q (z) = n(z)ᵀ Q n(z)
SUB: n(z) = (1 − z², i(1 + z²), −2z) · n·n = 0 · Q traceless complex symmetric
CAP: 
say: A Weyl tensor acts on self-dual bivectors as a traceless complex symmetric 3×3 matrix Q, and its four principal null directions are the roots of one binary quartic. How the stars coincide fixes how Q fails to diagonalise. A double star is a Jordan block, unfolded linearly when the star splits; two double stars — Kerr — are a diagonalisable degeneracy that splits quadratically.
closed: Closed when Beside a transport operator the comparison is of Jordan structure and unfolding exponents only; a Weyl tensor is not a transport operator.
why: Because n(z) is null, the trace part of Q drops out of nᵀQn, so Q ↦ ψ Q is linear from the five traceless directions to binary quartics, and it is invertible. Coincident roots are coincident eigen-null directions, and the classical table sends them to Jordan types. Splitting a double star by δ moves the quartic’s coefficients by ε ∝ δ². A Jordan block’s gap grows as √ε, linearly in δ; a diagonalisable double eigenvalue splits as ε, quadratically.
witness: In the basis diag(1, −1, 0), diag(1, 1, −2), eᵢeⱼᵀ + eⱼeᵢᵀ the map has determinant 3072. Building Q from two double stars (ψ ∝ Ψ₂z², Kerr’s Ψ₂ = −M/(r − ia cos θ)³ at M = 1, a = 0.7, three points) gives eigenvalue ratio −2 exactly and no block. Splitting stars: gap/δ → 1.300 toward II, gap/δ² → 1.000 toward D, for the configurations in the check.
REF: Black Hole v8.4 · §3.4, Proposition 11 · the correspondence is classical · BH-PETROV-06; stars-to-Q map rebuilt independently

## B174 [measured] L5 → L7
A mirror-fixed object keeps only its even readings.
EQ: ⟨K⟩ N (q⁻¹) = conj ⟨K⟩ N (q)
SUB: 4₁: (2π/N) log[⟨4₁⟩ N /(3 −1/4 N 3/2 )] → Vol(4₁) · trefoil: |F(q)| ∼ N 3/2
CAP: 
say: Replacing q by q⁻¹ mirrors a knot and conjugates its quantum invariant at a root of unity. The amphichiral figure-eight is its own mirror: its Kashaev invariant is real and grows at the rate of its hyperbolic volume. The chiral torus knots are carried to their conjugates, with signatures of opposite sign, and grow only like N 3/2 ; for 8₁₉ the constant in front repeats with period 16 in N.
closed: Closed when Readings odd under the mirror — signature, imaginary part, the handed part — vanish on a fixed object and say nothing there.
why: The mirror sends q to q⁻¹ = q̄ on the unit circle, and the invariants are polynomials in q with integer coefficients, so the mirror image is the complex conjugate. An amphichiral knot equals its mirror, so its invariant equals its own conjugate and is real. The figure-eight sum Σ|(q;q) k |² is visibly real and is dominated by its largest term, whose growth is set by the volume.
witness: At N = 800, (2π/N) log[⟨4₁⟩/(3 −1/4 N 3/2 )] = 2.029889 against Vol(4₁) = 2.029883, and |F(e 2πi/N )|/N 3/2 = 1.000012 for the trefoil, computed at 120 digits. At N = 37 the mirror series equals the conjugate of the trefoil series to 10⁻²⁰.
REF: Black Hole v8.4 · §3.6, Proposition 12 · 8₁₉ period-16 constant measured there · BH-KNOT-08, BH-KNOT-14; 4₁ and trefoil recomputed

## B175 [theorem] L3 → L7
A boundary that returns nothing is a matched load; the horizon is one.
EQ: I − S b *S b = 4(WV b )* Herm L (WV b )
SUB: Z b = L bb − L bi L ii ⁻¹L ib = W*LW · S b = (Z b − I)(Z b + I)⁻¹
CAP: 
say: Eliminate the interior of any passive operator and the boundary impedance inherits passivity, with no normality assumed. Its Cayley map is a contraction, and the deficit is exactly the interior’s dissipation pulled back to the boundary. Zero reflection is the matched load Z b = I. The membrane horizon carries a surface resistivity equal to the impedance of empty space, so in this calculus it returns nothing.
closed: Closed when No reflection is not full absorption, and an impedance says nothing about causality; the horizon reading is structural.
why: Put W = (I; −L ii ⁻¹L ib ). The interior row of LW vanishes, so LW = (Z b ; 0) and W*LW = Z b , hence Herm Z b = W*(Herm L)W ⪰ 0. Then (Z + I)*(Z + I) − (Z − I)*(Z − I) = 2(Z + Z*); multiplying on both sides by V = (Z + I)⁻¹ gives I − S*S = 4V*(Herm Z)V = 4(WV)*(Herm L)(WV).
witness: On 200 random passive samples the identity holds to 6e-15, with largest ‖S b ‖ = 0.950. The membrane value 4π/c converts to 376.7303 Ω = μ₀c; normalised, Z b = 1 gives S b = 0, while Z b = ½ and 2 give S b = ∓⅓.
REF: Black Hole v8.4 · §4.2, Proposition 13 · membrane resistivity from Damour; Thorne, Price and Macdonald · BH-SPINE-09, BH-MATCHED-12

## B176 [theorem] L5 → L7
The outside half of a Hawking pair is thermal and blind to the pair; its offset is ω/T H .
EQ: τ = log P(empty)/P(full) = ħω/k B T H
SUB: |ψ⟩ = Σ tanhⁿr/cosh r |n⟩|n⟩ · tanh r = e −ω/2T H · CHSH = 2√(1 + tanh²2r)
CAP: 
say: Trace the inside partner out of a Hawking pair and the outside mode is exactly thermal, whatever phase sits on the pair. The pair itself beats the CHSH bound at every frequency, so no locally carried record could reproduce it. For a fermion pair the outside record has an exact zero point: its log-odds of empty against full is ω/T H for every pair phase.
closed: Closed when The offset fixes only the ratio ω/T H , never an absolute scale; a bosonic mode has no “full” state.
why: Each |n⟩ out is paired with its own |n⟩ in , so tracing the partner removes every off-diagonal term and a phase e inφ cancels in |cₙ|². The parity pseudospin operators obey the spin-½ algebra; the two largest singular values of their correlation matrix are 1 and tanh 2r, so the Horodecki maximum is 2√(1 + tanh²2r) > 2. For the Dirac pair the outside occupation is C = sin²r = e −ω/T /(1 + e −ω/T ), so log[(1 − C)/C] = ω/T H .
witness: CHSH = 2.785688 at ω/T H = ½, 2.383254 at 2 and 2.000182 at 10. By partial trace of the Dirac pair, τ = ω/T H to 10⁻¹⁵ at ω/T H = 0.3, 1.7 and 5 for pair phases 0, π/3 and π.
REF: Black Hole v8.4 · §5, Proposition 14 and eq. (offset) · CHSH value from Chen et al. 2002 · BH-BELL-11, BH-OFFSET-15

## B177 [theorem] L2 → L7
The ISCO is a spectral wall: a Jordan block where gravity reaches the inverse cube.
EQ: ½V″(r₀) = (r₀ − 6)/(r₀³(r₀ − 3))
SUB: ω r ²/Ω² = 1 − 6M/r = 3 − p · p = 2 + 6M/r
CAP: 
say: Nudge a circular orbit of the Schwarzschild exterior and the wobble generator squares to −½V″ times the identity. Outside six gravitational radii its eigenvalues are an imaginary pair; inside they are a real pair, growth and decay; at the innermost stable circular orbit the generator is nonzero with square zero. Read through the Newtonian ratio ω r ²/Ω² = 3 − p, that is exactly where gravity’s effective power reaches the inverse cube.
closed: Closed when This is the orbit family’s generator, not the horizon; the horizon is a geometric fold (B179).
why: With V = (1 − 2/r)(1 + L²/r²), differentiating twice and substituting L² = r²/(r − 3) leaves the numerator r − 6. The generator M = [[0, 1], [−½V″, 0]] has M² = −½V″ I, so its eigenvalues are ±√(−½V″), and at r = 6 it is nonzero with M² = 0. With Ω = L/r², ω r ²/Ω² = ½V″ r⁴/L² = 1 − 6/r, while a Newtonian force r −p gives 3 − p.
witness: Eigenvalues ±0.02700 i at r₀ = 7 and ±0.06325 at r₀ = 5. Near r₀ = 6, ½V″ ≈ (r₀ − 6)/648, so gap/√|r₀ − 6| = 0.078567 outside and 0.078568 inside at |r₀ − 6| = 10⁻⁵, against 2/√648 = 0.078567.
REF: Black Hole v8.4 · §6.1, Proposition 15 and eq. (cube) · BH-ISCO-10, BH-ISCO-CUBE-17

## B178 [measured] L2 → L5
Climb or swap: how loops permute a family of exceptional points labels the family.
EQ: loop around the first n: (1 2)(3 4) ··· (2n−1 2n)
SUB: discriminant winding n · near-extremal Kerr: fundamental → n-th overtone
CAP: 
say: Every square-root exceptional point exchanges one pair under one loop. A family of them can connect in two ways. In the Sun’s dynamo ladder each birth point joins its own pair, so a loop around several gives separate swaps and the least-damped mode never moves. In the near-extremal Kerr cascade neighbouring points share modes, so a loop carries the fundamental up the overtones.
closed: Closed when A mode leaving the tracked window breaks the labelling; only labelled modes are counted.
why: Near a square-root exceptional point the discriminant of the colliding pair has a simple zero, so one loop exchanges that pair and winds the discriminant once. If each point joins a different pair, loops around several points commute and their product is a set of disjoint transpositions with total winding n. If neighbouring points share a mode, the product of transpositions is a cycle, and the loop climbs.
witness: The solar dynamo operator, rebuilt exactly, has birth points at α₀ = 3.8717, 5.2802, 7.1576, 9.0850, 11.0266. From α₀ = 3, loops around the first n give the swaps (1 2) … (2n−1 2n) with discriminant winding n, the same at two loop heights, inverted when reversed, and equal to the product of single-point loops, for n = 1 to 5.
REF: Black Hole v8.4 · §6.1 · Kerr cascade: Cavalcante, Richartz and Carneiro da Cunha 2025 · BH-SUNLADDER-16b, rerun

## B179 [reading] L3 → L7
A horizon’s static base and the coplanar wall share one fold normal form; only κ differs.
EQ: ds² = dX²/(4c²X) = dλ²/c²
SUB: X = λ², λ ↦ −λ an isometry · horizon: X = N, c = κ · Σ₄: X = w₃, c = 1
CAP: 
say: Written in the lapse N, the static base of a Schwarzschild exterior has a metric coefficient diverging like 1/(4κ²N); written in λ = √N it is finite and even. The coplanar wall of four-body shape space does the same with c = 1. Both are the fold normal form, the generic look of any smooth metric read through a square, so the match is structural: κ is physical, our c is a normalisation, and nothing on our side goes null.
closed: Closed when At an extremal horizon proper distance diverges logarithmically and the lapse is exponential in it: there is no fold.
why: With N = 1 − 2M/r, r = 2M/(1 − N), and h NN = (dr/dN)²/N = 4M²/(N(1 − N)⁴) ∼ 1/(4κ²N), κ = 1/(4M). In λ = √N, h λλ = 16M²/(1 − λ²)⁴: finite, even, with h λλ (0) = κ⁻². On Σ₄ along w₁ = w₂, g ww = 1/(4w(1 − w)), so w g ww → ¼ and g σσ = 1.
witness: Symbolically: N h NN → 4M² = 1/(4κ²) for Schwarzschild; for five-dimensional Tangherlini (N = 1 − 2M/r², κ = 1/√(2M)) N h NN → M/2 = 1/(4κ²) and h λλ (0) = 2M = κ⁻². All three curves in the figure start at ¼.
REF: Black Hole v8.4 · §7.3 · the doubling across the horizon follows the spacetime Penrose-inequality manuscript · BH-FOLD-PARALLEL-01, BH-ISCO-CUBE-17

## B180 [theorem] L1 → L0
Fisher information is eight times the shape kinetic energy.
EQ: F Q = 4 g(Ġ, Ġ) = 8K
SUB: K = ½ g(Ġ, Ġ) at unit moment of inertia · arccos √F = arcsin √ε
CAP: 
say: With its kinetic metric, four-body shape space is the state space of a real qutrit, ρ = G. Read that way, the quantum Fisher information of a moving configuration is eight times its shape kinetic energy, the distance to the coplanar wall is a Bures angle, and fidelity is the Gram observer: a configuration and its mirror image have fidelity exactly one.
closed: Closed when Fidelity, like every function of G, cannot tell a configuration from its mirror image; only the oriented cover can.
why: The kinetic metric is the Bures metric, and the quantum Fisher information of a curve of states is four times it (Braunstein and Caves). At unit moment of inertia the shape kinetic energy is ½|Ẋ|² minimised over rotations, which is ½g(Ġ, Ġ), so F Q = 8K. The states diag(½, ½, 0) and diag((1 − ε)/2, (1 − ε)/2, ε) commute, so √F = Σ√(pᵢqᵢ) = √(1 − ε) and arccos√(1 − ε) = arcsin√ε.
witness: On 200 random motions, F Q /g = 4 to 10⁻⁹ (SLD computed directly), and the least |Ẋ|² producing Ġ equals g to 10⁻⁹. A configuration and its reflection have the same G and opposite sign of det X.
REF: Black Hole v8.4 · §3.8 · BH-QUTRIT-18

## B181 [measured] L3 → L7
Gravity holds a flat configuration flat: ω² = 2 ∂V/∂w₃.
EQ: ω² = ∂²V/∂σ₃²|₀ = 2 ∂V/∂w₃|₀
SUB: square: U = U₀ + (2√2 − 1) w₃ + O(w₃²) · ω = √(2(2√2 − 1)) = 1.912290
CAP: 
say: Any potential built from mutual distances is a function of the Gram matrix, so through the fold it depends on σ₃ only through w₃ = σ₃²: the coplanar wall is always a transverse critical point, with stiffness twice the slope in w₃. For four equal masses Newtonian gravity stiffens toward the plane at every sampled flat configuration, while like charges push out. A thin disk held by a vertical field gives the disk’s own frequency exactly.
closed: Closed when The sign for gravity is measured on samples, not proved; at a collision the slope diverges.
why: Squared distances are linear in the entries of G, and in the fold chart G depends on σ₃ only through σ₃², so V(σ₃) is even and ∂²V/∂σ₃² = 2∂V/∂w₃ at σ₃ = 0. Since the metric is dσ₃² there, ω is a frequency. For the square at radius a with alternate heights ±h at fixed inertia, a² = ¼ − h² and w₃ = 4h², and expanding the six distances gives U = −4√2 − 2 + (8√2 − 4)h² + O(h⁴).
witness: Square: ∂U/∂w₃ = 2√2 − 1 symbolically, 1.828427 by the null lift, ω = 1.912290. On 400 random flat configurations every gravity slope is positive (smallest +2.1758) and every like-charge slope negative.
REF: Black Hole v8.4 · §3.7, eq. (stiff) · BH-QUTRIT-18; null-lift stiffness recomputed

## B182 [theorem] L5 → L7
Delay is not trapping: a slow return and no return differ only in the limit.
EQ: ẋ = 𝒫 − (κ + a)x + by, ẏ = ax − by
SUB: mean residence (1 + a/b)/κ for b > 0 · at b = 0 a share a/(κ + a) stays
CAP: 
say: A slow return and no return look identical over any finite observation. With any return rate b > 0, all of an impulse eventually leaves, after a mean residence time (1 + a/b)/κ that grows without bound as b shrinks. At b = 0 a fixed share a/(κ + a) never leaves. Storage decides how long; the return channel decides whether.
closed: Closed when This is a conditional energy model, not a simulation of a star or a black hole.
why: The Laplace transform of the outflow κx after an impulse is F̂(s)/E₀ = κ(s + b)/(s² + (κ + a + b)s + κb). At s = 0 it equals 1 for every b > 0: everything leaves. Its mean is −F̂′(0)/E₀ = (1 + a/b)/κ. At b = 0, x = E₀e −(κ+a)t and the total that leaves is κ/(κ + a).
witness: κ = a = 1: b = 0.2 gives total 1 and mean residence 6; b = 0.02 gives total 1 and mean 51; b = 0 keeps 0.5 of the impulse forever. Exact by the transform, checked symbolically.
REF: Black Hole v8.4 · §4.5 · BH-SPINE-09

## B183 [theorem] L2 → L5
Non-normality has an opposite: the energy of the anti-parallel field.
EQ: ⅛‖H² − H*²‖² F = Σ E ‖D i + A ij D j A ij *‖² F
SUB: H = D + A · H² − H*² = (D + A)² − (D − A)² = 2{D, A} · zero exactly when H² is Hermitian
CAP: 
say: The connection energy compares HH* with H*H. The other natural comparison is H² against H*², and on the same graph operator it is exactly a second edge energy with a plus sign where the first has a minus. It vanishes when the field is anti-parallel: flipped across every edge by the transport. Same carry, same proof, opposite zero.
closed: Closed when With non-unitary edges the factor A ij no longer leaves the norm; the edge sum then carries weights and orientation.
why: H* = D − A, so H² − H*² = 2(DA + AD). The diagonal blocks of {D, A} vanish because A ii = 0, and an edge block is D i A ij + A ij D j = (D i + A ij D j A ij *)A ij . A unitary factor leaves the Frobenius norm unchanged, and each edge appears twice, once per orientation, with the same norm. Squaring the factor 2 gives 4, the two orientations give 8.
witness: On 300 random graphs with blocks up to 3×3, ⅛‖H² − H*²‖² from the full matrix equals the edge sum to 6e-16 relative. On one edge with D i = D j = σ z and U = e −iθσ y , the books are 4(1 − cos 2θ) and 4(1 + cos 2θ): parallel at θ = 0, anti-parallel at θ = π/2.
REF: Connection Energy v16 · §1 eq. (4) · random graphs, full-matrix comparison

## B184 [theorem] L2 → L6
The two books are the halves of one product: a fixed budget and a signed trace form.
EQ: E⁻ + E⁺ = 2Σ i deg(i)‖D i ‖² = 2‖DA‖² · E⁻ − E⁺ = 2 Re Tr (DA)²
SUB: E⁻ = 2‖Herm(DA)‖², E⁺ = 2‖Skew(DA)‖² · normal and H² Hermitian ⇒ D i = 0 at every vertex with an edge
CAP: 
say: Put X = DA. Its Hermitian half is ½[D, A] and its skew half is ½{D, A}, so the connection energy and its opposite are twice the squared norms of the two halves. They add to a budget that does not depend on the transport at all. Their difference is the indefinite trace form Re Tr X², the same split as the gravity ledger’s positive and negative books, and its sign says which half wins.
closed: Closed when The budget is an identity of a fixed field, not a conservation law: when the field itself changes, the budget changes with it.
why: X* = A*D = −AD, so Herm X = ½(DA − AD) and Skew X = ½(DA + AD). The two halves are orthogonal in the Frobenius inner product, so their squared norms add to ‖X‖², and ‖DA‖² = Σ i,j ‖D i A ij ‖² = Σ deg(i)‖D i ‖². Re Tr X² = ‖Herm X‖² − ‖Skew X‖² for every square matrix. If both books are zero, the budget is zero.
witness: 300 random graphs: the budget holds to 9e-16 and the difference to 2e-16, each side computed separately from the full matrices. The trace form came out positive 158 times and negative 142 times: neither half is favoured.
REF: Connection Energy v16 · §2 eqs. (budget), (diff); Gravity Ledger ed. 6 Proposition 15 · random graphs, full-matrix comparison

## B185 [theorem] L1 → L0
Both books are Born sums over the transport.
EQ: E ∓ e = Σ a,b W ab (λ a ∓ μ b )², W ab = |⟨a|A ij |b⟩|²
SUB: W doubly stochastic · rank-k projector fields: E ∓ e = 2k(1 ∓ p e ), p e = Tr(PU QU*)/k
CAP: 
say: Diagonalise the two ends of an edge. The connection energy is the squared jump of the eigenvalue across the edge, weighted by the Born probability that an eigenstate carried by the transport lands in each eigenstate at the far end; the opposite is the same sum of squared sums. On fields of rank-k subspaces the two books are 2k times the improbability and the probability of the transition. Balanced books mean a zero cross-moment, not independence.
closed: Closed when For a non-unitary edge map the weights are not stochastic and the reading has no probabilistic meaning.
why: Expand ‖D i ∓ UD j U*‖² = ‖D i ‖² + ‖D j ‖² ∓ 2Tr(D i UD j U*). With the spectral sums, Tr(P a UQ b U*) = W ab , and the unit row and column sums turn the two norms into Σ W ab λ a ² and Σ W ab μ b ². For two rank-k projectors ‖P ∓ R‖² = 2k ∓ 2Tr(PR).
witness: One random edge with 3×3 blocks: the Born sums give 15.948631 and 17.719262, equal to the direct books to 1e-14. λ = (2, −1), μ = (1, 2) with W = I balance at 10 = 10 while their covariance is −¾. Two random rank-2 projectors in ℂ⁵ give p = 0.246533 and books 2k(1 ∓ p) exactly.
REF: Connection Energy v16 · §1 “The Born reading”, eqs. (born), (pborn) · random edges

## B186 [theorem] L2 → L2
The sector flip is a quarter turn, and it swaps the two halves.
EQ: ΓA = i UAU*, U = e −iπΓ/4 · Tr X² + Tr(ΓX)² = 2Tr B²
SUB: Γ² = I · A crosses the sectors (ΓAΓ = −A), B stays inside (ΓBΓ = B) · (ΓA)² = −A²
CAP: 
say: Let a sign Γ be +1 on one sector and −1 on the other. On coupling that crosses the sectors, multiplying by Γ exchanges the Hermitian and skew halves exactly, keeps the self-commutator as a matrix, and reverses the trace form. It is not a reflection: it is a unitary change of frame followed by a right-angle turn of the spectrum. What it cannot move is the coupling inside a sector, and 2Tr B² is exactly the shortfall.
closed: Closed when No single sign need exist for a family: σ z , σ x and J have no common anticommuting sign.
why: ΓA anticommutes with Γ. U = e −iπΓ/4 acts as e ∓iπ/4 on the two sectors, so UAU* multiplies the crossing blocks by e −iπ/2 and e +iπ/2 , which is −iΓA; hence ΓA = iUAU*. Then Herm(ΓA) = Γ Skew A and Skew(ΓA) = Γ Herm A, and AA* stays inside the sectors so [ΓA, (ΓA)*] = [A, A*]. Tr(AB) = 0 because a crossing block times an inside block is crossing, hence traceless.
witness: Random 4×4 with Γ = diag(1, 1, −1, −1): ΓA = iUAU*, (ΓA)² = −A², the swap of the halves, the equality of self-commutators and the defect identity all hold to 2e-15. The figure is that matrix: every eigenvalue of ΓA is i times one of A.
REF: Connection Energy v16 · §2 “The sector flip”, eqs. (defect), (quarter) · random matrices

## B187 [theorem] L5 → L3
Odd loops frustrate the opposite; the double cover holds both books as one.
EQ: ker E⁺ ≅ {X : (−1) ℓ(C) W C XW C * = X for every loop C}
SUB: E⁻ cover (S ± T) = 2E⁻(S) + 2E⁺(T) · bipartite: flipping D on one side swaps E⁻ and E⁺
CAP: 
say: The opposite book is the connection energy of the transport with every edge negated, so a loop of length ℓ picks up the sign (−1) ℓ . An even loop asks what the connection energy asks; an odd loop with trivial holonomy admits no anti-parallel field at all. On a bipartite graph a sign flip on one side swaps the two books. On the bipartite double cover, even fields feel the connection energy and odd fields feel the opposite, with no cross term.
closed: Closed when A holonomy that carries its own sign rescues an odd loop: a half-turn σ z leaves a two-dimensional set of anti-parallel fields.
why: −U ij is still invertible with (−U ij ) −1 = −U ji , so the parallel-transport argument of B137 runs unchanged with every loop holonomy multiplied by (−1) ℓ . For an odd loop with W C = I the condition is X = −X. On the cover each edge lifts twice, carrying (S i + T i ) to (S j − T j ) and the reverse; expanding the two squares, the cross terms cancel.
witness: Least opposite energy of a unit scalar field on the N-cycle: 0 for even N, 1.0000, 0.3820, 0.1981 for N = 3, 5, 7, equal to 2 − 2cos(π/N). On a triangle in Herm(2) the anti-parallel kernel has dimension 0 with trivial holonomy and 2 with holonomy iσ z . The cover identity holds to 3e-14 on a random graph.
REF: Connection Energy v16 · §3 eqs. (antikernel), (swap), (cover) · cycles, kernels, random cover

## B188 [theorem] L1 → L7
Balancing both books on an odd loop needs a third dimension; then the pentagon reaches √5.
EQ: min Σ e p e = (N/2)(1 − cos π/N) in ℂ² · 0 in ℝ³
SUB: pentagon: v i = (c, s cos 4πi/5, s sin 4πi/5), c² = 1/√5 · Σ⟨ψ|P i |ψ⟩ = √5 > 2
CAP: 
say: For rank-one projector fields, an edge has equal books exactly when the two lines are orthogonal. Around an odd cycle with trivial transport that is impossible in ℂ², whose floor is the ground state of the antiferromagnetic ring, and possible in ℝ³. On the triangle the three lines are one complete measurement, whose Born weights add to one; on the pentagon they are the Klyachko–Can–Binicioğlu–Shumovsky configuration, whose weights reach √5, above the bound 2 of any non-contextual assignment.
closed: Closed when A prescribed nontrivial transport changes the odd-cycle obstruction; the structural link to contextuality is a comparison, not one theorem with Gleason’s.
why: In ℂ² a rank-one projector is a Bloch unit vector n and p = ½(1 + n·m); around an odd ring the sum of n i ·n i+1 is least when the vectors turn by π(N−1)/N each, which gives the floor. In ℝ³ the third axis lets the vectors alternate without closing up. Orthogonality of neighbours is exactly the exclusivity the non-contextual bound 2 uses; the pentagon weights are 5c² = √5, the Lovász number of the pentagon.
witness: Numerical minimisation over rank-one fields in ℂ² reproduces the floor 0.7500 for N = 3 and 0.4775 for N = 5. The pentagon vectors have neighbour overlaps below 2e-16, total weight 2.236067977500 at ψ = (1, 0, 0), and both books equal 10.
REF: Connection Energy v16 · §3 “Balance on every edge, and the third dimension”; KCBS 2008 · minimisation; exact pentagon

## B189 [theorem] L3 → L7
One scalar edge is one reflecting step.
EQ: E⁻/E⁺ = Γ², Γ = (d i − d j )/(d i + d j ) = tanh(½ ln d i /d j )
SUB: E⁺ − E⁻ = 4d i d j · boost d i ↦ e φ d i , d j ↦ e −φ d j : Γ ↦ (Γ + tanh φ)/(1 + Γ tanh φ)
CAP: 
say: On a scalar edge the two books are (d i − d j )² and (d i + d j )². Their ratio is the square of the coefficient of a wave meeting a step between impedances d i and d j , and their difference is the transmitted part of the flux balance. A matched edge has no connection energy; a positive semidefinite field can never have more connection energy than opposite on any edge.
closed: Closed when Exchanging the ends negates Γ and leaves both books unchanged: the books do not say which end is larger.
why: (d i − d j )² + 4d i d j = (d i + d j )². With s = d i /(d i + d j ), Γ = 2s − 1 = tanh(½ log(s/(1 − s))). A boost multiplies the ratio d i /d j by e 2φ , so it adds 2φ to the rapidity and composes tanh by the addition law. For positive semidefinite blocks Tr(D i UD j U*) ≥ 0, so E⁻ ≤ E⁺.
witness: 2000 random edges: the ratio, the tanh form and the flux balance hold to 3e-14, and the boost law to 4e-16. 3000 random positive semidefinite 3×3 edges: E⁻ − E⁺ never exceeded 0e+00.
REF: Connection Energy v16 · §4 eqs. (gamma), (boost), (passive) · random edges

## B190 [theorem] L1 → L1
Every edge obeys a complementarity relation, P² + V² + L² = 1.
EQ: P e = (‖a‖² − ‖b‖²)/s, V e = (E⁺ − E⁻)/(E⁺ + E⁻), L e ² = 4(‖a‖²‖b‖² − ⟨a,b⟩²)/s²
SUB: a = D i , b = U ij (D j ), s = ‖a‖² + ‖b‖² · L e = 0 exactly when b is a real multiple of a
CAP: 
say: Read the two ends of an edge as the two paths of a which-way experiment. Then P says which end carries more, V is the normalised difference of the two books, and L is the Gram determinant of the two blocks, the concurrence of the path with the field; the three square to one. Scalar edges sit on the circle P² + V² = 1. Matrix edges fill the disc, and the depth below the circle is internal dimension.
closed: Closed when P and V are invariant under a common scaling of both ends; the relation does not fix absolute size.
why: s² = (‖a‖² − ‖b‖²)² + 4‖a‖²‖b‖², and E⁺ − E⁻ = 4⟨a, b⟩ while E⁺ + E⁻ = 2s. Dividing by s² gives P² + V² + L² = 1, with L² ≥ 0 by Cauchy–Schwarz. Read a and b as the two branches of one two-path state of norm √s: |P| is the predictability, |V| the visibility and L the concurrence, the relation of Jakob and Bergou.
witness: 2000 random edges, scalar and 3×3: P² + V² + L² = 1 to 7e-16; every scalar edge has L = 0 exactly.
REF: Connection Energy v16 · §4 eq. (duality); Jakob–Bergou 2010 · random edges

## B191 [theorem] L2 → L5
A constant is invisible to the connection energy; the opposite records it.
EQ: [H + cI, (H + cI)*] = [H, H*] · (H + cI)² − (H + cI)*² = H² − H*² + 4cA
SUB: D i = c i I + T i : E ∓ = rΣ(c i ∓ c j )² + Σ‖T i ∓ U(T j )‖² · one site: MJ + JM = (Tr M)J
CAP: 
say: Split each block into its trace and trace-free parts. Transport keeps both, so each book splits with no cross term, and a uniform constant costs nothing in the connection energy while adding 4rc² per edge to the opposite. At the level of the operator the commutator is blind to H + cI, and the opposite moves by exactly 4cA. This is why the opposite was introduced: it gives the offset a book to be written in.
closed: Closed when Centering moves the balance point: centered rank-k projectors in ℂ r balance at ρ = k/r, uncentered ones at ρ = 0. The background must be declared before balances are compared.
why: cI commutes with everything, so [H + cI, H* + cI] = [H, H*]. (H + cI)² − (H* + cI)² = H² − H*² + 2c(H − H*) = H² − H*² + 4cA. Transport preserves I and the trace, and ⟨I, T⟩ = Tr T = 0, so the cross terms vanish. For M symmetric, MJ + JM = (Tr M)J by Cayley–Hamilton, and the two squared norms add to 4‖M‖².
witness: Triangle with 2×2 blocks, c = 0.83: both operator identities and the one-site and centered-projector identities hold to 9e-16. As c sweeps −1.5 to 1.5 the connection energy stays at 33.8710 while the opposite traces a parabola.
REF: Connection Energy v16 · §5 eqs. (const), (shift), (onesite), (centered) · exact identities, random fields

## B192 [theorem] L4 → L4
The opposite has a gap exactly when every component holds an odd cycle.
EQ: ⅛‖H² − H*²‖² = dᵀQ w d ≥ λ min (Q w )‖d‖² · λ min (Q w ) = 0 ⇔ a bipartite component
SUB: Q w = Deg + A, the signless Laplacian · the edge books return every vertex norm ⇔ an odd cycle
CAP: 
say: With one number per vertex the connection energy is the Laplacian form and the opposite is the signless Laplacian form. The first needs the constants projected away before it has a gap; the second needs nothing, and its least eigenvalue is zero exactly on bipartite components. The same incidence structure decides what the edge books fix: on a graph with an odd loop they return every vertex norm, on a bipartite graph one alternating direction stays invisible.
closed: Closed when On a bipartite component the opposite has a zero mode, the alternating field, and gives no bound.
why: dᵀQd = Σ w ij (d i + d j )² is zero exactly when d alternates in sign along every edge, which a component allows only if it has no odd cycle. Adding the two books of an edge gives ‖D i ‖² + ‖D j ‖², the unsigned incidence matrix applied to the vertex norms; on a connected graph that matrix has full rank exactly when the graph has an odd cycle.
witness: 240 random connected graphs, 106 of them bipartite: λ min of the signless Laplacian is zero on every bipartite one and positive on every other, the smallest being 0.0788.
REF: Connection Energy v16 · §6 eq. (scalar); signless Laplacian (Desai–Rao, Cvetković) · random graphs

## B193 [theorem] L3 → L5
On an odd ring the two books take turns, and together they cut the worst frustration to a quarter.
EQ: min E⁻ = min w 4N(1 − cos((d − 2πw)/N)) · min E⁺: the same with d ↦ d + Nπ
SUB: worst of the lower book: 4N(1 − cos π/N) ↦ 4N(1 − cos π/2N) for odd N · max Σp k = (N/2)(1 + cos δ/N)
CAP: 
say: Put an in-plane field on a ring of N sites and turn the plane by d/N on each edge. The opposite book is the same ring with the twist shifted by Nπ. For even N that shift is whole turns and the floors coincide; for odd N it is a half turn, so whatever twist frustrates one book leaves the other nearly free.
closed: Closed when The frustration comes from the real plane: a complex rank-one field escapes a single loop entirely (B194).
why: Each edge contributes 4(1 − cos x k ) to E⁻ and 4(1 + cos x k ) = 4(1 − cos(x k + π)) to E⁺, with Σx k ≡ −d. By concavity the least total shares the twist equally among the edges. The Born total is a Rayleigh quotient of the Hermitian part of the twisted shift, whose top eigenvector is a Fourier mode with unit-modulus entries, so the bound is reached inside the ring family.
witness: Worst lower floor, one book against both: N = 3: 6.000 → 1.608; N = 5: 3.820 → 0.979; N = 7: 2.773 → 0.702; N = 4: 4.686 both ways. Direct minimisation at N = 5, d = 1.3 matches both floors to 10⁻⁶.
REF: Connection Energy v16 · §7 eqs. (ring), (ringborn) · closed form and minimisation

## B194 [theorem] L3 → L1
One loop never frustrates a complex subspace field; two incompatible loops do.
EQ: bow tie at a vertex: min E⁻ = 6 − 3√3 · sharing an edge: 4 − 2√2
SUB: holonomies σ x , σ z · ‖[P, σ x ]‖² + ‖[P, σ z ]‖² = 2(1 + n y ²) ≥ 2 for every rank-one P
CAP: 
say: A single unitary holonomy has invariant subspaces of every rank, so transporting one of them around the graph makes the connection energy vanish. Two loops frustrate only when their holonomies share no invariant subspace. With σ x and σ z on two triangles the least energies of rank-one fields in ℂ² are 6 − 3√3 at a shared vertex and 4 − 2√2 along a shared edge; make both holonomies σ z and the floor is zero again.
closed: Closed when This is distinct from the first obstruction, a holonomy that is not diagonalisable with unimodular spectrum.
why: If P is invariant under every holonomy, transport P from the base along a spanning tree; every closing edge then matches. σ x and σ z share no eigenvector, and for P = ½(I + n·σ) the two commutator norms add to 2(1 + n y ²), so no single line satisfies both loops and every field pays a positive amount.
witness: Minimisation over rank-one fields in ℂ² from 60 random starts: 0.8038475774 at the shared vertex (6 − 3√3 = 0.8038475773) and 1.1715728753 along the shared edge (4 − 2√2 = 1.1715728753); with both holonomies σ z the floor is 3e-11.
REF: Connection Energy v16 · §7 eq. (bowtie) · minimisation

## B195 [theorem] L5 → L2
The two ends of one zeta pencil are the two books.
EQ: K ρ (u) = I − uA ρ + u²(Deg − I) · K(+1) = L⁻, K(−1) = L⁺
SUB: det(I − uB ρ ) = (1 − u²) (m−n)d det K ρ (u) · ⟨D, L ∓ D⟩ = E ∓ · ζ ρ (−u) = ζ −ρ (u)
CAP: 
say: The twisted Ihara zeta of a graph has poles at u = ±1 whenever there are more edges than vertices, so the zeta itself is not the energy at either end. Its Bass pencil is: with the transport induced on End(E), the pencil at +1 is the connection-energy operator and at −1 its opposite. Replacing u by −u multiplies every prime’s holonomy by (−1) length , the parity of B187, and the double cover’s zeta is ζ(u)ζ(−u).
closed: Closed when These are graph primes, closed non-backtracking walks, not prime integers.
why: Bass’s determinant formula, proved here in finite matrices by Sylvester’s identity, gives det(I − uB) = (1 − u²) (m−n)d det K(u); it uses only ρ ji ρ ij = I. At u = ±1, K = Deg ∓ A ρ (degrees acting blockwise), and expanding ⟨D, (Deg ∓ A)D⟩ edge by edge gives Σ‖D i ∓ U ij (D j )‖². B −ρ = −B ρ .
witness: Random graphs with induced 4×4 transports: Bass’s formula holds to 2e-15, and the two ends reproduce ⅛‖[H, H*]‖² and ⅛‖H² − H*²‖² from the full H to 1e-14. On a random U(1) graph the cover zeta factors as ζ(u)ζ(−u) to 2e-16. In the figure exactly one eigenvalue, 2.8696, lies beyond 2√2, and exactly one pair of zeros leaves the circle.
REF: Connection Energy v16 · §8 eqs. (bass), (ends), (endforms), (signflip), (coverzeta) · random graphs

## B196 [theorem] L2 → L5
A zeta zero leaves the circle exactly when its prime-trace recurrence has a minimal solution.
EQ: t ℓ = c t ℓ−1 − t ℓ−2 , c = λ/√q · minimal solution ⇔ |λ| > 2√q
SUB: Pincherle: c − 1/(c − 1/(c − …)) → λ d geometrically · |c| = 2: error ~ 1/n · |c| < 2: no limit
CAP: 
say: Each eigenvalue of the twisted adjacency leaves its share of the prime counts as a three-term recurrence. Off the Ramanujan bound the recurrence has a geometrically minimal solution, and by Pincherle’s theorem its continued fraction converges to the dominant root; on the bound it creeps in like 1/n; inside it never settles. So a zero of the zeta leaves the circle |u| = 1/√q exactly when its eigenvalue’s recurrence has a minimal solution, and at the coalescence the recurrence’s companion is a nonzero nilpotent.
closed: Closed when This restates the graph Riemann hypothesis; it proves no case of any Riemann hypothesis.
why: The local factor 1 − λu + qu² has roots of product 1/q, both on |u| = 1/√q exactly when |λ| ≤ 2√q. With z = √q u the recurrence has characteristic roots z 1 z 2 = 1: real and unequal off the bound, so λ s ℓ is minimal; unimodular inside, so every solution is A cos ℓθ + B sin ℓθ. Pincherle’s theorem turns minimality into convergence. The companion’s traceless part squares to (c²/4 − 1)I.
witness: Convergent errors at n = 40: below 10⁻¹⁵ for c = 2.5, exactly 1/40 for c = 2, and oscillating by more than 1 for c = 1.5. On 60 cubic graphs, half with random U(1) twists, the continued fraction converges for exactly the eigenvalues with |λ| > 2√2, in 1200 of 1200 cases.
REF: Connection Energy v16 · §8 eqs. (circle), (primetrace), (pincherle), (companion); Pincherle, Gautschi · continued fractions on graph spectra

## B197 [theorem] L5 → L4
The triangle’s first prime keeps the cubic record that both books erase.
EQ: ζ φ (u) −1 = 1 − C₃u³ + u⁶, C₃ = 2cos3φ · e₃ = d³ − 3dt² + t³C₃
SUB: Φ = F diag(x) F* = circulant(d, te iφ , te −iφ ) · Tr Φ² fixes d, t · Ad(e iφ I) = 1, Ad(diag(e iφ , 1)) keeps C₃
CAP: 
say: The two books are quadratic. A Hermitian circulant on a triangle has its quadratic data in d and t, and its third invariant only through cos 3φ, the coefficient of the triangle’s primitive cycle. So (d, t, C₃) recover the spectrum, and two fields with the same books can carry different spectra. A scalar phase on the edges is lost to the induced transport; a noncentral rank-two transport keeps it.
closed: Closed when No prime here generates masses; the triangle supplies a coefficient, not a selection rule.
why: The circulant’s eigenvalues are d + 2t cos(φ + 2πj/3). Their power sums give Tr Φ² = 3d² + 6t² and Tr Φ³ = 3d³ + 18dt² + 6t³cos3φ, so the characteristic polynomial is (v − d)³ − 3t²(v − d) − t³C₃. The two primitive cycles of the triangle have holonomies e ±3iφ , whose factor is 1 − C₃u³ + u⁶. Ad(diag(e iφ , 1)³) has eigenvalues 1, 1, e ±3iφ .
witness: 200 random triples: the spectrum is recovered from (d, t, C₃) to 5e-14. With U = diag(e iφ , 1) on every forward edge and the field σ z at all three vertices, the books are (0, 24) for every φ tested while Tr Ad(U³) = 2 + C₃ moves.
REF: Connection Energy v16 · §8 Theorem 3, Proposition 4; Brannen’s circulant · random circulants, exact

## B198 [theorem] L7 → L5
At a good prime the Frobenius edge keeps a p ² and erases its sign; the twist count keeps it.
EQ: E⁻ p = 4p − a p ², E⁺ p = a p ² · Γ p = a p /(p + 1) = tanh(τ p /2)
SUB: U p = diag(e iθ p , e −iθ p ), a p = 2√p cos θ p · Ad(−U) = Ad(U) · N p ± = p + 1 ± a p
CAP: 
say: Put normalised Frobenius on one edge with the field √(p/2)σ x at both ends: the books are 4p − a p ² and a p ² on the budget 4p. At an odd prime they never balance, since a p ² = 2p has no integer solution. The books depend on a p ² only, because U and −U induce the same transport; the curve and its local quadratic twist are the two ends of a scalar edge whose coefficient a p /(p + 1) keeps the sign.
closed: Closed when U p is a representative of a conjugacy class, not a physical inner product or time evolution; nothing here bears on rank or on the Birch–Swinnerton-Dyer conjecture.
why: With D = √(p/2)σ x , U p DU p * = √(p/2)(cos 2θσ x + sin 2θσ y ), so ‖D ∓ UDU*‖² = 2p(1 ∓ cos 2θ), which is 4p − a p ² and a p ². Negating both Frobenius eigenvalues replaces U by −U, invisible to X ↦ UXU*. A nonsquare twist negates the character sum in the point count, so N + + N − = 2(p + 1) and the edge coefficient is a p /(p + 1).
witness: Curve 37a1, every good prime below 1000 (167 primes): a p by the Legendre sum agrees with brute-force counts, the books hold to 2e-12, no odd prime balances, and max |a p |/√p = 1.9760 < 2. The opposite wins at a share 0.1497 of these primes; the Sato–Tate value is ½ − 1/π = 0.1817.
REF: Connection Energy v16 · §9 Theorems 5–6, Proposition 7; Hasse, Sato–Tate, LMFDB 37a1 · point counts at every good prime < 1000

## B199 [theorem] L3 → L3
One wall where the trace form vanishes: the spinning key, critical damping, the ISCO.
EQ: T² = q(T)I, q = ½(‖Herm T‖² − ‖Skew T‖²) · q = 0, T ≠ 0 ⇔ a nonzero nilpotent
SUB: key: q = h² − r² · oscillator: q = ω²(ζ² − 1) · orbit: [[0, 1], [−κ², 0]] · four-body Gram chart · prime-trace companion
CAP: 
say: Every real traceless 2×2 matrix squares to a multiple of the identity, and that multiple is the trace form: positive gives a growing and a decaying mode, negative gives turning, zero with T ≠ 0 gives a Jordan block. The spinning key, the damped oscillator at critical damping, the circular orbit at the ISCO, the four-body block in its Gram chart and the companion of the prime-trace recurrence all meet the same wall. For the oscillator, the asymptotic decay rate has its single maximum exactly there.
closed: Closed when Equal books on a graph are not the wall: σ z and σ x on one edge have E⁻ = E⁺ = 4 and four distinct eigenvalues. At a finite tolerance an underdamped response can finish first.
why: For real traceless T, Cayley–Hamilton gives T² = −det(T)I = ½Tr(T²)I, and Tr T² = ‖Herm T‖² − ‖Skew T‖². For ẍ + 2ζωẋ + ω²x = 0 in energy coordinates the traceless part squares to ω²(ζ² − 1)I. The decay rate is ωζ below critical and ω(ζ − √(ζ² − 1)) above, so its maximum ω sits at ζ = 1. The critical Schur block is [[−ω, 2ω], [0, −ω]], κ = 2, the threshold of B122.
witness: α(1.01)/ω = 0.8682, down from 1 at ζ = 1. At t = π/0.6 the propagator norms are 0.0151646 for ζ = 0.8 and 0.0562309 for ζ = 1: the clock and the exponent disagree. The key with moments (3, 5, 6) has a = b = −⅓: symmetric, normal, and it still tumbles.
REF: Connection Energy v16 · §10 eqs. (qwall), (key), (osc), (rate), (finitenorm) · exact; matrix exponentials

## B200 [derived] L3 → L7
Koide’s relation is the balance of the centered books on one plane.
EQ: Q = Σm/(Σ√m)² · h²/s² = 3Q − 1 · (E⁻ W , E⁺ W ) = (2(1 − ρ K ), 2ρ K ) = (1, 1) at Q = ⅔
SUB: Z = h₁σ z + h₂σ x + sJ, Z² = (h² − s²)I · minimally passive shift: ζ = h/s, ζ² = 3Q − 1 · e₃ = √(m e m μ m τ ) free
CAP: 
say: Write the square-root masses as a democratic part s and a spread h. Koide’s Q = ⅔ is exactly h = s: a null cone, a nonzero nilpotent Z, a damped oscillator at critical damping, and a pair of centered books (1, 1) on the plane of √m and (1, 1, 1). The measured pole masses sit on it within the τ-mass uncertainty. The balance fixes the cone, not the point: the cubic invariant e₃, the triangle’s C₃, stays free.
closed: Closed when This is a conditional reformulation, not a derivation: generator, shift, resource and objective are all assumptions. Full dephasing gives ρ = ⅓ for every triple, and running masses are a different object.
why: |x|² = s² + h² and (Σx)² = 3s², so Q = (s² + h²)/3s². The weight of the democratic ray is ρ K = 1/3Q. Compress P = ψψᵀ and R = eeᵀ to their plane and center by ½I: the books are ‖P − R‖² = 2(1 − ρ) and ‖(P − ½I) + (R − ½I)‖² = 2ρ, equal at ρ = ½. Shifting Z by hI makes its top Hermitian eigenvalue zero and gives [[0, 1], [−1, −2h/s]] up to rotation.
witness: m e = 0.51099895069, m μ = 105.6583755, m τ = 1776.93 ± 0.09 MeV: Q = 0.6666644634, ρ K = 0.5000016525, centered books (0.999997, 1.000003), ζ = 0.9999967. The τ error gives σ Q = 5.08e-06, so Q sits 0.43 standard deviations from ⅔.
REF: Connection Energy v16 · §10 eqs. (koideq), (koidebooks), (koideosc), (e3); Koide 1982–83, Foot, Brannen; PDG masses · exact algebra; measured masses

## B201 [theorem] L2 → L7
Along the relaxation flow both books fall, and the total drained is the departure from normality.
EQ: dE⁻/dt = −‖[C, K]‖², dE⁺/dt = −‖CK + KC‖² · 32∫E⁻ dt = ‖K(0)‖² − Σ|λ|²
SUB: K̇ = −2[C, K], C = [K, K*] · Lax, isospectral · E⁺ → ½Σ(Im λ²)² · dE⁺ = 0 ⇔ K² normal
CAP: 
say: The author’s relaxation flow drives an operator toward normality without moving its eigenvalues. Both books are nonincreasing along it, with exact squared-norm derivatives. The connection energy drains to zero, and its time integral is Henrici’s departure from normality; the opposite falls to the part the spectrum itself keeps, ½Σ(Im λ²)².
closed: Closed when The flow leaves the graph class with unitary edges at once; it does not force E⁻ = E⁺, select a wall, or bound physical transient gain.
why: dE⁻/dt = ½Re Tr([C, K]*K̇) = −‖[C, K]‖². E⁺ = ¼(‖K²‖² − Re Tr K⁴), the flow is Lax so Tr K⁴ is fixed, and (K²)˙ = −2[C, K²]; expanding with P = KK*, Q = K*K gives −Tr(C[K², K*²]) = −‖CK + KC‖². d‖K‖²/dt = −4‖C‖², C → 0 by a Barbalat argument, and every limit point is normal with the initial spectrum.
witness: Random complex 4×4: at the start dE⁻/dt = -102.734 and dE⁺/dt = -44.851, matching the squared norms by finite difference; both books never rise over the run. ‖K(0)‖² − ‖K(∞)‖² = 1.17843268 against the Henrici departure 1.17843268, and E⁺ ends at 7.698405 = ½Σ(Im λ²)² = 7.698405.
REF: Connection Energy v16 · §2 Theorem (two monotone defects), Proposition (global existence, normal limit set, exact budget); FOFT Theorems 8.1–8.2 · ODE integration, finite differences

## B202 [theorem] L1 → L7
Both books are blind to which way an edge runs; the resolvent is not.
EQ: E ∓ (Hᵀ) = E ∓ (H)
SUB: [Hᵀ, (Hᵀ)*] = −[H, H*]ᵀ · (Hᵀ)² − (Hᵀ)*² = (H² − H*²)ᵀ · L = [[−1, 0], [0.3, −2]]: |R₂₁(0.5i)| = 0.130158, |R₁₂| = 0
CAP: 
say: Transposing an operator reverses the direction every coupling carries signal, and changes neither book: both self-commutator and opposite are transposed, so their norms are equal. The resolvent sees the difference at once: a one-way block transfers from site 1 to 2 and not back, and its transpose does the opposite. Direction is a record the books do not keep.
closed: Closed when The books are not a transfer measurement; reciprocity and its breaking are read from the resolvent or the response.
why: (Hᵀ)* = (H*)ᵀ, so [Hᵀ, (H*)ᵀ] = (H*H − HH*)ᵀ and (Hᵀ)² − ((H*)ᵀ)² = (H² − H*²)ᵀ. Transposition preserves the Frobenius norm. For lower triangular L the resolvent is lower triangular, so its (1, 2) entry is zero; Lᵀ is upper triangular.
witness: L and Lᵀ both have books (0.024525, 0.202500); |R₂₁| = 0.130158 at z = 0.5i for L, with |R₁₂| = 0, and the entries swap for Lᵀ. 100 random complex 5×5 matrices: books of H and Hᵀ agree to 10⁻¹⁰.
REF: Connection Energy v16 · §11 eq. (transpose) · exact; random matrices

## B203 [theorem] L5 → L5
The book ratios fix the route; the signs fix the endpoint.
EQ: L rec = 2Σ|r j | = 2Σ artanh √(E⁻ j /E⁺ j ) · D end = 2|Σr j |
SUB: L rec − D end = 4 min(R₊, R₋) · r j = ½ ln(E j+1 /E j ) · equality ⇔ every step has one sign
CAP: 
say: Along a chain of scalar edges the ratio of the two books on each edge fixes the size of each step but not its direction. The sizes add to the route length; the endpoint distance needs the signs, and the two differ by exactly four times the smaller of the forward and backward totals. Out by 0.4 and back by 0.4 has route 1.6 and endpoint 0.
closed: Closed when Full absolute book pairs carry more than the ratios: for positive vertices they fix the path up to the stated exchanges.
why: The edge ratio is Γ j ² = tanh²r j , so each |r j | = artanh√(E⁻/E⁺). Split the increments into positive part R₊ and negative part R₋: Σ|r| = R₊ + R₋ and |Σr| = |R₊ − R₋|, whose difference is 2 min(R₊, R₋). The signed sum is a ledger, ½ ln E m − ½ ln E₀; the route length is even under reversal and is not.
witness: Increments (0.4, 0.4, −0.3) and (0.4, −0.4, 0.3): identical book ratios on every edge, route 2.2 for both, endpoints 1.0 and 0.6, defects 1.2 and 1.6. 1000 random chains satisfy the relation to 5e-15.
REF: Connection Energy v16 · §11 eqs. (route), (routebooks); VOTKP Proposition 19.2 · exact; random chains

## B204 [theorem] L4 → L5
The boundary sets the sign of the offset: it flips when the two residuals trade places.
EQ: e τ B+x = e τ B s₀/s₁ · protected interior: τ B+x = log(s₀/s₁)
SUB: s₁ = C xx − c*C B −1 c, s₀ = 1 − C xx − c*(I − C B ) −1 c · det C B = det(I − C B )
CAP: 
say: Add one site to a block. The offset changes by the log of two Schur residuals of that site, the empty-side one over the full-side one. When the interior is protected, so its full and empty determinants are equal, the whole offset is that one ratio: the interior has no say, and the sign flips exactly when the two residuals trade places. In the Rice–Mele chain this happens every time the block grows by two sites.
closed: Closed when Without protection the interior offset τ B carries over; the identity still holds but the sign is shared.
why: The Schur complement gives det C B+x = det C B · s₁ and det(I − C B+x ) = det(I − C B ) · s₀. τ is the log of the second over the first, so τ B+x = τ B + log(s₀/s₁). A protected interior has τ B = 0.
witness: Rice–Mele (0.6, 1, 0.2) on a 60-site ring at 50 digits: e τ matches e τ B s₀/s₁ to 9e-40 for every block up to 15 sites. Every even block has τ below 10⁻³⁹, and the odd blocks give τ = -0.4787, +0.4800, -0.4801, +0.4801, … , alternating with each two sites.
REF: Connection Energy v16 · §11 eq. (boundaryflip); Offset v31 Theorem 8 · 50-digit covariance

## B205 [measured] L5 → L7
Rice–Mele and Kitaev are opposite chains for the self-dual mode.
EQ: Rice–Mele: ν = ½ in odd blocks only · Kitaev: two modes → ½ at every length
SUB: c ↦ ic reverses every pairing term: the sign-twisted transport · Nambu spectrum paired ν ↔ 1 − ν ⇒ offset 0
CAP: 
say: In the Rice–Mele chain particle number is kept, and a mode sits exactly at the self-dual point ν = ½ only in odd blocks; a small staggering tips it and the offset appears. In Kitaev’s chain part of the hopping is replaced by pairing, which the phase turn c ↦ ic reverses: the sign-twisted transport of the opposite book. There the Nambu spectrum is always paired, two modes approach ½ at every length in the topological phase, and the offset can never show.
closed: Closed when Only the doubled (Nambu) form of the Kitaev log-odds is computed here; its many-body version is open.
why: At v = 0 the Rice–Mele interval is protected by sublattice symmetry, and an odd interval has one unpaired sublattice site, which forces one mode at ½. The Kitaev Bogoliubov–de Gennes form has particle–hole symmetry built in, so its block spectrum pairs ν with 1 − ν at every length; in the topological phase each cut carries a Majorana end mode, and the two cuts give two modes at ½ up to an exponentially small splitting.
witness: Rice–Mele (0.6, 1, 0) on a 120-site ring: the nearest mode to ½ is below 10⁻¹⁵ for every odd L from 3 to 15 and 0.1579, 0.0725, 0.0367 for L = 2, 4, 6. Kitaev (μ, t, Δ) = (0.5, 1, 1): 5.4e-04 at L = 4 and 2.8e-10 at L = 14, about a factor 4 per site; at μ = 3, trivial, no mode comes within 0.44.
REF: Connection Energy v16 · §11 “The self-dual mode and its opposite”; Kitaev 2001; Rice–Mele 1982 · exact diagonalisation

## B206 [theorem] L1 → L4
Three overlaps of two subspaces, and the books see only the first.
EQ: ρ = (1/k)Σc a , F = ((1/k)Σ√c a )², D = Πc a · D 1/k ≤ F ≤ ρ
SUB: ρ − F = Var(√c a ) · Tr(P₀P₁P₂ ± ) = (1 ± i)/4 with every pairwise overlap ½
CAP: 
say: For two rank-k subspaces with squared principal cosines c a , the two books read only the mean ρ. The squared Uhlmann fidelity F and the squared Slater overlap D are further records, ordered below it, and the gap ρ − F is exactly the variance of the cosines. Even all pairwise overlaps miss the orientation of a loop: three lines with every overlap ½ can carry Bargmann invariants (1 + i)/4 or (1 − i)/4.
closed: Closed when The first k power sums Tr(PR) j fix every c a , so the hierarchy is complete at that order; the books stop at j = 1.
why: E(√c)² ≤ E(c) is the variance identity, and the geometric mean of the c a is at most the square of the arithmetic mean of their roots. Also ρ/k ≤ F because (Σ√c)² ≥ Σc, and max(0, kρ − k + 1) ≤ D ≤ ρ k by the elementary bounds on products in [0, 1]. Tr(P₀P₁P₂) = ⟨0|1⟩⟨1|2⟩⟨2|0⟩, whose phase survives conjugation.
witness: c = (1, 0) and c = (½, ½): both ρ = ½, with (F, D) = (0.25, 0.00) and (0.50, 0.25). 2000 random cosine lists obey every inequality to 1e-16. The rays (1, 0), (1, 1)/√2, (1, ±i)/√2 give Tr(P₀P₁P₂) = (1 ± i)/4 exactly.
REF: Connection Energy v16 · §11 eqs. (overlaps3), (hierarchy), (bargmann); Uhlmann, Bargmann · exact; random

## B207 [reading] L3 → L7
The doubled Schwarzschild slice reads as the two books of one scalar edge.
EQ: (1 + λ)ψ/2 = 1, (1 − λ)ψ/2 = a/ρ · λ = tanh(½ log ρ/a)
SUB: ψ = 1 + a/ρ, λ = (1 − a/ρ)/(1 + a/ρ) · ρ ↦ a²/ρ sends λ ↦ −λ · Reissner–Nordström: r₊r₋ = Q², τ₊ = −τ₋
CAP: 
say: To prove rigidity, the Penrose-inequality argument doubles the static slice with the conformal factors ((1 ± λ)/2)⁴. On the isotropic Schwarzschild slice one sheet is flat space and the other is its image under the inversion ρ ↦ a²/ρ. Read (1, λ) as a scalar edge: (1 ± λ)/2 are the half-amplitudes of its two books, λ is the tanh of half a log-ratio, and the inversion is the sign flip that swaps the books.
closed: Closed when A doubled metric is not a field on a graph: no Penrose-type inequality follows, and no identification of the geometries is made.
why: With ψ = 1 + a/ρ, (1 + λ)ψ/2 = 1 and (1 − λ)ψ/2 = a/ρ by direct substitution. λ = (ρ − a)/(ρ + a) = tanh(½ log(ρ/a)), and replacing ρ by a²/ρ negates it. With r = Qe τ , ½(r + Q²/r) = Q cosh τ, and r₊r₋ = Q² puts the two horizons at ±τ.
witness: Over log(ρ/a) ∈ [−3, 3] the two factor identities, the tanh form and the inversion hold to 1e-14; for (M, Q) = (1, 0.6), (1, 0.9), (2, 1) the horizons satisfy τ₊ + τ₋ = 0 to the same accuracy.
REF: Connection Energy v16 · §12 eq. (bml); Bunting–Masood-ul-Alam 1987 · exact
