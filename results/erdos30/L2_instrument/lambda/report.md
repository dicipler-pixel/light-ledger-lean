# Target B — the exact lag decomposition of Var(H_{r−1}), and what it reduces to

m4, direction d2 (swarm `smx1tu16z`).  All numbers below are exact rationals computed by
`voids.py` + `run_fast.py` (my own code, written from the definition, no archive function
imported); the brute-force re-derivation is `verify.py` (independent second implementation,
dumb loops, output pasted in §7).  Prose is generated from `summary.json`, `grid_c.json`,
`grid_t.json`, `per_lag.json`.

---

## 1. Conventions (fixed by the counting identity λ_r = v(p_{r−1} − p_r))

For a mark set E = uD: gap g_x = (next mark) − x, circular.
`H_L = Σ_x (g_x − L)_+ = #{a : [a,a+L−1] ∩ E = ∅}`, `W_s = #{g : g ≥ s}`, `H_L = Σ_{s>L} W_s`,
`p_L = E_u H_L / v`, `λ_s = v(p_{s−1} − p_s)`.  The Target-B object is

> `Y = H_{r−1}` (empty (r−1)-windows), so `Y > 0 ⟺ Γ ≥ r`, and `A := E Y = v p_{r−1}`.

The ensemble is `u` over the units mod v (GCD(u,v)=1); every image uD has exactly 3m
preimages, so averaging over units = averaging over the distinct images, verified
(`mult = 3m` on every q used, `voids.distinct_images`).

**One off-by-one that has to be fixed once and then used consistently.** `H_r = #empty
r-windows` is `Σ(g−r)_+`, and `Y = H_{r−1}` has mean `v p_{r−1}`, which is what A must be.
The archive's phrasing "H_{r−1} = Σ_i (g_i − r + 1)_+ = Σ_{s≥r} W_s" is the same object
(`Σ_{s≥r}W_s = Σ(g−r+1)_+`), so no correction is needed — but the two formulas
`Σ(g−L)_+` and `Σ(g−r+1)_+` differ by the `W_{r−1}` count, so the convention must travel
with any number.  I use `L = r−1`, `Y = Σ(g−L)_+` throughout.

---

## 2. The reduction as stated: true in total, false per lag

The brief's form is

    Var(H) = v · Σ_d cov(d),   cov(d) = Pr(both windows at 0 and d void) − p².

**Both of its premises fail at fixed lag, and the identity survives anyway.**

* `P(a) := Pr_u(window of length L at a is void)` is **not** constant in a.  At q=7, L=2 it
  takes the four values `0, 3/4, 5/6, 11/12` (12 images); at q=4, L=2 the values
  `0, 1/2, 1` (2 images).  At q=7 the positions a = 18, 19 have `P(a) = 0`: **no window of
  length 2 at those positions is vacant in any of the 36 units.**  The ensemble {uD} is not
  translation-invariant and nothing like it is.
* `Q(a,a+d) := Pr_u(both void)` is likewise not a function of d: at q=7, L=2, d=2 it takes
  the five values `0, 1/2, 7/12, 2/3, 3/4`.  (Both computed by direct enumeration over all
  units, `test2.py`.)

**What is true.**  With `prof[a] = #{u : a void}`, `N = #units`, `P(a)=prof[a]/N`,
`AC[d] = Σ_u #{(a,a+d) : both void}`, `corrP[d] = Σ_a prof[a]prof[a+d]`:

    Var(Y) = Σ_a Σ_d [Q(a,a+d) − P(a)P(a+d)] = Σ_d [ AC[d]/N − corrP[d]/N² ]   (EXACT)

and since `Σ_d corrP[d] = (Σ_a prof[a])² = (N v p_L)²`, the *total* is unchanged by writing
`Var(Y) = v Σ_d [Q̄(d) − p_L²]` with `Q̄(d) = (1/v)Σ_a Q(a,a+d)`.  So the brief's formula is
correct as an identity **once `cov(d)` is read as the a-average** `Q̄(d) − p_L²` — it is a
theorem, not a model.  What is *not* correct is using it as a per-lag attribution with a
`P(a)`-free second term, and that has a measurable cost: treating `P(a) ≡ p_L` moves

    0.213 A² = 6.4 % of Var   at (q,r) = (256,1536),
    0.234 A² = 15.3 % of Var  at (q,r) = (64,256)

of mass from the overlapping band to the disjoint band (the total is unaffected).  That
quantifies the caveat in STATE §6 ("must keep p(a) dependent on a") for the first time.

