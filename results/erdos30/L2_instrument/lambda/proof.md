# TARGET A2: the ladder saturates at a computable degree — and it is `O(t)` on the whole data range

`m7 / d7`, swarm `smx1tu16z`.  Everything below is proved or computed exactly; nothing is imported
from a repo module.  Scope is stated in §6 and is the honest part of the note.

Conventions: `D` a `(v,k,1)` difference set in `Z_v`, `k(k-1) = v-1`, `v = q^2+q+1`, `k = q+1`;
`u` a unit of `Z_v`, `uD = {ud mod v}`; gaps `g_i` cyclic with `sum_i g_i = v`;
`W_r = #{i : g_i >= r}`, `H_r = sum_i (g_i - r)_+ = #{a : [a,a+r-1] meets no point of uD}`;
`N_a = #(uD cap [a,a+r-1])`; `p_r = Pr(N=0)`, `lambda_r = E W_r`;
`maxN_r = max_{u,a} N_a`, `Gamma = max_{u,i} g_i`.
Ladder LP: `value(m) = max c.F  s.t.  sum_j c_j (n)_j <= -1 (n = 1..k)`, `F_j = E[(N)_j]`;
`value(m) <= p_r` for every `m`; `m_c` = least `m` with `value(m) = p_r`; `eff(m) = value(m)/p_r`.

---

## 1. Lemma (distinct pair distances)

**L1.** Let `E = uD` be any unit image of a `(v,k,1)` difference set.  The map
`{x,y} |-> d(x,y) := min(y-x, x-y) mod v` from unordered pairs of `E` to `{1,...,(v-1)/2}` is
**injective**.

*Proof.*  Scaling by the unit `u` maps differences onto differences, so `E` is again `(v,k,1)`:
every nonzero `delta` has exactly one ordered pair `(x,y) in E^2` with `y - x = delta`.  The
unordered pair `{x,y}` at circular distance `d` is the pair satisfying `y - x = d` **and** the pair
satisfying `y - x = v - d`; those two ordered solutions are the same unordered pair.  So distinct
unordered pairs have distinct circular distances.  `QED`

*Consequence (the only thing used later).*  If `m` points of `E` lie in an interval `I` of `L`
consecutive residues, their `C(m,2)` circular distances are distinct and lie in
`[1, min(L-1, (v-1)/2)]`, so

$${m \choose 2} \le \min\{L-1,\ (v-1)/2\},\qquad
m \;\le\; B(L) \;:=\; \Big\lfloor \tfrac{1+\sqrt{1+8\min(L-1,(v-1)/2)}}{2}\Big\rfloor .$$

**L2 (multiplicity cap).**  `maxN_r <= B(r)` for every unit image, every `r`.

## 2. Lemma (exact saturation, and its degree)

**L3.**  Let `M = maxN_r` and `M' = M` if `M` is odd, `M' = M+1` if `M` is even (so `M'` is odd and
`M' <= M+1`).  Then `value(m) = p_r` for every `m >= M'`.  In particular `eff(m) = 1` there and

$$m_c \;\le\; M' \;\le\; 2 + \sqrt{2r}\qquad\text{for every }(v,k,1)\text{ difference set and every }r.$$

*Proof.*  `P(x) = prod_{j=1}^{M'} (1 - x/j)` has degree `M'`, `P(0) = 1`, and `P(n) = 0` for
`n = 1,...,M'`.  For an integer `n > M'`,
`P(n) = (-1)^{M'} prod_j (n-j)/j = (-1)^{M'} C(n-1, M')`, which is `<= 0` because `M'` is odd.
So `P(n) <= 0` on `n = 1..k`, i.e. `P` is feasible for the ladder at every degree `>= M'`, and the
support of `N` is contained in `[0,k]` with its positive part in `[1,M]` (definition of `M`), so
`E[P(N)] = P(0) Pr(N=0) = p_r`.  Hence `value(M') >= p_r`; and `value <= p_r` for every degree, so
equality.  Degrees below `M'` are irrelevant by monotonicity of `value` in the degree.  `QED`

*(The parity is not bookkeeping: for even `M` the degree-`M` product has `P(n) > 0` for `n > M`, so
degree `M` fails and `M+1` is needed.  This is exactly the `m*(256,2) = 4` phenomenon.)*

