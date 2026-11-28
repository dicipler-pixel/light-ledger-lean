# Erdős 30 — the computable part, held here until the team board is reachable

Problem: `h(N)` = largest size of a Sidon set in `{1,…,N}`; is `h(N) = √N + O_ε(N^ε)`?
`erdosproblems.com/30`, prize \$1000, open as understood by human readers
(erdosproblems database, 2025-08-31). Nothing here touches the conjecture, either side of it.

**Status of the team workbench.** The Erdős 30 repository named in the team protocol
(`dicipler-pixel/erdos30-workbench`) is not reachable from this project: the GitHub connector is
bound to `dicipler-pixel/light-ledger-lean`, `api.github.com` answers 404 for the workbench, and
`git clone` asks for credentials. `notes/LEAD.md`, `notes/STATUS.md` and the `findings/` numbering
have therefore not been read, so the items below are **not** in the protocol's file layout and
carry no board number. They are graded in the protocol's vocabulary so that the move is a
copy-and-renumber, not a rewrite.

## A. Upper bounds with sharp finite constants — `A_upper_bounds/`

**PROOF** (self-contained, no search): if `A ⊆ {1,…,N}` is Sidon, `|A| = k`, `B = {0,…,m−1}`
and `r(x) = #{(a,b) : a+b = x}`, then `Σ r² ≤ km + m(m−1) = m(k+m−1)`, and Cauchy–Schwarz over
the `N+m−1` attainable sums gives

$$g_{N,m}(k) := mk^2 - (N+m-1)(k+m-1) \;\le\; 0.$$

This is the classical Erdős–Turán count, written out with its constants; the derivation is in
`A_upper_bounds/report.md` §1. **COMPUTATION** (integer certificates, no floats): for each row of
`uniform_c_certificates.csv`, `K = ⌊√N⌋+c+1` and `g_{N,m}(K) > 0`. Since `g_{N,m}(0) ≤ 0` and
`m > 0`, `K` lies right of the larger root, so `g_{N,m}(j) > 0` for every integer `j ≥ K`: no
Sidon set of size `K` or more exists. This excludes all cardinalities, not a search branch.

| range | proved | sharp because |
|---|---|---|
| `1 ≤ N ≤ 6` | `h(N) ≤ ⌊√N⌋+1` | `h(2) = 2` |
| `1 ≤ N ≤ 21` | `h(N) ≤ ⌊√N⌋+2` | `h(7) ≥ 4` |
| `1 ≤ N ≤ 62` | `h(N) ≤ ⌊√N⌋+3` | `h(35) ≥ 8` (`{1,2,5,10,16,23,33,35}`) |
| `196 ≤ N ≤ 218` | `h(N) ≤ ⌊√N⌋+4` | `h(217) ≥ 18` |

The `c = 1,2,3` rows are simple enough to check by hand; the `c = 4` range is an interval, not a
prefix — the relaxation fails at `N = 194,195` and succeeds again on `196…218`, which is why the
fourth row needed its own certificate block.

**The window family is closed.** The count above uses the uniform window `B = {0,…,m−1}`. No other
non-negative window, and no positive convolution of one, does better — so this certificate cannot be
sharpened by re-weighting. With weights `b_0,…,b_{m−1} ≥ 0`, `W = Σb_j`, `V = Σb_j²`, `ν_A(d) = #{a−a' = d}`
and `C_b(d) = Σ_j b_j b_{j+d}`,

$$\sum_x r_b(x)^2 = kV + 2\sum_{d>0}\nu_A(d)C_b(d) \;\le\; (k-1)V + W^2,$$

because `ν_A(d) ≤ 1` and `C_b(d) ≥ 0`. Cauchy–Schwarz then gives a bound whose strength depends only on
`V/W²`, and `V ≥ W²/m` with equality exactly at the uniform window: **uniform is the unique optimiser
of the whole family.** The same reasoning empties the non-negative even trigonometric probes. Every
rung of that kind is now labelled; the raw higher representation moments and the inverse rungs are
untouched. (Proved inside the Moment-Ladder run; `V ≥ W²/m` is Cauchy–Schwarz and the identity is a
two-line expansion.)

**The integer refinement buys range.** The counts `r(x)` are integers, so their energy is at least the
flattest vector's: with `L = N+m−1`, `T = km`, `q = ⌊T/L⌋`, `s = T−qL`,

$$E = Lq^2 + s(2q+1) \;\le\; \sum_x r(x)^2,$$

