# What each named source actually says, beside what the card says

**What this file is.** For every Atlas card whose provenance was audited: the card's own statement, the
earlier statement **quoted from the source**, and how the two relate. The class is assigned from what the
source says — never from what a card's reference field claims, and never from what a card's slogan implies.

**Classes (i)–(v)**, the vocabulary used throughout:

| class | meaning |
|---|---|
| **(i) his** | no earlier statement of *this card's object* found. A computation on a family he chose, a reading, or an identification. |
| **(ii) same formula, known** | everything the card states is in a source: same formula, same hypotheses, same equality case. |
| **(iii) known, extended** | a source states the general statement; the card adds a case, a sharper condition, a counterexample, or an interpretation the card itself enters as a reading. |
| **(iv) different object, same shape** | the bookkeeping transfers, the conclusion does not. |
| **(v) cannot tell** | evidence that conflicts, so that neither reading wins. Not "a card nobody reached" — that is a lead, and leads are labelled L. |

The Atlas's own `status (audit)` field is a **different** vocabulary (A own discovery · B rediscovery with
the source named · C cross-reference to another of his papers · D gate moved to the witness · E earlier
source named but not identified · F imported). It is quoted beside a row only where it disagrees with (i)–(v).
A card's own `closed` field outranks both: where the card says which part is borrowed, that sentence is quoted.

**Evidence tiers.** Three words, used per row, meaning exactly this:

* **V** — the sentence was read in the source's own text during this audit: primary TeX or PDF where
  obtainable, the publisher's deposited abstract where that is all there is. Quotes are verbatim.
* **M** — a swarm member read it and left the text or the script under `.ultramath/`; the locator was
  checked here against the arXiv/Crossref record and the quote sampled against the retained file.
* **L** — locator believed, not fetched. **A lead, not evidence.** Rows at L stay in a table because
  knowing where a thing is usually proved is useful, but they are not support for a class. **No row sits at L
  after this pass**: 56 have a quote (V or M) and B59 has no source to quote.

A **computation** in the class column means the card's own numbers were re-run here (sympy/numpy/mpmath);
a computation is not a source, and it does not raise a row's tier.

---

## The two that were settled before this sweep

### B6 — `S = Σ_k H(ν_k)`, entropy of a free-fermion region

**The card.** "Entropy is membership ambiguity, counted"; its `say`: *"this is established mathematics,
imported with its hypotheses."*

**The source (V).** I. Peschel, *Calculation of reduced density matrices from correlation functions*,
J. Phys. A **36** (2003) L205–L208; arXiv:cond-mat/0212631, primary TeX:

> `ρ = K exp(−Σ_k ε_k a†_k a_k)` (eq. 8) · `ζ_k = (e^{ε_k} + 1)^{−1}` (eq. 11) · `H′ = ln[(1 − C)/C]` (eq. 12)
> "Due to its form, ρ is completely determined by the M × M matrix C."

**Class (b) → in the (i)–(v) scale, (iii) with the identity one step away.** The identity `S = Σ H(ζ_k)` is
not printed by Peschel; it is a one-step deduction from eq. (8), which gives each mode the state
`(1−ζ_k)|0⟩⟨0| + ζ_k|1⟩⟨1|`. Peschel's construction is *more general* than the card: pairing
("systems with pair creation and annihilation which can be diagonalized by a Bogoliubov transformation"),
coupled oscillators, finite temperature ("the results are also valid for systems at finite temperature").
The card evaluates one functional in the number-conserving case.

**A join this close reading produced.** The exit paper's §2 defines `τ = Tr[log(I−C) − log C]`. Peschel's
eq. (12) is `H′ = ln[(1−C)/C]`; since `C` and `I−C` commute and the trace is cyclic, `τ = Tr H′` — the
offset is **the trace of Peschel's one-particle operator**, one trace apart. The empty/full probability
reading of `τ` is the author's.

**A negative result that protects a claim.** `X_A = B_C B_C*`, the quarter bound `0 ≤ X_A ≤ F_A ≤ ¼I`, the
two-sided spectrum and the census comparison appear **nowhere** in Peschel's four pages. Peschel must not be
read as the source of Thm 3.1 because both start from a correlation matrix.

### B27 — `W_diss ≳ ∫ λ̇ g λ̇ dt ≥ L²/τ`

**The card.** "Turning costs, and the geometry says how much"; its `closed`: *"The identification of g with
the transport metric of the occupied subspace is the atlas's; here g is the friction of a dragged trap."*

**The sources (V).** D. A. Sivak, G. E. Crooks, *Thermodynamic Metrics and Optimal Paths*, PRL **108** (2012)
190602, accepted manuscript §III after Eq. 13:

> "For a fixed control parameter path, the corresponding thermodynamic length is independent of the time
> interval Δt and the relative control parameter velocities en route, and places a lower bound on the excess
> work, `W_ex ≥ L²/Δt`. By the Cauchy–Schwarz inequality, this bound is only realized for a protocol with a
> constant excess power."

P. Salamon, R. S. Berry, PRL **51** (1983) 1127, abstract:

> "the dissipated availability is given by the square of the length of the corresponding curve, times a mean
> relaxation time, divided by the total time of the process."

**Class (ii).** The bound, its Cauchy–Schwarz route and its equality condition are the source's, up to
`g = ζ`, `τ = Δt`, and the excess-work-versus-dissipation identification (which needs final equilibration;
Sivak–Crooks state that condition and the card does not). What is his is the identification of `g` with the
transport metric of the occupied subspace — exactly what the card's `closed` says.

**And what is not the same:** the audit's own `4gS` speed limit is card **B208**, not B27. Read against these
papers it is (iv) different object, same shape: its `S = Tr[(C(I−C))⁻¹]` is a scalar sensitivity of the cut's
occupation covariance, not a friction tensor. B208 cites neither paper, so this is a scope note, not a
mis-citation.

---

## The 57 cards: class, source, tier

Class counts: **(i) 4 · (ii) 24 · (iii) 26 · (iv) 3 · (v) 0.**

| card | class | source named by this audit | tier |
|---|---|---|---|
| B1 | (ii) | Roy PRB 90 165139 (2014) eq. (12); Ozawa–Mera arXiv:2103.11582 Eq. (5), App. A; Peotta–Törmä Nat. Commun. 6 8944 eq. (23) | V |
| B4 | (iii) | Conway–Hardin–Sloane arXiv:math/0208004 eq. (2.2); Björck–Golub Math. Comp. 27 (1973) Thm 1 | V |
| B5 | (iii) | Gioev–Klich PRL 96 100503, arXiv:quant-ph/0504151, proof of the Theorem | M |
| B7 | (ii) | Gilmer–Livingston Proc. AMS 144 (2016) 5407 | V (earlier session) |
| B8 | (ii) | Planat arXiv:2608.16501 §2.1 eq. (2) | M |
| B9 | (ii) | Berry Proc. R. Soc. A 392 (1984) 45; Berry–Wilkinson ibid. 15; codim-3 in arXiv:0806.3529 | M |
| B10 | (ii) | Riley Quart. J. Math. Oxford 35 (1984) 191, via Jo–Kim arXiv:2601.17433 §4 | M (secondary) |
| B11 | (ii) | Zagier, *The Dilogarithm Function* (2007) Ch. I §4 eq. (9), §5 p. 17 | M |
| B13 | (ii) | Heiss J. Phys. A 45 (2012) 444016, arXiv:1210.7536 §2–3 | M |
| B14 | (ii) | Egan–Lineweaver ApJ 710 (2010) 1825, arXiv:0909.3983 | M |
| B23 | (iii) | Ye et al. PRR 6 023202 (2024) abstract; Shen–Zhen–Fu PRL 120 146402 | M (abstract) |
| B24 | (ii) | Boyd–Vandenberghe, *Convex Optimization* §3.1.5 p. 74 | M |
| B28 | (ii) | Wang–Lu–Zhang–Fu–Chen Commun. Theor. Phys. 78 (2026) 055105 eq. (24); Paris arXiv:0804.2981 | M |
| B29 | (ii) | Vassilevich Phys. Rept. 388 (2003) 279 §2, §4 (`asymptotex`, `a2gen`) | V |
| B32 | (ii) | Ozawa–Mera arXiv:2103.11582 main text + App. A | V |
| B33 | (ii) | Cayssol–Fuchs arXiv:2012.11941 eq. (162); the unnamed source is Yi et al. arXiv:2301.06090 | M |
| B34 | (iii) | Bures = Fubini–Study on pure states; Kendall 1984 (Σ₂³ isometric to S²(½)) | M (secondary) |
| B35 | (ii) | Riesz projection, arXiv:1711.02380 (rank = algebraic multiplicity); arXiv:2608.14752 §6.3 | M |
| B36 | (iv) | the Hellinger / √p isometry of Fisher–Rao onto a sphere (arXiv:2604.14500 §2) | M |
| B39 | (iv) | Snell + TIR: Orfanidis ch. 7 §7.5 eqs (7.5.3)–(7.5.4); Wikipedia, *Total internal reflection* | M |
| B40 | (iii) | Michalke 1964 (kδ = 0.4449); Miura–Pritchett 1982 (angle-dependent stabilisation) | M |
| B42 | (iii) | Oh–Hu arXiv:1706.00773 §1–2; Golub SIAM Rev. 15 (1973) 318 abstract | M |
| B45 | (ii) | Cayssol–Fuchs arXiv:2012.11941 §III.C eq. (57) | M |
| B46 | (iii) | nearest: Absil–Malick SIAM J. Optim. 22 (2012) 135 (retraction, second order); the identity in this shape is stated nowhere | M |
| B49 | (iii) | Dimofte–Garoufalidis Geom. Topol. 17 (2013) 1253 (conjecture); Garoufalidis–Yoon arXiv:2411.03801 (two-bridge proof) | V (earlier session) |
| B50 | (iii) | Yoon arXiv:2002.12576 eq. (5), Thm 3; Clark–Saito arXiv:1802.08899 Rmk 5.19–5.20 | M |
| B51 | (iii) | DLMF 18.5.1 (Chebyshev); Frohman–Klassen CMP 66 (1991) 340 (arcs from Alexander roots) | M |
| B52 | (iii) | Marché arXiv:1001.2408 p. 17 (attached segment vs disjoint circle) | M |
| B53 | (ii) | Lê arXiv:math/0407521 (2-bridge AJ); Melvin–Morton proved by Bar-Natan–Garoufalidis | M |
| B54 | (iii) | Ye et al. PRR 6 023202 (indefinite metric and its degeneration); Shen–Zhen–Fu PRL 120 146402 | M |
| B55 | (iii) | nearest: Ye et al. PRR 6 023202 §IV, §VIII A | M |
| B56 | (iii) | Bergholtz–Budich–Kunst RMP 93 015005 §II B (EP codim 2); Ye et al. Eq. (15) | M |
| B57 | (ii) | Ye et al. PRR 6 023202 §VIII C, Introduction | M |
| B59 | (i) | **none** for the rule; its two cones are Snell's critical angle and an Abbe-type floor (not fetched) | — |
| B60 | (ii) | arXiv:2311.11577 eq. (2), App. A.3 eq. (34) — **including** the three-band converse failure | V |
| B61 | (ii) | Bohr radius `a₀ = ħ/(m_e c α)`; CODATA 2022 value 5.29177210544(82)e-11 m | M |
| B62 | (iii) | Sosna arXiv:2608.08945 (partial r = 0.301, 0.106 vs 0.080 dex floor) | V (abstract) |
| B63 | (iii) | Duff arXiv:hep-th/0208093; Calabrese–Cardy J. Phys. A 42 (2009) 504005 §3 | M |
| B65 | (iii) | Embree arXiv:2209.01231 §2 (Riesz projector); pseudospectrum `‖(A−λ)⁻¹‖ ≥ 1/ε` | M |
| B67 | (ii) | Rosensteel–Troupe J. Phys. A 34 (2001) L169, arXiv:math-ph/9909031 (falling-cat connection) | M |
| B68 | (iii) | Schnyder–Ryu–Furusaki–Ludwig PRB 78 195125 §"Chiral classes", §"Winding number in 3D" | M |
| B69 | (iii) | Driscoll–Braun, *Fundamentals of Numerical Computation* §8.2; the 42-direction table is his | M |
| B70 | (iii) | Heiss arXiv:1210.7536 (square-root splitting); von Neumann–Wigner (linear) | M |
| B71 | (ii) | Ozawa–Mera Eq. (5), App. A (two-band always saturated) | V |
| B72 | (iii) | Davis–Kahan sin θ theorem (quoted from arXiv:1405.0680 Thm 1); exact singular-value list not retrieved | M |
| B75 | (iv) | tennis-racket / intermediate-axis theorem (Euler; Landau–Lifshitz §37) | M |
| B76 | (ii) | Arathoon–Ball–Kvalheim arXiv:2607.27197 (24 > 16); Maxwell's bound in Edelsbrunner et al. arXiv:2501.05315 | V (abstract) |
| B77 | (ii) | Bianchi–Kwon–Pappu–Zou arXiv:2606.10402 ("from 593 to 604") | V (abstract) |
| B83 | (iii) | Berry connection gauge law (open path: `γ~ = γ + β(t) − β(0)`); his run 2.7% → 25.8% | M |
| B84 | (iii) | first-order perturbation `E_n^(1) = ⟨n\|V\|n⟩`; skew ⇒ zero; normality criterion | M |
| B89 | (ii) | Beenakker–van Houten arXiv:cond-mat/0412664 eqs (3.15)–(3.16) | M |
| B91 | (iii) | Sylvester's 2×2 positivity criterion; the strict ordering 0.6847 < 0.7173 is his | M |
| B93 | (iii) | eta invariant (APS 1975–76); cut dependence in the non-self-adjoint case, Ponge arXiv:math/0310102 | M |
| B121 | (i) | **none** for the shape–shear decoupling; its diagonal half is the Sylvester/Kronecker spectrum | M |
| B124 | (i) | **none** for a gapped metric wall; nearest: biorthogonal QGT diverges *at* EPs | M |
| B133 | (iii) | `C_A − C_A² = BB†` from `P² = P`; `s(B) = sinθ cosθ` (CS decomposition, Hogben Fact 17-15) | M |
| B155 | (i) | **none** for the coordinate Gram; Montgomery arXiv:1402.0841 §7.1, §10 gives the round shape-sphere metric | M |