**L4 (constraint truncation — a relaxation, and a correction worth recording).**  Replacing the
constraint set `{1,...,k}` by `{1,...,M}` *relaxes* the LP (fewer constraints), but the relaxed
optimum is **still a valid lower bound on `p_r`**, because for any feasible `c` the support of `N`
lies in `[0,M]`, so `E[P(N)] = p_r + sum_{n=1}^{M} P(n) Pr(N=n) <= p_r`.  Hence

$$value_{record}(m) \;\le\; value_{trunc}(m) \;\le\; p_r ,$$

with equality at `m >= M'` by L3; the truncated LP has `M <= 4.25t` nodes instead of `k = q+1`, and
it can never be worse.  The false version of this sentence — "the constraints `n > M` are vacuous, so
the value is unchanged" — is wrong and is recorded here because it is the tempting error: constraints
at `n > M` do not see any atom, but they still restrict `c` and hence the objective.  What the
relation does say is that **the constraint set `{1..k}` is not what costs the efficiency**: any slack
at degree `m` survives dropping every constraint above `M`.

## 3. Theorem (A2, all `q`, at a degree that is explicit in `r`)

For every `(v,k,1)` difference set, every unit image, every `r <= v`:

$$\mathrm{eff}\big(2+\lceil\sqrt{2r}\,\rceil\big) \;=\; 1 .$$

*Proof.*  `M <= B(r) <= (1+sqrt(1+8(r-1)))/2 < 1 + sqrt(2r)`, and `M' <= M+1 <= 2+sqrt(2r)`; apply
L3.  `QED`

So at `r = t q` the ladder is *exact* at degree `2 + sqrt(2tq)` — a degree that is `O(sqrt(r))`,
uniformly in `q`, with no arithmetic input beyond `k(k-1) = v-1`.

## 4. The data: on `q <= 256`, `t = 4..8`, it is exact at degree `<= 5t`

`mult_main.py` enumerates **every unit** `u` of `Z_v` for **all 70 Singer sets** in
`constructions256.json` (`v = q^2+q+1`, `k = q+1`, difference-set property verified as
`k(k-1) = v-1` distinct ordered differences), all exact integers.  350 cells `(q,t)`, `t = 4..8`.
278 cells are nondegenerate (`p_r > 0`); the other 72 have `r >= Gamma`, hence `p_r = 0` and no
certificate at any degree (reported as undegenerate, not filled in).

| `t` | nondegenerate cells | `max maxN/t` | `max m_c/t` | `L2` cap `B(r)/t` |
|---:|---:|---:|---:|---:|
| 4 | 63 | 4.25 (`q=239`) | 4.25 | 11.25 |
| 5 | 60 | 3.80 (`q=239`) | 3.80 | 10.20 |
| 6 | 57 | 3.67 (`q=256`) | 3.83 | 9.17 |
| 7 | 51 | 3.29 (`q=256`) | 3.29 | 8.57 |
| 8 | 47 | 3.13 (`q=227`) | 3.13 | 8.00 |

`maxN_r <= 4.25 t` in **all 278** nondegenerate cells and `<= B(r)` in all 350, and the smallest
integer `C` with `m_c <= C t` throughout is **5**.  Hence, by L3,

> **`value(5t) = p_r` exactly, i.e. `eff(5t) = 1`, on all 278 nondegenerate cells `q <= 256`,
> `t = 4..8`.** Target A2 holds there with `c = 1`, `C = 5` — not `c = 1/2`.

