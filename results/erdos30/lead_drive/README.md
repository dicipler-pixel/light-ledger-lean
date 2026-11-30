# The lead's Drive folder: the three 14-mark files, and the working record behind them

Received 30 Nov as a folder link (`drive.google.com/drive/folders/1v0qcoMcQD-V2iQD-Q897h-HJwCPiTHd3`).
This closes the open item "the three 14-mark files have not arrived".

## What the folder holds

**49 entries**: `00_LEAD_NOTE_v1…v23.md`, `00_LIVE_BOARD_v2…v23.md` (plus `00_LIVE_BOARD.md`), and exactly
**three** other files — which are the three that had been missing:

| file | what it is |
|---|---|
| `ADAPTIVE_FACE_LAB_READ.md` | the face lab: which collision walls a `k`-mark ruler actually needs, and an exact adaptive theorem replacing the fixed shell menu |
| `BALL_LOOP_PLACEMENT_READS.md` | placement readings 2 and 3: choosing the next mark from the surviving pairs, not from counts |
| `BALL_MAPPER_FOURTH_READING_2026-11-29.md` | the fourth placement reading, and the **arity bound**: every repeat uses at most four new marks |

These are the operational record of the `OPEN_MATH_BIG_ORDERS_2026-11-29` lead (S6–S9 dispatch), last board
`00_LIVE_BOARD_v23.md` (29 Nov 12:35 UTC). Both the latest board and lead note are copied here alongside,
because the boards carry the measured numbers the three files refer to.

*A note on access, for future sessions:* the Drive folder is **readable without a browser**. The public page
embeds its file list as `window['_DRIVE_ivd'] = '...'` (escaped JSON); decode with
`json.loads(lit.encode().decode('unicode_escape'))` and walk for `[id, [parent], name, mime, …]`. Each file then
downloads from `drive.google.com/uc?export=download&id=<id>`. This supersedes the earlier conclusion that a
Drive folder cannot be read from here.

## What the three files establish

### 1. An exact adaptive replacement for the fixed wall menu (face lab)

For `k` marks there are `k−1` gap collapses, `C(k,3)` AP walls and `C(k,4)` four-mark walls, so the fixed
aligned face count is `2[C(k,3)+C(k,4)+k−3]` = **34, 76, 2 022, 2 752** at `k = 5, 6, 13, 14`.

The adaptive theorem replaces that menu. Sort the `M = C(k,2)` positive spans `d_1 < … < d_M`, let `v_i` be the
projected normal of the comparison `d_i` vs `d_{i+1}` and `g_i = d_{i+1} − d_i`. Then with
`r = min_i g_i/‖v_i‖`,

$$\sum_i g_i \;\ge\; r\sum_i \|v_i\| \;\ge\; r\Big\|\sum_i v_i\Big\|,$$

so a **non-consecutive** comparison — whose slack and normal telescope — cannot be the closest wall. Only the
consecutive comparisons plus the `k−1` gap collapses are needed: at most `2(M+k−2)` antipodal directions.
That is **206 at `k = 14`** against `2 752` fixed, and **178 at `k = 13`** against `2 022`; the checked optimal
rulers use 116 directions at `k = 14, D = 127` and 98 at `k = 13, D = 106`. The claim is pointwise exact, not a
fitted shell, and it was checked against exact squared-distance comparisons on all **72 188** enumerated five-
and six-mark rulers plus two optimal rulers and a 13-mark Bose cut. Six-mark panel: 60 010 normalized rulers of
diameter 17–36, with the full aligned 76-face library exact on all of them.

### 2. Placement must carry the surviving pairs, not their count

Second reading: for a left mark `x` and individually legal right sites `Y`, the number of admissible right
choices is `R(x) = |Y| − #{y ∈ Y : x+y ∈ A+A}`, computable by one **linear** convolution with labels retained.
Third reading: keep the pairs, not the count — a surviving pair is removed when `z−y ∈ A−x` or `z−y = y−x`.

Measured, and these are exact finite counts rather than sampled estimates: at padding 21 on the 1 462 oriented
six-mark seeds with `18 ≤ D ≤ 24`, the third reading beats the second on 7 seeds (42 vs 35 continuations). On
the 16 366 oriented seeds with `25 ≤ D ≤ 31` it selects an `x` supporting a right pair on 3 840 seeds against
2 548, summed continuations 4 681 against 3 083, strict gains on 1 428 — checked against direct enumeration of
unordered sums on all **572 444** individually legal trial triples. The homometric control pair matters: `B` and
`A` with the same individual masks have the same first FFT and different `R`.

**Negative, and it is the useful kind:** anchored rank-gap scoring does **not** transfer as a replacement for
labelled two-mark gaps — on five preregistered raw `D = 105`, `k = 13` branches a fixed six-gap list caught
19 254/19 264 while the best anchor-only wall rule caught 18 356.

### 3. The hierarchy stops at four marks (the arity bound)

An equal-sum witness has four summand slots, so **any repeat involves at most four distinct newly added
marks**. For a fixed seed, a set of new marks is legal iff every subset of at most four of them is. For
right-hand sites the only four-site test is `a+d ≠ b+c`. That is a complete finite constraint description —
it does not make selecting a large compatible set cheap, and it proves no asymptotic saving.

Two fixtures that each kill a natural but insufficient test:

* seed `(0,2,8,11,18,30)`, padding 25: maximising right **pairs** picks `x = −23` (4 pairs, **zero**
  triangles); maximising right **triples** picks `x = −15` (3 pairs, but the valid triple `(50,54,55)`). The
  count selects the wrong mark.
* seed `(0,1,7,9,12,25)` with `(−14,29,56,99)`: **all four triples** extend it legally, yet all four together
  fail at `−14+99 = 29+56 = 85` (repeated distances 43 and 70). A triple-only rule misses a real four-mark
  collision.

Checked on 55 candidate triples for the first fixture and 16 401 more across all normalized five-mark Sidon
seeds inside `[0,24]` at padding 15.

## What this hands to the work in this repo

* **The arity bound is the one item that bears on S8's crowding ledger.** A complete finite description with
  arity 4 means any Sidon-preserving statement about a ruler is determined by its 4-subsets — so a ledger can
  be built from four-mark data alone, which is exactly the "quadruple form" the board records as a *failed*
  instrument. The difference is that here the 4-locality is proved complete, not assumed.
* **The telescoping lemma is the same species as the summation-by-parts identity** used in the transfer-tests
  audit: a family of comparisons collapses to consecutive ones because the slack telescopes. It is worth
  keeping as a technique, not as a theorem about `h(N)`.
* **The adaptivity principle** — build the face directions from the input's own sorted distances rather than a
  fixed shell — is the geometric analogue of S9's request for *adaptive smoothing*, where the kernel would be
  chosen from the input rather than fixed in advance. No theorem transfers; the structural analogy does.
* **Nothing here bounds `γ`.** The files say so themselves ("does not prune unknown placements in the capacity
  archive or furnish a new bound for Erdős 30"). They are S8-side diagnostics; the floor lane is S9 and is
  untouched by them.
