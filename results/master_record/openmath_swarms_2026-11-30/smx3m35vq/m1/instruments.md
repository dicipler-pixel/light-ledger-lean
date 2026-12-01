# Instrument audit (d7, member m1) — the four skills as measuring devices

All commands run from the project root
`/workspace/nucleus/work/projects/p-53201fa78a4546d781a31ed3f7a486be/repo/` on
2026-11-30, 18:39–18:52 UTC. "Version" below is always the string the tool itself prints.

## 1. The panel

| skill | route | what it prints | current upstream? | coverage boundary found |
|---|---|---|---|---|
| knotinfo-query | Python 3 reads a checksum-pinned PyPI wheel of `database_knotinfo` (17 MB), cached; refreshed weekly | `database_knotinfo 2026.11.2` | **yes**: PyPI `info.version` = `2026.11.2` at 2026-11-30T18:4xZ | 12,966 knot rows including the unknot, 12 distinct crossing numbers (prime knots to 13 crossings, one per mirror pair); LinkInfo is a *separate* table: 4,188 oriented rows, 9 crossing numbers |
| lmfdb-query | MCP `https://mcp.lmfdb.org/mcp`; **no `mcp_connect` tool is available to this agent**, so public `https://www.lmfdb.org/api/` was used | the API returns a per-response `timestamp` (`2026-11-30T18:46:35.810583`) and **no data release** | n/a | table-level REST; an LMFDB verdict can carry a *date*, not a version |
| pi-base-query | one floating bundle `https://pub-65041ca69d744da88ade13abd31ad834.r2.dev/refs/heads/main.json`, cached 1 day | `π-Base data 3e5220e8b1f3` (full sha `3e5220e8b1f35e3e48556b3ed31d2871dbfcec48`) | **yes**: live bundle at run time has the same sha; 251 properties, 227 spaces, 948 theorems | general topology only |
| ljcr-query | pinned GitHub blob `git-blob:c5a01874…`, indexed in SQLite | `commit e936aab (2026-11-12, 'Final update'), newer than Zenodo version 1.3 (2026-04-24)`; cache built 2026-11-30, 1,085,783 ds rows | pinned by commit, not floating | ds: v from 7 to 749,999, 324,396 distinct v; statuses `All` 163, `Yes` 31,388, `Open` 102,719, `No` 951,513 |
| optimization-constants-query | GitHub archive | `at commit 9044cca of 2026-11-30` (from `optconst.py cite 5a`) | commit-pinned | — |
| erdos-problems-query | teorth/erdosproblems daily cache + erdosproblems.com | `status: open (the later of the next two dates: 2025-08-31)` | dated, not versioned | — |
| oeis-query | live `oeis.org` | **no version string at all** | live | query date only |

Consequence for the standard of evidence: four of these can be cited by release (KnotInfo
release, π-Base revision, LJCR commit, optconst commit); three cannot (LMFDB, OEIS, and the
erdosproblems.com statements), and those verdicts must carry the query date instead.

## 2. Failure modes that produce a *silently wrong* database answer

Each was reproduced; the command and the tool's own words are given.

**F1. Name resolution.** `knotinfo.py` accepts KnotInfo names only. The Atlas's four
conventional names all fail, exit status 1, with no "out of range" or "conventional name"
hint:

```
$ knotinfo.py show "T(3,4)"       -> knotinfo.py: no knot named 'T(3,4)'
$ knotinfo.py show "figure-eight" -> knotinfo.py: no knot named 'figure-eight'
$ knotinfo.py show "square"       -> knotinfo.py: no knot named 'square'
$ knotinfo.py show "3_1#3_1"      -> knotinfo.py: no knot named '3_1#3_1'; close: 13n_131, 13a_131, ...
```

The `close:` list is drawn from the 13-crossing table, so a composite reads as a typo. The
resolution has to be made by mathematics before a query exists: trefoil `3_1`,
figure-eight `4_1`, `T(3,4)` = `8_19`, square knot = `3_1 # mirror(3_1)`. KnotInfo has one
row per mirror pair and prime knots only, so the composite has no row, ever.

**F2. Spelling of an enumerated value.** KnotInfo spells it *amphicheiral*.

