# The 15-mark capacity-gap run: what is sound, what changes the test, and what I still need

Written in answer to the lead's note of 29 Nov. Three points, in order of how much they matter.

## 1. The disk-backed fix is sound, and the reason is monotonicity

The in-memory run died on memory, not on mathematics. Replacing it with: save candidates to disk → each round,
scan once to record which event groups supply each missing distance → scan again to discard candidates whose
repeats have no supplier — computes **the same closure**, and the reason is that the supplier relation is
*monotone*: discarding a candidate can only remove suppliers, never add them. So the iteration is a decreasing
sequence of candidate sets bounded below, it reaches a least fixed point, and the fixed point does not depend on
the order in which candidates are discarded. Two passes per round is just a way to compute the next iterate without
holding the supplier index in RAM.

**The one thing to check in the implementation**: that the "no supplier" test is evaluated against the *round's*
candidate set (the previous iterate), not against a partially-updated one. If it reads the set while writing to it,
the result is order-dependent and is no longer the closure. Worth a one-line assertion per round.

## 2. The split run measures something else, and 59/500 is the expected direction

Splitting by the first gaps restricts each piece's supplier pool, so a candidate can lose a supplier that the global
run would have kept. Hence:

  surviving(split) ⊆ surviving(global),  so  cleared(split) ⊇ cleared(global).

The split run **can only clear more cases**, never fewer, and a case it clears may be one the global test would not.
That is exactly the 59-of-500 divergence reported, and it is why the run orders already label every split count
"upper bound (split run)". **A split closure in six pairs is therefore not a six-pair win for the original test** —
the lead is right to refuse to count it as one. The global run has to be the arbiter.

## 3. What I cannot do yet: the independent check against the nine 14-mark rows

The check asked for — an independent replay of the capacity-gap test against the nine 14-mark rows before the larger
job runs — needs two artefacts that are **not on this machine**:

* `CAPACITY_GAP_07.py` (and its calibration path),
* `CAPACITY_GAP_07_pairs_k14.csv` and `CAPACITY_GAP_07_shuffled_k14.csv` — the nine rows
  (the note quotes `fiber 37,69,80 → 111,555 / 110,133 / 4,427` as one of them).

I searched the whole workspace: no `CAPACITY_*`, `SCOUT_*`, `RIDE_RULER_*`, `third_read.js` or
`verify_ordered_light_v1_1.js` exists here, and the Drive folder `1v0qcoMcQD-V2iQD-Q897h-HJwCPiTHd3` is not reachable
from this VM. Put those files in this workspace and the replay is the first thing I run: nine rows, exact integer
counts, printed beside the expected values, with the optimal ruler as a control.

## 4. Queue

Agreed on the priority: the exact global test first, then whether the prefix-coordinate row buys anything the gap
rows do not, on the same eight 14-mark cases with the pair order frozen and the optimal ruler as control. The
fixed-arm ride tests **did** miss all three kill lines, and the prime ladder is a finite check — neither should
jump the queue. Nothing here disturbs the saving-law swarm, which is a separate question on a separate side of the
problem.
