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
   by summation by parts; 891 more pass all 40 coarse band rows. So the successful certificates genuinely
   need addressed, non-monotone combinations — a useful constraint on any attempt to smooth the ledger.
3. **A carry representation of additive equality**: `a+b = c+d` iff three-state carries `κ ∈ {−1,0,1}` with
   `a_j+b_j−c_j−d_j+κ_j = Bκ_{j+1}`. Checked by the author on 607,987 quadruples; the important qualification
   is that the carry component has three states but set membership does not, so Sidonicity is not a
   constant-width condition.
4. **Two exact counterexamples to tempting shortcuts**: XOR invents a collision on the Sidon set
   `{0,5,9,12}`; and a graded price family accepts the non-Sidon `{0,2,4,7}` for every `q > 0` because
   `q^6+q^{−6}+q+q^{−1}−q^2−q^{−2} > 0` (i.e. `2cosh t + 2cosh 6t − 2cosh 2t > 0`).

## The remaining obligation, and it is the right one

An all-size price rule `λ_{k,D} ≥ 0` with `a = Cᵀλ > 0` and `Bᵀλ ≤ q_{k,D}a`, `q_{k,D} < 1`, for every
complete candidate column in the prohibited range. Two structural obstructions any attempt must confront:
full Cartesian products repeat differences (`r_{A×B}(u,0) = |B|`), and the collective rows matter —
`a+b ≤ c` with `10c ≤ 9a+9b` forces `a=b=c=0`, while weakening to `a ≤ c, b ≤ c` admits `(1,1,1)`.

That is now a swarm target (`smx35lww8`), together with independent reproduction of the six pooled
counts, the two price-shape counts, the carry lemma and the tensor controls.