```
$ knotinfo.py find "symmetry_type~amphichiral"  -> (0 of 12966 knot rows match)
$ knotinfo.py find "symmetry_type~amphicheiral" -> (78 of 12966 knot rows match; first 50 shown ...)
$ knotinfo.py find symmetry_type=fullyamphicheiral -> (30 of 12966 knot rows match)
```

A zero-row answer here is a spelling artefact. Any "the database has no X" verdict must
quote the exact value string that was searched.

**F3. Table range is silent.** `show 14n_1` returns
`no knot named '14n_1'; close: 13n_1, 12n_1, 11n_1, 4_1, 13n_91` — the same message as a
misspelling. The bound is real and measurable: `stats crossing_number` gives 12 distinct
values over 12,966 rows, `stats crossing_number --links` gives 9 over 4,188. A card about a
knot above 13 crossings, or about a *link*, is out of table, not false.

**F4. Truncation, self-reported.** The tool prints the total, which is what makes counts safe:

```
$ knotinfo.py find determinant=5   -> (58 of 12966 knot rows match; first 50 shown, --all lists them)
$ knotinfo.py stats determinant    -> (12966 rows, 287 distinct values, first 40 shown)
```

So `58` is recoverable; a distribution over `determinant` is not (40 of 287 values shown).

**F5. A cell may be a range.** `stats bridge_index`:

```
  11184  3      714  2      536  [3,4]      531  4      1  1
```

536 rows have bridge index stored as the range `[3,4]`: they can be neither counted as 3 nor
as 2. Any count of a property must say how range-valued cells were treated.

**F6. LJCR is four-valued, and "no row" is not "no set".** Every ds row carries
`All` / `Yes` / `Open` / `No`. Arithmetically impossible parameters are refused before any
lookup: `ds 1000000 1000 1` -> `No (1000000,1000,1) difference set exists in any group:
k(k-1) = 999000 differs from lambda(v-1) = 999999`. `No` is a stored *nonexistence* claim
(e.g. v=16, k=6, lambda=2 in both groups of order 16); `Open` is a stored open case. A
member who reports the empty result of a filter as "does not exist" has confused three of
these four states.

**F7. π-Base is three-valued and counts ignorance.** `implies compact hausdorff then
"sequentially compact"` returns `False in π-Base: each space above is a counterexample
(2 known; 4 more spaces are not known either way)`; `implies monotonically normal then
collectionwise normal` returns `Proved by π-Base's theorems` with the theorem chain; a third
answer is `Open in π-Base`. Only "Proved" and "False" are verdicts.

**F8. Curvature is not in π-Base's vocabulary.** `property "CAT(0)"` -> `(0 properties)`;
`property curved` -> `(0 properties)`, at revision `3e5220e8b1f3` with 251 properties. The
Atlas's and `results/vp_vnp/`'s metric claims cannot be adjudicated there; the honest verdict
is "no property of that name exists", not "no counterexample exists".

**F9. OEIS offsets.** `oeis.py show A003022 offset` -> `2,2`: the sequence "length of the
shortest Golomb ruler with n marks" starts at n = 2. Any A-number quoted without its offset
can be off by two in the index.

**F10. Floating vs pinned.** π-Base (floating `main`, 1-day cache) and the Erdős status
(daily cache) can differ between two members a day apart; KnotInfo auto-refreshes weekly;
LJCR and optconst are commit-pinned. Only the printed release makes a verdict reproducible.

**F11. A DOI that does not contain the data.** `ljcr.py source ds` prints
`DOI none for this commit; ... the newest Zenodo version, 1.3 (https://doi.org/10.5281/zenodo.19740740),
predates this commit`. Quoting commit `e936aab` together with `10.5281/zenodo.10775931` (the
concept DOI) points a reader at an archive that predates the rows used. The tree's baseline
audit does exactly that.

## 3. What this changes

* A verdict from these tools is only as good as the value string, the table (knots vs links),
  the range, and the printed release. F2, F3 and F6 are the three ways an audit reaches a
  *confident false negative*; F5 and F9 are the ways it reaches a wrong *number*.
* The tree's own baseline (`results/DB_AUDIT_2026-11-30.md`) contains one false negative and
  one citation defect produced this way; see `verdicts.md` rows 7–8.
