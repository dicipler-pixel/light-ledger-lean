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
| **(v) cannot tell** | — |

The Atlas's own `status (audit)` field is a **different** vocabulary (A own discovery · B rediscovery with
the source named · C cross-reference to another of his papers · D gate moved to the witness · E earlier
source named but not identified · F imported). It is quoted beside a row only where it disagrees with (i)–(v).
A card's own `closed` field outranks both: where the card says which part is borrowed, that sentence is quoted.

**Evidence tiers.** Three words, used per row, meaning exactly this:

* **V** — the sentence was read in the source's own text during this audit: primary TeX or PDF where
  obtainable, the publisher's deposited abstract where that is all there is. Quotes are verbatim.
* **M** — a swarm member read it and left the text or the script under `.ultramath/`; the locator was
  checked here against the arXiv/Crossref record and the quote sampled against the retained file.
* **L** — locator believed, not fetched. **A lead, not evidence.** Rows at L stay in the table because
  knowing where a thing is usually proved is useful, but they are not support for a class.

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

Class counts: **(i) 7 · (ii) 26 · (iii) 23 · (iv) 1 · (v) 0.**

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
| B23 | (iii) | Shen–Zhen–Fu; Kunst–Edvardsson; biorthogonal QGT — locators **unverified** | L |
| B24 | (ii) | Boyd–Vandenberghe, *Convex Optimization* §3.1.5 p. 74 | M |
| B28 | (ii) | SLD quantum Fisher: Helstrom/Braunstein–Caves; card names Bures & Uhlmann | L |
| B29 | (ii) | Vassilevich Phys. Rept. 388 (2003) 279 §2, §4 (`asymptotex`, `a2gen`) | V |
| B32 | (ii) | Ozawa–Mera arXiv:2103.11582 main text + App. A | V |
| B33 | (ii) | degree of `n̂:T²→S²` = skyrmion/Chern number (Belavin–Polyakov; TKNN); the `−0.99931` source **unidentified** | L |
| B34 | (iii) | Bures 1969; Uhlmann 1976; Kendall 1984 (shape sphere = CP¹) | L |
| B35 | (iii) | Kato, *Perturbation Theory* §III (Riesz projector vs eigenprojector) | L |
| B36 | (iii) | `dw²/(4w) = dσ²` at `σ = ±2√w` — double-cover regularisation, classical | L |
| B39 | (ii) | Snell past critical incidence: complex angle, evanescent decay (Fresnel; Born–Wolf §1.5) | L |
| B40 | (iii) | Kelvin–Helmholtz with inclined field (Chandrasekhar Ch. XI); the 30–32.5° window is his | L |
| B42 | (iii) | Oh–Hu arXiv:1706.00773 §1–2; Golub SIAM Rev. 15 (1973) 318 abstract | M |
| B45 | (iii) | `Σ_n Ω_n = 0` over a complete band set; projector-polynomial form is his | L |
| B46 | (i) | **none** for the defect identity in this form; nearest: Absil–Malick SIAM J. Optim. 22 (2012) 135 (retraction, second order) | M |
| B49 | (iii) | Dimofte–Garoufalidis Geom. Topol. 17 (2013) 1253 (conjecture); Garoufalidis–Yoon arXiv:2411.03801 (two-bridge proof) | V (earlier session) |
| B50 | (iii) | Yoon arXiv:2002.12576 eq. (5), Thm 3; Clark–Saito arXiv:1802.08899 Rmk 5.19–5.20 | M |
| B51 | (iii) | DLMF 18.5.1 (Chebyshev); Frohman–Klassen CMP 66 (1991) 340 (arcs from Alexander roots) | M |
| B52 | (iii) | Marché arXiv:1001.2408 p. 17 (attached segment vs disjoint circle) | M |
| B53 | (ii) | Lê arXiv:math/0407521 (2-bridge AJ); Melvin–Morton proved by Bar-Natan–Garoufalidis | M |
| B54 | (i) | **none** for the nested taxonomy | L |
| B55 | (i) | **none** for the closed form / EP-free family; nearest: Ye et al. PRR 6 023202 §IV, §VIII A | M |
| B56 | (iii) | Bergholtz–Budich–Kunst RMP 93 015005 §II B (EP codim 2); Ye et al. Eq. (15) (Hermitian ⇒ semidefinite) | M |
| B57 | (ii) | Ye et al. PRR 6 023202 §VIII C, Introduction | M |
| B59 | (i) | **none** for the rule; its two cones are Snell's critical angle and an Abbe-type floor (not fetched) | — |
| B60 | (ii) | arXiv:2311.11577 eq. (2), App. A.3 eq. (34) — **including** the three-band converse failure | V |
| B61 | (ii) | Bohr radius `a₀ = ħ/(m_e c α)`; CODATA 2022 value 5.29177210544(82)e-11 m | M |
| B62 | (iii) | Sosna arXiv:2608.08945 (partial r = 0.301, 0.106 vs 0.080 dex floor) | V (abstract) |
| B63 | (iii) | Calabrese–Cardy 2004; Casini–Huerta 2004 (single log with a gap) | L |
| B65 | (iii) | Embree arXiv:2209.01231 §2 (Riesz projector); pseudospectrum `‖(A−λ)⁻¹‖ ≥ 1/ε` | M |
| B67 | (ii) | Shapere–Wilczek 1989; Montgomery 1993 (falling cat) | L |
| B68 | (iii) | Schnyder–Ryu–Furusaki–Ludwig PRB 78 195125 §"Chiral classes", §"Winding number in 3D" | M |
| B69 | (ii) | `−log₁₀|λ₂/λ₁|` digits per step — textbook power iteration; the 42-direction table **unidentified** | L |
| B70 | (iii) | diabolic `∼r` vs exceptional `∼√r` (von Neumann–Wigner; Heiss; Berry 2004) | L |
| B71 | (ii) | Ozawa–Mera Eq. (5), App. A (two-band always saturated) | V |
| B72 | (ii) | Davis–Kahan SIAM J. Numer. Anal. 7 (1970) 1 (card names it) | L |
| B75 | (iv) | tennis-racket / intermediate-axis theorem (Euler; Landau–Lifshitz §37) | M |
| B76 | (ii) | Arathoon–Ball–Kvalheim arXiv:2607.27197 (24 > 16); Maxwell's bound in Edelsbrunner et al. arXiv:2501.05315 | V (abstract) |
| B77 | (ii) | Bianchi–Kwon–Pappu–Zou arXiv:2606.10402 ("from 593 to 604") | V (abstract) |
| B83 | (iii) | Berry connection gauge law (open path: `γ~ = γ + β(t) − β(0)`); his run 2.7% → 25.8% | M |
| B84 | (iii) | first-order perturbation `E_n^(1) = ⟨n|V|n⟩`; skew ⇒ zero; normality criterion | M |
| B89 | (ii) | Onsager reciprocity + modulus-squared protection (card names Mahaux–Weidenmüller) | L |
| B91 | (iii) | Sylvester's 2×2 positivity criterion; the ordering claim is his | L |
| B93 | (ii) | eta invariant / spectral asymmetry (APS 1975–76; Agmon 1982 — card names) | L |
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

