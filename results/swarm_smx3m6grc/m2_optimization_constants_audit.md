# Optimization Constants audit (direction d4)

## Bottom line

At Optimization Constants commit **`9044ccaf94ae1f0db5b549027462239bba32e0bf` (2026-11-30)**, constant **5a, Sidon set size constant**, has README cell

- lower: **`0`** [Si38];
- upper: **`0.94304` (`0.942809048611`*)**.

Here `*` means *minimal verification so far*. The unasterisked upper row is COT26; the smaller parenthesized row is Nutz26 and is explicitly **unrefereed**. For upper bounds, smaller is stronger; “above” and “below” below are numerical comparisons, not judgements that the tree's certificate has been independently accepted.

The tree's self-built certificate is weaker than both upper frontiers. Its replayed certificate and WT diameter improvement lie between them: stronger numerically than COT26, weaker than Nutz26. The Nutz26 number quoted by the tree is exactly the current starred frontier. There is **no separate Golomb-ruler/diameter constant** in this repository: that side is the same 5a asymptotic constant with diameter coefficient `Gamma = 2*C_5a`.

## Exact database commands and release

Run from the project root with the supplied skill:

```sh
python3 .skill/optimization-constants-query/scripts/optconst.py refresh
# commit 9044ccaf94ae1f0db5b549027462239bba32e0bf of 2026-11-30 (unchanged)

python3 .skill/optimization-constants-query/scripts/optconst.py show 5a --all
python3 .skill/optimization-constants-query/scripts/optconst.py cite 5a
python3 .skill/optimization-constants-query/scripts/optconst.py list --all
for q in Sidon Golomb ruler diameter "difference set"; do
  python3 .skill/optimization-constants-query/scripts/optconst.py search "$q" --all
done
for id in 1a 1c 5b; do
  python3 .skill/optimization-constants-query/scripts/optconst.py show "$id"
done
for q in 0.9432684124591 0.9432684 1.8860636456          0.942809491151629 0.943260253; do
  python3 .skill/optimization-constants-query/scripts/optconst.py search "$q" --all
done
```

Every query printed the same commit/date and the warning that the site does not certify bounds. The 5a page is <https://teorth.github.io/optimizationproblems/constants/5a.html>; its pinned source is <https://github.com/teorth/optimizationproblems/blob/9044ccaf94ae1f0db5b549027462239bba32e0bf/constants/5a.md>.

The definition is the smallest `C_5a` for which Sidon sets in `{1,...,N}` have cardinality `N^(1/2) + (C_5a + o(1))N^(1/4)`. The README cell, not the last history row, is the recorded frontier.

## Recorded 5a frontier and references

| Bound | Recorded value and mark | Reference/status in the repository |
|---|---:|---|
| lower | `0` | James Singer (1938), *A theorem in finite projective geometry and some applications to number theory*, Trans. AMS; no `*`. |
| upper, best unasterisked | `0.94304` | Daniel Carter, Kevin O'Bryant, Terence Tao, *On the diameter and distribution of Sidon sets*, [arXiv:2610.36207](https://arxiv.org/abs/2610.36207), submitted 26 Oct 2026 [COT26], Corollary 1.2. The row states `k <= sqrt(N) + 0.94304 N^(1/4) + 0.44466` for `k >= 483`; the all-`k` explicit coefficient is `0.945`. No `*`. |
| upper, best including starred | `0.942809048611`* | nütz (`@cybergenesis621`), [Nutz26], source commit `a790712`, November 2026; **unrefereed**. Symmetric Hou–Zhao certificate at `n=4096, m=8192, L=12`; the row claims 98,305 exact 256-bit covering checks and a Lean 4.33.1 proof, while noting that transfer to Sidon sets still relies on Hou–Zhao Lemma 2.1. Recent-progress entry dated 27 Nov 2026, labelled unverified. |

Two further rows matter for placement rather than for the current frontier:

- [Akw26] is `0.9428095`* (John Akwei, report v6, unrefereed). Its comment records Varlamov's independent `m=1024,L=12` certificate with `gamma <= 0.942809491151629` [Var26].
- [Mad26] is `0.94325`* (Josh Madeiros, forum announcement, not arXiv), with a stated fallback `0.943260253...` on the same `m=32,L=4` grid as the tree's small certificate.

