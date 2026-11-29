# X = E[H² − Σh_i²] at the prize window: the reference numbers and where the weight sits

`h_i = (g_i − r)_+`, `H = Σ h_i` = #empty `r`-windows, `X = E[H²] − E[Σh_i²] = 2E[Σ_{i<j}h_i h_j]`,
`A = E H = v p_r`. Convention: void windows of length `r`; `T = E[Σ_i (g_i−2r)_+(g_i−2r+1)]` since
`T = 2v Σ_{s≥2r} p_s`. `r = round(c q log q)`, i.e. the prize window for `c ≤ 1`.

| `c` | `q` | `r` | images | `X/A²` | `T/A²` | multi-arc images |
|---|---|---|---|---|---|---|
| 0.5 | 25 | 40 | 60 | 0.6654 | 0.0519 | 60 (all) |
| 0.5 | 64 | 133 | 144 | 0.8080 | 0.0310 | 144 (all) |
| 0.5 | 128 | 311 | 672 | 0.8683 | 0.0232 | 672 (all) |
| 0.5 | 256 | 710 | 1440 | **0.9361** | 0.0102 | 1440 (all) |
| 1.0 | 25 | 80 | 60 | 0.2577 | 0.0000 | 22 |
| 1.0 | 64 | 266 | 144 | 0.1441 | 0.0075 | 14 |
| 1.0 | 101 | 466 | 3434 | 0.4538 | 0.0084 | 722 |
| 1.0 | 256 | 1420 | 1440 | **0.6882** | 0.0166 | 326 |

> **CORRECTION (29 Nov).** The `T/A²` column was wrong in 7 of these 8 rows — it read
> 0.3099, 0.1352, 0.1093, 0.0812, 0.0000, 2.6982, 0.8102, 0.8439 and contradicted this file's own
> formula. Recomputed exactly by an independent implementation (`T = E[Σ_i x_i(x_i+1)]`,
> `x_i = (g_i−2r)_+`, whole unit orbit): the values above are the correct ones, in exact form
> `89895/1733522`, `4193344/135140625`, `171555615/7386471968`, `1017618400/99590105241`, `0`,
> `6489/863041`, `15420377/1824938688`, `140544000/8459032729`. Found by swarm `smx21cn3l` m7 and
> confirmed by me. Nothing else in the table changed: the `X/A²`, `images` and `multi-arc` columns
> were re-verified exactly and are correct, and the sanity check that pins the formula is the
> `(1.0, 25, 80)` row — there `2r = 160` exceeds the largest gap `Γ(25) = 159`, so `T = 0` and both
> versions agree. No other file in `results/erdos30` quotes these numbers or cites this file, so the
> error had no downstream copies; the useful *conclusions* (X rising to 0.94 at `c = 0.5`, `T/A² < 0.06`
> throughout the window, so `T` is never a large term there) are unchanged — the old column had `T`
> too large by a factor 4–360, which exaggerated the same point.

**X is bounded on the prize window and rising in `q` at `c = 0.5`** (0.665 → 0.936 over `q = 25…256`);
at `c = 1` it is non-monotone in `q` (0.14 – 0.69) and only 14–37% of images are multi-arc at all.

**The mechanism, which is the part a proof will need.** Decomposing the pair weight `Σ_{i<j}h_i h_j` by the
number of marks separating the two arcs:

| cell | arcs per image | adjacent (1–2 marks) | near (3–10) | mid (11–40) | **far (41+)** |
|---|---|---|---|---|---|
| `q=256, c=1` | `{0:550, 1:564, 2:248, 3:66, 4:10, 5:2}` | 2.0% | 2.4% | 32.6% | **63.0%** |
| `q=256, c=0.5` | `{9…23}` (every image) | 1.5% | 5.8% | 23.9% | **68.8%** |
| `q=64, c=1` | `{0:52, 1:78, 2:14}` | 0% | 25.2% | 74.8% | 0% |

**So `X` is a GLOBAL object: two thirds of its weight sits on pairs of long gaps separated by 41 or more
marks**, not on adjacent or near arcs. Any argument that treats `X` as a local double-arc phenomenon will
miss two thirds of it. At `q = 64` there are no far pairs at all simply because `k = 65` leaves little room;
that is a small-`q` artefact, not a change of mechanism.

## And the two eyes of tries 3 and 4, on the cuts at 20–60 marks

The folder's cut lists stop at `q = 11` and `13` (12 and 14 marks), so the cuts were built here: cut each
unit image at its largest gap. `cuts_two_eyes.py`, all exact.

| family | `k` | cuts | rank share ≤1 | crowd mean | slack | saturated |
|---|---|---|---|---|---|---|
| Singer | 20 | 84 | 0.679 | 0.2952 | 0.7048 | **0** |
| Singer | 32 | 220 | 0.562 | 0.2259 | 0.7741 | **0** |
| Singer | 42 | 574 | 0.503 | 0.1936 | 0.8064 | **0** |
| Singer | 60 | 1180 | 0.433 | 0.1573 | 0.8427 | **0** |
| Bose | 20 | 96 | 0.675 | 0.2880 | 0.7120 | **0** |
| Bose | 60 | 896 | 0.435 | 0.1553 | 0.8447 | **0** |

**The crowding eye saturates nowhere at 20–60 marks.** The mean cross-block ratio falls like `k^{−0.58}`
against the density prediction `k^{−0.5}` — essentially the density rate, so no crowding structure beyond
density, which confirms the team's `k^1.5` reading at these larger sizes as well. The rank eye falls
0.68 → 0.43 with size, but that comparison is confounded: the census and random readings it would be
compared against were taken at 7–13 marks (0.83–0.94), where every eye is lower anyway.