### B46 — `(Π + hV)² − (Π + hV) = h²V²` · class (i)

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

**Class (i).** No source states the identity in this shape, and the reading (this residue *is* the feedback
generating obstruction, refraction and non-normal response) is his. The retraction literature is the nearest
statement and is named here so the card is not read as new geometry.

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

### B65 — `R(z) = (zI−A)⁻¹`, `Π = (1/2πi)∮_Γ(zI−A)⁻¹dz` · class (iii)

**The card.** "Two diagnostics, not two views"; its `closed`: *"Neither number bounds the other in general;
the quadrant reading is interpretive"*.

**The sources (M).** Embree, arXiv:2209.01231 §2:

> "Define the spectral projector P_j := (1/2πi)∫_{Γ_j}(zI − A)^{-1}dz … Then P_j is a projector onto the
> invariant subspace of A associated with the eigenvalues Λ_j (see, e.g., [Kato, sect. I.5.3])."

Pseudospectrum: `sp_ε(A) = {λ : ‖(A−λI)⁻¹‖ ≥ 1/ε}` (Böttcher–Silbermann p. 70; Trefethen–Embree 2005).

**Checked.** scaled 4×4 shift, 8 on the superdiagonal: `max‖R‖ = 520.127` (card 520.1), `‖Π‖ = 1.000`;
`A = [[0,1],[0,0.05]]`: `max‖R‖ = 1.68`, `‖Π₀‖ = 20.025` (card 20.02), contour integral `[[1,−20],[0,0]]`.

