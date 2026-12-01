# State of the work — 30 November 2026

One document, self-contained, for the whole session's findings. Everything below was either verified in this
workspace or is marked as unverified. The full tree, with every certificate and script, is on branch
`handoff/erdos30` of `dicipler-pixel/light-ledger-lean`.

---

## 1. Erdős 30 — the upper-bound lane (the floor)

**The claim.** `√(ab) ≥ 2√2/3` for every admissible Hou–Zhao kernel–boundary system — the floor of the
vector-valued smoothing method. Unrefereed, second-hand, previously untested.

**What is now known.**

* **The published record has moved, and this file must not imply otherwise.** The live optimisation-constants
  table (5a) now lists `0.942809048611`* [Nutz26, 27 Nov 2026] — a symmetric Hou–Zhao certificate at
  `n = 4096, m = 8192, L = 12`, with 98,305 exact 256-bit checks and a Lean 4.33.1 covering proof. The gap ratio
  it quotes, `63.96×`, is `(4096/512)²`, so it is the *same family* one generation further out; that is an
  independent confirmation of the family formula and it means the `n = 512` value below is **not** the current
  best. Likewise this project's own `0.9432684` certificate is beaten by [Mad26]'s `0.943260253` on the same
  `m=32, L=4` grid.
* **The number is not a mystery.** The project's certificate is the `n = 512` member of an explicit family
  whose optimum is ~~closed-form~~ asymptotically closed-form (**Corrected 1 Dec 2026 (housekeeping, see ERDOS30_MASTER_RECORD_v1 §8):** `S*(n)` is not exact: at `n = 2` the true optimum is `95/2 + Δ`, `Δ ≈ 1.9948×10⁻²³`, so `a + b = 2` fails at order `10⁻²³`; the limit `2√2/3` and every constant survive — `erdos30/L1_analytic/FLOOR_STRUCTURE.md`): `a = (4n²−1)/(3n²)`, `S* = 24n − n/3 + 1/(3n)`, `b* = (2n²+1)/(3n²)`,
  `γ² = 8/9 + 2/(9n²) − 1/(9n⁴)`. Hence `2√2/3 = lim γ(n)` exactly, and the certificate's `4.5×10⁻⁷` excess
  **is** that formula. Re-solved by QP at `n = 2, 3, 4`.
* ~~**The certificate's boundary vectors are exactly optimal** for its kernels, so a refutation must change the
  kernels or the weights, not tune `w`.~~ **Corrected 1 Dec 2026 (housekeeping, see ERDOS30_MASTER_RECORD_v1 §8):** exact optimality of `w` is **unproved** (the review reports unused positive entries whose removal lowers the energy by about `1.98×10⁻²⁵`; not verified here). The practical advice — tuning `w` gains nothing of size — stands.
* **The floor is a symmetric-kernel statement.** Drop symmetry and `γ = √(2/3) = 0.8165` is reachable — but
  symmetry is a hypothesis of Theorem 2.1, so that construction carries no theorem. Not a refutation.
* **Subclasses closed:** `m ≤ 4` with every `R` and `L` (certified `ab ≥ 0.8927`); ~~`m = 5, L = 1` (certified
  `ab ≥ 0.8921`)~~; `R = 1, m = 4`, all `L`; ~~the fully-tight spectral-factor class~~. **Corrected 1 Dec 2026 (housekeeping, see ERDOS30_MASTER_RECORD_v1 §8):** no file in this tree backs `ab ≥ 0.8921` at `m = 5, L = 1` or a spectral-factor certificate; the only stored `m = 5, L = 1` numbers are *upper* bounds (`0.9036085`, m3; `0.919923`, m8). Treat both as unbacked until a certificate file is added.
* **Two construction routes closed with exact numbers:** proportional boundary lifts give `ab ≥ 1`; the
  reflected lift has exact optimum `80/81`, flat in `L` (`0.98692` for every `L ≥ 3`).
* **One route killed as a matter of principle:** per-component arguments. An exact `m = 4, L = 2, R = 2`
  witness has an admissible mixture at `ab = 0.949` whose components do not individually cover, one of which
  would score `0.631` alone, and `ab < Σλ a_r b_r` — positive covariance, so "bound each component, then
  average" points the wrong way.