---

## The quotes, card by card

### B1 — `4 det g ≥ |Ω|²` · class (ii)

**The card.** "Curvature cannot exceed what the metric affords." Body: *"The bound is Cauchy–Schwarz on a
2×2 Gram matrix, and it inherits that hypothesis: definiteness of the pairing is what makes it hold."*

**The sources (V).** R. Roy, *Band geometry of fractional topological insulators*, PRB **90** 165139 (2014),
arXiv:1208.2055, immediately before eq. (12):

> "Applying the inequality (10) to the transformed metric of Eq. (11), we find that 2√det(g^α(k₀)) ≥
> |B^α(k₀)|. Since, the point k₀ is arbitrary, we conclude that **det(g^α(k)) ≥ |B^α(k)|²/4** for any k in
> the BZ."

T. Ozawa, B. Mera, arXiv:2103.11582v3, Eq. (5) and Appendix A:

> "√det(g) ≥ |Ω₁₂|/2 … This inequality is well known in the literature and is due to the fact that the
> quantum geometric tensor χ_ij is a positive semi-definite matrix; the inequality was first shown for the
> single-band case (r = 1) in Roy [56], and then later generalized to include multi-band cases by Peotta and
> Törmä [35]."
> (App. A) "g_ii g_jj − g_ij² ≥ Ω_ij²/4 … taking i = 1 and j = 2, we obtain det(g) ≥ |Ω₁₂|²/4" (A8)–(A9).

S. Peotta, P. Törmä, Nat. Commun. **6** 8944 (2015), arXiv:1506.02815 eq. (23):

> "In two dimensions, the positive semidefiniteness of the 2 × 2 matrix M_ij … implies that det(M) ≥ 0 or
> **det(M_R) ≥ det(M_I) = C²**."

**The sentence that decides it.** The card's own stated route is the published proof: Cauchy–Schwarz on the
two projected derivatives, which is `det Q ≥ 0` for the Gram matrix `Q = g − (i/2)Ω`.

**Scope note, found by computation and in none of the sources.** The `det` form is a **two-parameter**
statement. For a three-parameter family the summed reading is false: a random rank-3 projector in six levels
gave `4 det g = 59.607` against `Σ_{i<j} Ω_ij² = 80.135`. The pairwise form `g_ii g_jj − g_ij² ≥ Ω_ij²/4`
holds always. The card must not be read as "`det` is the invariant form of the bound".

### B4 — `R₁ sin²θ₁ = R₂ sin²θ₂` · `½‖Π₁−Π₂‖²_F = Σ sin²θ_i` · class (iii)

**The card.** "One metric, or five coincidences"; its `closed`: *"The identity on the right is a theorem;
the identification of the two squares is the open conjecture."* The card is right about which half is which.

**The sources (V).** Conway–Hardin–Sloane, *Packing lines, planes, etc.*, arXiv:math/0208004 eq. (2.2):

> "An alternative measure of distance, which we call the chordal distance, is given by
> d_c(P,Q) = √(sin²θ₁ + ⋯ + sin²θ_n)."

Björck–Golub, Math. Comp. **27** (1973) 579, Theorem 1:

> "the principal angles and principal vectors associated with this pair of subspaces are given by
> cos θ_k = σ_k(M)",  M = Q_A^H Q_B.

**The sentence that decides it.** From `σ_k = cos θ_k`: `‖Π₁−Π₂‖²_F = 2(p − Σcos²θ_k) = 2Σ sin²θ_k`, verified
to 1e-16 on random projector pairs. So the right-hand identity is "a theorem", as the card says, and older
than the Atlas. **No source found for the refraction law with the square** (`R₁ sin²θ₁ = R₂ sin²θ₂`): its
classical relative is the *first-power* Snell/Clairaut law, which is exactly the step the card isolates
("ordinary stationarity yields a first power, √R sinθ, and the square arrives at a later step").

### B5 — `Π ↦ {ν_k}` requires ∂ · class (iii)

**The card.** "Without a boundary there is no list to count"; its `closed`: *"The rhyme with boundary charge is
a reading; the count itself is computed."*

**The source (M).** Gioev–Klich, PRL **96** (2006) 100503, arXiv:quant-ph/0504151, proof of the Theorem:

> "we can make separation of variables Q = ⊗₁^d Q_j … and so PQP = ⊗₁^d T_j" · "we observe that the
> eigenvalues of PQP are of the form a_{i,1}⋯a_{i,d}" · "Since all the eigenvalues of each operator T_j are
> strictly less than one, the power series … converges"
> Theorem (3): `½ L^{d−1}S₁(L) ≤ S ≤ d L^{d−1} S₁(L)` for `Ω = [0,L]^d`.

**The sentence that decides it.** The restricted projector `1_A P 1_A`, its eigenvalues strictly inside (0,1)
and the boundary-carried scaling are the source's. His are the trivial end (no cut ⇒ every occupation is 0 or
1, which is `P² = P` and which no source bothers to print) and the boundary-charge reading, which the card
itself files as a rhyme. **Not retrieved:** the census in exactly the `(ε,1−ε)` form — that is
Leschke–Sobolev–Spitzer's line, not fetched.

### B7 — `σ_K(ω) steps ⇒ Δ_K(ω) = 0 and |ω| = 1` · class (ii)

**The card.** "Unit-circle roots are where the integer may step"; *"May, not must … no claim runs in the other
direction."*

**The source (V, earlier session).** Gilmer–Livingston, *Signature jumps and Alexander polynomials for links*,
Proc. AMS **144** (2016) 5407–5417, doi:10.1090/proc/13129:

> "The signature function σ_L(ω) can have discontinuities only at roots of Δ_L(t)."

**The sentence that decides it.** The jump-locus statement is Gilmer–Livingston's, and their Theorem 2.4 gives
the jump as `2·mult mod 4`, so a root need not produce one — the card's "may, not must" is in the source. The
card named Levine 1969 and Tristram 1969, which *define* the signature; both are now in the reference field
with this sentence.

### B8 — `λ_min(α,β) = 2π·dist((α,β),ℤ²)` · class (ii)

**The card.** "A spectral question becomes a lattice question"; its `closed`: *"The arc coordinates
(α,β) = (θ,φ)/2π are this rebuild's; the source used its own normalization."*

**The source (M).** Planat, arXiv:2608.16501 (Quantum Rep. **8**(3):88), §2.1 eq. (2) — record checked here:

> "a flat unitary line bundle with holonomies e^{2πiu} around 1 and e^{2πiv} around τ has sections
> f_{m,n} = exp[2πi((m+u)s + (n+v)t)] and eigenvalues λ_{m,n}(a) = κ²Q_τ((m,n)+a), κ = 2π"

On the unit square torus `√λ_min = 2π·dist(a,ℤ²)`, the card's printed formula. It is also one line of Fourier
analysis (`−Δ_θ` on the unit torus has eigenvalues `4π²|n+θ|²`).

**Note on provenance only.** The card's `REF` is "prior source —", its status "own discovery — nothing earlier
known to me", yet its `closed` presupposes *"the source"*. Nothing here says he took it from Planat; it says
the formula is not new and a source with a different normalisation exists. The identification of a knot
complement's *peripheral* gap with this distance is his.

### B9 — `wind = (1/2π)∮d arg Φ` · class (ii, with a computed correction)

**The card.** "Around a defect, the winding is what survives"; witness line *"stable where the spectral flow is
not · the degeneracy has codimension two"*.

**The sources (M).** Berry 1984 (Proc. R. Soc. A **392** 45), restated in arXiv:0806.3529: *"The Berry phase
γ_n = ∮_C A_n·dR is interpreted as a holonomy associated with the parallel transport along a circuit C"*;
Berry–Wilkinson, Proc. R. Soc. A **392** (1984) 15, abstract: *"'Accidental' degeneracies … can occur
generically in a family of Hamiltonians labelled by at least two parameters"*; and the correction, same later
source: *"for generic Hermitian Hamiltonian the codimension of the diabolic point is three"*.

**Computed correction (kept).** Continuity-tracked eigenvectors around a diabolic point give `Δarg = π`: the
eigenvector returns as **minus itself**, so the card's "wind" is ½ and the gauge-invariant content is
`γ = π (mod 2π)`. "An integer that detects an enclosed degeneracy" therefore needs a single-valued frame (a
determinant, a Wilson-loop eigenvector, the doubled field). The card's `closed` is true of `γ mod 2π`, not of
`Δarg Φ` itself — and the codimension is 2 for a **real** Hamiltonian or a non-Hermitian EP, 3 generically.

### B10 — `R_K(s,0) = unit · Δ_K(s²)` · class (ii)

**The card.** "Memory is stored in the moduli space."

**The source (M, secondary).** Riley, Quart. J. Math. Oxford **35** (1984) 191–208; for the statement in this
form, Jo–Kim arXiv:2601.17433 §4: *"By Riley [17], the Alexander polynomial is obtained when λ = 0 … up to a
unit multiple."* Riley's own text was **not** retrieved; this row rests on a secondary attribution and says so.

### B11 — `Vol(M) = Σ_j D(z_j)` · class (ii)

**The card.** "Volume is a sum of dilogarithms"; witness `4₁: 2D(e^{iπ/3}) = 2.02988321281930725004…`,
`Whitehead: 4D(i) = 3.66386237670887606…`; PSLQ to 70 digits. Its `closed`: *"Absence of a relation is checked
up to a coefficient bound, not proved."*

