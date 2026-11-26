# Edit 4 — the ladder spacing tolerance

**Where:** *The Weight Between and the Exit Line* v4, abstract (line 41: "the eigenvector residual is below
`8 × 10⁻¹²`, the spacing agrees to `2 × 10⁻⁸`, the phase to `4 × 10⁻⁷`") and §5.3's evidence list
(line 288: "the relative spacing error is at most `1.7 × 10⁻⁸` over 400 spacing pairs");
`paper/weight_between_exit_line_v4.tex`, 414 lines.

**Status: APPLIED** in the final pass (`.tex` md5 `cd444596…`, twelve-hunk patch). The abstract now reads "at
most `8.4 × 10⁻¹²` in the reference run … the spacing agrees to `2.5 × 10⁻⁸` and the phase to `7 × 10⁻⁷`",
§5.3 prints the same two protocol values, and the same treatment went to `s18`'s `7.2 × 10⁻⁷` → `8 × 10⁻⁷`
in §5.5 and in the status table.

**What an independent check found.** A clean transcription of Appendix B.1 at all 200 seeded points
(`N = 6000`, `L = 90`) reproduces 600 levels, 400 pairs, 16 outside, no filtered levels, 200/200
verdicts, and the eigenvector residual to the printed digit (`8.3705 × 10⁻¹²` against `8.37 ×
10⁻¹²`). The **spacing maximum comes out `2.42 × 10⁻⁸`**, above both printed figures. The phase
maximum stays inside its bound (`2.92 × 10⁻⁷` against `4.21 × 10⁻⁷`).

This is not an arithmetic error in the paper: the paper's own script produces its own `1.7 × 10⁻⁸`.
The tolerance is **implementation-sensitive at the 10⁻⁸ level** — the outliers are near-saturated
logits whose value moves with `L`, `N` and the BLAS threading. So the printed bound is the best case
of one implementation, not a bound the construction guarantees.

**Then a third implementation (24 Nov 2026).** The first rerun got `2.42 × 10⁻⁸` spacing and
`2.92 × 10⁻⁷` phase. A second independent rerun of the same script, on a different machine
(Python 3.12.14, numpy 2.5.3, mpmath 1.3.0), gets **spacing `2.22 × 10⁻⁸` and phase `6.59 × 10⁻⁷`**,
with the residual and the 200/200 verdict reproduced exactly. So the phase is *also* above its printed
`4.21 × 10⁻⁷`, by 57%, and it is above the `3 × 10⁻⁷` this edit first proposed to print. A bound that two
implementations exceed is not a bound; it is a reference value.

**Replace both figures with:**

> the spacing agrees to `2.5 × 10⁻⁸` and the phase to `7 × 10⁻⁷` on the tested levels
> (`N = 6000`, `L = 90`, single-threaded BLAS); both maxima are reference values for that protocol — the
> outliers are near-saturated logits whose value moves in the low digits with `L`, `N` and the
> linear-algebra backend.

And, separately, **the abstract contradicts the paper's own body**: line 41 says "the eigenvector residual
is below `8 × 10⁻¹²`", line 287 says it is "at most `8.4 × 10⁻¹²`", and the shipped
`outputs/s15_exit_ladder_v2.txt:2` prints `8.37 × 10⁻¹²`. All three sentences are about one number, so this
needs no rerun and no environment to refute — only reading two pages apart. Replace "below `8 × 10⁻¹²`" by
"at most `8.4 × 10⁻¹²` in the reference run", which is what line 287 already says.

**Why print the larger number:** a reader who reimplements gets `2.42 × 10⁻⁸`, and a paper that
claimed `1.7 × 10⁻⁸` would look wrong when it is merely tight. Printing the observed maximum with
its protocol is both honest and stronger — it says the construction is reproducible, not that a
particular backend is.

**What would justify tightening it again:** a stated convergence rule (`L`, `N` → ∞ with the
near-saturated points either resolved or excluded by a declared filter) and the residual recomputed
under it. Until then `2.4 × 10⁻⁸` is the honest figure.