**Where the card needs care.** The numerical-analysis literature does not treat the two as unrelated: Embree's
own GMRES bound carries `‖P_j‖` against the pseudospectral constant `L(Γ_ε)/(2πε)`. So the defensible form is
"neither **determines** the other"; "neither **bounds** the other" is too strong if read as "no inequality
contains both". The card's `closed` already says "in general", which is the sharpening, not a correction.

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

### B10 — `R_K(s,0) = unit · Δ_K(s²)` · class (ii)

**The card.** "Memory is stored in the moduli space."

**The source (M, secondary).** Riley, Quart. J. Math. Oxford **35** (1984) 191–208; for the statement in this
form, Jo–Kim arXiv:2601.17433 §4: *"By Riley [17], the Alexander polynomial is obtained when λ = 0 … up to a
unit multiple."* Riley's own text was **not** retrieved; this row rests on a secondary attribution and says so.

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

### B55 — `det g = (1/16)Re(1/s)[Re(1/s) − k²Re(1/s²)]`, `s = k² + (m+iγ)²` · class (i)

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

**Why (i) and not (iii).** The source has indefinite metrics and puts its degenerate loci at phase
transitions; it never writes `det g` in closed form, never exhibits an **EP-free** family, and never counts
signatures. In this family `Im s = 2mγ = 0.7 ≠ 0` makes an EP impossible while `det g` still vanishes on
three circles — the separation of the geometric wall from the spectrum, which is the card's whole claim, is
his and is checked (three radii 0.735162 / 0.936750 / 1.526875, min|s| = 0.7000 = 2mγ).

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

### B62 — `partial corr(compactness, surface density | mass) ≈ 1` · class (iii)

**The card.** "The station travels twice."

**The source (V, abstract).** Sosna, arXiv:2608.08945 (title checked here: *An Identifiability Audit of
One-Parameter Structural Corrections to the Radial Acceleration Relation in SPARC*): the paper's own partial
correlation after mass control is **r = 0.301**, with a per-galaxy nuisance floor of 0.106 dex (0.080 dex
absorbable).

**The sentence that decides it.** The card's `≈ 1` is **not** the source's number. It is his own exact-degeneracy
identity: with `C = M/R` and `Σ = M/πR²` the partial correlation is exactly 1 — verified here to 1.000000.
Three of the card's numbers are the paper's, one is his arithmetic, and they are different quantities.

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

**The sentence that decides it.** With `‖x_i‖ = 2`, `‖x_i−x_j‖² = 8 − 2⟨x_i,x_j⟩ ≥ 4 ⟺ cosθ ≤ ½ ⟺ sin²θ ≥ ¾`:
the card's `ε = ¾` at 60° **is** the definition of the kissing number as a spherical code, so the
"dictionary's extremal limit" is an identity, not a theorem. And 604 is a **lower-bound** record — the exact
11-dimensional kissing number is open, which the card does say.

