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

## Status

| card | source | class | decided by |
|---|---|---|---|
| B6 | Peschel 2003 | **(b) special case** | Peschel builds the whole `ρ` including pairing, bosons and finite `T`; the card evaluates one functional of it |
| B27 | Sivak–Crooks 2012; Salamon–Berry 1983 | **(a) same statement** | `W_ex ≥ L²/Δt` with equality at constant excess power, quoted verbatim from the accepted manuscript |

Rows for the other 47 are being collected; a row appears here only with its source quoted.
