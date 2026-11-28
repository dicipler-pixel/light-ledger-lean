# The end-gap question: what a seven-member run established, and one correction to me

Question: **(**) no 28-mark Golomb ruler of span 585 has an end gap of 1.** `(**)` implies `h(588) = 28`
(the reduction is in [`README.md`](README.md)). Seven independent directions were run; `(**)` is **not
proved**, and nothing here claims it.

## Proved

1. **The reduction**, with both collisions. At span 587 the outer gaps lie in `{1,2}`; `(1,1)` repeats
   difference 1 and `(2,2)` repeats difference 2 (pairs `(0,2)` and `(585,587)`); `(1,2)` gives a 28-mark
   prefix of span 585 with first gap 1, `(2,1)` the reflected suffix. So `(**) ⇒ G(29) ≥ 588 ⇒ h(588) = 28`.
2. **The injective class is closed.** If no two of the 378 differences sum to 757, then `R mod 757` is a
   `(757,28,1)` perfect difference set; 3 is a multiplier (Hall–Ryser: `3 | k−λ = 27`, `3 > λ = 1`,
   `gcd(3,757)=1`); `ord₇₅₇(3) = 9` and `757 = 9·84+1`, so `28 = 1 + 3·9` forces `{0}` plus three of the
   84 orbits of size 9. Exhausting all `C(84,3) = 95,284` leaves **exactly** the published OGR-28 ruler
   and its mirror, end gaps `(3,32)`. Calibrated at `k=10` against brute force.
3. **`(**)` ⟺ uniqueness of the optimal 28-mark ruler up to reflection.** If the optimum is unique, its
   end gaps are `(3,32)` and `(**)` holds; a second optimum would have to be exhibited and checked.
   This is why no citation can close it: distributed.net's completion post states optimality, never
   uniqueness.
4. **`h(589)` needs strictly more.** At span 588 the outer gaps lie in `{1,2,3}`; the diagonals repeat a
   difference, `(1,3)` and `(3,1)` fall to `(**)`, and the survivors give
   `h(589) = 28 ⟺ (**) ∧ (A) ∧ (B1) ∧ (B2)`, with `(A)` "no 28-mark ruler of span 586 has an end gap of
   1" and `(B1),(B2)` the two cases where a span-585 ruler with end gap 2 must also admit a mark at 588
   (or at −3).

## Computed

**The end-gap census at optimal length.** `G1(k)` = least span of a `k`-mark ruler containing `0` and `1`:

| k | 10 | 11 | 12 | 13 |
|---|---|---|---|---|
| optimal rulers with end gap 1 | 1 | 2 (both) | **0** | **0** |

So end gap 1 is possible at optimal length for `k ≤ 11` and impossible at 12 and 13. **Correction to
me:** an earlier count in this project (54, 639, 99, 960 at `k = 10..13`) came from my own enumerator,
which tested only the gap to the immediate predecessor when placing the final mark and therefore emitted
non-Sidon sets. Two members' independent results contradicted it, which is how it was found. The corrected
counts above were re-verified by testing every emitted set for distinct differences.

**The brute-force wall.** Node counts grow by a factor 10–12 per added mark (`1.6×10⁸` at `k = 13`, two
independent measurements), so `k = 28` is `~10²⁰–10²⁴` nodes. No search in this run closed any branch of
the space; a timeout is not a result.

**Cheap arguments are exhausted.** The whole tabulated `G`-table as two-sided window bounds, distinct
gaps, distinct two-gap sums, and the difference-sum identity `Σ_t t(28−t)g_t ≥ 71631` are *all* satisfied
by an end-gap-1 configuration, so no argument from those families can prove `(**)`. The frontier sits at
differences of span ≥ 3.

**The partial exclusion.** The last-gap ≥ 9 half of the space is excluded over 8 of the 32 top branches
(3.45×10⁹ nodes, 0 rulers); the branches `x_26 = 553…576` are open, and full enumeration is `≥ 10⁵`
core-seconds.

## Not established, and one implication that is false

`(**)` is open. And a warning that was caught in the run: **an end-gap-1 optimal ruler does not give
`h(588) = 29`** — the extra mark must also avoid every existing difference. The `k = 4` analogue is
`{0,1,4,6}`, which has an end gap of 1 yet no 5-mark ruler of span 8 (since `G(5) = 11`). An earlier
version of the brief asserted the implication; two members refuted it, correctly.