### B71 — `√det g = |Ω|/2 (two bands)` · class (ii)

**The card.** "Distance is blind to orientation; holonomy is not."

**The source (V).** Ozawa–Mera Eq. (5) and App. A, quoted at B32 above; the same passage states the two-band
saturation. **Checked.** Generic two-band `d(k)·σ`: `√det g = |Ω|/2 = 0.0472589801` (ratio 1.000000000000); a
three-band model gives `det g = 4.390e-04` against `Ω²/4 = 1.631e-06` (ratio 16.4), so the `closed` field's
"with more bands it becomes an inequality" is also true.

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

**Checked.** The Gram of those two vectors is `diag(cos²ϑ, 1)` exactly (verified here in sympy), `det M =
cos²ϑ`.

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

## Still only a lead: eighteen cards with a believed locator, no quote

These are classified from knowledge of the classical statement. The locator is what the statement is *usually*
proved in, fetched by nobody. They are listed so the next pass knows exactly where to start, and they are
**not** evidence for anything said elsewhere in this file.

| card | class | believed classical statement | where it is usually proved |
|---|---|---|---|
| B23 | (iii) | the biorthogonal QGT is not positive semidefinite, so the metric–curvature bound can fail | Shen–Zhen–Fu; Kunst–Edvardsson; Yokomizo–Murakami — **locators unverified** |
| B28 | (ii) | SLD quantum Fisher `Q_ij = ¼Tr(ρ{L_i,L_j})`; Bures/Uhlmann metric | Helstrom; Braunstein–Caves 1994 |
| B33 | (ii) | `C = (1/4π)∫n̂·(∂_x n̂ × ∂_y n̂)` is the degree of `n̂:T²→S²` = skyrmion = Chern number | Belavin–Polyakov 1975; TKNN 1982; the `−0.99931` source **unidentified** |
| B34 | (iii) | Bures = Fubini–Study = ½ Bloch angle; triangle shape sphere = CP¹ = Kendall's sphere | Bures 1969; Uhlmann 1976; Kendall 1984 |
| B35 | (iii) | Riesz projector analytic with trace = algebraic multiplicity while eigenprojectors diverge | Kato, *Perturbation Theory* §III |
| B36 | (iii) | `dw²/(4w) = dσ²` at `σ = ±2√w`: a singularity removed by a double cover | classical regularisation |
| B39 | (ii) | Snell past critical incidence ⇒ complex angle, evanescent decay | Fresnel; Born–Wolf §1.5 |
| B40 | (iii) | Kelvin–Helmholtz in an inclined field, suppressed above a critical angle | Chandrasekhar Ch. XI; Miura–Pritchett 1982 (his numbers 13.96, 30–32.5°) |
| B45 | (iii) | `Σ_n Ω_n = 0` over a complete band set (trivial total bundle) | standard Chern-insulator work; the projector-polynomial form is his |
| B54 | (i) | **none** for the nested taxonomy (equality · `det g = 0` · coalescence) | — |
| B63 | (iii) | single-log entanglement law with a mass gap, `S = (c/3)ln(ξ/a)` | Calabrese–Cardy 2004; Casini–Huerta 2004 |
| B67 | (ii) | geometric phase of a deformable body = SO(3) holonomy of a cyclic shape change | Shapere–Wilczek 1989; Montgomery 1993 |
| B69 | (ii) | `−log₁₀|λ₂/λ₁|` digits per power-iteration step | textbook numerical analysis; the 42-direction table **unidentified** |
| B70 | (iii) | diabolic splitting `∼r`, exceptional `∼√r` | von Neumann–Wigner 1929; Heiss 2012; Berry 2004 |
| B72 | (ii) | Davis–Kahan: singular values `1/|λ_in − λ_out|`, each twice | Davis–Kahan, SIAM J. Numer. Anal. **7** (1970) 1 (the card names it) |
| B89 | (ii) | Onsager reciprocity ⇒ conductance even in `b`, so `ΔG/G ∼ b²` while `‖S−Sᵀ‖ ∼ b` | Onsager 1931; Büttiker 1986 (the card names Mahaux–Weidenmüller) |
| B91 | (iii) | `Q ⪰ 0 ⟺ g₁₁ ≥ 0 ∧ 4 det g ≥ |Ω|²` is Sylvester's 2×2 criterion; the ordering claim is his | Sylvester |
| B93 | (ii) | `η = #{right} − #{left}` is the eta invariant / spectral asymmetry | APS 1975–76; Agmon 1982 (the card names both) |

