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

## 2. The correction: the constant `2` is not ours, and it is not the best known either

`SINGER_GAP_LITERATURE.md` §4 said the cap is "competitive with the published `O(n^{3/4} log n) =
O(q^{3/2}\log q)` ... same order, no log, explicit constant. That is a small, checkable contribution".
That undersells the literature on two counts and oversells the cap on one.

**(a) The dictionary that makes the whole diameter literature apply.** For a `(v,k,1)` difference set cut
at its largest gap, `diam = v − Γ` *exactly*. So a diameter bound **is** a gap bound on this family, and
every diameter theorem in the literature is a theorem about `Γ`. This is not a trick, it is the identity
`s_k = Γ + k − 1` read the other way, and it means the "largest gap" lane and the "diameter" lane are the
same lane on cyclically perfect rulers.

**(b) COT's diameter theorem, pushed through it, beats the Fejér cap.** Their Corollary 1.4:
`diam(A) ≥ k² − 1.89k^{3/2}` for every `k`, improved to `k² − 1.88607k^{3/2}` for `k ≥ 483`. With
`diam = k² − (k−1) − Γ`:

$$\Gamma \le 1.89\,k^{3/2} - k + 1 \quad(\text{all } k), \qquad
\Gamma \le 1.88607\,k^{3/2} - k + 1 \quad(k \ge 483).$$

Since `k = q+1`, the leading constant is **`1.89`**, not `2`. It crosses below the Fejér cap at
**`q = 97`** and stays below it: at `q = 256` it gives `7531` against Fejér's `7713`; at `q = 1024`,
`60 998` against `63 553`; at `q = 4096`, `491 538` against `516 225`.

**(c) Their largest-gap corollary is the weaker of their two theorems on this family.** Corollary 1.6
(`max_ℓ(a_{ℓ+1}−a_ℓ) ≤ (4−b)k^{3/2}+2`, `k ≥ 9`) is self-consistent here with `b = (k−1+Γ)/k^{3/2}`:

$$\Gamma \le (4-b)k^{3/2}+2 \iff 2\Gamma \le 4k^{3/2}-k+3 \iff \Gamma \le 2k^{3/2} - \tfrac{k}{2} + \tfrac32,$$

i.e. constant `2` again — the same as Fejér, and *worse* than their own diameter bound. So the ledger is:

| route | cap on a Singer image's `Γ` | valid for |
|---|---|---|
| **Fejér (this project)** | `2⌊T_q⌋+1`, `T_q = √q v/(k+√q)`; `< 2q^{3/2}+2` | every `q ≥ 2` |
| COT Cor 1.4 (diameter) | `1.89k^{3/2} − k + 1` | every `k`, so every `q` |
| COT Cor 1.4 (diameter, sharp form) | `1.88607k^{3/2} − k + 1` | `k ≥ 483` |
| COT Cor 1.6 (largest gap) + self-consistency | `2k^{3/2} − k/2 + 3/2` | `k ≥ 9` |
| Cilleruelo, claimed, **unproved** | `√2 k^{3/2} + O(k)` | `γ = 1` |

| `q` | Fejér | COT diameter | Cor 1.6 | Cilleruelo | best proved |
|---|---|---|---|---|---|
| 16 | 105 | 116 | 133 | 99 | **Fejér** |
| 49 | 603 | 619 | 684 | 500 | **Fejér** |
| 64 | 913 | 926 | 1 017 | 741 | **Fejér** |
| 97 | 1 737 | 1 737 | 1 893 | 1 372 | **tie**, first crossing |
| 256 | 7 713 | 7 531 | 8 113 | 5 827 | **COT** |
| 1024 | 63 553 | 60 998 | 65 121 | 46 409 | **COT** |

**So the honest statement of the Fejér cap is narrower than the record's.** It is the *best of the three
proved routes for `2 ≤ q ≤ 96`* — which is where most of this lane's data lives, and it needs no `k ≥ 9` or
`k ≥ 483` threshold — and it is superseded asymptotically by COT's diameter theorem. What it contributes
is an elementary, threshold-free proof and a better `O(q)` term in the range where it wins; it does **not**
own the constant `2`, and `2` is not the state of the art.

**(d) There is a claimed constant below all of them, and it has a broken proof.** COT's remark after
Corollary 1.6, read at the PDF:

> "In the case of Sidon sets (that is, `γ = 1`), Cilleruelo [8] gave a result of this form without an
> explicit constant, and later [9] claimed the stronger bound `max_{1≤ℓ<k}(a_{ℓ+1}−a_ℓ) ≤ (2\sqrt2 −
> b)k^{3/2} + O(k)` with an incorrect proof. We suspect that the latter result is still true, and that a
> variant of our argument could extend that result to `γ`-Golomb rulers."

Under the Singer dictionary, `(2√2 − b)k^{3/2}` with `b = (k−1+Γ)/k^{3/2}` halves to
`Γ ≤ √2\,k^{3/2} + O(k)` — `1.4142·q^{3/2}`, **below every proved route** (Fejér `2`, COT diameter
`1.89`, COT largest-gap `2`). So the true ceiling lies in `[Γ_max, √2q^{3/2}]` with `Γ_max = 0.84q^{3/2}`
at `q = 256`, and proving `√2` for difference sets would settle Cilleruelo's disputed claim in a special
case. §3 says how that cannot be done.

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

**Conclusion, stated at its true strength.** No test function of *this class* can beat `Γ ≲ 2q^{3/2}` by
more than an `o(1)` relative amount. *Measured*, not proved — `Ψ_max = R+1+O(R³/v²)` is a numerical
statement I have not turned into a theorem. Two things it does and does not say:

* It says a swarm sent to improve the Fejér cap with a better kernel would be sent to a closed door, and
  that reaching `√2` needs third-order structure (`|Ê(n)|² = q` is second-order data), not a better window.
* It does **not** say `2` is a barrier for the problem. COT's WT-triple mechanism already reaches `1.89`
  and `1.88607` (§2b) without any positive-definite test function at all. So `2` bounds *this* mechanism,
  and the fact that another mechanism beats it is the honest measure of how much a Fejér-type argument can
  ever be worth here.

One corollary worth stating because it fixes the lane's ceiling in the `N`-language: since
`h(k² − s) ≥ k` and `√(k²−s) = k − s/(2k) + O(s²/k³)`, a ruler of `k` marks with saving `s = Γ + k − 1`
gives `h(N) − √N ≈ Γ/(2k)`. Against the cap `Γ ≤ 1.88607k^{3/2}` that is **excess `≤ 0.943k^{1/2} = 0.943N^{1/4}`**,
so *even a perfect realisation of the cap* would only give `h(N) ≥ √N + 0.943N^{1/4}` — not `N^ε` for any
`ε > 0`, and not a refutation of Erdős 30. To refute the prize a Singer-based argument needs
`Γ ≥ k^{1+2ε}`, and the cap allows `2ε ≤ 1/2`. **The Singer route is capped at `N^{1/4}`, exactly where
the upper-bound side starts.** A gap theorem `Γ ≥ c q\ln q` translates to `h(N) − √N ≈ (c/2)\ln k`,
a logarithmic improvement and nothing more.

## 4. What this leaves the lane

1. **The lower-bound target `Γ ≥ c q\ln q` is untouched.** The cap is `2q^{3/2}` and the target is
   `c q\ln q`; there is a factor `2√q/\ln q` of room. Nothing here obstructs `S1` — but see the corollary
   above: `S1`, even proved, buys `h(N) − √N ≈ (c/2)\ln k`, a log and not a power.
2. **A new, clean, and *published*-adjacent open problem**: prove `Γ(uD) ≤ (√2+o(1))q^{3/2}` for every
   Singer set — Cilleruelo's disputed claim in the difference-set case, and the only route below the
   current `1.88607`. §3 says it cannot come from a nonneg positive-definite test function.
3. **The record's phrasing is corrected**: `SINGER_GAP_LITERATURE.md` §4 now credits COT's Corollary 1.6
   for the constant `2`, and does *not* claim the cap is the state of the art — COT's own diameter
   corollary beats it from `q = 97` onward. What the project keeps is the `2 ≤ q ≤ 96` range, an
   elementary threshold-free proof, and the closure result in §3.

*Provenance: the COT statements were read at the PDF (`.scratch/lit/cot.pdf`, 34 pp) on 30 Nov; the
Cilleruelo quotation is COT's own sentence, verbatim. The Fejér derivation is this project's
(`fejer_telescoping.md`), re-derived and re-checked here. The LP is mine, computed today.*
