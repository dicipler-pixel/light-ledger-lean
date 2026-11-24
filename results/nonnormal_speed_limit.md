# The speed limit off the orthogonal locus

The paper's Thm 3.8 is stated for orthogonal projectors. The rest of the paper — §4 opened matter,
§5 the exit ladder, §6 the walls — lives on idempotents that are not self-adjoint, and WPMK's
Corollary "a record moves only as fast as the weight between" inherits the orthogonal hypothesis.
This note records what the bound becomes there. **It is not the printed bound.**

## What the corpus already has

`FAILURES.md` item A1, machine-checked as `Fit.MThm8_fails_without_orthogonality`: the path

$$P(c)=\begin{pmatrix}c&10\\ c(1-c)/10&1-c\end{pmatrix}$$

is idempotent for every `c`, `C = P(c)_{00} = c`, and at `c = 1/5`

$$\dot\tau^2=\frac{625}{16}=39.0625 \;>\; 4gS=\frac{5009}{200}=25.045 .$$

So the failure is on record and nothing here contradicts it. What was missing is what to replace it
with, and where exactly the printed proof stops working.

## The step that breaks

With `Q = I − P`, `F = EWE†`, `W = −(C(I−C))⁻¹`, and `X = Ṗ` (always `P`-off-diagonal):

$$\dot\tau=\mathrm{Tr}(FX)=\mathrm{Tr}\big(PFQ\cdot QXP\big)+\mathrm{Tr}\big(QFP\cdot PXQ\big).$$

The printed theorem needs `‖PFQ‖² = ‖QFP‖² = S`. In the orthogonal case

$$2S \;=\; \|PFQ\|_F^2+\|QFP\|_F^2 \qquad (1.6\times10^{-15}\text{ on random orthogonal cases}),$$

and off it the two sides have nothing to do with each other — median relative error `4.08`, worst
`55`, over 300 random idempotent cases. That single identity is the whole gap: `S` is *not* the norm
of the off-diagonal part of `F` once `P ≠ P*`.

## The valid bound, which costs one line

Two Frobenius Cauchy–Schwarz inequalities give, for **any** idempotent `P` and any velocity,

$$\boxed{\;\dot\tau^2\;\le\;2g\Big(\|PFQ\|_F^2+\|QFP\|_F^2\Big)\;}$$

because `|Tr(FX)|² ≤ ‖X‖²(‖PFQ‖²+‖QFP‖²)` with `‖X‖² = 2g`. Verified: max ratio `0.446` over
1,985 random idempotent cases in five sizes with non-Hermitian `H`, and `25.05 ≤ 926` on a direct
instance. On A1's witness the right-hand side is `5330.09`, comfortably above the violating
`39.06` — the repaired bound is loose there because `‖P‖ ≈ 10` inflates `‖PFQ‖`.

**It reduces to the printed theorem.** If `P = P*` then `‖PFQ‖ = ‖QFP‖` and `‖PFQ‖² = S`, so the
right-hand side is `2g·2S = 4gS`. So this is a genuine extension, not a weakening of the paper's case.

## The sharp constant — exact, and not a function of `C`

The supremum of `|Tr(FX)|²` over `P`-off-diagonal `X` is **not** the sum of the two separate block
projections — I wrote that, and it is wrong: for A1's witness it gives `0.2624` where the true value
is `19.4962`. The blocks of `X` are constrained to the ranges of `A ↦ PAQ` and `B ↦ QBP`, and those
ranges are not mutually orthogonal when `P ≠ P*`, so the cross terms are essential.

The correct statement is one orthogonal projection, onto the whole velocity space
`V = {X : X = PXQ + QXP}`:

$$K:=\sup_{\|X\|=1}\big|\mathrm{Tr}(FX)\big|^2=\big\|\Pi_V(F^*)\big\|_F^2,
\qquad\text{attained at } X=\Pi_V(F^*),$$

and the bound is `|τ̇|² ≤ 2gK`. Checked directly: with an orthonormal basis of `V` the identity
`|Tr(FX)|² = ‖X‖²K` holds at the maximizer (`380.1001380504` both sides, `n = 2`), and `K` matches
the closed form below to every digit.

**A one-parameter exact family, for real `b`.** For `P(c,b) = [[c,b],[c(1−c)/b,1−c]]`, `E = e₁`,
`t = c(1−c)`, `Δ = 2b⁴ + (2c−1)²b² + 2t²`,

$$K=\frac{b^4+t^2}{t^2\,\Delta},$$