and `E > m(k+m−1)` excludes `k`. `F(T) = E − T − m(m−1)` is non-decreasing, so one check kills every
larger cardinality as well. This is strictly stronger than Cauchy–Schwarz whenever `T` is not a
multiple of `L`, and it moves every boundary here:

| claim | real relaxation (above) | with integer refinement |
|---|---|---|
| sharp `c = 2` | `1…21` | `1…22` |
| sharp `c = 3` | `1…62` | `1…78` |
| `c = 4` | `1…193`, `196…218`, `225…245`, … | `1…222` (the 194/195 gap closes), `225…249`, `256…278`, `289…309`, `324…341`, `361…375` |
| exact `h(N)` certified | to `h(218) = 18` | to `h(375) = 23`, adding `h(219…222) = 18`, `h(247…249) = 19`, `h(373…375) = 23` |

`integer_refinement.py` re-derives all of it from the definition and prints the block list; it is the
entry point for this refinement. Found in the Moment-Ladder run, verified here line by line.

**COMPUTATION**: the same upper bound plus explicit optimal rulers gives **54 exact values of
`h(N)` on 14 intervals, up to `h(218) = 18`**, with neither published minimality nor an exhaustive
search assumed for the lower half (the witness set is displayed and its differences checked).

## B. Exact audit of the tabulated range — `B_table_audit/`

**COMPUTATION**, conditional on the published `G(k)` (optimal `k`-mark Golomb ruler length,
OEIS A003022, `k ≤ 28`, whose last value is the distributed.net OGR-28 result). Scope: `1 ≤ N ≤ 586`
and nothing beyond it.

- `h(N) = max{k : G(k) ≤ N−1}`, valid to `N = 586` by a deletion argument: a 29-mark ruler of
  length `≤ 585` would leave a 28-mark ruler of length `≤ 584` after deleting its least mark.
- `h(N) − √N` is maximised on this range at `N = 493`, `h = 26`, with `3 < 26−√493 < 4`
  (decided by `89² = 7921 > 7888 = 16·493`); 16 strict record sites.
- `0 ≤ h(N) − √N < min(4, N^{1/4})` throughout, both by integer squaring.
- `h(N) − ⌊√N⌋` reaches 4, first at `N = 217`, and nowhere exceeds 4; the distribution over the
  586 values is `1, 11, 97, 347, 130` for `D = 0,1,2,3,4`.
- Beyond the table: `h(587) ∈ {28,29}`, decided by `G(29)` — no search was run. **Superseded by
  [`C_endpoint`](C_endpoint/README.md), which settles `h(587) = 28` with an elementary endpoint
  lemma**: if `a(n) = L` then `a(n+1) ≥ L+2`, since an `(n+1)`-mark ruler at diameter `≤ L+1` has
  both outer gaps equal to 1. The only premise is the published `a(28) = 585`; `a(29)` itself
  remains unknown, and `h(588) ∈ {28,29}`.

**What an audit of a table cannot do:** `1 ≤ N ≤ 586` cannot distinguish `O(1)` from
`Θ(N^{1/4})` error, so nothing here is evidence either way on the prize question.

## C. One value past the table — `C_endpoint/`

**PROOF** — if `a(n) = L` then `a(n+1) ≥ L+2`: an `(n+1)`-mark ruler at diameter `≤ L+1` has, after
deleting each endpoint, both outer gaps equal to 1, hence two pairs with the same difference.
Applied at `n = 28`, `L = 585` this excludes 29 marks in `{1,…,587}`; the OGR-28 ruler shifted by
`+1` supplies 28. So

$$h(587) = 28,\qquad a(29)\ge 587,\qquad h(588)\in\{28,29\}.$$

**COMPUTATION**: the witness (378 distinct differences, 406 distinct sums) and the lemma's
conclusion decided exhaustively for `n = 2..8`. The only premise is the published `a(28) = 585`;
no 29-mark search is closed, and the `UNKNOWN` solver runs contribute nothing.

## D and E. Supporting finite models — `D_constructions/`, `E_modular/`

Two more `COMPUTATION`s, neither of which settles an `h(N)`: the explicit Singer/Bose–Chowla sets
with their exact affine minima (D), and the exact cyclic maxima `m(v)` for `v ≤ 100` (E). They are
here because the team protocol asks for the code and the tables, not only the headline; each has a
short README saying what it does and does not imply. D's `q = 27` Singer set is a 28-mark Sidon set
of diameter 585, independent confirmation that `a(28)` is attainable; E exists to keep the cyclic
and interval notions apart.

## F. The Lean development — `F_lean/`

