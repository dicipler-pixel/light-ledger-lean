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

## Swarm `smx35lww8` verdicts so far (30 Nov)

Three of eight directions have reported and all three were accepted after I re-checked their claims with my
own code or by hand: **m5** (carry lemma — general proof plus 607,987/0 mismatches), **m6** (tensor ranks,
the exact `Q_5` determinant, the 462-subset enumeration, the `E(q)` factorisation), **m7** (price shapes —
2,867 and 891 reproduced, the 694-overlap correction, and the summation-by-parts converse). What changed in
the record as a result is items 2, 3, 4 and 5 above: one retraction of mine ("891 more"), one scope
downgrade of the package's graded-price counterexample, one exactness upgrade (prefix prices characterise
the cone), and one confirmed negative (the tensor route is the ordered-difference count).
