# What each named source actually says, beside what the card says

For every Atlas card that names an earlier source: the card's statement, the earlier statement
**quoted from the source itself**, and how the two relate. A classification without a retrieved quote
does not belong here.

Classes: **(a)** same statement · **(b)** the card is the special case · **(c)** the card is stronger ·
**(d)** different object, same shape · **(e)** same result, different route · **(f)** loose.

## B6 — entropy of a free-fermion region

**The card.** `S = Σ_k H(ν_k)`, with `H` the binary entropy. Its own `say`: *"this is established
mathematics, imported with its hypotheses."*

**The source.** I. Peschel, *Calculation of reduced density matrices from correlation functions*,
J. Phys. A **36** (2003) L205–L208; arXiv:cond-mat/0212631. Primary TeX retrieved and quoted:

> `ρ = K exp(−Σ_k ε_k a†_k a_k)`  (eq. 8)
> `ζ_k = (e^{ε_k} + 1)^{−1}`  (eq. 11)
> `H′ = ln[(1 − C)/C]`  (eq. 12)
> "Due to its form, ρ is completely determined by the M × M matrix C."

**Class (b) — the card is the special case, and only just.** Peschel constructs the whole reduced
density matrix and works for number-conserving fermions, **pairing** (Bogoliubov: *"systems with pair
creation and annihilation which can be diagonalized by a Bogoliubov transformation"*), **coupled
oscillators** (*"in a similar way, one can treat systems of coupled harmonic oscillators"*) and
**finite temperature** (*"the results are also valid for systems at finite temperature"*). The card
evaluates one functional, `−Tr ρ log ρ`, in the number-conserving case.

**Why not (a).** Peschel never prints `S = Σ_k H(ζ_k)` and never says "binary entropy". The identity is
a one-step deduction from his eq. (8) — normalising gives each mode the state
`(1−ζ_k)|0⟩⟨0| + ζ_k|1⟩⟨1|`, whose entropy is `H(ζ_k)` — not a quotation. Calling it (a) would claim a
literal match that is not there.

## A join this close reading produced: the offset is Peschel's one-particle operator, traced

The exit paper's §2 defines `τ = Tr[log(I−C) − log C]`. Peschel's eq. (12) is `H′ = ln[(1−C)/C]`. Since
`C` and `I−C` commute and the trace is cyclic,

$$\tau = \operatorname{Tr} H',$$

i.e. **the offset is the trace of Peschel's one-particle operator** — the same object, one trace apart.
The empty/full probability reading (`τ = log P(N_A=0)/P(N_A=|A|)`) is the author's, and it follows from
the product spectrum; but the matrix-logarithm expression is already Peschel's `H′`.

## And a negative result that protects a claim

`X_A = B_C B_C*`, the quarter bound `0 ≤ X_A ≤ F_A ≤ ¼I`, the two-sided spectrum `X_A`/`X_B`, and the
census comparison appear **nowhere** in Peschel's four pages. So Peschel must not be read as the source
of Thm 3.1 merely because both start from a correlation matrix. (This is a full-text absence
observation, not a claim that the theorem is new to mathematics.)


## B27 — dissipation, length and the inverse-duration bound

**The card.** `W_diss ≈ ∫ λ̇_μ g^{μν} λ̇_ν dt ≥ L²/τ`, with the caption *"slow driving · L the length of the
path in the metric g · equality at constant speed"*, and its own `closed`: *"The identification of g with
the transport metric of the occupied subspace is the atlas's; here g is the friction of a dragged trap."*

**The source.** D. A. Sivak, G. E. Crooks, *Thermodynamic Metrics and Optimal Paths*, PRL **108** (2012)
190602. Accepted manuscript retrieved and quoted (§III, after Eq. 13):

> "For a fixed control parameter path, the corresponding thermodynamic length is independent of the time
> interval Δt and the relative control parameter velocities en route, and places a lower bound on the
> excess work, `W_ex ≥ L²/Δt`. By the Cauchy-Schwarz inequality, this bound is only realized for a protocol
> with a constant excess power."

P. Salamon, R. S. Berry, PRL **51** (1983) 1127, abstract:

> "the dissipated availability is given by the square of the length of the corresponding curve, times a
> mean relaxation time, divided by the total time of the process."

**Class (a) — same statement**, up to `g = ζ`, `τ = Δt`, and the excess-work-versus-dissipation
identification (which needs final equilibration; Sivak–Crooks state that condition and the card does not).
The bound, its Cauchy–Schwarz route and its equality condition at constant speed are all in the source.
Salamon–Berry have the same inverse-duration bound with the mean relaxation time displayed separately
rather than absorbed into the friction metric.

**What is his, and the card says so:** the identification of `g` with the transport metric of the occupied
subspace. That is exactly the card's `closed` sentence, and it is the part no source has.

**And what is *not* the same:** the audit's `4gS` speed limit is card **B208**, not B27. Read against
these papers it is class **(d) different object, same shape** — its `S = Tr[(C(I−C))⁻¹]` is a scalar
sensitivity of the cut's occupation covariance, not a friction tensor or a thermodynamic metric. B208
cites neither paper, so this is a scope note rather than a mis-citation.


## B1, B32, B60 — the quantum geometric tensor bound, and what saturating it means

**The cards.**
* B1: `4 det g ≥ |Ω|²`, with its own `say`: *"The bound is Cauchy–Schwarz on a 2×2 Gram matrix, and it
  inherits that hypothesis: definiteness of the pairing is what makes it hold."*
* B32: `|Ω| = 2√(det g)` — the two-band case saturates.
* B60: `k(n−k) = 1 ⇒ |Ω|² = 4 det g` (converse false), with *"The bound is tight exactly when the two
  projected tangent vectors are complex-parallel."*

**The classical statement.** All three are one fact about the quantum geometric tensor
`Q_ij = ⟨∂_i u|(1−P)|∂_j u⟩ = g_ij − (i/2)Ω_ij`, which is a **Gram matrix** and therefore positive
semidefinite. On two real parameters (`i,j = 1,2`) a Hermitian `2×2` matrix is PSD exactly when its
trace and determinant are non-negative, and

$$\det Q \;=\; \det g - \Omega^2/4 \qquad\text{identically,}$$

so `4 det g ≥ Ω²` **is** `det Q ≥ 0`. Verified symbolically: with `Q = [[a, b−iω/2],[b+iω/2, c]]`,
`det Q = ac − b² − ω²/4 = det g − ω²/4`, no identity assumed beyond the block form.

**Class (ii) — same formula, known**, and it is classical in the strongest sense: it is not a theorem
about the tensor, it is the positivity of a Gram matrix. Equality likewise: a `2×2` PSD matrix is singular
exactly when it has rank one, i.e. when the two projected tangent vectors `(1−P)∂_i u` are
**ℂ-linearly dependent** — Cauchy–Schwarz equality. So B60's criterion is the classical equality case,
stated for this object; and B32's saturation is forced because `k(n−k) = 1` makes the tangent space a
single complex line, so its Gram matrix cannot have rank two.

**What is his, in each card.** Not the inequality, the criterion, or the saturation. His are:
B1's *reading* (curvature is paid for out of the same capacity that measures distance — an
interpretation, and his `closed` correctly sends the non-Hermitian case to B23/B54/B91); B60's
**converse counterexample**, a chiral three-band kagome model at flux `π/2` per triangle saturating
across the whole zone with curvature present — a numerical finding about a specific model, not a
statement about tensors; and B32's framing as "no geometric slack".