**The source (M).** Zagier, *The Dilogarithm Function* (Springer 2007), Ch. I §4 eq. (9), p. 14:

> "Vol(M) = Σ_{ν=1}^n Vol(Δ_ν) = Σ_{ν=1}^n D(z_ν)"

and §3 p. 10: *"The maximum of D is 1.0149…, attained at the point (1+i√3)/2"* — so the card's
`D(e^{iπ/3}) = 1.0149416064…` is the classical maximum, the regular ideal tetrahedron. The "field decides"
half is the Humbert–Borel–Zagier formula, §5 p. 17 (citing Zagier, Invent. Math. **83** (1986) 285 — the
card's second named source).

**Checked.** `2D(e^{iπ/3}) = (3√3/2)L(2,χ₋₃)` to 41 digits and `4D(i) = 4G = 4L(2,χ₋₄)` to 22 — two
L-values of two different imaginary quadratic fields, which is exactly why no small relation exists. His is
the certificate, and his `closed` already calls it a bound.

### B13 — `(1/2π)Δ arg(λ₁−λ₂)² = +1 per loop` · class (ii)

**The card.** "Going around swaps the pair; twice restores it."

**The source (M).** Heiss, J. Phys. A **45** (2012) 444016, arXiv:1210.7536 §2–3:

> "Encircling λ₁ or λ₂ in the λ-plane will interchange the two energy levels."
> "Repeated encircling … of an EP generates the pattern for the normalised eigenvectors
> |ψ₁⟩ → −|ψ₂⟩ → −|ψ₁⟩ → |ψ₂⟩ → |ψ₁⟩"

**Checked.** For `H(z) = [[0,1],[z,0]]`, `(λ₁−λ₂)² = 4z` winds exactly +1 per loop; the tracked eigenvalues
are swapped after one loop and restored after two — the card is exact. Heiss's *normalised eigenvectors* need
four rounds (biorthogonal normalisation at a self-orthogonal point); the eigenvalue statement needs two. The
card is stronger than the source there, and the ledger reading is his.

### B14 — `S_horizon ≫ S_matter` · class (ii)

**The card.** "The budget is written on horizons"; *"This is read as a consequence of counting channels rather
than derived from it here."* Its `closed`: *"The magnitudes are standard; reading them as a channel census is
the interpretation."*

**The source (M).** Egan–Lineweaver, ApJ **710** (2010) 1825, arXiv:0909.3983, abstract:

> "The total entropy of the observable universe is … S_obs = 3.1₋₁.₇⁺³·⁰ × 10¹⁰⁴ k. We calculate the entropy
> of the current cosmic event horizon to be S_CEH = 2.6 ± 0.3 × 10¹²² k, **dwarfing the entropy of its
> interior**, S_CEHint = 1.2₋₀.₇⁺¹·¹ × 10¹⁰³ k."

**Checked.** `2.76e122` (16 Gly), `1.94e90` (4.3e6 M☉), `≈5.1e89` (2.7255 K over 46.1 Gly): every magnitude is
the textbook value, and the ordering is the source's. Nothing in the card is his except the census reading,
which the card enters as an interpretation — so (ii), not (iii).

### B23 — `4 det g − |Ω|² < 0` · class (iii)

**The card.** "The bound breaks at any non-Hermiticity"; its family `H = [[0,1],[z,0]]`, with the biorthogonal
projector, gives `Q = (1/16z²)[[−1,−i],[−i,1]]`, `Ω ≡ 0`, `det g = −|1/16z²|²`. Its `closed` sends the
multi-band case to B91.

**The sources (M).** Ye et al., PRR **6** 023202 (2024), abstract:

> "Whereas the quantum geometry of Hermitian systems is Riemannian, introducing non-Hermiticity leads to
> pseudo-Riemannian and complex geometries, thus significantly generalizing from the quantum geometries studied
> thus far."

and Shen–Zhen–Fu, PRL **120** 146402 (2018), for the biorthogonal geometry.

**Checked.** In the card's own convention the matrix `Q` and `det g = −|1/16z²|²` reproduce to 1.2e-11, so the
family is right.

**A defect in the card.** "At **any** non-Hermiticity" is too strong. If `H = UDU†` is non-Hermitian but
**normal**, the right eigenvector is `Ue_i`, the left is `e_i†U†`, so `⟨l|r⟩ = 1` and the biorthogonal projector
`P = Ue_ie_i†U†` is an ordinary orthogonal projector: the metric stays positive semidefinite and the bound
survives. What breaks it is the **departure from normality**, which is what the drawn family has. The card's own
`closed` is careful; the SAY is not.

### B24 — `c₂ = −½Tr(RERE) = −½Σ|E_nm|²/((λ_n+η)(λ_m+η))` · class (ii)

**The card.** "The gaps cancel in the ledger"; *"once the two orderings of a pair are summed, the gaps cancel
identically in the log-determinant … the ledger keeps the products, the susceptibility keeps the gaps (B25)."*

**The source (M).** Boyd–Vandenberghe, *Convex Optimization* (CUP 2004) §3.1.5, p. 74:

> "g(t) = log det(Z + tV) = Σ log(1 + tλ_i) + log det Z … g′(t) = Σ λ_i/(1+tλ_i),
> **g″(t) = −Σ λ_i²/(1+tλ_i)²**"

**Checked.** Random 5×5 Hermitian H, E: central-difference `g″(0) = −2.8646596` and `2c₂ = −2.8646596`;
`−½Tr(RERE) = −½Σ|E_nm|²/(a_n a_m)` to 1e-15; the weights are symmetric under n↔m **exactly**.

**The sentence that decides it.** In `c₂` there is no gap to cancel: the "cancellation" is the symmetry of
`1/(a_n a_m)`, and the gap-weighted object is B25's. What is his is the bookkeeping — that the two kinds of
weights belong to two different objects. No earlier source for that contrast was found.

### B28 — `Q^SLD_ij = ¼Tr(ρL_iL_j)` · class (ii)

**The card.** "It does not need pure states"; `say`: *"the real part is the Bures–Fisher metric, the imaginary
part the Uhlmann curvature. It is still a Gram matrix, so the same bound holds."*

**The source (M).** Wang–Lu–Zhang–Fu–Chen, Commun. Theor. Phys. **78** (2026) 055105, eq. (24):

> "For mixed states ρ, the QGT is given by as (24) `Q_{αβ}(ρ) = ¼ Tr(ρ L_α L_β)`"

with eq. (25) `Ω_{αβ} = −½Im Tr(ρL_αL_β)` and eq. (8) the two-parameter metric-dominates-curvature inequality;
the real part is the standard QFIM (Paris, arXiv:0804.2981 §2). The card names Bures 1969 and Uhlmann 1976, and
its audit status already says "rediscovered — source named".

**A defect in the card, and the fix checked.** The displayed decomposition is wrong as printed. With
`F_ij := ½Tr(ρ{L_i,L_j})`,

  `¼Tr(ρL_iL_j) = ¼F_ij + (1/8)Tr(ρ[L_i,L_j])`,

not `− (i/8)Tr(ρ[L_i,L_j])`: the printed second term is **real** (the commutator trace is purely imaginary) while
the left side is complex. Verified numerically on a random three-level state and random Hermitian `L_i,L_j`:
the right-hand side of the corrected form matches to 2e-16, the printed form misses by 0.10–0.11 in both parts.
The member's proposed replacement was re-derived and confirmed here before adoption — this is exactly the kind
of "fix" that must be checked, and it holds.

### B29 — `Tr e^{−tΔ} ∼ Σ_k a_k t^{(k−d)/2}` · class (ii)

**The card.** "The coefficients meet the classical ones"; its `closed`: *"The reduction of the operator-derived
coefficients is the source's theorem; the classical coefficients are verified here."*

**The source (V).** Vassilevich, *Heat kernel expansion: user's manual*, Phys. Rept. **388** (2003) 279,
arXiv:hep-th/0306138, §2 (label `asymptotex`) and §4 (`a0gen`, `a2gen`), read in the e-print's own TeX:

> `Tr_{L²}(f exp(−tD)) ≅ Σ_{k≥0} t^{(k−n)/2} a_k(f,D)`,  `a_k(f,D) = (4π)^{−n/2} ∫_M b_k(x,x) f(x)`
> `a_0 = (4π)^{−n/2}∫tr{α₀ f}`, `α₀ = 1`;  `a_2 = (4π)^{−n/2}(1/6)∫tr{f(α₁E + α₂R)}`, `α₁ = 6α₂`, `α₂ = 1`

With `E = 0`, `n = d = 2`: `a₀ = Area/4π`, and the `t⁰` coefficient is `(1/4π)∫R/6`.

**Checked.** `h(t) = Σ_{l≥0}(2l+1)e^{−tl(l+1)}` at 40 digits: `(h − 1/t − 1/3)/t → 1/15`, next `→ 4/315`,
next `→ 1/315` — the card's `1/3 + t/15 + 4t²/315 + t³/315` is right.

**A defect in the card (recorded, not patched).** On a closed manifold only even `k` survive in
`Σ_k t^{(k−n)/2}a_k`, so in `d = 2` the `t⁰` coefficient is `a₂`, not `a₁`. The card's `a₁ = (1/4π)∫R/6` is
Vassilevich's `a₂`: its printed exponent should read `t^{k−d/2}` in the `(4πt)^{−d/2}Σa_k t^k` convention.
A convention clash, not a numerical error — the series is right.

### B32 — `|Ω| = 2√det g` · class (ii)

**The card.** "The two-band case sits hard against the bound."

**The source (V).** Ozawa–Mera, main text beside Eq. (5) and App. A:

> "√det(g) = |Ω₁₂|/2 always holds. This relation has been noticed by several earlier works [37, 65, 66]. …
> One can see that, for two-band models, the inequality is always saturated because 1 − P projects to a
> one-dimensional subspace, and thus the condition ∃c ∈ ℂ such that (1−P)|∂₁ψ₁(λ)⟩ = c(1−P)|∂₂ψ₁(λ)⟩
> always holds regardless of the details of |ψ₁(λ)⟩."

**The sentence that decides it — and the hypothesis the card gets right.** Saturation needs **two bands**,
not "one occupied band": a computation over random families gives `Ω²/(4 det g)` = 1.000000 for (2 levels,
r=1) but 0.513 / 0.531 / 0.176 for one band of a three-level model, and 0.895 / 0.883 / 0.278 for r=2 of 3.

### B33 — `C = (1/4π)∫n̂·(∂_x n̂ × ∂_y n̂)d²q` · class (ii)

**The card.** "It returns a measured topological number"; `closed`: *"The −0.99931 is the source's, on data not
reproduced here."* Its reference field said "an unnamed tomography paper".

**The sources (M).** Cayssol–Fuchs, arXiv:2012.11941 §III.D.2 eq. (162):

> "`C_n = (1/4π)∫d²k (∂d̂/∂k_x × ∂d̂/∂k_y)·d̂`, which is the wrapping number of the map k → d̂(k) between the BZ
> (torus T²) and the unit sphere S²"

— the card's equation term for term, with the discrete (plaquette) form two equations later.

**The unnamed source, identified.** Yi–Yu–Yuan–Jiao–Yang–Jiang–Zhang–Chen–Pan, arXiv:2301.06090, *Extracting
the Quantum Geometric Tensor of an Optical Raman Lattice by Bloch State Tomography*:

> "Chern number `C = ∫_BZ F_xy dq/2π = −1.00 ± 0.02` at `δ = −0.2E_r`"
> "the distribution of the vectors ⟨σ(q)⟩ … shapes a **skyrmion** structure in the momentum space"

It matches every discriminating feature the card states at once: Raman lattice, Bloch-state tomography, `⟨σ(q)⟩`
textures, `(V₀,Ω₀,δ) = (4.0,1.0,−0.2)E_r`, `C = −1`.

**And a correction.** `−0.99931` does not occur anywhere in that paper's text; the source prints `−1.00 ± 0.02`.
So the number is **his recomputation on the source's parameters**, not "the source's, on data not reproduced
here" — the card's `closed` mis-describes its own number. This is the fourth of the five unnamed sources the
Atlas listed to be identified (with B62, B76 and B77), and the first where the card mis-states its own number.

### B34 — `d_B(ψ,φ) = arccos|⟨ψ|φ⟩| = ½Θ` · class (iii)

**The card.** "A shape space carries a state-space metric"; `closed`: *"The radius-½ check is a control on the
solvable two-level case, not a verification of the four-body identification."*

**The sources (M).** Pure-state Bures = Fubini–Study: *"It is a quantum generalization of the Fisher information
metric, and is identical to the Fubini–Study metric when restricted to the pure states alone"*, with the fidelity
`√F = |⟨ψ|φ⟩|` giving "the quantum version of Wootters distance arccos(|⟨ψ|φ⟩|)". Kendall's shape sphere:
*"Kendall showed that it is isometric to the 2-sphere of radius 1/2"*, diameter π/2 (Kendall 1984).

**Checked.** Over 2000 random qubit pairs `max|arccos|⟨ψ|φ⟩| − Θ/2| = 1.0e-14`. So the equation is one classical
space under two classical names: the pure-qubit state space with the Bures metric **is** Kendall's radius-½
shape sphere. What is his is the claim that the equal-mass four-body reduction carries it — which his `closed`
correctly says the radius check does not verify.

**Scope note.** The kicker's "Bures–Wasserstein" is a different function: `√(2−2|⟨ψ|φ⟩|)`, not `arccos`.
At `|⟨ψ|φ⟩| = ½` they read 1.0000 against 1.0472. The formula on the card is the length.

### B35 — `Tr Π_blk = 2` while `‖Π_b‖` diverges · class (ii)

**The card.** "Phase crosses what amplitude cannot."

**The sources (M).** The contour integral is the Riesz projector, whose rank is the sum of the enclosed
**algebraic** multiplicities (arXiv:1711.02380 §"Riesz projection": *"m = m₁+…+m_n is the algebraic multiplicity
of µ"*), and at an EP *"the rank of the Riesz projector continues to count the algebraic multiplicity of the
isolated spectral cluster even though the number of linearly independent eigenvectors has dropped to one"*
(arXiv:2608.14752 §6.3). The divergence of the rank-one biorthogonal projectors is `1/|⟨L|R⟩|` with
`⟨L_EP|R_EP⟩ = 0` (Heiss §2; Schomerus §1).

**Checked.** `A(δ) = [[1,1],[δ,1]]`, contour `|z−1| = ½`: `Tr Π = 2.000000000000`, `‖Π‖ = 1.0000` for
δ = 1e-2…1e-10, while `cond(V) = δ^{−1/2}`. Both halves of the card are the classical dichotomy; what is his is
the reading of that projector as the memory that survives along the syzygies.

### B36 — `ds² = dw₃²/(4w₃) = dσ₃²` · class (iv)

**The card.** "One fold, read three ways"; `σ₃ = sign(det X)√w₃`.

**The source (M).** Under `w = σ²`, `Σdw_i²/(4w_i) = Σdσ_i²` exactly (sympy residual 0). This is the classical
Hellinger / square-root embedding that turns the Fisher–Rao (commuting Bures) metric into the round metric:
*"φ(p)_i = √p_i isometrically embeds the simplex into the positive orthant of the unit sphere, transforming the
Fisher metric into the standard spherical metric so that geodesics on the simplex become great circle arcs"*
(arXiv:2604.14500 §2; the same statement on the Wikipedia *Bures metric* page).

**Class (iv).** The identity is the classical √p isometry on **probability distributions**; the card's object is
the transport metric of four-body shape space. The same fold removes the coordinate pole in both, but the result
does not transfer. His: the identification of three failures (metric pole, apparent curvature pole, Jordan block)
as that one fold, and the reading of `σ₃ = sign(det X)√w₃` — the two sheets of the square root **are** the
handedness. That leg (Gram space is a 2:1 branched cover of the oriented configurations, branched at the planar
ones) was proved here, not retrieved.

### B39 — `θ_crit = arcsin√(1/κ)`, `θ₂ = π/2 + i arccosh(√κ sinθ₁)` · class (iv)

**The card.** "Past the critical angle nothing gets through."

**The source (M).** Snell plus total internal reflection: `n sinθ_c = n′` (Orfanidis, *Electromagnetic Waves and
Antennas* ch. 7 §7.5, eq. 7.5.3), `k_z² = n²k₀²(sin²θ_c − sin²θ)` (7.5.4), *"But, if θ exceeds θ_c, the incident
wave cannot be refracted and gets completely reflected back into the denser medium"*, and the evanescent wave
falling off exponentially (Wikipedia, *Total internal reflection*).

**Class (iv).** With `κ = (n₁/n₂)²` the card's `sin²θ₂ = κ sin²θ₁` **is** Snell, `θ_crit` is the textbook critical
angle, and `θ₂ = π/2 + iψ` gives `ψ = arccosh(√κ sinθ₁)` exactly. What is different is the object: a
stiffness/inertia ratio `R₁/R₂` of a graded elastic medium and an inertial path, not two dielectrics. His: the
turning-point reading ("returned whole") and the quoted numbers.

### B40 — `λ/d = 13.96` and a quench between 30° and 32.5° · class (iii)

**The card.** "A prediction placed on the resolution floor"; `closed`: *"Two-dimensional slice at one wavenumber;
the quench angle moves with v_A."*

**The sources (M).** Michalke 1964: the most amplified mode of the tanh shear layer is `kδ = 0.4449`, i.e.
`λ ≈ 14δ` (hal-01023344 §1 and Fig. 1; the 0.4457 variant in a NovaSolver note). Miura–Pritchett 1982 and the
later literature: field-aligned tension stabilises the sheet, and the criterion becomes angle-dependent —
*"a small perpendicular component of the wavevector is enough to allow the development of the KHi"*.

**A finding about the constant.** The card's own numbers give `kd = 2π/13.963 = 0.4500`, which is Michalke's
0.4449 to **1.1%** — the size of its own k-step. So `13.96` is the classical mode-selection number of the
hyperbolic-tangent shear layer recomputed, not a new prediction. What is his is the inversion of an observed
65 km wavelength into a lane width of 9–19 km *below the instrument's resolution*, and the 30–32.5° window,
which the card itself calls untested.

### B42 — `t_(k) < λ_k < t_(k+1) ⇒ σ(A) ⊂ ℝ` · class (iii)

**The card.** "Interlacing keeps the interior real"; its body: *"The eigenvalue block is twice a rank-one
modification of a diagonal matrix; its nonzero eigenvalues solve Σ g_i t_i/(t_i − λ) = 1"*, and *"the
operator is plainly non-normal"*.

**The source (M).** H. Oh, Z. Hu, arXiv:1706.00773 §2:

> "In rank-1 modification, μ_i are always positive, and f is monotonically increasing on each sub-interval
> (λ_i, λ_i+1). Therefor [sic] only one root exists in the range of [λ_i, λ_i+1]."

Golub, SIAM Rev. **15** (1973) 318, abstract (Crossref): *"determining the eigenvalues of a matrix which is
modified by a matrix of rank one"*.

**The sentence that decides it, and the exact similarity (verified here in sympy).** The classical theorem is
about a symmetric rank-one update; the card's `A = 2(diag t − g tᵀ)` is not symmetric (its commutator norm is
142 in one run). With `s_i = √(g_i/t_i)`:

  `S⁻¹ A S = 2(diag t − w wᵀ)`,  `w_i = √(g_i t_i)`,  `S = diag s_i`,

verified as an identity in the symbols `t_i, g_i` — so the non-normal block is *similar* to a real symmetric
rank-one **downdate**, and realness needs no self-adjointness. The extension is thin and the theorem does the
work; what is his is the consequence drawn — that defectiveness is confined to the boundary divisor, so the
interior is safe to compute in.

### B45 — `Σ_b F_b = 0` exactly · class (ii)

**The card.** "Curvature over a provably flat connection"; `closed`: *"The source's amplitude `A = −5√2/16`
belongs to its own family; here the family is a spin-1 in a field."*

**The source (M).** Cayssol–Fuchs, arXiv:2012.11941 §III.C, after eq. (56):

> "A consequence of Eq. (56) is that the sum over all bands of the Berry curvature at a given k point vanishes:
> `Σ_n F_ij^n(k) = 0`" (57)

with eqs. (161)–(162) giving the projection form "with no explicit mention of spinors". The card's own "Why it
holds" (`Σ_b P_b = 1`, so the curvatures of a complete set sum to that of the flat ambient connection) is the
review's derivation.

**Checked.** Spin-1 in a field: `F = (−sinθ, 0, +sinθ)` and the sum 0 **symbolically**, `P_b² = P_b`,
`P_b† = P_b`; so the card's witness is exact, not numerical, and `−2, 0, +2` follow from `∫sinθ dθdφ = 4π`.

**One provenance gap left inside the card.** `−5√2/16` is attributed to "the source" while the reference field
says "prior source —". It is not the spin-1 amplitude (that is `±sinθ`), it is not in the review, and it was not
found anywhere; the source of that number is unidentified.

### B46 — `(Π + hV)² − (Π + hV) = h²V²` · class (iii)

**The card.** "The failure to close is the mechanism"; `V` tangent, `V = ΠV(1−Π) + (1−Π)VΠ`.

**The nearest classical statement (M).** Absil–Malick, SIAM J. Optim. **22** (2012) 135, abstract (Crossref):

> "the operation consisting of taking a tangent step in the embedding Euclidean space followed by a
> projection onto the submanifold, is a retraction. … we give a sufficient condition on the admissible
> directions for the generated retraction to be second order."

**Checked here, exactly.** `ΠV + VΠ = V` for tangent `V` (4e-16), so the defect is `h²V²`
(`‖(Π+hV)²−(Π+hV)−h²V²‖ ≤ 6e-16` at h = 1e-1, 1e-3, 1e-5). And the defect is **not** the second fundamental
form: the geodesic through `Π` with velocity `V` is `γ(s) = e^{s[V,Π]} Π e^{−s[V,Π]}`, whose acceleration is
`II(V,V) = 2VΠV − ΠV² − V²Π`, purely normal and **traceless** (trace 0.0 here; the Grassmannian is minimal),
matched against a five-point difference to 1.6e-6 — while `V²` is block diagonal and not traceless.

**Class (iii).** The identity is two lines and the phenomenon it names — a tangent step failing only at second
order — is in the retraction literature. What the source does not have is the identity in this shape, the
observation that the residue is not the second fundamental form, and the reading that this residue *is* the
feedback generating obstruction, refraction and non-normal response. Known, plus his: (iii).

### B49 — `det Hess(potential) = adjoint torsion` · class (iii)

**The card.** "One locus, three names"; its `say`: *"The identity is a standing conjecture, checked numerically
far into the knot tables and proved for the two-bridge family computed on here, so it is cited as input rather
than claimed."*

**The sources (V, earlier session).**
* The conjecture: Dimofte–Garoufalidis, *The quantum content of the gluing equations*, Geom. Topol. **17**
  (2013) 1253–1315, doi:10.2140/gt.2013.17.1253.
* Ohtsuki–Takata, Geom. Topol. **19** (2015) 853–952, doi:10.2140/gt.2015.19.853.
* The two-bridge proof: Garoufalidis–Yoon, arXiv:2411.03801, abstract: *"conjectured that it equals to the
  adjoint Reidemeister torsion. We prove this conjecture for hyperbolic 2-bridge knots…"*

**The sentence that decides it.** The identity is DG's conjecture and the two-bridge case is **theirs, not
his** — the card's "proved for the two-bridge family computed on here" needs that attribution to read
correctly. His is the one-locus-three-names framing. *This row also carries a correction: the earlier pass had
put the DOI of DG's "Quantum modularity and complex Chern–Simons theory" here, chosen by surname-and-keyword
matching; that paper contains no Reidemeister torsion.*

### B50 — `τ = 2/√((t+1/t+1)(t+1/t−3))` · class (iii)

**The card.** "Which factor stops the arc sets the class."

**The sources (M).** Yoon, arXiv:2002.12576 eq. (5) p. 7 (I re-fetched the PDF and found it at the line
cited):

> `R(m,u) = S_{n+1}(z) − (u² − (u+1)(m² + m⁻² − 3))S_n(z)`

Clark–Saito, arXiv:1802.08899 Remark 5.19 (quoting Klassen 1991): *"it consists of m/2 circles if m is even,
and ⌊m/2⌋ circles and a single open arc if m is odd."*

**Checked, exactly.** With `M = t + 1/t`: for the figure-eight `disc_u R = (M−3)(M+1)`, so `τ = 2/√(disc_u R)`
— the card's denominator **is** the Riley discriminant, and its two "mechanisms" are its two roots (`M = 3`
gives `t = φ^{±2}`, off the circle; `M = −1` gives `t = e^{±2πi/3}` on it, with `u = −2` a double root — the
card's cyclotomic pole, meridian of order 3). For the trefoil `disc ≡ 1` and `R(u=0)=0` gives `M = 1`, the
Alexander root `e^{iπ/3}`. The abelian locus is at `M_red = 2 − 1/n`, reachable on the circle iff `n ≥ 1` —
Klassen's odd/even split.

**Where it stays (iii):** the card's `2/√disc` is not the normalisation of Yoon's Thm 3 torsion
(`τ_λ = −(2n+1)S_n² + 2nS_nS_{n−1} − 2((n−1)S_n + nS_{n−1})/((z+2)(S_n − S_{n−1}))`, no square root). The
factorisation is verified; equality with a torsion is not.

### B51 — `at⁴+bt³+ct²+bt+a ↦ au²+bu+(c−2a)`, `u = t+1/t` · class (iii)

**The card.** "The whole classification is one comparison."

**The sources (M).** DLMF **18.5.1** (`x = cosθ = ½(z+z⁻¹)`, `T_n(x) = cos nθ`) and Frohman–Klassen,
Comment. Math. Helv. **66** (1991) 340, as summarised in Klassen's own publication list: *"those reducible
representations … which correspond to simple roots of the Alexander polynomial can be deformed to arcs of
irreducible representations in SU(2)."*

**Checked.** `p/t² = a(u²−2) + bu + c`, and `u ∈ [−2,2] ∩ ℝ ⟺ |t| = 1`; the card's margin condition
`|b| ≤ 2|a|` is the degree-2 case, which is exactly the 4₁/3₁ separation (3 vs 1).

### B52 — `class ⟺ an arc end on β = 0` · class (iii)

**The card.** "The endpoint decides, not the size."

**The source (M).** Marché, arXiv:1001.2408 p. 17: *"the moduli space of the trefoil knot is a segment
(abelian representations) with another segment attached to it … the figure eight knot … the moduli space is
the union of a segment (abelian representations) and a circle (irreducible representations)."*

Attached segment versus disjoint circle **is** "class ⟺ an end on β = 0". **Not retrieved:** the peripheral
gap statistic `2π·dist((α,β),ℤ²)` and the unnamed "gap overlap" source the card's REF refers to — that source
is still unidentified.

### B53 — `J_N → 1/Δ_K` (Melvin–Morton) and `A(L,M)` (AJ) · class (ii)

**The card.** "Two curves, one source."

**The sources (M).** Lê, arXiv:math/0407521, abstract and §2.3:

> "We establish for a large class of 2-bridge knots the AJ conjecture (of Garoufalidis) that relates the
> colored Jones polynomial and the A-polynomial"
> "The Melvin-Morton conjecture [MM], proved by Bar-Natan and Garoufalidis [BG], showed that ĥ(z) := Ĵ_K(n) is
> the inverse of the Alexander polynomial".

**A citation fix.** The card names Garoufalidis–Lê, Geom. Topol. **9** (2005) 1253, which proves
**q-holonomicity**, not the two-bridge AJ case. The paper that proves that case is Lê, arXiv:math/0407521
(wider class: Lê–Tran arXiv:1111.5258). The card's phrase "proved for many two-bridge knots" is right; the
reference is the thing to correct.

### B54 — `4 det g = |Ω|² · det g = 0 · coalescence` · class (iii)

**The card.** "Three ways for the bound to fail, and they are nested"; *"the licence lapses first, the metric goes
next, the spectrum last"*; its `closed`: *"The nesting of the first two is forced; where the exceptional points sit
depends on the family."*

**The sources (M).** Each of the three objects is known: the indefinite (pseudo-Riemannian, complex) non-Hermitian
metric — Ye et al. PRR **6** 023202, abstract; its degeneration — same paper, *"the metric in non-Hermitian phases
degenerates in such a way that it effectively reduces the dimensionality of the quantum geometry by one"*;
coalescence — Shen–Zhen–Fu, PRL **120** 146402.

**The sentence that decides it — the card supplies it.** "The nesting of the first two is forced", and it is: from
`det g < 0` comes `4 det g < 0 ≤ |Ω|²`. So the inclusion is elementary and the card says so. What is his is the
**ordering** in the drawn family (licence wall → determinant zero → exceptional point, with no EP in the family
drawn) — a numerical fact about that family, which the card also says.

### B55 — `det g = (1/16)Re(1/s)[Re(1/s) − k²Re(1/s²)]`, `s = k² + (m+iγ)²` · class (iii)

**The card.** "Where the geometry fails is a wall of its own"; its `closed`: *"det g > 0 certifies nothing by
itself: in the core both eigenvalues of g are negative."*

**The object, identified and checked (M + computation).** `g_ij = ½Re Tr(∂_iΠ∂_jΠ)` with the oblique band
projector `Π = |u_R⟩⟨u_L|/⟨u_L|u_R⟩` of `H = d·σ`, `d = (k_x,k_y,m+iγ)`, reproduces the card's closed form to
7 digits at four radii with no free constant, and the eigenvalue signs give exactly the card's census
(−,−), (−,+), (+,+), (−,+).

**The nearest source (M).** Ye–Vleeshouwers–Heatley–Gritsev–Morais Smith, PRR **6** 023202 (2024), §VIII A:
*"NH QMT's significantly increase the scope of possible QMT's from Riemannian to pseudo-Riemannian (with
mixed positive and negative signatures)"*; §IV: *"negative diagonal QMT components … not possible for any
Hermitian system"*.

