# The "45 windows, same gaps, opposite turn" file: what it establishes, and what it cannot

Examined 29 Nov. Source: `attachments/this-goes-further-than-plmi/eyes_same_counts_opposite_turn_v2.csv`
(45 rows). It was listed as unexamined in the handoff; this is the examination. Nothing here contradicts
the file — the point is to fix what it can and cannot be cited for.

## What the file contains

`count_key` (12 digits, 45 distinct), `n_turn_minus`, `n_turn_plus` (integer counts), `next_gap_minus`,
`next_gap_plus` (means), `diff`, `se`, `diff_in_se`. Read the sign convention carefully:

> **`diff = next_gap_plus − next_gap_minus`**, not minus-minus-plus. Every row is consistent with that and
> with `diff_in_se = diff/se`; with the opposite convention all 45 rows look inconsistent, which is a trap
> worth recording.

`next_gap × n_turn` is an integer in all 90 cases, so each `next_gap` is the mean of an integer total over
its window class. The counts are not balanced: `n_turn_minus` runs 517…3574 (sum 46,254) against
`n_turn_plus` 502…1686 (sum 33,407); `n_plus < n_minus` in 36 of 45 rows.

## What its own numbers do establish

* **The aggregate is far from a null.** `Σ z² = 137.4` on 45 comparisons (χ² mean 45, sd 9.5), i.e. about
  9.7 sd; 11 rows have `|z| > 2` (null 2.05) and 4 have `|z| > 3` (null 0.12). The sign split is 29/45
  negative, a two-sided binomial `p = 0.07`, i.e. not significant on its own.
* **It is not a frequency artefact, by the file's own numbers.** The obvious deflating explanation is that
  the rarer class sits in sparser regions and so has longer next gaps. The file does not show that:
  `r(diff, log(n_minus/n_plus)) = +0.062`, `r(diff, log n_minus) = +0.081`, and the sign of `diff` agrees
  with the sign of the count ratio in only 17 of 45 rows. So the paired differences are essentially
  uncorrelated with the count asymmetry.
* Two weaker readings worth noting: `r(next_gap_minus, next_gap_plus) = 0.24` only, which is low for two
  means of the same quantity on paired windows and suggests the pairing is not tight; and both next-gap
  means correlate *positively* with their own counts (0.17, 0.20), the opposite of the density heuristic,
  though both are within noise at n = 45.

## What it cannot establish

1. **The premise.** "Same gaps" is not in the file. No gap multiset appears; the key is a 12-digit string
   (plausibly four three-digit non-decreasing counts summing to 18…40, i.e. a gap-size histogram, but that
   is a guess from the strings `004008012018`, `004006012014`, `002004006030`, not a reading of the format).
   Without the two actual multisets per row, "same gaps, different arrangement" is an assumption.
2. **The errors.** `se` is an input with no derivation in the file — no per-window next-gap counts, no
   variances, no group sizes beyond the two `n_turn` columns — so `diff_in_se` cannot be recomputed, only
   re-read.
3. **The dependence.** All 45 comparisons come from one sequence, so they are positively dependent and the
   effective degrees of freedom are below 45; `Σz² = 137` overstates the evidence by an unknown factor.
   The 9.7-sd figure is an upper bound on the significance, not a significance.
4. **The word "turn".** It appears nowhere else in the workspace — not in
   `TALK_FIVE_TRIES_20261129_v1 - Copy.md`, not in the C1–C4 eyes, not in any `results/` file. So the
   quantity being compared in the two directions is undefined here.

## What would close it

The generator, plus for each of the 45 keys: the two gap multisets (so "same" is checked rather than
assumed), the per-window next-gap counts behind each mean (so `se` is recomputed), and one sentence saying
what "minus" and "plus" turn mean. With those four things this becomes a checkable claim about whether a
window's continuation depends on its orientation — which is the same question as the homometric pair
`R = {0,2,7,18,22,31}`, `S = {0,2,15,20,24,31}` in the Sidon lane, and worth having for that reason alone.

**Until then it should be cited as: "a 45-row paired comparison, aggregate `Σz² = 137` against 45, whose
premise, standard errors and orientation are not in the file."** Not as evidence of chirality, and not as
nothing.
