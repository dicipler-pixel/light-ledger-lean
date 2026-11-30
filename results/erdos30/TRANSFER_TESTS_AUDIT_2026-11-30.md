# Audit: the "exact transfer tests" package (received 30 Nov)

Source: `attachments/this-goes-further-than-plmi/Erdos30_Exact_Transfer_Tests_2026-11-30.html`
(2.4 MB, 131 embedded files). Extracted with my own script into `.scratch/xfer/`: **131/131 SHA-256 and sizes
match**, and its own entry point `python3 verify_all.py` **passes 8/8 jobs in 14 s**.

## Verified by me, independently of the package's code

| claim | check | result |
|---|---|---|
| 17,633 pooled atoms, all distinct | my own CSV parse | **17,633**, all distinct |
| `b ≤ (73/79)a` on the 886-row certificate, `R = C−B`, `a = Cᵀλ`, `b = Bᵀλ` | recomputed from the coordinates | **exactly `73/79`**, no float |
| `min_A (a_A−b_A)/a_A = 6/79` | recomputed | **exactly `6/79`** |
| tight atom `a = 79, b = 73` | recomputed | marks `(0,1,10,12,36,55,63,70,83,86,112,113,117,131,150)` — as quoted |
| 2,867 atoms with `S_t ≤ 0` for all `t ≤ 75` | recomputed from the atoms | **2,867** exactly |
| 358 certificates exclude 2,517, leaving 15,116 | my own **sequential** replay, complete buckets, exact integers | **0 problems; 2,517 excluded; 15,116 left; the remaining set is byte-identical to the supplied CSV** |

So the pooled run's headline and both of its cross-checks are exact. The `6/79` margin is a genuine
normalised diagnostic of the already-established 886-row certificate — a new way of *reading* an existing
exclusion, not a new exclusion, which is how the package presents it.

**One important difference from the previous package.** The earlier quantitative-capacity package could not
be replayed by an outsider: its local chains needed pass boundaries that were not recorded
(`QUANT_CAPACITY_AUDIT_2026-11-30.md`). **This package's chains replay sequentially** — deletions applied
after each step, buckets complete, `killed` = the positive-score atoms. That is a real improvement in
replayability and should be the convention from now on.

## Not verifiable from here

The claim that the `6/79` margin is "an exact application of the finite theorem
`gap_transfer_of_nonuniform_tail`" cites `github.com/dicipler-pixel/yang-mills-lean`. **This project's GitHub
connector is bound to `light-ledger-lean` only**, so that repository cannot be read here. The *arithmetic* of
the margin is verified above; the *theorem instantiation* is not, and the record must keep those separate.

## What the package adds that the record did not have

1. **Pooling destroys conditional certificates, measurably.** The 222 dyadic bands exclude 2,319 atoms
   per-fiber but only **294** when the four fibers are pooled; the 11,265 AP bands go 3,166 → **659**. The
   mechanism is that a certificate valid inside one central triple uses the *absence* of the other triples as
   suppliers. This is the same conditioning-dependence that produced the `D`-is-generator-indexed crack in
   the gap lane: a number that looks intrinsic is tied to the domain it was computed on.
2. **Two exact limits on price shapes.** 2,867 atoms (verified) defeat every nonnegative *nonincreasing* price
   by summation by parts; **891** pass all 40 coarse band rows. So the successful certificates genuinely
   need addressed, non-monotone combinations — a useful constraint on any attempt to smooth the ledger.
   **Corrected 30 Nov (swarm `smx35lww8`, m7, verified by me):** the two sets are **not disjoint**. The
   overlap is **694**, so 197 atoms are band-only, 2,173 are prefix-only, and the union is **3,064** — not
   `2,867 + 891 = 3,758`. The phrase "891 more", which stood in this file and in the run brief, was wrong;
   the package's own text reports the two counts side by side and never claimed disjointness. m7 also
   upgraded the prefix test from sufficient to **exact**: `Σλ_d s_d = λ_75 S_75 + Σ_t (λ_t−λ_{t+1})S_t`, so
   `S_t ≤ 0` for all `t` characterises nonpositivity under every nonnegative nonincreasing distance price
   (a positive `S_t` is scored by the admissible prefix price `λ_1…λ_t = 1`, rest `0`).