**Why (iii) rather than (i).** The source has indefinite metrics and puts its degenerate loci at phase
transitions; it never writes `det g` in closed form, never exhibits an **EP-free** family, and never counts
signatures. In this family `Im s = 2mγ = 0.7 ≠ 0` makes an EP impossible while `det g` still vanishes on
three circles — the separation of the geometric wall from the spectrum, which is the card's whole claim, is
his and is checked (three radii 0.735162 / 0.936750 / 1.526875, min|s| = 0.7000 = 2mγ). Class (iii): the
phenomenon is the source's, the closed form, the EP-free family and the census are his additions to it.

### B56 — `det g = 0: one real equation · coalescence: two` · class (iii)

**The card.** "A curve and a point do not meet"; its `closed`: touched, not crossed.

**The sources (M).** Bergholtz–Budich–Kunst, RMP **93** 015005 (2021), §II B (arXiv:1912.10048): *"in the
absence of symmetries EPs have codimension 2 … and thus generically appear at isolated points in 2D NH band
structures"*; Ye et al. Eq. (15): *"it holds that g_μμ ⩾ 0 … the quantum geometry of Hermitian Hamiltonians is
necessarily Riemannian."*

**The sentence that decides it.** Codimension 2 and semidefiniteness are the sources'; the comparison (one
real equation cuts a curve, coalescence needs two, so they generically miss) and the corollary that only an
indefinite form gives a two-sided wall are his. His grid numbers (130 sign changes, smallest discriminant
2.75) were not re-run; the structure they scan was.