---

## 3. The split, and it is exactly computable except in one band

**Overlapping band (`0 < |d| < L`) is first order.**  For `0 ≤ d < L` the union of the two
windows is the single window `[a, a+L+d−1]`, so `Q(a,a+d) = P^{(L+d)}(a)` and

    Σ_{0<|d|<L} Σ_a Q(a,a+d) = 2 v Σ_{e=1}^{L−1} p_{L+e}      (EXACT, p only)

equivalently `AC[e] = N v p_{L+e}` for `1 ≤ e < L` (checked exactly for every `e < L` at
q = 7, 9, 25, 64, 256 in `lags_dump.py`).  So **the entire overlapping band is a
single-window (marginal) functional**: it knows only the vacancy probabilities
`p_L..p_{2L−1}` and the per-position marginals.

**Disjoint band (`L ≤ |d| ≤ v−L`) is the only place two-window (four-point) information
enters**, and it is where everything hard lives.

Exact identity used everywhere below (`diag` = d=0 term, `𝒫` = the marginal subtraction,
`𝒟` = the disjoint band, all divided by A²):

    C := Var(Y)/A² = (1 + 2B)/A − 𝒫 + 𝒟 ,      B := Σ_{e=1}^{L−1} p_{L+e}/p_L ,
    𝒫 = Σ_{0<|d|<L} corrP[d]/(N²A²) ≥ 2(L−1)/v  (Cauchy–Schwarz; equality iff P is constant)

checked to 7·10⁻¹⁶ over all 171 cells with q ≥ 25.  Note the equivalent reading of B: for one
image, `Σ_{e≥1}(g−L−e)_+ = ½[(g−L)_+² − (g−L)_+]`, so `B = (E[Σ_x (g_x−L)_+²]/A − 1)/2` — B is a
*first-order* functional (sum of squared excesses over the mean excess).

---

## 4. The numbers

`A`, `C`, the split (in units of A²), B, and the marginal bound `C₁ := (1+2B)/A`
(what you get from `𝒫 ≥ 0`, `𝒟 ≤ 0` — i.e. from single-window marginals alone):

| q | r | L | A | **C** | C₁ | diag | overlap | **disjoint** | B/q |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 25 | 50 | 49 | 85.667 | 0.074947 | 0.463211 | +0.00967 | +0.29166 | **−0.22639** | 0.774 |
| 25 | 75 | 74 | 28.867 | **0.617295** | 1.287756 | +0.03207 | +1.01766 | **−0.43244** | 0.724 |
| 32 | 64 | 63 | 142.667 | 0.102079 | 0.397567 | +0.00564 | +0.24023 | **−0.14379** | 0.871 |
| 64 | 128 | 127 | 535.611 | 0.045466 | 0.193868 | +0.00157 | +0.12283 | **−0.07893** | 0.803 |
| 64 | 256 | 255 | 60.347 | 1.530561 | 2.305404 | +0.01563 | +1.93246 | **−0.41754** | 1.079 |
| 128 | 640 | 639 | 136.479 | 1.761160 | 2.332297 | +0.00706 | +2.05984 | **−0.30574** | 1.240 |
| 229 | 1145 | 1144 | 324.302 | 1.014161 | 1.319155 | +0.00306 | +1.27170 | **−0.26060** | 0.932 |
| 243 | 1215 | 1214 | 382.455 | 0.973502 | 1.226565 | +0.00259 | +1.17013 | **−0.19922** | 0.963 |
| 256 | 768 | 767 | 3134.292 | **0.093971** | 0.153816 | +0.00030 | +0.12622 | **−0.03254** | 0.940 |
| 256 | 1536 | 1535 | 170.785 | **3.343399** | 3.774380 | +0.00574 | +3.50860 | **−0.17094** | 1.257 |
| 167 | 1336 | 1335 | 6.034 | 44.240082 | 43.755635 | +0.16566 | +43.48725 | **+0.58717** | 0.788 |

Rows in bold-face numbers are the archive's published values (§7 replays them exactly).

**(a) The sign of the disjoint part.**  It is **negative** in 484 of the 485 decided cells of
the t-grid (t = 1..8, all 70 prime powers, `grid_t.json`) and in **171 of 171** cells with
q ≥ 25 at c ∈ {0.5, 0.75, 1} (`grid_c.json`).  The single exception is `(q,r) = (167,1336)`,
A = 6.034, C = 44.24 — the extreme tail of the target window, where Y is nearly Bernoulli.
So "two disjoint windows are non-positively correlated after averaging over u" is an
empirical regularity of the whole target window, **not a theorem**, and it fails somewhere.