* **The claim's three equivalent forms:** `9(m+2S−2N)P ≥ 8`; `Φ ≥ Lm − m/2 + 4m/(9a)`; and the linear family
  `t·a + b ≥ 2√(8t/9)` for all `t`, tangent at `(a,b) = (4/3, 2/3)`.
* **A certified improvement of a published constant:** COT's `1.88607` improves to `1.8860636456` (a safe upper bound is `1.886063646`; `1.8860636` rounds the wrong way) by an explicit
  strong WT-triple (`4αβ = 3.5572360752 < 1.88607²`, `k₀ = 482.35 ≤ 483`), verified here in exact rationals.
* **The first effective version of the project's coefficient:** `h(N) ≤ N^{1/2} + 0.9428094912N^{1/4} + 0.4483`
  for all `N ≥ 35⁴ = 1 500 625`, by three Bernstein-certified rounds; `0.4455` at `10^8`, `0.4446` at `10^12`.
  Beats every published row that carries an additive constant, including COT's large-`k` `0.94304N^{1/4}+0.44466`.
* **A certificate the project built itself:** 16 kernels, 129 covering inequalities, `γ ≤ 0.9432684124591` (not `0.9432684`, which rounds the wrong way), beating
  Hou–Zhao's certified `0.9434926`; verified from the stored boundary matrix alone.

**What is not known.** The floor itself. Every route tried terminates at `3/2` or at `2` in the relevant
normalisations; nothing has ever gone below `8/9`; and nothing proves it. (A `3/2` that appears in the *gap*
lane below is a different quantity — and even there `3/2` turned out **not** to be the wall. See §2.)

**Retracted in this session.** A `√2 q^{3/2}` gap bound I derived for Singer sets — the substitution was
invalid (a bound on the largest *linear* gap does not bound the circular gap, which is the complement of the
cut). A `8/(9m²)` scaling conjecture, refuted by my own `m = 4` number. The claim that the certificate's
family saturates the optimum in `m`. And a statement that the multiplier orbit is where the difficulty lies.

---

## 2. Erdős 30 — the gap lane and the projection bound

**The `M(q)` quantity.** For the Singer `(v,k,1)` set `D ⊂ ℤ/v`, `M(q) = max_{d|v} max_{u∈(ℤ/d)*}
cyc_d(u·π_d(D))`. **`M` is a MAXIMUM over unit images, so it constrains no single image**: the earlier wording
here ("every unit image of the Singer ruler has largest gap `≥ M(q)`") was a category error, and an external
review refuted it with an exact instance (`q=277`: one image has gap `1507` against `M = 1612`). The original
statement was an existence claim; this summary had turned it into a universal one.

* **Computed for all 56 `p_min = 3` cases**, verified three times independently. Minimum `0.42830009` at
  **`q = 16`**; mean `0.7414`; median `0.7389`; `q = 277` gives `1.0348` and `q = 409` gives `1.0022`. The
  tail minima rise with the threshold: `0.590` past `q > 50`, `0.607` past `q > 100`, `0.633` past `q > 200`.
* **The split `p_min = 3 ⟺ q ≡ 1 (mod 3)` is a theorem**, not a pattern: `v = Φ₃(q)`, so any prime `p ≠ 3`
  dividing it has `ord_p(q) = 3`, hence `p ≡ 1 (mod 3)`; and `3 ‖ v` exactly when `q ≡ 1 (mod 3)`.
* **`M(q) ≥ (3/2 − O(1/k))·d*/k`, proved ~~twice~~ once for all prime powers and a second time for prime `q` only** (**Corrected 1 Dec 2026 (housekeeping, see ERDOS30_MASTER_RECORD_v1 §8):** the blocking-set route gives `3(p+1)/2` only for prime `p`; for non-prime `q`, Bruen and Blokhuis–Brouwer give ratio → 1) by unrelated mechanisms: `λ = 1` multiplicity packing, and
  the line-free blocking-set bound (Blokhuis 1994, `3(p+1)/2` for prime `p`). `λ = 1` alone **caps at `3/2`**
  with an explicit extremal gap multiset, so that relaxation is finished.