3. **A carry representation of additive equality**: `a+b = c+d` iff three-state carries `κ ∈ {−1,0,1}` with
   `a_j+b_j−c_j−d_j+κ_j = Bκ_{j+1}`. **Now independently verified** (swarm m5, re-checked by me): the general
   proof is a two-line telescoping (`P_m = B^mκ_m − κ_0`) plus the exact numerator bound
   `−2B+1 ≤ s_j+κ_j ≤ 2B−1`, and the exhaustive search reproduces all **607,987** quadruples with 0
   mismatches; the equality counts match the closed form `(2n³+n)/3` in all seven cases. The important
   qualification stands: the carry component has three states but set membership does not, so Sidonicity is
   not a constant-width condition.
4. **Two exact counterexamples to tempting shortcuts**: XOR invents a collision on the Sidon set
   `{0,5,9,12}` (verified digit by digit); and a graded price family accepts the non-Sidon `{0,2,4,7}` for
   every `q > 0` because `q^6+q^{−6}+q+q^{−1}−q^2−q^{−2} ≥ q+q^{−1} ≥ 2` — exact, by
   `q^{−6}(q^8−1)(q^4−1) ≥ 0`. **Scope caveat found by m6 and confirmed by me:** those negative `q^{±2}`
   coefficients belong to the **formal pair-labelled** profile. Under collision-merged output labels, which
   is the faithful tensor for a set with a repeated difference, the residual is `q+q^{−1}+q^6+q^{−6} > 0`
   with all signs positive — so this control does **not** contradict restriction monotonicity, it only
   shows the scalarised graded test cannot see a collision. The package's stronger reading of it is not
   supported.
5. **The tensor route buys nothing new.** m6's independent reconstruction gives `rank(T_k) = k(k−1)+1`
   exactly (over every field, by a `1+k(k−1)`-term decomposition and a flattening lower bound), and
   restriction monotonicity against interval convolution yields only `k(k−1) ≤ 2D` — the elementary ordered
   difference count. Tensor powers give the same inequality. Verified here: I rebuilt the 21×21
   `Q_5` restriction matrix from the five root sets and got m6's 164-digit determinant exactly, and my own
   enumeration of all 462 five-subsets of `{0..10}` gives maximum 9 distinct positive differences, no Sidon
   set.

## The remaining obligation, and it is the right one

An all-size price rule `λ_{k,D} ≥ 0` with `a = Cᵀλ > 0` and `Bᵀλ ≤ q_{k,D}a`, `q_{k,D} < 1`, for every
complete candidate column in the prohibited range. Two structural obstructions any attempt must confront:
full Cartesian products repeat differences (`r_{A×B}(u,0) = |B|`), and the collective rows matter —
`a+b ≤ c` with `10c ≤ 9a+9b` forces `a=b=c=0`, while weakening to `a ≤ c, b ≤ c` admits `(1,1,1)`.

That is now a swarm target (`smx35lww8`), together with independent reproduction of the six pooled
counts, the two price-shape counts, the carry lemma and the tensor controls.

## Swarm `smx35lww8` closed, solved: 8 of 8 directions accepted (30 Nov)

Every direction reported and every report was accepted, each after I re-ran its checker and spot-checked a
claim by hand. The board's net effect on the record:

