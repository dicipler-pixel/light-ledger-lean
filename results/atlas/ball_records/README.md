# Four crossings: results about the ball's own objects

*Written 27 Nov 2026. Eight independent readers were given this page and its records with no
instructions, together with the Operator-First Atlas and four database toolkits. Four of them produced
exact statements about the ball's own objects rather than about their own interests. Those four are
here, with their scripts, so the numbers can go into the page's own records. Each entry states the
claim, the exact check, and the kill line that would have refuted it.*

## 1. Eye 11, the flat reader: the count is cubic, and the ball's is exponential

**Claim.** The tetrahedron's flat reader reaches `n^3 + (n+1)^3` places in `n` steps, shells
`6n^2 + 2`; the ball reaches `(3·5^n − 1)/2`. The record's `[1, 9, 35, 91, 189]` is the first
sequence (0+1, 1+8, 8+27, 27+64, 64+125); its `[1, 7, 37, 187, 937]` is the second.

**Check.** `exact_flat_reader.py`: the unit-peel word norm in the section `Z^4/Z_1 → Z^3` is
`Q(x,y,z) = max(|x−y−z|, |x+y−z|, |x−y+z|)`; a parity bijection gives the counts; complete
breadth-first search agrees with the norm enumeration through depth 20, all 64 ordered
generator-pair commutators vanish, and the record's prefix `[1,9,35,91,189]` is reproduced exactly.

**Kill line.** A first disagreement between the BFS state count and the norm count at any depth
`≤ 20`, or a shell count that is not `6n^2 + 2`.

## 2. Eye 11, the 937 places: the symmetry is a recursion, and only part of it is geometric

**Claim.** The depth-4 tree of reduced words (six letters, no immediate inverse) has
`|Aut| = 6!·120^186` with `A_k = A_{k−1} ≀ S_5` and `186 = 31·6`, `31 = 5·6 + 1`. Embedded at
`z = 5` with exact boosts (`cosh = 13/5`, `sinh = 12/5`), the 937 points are distinct and on the unit
hyperboloid, all 936 edge inner products are `−13/5`, and exactly **48** of the 720 root-neighbour
permutations are hyperbolic isometries — `C_2 × S_4` = SmallGroup(48,48) = 6T11.

**Check.** `tree_symmetry.py` reproduces the recursion, the embedding and the 48 isometries;
`tree_symmetry_results.json` carries the exact integers; the two group labels are confirmed
independently in GAP 4.14 (`TransitiveGroup(6,11) = 2S_4(6) = C2 x S4`, order 48, id `[48,48]`).

**Kill line.** A collision among the 937 embedded points, an edge inner product other than `−13/5`,
or a 49th permutation preserving all 936 edge distances.

**Note.** Nested swaps need not commute, which is why the order is not a power of the parts' orders.

## 3. T6's diamond: exact rim and cover times

**Claim.** For the diamond `D_n = {(x,y) ∈ Z² : |x|+|y| ≤ n}` — the object behind T6's "313 cells" at
`n = 12` — the expected time for a nearest-neighbour walk to reach the rim from the centre is exact;
and the cover time (all cells visited) for `D_1`, `D_2` is exact under two wall conventions.

**Check.** `diamond_walk.py` (run it with no arguments for the rim times, and see `cover.out`):
`D_1` cover `47/3` (simple) and `113/3` (holding); `D_2` cover
`11962387494306495298521832280716532/125565830745003282312421930762575` = 95.2678… and
`76380525336096087153509009771809303/502263322980013129249687723050300` = 152.0727…; an independent
max-min inclusion–exclusion over 4,095 target sets agrees. The rim value at `n = 12` is
`93884614410794880/1103182198389313` = 85.1034… on 313 cells. `D_1`'s two values were re-derived here
by a direct linear solve over (position, visited-set) states, exact, no shared code.

**Kill line.** Any disagreement between the dynamic program and the inclusion–exclusion check, or a
cover time that is not rational.

## 4. Eye 7, the pair table: a one-step summary is not a summary of the chain

**Claim.** The 3×3 table of consecutive twin end digits does not contain the chain's short-range
memory. A time-homogeneous first-order summary implies independence of the digits two apart given the
one between; it fails, and the failure is not drift.

**Check.** `prime_gap_exact.py` re-derives the twin chain from the page's own sieve
(`N = 50,000,000`, 239,099 starts), then `split_half_audit.py`: Pearson conditional-independence
statistic `53.046468720…` on 12 df, tail bracketed exactly between `4.0408108e-7` and `4.0424667e-7`;
within-block `p < 0.001` at 2, 5 and 10 contiguous blocks; transition-drift `p > 0.05`. Splitting the
record in half, the gap-residual signs flip in 24 of the 31 nontrivial gaps.

**Kill line.** A tail above `1e-3`, or sign stability across halves (the first half's residuals are all
below target, the second half's mostly above).

---

*Two conventions worth recording, because both readings appeared and are both right: the covariance
denominator at `N = 5e7` is 239,101 twin pairs, while the end-digit record uses 239,099 starts, the
difference being the removal of 3 and 5.*

*Everything above is exact: Fractions and integers decide every claim, decimals are displays.*
