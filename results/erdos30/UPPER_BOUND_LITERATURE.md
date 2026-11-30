# Erdős 30, the upper bound: the current record and the known techniques

Pulled 30 Nov before any upper-bound swarm, so the record is external rather than the project's summary of
it. Sources: `erdosproblems.com/30` (via the erdős-problems skill), the arXiv abstract page for 2607.01169
(read directly), and zbMATH records for the journal versions. **What I read myself** is marked ✓; what comes
from a zbMATH summary or review is marked accordingly.

## 1. The record, in order

Upper bounds of the form `h(N) ≤ N^{1/2} + c·N^{1/4} + O(1)`; the prize needs `c → 0` (indeed `N^{o(1)}`).

| `c` | who | where | note |
|---|---|---|---|
| `1` | **Erdős–Turán 1941**, independently **Lindström 1969** | classical | both give exactly `N^{1/2}+N^{1/4}+1` ✓ (database) |
| `0.998` | **Balogh–Füredi–Roy 2021** | — | ✓ (database) |
| `< 0.998` | **O'Bryant**, arXiv:2207.07800 → Ukr. Math. J. 76 (2025) 1352–1368 | doi:10.1007/s11253-024-02392-x | ✓ zbMATH record |
| `0.98183` | **Carter–Hunter–O'Bryant 2025** | Acta Math. Hung. 175 (2025) 108–126, doi:10.1007/s10474-024-01499-8 | ✓ zbMATH record; the value quoted as "current record" on erdosproblems.com |
| **`0.94349…`** | **Hou–Zhao 2026**, arXiv:2607.01169v3 (v1 Jul 2026, v3 Sep 2026) | abstract read directly ✓ | "improves the previously published coefficient `0.98183`" |
| `0.945` | **Carter–O'Bryant–Tao 2026**, arXiv:2610.36207 (Oct 2026) | zbMATH summary | `|A| ≤ N^{1/2} + 0.945N^{1/4} + 0.447` |
| `0.9428095` | **this project**, `L1_analytic/` | unpublished; exact replay | a *supplied* certificate, replayed here; see §4 |

So the published frontier is **`c = 0.94349` (Hou–Zhao, Sep 2026)**, and `erdosproblems.com` is stale — it
still reports `0.98183` as the record and its status line is dated 2025-08-31. Any claim made from that page
about "the current record" is out of date by two papers.

**The database can be cited for the statement, the prize, the tag set and the OEIS links; it should not be
cited for the record.**

## 2. Two things the project's board did not have

**(a) Carter–O'Bryant–Tao 2026 state the bound in the project's own language.** Their main result is a
*diameter* bound (zbMATH summary):

$$\operatorname{diam}(\mathcal A) \;\ge\; k^2\Big(\tfrac{1}{1+0.945/\sqrt k} - \tfrac{0.945}{\sqrt k}\Big) - 1,
\qquad\text{in particular}\qquad \operatorname{diam}(\mathcal A) \ge k^2 - 1.89\,k^{3/2},$$

and `diam ≥ k² − 1.88607 k^{3/2}` for `k ≥ 483`. That is exactly the board's saving formulation
`G(k) = k² − s_k` with `s_k ≤ 1.89 k^{3/2}`: **the best known upper bound on the saving is `1.89 k^{3/2}`,
improved to `1.88607 k^{3/2}` for `k ≥ 483`.** The prize is `s_k ≤ k^{1+o(1)}`, so the gap is a factor
`k^{1/2−o(1)}` and no more.

**(b) They also give distributional bounds** on `|a_ℓ − a_1 − (ℓ−1)(a_k−a_1)/(k−1)|` and on
`max_{1≤i<k}(a_{i+1}−a_i)` for `γ`-Golomb rulers with `diam ≤ (k²−bk^{3/2})/γ`. The second is an **upper**
bound on the largest gap of a near-optimal ruler — the mirror image of `S1`, which is a *lower* bound on the
largest gap of a Singer ruler. Nobody in this project has read that bound; it is the one item in the
literature that touches this lane's object from the other side.

Plus a survey that should be read before anything else: **Ruzsa, "Sidon sets from Erdős and Turán to
yesterday", J. Lond. Math. Soc. 114 (2026), doi:10.1112/jlms.70702** ✓ (zbMATH review by J. Rué). Its §3 is
exactly "refinements of the classical Erdős–Turán upper bound and recent progress on the second-order term".

## 3. The techniques, and where each one stops