**Evidence tier.** The algebra above is verified here (symbolic, exact). The attribution of `Q` and the
inequality to the literature is **NOT RETRIEVED**: the classical statement is that `Q` is a Gram matrix,
which needs no source, and I did not retrieve Provost–Vallée (1980) — where `Q` is introduced — to quote
the inequality's first appearance. What is certain without retrieval: nothing in these three cards is a
new theorem about tensors; what is theirs is the reading and the kagome counterexample.

## B42 — interlacing, and why a non-normal operator still has real spectrum

**The card.** `t_(k) < λ_k < t_(k+1) ⇒ σ(A) ⊂ ℝ` on the regular stratum: *"The secular roots interlace the
entries of T, one in each gap, so the spectrum stays real throughout the regular interior even though the
operator is plainly non-normal."*

**The classical statement.** The secular equation for a diagonal matrix plus a rank-one (or rank-`k`)
update: with `T = diag(t_1 < … < t_n)` and any rank-one perturbation, the eigenvalues are real and
**interlace** the `t_i`, one in each gap — the classical Cauchy-interlacing / secular-equation result. It
is a statement about a specific structured family, not about non-normal operators in general.

**Class (ii) — same formula, known**, with his own use of it: the card's point is that non-normality does
**not** imply a complex spectrum, and interlacing is the mechanism that keeps this family real. Verified
here: 199 of 199 random `diag + rank-one` matrices (rank-one update built from complex vectors, so plainly
non-normal) have real, correctly ordered spectra.

**Evidence tier.** The interlacing itself is textbook — no retrieval needed and none attempted; the
numerical check above is mine. What is his is the *consequence drawn*: that defectiveness is confined to
the boundary divisor and the interior is safe to compute in.


## B7 — where the Levine–Tristram signature may jump

**The card.** `σ_K(ω) steps ⇒ Δ_K(ω) = 0 and |ω| = 1`: *"can only change at roots of the Alexander
polynomial lying on it. May, not must … no claim runs in the other direction."*

**The source.** P. M. Gilmer, C. Livingston, *Signature jumps and Alexander polynomials for links*,
Proc. Amer. Math. Soc. **144** (2016) 5407–5417, doi:10.1090/proc/13129:

> "The signature function σ_L(ω) can have discontinuities only at roots of Δ_L(t)."

**Class (ii) — same formula, known**, and the card's "may, not must" is also in the source (their
Theorem 2.4 gives the jump as `2·mult mod 4`, so a root need not produce one).

**A citation gap, now fixed.** The card named Levine 1969 and Tristram 1969 — the papers that *define* the
signature — but the jump-locus statement is Gilmer–Livingston. Both are now in the reference field, with
the sentence quoted.

## B10 — the Riley polynomial's constant term

**The card.** `R_K(s,0) = unit · Δ_K(s²)`: *"The constant term in the deformation variable of the Riley
polynomial is the Alexander polynomial itself, up to a unit."*

**The source.** R. Riley, *Quart. J. Math. Oxford* **35** (1984) 191–208, and for the statement in the
form quoted, K. Jo, H. Kim, arXiv:2601.17433 (2026) §4: *"By Riley [17], the Alexander polynomial is
obtained when λ = 0 … up to a unit multiple."*

**Class (ii) — same formula, known.** Riley's own text was **not retrieved**; the statement rests on
Jo–Kim's attribution to him, which is a secondary source. Marked as such in the reference field.

## B49 — one locus, three names — and a wrong DOI that was mine

**The card.** `det Hess(potential) = adjoint torsion`, and its own `say`: *"The identity is a standing
conjecture, checked numerically far into the knot tables and proved for the two-bridge family computed on
here, so it is cited as input rather than claimed."*

**The sources, all three verified here.**
* The conjecture: T. Dimofte, S. Garoufalidis, *The quantum content of the gluing equations*,
  **Geom. Topol. 17** (2013) 1253–1315, doi:10.2140/gt.2013.17.1253.
* T. Ohtsuki, Y. Takata, *On the Kashaev invariant and the twisted Reidemeister torsion of two-bridge
  knots*, **Geom. Topol. 19** (2015) 853–952, doi:10.2140/gt.2015.19.853 — previously marked
  "citation not verified", now found.
* The two-bridge proof: S. Garoufalidis, S. Yoon, arXiv:**2411.03801** (2024), *"1-loop equals torsion for
  two-bridge knots"*, abstract: *"conjectured that it equals to the adjoint Reidemeister torsion. We prove
  this conjecture for hyperbolic 2-bridge knots by combining the work of Ohtsuki–Takata with an explicit
  computation."*

**Class (iii) — known, and his part is the framing.** "One locus, three names" (a degenerate Hessian, a
pole of the adjoint torsion, a branch point of the character curve) is his reading; the identity is
Dimofte–Garoufalidis's conjecture and the two-bridge case is **theirs, not his**, so the card's "proved for
the two-bridge family computed on here" needs that attribution to read correctly.

**The DOI was wrong, and the error was mine.** The provenance pass wrote the DOI of Dimofte–Garoufalidis's
*Quantum modularity and complex Chern–Simons theory* (CNTP **12**, 2018) into this card. I had chosen it by
matching the surname and the title keyword "quantum modularity" from memory, rather than from what the card
is about — and that paper contains no Reidemeister torsion at all. Corrected to the Geom. Topol. 2013
paper, and the row says so, because a wrong DOI is worse than a missing one: it looks verified.

## Status

| card | source | class | decided by |
|---|---|---|---|
| B6 | Peschel 2003 | **(b) special case** | Peschel builds the whole `ρ` including pairing, bosons and finite `T`; the card evaluates one functional of it |
| B27 | Sivak–Crooks 2012; Salamon–Berry 1983 | **(a) same statement** | `W_ex ≥ L²/Δt` with equality at constant excess power, quoted verbatim from the accepted manuscript |
| B1, B32, B60 | none named; classical | **(ii) same formula, known** | `4 det g ≥ |Ω|²` is `det Q ≥ 0` for a Gram matrix, identically; equality is rank one, i.e. complex-parallel. His: the reading and the kagome converse |
| B42 | none named; classical | **(ii) same formula, known** | secular-equation interlacing for `diag + rank-one`; his: the conclusion that defectiveness is confined to the divisor |
| B7 | Gilmer–Livingston 2016 (+ LeVine, Tristram for the definition) | **(ii) same formula, known** | "discontinuities only at roots of Δ_L(t)", quoted; his: the "may, not must" reading, also in the source |
| B10 | Riley 1984, via Jo–Kim 2026 | **(ii) same formula, known** | Alexander polynomial = constant term, up to a unit; Riley's text NOT retrieved, rests on Jo–Kim |
| B49 | Dimofte–Garoufalidis 2013; Ohtsuki–Takata 2015; Garoufalidis–Yoon 2024 | **(iii) known, extended** | the identity is DG's conjecture; the two-bridge case is proved by Garoufalidis–Yoon, not by him. His is the one-locus-three-names framing |

Rows for the other 47 are being collected; a row appears here only with its source quoted.