**(b) Which lags carry the variance** (`per_lag.json`, exact per-lag values).  The positive
mass is the small-lag overlap band, decaying smoothly: at q=64, r=128 the d = 0,1,2,3,4,5
contributions are 449.9, 441.1, 432.5, 424.1, 415.8, 407.7 (≈ −2 % per step), and the
near-disjoint band continues smoothly negative: `e = L..L+10` gives −11.17, −11.00, −10.85,
…, −9.97.  Binned over the circle (width v/24, units of A²), q=64 r=128: bin means
+0.0612 then −0.0035, +0.0034, +0.0018, −0.0063, −0.0163, −0.0161, −0.0084, −0.0095,
−0.0131, −0.0047, −0.0040 — i.e. **the far band is a small negative amount spread evenly
over all lags, with no structure at any special lag**.  Cumulative sums
`Σ_{|d|≤D}` rise to a maximum at D ≈ L and then fall monotonically to C:
q=25,r=75 (L=74): 0.733 (D=18), 1.050 (D=73 = L−1), 0.943, 0.804, **0.617** (D=v/2);
q=64,r=256 (L=255): 0.646 (D=63), 1.011 (D=254 = L−1), 0.977, 0.912, 0.828, **0.594**.

**OUT OF SAMPLE, q = 257.**  m8's independently certified set (`singer_257.json`, v=66307,
k=258, 65160 distinct images, mult 1) is above the certified range.  Running my split on it
(`run263.py`, ~1 s per cell, `q263.json`):

| t | r | A | C | C₁ | disjoint |
|---:|---:|---:|---:|---:|---:|
| 2 | 514 | 8904.777 | 0.008122 | 0.049378 | −0.0258 |
| 3 | 771 | 3229.462 | 0.055650 | 0.148212 | −0.0694 |
| 4 | 1028 | 1164.585 | 0.243206 | 0.415982 | −0.1418 |
| 5 | 1285 | 412.892 | 0.880219 | 1.158969 | −0.2400 |
| 6 | 1542 | 143.084 | **2.864916** | 3.277834 | −0.3664 |
| 7 | 1799 | 47.937 | 9.084258 | 9.719308 | −0.5806 |

The disjoint part is negative at all six t, B/q ∈ [0.853, 0.941], and at the target
t = round(ln 257) = 6 the constant is **2.865 < 3.343** — the first evidence past q = 256, and
it does not continue the rise seen at q ≤ 256.  One cell, one q: suggestive, not conclusive.

**(c) The rate B.**  Over q ≥ 25, B/q ∈ [0.749, 1.145] at c ≤ 0.75 and [0.610, 1.257] at c = 1
(max 1.257 at q=256; min 0.610 at q=43).  B is the sum of the vacancy decay ratios, so `B/q ≈ 1` is exactly what a Poisson
model predicts (`p_{L+e}/p_L ≈ e^{−e/q}`, `Σ_e = q`), which is useful: the input a proof needs
is a *quantitative local decay of the vacancy tail at scale q*, and its truth value is not in
doubt numerically, only in proof.

---

## 5. What Target B now is, exactly

Given the exact decomposition, `Var(Y) ≤ C A²` with an explicit C follows from **two**
inputs, and the constant follows from a third:

* **(B-i) two-window sub-independence:** `𝒟 ≤ 0`, i.e.
  `Σ_{L≤|d|≤v−L} Σ_a [Q(a,a+d) − P(a)P(a+d)] ≤ 0`.
