# The ceiling on a Singer set's largest gap: what is ours, what is prior art, and why `2` is the end of this mechanism

Written 30 Nov, after reading Carter–O'Bryant–Tao's §1 remarks at the PDF (`COT`, arXiv:2610.36207).
The Fejér cap has been quoted in `STATE.md` §5, `ACCEPTED_2.md`, `proof.md` and
`SINGER_GAP_LITERATURE.md` §4 as a *contribution*. Two of those three claims survive contact with the
literature and one does not. This file fixes the ledger.

## 1. The cap, re-derived here (not taken from the record)

`D ⊂ Z_v` a `(v,k,1)` difference set, `v = q²+q+1`, `k = q+1`, `E = uD` for a unit `u`. Then
`|Ê(n)|² = q` for every `n ≠ 0`. Write `ψ = (1_B * 1_{−B})/h_q` with `B = {0,…,h_q−1}`; then
`ψ ≥ 0`, `ψ(0) = 1`, `supp ψ ⊆ [−h_q+1, h_q−1]`, `ψ̂ ≥ 0`, `Σ_n ψ̂(n) = v`, `ψ̂(0) = h_q`.
Fourier inversion gives, for every `a`,

$$S(a) = \sum_x \psi(x-a)\mathbf 1_E(x) \;\ge\; \frac{k h_q - \sqrt q\,(v - h_q)}{v},$$

which is positive once `h_q(k+\sqrt q) > \sqrt q\, v`, i.e. `h_q > T_q := \sqrt q\,v/(k+\sqrt q)`. So every
residue is within `h_q − 1` of `E`, and **every gap of every unit image is at most**

$$R_q \;=\; 2\lfloor T_q\rfloor + 1 \;<\; 2q^{3/2}+2 .$$

I checked the three steps of this derivation independently (the difference-set Fourier identity, the
Fejér normalisations `Σψ̂ = vψ(0)` and `ψ̂(0) = Σψ = h_q`, and the sublevel estimate), and I checked the
numerical claim against **exact** `Γ_max` computed over every unit image for `q = 2,3,5,7,11,13,17,19,23,29,31`
myself (`.scratch/fejopt/capcheck.py`), plus the project's own `Γ_max` table. The cap holds in every case,
with room to spare:

| `q` | `v` | `T_q` | cap `R_q` | `Γ_max` (exact) | `Γ_max/R_q` | `Γ_max/q^{3/2}` |
|---|---|---|---|---|---|---|
| 19 | 381 | 68.178 | 137 | 98 | 0.715 | 1.183 |
| 49 | 2451 | 301.000 | 603 | 357 | 0.592 | 1.041 |
| 64 | 4161 | 456.000 | 913 | 568 | 0.622 | 1.109 |
| 128 | 16513 | 1331.468 | 2663 | 1438 | 0.540 | 0.993 |
| 256 | 65793 | 3856.000 | 7713 | 3454 | 0.448 | 0.843 |

`Γ_max/q^{3/2}` drifts *down* over this range (`1.18` at `q=19` to `0.84` at `q=256`) while the cap stays
at `2q^{3/2}`, so nothing in the data approaches the cap. The cap bounds a quantity that is nowhere near
it — which is the point of §4 below.

One exact simplification: for a square `q = m²`, `(m⁴+m²+1)/(m²+m+1) = m²−m+1`, so

$$T_q = m(m^2-m+1) = m^3-m^2+m
\quad\text{is an integer, and}\quad R_q = 2m^3-2m^2+2m+1 .$$

(`q = 25, 49, 64, 81, 121, 169, 256` are the square cases in the table above; `T_q = 105, 301, 456, 657,
1221, 2041, 3856` matches.)

## 2. The correction: the constant `2` is not ours

This is the part the record had wrong. `SINGER_GAP_LITERATURE.md` §4 says the cap is "competitive with
the published `O(n^{3/4} log n) = O(q^{3/2}\log q)` ... same order, no log, explicit constant. That is a
small, checkable contribution". Two things are wrong with that.

**(a) COT's Corollary 1.6 already gives constant `2` for exactly this object.** Their Corollary 1.6: for
`γ = 1` (Sidon), `k ≥ 9`, if `A` is a `γ`-Golomb ruler with `diam(A) ≤ k² − b k^{3/2}` then
`max_ℓ (a_{ℓ+1}−a_ℓ) ≤ (4−b)k^{3/2} + 2`. A `(v,k,1)` difference set cut at its largest gap `Γ` is a
Sidon set of diameter `v − Γ = k² − (k−1+Γ)`, so `b = (k−1+Γ)/k^{3/2}`, and substituting:

$$\Gamma \le (4-b)k^{3/2}+2 \iff 2\Gamma \le 4k^{3/2}-k+3 \iff \Gamma \le 2k^{3/2} - \tfrac{k}{2} + \tfrac32 .$$

So the published theorem gives `Γ = 2q^{3/2} + O(q)` for a cut Singer set with no work at all. The
leading constant `2` is prior art; what the Fejér argument adds is the sharper lower-order term
(`−2q` against `−q/2`), an elementary proof, and the log-free form. In numbers:

| `q` | Fejér `R_q` | COT §Cor 1.6 route | Cilleruelo's claim | Fejér advantage over COT |
|---|---|---|---|---|
| 16 | 105 | 133.2 | 99.1 | 28.2 |
| 64 | 913 | 1017.1 | 741.1 | 104.1 |
| 256 | 7713 | 8113.0 | 5826.6 | 400.0 |
| 1024 | 63553 | 65121.0 | 46408.8 | 1568.0 |
| 4096 | — | — | — | `≈ 1.5q` |

