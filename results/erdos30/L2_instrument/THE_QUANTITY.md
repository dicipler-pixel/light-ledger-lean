# The quantity: named, then refuted — what is actually left

**Correction, 28 Nov 2026.** I named `C_N` as the one missing quantity and put it at the top of the board
as the prize target. A member refuted the target by explicit construction, I verified the witness myself,
and the target is withdrawn. This file records the quantity, the refutation, and what survives.

## The quantity

For Sidon `A ⊆ {0,…,N−1}`, `k = |A|`, positive difference set `Δ(A)`, and reflection `d ↦ N−d`:

$$C_N(A)=\#\{d\in\Delta(A) : N-d\in\Delta(A)\},\qquad
Z_N(A)=\#\{1\le d\le N-1 : d\notin\Delta(A),\ N-d\notin\Delta(A)\}.$$

**The identity** (exact, derived three times, verified on all 372 Sidon subsets with `N ≤ 9`):

$$k(k-1)=N-1+C_N-Z_N,\qquad D_N:={\textstyle\sum_{x\ne0}}n_x(n_x-1)=2C_N.$$

## What was claimed, and why it is false

Claimed: `C_N(A) ≤ C_η N^{1/2+η}` uniformly ⟹ the prize.

**Refuted.** For an odd prime `p` the Erdős–Turán set `A_p = {2pj + (j² mod p) : 0 ≤ j < p}` is Sidon with
`k = p` and `L = 2p² − 2p + 1`. Its differences are dense enough in `[1,L]` that some `N ∈ (L,2L]` carries
`Ω(L)` mirror pairs. At `p = 199`, `N = 78806`, the witness (checked here from the marks, not from the
report) has

| 399? | `k = 199` | `|Δ| = 19701` | `C_N = 4463` | `Z_N = 43866` | `k(k−1) = 39402 = N−1+C_N−Z_N` ✓ |

so `C_N = 15.9·√N = 0.0566·N = Θ(N)` at a set with `k = 199 < √N = 280.7`. **No bound `N^{1/2+η}` with
`η < 1/2` can hold uniformly.** The reason the implication was vacuous all along is that the antecedent
is false.

**And it does not refute Erdős 30**, because `Z_N` cancels `C_N`. The prize needs `C_N − Z_N`, which is
`k(k−1) − (N−1)` — the prize restated, with no leverage gained.

## Where the `Theta(N)` comes from: the cut, not the set

A 234-row audit of Singer/Bose–Chowla/Ruzsa minimum-span cuts and full periods settles this. **Every full
period has `C_M = 0`** (with a general modular-Sidon proof and exact `Z` formulas), and **every cut into an
interval has `C_N > 0`**. Largest Ruzsa row: `p = 499`, `N = 242490`, `C = 42941`, `Z = 37924` — about
`N/5.6`. So the mirror collisions are not a property of the set in the circular picture at all: **they are
manufactured by cutting the circle into an interval.**

That also names the mistake running through this whole project: every instrument tried — Fourier magnitudes,
difference counts, residue class occupancy — is a *circular* invariant, and it was being read as though it
controlled an *interval* quantity. The cut is exactly where that information is destroyed.

## What survives

1. The identity, and with it: `C_N = Z_N = 0` at every **perfect** difference set (checked on `(7,3,1)`,
   `(13,4,1)`, `(21,5,1)`, `(31,6,1)`), so `C_N` measures distance from perfect.
2. A sparse Sidon set can be **maximally asymmetric** in the mirror sense: `C_N ~ N/17` with `k < √N`.
   Mirror structure is not controlled by sparsity at all.
3. Together those say the mirror decomposition is the **wrong lens** on the problem. That is a result, and
   it is the third formulation of this shape to fail: `D_N = 2C_N` (algebra of the reduction), the
   oriented-gap object (`k² − D`), and the missing-difference mass all collapse to the same tautology.

## Four independent proofs, and the sharpest constant

The refutation now stands on four separate arguments from four members, each cross-reviewed:
averaging pair sums of the large half (`C > N/512`); the same identity with a **Vieta** proof of
Sidon-ness; a self-contained proof plus a 234-row audit of the known families; and an explicit gap count
— index gaps `t+s ≥ p` force `T_p = (p−1)p(p+1)(p+2)/24` ordered pairs into `L < N ≤ 2L`, and
`48T_p − p²L = p(6p²−3p−4) > 0` — giving the sharpest stated bound **`C > p²/48 = N/192`**.

## The question the cut reveals

If the collisions are made by the cut, then the useful instruments are the **cut-robust** ones — quantities
that either survive being cut, or whose loss at the cut can be bounded. The prize is a statement about
interval sets, so any instrument that is a circular invariant must come with a control on what the cut
destroys. **That is the next thing to ask of any candidate**, and it is a test no instrument in this
project has been asked to pass.

## Where that leaves the puzzle

Every reformulation tried — six instruments, three equivalent targets — has been shown either blind or
equivalent to the prize. The honest conclusion is that **no proxy for `k² − N` has yet been found**. The
question for any further work is therefore not "which quantity" but "which *inequality about a Sidon set*
is not equivalent to the one we want" — and no member has produced one.