**`3/2` IS NOT THE WALL — withdrawn 30 Nov.** An external 35-page review (attached by the owner) proves a
strict improvement, and it is right; full record in
[`L2_instrument/lambda/CORRECTION_3HALVES.md`](erdos30/L2_instrument/lambda/CORRECTION_3HALVES.md). The
multiplicity-only relaxation caps at `3/2`, but **sums of 2–5 consecutive gaps are also ordered differences**
competing for the same capacity `n`, and imposing them forces `lim inf G/μ ≥ 3/2 + ε`. The chain: rescale by
`μ`, pass to a stationary limit `X_i ∈ [0,3/2]` with `EX = 1`; block capacity `ν_1+⋯+ν_h ≤ Leb` for `h ≤ 5`;
induction gives `ν_r = Unif[r−1/2, r+1/2]`; then `0 ≤ E|Σ_{j=0}^{5}Z_j|² = 6 + 30(−2/(3π)) = 6 − 20/π < 0`.
**Our three "independent confirmations" were three confirmations of one weakened object** — the same
propagation failure this project keeps producing.

* **It is effective, not merely asymptotic** (swarm m5): `M_d > (3/2+δ)d/s` with `δ = 10⁻⁷¹` whenever
  `q ≥ 24n/δ`, i.e. `q ≥ 72×10⁷¹` at `n = 3`. The boundary was probed: `δ = 10⁻⁷¹` passes (`R = 0.019249` vs
  `7/363`), `2×10⁻⁷¹` fails. `h = 5` is forced, and the margin is half-used, so `δ ~ 10⁻⁵¹` is available.
* **Six terms is now proved necessary** (swarm m1): the optimal frequency is `λ = 2x*` with `tan x* = x*`,
  `c_min = cos x* = −0.2172336`, energies `(h+1)(1+h c_min)`, and `h ≤ 4` admits no exponential
  contradiction. But **no `ε` follows from a longer horizon** without a quantitative stability estimate, so
  the review's `10⁻⁶⁰` stays unverified.
* **The relaxation cannot reach `2`** (m1): `T_n = n + U + ε_n` is a genuine stationary mean-one process with
  gaps in `[0,2]` whose block laws tile Lebesgue for every `h`. The `ε` is real but bounded; the logarithm
  needs algebraic or incidence information.
* **The residual is not a reduction** (m3): with `E_u(r) = Σ_i(g_i−r)_+` over cyclic forward gaps of `uP`,
  the lines disjoint from `S_u(r)` number exactly `n·E_u(r)` and `b(S_u(r)) = nr(q+1) − v + n·E_u(r)`. So the
  blocking-set form of the target *is* "some gap exceeds `r`", and geometry can only enter through coarse size
  bounds — where every known stability theorem stops strictly below `3(q+1)/2`.
* **The support second moment is closed, not open** (m8): support coverage moments are unit-dependent
  (`18` vs `20` at `q=7, d=19`) but the capacity-only quadratic certifies at most `d/s + 1 + o(1)`, ratio
  `→ 1 < 3/2`, so it is not a route to the wall. Details, verdicts and the independent checks:
  [`L2_instrument/lambda/SWARM_smx3fol7a.md`](erdos30/L2_instrument/lambda/SWARM_smx3fol7a.md).

* **Order-2 information is exhausted — for the fibre multiset.** Every coverage second moment of every dilate
  of the *multiset* is identical, `Σ_a C_u(a)² = (k+c_d)r + λr(r−1)` for every unit `u` (verified cell by
  cell). That is **false for the support** (see above), and the two objects must not be conflated. Likewise
  the line-intersection moments `Σ_x C_x = rk`, `Σ_x C_x(C_x−1) = r(nr−1)`, `Σ_x C_x² = r(q+nr)` are
  unit-independent and are a third object again.
* **`M(q) ≥ ⌈(d*/k)ln k⌉` is certified for all 98 composite `q ≤ 500`**, with the crossing at
  `≈1.6(d*/k)ln k`; the predictor `M ≈ (d*/k)(ln k + ln n_eff)`, `n_eff = φ(d*)/|Stab|`, is drift-free with
  ratio `[0.655, 1.006]`.
* **The target has moved to finite geometry:** `cyc_d(uπ_d(D)) ≥ r+1` iff `S_u`, an `m`-fold thickening of an
  arithmetic progression, is **not a blocking set of `PG(2,q)`**. The `ln k` needs three-point data at
  multiplicative ratios — `Sing(l)` information — which `λ = 1` does not determine. Note (m3, 30 Nov) that
  this reformulation is an *identity*, not a reduction: at the exact level it is the gap bound restated.

