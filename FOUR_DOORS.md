# What survives equal detector totals?

Jeromie Beasley · Zero Hour · 13 December 2026

**All four totals can agree while the partners change completely.** Put one pair on 12 and one on 34. Now put one on 14 and one on 23. Each detector appears once in each book. With 1 and 2 on the same side, the number of cross-side pairs changes from zero to two.

The new [Lean module](LightBridges/FourDoors.lean) asks how far that ambiguity extends when each of the six bins has a measured capacity. The bookkeeping order is 12, 13, 14, 23, 24, 34. The capacities A through F are arbitrary natural numbers.

1. Require the retained incidences at each vertex to equal k. Adding two vertex equations and subtracting the other two shows that opposite edges carry the same count. This is `opposite`.
2. Write u = min(A,F), v = min(B,E), w = min(C,D). Retained counts have the form (a,b,c,c,b,a). The total is 2k. The cross count is twice m = b+c, by `cross_count`.
3. `fits_iff` proves exactly which integers m occur. They run from max(0,k−u) to min(k,v+w), inclusive. An empty interval means no solution. For the reverse direction choose a = k−m, b = min(m,v), c = m−b.
4. `capacity` gives k ≤ u+v+w. `two_books` gives the two extreme choices with all six capacities set to k. They differ when k is positive. At k = 0 there is a unique empty table and no fraction to divide by.

The [false control](FalseControls/false_four_doors_unique.lean) asks Lean to exclude the second unit table when the first exists. The verification suite must reject it.

## Physical scope

These are allowed deletions from a histogram. The four totals in the statement are incidences derived from retained pairs. Independently recorded detector singles are separate quantities. Overlapping coincidence bins need not admit an event-by-event deletion with the same properties. This calculation identifies a limit of the aggregate record. It cannot certify entanglement, optical storage or an identification of individual photons.

The motivating experiment is [Faleo and colleagues](https://doi.org/10.1364/OPTICAQ.596943), with [public records](https://doi.org/10.5281/zenodo.18833943). No numerical measurement is a Lean premise. The extension and control were developed with AI assistance for this repository. Existing paper results retain their original scope.