### B57 — `g(t,t) = 0` while `∂_tΠ ≠ 0` · class (ii)

**The card.** "Zero length, and still moving."

**The source (M).** Ye et al. PRR **6** 023202, §VIII C: *"pseudo-Riemannian metrics generally have negative
QMT components after diagonalizing, leading to nontrivial trajectories which traverse zero metric distance"*;
Introduction: *"there exists a particular choice of parameters for which the associated QMT component is equal
to zero … we can apply a perturbation along this direction … without exciting the system."*

**Checked.** At `|k| = 0.93675` the tangential direction has `g(t,t) = 1e-15` while `½‖∂_{|k|}Π‖² = 5/14` and
`‖Π−Π†‖ = 1.3628`. Nothing of the formula is left over; the residue is taxonomic (a null stratum distinct
from folds and from EPs) plus the witness.

### B59 — `goal scope ≠ admissible continuation` · class (i)

**The card.** "Two cones, deliberately not identified"; the card itself grades the rule *"a rule of the atlas,
as a reading"*.

**No source found** for the rule, and there is nothing for it to be a rediscovery of. Its two exemplar cones
are classical optics — `|θ| < arcsin√(1/κ)` is Snell's critical angle, `sin²θ ≥ ε` an Abbe-type floor — neither
fetched. **Checked:** at κ = 4, ε = sin²10°, over whole degrees −89…89, the transmission cone has 61
directions and the resolvability cone 160; both 42, transmission only 19, resolvable only 118 — the card's
three numbers.

### B60 — `k(n−k) = 1 ⇒ |Ω|² = 4 det g (converse false)` · class (ii)

**The card.** "Saturation flags a hidden rank-one structure."

**The source (V).** *Quantum geometric bound and ideal condition for Euler band topology*, arXiv:2311.11577,
eq. (2) and App. A.3:

> "√(det(g_μν(k))) ≥ ½|Ω(k)|" (eq. 2)
> "0 ≤ det(G_ij) = det(g_μν(k)) − |F₁₂|² … This proves the inequality. For the inequality to be saturated,
> the determinant should be zero. Note that it is equivalent with (1−P(k))|∂_x u₊(k)⟩ and
> (1−P(k))|∂_y u₊(k)⟩ being parallel. **For the three-band model, because (1−P(k)) projects to one
> dimensional subspace,** (1−P(k))|∂_x u₊(k)⟩ and (1−P(k))|∂_y u₊(k)⟩ **are always parallel. Due to this,
> inequality is always saturated.**"

**The sentence that decides it.** The bound, the equality criterion *and* the converse failure are all
printed: three bands with one occupied give `k(n−k) = 2 ≠ 1` and saturation anyway. The earlier version of
this file credited the converse counterexample to him; that was wrong, and this row is the correction. What
remains his is the slogan and the specific kagome instance.

### B61 — `a₀ = ħ/(αmc)` · class (ii)

**The card.** "Size and mass cannot scale the same way"; *"with ħ, c and α fixed, a₀ ∝ 1/m exactly · no
coefficient to argue about"*.

**The source (M).** The Bohr radius, `a₀ = 4πε₀ħ²/(e²m_e) = ħ/(m_e c α)`; NIST/CODATA, and the reduced-mass
form `a₀* = (m_e/μ)a₀`.

**Checked.** `a₀*(H) = 5.294654098e−11 m` (card 5.294654e−11), `a₀*(μH) = 2.847475432e−13 m`
(card 2.847475e−13), ratio 185.9420467 (card 185.942047).

**Two notes.** The card quotes the **2018** CODATA (`5.29177210903e−11 m`); the 2022 value is
`5.29177210544(82)e−11 m`. And a values paper is not the source of a formula: CODATA supplies the number, the
Bohr model supplies `a₀ = ħ/(αmc)`. The card's status line ("rediscovered — source named") is the right
verdict; only the named source is a substitution.

### B62 — `partial corr(compactness, surface density | mass) ≈ 1` · class (iii)

