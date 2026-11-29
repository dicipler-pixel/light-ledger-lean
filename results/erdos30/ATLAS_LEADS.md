# What the Atlas generated for the ruler problem — kept faithful, kept separate

The owner's instruction stands: **use the Atlas again and again, because it is always a new target.** These are the
leads it produced for Erdős 30, with what was tested kept separate from what the card says. His words on the method:
*read the cards as a map, invent instruments from them, do not paste their equations onto the problem.*

## The two-lamp reader (from the card set, tested on the eight frozen 15-mark cases)

Read a ruler from both ends, keeping the *landing clock* — where each reading arrives, not only how far apart the
marks are. Proven: adding more hops learns nothing new **if the landing is thrown away**. Kept, the clock separates
two rulers that share all 36 rank-gap tags: their first repeats, read from both ends, are `(8, 13)` and `(9, 12)`.

**Tested on all eight frozen 15-mark cases:** the arrival clock caught **689** repeats the fixed reader missed; the
fixed reader caught **780** the clock missed; **neither improved the final exclusions.** The midpoint ordering idea
was weaker still — it cleared 1 of the 6 cases still alive, against all 6 for the usual gap rows.

So: the clock separates objects the tag set cannot, and it buys nothing on the exclusion test as run. Both halves of
that are worth keeping.

## The composition finding — the part to carry forward

**Four measured gaps were enough to generate all six gap conditions used in the published run**, and there is a
four-ruler example where the two gaps separately miss every defect while **grouping by their sum catches them all**.
That is the lead: carry the readings forward and ask a new question of the same data, rather than adding a reader.

## Status

* two-lamp clock: separates, does not exclude. **Not a bound, not a refutation.**
* composition/sum-grouping: a **lead**, tested on one four-ruler example. It needs the same treatment as everything
  else here: a stated inequality, checked against the exact oracle `h(1..107)`, and a control.
* Credit: the Atlas, its cards, the two-rail/clock readings and the Face Lab are Jeromie Beasley's.