with an explicit exact maximizer. At `b² = t` the matrix is orthogonal and `K = 2/t = 2S`, so
`2gK = 4gS` — the reduction to the printed theorem, inside the formula.

**It needs `b` real, and that is not a formality.** For complex `b` the printed form is wrong, and
provably so: at `c = 1/5, b = 2i/5` it returns `625/14 = 44.643`, while `‖F‖_F² = 625/16 = 39.063`
is an absolute upper bound on `K` (since `K = ‖Π_V(F*)‖² ≤ ‖F‖²`), and the true value is
`‖Π_V(F*)‖² = 25/2 = 12.5`. The repair is to read `β = |b|²` in place of `b²`: with `Δ` built from
`β`, the formula gives `12.5` to `1.8e-15`. For real `b` the printed form is exact (checked at
`b = 0.4, 1, 10` against the projection to `2e-13`).

**A1 is near-extremal, not extremal.** At `c = 1/5, b = 10`: `K = 122070625/6261266 = 19.4961570072`
and `2gK = 39.0625001797` against `τ̇² = 39.0625000000` — slack `9/50090128 = 1.797×10⁻⁷`, so the
utilisation is `1956645625/1956645634 = 1 − 4.6×10⁻⁹`. A1's velocity is therefore *not* the maximiser;
it misses it in the ninth digit. Consequently the printed bound understates the sharp one by `1.5597`
to eight digits, and **not** "exactly `K/(2S)`": `K/(2S) = 1.5596925605780` while
`τ̇²/(4gS) = 1.5596925534039`, a difference of `7.2×10⁻⁹`. Both round the same, which is exactly why
the error survived.

**No functional of `C` alone can be sharp.** The same `C = 1/5` with `b = 10, 1, 0.4 = √t` gives
`K = 19.4962, 16.6152, 12.5`. The best `C`-only repair is `K ≤ ‖[C(I−C)]⁻¹‖_F²`, valid and loose.

One further scope note: no Hermitian `H` generates A1's particular real velocity, although the sharp
constant over complex Hamiltonians still equals `K_V` — so A1 witnesses the size of the gap, not an
achievable flow of that kind.

What is still open is only the optimality *among* non-sharp `C`-only relaxations — which matters if
a paper wants a bound computable from the census alone, and not otherwise.

## What this does *not* touch: §5–6

Worth stating positively, because it was the thing most at risk. **Sections 5–6 of the paper do not
use the failed step.** Searching their text returns no `4gS`, no `S =`, no `τ̇`; the only "speed
limit" there is the status row of the closing table, which points at Thm 3.8 and its orthogonal
hypothesis. So the exit ladder is independent of the identity that breaks in A1.

And the one step of §5 that could have needed self-adjointness does not. Thm 5.2 claims
`[P,T]=0` for `T = ½{X + ½, H}` and a biorthogonal band projector `P = ½(I − h/E)`. With
`h² = E²I` and scalar `E` (the branch is `E² = −det h`, not `+det h`), `A := h/E` satisfies `A² = I`,
so `{A′,A} = 0`, and the symbol of the commutator —

$$[P,T]\;=\;\tfrac{i}{2}[P,h']-i\,h\,P',$$

once the `∂_k` term is kept — cancels identically to zero. Checked numerically to `5×10⁻⁹`, with the
wrong branch giving `‖A²−I‖ = 2.8`, so the identity is not vacuous. `H^T = H` is never used: this is
"`P` is a spectral projector of a gapped symbol", not a Hermiticity effect.

**One caution for anyone reproducing it:** a finite open chain is *not* a check. The finite-chain
spectral projector is not the Bloch band projector, and the commutator there carries a boundary term
(`≈0.6`, constant in `N`) that the infinite-chain statement does not have.

What remains unproved in §5–6 is what the paper already labels `[V]` and `[C]`: the physical
common-phase elliptic ladder, and a controlled finite-block/filter exit. Nothing new here.

## What this means for the papers

* Thm 3.8 and WPMK's corollary are **right as stated for orthogonal projectors** and must not be
  applied to §4–6 without the hypothesis. A1 already says this for MTOD eq. (4); this note says it
  for the whole branch and supplies the correct inequality.
* On the opened chain the census survives (Thm 4.1) but the offset is complex and `S` is not the
  norm of the off-diagonal part of `F`. Any sentence in §4–6 that reads "no faster than `2√(E_B S)`"
  needs either the orthogonal hypothesis or the repaired right-hand side above.
* The repaired bound is **valid but not yet sharp**; do not print it as an equality statement until
  the sharp constant is settled.

Reproduce: `python3 results/scripts/nonnormal_bound.py`; output beside it.