Four sources the cards name are **still unidentified**, and that is a provenance hole, not a classification
problem: B33's tomography paper (`−0.99931`), B52's "gap overlap" source, B83's run (`2.7% → 25.8%`, `1.7e-5`),
B69's 42-direction table. B83's `closed` calls its numbers "the source's" while naming none; B69's and B83's
may be his own earlier papers.

---

## Defects in the cards found by this pass

Each is a defect *in a card*, found while matching it to a source. None is patched here; `results/edits/` is
where a proposal would go, and the two manuscript defects A8/A9 in `results/formal/FAILURES.md` are separate.

1. **B29, index off by one.** On a closed manifold only even `k` survive in `Σ_k t^{(k−n)/2}a_k`, so in `d = 2`
   the `t⁰` coefficient is `a₂`. The card's `a₁ = (1/4π)∫R/6` is Vassilevich's `a₂`; its exponent should read
   `t^{k−d/2}` in the `(4πt)^{−d/2}Σa_k t^k` convention. A convention clash; the series is numerically right.
2. **B9, half-integer wind.** The tracked eigenvector returns as `−itself`, so `(1/2π)∮d argΦ = ½` and the
   gauge-invariant content is `γ = π (mod 2π)`. An integer needs a single-valued frame. Also: a generic
   Hermitian degeneracy has codimension **3**; 2 is the real-Hamiltonian / non-Hermitian-EP case, and the card
   does not say which it means.
3. **B65, "bounds" versus "determines".** Embree's GMRES bound carries `‖P_j‖` against the pseudospectral
   constant, so the two diagnostics *are* coupled in one inequality. "Neither determines the other" survives;
   "neither bounds the other" does not, read literally.
4. **B61, CODATA version.** The card's `5.29177210903e−11 m` is CODATA-2018; 2022 gives `5.29177210544(82)e−11 m`.
5. **B60, the converse was not his.** The three-band converse failure is printed in the source
   (§App. A.3). The earlier version of this file credited it to him; corrected here.
6. **B53, wrong reference for the 2-bridge AJ case.** The card names Garoufalidis–Lê (q-holonomicity); the
   proof of the two-bridge case is Lê arXiv:math/0407521. The card's *claim* is right and conservative.
7. **B75, cancellation needs the weights.** With `|V_ij|²/(λ_i−λ_j)` the middle entry can be the largest. The
   card's `closed` already says the remainder depends on the weights, so this is a sharpening of the slogan,
   not of the card.