**The card.** "The station travels twice."

**The source (V, abstract).** Sosna, arXiv:2608.08945 (title checked here: *An Identifiability Audit of
One-Parameter Structural Corrections to the Radial Acceleration Relation in SPARC*): the paper's own partial
correlation after mass control is **r = 0.301**, with a per-galaxy nuisance floor of 0.106 dex (0.080 dex
absorbable).

**The sentence that decides it.** The card's `≈ 1` is **not** the source's number. It is his own exact-degeneracy
identity: with `C = M/R` and `Σ = M/πR²` one has `Σ = C²/(πM)`, so the **log** partial correlation is exactly 1
(`log Σ = 2 log C − log πM` is affine in `log C` given `log M`) — verified here to `1.000000000000000` — while
the raw Pearson partial correlation of `C` and `Σ` given `M` is `0.98` on 4000 draws, not 1 (corrected here:
controlling for `R` instead gives `0.880`, for both `0.973`; only the log statement is exact).
Three of the card's numbers are the paper's, one is his arithmetic, and they are different quantities.

### B63 — `A = (c/π²)log(ξ/a)log(1/ε)` · class (iii)

**The card.** "A rescaling can only be seen as a running"; a *reading*; `closed`: *"what transfers is the shape
and not the coefficient."*

**The sources (M).** (a) Duff, arXiv:hep-th/0208093: *"the time variation of dimensional constants, such as ℏ,
c, G, e, k, … which are merely human constructs whose number and values differ from one choice of units to the
next, has no operational meaning"* (and Dirac: *"Talking about whether a thing is constant or not does not have
any absolute meaning unless that quantity is dimensionless"*). (b) Calabrese–Cardy, J. Phys. A **42** (2009)
504005 §3: `S_A = (c/6)log(2ℓ/a)`, "the coefficient in front of the logarithm is one-half of the one with
periodic boundary conditions".

**Checked.** Dimerised SSH chain, 1600 sites, 600-cell interval, half filling: slopes `dS/dlogξ` of
0.332, 0.370, 0.403, 0.435, 0.465, 0.486, 0.499 as ξ grows 200 → 2.8, falling onto `1/3 = 2(c/6)` with c = 1;
at ξ ≈ 9.5, S = 1.27047 against the card's 1.270. So the plotted coefficient is the classical one. His: the
double log and the `(6/π²)S` rate that converts entropy to `A`.

### B65 — `R(z) = (zI−A)⁻¹`, `Π = (1/2πi)∮_Γ(zI−A)⁻¹dz` · class (iii)

**The card.** "Two diagnostics, not two views"; its `closed`: *"Neither number bounds the other in general;
the quadrant reading is interpretive"*.

**The sources (M).** Embree, arXiv:2209.01231 §2:

> "Define the spectral projector P_j := (1/2πi)∫_{Γ_j}(zI − A)^{-1}dz … Then P_j is a projector onto the
> invariant subspace of A associated with the eigenvalues Λ_j (see, e.g., [Kato, sect. I.5.3])."

Pseudospectrum: `sp_ε(A) = {λ : ‖(A−λI)⁻¹‖ ≥ 1/ε}` (Böttcher–Silbermann p. 70; Trefethen–Embree 2005).

**Checked.** scaled 4×4 shift, 8 on the superdiagonal: `max‖R‖ = 520.127` (card 520.1), `‖Π‖ = 1.000`;
`A = [[0,1],[0,0.05]]`: on `|z| = 1` the resolvent maximum is `max‖R‖₂ = 1.6804` (card 1.68); on the contour
`|z| = 0.025` that produces the projector, `‖Π₀‖ = 20.025` (card 20.02) and `Π₀ = [[1,−20],[0,0]]` exactly.
The two numbers belong to **different** contours — on `|z| = 0.025` the resolvent maximum is `1601`, since the
entry `1/(z(z−0.05))` diverges as the contour shrinks onto the eigenvalue (corrected here: the earlier version
named no contour for the 1.68).

**Where the card needs care.** The numerical-analysis literature does not treat the two as unrelated: Embree's
own GMRES bound carries `‖P_j‖` against the pseudospectral constant `L(Γ_ε)/(2πε)`. So the defensible form is
"neither **determines** the other"; "neither **bounds** the other" is too strong if read as "no inequality
contains both". The card's `closed` already says "in general", which is the sharpening, not a correction.

### B67 — `closed loop in Σ ⇒ open lift in P, the gap ∈ SO(d)` · class (ii)

**The card.** "A record that is a group element."

**The sources (M).** Rosensteel–Troupe, *Gauge theory of Riemann ellipsoids*, J. Phys. A **34** (2001) L169,
arXiv:math-ph/9909031: *"The nonholonomic constraints to irrotational flow and the falling cat problem correspond
to the Riemannian connection and the invariant connection, respectively"*; *"A curve γ in the base manifold Q
defines curves ξ = (q(t); S(t)) in the bundle P known as horizontal lifts"*; *"The curvature form determines the
fluid's field tensor"*. The area law is Ambrose–Singer (abstract not retrieved).

**Checked.** Three equal masses, mechanical connection, path-ordered exponential round a rectangular loop:
rotation/area = 0.1697, 0.1913, 0.2033, 0.2095 for ε = 0.2, 0.1, 0.05, 0.025 — converging, so rotation ∝ enclosed
area; and `det I(q) = 0` **exactly** at the collinear configurations, so the connection is genuinely undefined on
the isotropy stratum, as the card says. The group-valued lift and the area law are the falling-cat literature's;
his is the N-body `SO(d)` setting and the four-body theorem.

### B68 — `λ ∈ spec(D) ⇒ −λ ∈ spec(D)` · class (iii)

**The card.** "Paired spectrum is where the integers come from"; "the index counts what the pairing cannot
pair, the signature counts the imbalance on a circle, and the winding counts how the pairing turns".

**The source (M).** Schnyder–Ryu–Furusaki–Ludwig, PRB **78** 195125 (2008), §"Chiral classes":

> "Equations (DEFChiral) and (eq:chiral) imply that all the energy eigenvalues appear in pairs (with a
> possible exception at zero energy). From an eigenstate ψ with energy E, one can obtain another state with
> the opposite energy −E by a unitary transformation, c_z ψ."

and §"Winding number in 3D":

> "we can define the winding number ν[q] = ∫d³k/24π² ε^{μνρ} tr[(q⁻¹∂_μq)(q⁻¹∂_νq)(q⁻¹∂_ρq)] … In class
> AIII, the winding number ν[q] can be any integer."

Index `= dim Ker D − dim Coker D`; eta = #positive − #negative (Atiyah–Singer; APS — secondary retrieval).

**Checked.** Open SSH chain, 120 sites: `(t₁,t₂) = (1.0,0.6)` → 0 zero modes, winding 0; `(0.6,1.0)` → 2 zero
modes, winding 1 — the card's "0,1,1 … 0,2,2" pattern.

**The sentence that decides it.** Every limb is a quoted classical statement; what is his is the packaging —
that the three integers are three readings of one pairing, and that without the pairing none is defined.

### B69 — `digits per step = −log₁₀|λ₂/λ₁|` · class (iii)

**The card.** "A gap predicts a rate, and picks the route."

**The source (M).** Driscoll–Braun, *Fundamentals of Numerical Computation* §8.2: *"This is linear convergence with
factor r₂: the error in the power iteration eigenvalue estimates β_k is reduced asymptotically by a constant factor
λ₂/λ₁ at each iteration."*

**Checked.** `A` with eigenvalues 1, 0.6, 0.15: `−log₁₀|λ₂/λ₁| = 0.22185`; measured per-step rates 0.23786,
0.22980, 0.22583 at K = 10, 20, 40 — converging to it, with the transient the card's own caveat describes. The
rate is the textbook contraction factor relabelled in digits; what is his is the second half — that the same
ratio, from one 3×3 diagonalisation, **ranks** 42 candidate directions and picks the route blind.

### B70 — `kernel along the locus vs kernel across it` · class (iii)

**The card.** "Two null-space questions, and confusing them costs a programme"; `diabolical gap ∼ r` vs
`exceptional gap ∼ √r`.

**The sources (M).** Heiss, J. Phys. A **45** (2012) 444016, arXiv:1210.7536: *"For δ_k ≠ 0 the energy levels have
a square root singularity as a function of λ"*, with the explicit `E_{1,2}`; the linear side is first-order
degenerate perturbation theory (von Neumann–Wigner 1929; "diabolical point" is Berry–Wilkinson 1984). Both
exponents are derived on the card itself (`Why it holds`), and were re-checked symbolically: `E = ±r` for the
Hermitian crossing, `E = ±√r` for `[[0,δ],[1,0]]`.

**The sentence that decides it.** Both exponents are textbook; the content not in those sources is the pairing —
the kernel *along* the degenerate locus (the projector constant, the locus a coordinate pole) versus *across* it
(a genuine stratum) — and the claim that one word is being used for two questions.

### B71 — `√det g = |Ω|/2 (two bands)` · class (ii)

**The card.** "Distance is blind to orientation; holonomy is not."

**The source (V).** Ozawa–Mera Eq. (5) and App. A, quoted at B32 above; the same passage states the two-band
saturation. **Checked.** Generic two-band `d(k)·σ`: `√det g = |Ω|/2 = 0.0472589801` (ratio 1.000000000000); a
three-band model gives `det g = 4.390e-04` against `Ω²/4 = 1.631e-06` (ratio 16.4), so the `closed` field's
"with more bands it becomes an inequality" is also true.

### B72 — `dΣ ↦ dΠ`, singular values `1/|λ_in − λ_out|` · class (iii)

**The card.** "The gap is a stiffness"; the card names Davis–Kahan.

**The source (M).** Davis–Kahan's sin θ theorem, quoted from arXiv:1405.0680 Thm 1:
`‖sin Θ‖ ≤ ‖Σ̂ − Σ‖/δ`; and the kernel `1/(λ_i − λ_j)` is first-order perturbation theory.

**Not retrieved:** the exact singular-value list the card prints (`each twice, everything else …`). The theorem
is the source's; the enumerated spectrum is his computation, and it is why this is (iii) rather than (ii).

### B75 — extremal/middle cancellation · class (iv)

**The card.** "The middle of an ordered spectrum cancels"; *"The bookkeeping is the tennis-racket theorem's,
with eigenvalues in place of moments of inertia."* Its `closed`: *"The cancellation is leading-order; the size
of what remains depends on the weights."*

**The source (M).** The intermediate-axis theorem: for `I₁ < I₂ < I₃`,
`I₁I₃ω″₁ = (I₃−I₂)(I₂−I₁)ω₂²ω₁` — positive coefficient, instability about the middle axis; about an extremal
axis the two factors have opposite signs. Landau–Lifshitz §37 is the usual proof locus, not fetched.

**Checked, and the counter-check is the point.** Odd kernel `1/(λ_i−λ_j)` on `{−3,−1,0,1,3}`: `T = [−1.25,
−1.25, −5.6e-17, +1.25, +1.25]` — the middle cancels exactly. But with weights, `Σ_j|V_ij|²/(λ_i−λ_j)` gives
`[−0.1225, −0.225, −0.3467, +0.2525, +0.4417]`: the middle entry is the **largest**. So the cancellation is a
property of the weights as well as of the position, exactly as the card's `closed` concedes.

**Class (iv).** The sign bookkeeping transfers; the conclusion does not — there, a positive product means
instability, here opposite signs mean cancellation. The spectral version and its decay consequence were found
in no source, and are not claimed as established either way.

### B76 — `24 > (n−1)² = 16 at n = 5` · class (ii)

**The card.** "A degenerate point is a count in hiding."