**Citations used and their status.** Blokhuis 1994 (Combinatorica 14, `3(p+1)/2`, prime `p`) — verified from
the zbMATH review. Bruen 1971 (`q+√q+1`, **square `q` only**) and Blokhuis–Brouwer 1986 (`q+√(2q)+1` general)
— verified from the same review. **None of the three papers was opened**; quote them with attribution.

---

## 3. What was checked against the literature, and what the record had wrong

* **Carter–O'Bryant–Tao, read at the PDF.** Their *largest-gap* corollary is not the right tool for a cyclic
  ruler (it bounds a linear gap, and cutting at the largest gap makes that gap the complement). Their
  *diameter* corollary, read through `diam = v − Γ`, gives `Γ ≤ 1.89k^{3/2} − k + 1`, which beats the project's
  Fejér cap from `q = 97` onward. So the Fejér constant `2` is prior art and not the state of the art; it is
  best only for `2 ≤ q ≤ 96`.
* **The frontier has a `k`-range.** `0.94349` for all `k` (Hou–Zhao); **`0.94304` for `k ≥ 483`**
  (COT Corollary 1.2). The record previously called `0.94349` "the frontier" without qualification.
* **`yang-mills-lean` is public and readable.** `CrossTheorem.gap_transfer_of_nonuniform_tail` exists
  (`TailGapTransfer.lean:55`), compiles here with axioms `[propext, Classical.choice, Quot.sound]`, and is a
  three-line real inequality with no Sidon content. The `6/79` citation is discharged and downgraded.
* **The corpus blocker is lifted.** The owner's 28 concept records are fetched from his public Drive and their
  text committed under `results/corpus/`. `Connection Energy` is **v15, 94 pages** (Zenodo 23787997), not the
  one-page `v7` I first read. Neither book and not the 94-page paper mentions the Sidon problem or `2√2/3`.
* **The transfer-tests package** reproduces exactly (2,319→294 dyadic, 3,166→659 AP, 358/2,517/15,116), with
  four corrections to how it was described: the `2,867` and `891` sets **overlap in 694** (union 3,064, not
  3,758); the graded-price counterexample is **pair-labelled**; `16,579` is the row count *after* dropping 26
  supplier-only rows; and the pass-boundary repair covers the new traces only.

---

## 4. The open items, in priority order

**Gap lane.** `3/2` is now known to be beaten, effectively but uselessly (`δ ~ 10⁻⁵¹`, `q ≥ 10⁵²`). What is
open is everything above that:

1. **A quantitative stability estimate at `L = 3/2 + δ`.** This is the single item that would turn the
   effective `δ` into a usable one, and the exponential optimum (`c_min = −0.2172`, `h = 5` minimal) is
   already the sharp constant for the test it feeds. Nothing in the tree supplies it.
2. **The `ln k`.** It cannot come from `λ = 1` *at* `3/2`, nor from the support second moment (closed, m8),
   nor from a truncated Ramanujan expansion (the `|S| ≥ 3` terms *are* collinearity), nor from size-only
   blocking/stability theorems (they stop strictly below `3(q+1)/2`). It needs three-point data at
   multiplicative ratios: a first-moment inequality `Σ_u W_r ≥ 1` at `r = (d*/k)ln k` would give `c = 1`, and
   the measured `r*/((d*/k)ln k) ∈ [0.89, 2.03]` says that route has slack.
3. **The multiplicative-covering dual**, now correctly stated, needs overlap control — the only multiplicative
   attack available. The union bound alone gives `r < φ(d)/k + 1`, weaker than `d/k`.
4. **The three 14-mark files** arrived on 30 Nov and are read; the arity-4 bound there does **not** give a
   four-mark ledger (4-locality is about the decision problem, and the arity-4 counting relaxation is vacuous).
5. **Attribution** is still blocked for the ~17 papers the Atlas names and the workspace cannot read; the
   Drive fetch closed most of that gap, not all of it.

**Upper-bound lane (the floor `√(ab) ≥ 2√2/3`).** Untouched by everything above and still the largest open
item in the tree: unproved, unrefuted, second-hand. It is now known to be exactly the limit of the project's
own certificate family, which makes it *sharp* but not proved; `inf ab(m)` over symmetric mixtures is unknown
for every `m ≥ 5`.