8. **B155, `M` is not the shape-space metric.** It is the Gram of the coordinate map restricted to the sphere
   (a linear projection's singular values); the round metric is Montgomery's `½(dθ² + sin²θ dφ²)`.
9. **B4, only the right half is a theorem.** No source found for the squared refraction law; the classical law
   is first power. The card says this itself.

---

## The seven that are his, and why each is (i)

Read this as the list of what in these 57 cards is not a rediscovery. Each carries the nearest classical
statement so that (i) cannot be read as "new mathematics".

| card | what it is | the nearest classical statement, and why it is not the card |
|---|---|---|
| **B46** | `(Π+hV)² − (Π+hV) = h²V²`, and the reading that this defect *is* the mechanism behind obstruction, refraction and non-normal response | second-order retraction (Absil–Malick). The identity is two lines and the retraction is classical; the identity in this shape, and the three-failure reading, are stated nowhere. Checked: the residue is `h²V²`, and it is **not** the second fundamental form |
| **B54** | `4 det g = \|Ω\|²`, `det g = 0`, coalescence as three **nested** failure modes | each mode is known separately (B60, B55, B56); the nesting is his |
| **B55** | the closed-form wall of the oblique band projector, its three radii, its signature census, and the fact that it is EP-free | Ye et al. have indefinite non-Hermitian QMT and put degeneracies at phase transitions; no closed form, no EP-free family, no census |
| **B59** | "goal scope ≠ admissible continuation" | no formula to match; the card grades it a rule of the atlas |
| **B121** | `{w₃ = 0} = A_shape ⊕ diag(t₁+t₂, t₁+t₃, t₂+t₃)` | its diagonal half is the Sylvester spectrum; the vanishing of the shape–shear coupling at the coplanar wall is not in any source |
| **B124** | an analytic oblique rank-one family whose metric wall sits where no eigenvalues meet | that this is *possible* follows from codimension counting; the family and the gap `3 + y/10` are his |
| **B155** | the coordinate Gram `diag(cos²ϑ, 1)` on the shape sphere | Montgomery has the round shape-sphere metric (`½, ½sin²θ`), a different object; the coordinate Gram is a two-line Jacobian stated nowhere |

Note what the seven have in common: **five are computations on a family he chose, one is a reading, one is an
identification.** Not one is a new general theorem. That is the shape of the whole sweep: the general
statements are classical, and what is distinctly his is the choice of object (the offset, the cross weight,
the cut sensitivity `S`), the computations on specific families, and the readings.

---

## Counts, and what this pass changed

**Class, 57 cards: (i) 7 · (ii) 26 · (iii) 23 · (iv) 1 · (v) 0.**

**Evidence, 57 cards: 39 rows now carry a quoted source** — 11 at tier V (read in the source's own text during
this audit; three of those from abstracts only, two from an earlier session), 27 at tier M (member-retrieved,
the artifact or locator checked here; one of those is a secondary attribution), **18 at L** (table above), and
one — B59 — resting on no source at all, because the rule it states has none.

**Before this pass the file disagreed with itself**: its first section carried nine cards with quoted sources,
and its "full sweep" section said only three of the 57 rested on a retrieved quotation. Both sentences were
about the same 57 cards. That is the defect this pass was for, and it is why every row now carries a tier.

**What changed in the classification, with the reason:**

* **B60 (iii → ii).** The source prints the equality criterion *and* the three-band converse failure. The
  kagome converse is not his.
* **B14 (iii → ii).** Every number and the ordering are Egan–Lineweaver's; the census reading is entered by the
  card as an interpretation, not as a result.
* **B68 (ii → iii).** Three limbs, each quoted, and a packaging that no source states.
* **B75 (iii → iv).** The sign bookkeeping is the tennis-racket theorem's; the conclusion is not, and with
  weights the middle need not cancel.
* **B57 (iii → ii), B56 (iii, unchanged).** Ye et al. print "a direction of zero metric length along which the
  system still moves"; that is the card's sentence, not a special case of it.
* **B46, B55, B155 (kept at i).** Each has a nearest classical statement that members proposed as a demotion.
  In each case the source states something adjacent — second-order retraction, indefinite non-Hermitian QMT,
  the round shape-sphere metric — and not the card's object. The nearest statement is now printed in the row,
  which is the honest form of (i).

**What this file does not claim.** No card in the 57 turned out to be a new general theorem, and none turned out
to be a straight copy: 26 are the known formula, 23 are known plus something of his, 7 are his. A card naming
no paper is a plate-and-method card, not an unattributed result, and (i) here does not mean "not in the
literature" — it means "no earlier statement of this object was found", which is a statement about a search,
with its tiers stated per row.