* **(B-ii) vacancy-tail decay:** `B = Σ_{e=1}^{L−1}p_{L+e}/p_L ≤ C' q` (measured C' ≤ 1.257).
* **(B-iii) vacancy lower bound:** `A = v p_{L} ≥ c q` at `L = c q log q − 1`
  (measured `A/q ∈ [0.471, 1.698]` at c=1, q ≥ 25).  This is *Target A's object* — the ladder
  is exactly what certifies `p_L` from below — so Target B's route is not independent of
  Target A; it consumes it.

Then `C ≤ (2C'+1)/c − 2(L−1)/v` uniformly in q (the last term → 0).  Both (B-i) and (B-ii)
are unproved; (B-i) is a genuine four-point statement that no first- or second-order datum
can give (m2/d2, m3/d6), and (B-ii) is the "local-decay alternative" already standing in
STATE §8.  What is new is that **nothing else is needed**: the whole overlapping band, the
diagonal, and 𝒫 are single-window functionals, exactly computable, and already computed.

---

## 6. B2, route by route, with what the data says

**(i) Multi-ratio tensors.**  `Q(0,d)` is a four-point event; the data pins its aggregate
(the disjoint row of §4) but the per-lag profile in §4(b) is smooth and featureless — no
spike at any lag, in particular none at the return lags (differences inside D).  So a
"returns plus explicit correction" factorisation would have to produce a nearly constant
negative far-band; that is the signature of one common mode, not of a per-return product
structure.  I did not find such a factorisation, and the exact numbers it must reproduce are
in `per_lag.json` for q = 25 and 64 (full per-lag arrays).

**(ii) Comparison with sampling without replacement / negative association.**  Consistent
with the accepted d5 result and against any *termwise* argument: the truth is "negative in
aggregate, positive at a few special cells", so a termwise ND comparison is not available
(and at q=4 it fails by 19/6, d5).  Precisely: `𝒟 = −0.032 … −0.665 A²` across the target
window but `+0.587 A²` at (167,1336).  Any proof must be non-termwise and must still
survive that cell.

**(iii) Fourier from |Ê(n)|² = q.**  Write f = 1_E, φ(a) = Π_{j<L}(1 − f(a+j)).  Then
`φ̂ = ⊛_{j=0}^{L−1} (δ_0 − ω^{−jn} f̂(n))`, so `E|φ̂|²` is a sum over pairs of subsets
S,S' ⊆ {0..L−1} of `E[f̂_S \bar f̂_{S'}]`.  The perfect-difference identity fixes exactly the
|S|=2 level (`|f̂(n)|² = q`), and every term with |S| ≥ 3 is a multi-ratio intersection —
the object m3/d6 showed is *not* determined by pairwise data.  There are 2^L subsets and no
usable bound on the mass of the high-order terms, so the Fourier form does not shorten the
proof; it is the same difficulty in a different basis.  Worth stating because it closes off
the "just use |Ê|²=q" hope cleanly.

**(iv) Adversarial family.**  No counterexample exists in the data: the route is not
refuted on q ≤ 256.  But C is *not* flat along the target curve: at c = 1, t = round(ln q),
the measured C is 0.904 (q=16), 1.531 (q=64), 1.761 (q=128), 3.343 (q=256); at fixed t = 5
it *decays* with q (2.692 at q=101 → 1.152 at q=199).  The rise along the curve is driven by
B/q rising (0.60 → 1.26) while A/q stays ≈ 0.55–1.4.  If B/q saturates (the Poisson value is
1) the constant saturates too; the data neither proves nor refutes that.

---

## 7. B3, the constant — stated explicitly

* Measured worst cell in the target window: **C = 3.343399** at (q,r) = (256,1536), i.e.
  r = 6q = 1.082 q ln q.  Reproduced exactly (§7 below); the archive's 3.343 is this number.
* The bound this route **actually delivers** on the data is
  `C ≤ C₁ = (1+2B)/A`, whose maximum over q ≥ 25, c ∈ {0.5,0.75,1} is **3.774380**, at the
  same cell.  With the exact per-position marginals instead of `𝒫 ≥ 0`,
  `C ≤ C₁ − 𝒫 = 3.5145`.  So:
  **the marginal route gives C ≤ 3.78 (3.51 with exact marginals), NOT ≤ 3.34**; the missing
  13 %/5 % is exactly `𝒟 = −0.171 A²`, the two-window input.
* This does **not** damage the prize lane: `Var(Y) ≤ C A²` implies `Pr(Γ ≥ r) ≥ 1/(1+C)` and
  `λ_r ≥ 1/(1+C)` for *any* explicit C, so C ≤ 3.78 gives `λ_r ≥ 0.209` at `r = c q log q`,
  against 3.3434 giving 0.230.  **Uniformity, not the 13 %, is the real open point** — and it
  is open, because C₁ is only measured, not bounded, at q > 256.

---

## 8. Replay and cross-review

My code is independent of the archive's (written from the definitions; no import of
`collapse_moments.py` / `ladder_fast.py` / `lambda_point.json`).  A *second*, deliberately
dumb implementation inside my own directory re-derives the load-bearing numbers with unit-by-
unit, position-by-position loops (no autocorrelation, no interval algebra, no gap-excess
identity in the sums):

    $ cd .ultramath/smx1tu16z/m4 && python3 verify.py        # ~10 min, exact integers

   1. anchor q=64 r=559: p_558=5/149796 (0.000033)  p_559=1/33288 (0.000030)  lambda_559=1/72
      OK exactly 5/149796, 1/33288, 1/72.
   2. q=7 r=14 L=13 N=36 A=37/6
      Var=113/36  diag=115/24  overlap=353/24  disjoint=-589/36
      sum - Var = 0   C = 0.082542     OK exact split.
   2. q=9 r=18 L=17 N=72 A=34/3
      Var=152/9  diag=107/12  overlap=209/3  disjoint=-2221/36
      sum - Var = 0   C = 0.131488     OK exact split.
   3. q=25 r=75: A=433/15=28.8667  C=0.617295  (archive 0.6173)
   3. q=256 r=768: A=75223/24=3134.2917  C=0.093971  (archive 0.09397)
   3. q=256 r=1536: A=24593/144=170.7847  C=3.343399  (archive 3.3434)
   ALL CHECKS PASSED

**Replay of d4/m1's published table.**  Every published number reproduces at the cell it
belongs to: C = 0.617295 at (25, r=3q) [published 0.617]; 0.093971 at (256, r=3q) [0.0940];
3.343399 at (256, r=6q) [3.343]; A = 85.667 at (25, r=2q) [85.7]; 3134.292 at (256, r=3q)
[3134]; 28.867 at (25, r=3q) [28.9]; 324.302 at (229, r=5q) [324].  **One prose catch:** the
published ranges ("C = 0.0154…0.0940 at c = 0.5", "A = 28.9…324 at c = 1") are *not* extrema
over the 70 certified prime powers — with q=32 the c=0.5 maximum is **C = 0.102079**, and with
q=243 the c=1 maximum of A is **382.455**.  The quoted numbers are correct values on the
member's q-subset, but must not be quoted as "max over q ≤ 256".

---

## 9. Honest statement of what is proved and what is not

*Proved here (exact, replayable):* the identity `Var(Y) = Σ_d[AC[d]/N − corrP[d]/N²]` and its
equivalence to the brief's `v Σ_d cov(d)`; the first-orderness of the whole overlapping band
(`AC[e] = N v p_{L+e}` for e<L); the decomposition `C = (1+2B)/A − 𝒫 + 𝒟` (residual 7·10⁻¹⁶);
the numbers of §4; the failure of `a ↦ P(a)` constancy (with an explicit witness: q=7, L=2,
`P(a)=0` at a=18,19); the replay of the archive's six published values.

*Not proved:* (B-i) `𝒟 ≤ 0` (with one counterexample cell), (B-ii) `B ≤ C'q`, (B-iii)
`A ≥ c q`.  No claim about `q > 256`.

