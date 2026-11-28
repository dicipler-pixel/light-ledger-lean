# The Yang–Mills line, verified, and the one idea in it that transfers

## What actually landed

Commit `d0f293b04963` in `TauCetiProject/TauCeti`, authored by `dicipler-pixel` on 2026-11-28,
13 files, ~900 lines:

> **feat: embed the alternating and symmetric SL₃ octets in the adjoint square (#45190)**
> On traceless three-by-three matrices the alternating contraction is the commutator; the symmetric
> contraction sends `X, Y ↦ XY + YX − (2/3) tr(XY) I`. Both commute with SL₃ conjugation and are
> surjective. Transposing them under the invariant trace pairing gives injective intertwiners into the
> tensor square. **Tensor swap negates the first embedding and fixes the second.** Over ℂ their ranges
> each have dimension eight, intersect trivially and span a 16-dimensional subspace.

The formal results hold over fields with `3 ≠ 0`; disjointness and the dimension count additionally
need `2 ≠ 0`. The commit says so, and says that the rest of the adjoint square and the hive
multiplicity count are separate roadmap work. Read from the GitHub API, not from a summary.

**Lineage, as stated by the author:** *Retained Geometry and Certified Gauge Cutoffs* (8 September) set
up the operator-first Yang–Mills programme and the one-plaquette SU(3) model; the 9 September spatial
report extended it; the November SU(3) theta-vertex and adjoint work (`AdjointWitnessSU3.lean`:
commutator and anticommutator trace forms invariant and nonzero, witnesses `2` and `−12`, octet
self-dual under the trace pairing) is where the ingredients came together; Tau Ceti ported them to SL₃.
None of those three source documents is in this workspace, so their content is not verified here — only
the landed commit is.

## The idea that transfers, in his words

> *In the octet proof, the two pieces both have dimension 8. The dimension alone can't tell them apart.
> Keep track of what happens when they swap, and one flips sign while the other stays fixed. That extra
> information proves they don't overlap.*
>
> *In Erdős #30 the analogue is the moving cut: don't just average the gaps. Keep track of which marks
> make each distance and how overlapping spans fit inside the same ruler.* That already paid off in the
> nine-mark test and in **Cycle 11, where tracking which configurations supply a missing distance let us
> rule out 188,078 more configurations.**

and the open bridge he names:

> *which small piece of overlap information forces a global constraint as the ruler grows?*

## Why it bites on the live question

`(**)` — no 28-mark ruler of span 585 has an end gap of 1 — forces the two marks `0` and `1` into `R`.
That single forced gap drags a whole translate with it: **for every mark `x`, both `x` and `x−1` are
used differences.** So the difference set `D` (378 values out of `1…585`) contains the two shifted
copies `R` and `R−1` overlapping each other, and every other pair difference has to avoid both. The
injective half of this problem — where no two differences sum to 757 — was closed exactly by exploiting
that kind of self-duality (mod 757 the ruler is a perfect difference set, 3 is a multiplier, and only
the published OGR-28 ruler and its mirror survive). The half where differences *do* pair up under
`d ↦ 757 − d` is the open one, and it is precisely an "overlap" question: which differences are supplied
by which pairs, and what the two shifted copies force about each other.

That is the transfer: not "moments of the gaps" — the even/probe half of that is now proved empty —
but **which marks supply each distance**, which is the same information the octet proof used when it
threw away the dimension and kept the swap sign.

**Credit.** The Yang–Mills programme, the one-plaquette model, the SU(3) theta-vertex work, the
moving-cut method, the nine-mark test and Cycle 11 are Jeromie Beasley's. What is checked here is the
landed commit's statement and the arithmetic of the transfer; nothing in this file is claimed as new
mathematics by anyone else.