**The sources (V, abstracts).** Arathoon–Ball–Kvalheim, arXiv:2607.27197, *The Maxwell Conjecture is False*:
*"a configuration of five point charges … whose electrostatic potential admits at least 24 critical points all
of which are non-degenerate. Maxwell's conjecture that the field of n point charges has at most (n−1)²
critical points … is therefore false."* The classical bound: Edelsbrunner–Fillmore–Oliveira,
arXiv:2501.05315: *"In 1873, James C. Maxwell conjectured that the electric field generated by n point charges
in generic position has at most (n−1)² isolated zeroes."*

**The sentence that decides it.** The equation, the count (24 = 3 + 21) and the configuration are the source's;
the "count in hiding" gloss is standard singularity theory (a degenerate critical point splitting into Milnor
number many).

### B77 — `sin²θ ≥ ε with θ = 60° ⇒ ε = ¾` · class (ii)

**The card.** "The dictionary's extremal limit is a packing number."

**The source (V, abstract).** Bianchi–Kwon–Pappu–Zou, arXiv:2606.10402 (authors and abstract checked here):
*"One notable example is the kissing number problem in dimension 11, where the platform improved the best
known lower bound from 593 to **604**."*

**The sentence that decides it.** With `‖x_i‖ = 2`, `‖x_i−x_j‖² = 8 − 2⟨x_i,x_j⟩ ≥ 4 ⟺ cosθ ≤ ½`, and on the
acute branch `0 ≤ θ ≤ π/2` this is `sin²θ ≥ ¾`. The second equivalence does **not** hold on the obtuse branch:
at `θ = 150°`, `cosθ = −0.866 ≤ ½` while `sin²θ = 0.25 < 0.75` (corrected here; the 60° conclusion below is
unaffected, since the extremal code point is acute):
the card's `ε = ¾` at 60° **is** the definition of the kissing number as a spherical code, so the
"dictionary's extremal limit" is an identity, not a theorem. And 604 is a **lower-bound** record — the exact
11-dimensional kissing number is open, which the card does say.

### B83 — `same trajectory, same data; only the frame changes` · class (iii)

**The card.** "The frame is part of the instrument"; its `closed`: *"The source's 2.7% → 25.8% and 1.7×10⁻⁵
are its own run."*

**The source (M).** Berry connection gauge law: *"A gauge transformation can be performed
|ñ(R)⟩ = e^{−iβ(R)}|n(R)⟩ … This modifies the open-path Berry phase to be γ~(t) = γ(t) + β(t) − β(0). For a
closed path, continuity requires that β(T) − β(0) = 2πm … and it follows that γ is invariant, modulo 2π."*

**Checked.** Spin-½ around a cone of half-angle 0.9: closed-loop phase `−π(1−cosθ) = −1.1887473`, identical in
both conventions, while the fixed-frame phase grows by `E·T = 2π` per loop; a gauge with `Δχ = 4.398` (not a
multiple of 2π) shifts the loop integral by exactly `−4.398`. What is his is the extension to an instrument
reading, plus the run — whose source is named nowhere (`REF`: prior source "—", numbers "the source's").

### B84 — `H_N(ε) = A + D₀ + εE` · class (iii)

**The card.** "Two sectors say what, one says why"; its `closed`: *"The decomposition is exact; the clean
separation of roles is asymptotic."*

**The source (M).** First-order perturbation theory: *"E_n^(1) = ⟨n⁽⁰⁾|V|n⁽⁰⁾⟩"*; and normality:
`A normal ⟺ A*A = AA*`.

**Checked, and a stronger statement than the card's (mine, general).** If `A` is symmetric and `E` skew, then
`(A+εE)ᵀ = A − εE`, so `det(A+εE−λ) = det(A−εE−λ)`: the characteristic polynomial is **even in ε** and **no
eigenvalue moves at any odd order**, not merely at first. Sympy: `−9ε²λ + 23ε² − λ³ + 5λ² − 4λ − 5`, odd
coefficients 0. Numerically `max|Δλ| = 2.4493ε²` while `‖MMᵀ−MᵀM‖/ε = 28.4253` stays linear — the card's
sentence, on an explicit model. His is the split of the symmetric part into transport background plus
obstruction sector.

### B89 — `‖S − Sᵀ‖ ∼ b`, `ΔG/G ∼ b²` · class (ii)

**The card.** "Reciprocity breaks at first order; conductance can only see it at second"; `closed`: *"Two-terminal
conductance only; multi-terminal resistances can be odd in the field."*

**The source (M).** Beenakker–van Houten, *Quantum transport in semiconductor nanostructures*, Solid State
Physics **44** (1991) 1, arXiv:cond-mat/0412664 §III.A:

> "The transmission probabilities have the symmetry `t_βα,nm(B) = t_αβ,mn(−B) ⇒ T_α→β(B) = T_β→α(−B)` (3.15) …
> implies a reciprocity relation for the four-terminal resistance: `R_αβ,γδ(B) = R_γδ,αβ(−B)` (3.16) … **A
> special case of Eq. (3.16) is that the two-terminal resistance `R_αβ,αβ` is even in B.**"

**The sentence that decides it.** (3.15) is the card's `S(b) = Sᵀ(−b)`; "the two-terminal resistance is even in
B" is `ΔG/G ∼ b²`; and (3.16) unspecialised is the card's own multi-terminal caveat. All three parts are on one
page of the source, and the card's status already says "rediscovered — source named" (Mahaux–Weidenmüller,
which was not obtained: book, no DOI). His is the comparison of the two observables.

### B91 — `Q ⪰ 0 ⟺ g₁₁ ≥ 0 and 4 det g ≥ |Ω|²` · class (iii)

**The card.** "The licence lapses before the metric degenerates"; *"licence lapses at 0.6847, metric at 0.7173"*
in a three-band family.

**The source (M).** Sylvester's criterion: *"a Hermitian matrix M is positive-semidefinite if and only if all
principal minors of M are nonnegative"* — with `det Q = det g − Ω²/4`, that is the equation, and it is textbook
linear algebra, not a bound that could fail.

**What is his** is the geometric reading of `4 det g = |Ω|²` as a codimension-one wall strictly inside
`det g > 0`, and the two-threshold computation 0.6847 < 0.7173 — a fact about his family.

### B93 — `η = #{right of the cut} − #{left of the cut}` · class (iii)

**The card.** "A branch condition is not a positivity condition."

**The sources (M).** The eta invariant of a self-adjoint elliptic operator is "formally the number of positive
eigenvalues minus the number of negative eigenvalues"; for the non-self-adjoint case the cut dependence is
Ponge's, arXiv:math/0310102. Finite ray count = leading piece of the zeta-regularised eta; ray-independence
inside a gap is spectral flow (APS 1975–76).

**The sentence that decides it.** The count **is** the eta invariant, so no new formula; his is the reading that
what survives is a branch condition on a cut rather than a positivity statement, and the ray sweep that shows it.

### B121 — `A|_{w₃=0} = A_shape ⊕ diag(t₁+t₂, t₁+t₃, t₂+t₃)` · class (i)

**The card.** "At the coplanar wall the transport splits into a shape pair and three shears."

**The classical ingredient (M).** For `T = diag(t)`, `X ↦ TX + XT` has `E_ij` as eigenvector with eigenvalue
`t_i + t_j` — the Sylvester/Kronecker-sum spectrum (Sylvester equation, `(I⊗A + Bᵀ⊗I)vec X = vec C`). The
card's own "why it holds" is exactly this step.

**Why (i).** That the shape–shear coupling vanishes identically on the coplanar stratum, the 5 = 2 + 3 split,
and the joint condition where the shape pair turns defective are stated nowhere earlier; the dimension count
is elementary (`3N − 3 − 3 − 1 = 5` at N = 4, coplanar shapes a 4-parameter family, codimension 1), but the
decoupling is the card's content.

### B124 — `g(0,y) = diag(1, −2y)/(1−y³)²` · class (i)

**The card.** "A metric wall can sit where no eigenvalues meet"; family `P = (1,z)ᵀ(1,w)/(1+zw)`,
`z = x+iy`, `w = x+iy²`, generator eigenvalues `2 + y/10` and `5 + y/5`.

**Checked, as an identity.** From the card's chart `g = Re{dz dw/(1+zw)²}`, `g(0,y) = diag(1,−2y)/(1−y³)²`
exactly, so `det g = −2y/(1−y³)⁴` changes sign at `y = 0` while the generator gap is `3 + y/10 ≠ 0`.

**The nearest source (M).** For orthogonal projectors the tangent form is semidefinite and cannot change sign
(the QGT positivity, Provost–Vallée 1980); in the non-Hermitian literature the metric *diverges at* the
exceptional point: *"the QGT defined within both biorthogonal and metricized frameworks diverges as the
exceptional point is approached."* So the available sources put metric singularity and coalescence together;
the card separates them, and the example is his.

### B133 — `C_A − C_A² = BB†` · class (iii)

**The card.** "The off-diagonal block counts the mixed channels"; `N_ε(A) = #{ν ∈ [ε,1−ε]}`,
`N_ε ≤ ‖B‖²_F/[ε(1−ε)]`.

**The source (M).** CS decomposition / principal angles: *"Let X, Y be matrices whose columns form orthonormal
bases for the subspaces … The singular values of X*Y are the cosines of the principal angles"* (Hogben,
*Handbook of Linear Algebra*, ch. 17 Fact 17-15, citing Björck–Golub), with the `[C,−S;S,C]` block form
(Golub–Van Loan §2.6).

**Checked.** Random rank-5 projector in ℂ¹², cut 6|6: `‖C_A − C_A² − BB†‖ = 2.6e-16`, `ν(1−ν) = s(B)²` to
2e-16. Identity and principal-angle reading are classical; the finite-ε census and its norm budget are his.

### B155 — `M = diag(cos²ϑ, 1)` · class (i)

**The card.** "On the shape sphere the Gram spectrum is cos²ϑ and 1"; `dΦ(e_ϑ) = (cosϑcosφ, cosϑsinφ)`,
`dΦ(e_φ) = (−sinφ, cosφ)`.

**Checked, and corrected here.** The Gram of those two vectors is `diag(cos²ϑ, 1)` exactly (verified in sympy),
`det M = cos²ϑ` — but the two printed vectors are not the differential of one map: if
`∂_ϑΦ = (cosϑcosφ, cosϑsinφ)` then `Φ = (sinϑcosφ, sinϑsinφ)` and `∂_φΦ = sinϑ(−sinφ, cosφ)`, so the printed
`dΦ(e_φ)` is missing its `sinϑ` (the `φ`-derivative of the printed `ϑ`-derivative is `cosϑ(−sinφ, cosφ) ≠ (0,0)`).
With the correct pair the Gram is `diag(cos²ϑ, sin²ϑ)`, which is what the scope note below already uses. So the
card's `M` and the card's `dΦ(e_φ)` cannot both be right; the numbers in the card's title are the ones its own
pullback contradicts.

**The nearest source (M).** Montgomery, *The three-body problem and the shape sphere*, arXiv:1402.0841
(= Amer. Math. Monthly **122** (2015) 299), §7.1: *"Although the shape space geometry is not Euclidean, it is
spherically symmetric, so that the geometry of each sphere {R = c} centered at triple collision is that of the
standard sphere up to a scale factor"*; §10 eqs. (51)–(52): `ds²_shape = (dw₁²+dw₂²+dw₃²)/(2√(w₁²+w₂²+w₃²))`
and, on a plane through the origin, `ds²_{π(P)} = dr² + c²r²dθ²`.