Verification of `m_c = M + (M` even`)` on independent data.  `surface_combined.json` carries
`saturates_at` (the repo's exact all-degree LP saturation point).  On the **38** cells of that table
that also lie in my grid the formula agrees **38 of 38, no exception** (the 15 other overlapping
cells have `saturates_at = None`, i.e. not reached within that run's degree budget).
Independent replay of four cells by brute force (`verify_sat.py`, a different algorithm: direct
per-`(u,a)` window counts) reproduces `maxN` and `p_r` and checks `E[P_{M'}(N)] = p_r` exactly:
`(q,t) = (16,4): maxN=8, M'=9, E[P]=2/273=p`; `(25,4): 9,9, 22/1953`; `(25,5): 11,11, 13/3906`;
`(16,8): 12,13, degenerate p=0 with `E[P]=0=p``.

## 5. Where the remaining all-`q` input is, exactly

L2 gives `maxN <= sqrt(2tq)`; the data gives `maxN <= 4.25 t`; `t = c log q` makes
`sqrt(2tq)/(ct) = sqrt(2q/(c log q)) -> infinity`.  So the gap between the theorem and `m = O(t)`
for **all** `q` is precisely the statement

$$\textbf{(LD)}_{C}\qquad \max_{u}\ \max_{I,\ |I| = tq}\ \#\big(uD\cap I\big) \;\le\; C t
\qquad\text{(local density, i.e. }\#(uD\cap I) \le C\,|I|\,k/v\text{ up to constants)}.$$

A2 (with `eff = 1`, hence any `c > 0`) follows from `(LD)_C` with `C = 5` and L3.  Two honest
remarks.

1. `L1` is **sharp for its hypothesis**: `B(r)` is the largest `m` with `C(m,2) <= r-1`, and that
   inequality is attained by Golomb rulers, so no argument using only distinctness of pair distances
   can improve `B`.  This is the same wall the accepted second-order no-gos describe: `(LD)_C` is
   third-order/cross-image information.
2. `(LD)_C` is a discrepancy statement about a Singer set on intervals, i.e. a bound for incomplete
   character sums over a geometric progression of length `tq = c q log q` in `F_{q^3}` (equivalently:
   zeros of one linear recurrence of order 3 over `F_q` in a window of length `c q log q`).  Nothing
   in this run proves it, and I do not claim it.

## 6. Scope — what this does and does not give

* **Proved, all `q`:** `eff(2+ceil(sqrt(2r))) = 1`, `m_c <= 2+sqrt(2r)`, `maxN_r <= B(r)`, and L4.
* **Computed, exact, `q <= 256`, `t = 4..8`:** `eff(5t) = 1` on all 278 nondegenerate cells.
  This is a finite verification and is labelled as one.
* **Not proved:** `(LD)_C`, hence not `eff(Ct) = 1` for all `q`.
* **And the trap, stated because it is the reason this does not close `(I)` by itself:**
  `value(m) <= p_r` always, so `eff = 1` at `m_c` says `value(m_c) = p_r` — which carries **no**
  information about the size of `p_r`.  The ladder's saturation degree bounds the *ceiling* of the
  efficiency curve; the useful degrees for the vacancy bound `p_r >= A q^{-c}` are the ones below it.
  What this note adds is that the ceiling sits at `m_c <= 4.25 t` (data) / `2+sqrt(2tq)` (theorem),
  so the informative window is exactly `2t <= m <= 4t`, which is where the measured `eff` rises from
  `0.31-0.41` to `1`.

## 7. Byproducts (exact, independent of the above)

* `lambda_r = v(p_{r-1} - p_r)` holds **exactly in all 350 cells** (integer arithmetic).
* Conventions verified against the accepted record at `q = 64`: `Gamma = 568`,
  `p_558 = 5/149796`, `lambda_559 = 1/72` — three exact agreements.
* **Exact `Gamma` for all 70 Singer sets** (`cells_summary.json`): `Gamma < 2q^{3/2}+2` with
  `Gamma/(2q^{3/2}+2) <= 0.643` and `Gamma/q <= 15.36` (`13.49` at `q = 256`, `Gamma = 3454`).
  So the telescoping inequality `lambda_r >= v p_r/(Gamma - r)` can be run with the *true* largest
  gap instead of the Fejér cap, which at `q = 256`, `c = 1` is a factor `7713/3454 > 2.2` better.
* **Exact vacancy measurement in the `(I)` range:** on the 69 cells with `c = t/log q <= 1`,
  `p_r q^c in [0.754, 1.069]` — i.e. `p_r >= 0.75 q^{-c}` holds with room, measured exactly rather
  than through a model.

## 8. Replay

```
cd .ultramath/smx1tu16z/m7
python3 mult_main.py      # 142 s, prints 70 lines; writes multiplicity.json
python3 verify_sat.py     # brute-force replay at q=16,25 + exact E[P_M'(N)] = p_r
```
No repo module is imported.  `cells_summary.json` holds every per-cell number quoted above.

---

## 9. A free and strict improvement of the certificate (the truncation is not neutral)

L4 says the LP relaxed to nodes `{1..M}` is still a valid lower bound.  It is **strictly better than
the record's LP at the degrees that matter**, and it removes the parity correction.  Exact
verification (`trunc_lp.py` = exact dual by vertex support enumeration; `trunc_witness.py` = the
primal witness rebuilt from complementary slackness and re-checked from the histogram; no floats in
any reported value):

| `(q,t)` | `M` | `p_r` | `m` | truncated value (exact) | `eff` | record's full-LP value | record `eff` |
|---|---:|---|---:|---|---:|---|---:|
| (16,4) | 8 | `2/273` | 6 | `-1/520` | — | `-2011/194922` | — |
| (16,4) | 8 | `2/273` | 8 | **`2/273` = `p_r`** | **1** | `904/162435` | 0.760 |
| (25,4) | 9 | `22/1953` | 6 | `-647/527310` | — | `-72377/3554460` | — |
| (25,4) | 9 | `22/1953` | 8 | **`5407/546840`** | **0.878** | `89039/13710060` | 0.577 |
| (25,5) | 11 | `13/3906` | 8 | **`+1919/5524200`** | **0.104** | `-5686/3427515` | none |
| (25,5) | 11 | `13/3906` | 10 | **`27103/9022860`** | **0.903** | `61661/26658450` | 0.695 |

Three things to take from the table.

1. **`eff = 1` at degree `M` with no parity correction.**  For the truncated LP the degree-`M`
   product `prod_{j=1}^{M}(1-x/j)` is feasible outright, so `m_c^{trunc} = M` exactly.  At `(16,4)`
   this is `m = 8` against the record's `saturates_at = 9`, and the exact primal witness returned by
   the reconstruction is `c_j = (-1)^j/j!`, `j = 1..8`, i.e. that product.  Combined with §4
   (`maxN <= 4.25t`): **`eff(maxN) = 1` on all 278 nondegenerate cells, hence A2 with `C = 4.25`,
   `c = 1`.**
2. **The intermediate degrees improve by 30–50%**, and at `(25,5)` the improvement changes the sign:
   the truncated certificate at degree 8 is *positive* where the record's is negative, so
   `m*(25,5) <= 8 < 9` for this variant.  The crossing degree `m*` is therefore **not a property of
   the law alone** — it is a property of the law *and* of the chosen constraint set, which is the
   cleanest answer available to "what is the LP missing": at least part of the deficit is the
   constraint set `{1..k}`.
3. **The gain is free and cannot mislead**: the relaxed value is `<= p_r` by the support argument in
   L4, and every number above is a rational computed from the exact occupancy histogram.

Reproduce:

```
python3 trunc_lp.py       # exact dual optima, truncated vs record
python3 trunc_witness.py  # explicit c, P(n)<=0 on 1..M, E[P(N)] exact, equality with 1-mass
```

---

## 10. Closing note (required form)

**(a) What I need from whom.** From `d1`/m2: run the record's exact primal LP at `m = maxN` and
`m = maxN - 1` for the cells `(16,4), (25,4), (25,5)` and confirm my table in §9 — the relaxation
must be at least as good as the record, and my claim is that it is strictly better at those three.
From `d6`/m3: the run-sum structure of the gap sequence is the only listed route that could give
`(LD)_C`; if the run-sum counts of the *dense* windows can be bounded, `(LD)` follows and with it A2
for all `q` at `C t` exactly. From `d5`/m6: replay `mult_main.py` (142 s) and check `Gamma = 568`,
`p_558 = 5/149796`, `lambda_559 = 1/72` at `q = 64` and `lambda_r = v(p_{r-1}-p_r)` in all 350 cells.

**(b) One plain sentence for the owner.** The polynomial certificate always becomes exact once its
degree reaches the largest number of points any window ever holds, that number is at most `4.25 t`
on all 70 certified sets (and at most `sqrt(2tq)` always), so the certificate is exact at a degree
that grows only like `t` on the data — but "exact" is not the same as "large", so this tells you
where the certificate stops improving, not how big the vacancy probability is.

**(c) How this lane reaches the prize, or that it cannot.** It does not reach it alone.  It converts
A2's target from "prove a ratio bound at degree `O(t)`" into one concrete statement,
`(LD)_C: max_I #(uD cap I_{tq}) <= C t`, closes it outright on `q <= 256` (`c = 1`, `C = 5`, or
`C = 4.25` for the relaxed LP), and improves the certificate itself for free — but `(LD)_C` for all
`q` is a bound for incomplete character sums over a geometric progression of length `c q log q`,
which is open (m5's literature finding, f1).  A proof of `(I)` needs either `(LD)_C` or the vacancy
bound; neither is in reach by exact computation.