**PROOF**, kernel-checked: `h N = k−1` and `h (N+1) = k` force `h (N+2) = k` — a value never stands
alone. With `h(585) = 27` and `h(586) = 28` this gives `h(587) = 28` again, from a different
argument than [`C_endpoint`](C_endpoint/README.md)'s endpoint lemma; axioms
`[propext, Classical.choice, Quot.sound]`. The same development computes `h(0..18)` from the
definition with a complete powerset (kernel to 9, `native_decide` to 18, the trust difference
declared). I rebuilt all four files from source here and the `Plateau.olean` came out byte-identical
to the one submitted.

## G. How far the excess is known to reach — `G_excess/`

**COMPUTATION**, lower bounds only. Scanning the published rulers through order 3999 over every
`N ≤ 15,875,645` gives certified records of `h(N) − ⌊√N⌋` for every value `0…17`:

$$h(624) \ge 29,\qquad h(4118064) \ge 2046,\qquad h(4118064)-\lfloor\sqrt{4118064}\rfloor \ge 17 .$$

This does not conflict with B: B's `h(N) − ⌊√N⌋ ≤ 4` is a statement about the tabulated range
`N ≤ 586`, and G's records start at `N = 624`. What it does kill is any "the excess is bounded by 4
(or 16) for all `N`" extrapolation. It gives no upper bound, no exact value, and no asymptotics.
I re-scan independently — all eighteen rows reproduce, and all 168 witnesses are Sidon rulers.

## What I checked myself

`check_independent.py` (94 assertions, 0 failures, `check.log`) re-derives everything from the raw
b-files with code that shares nothing with either deliverable:

- the four OEIS b-files it reads match fresh fetches byte for byte, and `A003022`'s `k ≤ 28`
  values match the classical ruler table a second time;
- all 28 A106683 rulers are Sidon and their diameters equal `G(k)`;
- `h(N) = max{k : G(k) ≤ N−1}` for all 586 values, and reproduces A143824 and A227590;
- **exhaustive** search confirms `h(N)` for every `N ≤ 40` from the definition;
- all 112 certificate rows re-verify in integers, and the four `c` ranges are exactly as claimed;
- the four sharpness witnesses are Sidon and force `c−1` to fail;
- all 54 exact values have both halves (integer upper bound + a witness in range), and agree with
  the table at every shared `N`;
- the relaxed AM–GM prefix endpoints `1, 6, 21, 62, 193, 480, 1019, 1930, 3357` recompute;
- the maximiser `N = 493`, the `D`-records and the ten `D = 4` runs recompute exactly.

[`C_endpoint/check_endpoint.py`](C_endpoint/check_endpoint.py) (13 assertions, 0 failures) does the
same for the one value past the table: the witness from the definition, `a(28) = 585` from a fresh
b-file, and the endpoint lemma's conclusion decided by exhaustive search for `n = 2..8`.

Two of my own assertions were wrong on the first run (an off-by-one in the pair-count bound and a
miscomputed slack at `N = 63`); both were my errors, are fixed, and are why the loop now prints the
values it tests rather than only `PASS`.

## Reproduce

```sh
cd results/erdos30/A_upper_bounds && python3 verify_certificates.py && sha256sum -c SHA256SUMS
cd results/erdos30/B_table_audit  && bash fetch_data.sh && python3 audit.py
cd results/erdos30 && bash fetch_data.sh && python3 check_independent.py   # 94 checks, ~35 s
cd results/erdos30/C_endpoint && python3 check_endpoint.py                 # 13 checks, <1 s
cd results/erdos30/F_lean && ./build.sh                                    # ~2 min, 4 files + 2 checks
cd results/erdos30/G_excess && bash fetch_data.sh && python3 check_excess.py # 10 checks, ~20 s
```

Each directory fetches its own OEIS inputs; the b-files are not vendored (OEIS content is
CC BY-SA 4.0, this repository is MIT / CC BY 4.0), which is why `.gitignore` excludes `data/` and
`fetched/`. `check_independent.py` writes one line per assertion, then a failure count.

## Not established

`a(29)` is unknown (only `a(29) ≥ 587`), so `h(588) ∈ {28,29}` is as far as it goes: no 29-mark
search is closed, and the `UNKNOWN` solver runs contribute nothing. No asymptotic upper or lower
bound, no progress on the `N^ε` conjecture, and no value beyond `h(587) = 28` (which itself rests on
the published `a(28) = 585`). The `c` values are finite and method-dependent: they are the sharp
constants of *this* finite form of the Erdős–Turán argument on the stated interval, not the sharp
constants of the problem.
