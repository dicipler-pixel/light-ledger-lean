# Edit 4 — the ladder spacing tolerance

**Where:** *The Weight Between and the Exit Line* v4, abstract ("the spacing agrees to
`2 × 10⁻⁸`") and §B.1 (line 439, "the relative spacing error is at most `1.7 × 10⁻⁸` over 400
spacing pairs").

**What an independent check found.** A clean transcription of Appendix B.1 at all 200 seeded points
(`N = 6000`, `L = 90`) reproduces 600 levels, 400 pairs, 16 outside, no filtered levels, 200/200
verdicts, and the eigenvector residual to the printed digit (`8.3705 × 10⁻¹²` against `8.37 ×
10⁻¹²`). The **spacing maximum comes out `2.42 × 10⁻⁸`**, above both printed figures. The phase
maximum stays inside its bound (`2.92 × 10⁻⁷` against `4.21 × 10⁻⁷`).

This is not an arithmetic error in the paper: the paper's own script produces its own `1.7 × 10⁻⁸`.
The tolerance is **implementation-sensitive at the 10⁻⁸ level** — the outliers are near-saturated
logits whose value moves with `L`, `N` and the BLAS threading. So the printed bound is the best case
of one implementation, not a bound the construction guarantees.

**Replace both figures with:**

> the spacing agrees to `2.4 × 10⁻⁸` and the phase to `3 × 10⁻⁷` on the tested levels
> (`N = 6000`, `L = 90`, single-threaded BLAS); the spacing outliers are near-saturated logits and
> move in the eighth digit with `L`, `N` and the linear-algebra backend.

**Why print the larger number:** a reader who reimplements gets `2.42 × 10⁻⁸`, and a paper that
claimed `1.7 × 10⁻⁸` would look wrong when it is merely tight. Printing the observed maximum with
its protocol is both honest and stronger — it says the construction is reproducible, not that a
particular backend is.

**What would justify tightening it again:** a stated convergence rule (`L`, `N` → ∞ with the
near-saturated points either resolved or excluded by a declared filter) and the residual recomputed
under it. Until then `2.4 × 10⁻⁸` is the honest figure.
