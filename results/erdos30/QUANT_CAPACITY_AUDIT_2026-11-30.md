# Audit: the quantitative capacity adaptation (received 30 Nov)

Source: `attachments/this-goes-further-than-plmi/Erdos30_Quantitative_Capacity_Adaptation_2026-11-30.html`
(3.4 MB, 70 embedded files, 2,661,535 bytes decoded) and the accompanying text note. I extracted the
package with my own script, not the note's snippet, and checked every SHA-256 and size: **70/70 match.**

## What I verified myself, from the raw coordinates

1. **The four pools, exactly.** 1,671 + 3,480 + 5,687 + 6,795 = **17,633** atoms, all 15-mark increasing
   tuples with the stated central triple, `x_0 = 0`, `x_14 = 150`. (The CSVs carry no header row; a
   `wc -l` check that assumes one is off by one per file — that mistake cost me a minute and is worth
   recording.)
2. **The hand example in §5 is exact, to every number.** In the `(58,62,72)` pool, the bucket `x_5 = 26`
   has 30 candidates; with prices `1,1,1,1` on distances 1, 2, 3, 9 the score distribution is
   `0: 9, 1: 13, 2: 8`; all non-negative, 21 positive; the named candidate
   `(0,7,8,20,23,26,58,62,72,83,110,117,126,148,150)` has `(N_1,N_2,N_3,N_9) = (1,1,2,1)` and score 1; and
   the per-distance zero-count supplier counts in that bucket are `2, 1, 5, 7`. All reproduced.
3. **The direct global certificate for `(58,62,72)`, end to end.** 640 rows, weights 1…12 summing 1,565,
   and my own reconstruction of `R^T λ` gives **min score 6, max 45** over all 1,671 atoms — exactly the
   claimed margins. Every score is strictly positive, so all 1,671 atoms carry zero feasible mass. This
   pool is excluded, verified by me without using their code.
4. **The 886-row certificate for the `(63,70,83)` residual.** 2,490 atoms, weights 1…19 summing 2,834, and
   my reconstruction gives **min score 5, max 69** — exactly as claimed. Those 2,490 atoms are excluded.
5. **The supplier-rule fixed-point claim is correct.** With the model's own distance range `1 ≤ d ≤ 75` the
   old rule fires **zero** times in all four pools, so the old procedure genuinely stalls and the state is
   a fixed point. *Trap:* including distances `76…150` produces 187/360/513/488 spurious "firings" — the
   row bank is only `d ≤ 75`, and a checker that ignores that will wrongly report the claim as false.
6. **Their entry point runs and passes**: `core_validate_composition.py` exits 0 with `PASS`, all four pools
   to zero, 17,633 initial atoms.

## What I could not verify, and exactly why

**The local chains.** Each local certificate is a list of steps; `killed` holds positions in the *alive
list* (not in the bucket — the CSVs are sorted by `x_5`, so buckets are contiguous blocks and the two
conventions coincide only for the first step, which is what makes this slippery). Replaying them needs the
pass structure *inside* an iteration. The package records only per-iteration totals
(`{before, after, certificates}`), and those do not correspond to a single pass: in the `(58,62,72)` chain
steps 0–10 are consistent with the full 1,671-atom pool, and at step 11 the claimed bucket is 15 where the
full pool has 33. So the iteration contains several internal passes whose boundaries are not recorded.

Consequently, trying the two natural replays fails:

* sequential (delete after every step) — diverges at step 1;
* one batch per recorded iteration (compute on the pool at pass start, delete at end) — passes steps 0–10,
  then the claimed bucket size no longer matches.

And the obvious order-free rescue does not work either: the *sum* of all steps' row-combinations is a single
nonnegative combination, but it is **not** non-negative on the full pool (min score −10,859 on
`(58,62,72)`, −44,706 on `(61,79,93)`), because later prices were tuned to reduced pools. So the ordering
genuinely matters and cannot be dispensed with.

**Verified end-to-end by me: 1,671 + 2,490 = 4,161 of the 17,633 atoms.** The remaining **13,472** rest on
chains that this package does not let an outside checker replay. That is not a claim that they are wrong —
their validator replays them, and the two certificates I could check are exactly right, margins and all.
It is a limit on what "independently verified" can mean for those atoms from this package alone.

## The one-line fix that would make the package fully independent

Record the pass boundaries: for each iteration, the count of certificates per internal pass (equivalently,
for each step, the number of atoms alive when its certificate was computed). One extra integer per step,
and any outside checker can replay the chain in the right order without knowing the discovery procedure.
Everything else in the package is already sufficient.

## What this establishes, in its own terms

The mechanism is real and it is the interesting part: **the same rows, reused quantitatively, do strictly
more than the supplier-presence rule.** Two independent exact certificates in my own reconstruction
(margins 6 and 5) confirm it, and the fixed-point check confirms the old rule really was stuck. The scope
statements in the note are accurate and should be kept verbatim: 17 selected central-triple fibers at
diameter 150, not all fibers; a finite improvement, not a uniform `k`-theorem; no new optimal ruler; no
claim on Erdős 30 itself. The next obligation it names — a repeatable rule for choosing prices and a
positive margin for every relevant configuration — is the right one. A finite certificate is not a
theorem, and the gap between them is exactly the gap this project has hit everywhere else.