**What was confirmed exactly** (nothing in the package's finite arithmetic turned out to be wrong):
the six pooled counts (2,319 per-fiber dyadic → 294 pooled; 3,166 AP → 659 pooled; 358 rows, 2,517
excluded, 15,116 left); the carry lemma on 607,987 quadruples with 0 mismatches and the closed form
`(2n³+n)/3`; `rank(T_k) = k(k−1)+1` over every field and the 164-digit `Q_5` determinant; no 5-mark Sidon
set in `{0..10}` (max 9 distinct differences, all 462 subsets); `E(q) ≥ q+q^{-1} ≥ 2` exactly; 2,867 and
891 price-shape witnesses; the 8/8 entry point in 15.4 s on a private copy.

**What the swarm added that the record did not have:**

1. **The survivor set is well defined, not path-dependent** (m1). If `U` is a saturated survivor and
   `U ⊆ S` at some stage, any row eligible on the complete `S`-bucket is automatically eligible on the
   smaller `U`-bucket, so it deletes nothing of `U`; induction gives `U ⊆ S_final` for every fair order, and
   symmetry gives equality. So "the remaining 15,116 are byte-identical" is a property of the certificates,
   not a coincidence of one traversal.
2. **A literal witness for the conditioning collapse** (m1): the atom
   `T = (0,3,5,12,20,28,58,62,72,107,110,118,131,149,150)` (event `(0,9)`, key 107, band `{1,2,3}`, score
   `+1`) is deleted in the conditioned `(58,62,72)` run and survives pooled, because the `(63,70,83)` atom
   `S = (0,2,11,17,25,29,63,70,83,107,115,119,129,145,150)` (same key, score `−2`) is in the pooled bucket at
   every stage. I checked both by hand from the marks. This replaces the aggregate "222 vs 294" with the
   mechanism.
3. **Two files named `pooled_atoms.csv` are not interchangeable** (m2, confirmed by m1). Same 17,633-atom
   multiset, different fiber order (`58,61,63,66` vs `58,61,66,63`). Breaker IDs in `[5151,11946)` map to
   flexible IDs `+5687`; `[11946,17633)` map to `−6795`. Quoting an ID across the two files is an error of
   exactly the kind this project keeps making.
4. **The scope wall, stated once and for all** (m2): "complete bucket" means complete *inside the supplied
   CSV*, and the enumeration program that produced the post-six pools is **not in the package**. Every
   exclusion statement is therefore relative to a supplied finite pool. It cannot be quoted as an exclusion
   over all 15-mark rulers, let alone as an `h(N)` statement.
5. **An infinite all-size certificate, of exactly elementary content** (m3): the unit price on every row
   `(e,h,d)` works for every `k ≥ 3` and every `k−1 ≤ D < K = C(k,2)`, with `a = |E|(K−s)`, `b = |E|(D−s)`,
   `a−b = |E|(K−D) > 0` and `b ≤ ((D−1)/(K−1))a`. The same rule provably fails at `K ≤ D`. On the family
   `D = K−1` this is the elementary counting bound and nothing more — but it does show the ledger formalism
   can carry a proved infinite-family statement, and it pins where the unit rule stops.
6. **`16,579` is a reduced row count, not the row count** (m4): the residual matrix has 16,605
   non-identically-zero rows, of which **26 are supplier-only** (all coefficients `≤ 0`) and hence redundant
   for `Rw ≤ 0, w ≥ 0`; 16,579 demand-bearing rows with 3,325,716 nonzeros is the report's number after
   that unstated omission.
7. **Exact cone criteria beyond the tested templates** (m8): nonnegative nondecreasing prices are
   characterised by suffix sums `U_t ≤ 0`; nondecreasing convex prices by `T, L, H_h ≤ 0` with generators
   `{1, d−1, (d−h)_+}`; nondecreasing concave prices by `T, G_h ≤ 0` with `G_h = Σ min(d−1,h)s_d`. Two
   concrete gap-closers: the `(66,67,87)` atom with `N_75 = 2` and `N_74 = 0` is caught by the singleton band
   `{75}`, which the 40-band dictionary does not contain; and the 4-mark `{0,4,8,12}` with `s = (−1,−1,−1,2)`
   defeats the concave price `min(d−1,2)`. **And one closure:** every unit vector is weakly unimodal, so the
   cone generated by nonnegative unimodal prices is the whole nonnegative orthant and its criterion degenerates
   to `N_d ≤ 1` — unimodality as such cannot extend anything.

**What was retracted or downgraded, all of it from my own side:** "891 more" is false (694 overlap; the
union is 3,064, not 3,758); the graded-price counterexample is pair-labelled and under merged labels the
residual is `q+q^{-1}+q^6+q^{-6} > 0`, so it does not contradict restriction monotonicity; `0.94349` was
called "the published frontier" without its `k`-range when `0.94304` holds for `k ≥ 483`; and the pass-boundary
repair covers the new traces only — the archived local arbitrary-price chains are still not replayed by
anything active.

**Never resolved, and correctly so:** `gap_transfer_of_nonuniform_tail` in `yang-mills-lean` remains an
unverified citation in this environment. Every report restated that without being asked to, which is the
behaviour the record wants.