1. **Counting with a sliding window (Erdős–Turán / Lindström).** `r(x) = #{(a,b) : a+b = x}` over a window
   of length `m`; `Σr² ≤ m(k+m−1)`; Cauchy–Schwarz over the `N+m−1` attainable sums. Gives `c = 1`. This is
   `A_upper_bounds/report.md` §1 in this repo, with its constants sharpened (`c = 1,2,3` on ranges, `c = 4`
   on intervals, and the integer refinement that buys exact `h(N)` to `h(375) = 23`).
2. **Optimising over a family of test functions** (BFR, O'Bryant, CHO). Choose a weight/window family,
   optimise its parameters, get `c < 1`. **This project proved the uniform-window family is closed**: for
   `B = {0,…,m−1}`, `V ≥ W²/m` with equality only at uniform, so no re-weighting of *that* family improves
   it — the improvement has to come from a genuinely different kernel.
3. **Vector-valued smoothing with boundary weights (Hou–Zhao 2026).** Several discrete smoothing kernels,
   each with boundary weights compensating endpoint effects, combined so the weighted combination satisfies
   finite *covering inequalities*; an 8-component candidate found by numerical optimisation and certified by
   exact rational arithmetic. They also prove that **averaging systems which each satisfy the inequalities
   individually cannot beat the best constituent** — so the only way forward inside the family is a
   *jointly* certified combination, which is what their certificate and this project's are.
4. **Convex programming over diameters (Carter–O'Bryant–Tao 2026).** MSC 2020 lists `90C25`, and the output
   is a diameter bound plus distributional statements — a different formulation from the `N^{1/4}`
   coefficient hunt, and the one that speaks the board's `s_k` language.

## 4. This project's position, stated precisely

* `L1_analytic/` holds an exact replay of a Hou–Zhao-type certificate at `γ = 0.9428094912`, i.e. **below**
  Hou–Zhao's own `0.94349` by `6.8×10⁻⁴`. Provenance: the certificate data was **supplied upstream**
  ("a November certificate supplied upstream (m1 of this run replayed it)"); the theorem is Hou–Zhao's; the
  verification is this project's. So the project does not currently *own* a record — it has verified someone
  else's better certificate.
* The claimed sharp floor of the entire vector-valued smoothing method is `2√2/3 = 0.9428090416`, from an
  **unrefereed** report (Akwei, quoted second-hand). The certificate sits `4.5×10⁻⁷` above it. If that floor
  is right, `c ≥ 0.9428` is the end of the road for this family and the prize needs a different method —
  which is what `L1_analytic/README.md` already concludes.
* **Nobody has checked that floor.** It is the single highest-leverage unverified statement in the tree: it
  decides whether the family is finished or has room, and it is a statement about a finite-dimensional
  optimisation problem, so it is checkable.

## 5. What a swarm must not redo

Closed, with the reason, and none of it should be re-attempted:

* the Erdős–Turán count and its integer refinements (this repo, `A_upper_bounds/`);
* re-weighting the uniform-window family (`V ≥ W²/m`, uniform is the unique optimiser);
* averaging individually-valid smoothing systems (Hou–Zhao's own theorem);
* finite-order moment rungs and the "polynomial-in-`r`" probes (this repo's `L2_instrument`);
* circular/Fourier invariants as a route to `k` (one homometric pair refutes the class);
* anything that only reaches the `N^{1/4}` ceiling — every interval-side instrument in this repo lands there.

## 6. Where the frontier actually is

Three live questions, in decreasing order of how much they could move:

1. **Is `2√2/3` the true floor of the vector-valued smoothing family?** Unverified, decision-relevant,
   finite-dimensional, and it decides whether `c` can go below `0.9428` by this method at all.
2. **Can the *diameter* constant `1.88607` be improved** (COT's `s_k ≤ 1.88607k^{3/2}` for `k ≥ 483`)?
   This is the formulation that maps onto the prize, and COT's convex-programming route is new.
3. **COT's upper bound on the largest gap of a near-optimal ruler** — the one literature item that touches
   this project's `S1` object from the opposite side. Reading it may say something about the gap lane.

*Nothing here implies the prize is near. The best `c` is `0.9435` where the prize needs `0`; the best `s_k`
is `1.89k^{3/2}` where the prize needs `k^{1+o(1)}`. The methods are closed at positive constants, and the
honest reading of §4 is that the current family is finished at `2√2/3` if the unrefereed floor holds.*