Both proved bounds have `Γ/q^{3/2} → 2` (Fejér from below: `1.64, 1.78, 1.88, 1.94, 1.97` at
`q = 16, 64, 256, 1024, 4096`; COT from above: `2.08, 1.99, 1.98, 1.99`). So the honest description is:
**constant `2`, sharpened in the `O(q)` term, by an independent elementary route.**

**(b) There is a claimed constant below both, and it has a broken proof.** COT's remark after
Corollary 1.6, read at the PDF:

> "In the case of Sidon sets (that is, `γ = 1`), Cilleruelo [8] gave a result of this form without an
> explicit constant, and later [9] claimed the stronger bound `max_{1≤ℓ<k}(a_{ℓ+1}−a_ℓ) ≤ (2\sqrt2 −
> b)k^{3/2} + O(k)` with an incorrect proof. We suspect that the latter result is still true, and that a
> variant of our argument could extend that result to `γ`-Golomb rulers."

Run the same self-consistency on `2√2`: a cut Singer set would then have `Γ ≤ √2\,q^{3/2} + O(q)` — a
factor `√2` **below** the Fejér cap, and `1.4142·q^{3/2}` asymptotically. So the true ceiling for Singer
sets is somewhere in `[Γ_max, √2 q^{3/2}]`, with `Γ_max` currently at `0.84q^{3/2}`: the *published
proved* constant is `2`, the *conjectured* constant is `√2`, and the Fejér cap sits exactly on the proved
one. Improving `2 → √2` for difference sets would prove Cilleruelo's disputed claim in a special case.

**Not to be confused.** `2√2/3 = 0.9428090…` (the smoothing floor of the `N^{1/4}` lane, `L1_analytic/`)
and `2√2 = 2.8284…` (Cilleruelo's largest-gap constant) are unrelated quantities that happen to share an
irrational. Nothing in `L1_analytic/` bears on this file and nothing here bears on that floor.

## 3. Why `2` is the end of this mechanism (a Delsarte LP, computed)

Every bound of the shape in §1 comes from one object: a test function `ψ` on `Z_v` with

$$\psi \ge 0,\qquad \hat\psi \ge 0,\qquad \psi(0)=1,\qquad \operatorname{supp}\psi \subseteq [-R,R],$$

which certifies "every residue is within `R` of `E`" as soon as its mass `Ψ = Σψ` exceeds `T_q`. (Note
`ψ̂ ≥ 0` forces `ψ` symmetric, so there is no loss in restricting to symmetric `ψ`.) The Fejér triangle
has `Ψ = R+1`. The question — never asked in this lane — is **how much mass a function of this class can
carry per unit of radius**. That is a linear program: maximise `Ψ` subject to `ψ_j ≥ 0`,
`1 + 2Σ_j ψ_j cos(2πnj/v) ≥ 0` for all `n`.

Computed with HiGHS (`scipy.linprog`, exact-structure LP, `.scratch/fejopt/psi_max.py`):

* **The triangle is essentially optimal.** `Ψ_max(R) = R + 1 + ε` with `ε > 0` but `ε/(R+1)` shrinking
  fast: at `v = 4096`, `R = 6` and `12` the excess is `1×10⁻⁵` and `5×10⁻⁵`; at `v = 512, 1024, 2048`
  with `R ≈ 0.2√v` it is `3×10⁻⁴, 2×10⁻⁴, 1×10⁻⁴`. Across the 17 LPs run the excess fits `c·R³/v²`
  with `c` between `0.4` and `1.5`, so the *relative* gain is `O((R/v)²)`.
* In the Singer regime `R/v ≈ 1/√q`, so the relative gain is `O(1/q) → 0`. Concretely at `q = 64`
  (`v = 4161`, `R = 456`): `Ψ_max = 458.93` against `R+1 = 457`, i.e. `0.4%`, worth reducing the cap by
  about one unit in `R`.
* The trivial facts available without the LP are weaker: `ψ̂ ≥ 0` forces `ψ(j) ≤ ψ(0) = 1` for every `j`
  (sum `ψ̂(n)(1−cos(2πnj/v)) ≥ 0`, which gives `v(1−ψ(j)) ≥ 0`), hence `Ψ ≤ 2R+1` — a factor `2` worse
  than the truth. So the LP is doing real work, and the triangle is not merely the obvious choice.

**Conclusion, stated at its true strength.** No test function of this class can beat `Γ ≲ 2q^{3/2}` by
more than an `o(1)` relative amount. *Measured*, not proved — `Ψ_max = R+1+O(R³/v²)` is a numerical
statement I have not turned into a theorem. But it is enough to say that a swarm sent to improve the cap
by a better kernel would be sent to a closed door, and that `2 → √2` needs third-order structure
(`|Ê(n)|² = q` is only second-order data), not a better window.

## 4. What this leaves the lane

1. **The lower-bound target `Γ ≥ c q\ln q` is untouched.** The cap is `2q^{3/2}` and the target is
   `c q\ln q`; there is a factor `2√q/\ln q` of room. Nothing here obstructs `S1`.
2. **A new, clean, and *published*-adjacent open problem**: prove `Γ(uD) ≤ (√2+o(1))q^{3/2}` for some
   image of every Singer set — Cilleruelo's disputed claim in the difference-set case. §3 says it cannot
   come from a nonneg positive-definite test function.
3. **The record's phrasing is corrected**: `SINGER_GAP_LITERATURE.md` §4 now credits COT's Corollary 1.6
   for the constant and claims only the lower-order sharpening for this project.

*Provenance: the COT statements were read at the PDF (`.scratch/lit/cot.pdf`, 34 pp) on 30 Nov; the
Cilleruelo quotation is COT's own sentence, verbatim. The Fejér derivation is this project's
(`fejer_telescoping.md`), re-derived and re-checked here. The LP is mine, computed today.*