The page's smoothing-floor comment is not a lower bound on `C_5a`: the recorded lower bound remains `0`. The tree's open FLOOR claim is therefore not settled by this lookup.

## Where the tree's numbers sit

I reran the tree's three local certificate checks; the values below are the checked safe values, not just the shortened captions.

| Tree item | Locally checked value | Against COT26 `0.94304` | Against Nutz26 `0.942809048611`* | Placement |
|---|---:|---:|---:|---|
| self-built `m=32,L=4` certificate | `gamma <= 0.9432684124590666` | above by `0.0002284124590666` | above by `0.0004593638480666` | **Above both; weaker than both frontiers.** It is also above Mad26's stated fallback by `0.0000081594590666`. Exact searches for `0.9432684` and `0.9432684124591` found no repository row. |
| replayed supplied certificate | `gamma <= 0.942809491151628931` (ceiling at `1e-18`) | below by `0.000230508848371069` | above by `0.000000442540628931` | **Between the two.** It is the Var26 certificate inside the starred Akw26/Var26 family, not a separate tree-owned record. |
| tree knows Nutz26 `n=4096` | `0.942809048611`* | below COT26 | equal to Nutz26 | **At the current starred recorded frontier**, with the repository's unrefereed/minimal-verification qualification. |
| WT-triple, converted to 5a form | `1.8860636456/2 = 0.9430318228` | below the README value by `0.0000081772`; below exact COT diameter conversion `0.943035` by `0.0000031772` | above by `0.000222774189` | **Between the two**, as a tree-claimed improvement, not a database row. Exact search for `1.8860636456` found no repository row. |

Two caption cautions are necessary:

- `0.9432684` is a downward truncation of the checked small-certificate value, hence is **not a safe printed upper bound**. Use the tree's own safer `0.9432684124591` (or the checker output above).
- Likewise `1.8860636` rounds downward; the tree's safe printed forms are `1.8860636456` or `1.886063646`.

## Diameter / Golomb-ruler normalization

For the asymptotic diameter inequality

`diam(A) >= k^2 - Gamma*k^(3/2)`,

the corresponding 5a coefficient is `C_5a = Gamma/2`. Thus:

- COT26's **`1.88607`** gives exactly `0.943035`, safely rounded in the README as `0.94304`. I checked the arXiv v1 abstract directly: it states this diameter bound for `k >= 483`, the all-`k` bound with `1.89`, and the extension to `gamma`-Golomb rulers.
- Nutz26's `0.942809048611`* has numerical diameter equivalent **`1.885618097222`***. This is a normalization conversion, not an additional recorded diameter theorem or row.
- The tree's WT **`1.8860636456`** is below COT26 by **`0.0000063544`** (a genuine numerical improvement in that normalization) but above the Nutz26 equivalent by **`0.000445548378`**. It must not be described as the overall best known value.

The WT comparison uses the same large-`k` setting: the local checker certifies its `k_0 < 483` condition. The Nutz conversion is only an asymptotic numerical comparison and carries no claim about an explicit additive constant or threshold.

## What the keyword searches actually found

- `search Sidon --all`: five hits: **1a**, **5a**, **5b** by name and **1b**, **3d** elsewhere on their pages. Only 5a is the tree's size/diameter constant. The tree uses the word “autocorrelation” in other arguments, but I found no claim about 1a's continuous extremal problem, and no `(4,5)`-set claim involving 5b.
- `search Golomb --all`: **no match**. The COT26 reference and diameter/Golomb content are nevertheless present inside 5a's row; absence of a separate “Golomb” page is not absence of the theorem.
- `search diameter --all`: nine hits; **5a** is the relevant one. The others are convex covers, Borsuk dimension, discrepancy, knots, trace, and prime-gap entries.
- `search ruler --all`: only **1c**, Barnard–Steinerberger autocorrelation. Its comment uses the perfect difference-basis ruler `{0,1,4,6}` as an elementary example; it does not record the `k^2-Gamma*k^(3/2)` Sidon/Golomb diameter coefficient.
- `search "difference set" --all`: **3e, 1c, 3d, 4b**. These concern sum-difference exponents, generalized difference bases/autocorrelation, and square differences, not a separate perfect/Singer `(v,k,1)` difference-set constant.

For completeness, the keyword-adjacent README cells (not tree numbers) are:

| Constant | Recorded cell at this commit | Why it is not another frontier for this audit |
|---|---|---|
| 1a, Sidon set autocorrelation | lower `1.31 (1.3113*)`; upper `1.5027435 (1.502664613439360*)` | A continuous autocorrelation problem, not the 5a cardinality coefficient. |
| 5b, Sidon density inside `(4,5)` sets | lower `0.5294 (0.52947*)`; upper `0.5714 (0.5556*)` | Largest Sidon subsets of `(4,5)`-sets, a different extremal problem. |
| 1c, Barnard–Steinerberger autocorrelation | lower `0.410378195`; upper `0.4107675 (0.41076725*)` | The sole “ruler” keyword hit, through a difference-basis example only. |

`list --all` printed 129 constants and no separately named Sidon-diameter or Golomb-ruler constant. This is a repository-coverage statement, not a proof that no other relevant formulation exists anywhere.

## What I recomputed, and what remains external

Commands run from the project root:

```sh
python3 results/erdos30/L1_analytic/replay_certificate.py \
  results/erdos30/L1_analytic/varlamov_certificate.json
python3 results/erdos30/L1_analytic/cot_wt/check_wt_independent.py \
  results/erdos30/L1_analytic/cot_wt/cert_400.json
sha256sum results/erdos30/L1_analytic/varlamov_certificate.json
```

Results:

- Replay: all **12,289** covering inequalities passed, minimum ratio `1`, final inequality equality, `FAILURES: 0`; `gamma = 0.942809491151628931` as a `1e-18` ceiling. The local certificate SHA-256 is **`fece83947509adf9c342c5e0e6a5739c3915ed62a6a5d3ec8d9141ab6e4f80ab`**, exactly matching Var26's hash on the 5a page.
- WT: exact rational arithmetic gave `4*alpha*beta = 3.5572360752094867... < 1.88607^2`, all 401 covering inequalities passed, and the `k_0 < 483` check passed. This verifies the stored WT certificate arithmetic, not COT's transfer theorem.
- Small certificate: I ran its independent Fraction checker with only its stale hard-coded input path rewired to `results/erdos30/L1_analytic/small_cert/W_m32L4.npy`. All 129 covering inequalities passed, `a=341/256`, `b>0`, and `gamma <= 0.9432684124590666`. This verifies the stored finite certificate, not Hou–Zhao's analytic transfer theorem.

I also read the pinned primary-source READMEs for [Nutz26 at `a790712`](https://raw.githubusercontent.com/cybergenesis621/math/a79071215ee6698489da598fcafd4ebf7d978997/proofs/world-records/sidon-c5a-erdos30/README.md) and [Var26 at `091844e`](https://raw.githubusercontent.com/ArseniyVarlamov/sidon-c5a-certificate/091844ea70a50bd042d6687ca0004ec7c9f1849f/README.md). They report the same headline numbers and limitations. I did **not** rerun Nutz26's 98,305 checks or its Lean file, and I did not independently prove COT26 or Hou–Zhao. Those remain sourced claims, not local verification.

## Tree wording that should not survive unchanged

1. `results/erdos30/BOARD.md` still calls `0.9428095` the “state of the art.” That is stale relative to Nutz26 `0.942809048611`*.
2. Its small-certificate phrase “beating the published record” is also stale if it means the current recorded unasterisked frontier: the small certificate `0.943268412...` is above COT26 `0.94304`. It does beat Hou–Zhao's older `0.9435` row.
3. `results/DB_AUDIT_2026-11-30.md` calls COT26 the “refereed best.” The database only supports **best unasterisked**; `*` is a verification mark, not a refereeing mark, and the cited COT source is arXiv v1.
4. The same audit's phrase “the WT-triple is the second-best recorded value” is unsupported. The smaller Akw26/Var26 values are on the page, and the WT value itself is not a repository row. Frontier comparisons should be used instead of an ordinal rank.

No improvement was proposed and no tree file was edited.

## Repository citation

`optconst.py cite 5a` printed:

```bibtex
@misc{optimization-constants-repo,
  title = {Optimization Constants in Mathematics},
  author = {Davis, Damek and Ivanisvili, Paata and Tao, Terence and contributors},
  year = {2026},
  howpublished = {GitHub repository},
  url = {https://github.com/teorth/optimizationproblems}
}
```
