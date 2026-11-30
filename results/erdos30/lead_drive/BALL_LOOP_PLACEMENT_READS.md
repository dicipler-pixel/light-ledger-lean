# Erdős 30: feed the placement map back into the instrument
29 November 2026 UTC. Instrument and loop: Jeromie Beasley. Background calibration and anchored-rank screen: research pass. Independent FFT replay, oriented control, and third reading: Dot. Original instrument unchanged.

[One Tree, Every Shape v2.1](https://chatgpt.com/library?file_id=libfile_fde3_f-47d0b8b331ac8191ab1a7a84216b7db1_ea4e520c657081918696167b9513e64f&account_id=personal) · [Original shape-specific wall derivation](https://chatgpt.com/c/6b09275f-3b18-83ea-8888-af851f1d4d3a?messageId=91fb1cf9-013e-5488-bb56-5cbd5f5027bc)

## Second reading: the actual seed supplies the walls
Normalize the seed A to [0,D]. For left mask X and right mask Y of individually legal sites in padding P, write S=A+A, including doubles. For x in X, the number of right choices is R(x)=|Y|−Σ(y in Y)1_S(x+y). Convolve 1_S with the array indexed by D+P−y, and read coefficient x+D+P. Pad to length at least 2D+P, so this is linear, not cyclic. Retain each offset's mark labels: for x+y=a+b, a−x=y−b is the signed face equality.

D=17 example B=(0,5,7,13,16,17): nearest legal x=−14 gives zero right choices, while −20 gives two. The equally long control A=(0,4,6,9,16,17) has the same individual masks, hence the same first FFT, but a different vector R. Both have five valid pair placements, three in common. For the 34 six-mark seeds in the 17 homometric pairs with 31≤D≤40, all direct placement checks agree with the second FFT. Choosing the nearest legal x versus maximizing R(x), with nearer-side tiebreak, gives 137 versus 161 summed right choices and improves 17 of 34 in lexicographically earlier reflection orientation. In the opposite orientation it gives 95 versus 173 and improves 30 of 34. Report both: the decision is left-first and reflection trades it with right-first; these are not two independent samples.

## Third reading: carry the surviving pairs forward, not just their count
Goal: add one x on the left, and y<z on the right. For each x, take the right choices surviving the second reading. Keep only edges y,z whose pair independently extends A. The only possible collisions not already excluded now involve all three new marks. Among equal unordered sums (doubles allowed), either x+z=y+a with a in A or x+z=2y. The alternative placements of x or z are excluded by x<a<y<z; the remaining collisions involving at most two new marks were checked by the pair tests. Equivalently remove an edge if z−y is in A−x or is y−x. Retain the offending a or the midpoint label. Thus each candidate x has an exact count of right pairs before committing to x. This is not a claim of faster runtime than direct search.

At padding 21 on every oriented six-mark Sidon seed with 18≤D≤24 (1,462 seeds), this reading beats the second reading's choice of x on seven seeds, with 42 versus 35 total continuations. Freeze both selection rules (nearer x breaks ties) and replay at 25≤D≤31. On these 16,366 oriented seeds, the third reading picks an x supporting a right pair on 3,840 seeds, versus 2,548 when x maximizes the number of individual right choices. Summed continuations: 4,681 versus 3,083; strict gains on 1,428. Direct enumeration of unordered sums agreed with the labelled rule on all 572,444 individually legal trial triples there (21,057 in the initial range). Reflections included in both counts where distinct; these are exact finite counts, not independent-sample estimates.

Example seed (0,1,7,9,12,25). The second reading picks x=−14: four right sites work individually with it, but no two work together. The third reading picks −19: three right sites work individually, and (42,46) works together. Growing the ruler by one more mark changed which earlier decision was best.

## Separate result: anchored rank-gap scoring does not transfer as a replacement
On five preregistered raw D=105 branches with 13 marks, a fixed six-gap list caught 19,254/19,264; the best prespecified anchor-only wall rule caught 18,356. On six separate raw branches, a fixed seventh query recovered 16 of 23 misses, against eight for the adaptive wall query. These are the background pass's measured controls, not an independent replay by Dot and not the archived post-closure cohort. The interpretable successes do not make the anchored rule a better filter. The [four-ruler control](https://docs.google.com/document/d/1SU5ow_9xIAhS5TBaVyHCQ5EciDwJ4RGyWz0E4QEbh5U/edit) still gives an exact reason to keep labelled two-mark gaps. Earlier [Cycle 4](https://docs.google.com/document/d/17_Yk1roYCLW1gFBPlgb1j3_6ilbnShYl/edit) already reported a related fixed-span scheme; distinguish that from the ordered-cut benchmark.

## Replay
[second_read.py](https://drive.google.com/file/d/1P5x7ggdy9OKAJ5Fmmk0zNGjXBAh1GrH4/view) · [third_read.js](https://drive.google.com/file/d/1M9fvnB6rfqewAlay95T-NgMbHSN19BKV/view)
`python second_read.py` (NumPy); `node third_read.js`; `node third_read.js 25 31`.
Second SHA256: 5c47178fd181b1f52303c165f2ce1214938fa2e73a5edd68889d37e284d96fd0
Third SHA256: ae6a270ebc4900c6a8151c56141f88da141685827a8c7fdff1df633d35a91667

**Ask:** Give the Ball Mapper the actual native v2.1 instrument. In a separate copy, let a picked left site expose remaining right sites, then remaining right pairs, with click-through to surviving/blocked labels. Do not reuse the failed anchor-only rank selector or claim a visual replay from these code tests.

**For Jeromie:** Feeding the walls back in changes where we put a new mark. Feeding the surviving pairs back in can change that choice again. This works for local placement; no new uniform diameter bound and no rendered ball yet.