**The scope note that keeps the card honest.** Restricting (51) to `‖w‖ = 1` gives `½(dθ² + sin²θ dφ²)` — the
**round** sphere — whose spectrum is `(½, ½sin²θ)`, *not* `(cos²ϑ,1)`. The card's `M` is the Gram of the
coordinate map Φ (the `w`'s in place of side lengths) restricted to the sphere, i.e. the singular-value
spectrum of a linear projection of `S²`; its pullback `diag(cos²ϑ, sin²ϑ) = du² + u²dφ²` (`u = sinϑ`) is flat.
It is a two-line Jacobian, not a new theorem, and it is not the shape-space metric either. Nothing earlier
states it; the reading (the syzygy carries a Riesz projector, the equilateral poles do not) is his.

---

---

## Defects in the cards found by this pass

Each is a defect *in a card* found while matching it to a source. None is patched here: the reference-field
proposals are [`edits/09`](edits/09_atlas_reference_fields.md), and the two manuscript defects in
[`formal/FAILURES.md`](formal/FAILURES.md) A8/A9 are separate.

The whole list was re-executed afterwards (check swarm, member m3: 57 tallies and identities recomputed, route
E). Three expectations of this document itself failed in that pass and are corrected in place above, marked
"corrected here": **B77**'s `cosθ ≤ ½ ⟺ sin²θ ≥ ¾` (false on the obtuse branch), **B62**'s "partial correlation
exactly 1" (true in log space only), and **B35**'s `max‖R‖ = 1.68` (which belongs to `|z| = 1`, not to the
`|z| = 0.025` contour that gives the projector). The tier sentence's "one of those a secondary attribution" was
two (B10, B34), and **B155**'s card gained the missing `sinϑ` — the one new card defect the pass found.

1. **B28, a missing `i`.** `¼Tr(ρL_iL_j) = ¼F_ij − (i/8)Tr(ρ[L_i,L_j])` is wrong as printed: with
   `F_ij := ½Tr(ρ{L_i,L_j})` the identity is `¼F_ij + (1/8)Tr(ρ[L_i,L_j])`. The printed second term is real
   while the left side is complex. Verified numerically on a random three-level state — the corrected form
   matches to 2e-16, the printed form misses by 0.10–0.11 in both parts. The member's proposed replacement was
   re-derived before adoption and holds.
2. **B29, index off by one.** On a closed manifold only even `k` survive in `Σ_k t^{(k−n)/2}a_k`, so in `d = 2`
   the `t⁰` coefficient is `a₂`. The card's `a₁ = (1/4π)∫R/6` is Vassilevich's `a₂`; its exponent should read
   `t^{k−d/2}`. A convention clash; the series is numerically right.
3. **B33, the number is not the source's.** `−0.99931` does not occur in Yi et al.'s text, which prints
   `−1.00 ± 0.02`. So it is his recomputation on the source's parameters, and the card's `closed` sentence —
   "the source's, on data not reproduced here" — mis-describes its own number.
4. **B23, "at any non-Hermiticity" is too strong.** For a non-Hermitian but **normal** `H`, the biorthogonal
   projector is an orthogonal projector, the metric stays semidefinite and the bound survives. What breaks it is
   the departure from normality.
5. **B9, half-integer wind.** The tracked eigenvector returns as `−itself`, so `(1/2π)∮d argΦ = ½` and the
   gauge-invariant content is `γ = π (mod 2π)`. An integer needs a single-valued frame. Also: a generic Hermitian
   degeneracy has codimension **3**; 2 is the real-Hamiltonian / non-Hermitian-EP case.
6. **B65, "bounds" versus "determines".** Embree's GMRES bound carries `‖P_j‖` against the pseudospectral
   constant, so the two diagnostics *are* coupled in one inequality. "Neither determines the other" survives;
   "neither bounds the other" does not, read literally.
7. **B61, CODATA version.** The card's `5.29177210903e−11 m` is CODATA-2018; 2022 gives `5.29177210544(82)e−11 m`.
8. **B60, the converse was not his.** The three-band converse failure is printed in the source (§App. A.3). The
   earlier version of this file credited it to him; corrected here.
9. **B53, wrong reference for the 2-bridge AJ case.** The card names Garoufalidis–Lê (q-holonomicity); the proof
   of the two-bridge case is Lê arXiv:math/0407521. The card's *claim* is right and conservative.
10. **B75, cancellation needs the weights.** With `|V_ij|²/(λ_i−λ_j)` the middle entry can be the largest. The
    card's `closed` already says the remainder depends on the weights, so this is a sharpening of the slogan.
11. **B155, `M` is not the shape-space metric, and its printed `dΦ(e_φ)` is missing a `sinϑ`.** It is the Gram
    of the coordinate map restricted to the sphere (a linear projection's singular values); the round metric is
    Montgomery's `½(dθ² + sin²θ dφ²)`. Separately, the two displayed differentials cannot both come from one map:
    with `dΦ(e_ϑ) = (cosϑcosφ, cosϑsinφ)` the `φ`-derivative must be `sinϑ(−sinφ, cosφ)`, and the corrected pair
    has Gram `diag(cos²ϑ, sin²ϑ)`, not `diag(cos²ϑ, 1)`.
12. **B45, an amplitude with no source.** `−5√2/16` is called "the source's" in `closed` while the reference field
    reads "prior source —". It is not the spin-1 amplitude (`±sinθ`), it is not in the review, and it was not
    found anywhere: the source of that number is unidentified.
13. **B40, the constant is Michalke's.** The card's own arithmetic gives `kd = 2π/13.963 = 0.4500`, which is
    Michalke's classical `kδ = 0.4449` to 1.1% — so `13.96` is the most-amplified mode of the tanh shear layer,
    not a new prediction. What is his is the resolution-floor inversion and the untested 30–32.5° window.
14. **B4, only the right half is a theorem.** No source found for the squared refraction law; the classical law is
    first power. The card says this itself.

## What is genuinely his

Four cards are **(i)** — no earlier statement of the object found:

| card | what it is | the nearest classical statement, and why it is not the card |
|---|---|---|
| **B59** | "goal scope ≠ admissible continuation" | no formula to match; its two cones are Snell's critical angle and an Abbe-type floor, and the rule that neither implies the other has no earlier statement |
| **B121** | `A\|_{w₃=0} = A_shape ⊕ diag(t₁+t₂, t₁+t₃, t₂+t₃)` | its diagonal half is the Sylvester spectrum; the vanishing of the shape–shear coupling at the coplanar wall is in no source |
| **B124** | an analytic oblique rank-one family whose metric wall sits where no eigenvalues meet | that this is *possible* follows from codimension counting; the family and the gap `3 + y/10` are his |
| **B155** | the coordinate Gram `diag(cos²ϑ, 1)` on the shape sphere | Montgomery has the round shape-sphere metric (`½, ½sin²θ`), a different object; the coordinate Gram is a two-line Jacobian stated nowhere |

Three more were **demoted from (i) to (iii) by the evidence**, and each keeps a named residue:

* **B46** — the identity `(Π+hV)² − (Π+hV) = h²V²` in this shape, the observation that the residue is **not** the
  second fundamental form, and the reading of it as the mechanism behind obstruction, refraction and non-normal
  response. The phenomenon (a tangent step failing only at second order) is Absil–Malick's.
* **B54** — the ordering in the drawn family (licence wall → `det g = 0` → coalescence, with no EP in the family).
  The three modes are the non-Hermitian metric literature's and the card itself says the nesting is forced.
* **B55** — the closed form of the wall, the EP-free family, and the signature census. The indefinite
  non-Hermitian metric is Ye et al.'s.

And the rest of what is his is spread across the (iii) rows as **families and readings**: the wall's three radii
and census (B55), the shape–shear split (B121), the exact `k(n−k)=1` reading (B32), the tensor-product framing
(B60), the kagome instance, the four-body identification (B34), the resolution-floor inversion (B40), the
three-failure identification of one fold (B36), the 42-direction blind ranking (B69), the two-census reading of
`η` (B93), the transport-background/obstruction split (B84).

Note the shape of it, because it is the answer to the question this sweep was asked: **not one card in the 57 is
a new general theorem, and not one is a straight copy.** The general statements are classical; what is distinctly
his is the *choice of object* (the offset, the cross weight, the cut sensitivity `S`, the distance Gram), the
*computations on families he built*, and the *readings* — and the readings are the part no retrieval can check.

## Counts, and what this pass changed

**Class, 57 cards: (i) 4 · (ii) 24 · (iii) 26 · (iv) 3 · (v) 0.**

**Evidence: 56 of the 57 rows carry a quoted source** — 11 at tier V (read in the source's own text during this
audit; three of those from abstracts only, two from an earlier session) and 45 at tier M (member-retrieved, the
artifact or the locator checked here; two of those a secondary attribution — B10 and B34). **One row — B59 — rests on no
source**, because the rule it states has none.

Before this pass the file disagreed with itself: its first section carried nine cards with quoted sources and its
"full sweep" section said only three of the 57 did. Both sentences were about the same 57 cards. That is the
defect this pass was for, and it is why every row now carries a tier.

**Class changes, with the reason:**

| card | was | now | why |
|---|---|---|---|
| B60 | (iii) | (ii) | the source prints the equality criterion *and* the three-band converse failure |
| B45 | (iii) | (ii) | `Σ_n F_ij^n = 0` is eq. (57) of a review, with the projection form |
| B14 | (iii) | (ii) | every number and the ordering are Egan–Lineweaver's; the census reading is entered as interpretation |
| B23, B54, B91 | (i)/(i)/(iii) | (iii) | the indefinite non-Hermitian metric, its degeneration and the PSD criterion are in sources |
| B46, B55 | (i) | (iii) | the phenomenon is in a source; the identity/family is the addition |
| B35 | (iii) | (ii) | Riesz projector rank = algebraic multiplicity, exactly the card's dichotomy |
| B36, B39 | (iii)/(ii) | (iv) | same shape, different object: the √p isometry; Snell with `n²→R` |
| B40 | (iii) | (iii) | unchanged, but `13.96` is now known to be Michalke's constant |
| B57 | (iii) | (ii) | Ye et al. print "a direction of zero metric length along which the system moves" |
| B68 | (ii) | (iii) | three limbs quoted, and a packaging no source states |
| B69, B72, B93 | (ii) | (iii) | the rate/theorem is classical, the enumerated spectrum or the ranking is his |
| B75 | (iii) | (iv) | the sign bookkeeping is the tennis-racket theorem's; the conclusion is not |
| B133 | (iii) | (iii) | unchanged: identity classical, finite-ε census his |

## What is still not retrieved, and what is still unidentified

* **Two cards have an optics leg fetched only from a transcript or Wikipedia**: B39 (the publisher's chapter
  returned 403; a full-text transcript and the Wikipedia article were read) and B59 (Snell's critical angle and
  the Abbe floor are named, not fetched).
* **Four primary texts are named and not opened**: Shapere–Wilczek 1989 and Montgomery 1993 (B67 — the
  mechanism is quoted from Rosensteel–Troupe instead); von Neumann–Wigner 1929 and Berry–Wilkinson 1984 (B70 —
  the linear exponent was verified symbolically); Riley 1984 (B10 — rests on Jo–Kim's attribution); Ambrose–Singer
  1953 (B67's area law). Landau–Lifshitz §37 for B75 and Mahaux–Weidenmüller for B89 (B89's formula comes from
  Beenakker–van Houten) are in the same class.
* **Four provenance gaps remain inside cards — down from five, one of them now closed**: B33's tomography paper is
  **identified** (Yi et al. arXiv:2301.06090); still unidentified are B52's "gap overlap" source, B83's run
  (`2.7% → 25.8%`, `1.7e-5`, called "the source's" with no source named), B69's 42-direction table, and B45's
  `−5√2/16`. The last two may be his own earlier work, which is not a provenance problem but should be said.
* **B5's census in the exact `(ε,1−ε)` form** was not found; the quoted Gioev–Klich supplies the restricted
  projector, the eigenvalues strictly inside (0,1) and the boundary-carried scaling, not the letter `N(ε,A)`.
  That is the Leschke–Sobolev–Spitzer line, not fetched.

**What this file does not claim.** No card in the 57 is a new general theorem and none is a straight copy:
24 are the known formula, 26 are known plus something of his, 3 are a different object carrying the same shape,
and 4 are his. A card naming no paper is a plate-and-method card, not an unattributed result, and (i) does not
mean "not in the literature" — it means "no earlier statement of this object was found", which is a statement
about a search, with its evidence stated per row.