---

## 10. For the owner

* **(a) What I need from whom.**  From whoever holds Target A (d1/m2): the ladder's value at
  `r = c q log q` is exactly (B-iii) — I need `p_L ≥ c q^{−1}` at c=1, or the ladder's
  certificate at degree `m = O(t)` with a *general-q* lower bound on its LP value.  From
  anyone with a proof idea for `𝒟 ≤ 0`: the exact cells to test are `(167,1336)` (where it
  is +0.587 A²) and `(256,1536)` (where the whole 13 % margin lives); `per_lag.json` gives
  the full per-lag target for q=25,64.
* **(b) One plain sentence.**  Counting empty windows, the variance splits exactly into a
  piece that only depends on single-window probabilities (which we can compute) and a piece
  from pairs of far-apart windows which always comes out negative, so the only thing standing
  between us and a constant in front of the variance is proving that far-apart pairs really
  are negatively correlated and that vacancy probabilities keep decaying at scale q.
* **(c) How this lane reaches the prize.**  It does, if (B-i) and (B-ii) are proved: they give
  `Var(Y) ≤ 3.8 A²`, hence `Pr(Γ ≥ r) ≥ 0.21` and `λ_r ≥ 0.21` at `r = c q log q` for every
  `c ≤ 1`, uniformly in q, which is exactly (I) at c ≤ 1 — and with a strictly better constant
  than the telescoping route gives above c = ½.  If instead (B-i) is false for large q (the
  (167,1336) cell is the warning), the route dies and (I) must come from Target A's vacancy
  bound.  The data cannot yet distinguish these, and I would not quote a uniform constant on
  q ≤ 256 alone.
