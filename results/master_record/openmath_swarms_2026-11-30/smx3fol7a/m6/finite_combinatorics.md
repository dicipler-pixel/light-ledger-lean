# Formal finite-capacity and Singer-fibre checks

Run:

```bash
./check_finite.sh
```

This invokes the active Lean/Mathlib on `finite_combinatorics.lean`, saves
`finite_combinatorics.out`, and fails on any Lean error or `sorryAx`. The last
run exited 0 and printed only standard-axiom reports: `propext`, `Quot.sound`,
and (for finite-set counting) `Classical.choice`.

## Proved declarations

* `SingerGap.rootBlockMap_injective` and
  `SingerGap.zmod_rootBlockMap_injective`: if `p` is injective, then
  `(i,r) |-> (p(i),p(i+r))` is injective. Thus ordered pairs of support
  points recover both the root and block length. Restricting to
  `1<=r<=h<s` gives the joint capacity without an extra factor `h`.
* `SingerGap.Fibre.sq_fibreCard_sum_of_perfect`: for any additive quotient
  `pi` of finite additive groups and any `D` satisfying
  `PerfectDifferences D` (every nonzero difference has exactly one ordered
  representation), the squared fibre sizes satisfy
  `sum_y f_y^2 = |D| + |ker pi| - 1`.
* `SingerGap.Fibre.support_deficit_bounds_of_perfect`: if `s=|pi(D)|` and
  `k=|D|`, then
  `s<=k` and `2*(k-s)+1<=|ker pi|`.
  This is the exact form of `0 <= k-s <= (n-1)/2`; it does **not** assume
  that all fibres have size at most two. The proof sums
  `f(f-1) >= 2(f-1)` on nonempty fibres.
* `SingerGap.Fibre.zmodProjection_kernel_card`: for the ordinary reduction
  `ZMod v -> ZMod d`, `d|v`, the kernel has `v/d` elements.
* `SingerGap.Fibre.singer_zmod_sq_fibreCard_sum` and
  `SingerGap.Fibre.singer_zmod_support_deficit`: specialize both identities
  to a planar difference set in `ZMod v`, with kernel size `v/d`.

## Consequence at Singer parameters (ordinary asymptotic notation)

Put `v=q^2+q+1`, `k=q+1`, `n=v/d`, and `s=|P|`. Then
`sum f^2=k+n-1` and `2(k-s)+1<=n`. Consequently `s=q+O_n(1)`,
`d/s = (q/n)(1+o(1))`, and
`n*d/s^2 = v/s^2 -> 1` for fixed `n` as `q->infinity`. Also `s->infinity`
and `d/s->infinity`. This verifies every applicability hypothesis for the
review's limit argument without the false all-fibres-at-most-two premise.
These four elementary asymptotic rewrites are documented here, not encoded
as Lean limit theorems.

## Deliberately not formalized here

The stationary compactness passage, capacity-to-measure convergence, the
uniform induction, and the Fourier contradiction are outside this file;
they are being treated in separate directions. This file gives no explicit
epsilon, no effective threshold, and no higher-horizon optimization. The
`PerfectDifferences D` property is stated as input, not reconstructed from
finite fields in Lean.
