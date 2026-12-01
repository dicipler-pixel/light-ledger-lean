# Provenance and citation audit of the Atlas (swarm smx3m35vq, member m4, direction d5)

Skill: `math-databases` (cross-database discipline: choose the database, record the query, the version and the row).
This report covers the class of Atlas claims that no *value* database settles: the claims the cards make about the
**sources they rest on**. Every card in `results/atlas_bridges.md` carries a `REF` line; 48 of them are split into
`paper · plate · method · prior source · status`, 163 carry the original string. A `prior source` is a claim of the
form "this object is in the literature, at this place", and a bibliographic claim is exactly what a literature
database holds or does not hold. So each is auditable: verified (a record exists with the same authors, title,
venue, volume, pages, year), refuted (a record exists and the card's citation is wrong), or out of scope (no
database in reach can settle it — say why).

## 0. Databases used, with what they print

| database | route | what the tool prints as its version | query date |
|---|---|---|---|
| zbMATH Open | `.skill/zbmath-query/scripts/zbmath.py show/search` (REST, api.zbmath.org) | **no release string**; the stable stamp is each record's Zbl number and https://zbmath.org/ id. Footer: "zbMATH Open data, CC BY-SA 4.0" | 2026-11-30 |
| Crossref | `https://api.crossref.org/works/<DOI>` | no release string; publisher-deposited metadata, `issued` date per record | 2026-11-30 |
| arXiv | `https://export.arxiv.org/api/query?id_list=...` | per-record id with version suffix (`v1`, `v2`) and `published` date | 2026-11-30 |
| OEIS | `.skill/oeis-query/scripts/oeis.py show A001116 / A257479` | A-number and page URL; no release date | 2026-11-30 |
| SnapPy | `python3 -c "import snappy; snappy.__version__"` = **3.3.2** | computation, not a database — used only where marked | 2026-11-30 |

A `show <DOI>` query is the exact command `python3 .skill/zbmath-query/scripts/zbmath.py show <DOI>`; a title query
is `... search '<fields>'`. Raw outputs for every zbMATH query are in `work/zb/*.txt`, the Crossref dump in
`work/crossref.json`, the arXiv response in `work/arxiv.xml`, the extracted REF lines in `work/refs.txt`.

## 1. Card table — external citations

All 18 DOIs in the Atlas resolve in Crossref (18/18). Page ranges, volumes, years and author lists below are the
Crossref row unless the zbMATH row is named. "Zbl" is the zbMATH record; where zbMATH has no record for that DOI the
row says so and the verdict rests on Crossref, which is the DOI's own registry — a different database, stated.

| card | claim in the card (REF) | query | database answer | verdict |
|---|---|---|---|---|
| B6 | I. Peschel, J. Phys. A 36 (2003) L205–L208, doi:10.1088/0305-4470/36/14/101 | `show` that DOI | Zbl 1049.82011, Peschel, Ingo, J. Phys. A 36 No. 14, L205–L208 (2003); Crossref agrees | **verified** |
| B7 | J. Levine, Comment. Math. Helv. 44 (1969) 229–244, doi:10.1007/BF02564525 | `show` that DOI | Zbl 0176.22101, "Knot cobordism groups in codimension two", CMH 44, 229–244 (1969) | **verified** |
| B7 | "A. Tristram (1969) — citation not verified" | `search 'au:Tristram'` | Zbl 0191.54703, **Tristram, A. G., "Some cobordism invariants for links", Proc. Camb. Philos. Soc. 66, 251–264 (1969)**, https://zbmath.org/3304750 | **verified — the marker can be removed**; the 1969 citation is the second half of "Levine–Tristram" |
| B7 | P. M. Gilmer, C. Livingston, Proc. Amer. Math. Soc. 144 (2016) 5407–5417, doi:10.1090/proc/13129 | `show` that DOI | Zbl 1361.57010, PAMS 144 No. 12, 5407–5417 (2016), "Signature jumps and Alexander polynomials for links" | **verified** as to identity; the card's quoted sentence ("can have discontinuities only at roots of the Alexander polynomial") is *not* settled: the zbMATH record carries no review or summary |
| B10 | R. Riley, Quart. J. Math. Oxford 35 (1984) 191–208, doi:10.1093/qmath/35.2.191 | `show` that DOI | Zbl 0549.57005, "Nonabelian representations of 2-bridge knot groups", Q. J. Math. Oxf. II Ser. 35, 191–208 (1984) | **verified** |
| B10 | K. Jo, H. Kim, arXiv:2601.17433 (2026), §4 | arXiv API `id_list=2601.17433` | arXiv:2601.17433**v1**, "Symplectic quandle Method and SL(2,C)-representations of 2-bridge Knots", Jo & Kim, published 2026-01-24; abstract derives "recursive formulas for Riley polynomials and Alexander polynomials" | **verified** (authors, year and subject); the `§4` locator is not in the metadata |
| B11 | W. P. Thurston, Bull. Amer. Math. Soc. 6 (1982) 357–381, doi:10.1090/S0273-0979-1982-15003-0 | `show` DOI + Crossref | Zbl 0496.57005 gives **357–379**; Crossref gives **357–382**; card says **357–381** | **identity verified; page range unresolvable** — the two databases disagree with each other and with the card. Not a refutation; recorded as a conflict |
| B11 | D. Zagier, Invent. Math. 83 (1986), doi:10.1007/BF01388964 | `show` DOI | Zbl 0591.12014, Invent. Math. 83, 285–301 (1986) | **verified** (the card omits the page range; nothing it states is wrong) |
| B14 | C. A. Egan, C. H. Lineweaver, Astrophys. J. 710 (2010) 1825, doi:10.1088/0004-637X/710/2/1825 | Crossref; zbMATH | ApJ 710, 1825–1834 (2010), "A larger estimate of the entropy of the universe"; **no zbMATH record for this DOI** (physics venue) | **verified** in Crossref; not in zbMATH's reach with this query |
| B27 | P. Salamon, R. S. Berry, Phys. Rev. Lett. 51 (1983) 1127 | Crossref; `search 'au:Salamon au:Berry ti:thermodynamic'` | PRL 51, 1127–1130 (1983), "Thermodynamic length and dissipated availability"; no zbMATH match | **verified** in Crossref |
| B27 | D. A. Sivak, G. E. Crooks, Phys. Rev. Lett. 108 (2012) 190602 | Crossref; `search 'au:Sivak au:Crooks'` | PRL 108, article 190602 (2012), "Thermodynamic metrics and optimal paths"; no zbMATH match | **verified** in Crossref |
| B28 | D. Bures, Trans. Amer. Math. Soc. 135 (1969) 199–212, doi:10.1090/S0002-9947-1969-0236719-2 | `show` DOI (zbMATH: **no document**); `search 'au:Bures ti:Kakutani'`; Crossref | Crossref: Bures, "An extension of Kakutani's theorem on infinite product measures…", Trans. AMS 135, 199–212 (1969). zbMATH by title: **Zbl 0176.11402**, same volume/pages — and zbMATH's own DOI for it is 10.2307/1995012, not the card's | **verified**; note the two databases carry different DOIs for one paper, the card's AMS DOI is valid |
| B28 | A. Uhlmann, Rep. Math. Phys. 9 (1976) 273–279, doi:10.1016/0034-4877(76)90060-4 | `show` DOI | Zbl 0355.46040, Rep. Math. Phys. 9, 273–279 (1976) | **verified** |
| B29 | R. T. Seeley, Proc. Sympos. Pure Math. 10 (1967) 288–307, doi:10.1090/pspum/010/0237943 | `show` DOI (zbMATH: **no document**); `search 'au:Seeley ti:complex ti:powers'`; Crossref | Crossref: "Complex powers of an elliptic operator", PSPM, 288–307, 1967. zbMATH by title: **Zbl 0159.15504**, PSPM 10, 288–307 (1967) | **verified** |
| B29 | B. S. DeWitt, *Dynamical Theory of Groups and Fields*, Gordon & Breach (1965) — "book, no DOI" | `search 'au:DeWitt ti:dynamical ti:groups ti:fields'` | **Zbl 0169.57101**: "Dynamical theory of groups and fields", *London–Glasgow: Blackie & Son Ltd.*, XV, 248 p. (1965); also Zbl 0148.46102, the 1964 Grenoble lecture version, 585–820 | **title/author/year verified, publisher not**: the record names Blackie & Son, the card names Gordon & Breach (the New York imprint). Not refuted, but the card states as its source an imprint the database does not |
| B49 | T. Dimofte, S. Garoufalidis, Geom. Topol. 17 (2013) 1253–1315, doi:10.2140/gt.2013.17.1253 | `show` DOI | Zbl 1283.57017, GT 17 No. 3, 1253–1315 (2013) | **verified** |
| B49 | T. Ohtsuki, Y. Takata, Geom. Topol. 19 (2015) 853–952, doi:10.2140/gt.2015.19.853 | `show` DOI | Zbl 1332.57013, GT 19 No. 2, 853–952 (2015) | **verified** |
| B49 | S. Garoufalidis, S. Yoon, arXiv:2411.03801 (2024) — "proves the conjecture for hyperbolic 2-bridge knots" | arXiv API `id_list=2411.03801` | arXiv:2411.03801**v2**, "1-loop equals torsion for two-bridge knots", Garoufalidis & Yoon, published 2024-11-06; abstract: "We prove this conjecture for hyperbolic 2-bridge knots" | **verified, verbatim** — the card's restriction to hyperbolic knots is the paper's own |
| B49 | "an earlier entry here cited their CNTP 12 (2018) Quantum modularity paper, which contains no Reidemeister torsion" | `search 'au:Dimofte au:Garoufalidis'` | Zbl 1447.57014, "Quantum modularity and complex Chern–Simons theory", Commun. Number Theory Phys. 12 No. 1, 1–52 (2018) | **paper verified at the stated volume/year; the content claim is not database-settleable** (summary withheld for licence) |
| B53 | S. Garoufalidis, T. T. Q. Le, Geom. Topol. 9 (2005) **1253–1295**, doi:10.2140/gt.2005.9.1253 | `show` DOI + Crossref | Zbl 1078.57012, "The colored Jones function is q-holonomic", **Geom. Topol. 9, 1253–1293** (2005); Crossref page "1253-1293" | **refuted as to the page range. Correction: "1253–1295" → "1253–1293"** |
| B61 | E. Tiesinga, P. J. Mohr, D. B. Newell, B. N. Taylor, Rev. Mod. Phys. 93 (2021) 025010, doi:10.1103/RevModPhys.93.025010 | Crossref; `search 'au:Tiesinga'` | RMP 93, **article-number 025010**, issued 2021-06-30, "CODATA recommended values of the fundamental physical constants: 2018"; no zbMATH record | **verified** in Crossref |
| B72 | C. Davis, W. M. Kahan, SIAM J. Numer. Anal. 7 (1970) 1–46, doi:10.1137/0707001 | `show` DOI | Zbl 0198.47201, "The rotation of eigenvectors by a perturbation. III", SIAM J. Numer. Anal. 7, 1–46 (1970) | **verified** |
| B89 | C. Mahaux, H. A. Weidenmüller, *Shell-Model Approach to Nuclear Reactions*, North-Holland (1969) — "book, no DOI" | `search 'au:Mahaux py:1969'`, `search 'au:Mahaux ti:shell'` | **no documents match** | **not found with these queries in zbMATH Open.** Not a refutation: physics monograph, likely outside its coverage. Left open |
| B93 | M. F. Atiyah, V. K. Patodi, I. M. Singer, Math. Proc. Cambridge Philos. Soc. 77 (1975) 43–69 (I), 78 (1975) 405–432 (II), 79 (1976) 71–99 (III) — "no DOI checked" | `search 'au:Atiyah au:Patodi au:Singer'` | Zbl 0297.58008 (77, 43–69, 1975); Zbl 0314.58016 (78, 405–432, 1975); Zbl 0325.58015 (79, 71–99, 1976) | **verified**, all three volume/page/year triples exact. The card's "no DOI checked" can be filled: 10.1017/S0305004100049410, 10.1017/S0305004100051872, 10.1017/S0305004100052105 |
| B93 | S. Agmon, *Lectures on Exponential Decay…*, Princeton Univ. Press (1982), doi:10.1515/9781400853076 | `search 'au:Agmon ti:exponential ti:decay'` + Crossref | **Zbl 0503.35001**: Mathematical Notes 29, Princeton University Press; University of Tokyo Press, 118 p. (**1982**). The DOI resolves in Crossref as an *edited-book* dated **1983** | **verified** — the card's 1982/Princeton is the zbMATH row; the DOI points at the De Gruyter e-edition, whose Crossref year is 1983. Two editions, one work |

Counts over the 25 citation rows above: **20 verified**, **1 refuted** (B53 page range), **1 partly verified** (B29
DeWitt's publisher), **1 conflict between databases left standing** (B11 Thurston's page range, where the card
matches neither zbMATH nor Crossref), **1 open** (B89, not in zbMATH with two queries), and **1 verified only as to
identity** (B7 Gilmer–Livingston, whose quoted sentence no zbMATH record can settle) — the last is inside the 20.

## 2. Card table — sources the Atlas names but the corpus does not hold at that version

`results/corpus/` holds 39 files and is the audit's only text for the owner's own papers. The 211 `REF` lines carry 35 distinct source strings besides
`paper —` (46 cards name no paper at all); the 35 normalise to about 28 documents because five documents are
spelled two ways. Matching each `paper` field against the
corpus file names:

| source named in REF | cards | corpus file | verdict |
|---|---|---|---|
| Connection Energy **v16** | 25 (B183–B207, consecutive) | `nonnormality_is_connection_energy_v7.txt` (v7, dated 17 Sep 2026) | **version mismatch**; `results/corpus/LATEST_VERSIONS.md` (30 Nov) states the current edition is **v15** (Zenodo 23787997), so v16 is named by the Atlas, absent from the corpus, and not the edition the tree calls current |
| Black Hole **v8.4** — spelled "Black Hole v8.4" on B36 and B171–B182, "BH v8.4" on B121 | 14 | `bh_paper_v8_5_1.txt` (v8.5.1) | **version mismatch**; LATEST_VERSIONS names `bh_paper_v10` as current |
| IQGT **v7.3.1** | 13 (B74, B109–B120…) | `iqgt_grassmannian_v7_2.txt` (v7.2) and `iqgt_grassmannian_v6.txt` | **version mismatch** |
| **all other named sources, 106 cards**: VOTKP v2.9 12; FOFT v2 8 (+1 "FOFT v2 §10.2"); Ladder v4 6; Light ed. 7.2 6; Suns v1.5 5; Three-Body v3 5; Offset v31 5; UPG v3.2 3 (+2 "Universal Projector Geometry v3.2"); Price of a Direction v4 6; Paper XI v21 4; SCREEN-PROG-03 3; Projector calibration 3; What Transport Keeps 4; Dirac Time v3 7; Operator-First Atlas v5 6; Four-Body Problem 2 (+1 "Four-Body Problem Thm 1"); Directional Transport Geometry 1; Earth–Moon note v1 1; Filament Operator rev. 4 1 (+1 "Filament rev. 4"); Non-normality v7 1; What Russell Saw 1 | 106 | matching files present in `results/corpus/` | match; the bracketed variants are one document under two strings, as is "Gravity Ledger **Ed.** 6" (7 cards) vs "**ed.** 6" (4 cards) — a normalisation defect that makes any by-source count wrong. 46 + 25 + 14 + 13 + 106 + 2 + 3 + 2 = 211 ✓ |
| Obstruction interfaces | 2 | `obs.txt` (title: "Spectral Stability Across Obstruction Interfaces…") | match, by content not by filename |
| Coboundary v7 / k/3 permutation paper | 3 | `paper_v7.txt` ("The permutation coboundary constant … is k/3") | match, by content |
| Sofic trace | 2 (B94, B96) | no corpus file bears that name; "sofic" appears only inside `iqgt_grassmannian_v6/v7_2`, `paper_v7`, `Light_Research_Edition_7_2` | **no document of that name in the corpus** — the two cards' source cannot be located |

So **52 of 211 cards name a version of their source that is not the file in `results/corpus/`**, and 2 more name a
document the corpus does not contain. This is not a mathematical refutation of anything: it is the reason those
cards cannot be checked against the corpus at the version they cite, and it is the single largest provenance hole
in the Atlas.

### 2b. Cards whose source is stated to be unnamed

Four `REF` lines name the prior source as unnamed — these are out of scope for *every* database, by the Atlas's own
admission, and the tree's own `status (audit) imported` says the claim is the source's:

| card | REF says | verdict |
|---|---|---|
| B33 | "prior source an unnamed tomography paper"; body: "The −0.99931 is the source's, on data not reproduced here" | **out of scope** — an unnamed paper and unreproduced data; no query can find it |
| B52 | "prior source an unnamed source (\"gap overlap\")"; body: "the overlap is entered as the source's" | **out of scope** |
| B62 | "prior source an unnamed galaxy scaling study"; "The galaxy numbers are the source's" | **out of scope** |
| B77 | "prior source \"kissing records\" (unnamed table)" | **out of scope as stated**: the card names no value. Checked what it does say: OEIS `A257479` (maximal kissing number in n dimensions) carries exact values only for n = 1..4 (2, 6, 12, 24) and `A001116` gives maximal *lattice* kissing numbers for n = 0..9 (0, 2, 6, 12, 24, 40, 72, 126, 240, 272). The card's "known exactly only in a few dimensions" and "records still being moved" are consistent with those rows; its own "dimension-11 record" is cited to a table it does not name, so there is no number to check |

### 2c. Provenance metadata that contradicts itself

The 48 split REF lines carry a `status (audit)` field. Ten of them read `imported — the card itself names it as the
source's`; four of those do name an external source (B6, B14, B27, B29 — all verified in §1). **The other six name
nothing**, so the status asserts a source the same line does not give:

| card | REF `paper` | REF `prior source` | what the card attributes to "the source" |
|---|---|---|---|
| B33 | — | "an unnamed tomography paper" | "The −0.99931 is the source's, on data not reproduced here" |
| B45 | — | — | "The source's amplitude A = −5√2/16 belongs to its own family" |
| B52 | — | "an unnamed source (\"gap overlap\")" | the overlap of gap sizes |
| B62 | — | "an unnamed galaxy scaling study" | "The galaxy numbers are the source's" |
| B69 | — | — | "The 42-direction ranking is the source's" |
| B83 | — | — | "The source's 2.7% → 25.8% and 1.7 × 10⁻⁵ are its own run" |

Two more are marked `own discovery; an earlier source is named but not identified`: **B76** ("a 2026 counterexample to
the Maxwell bound") and **B77** ("kissing records", unnamed table). None of these eight can be settled by any
database, because the object to be looked up is never identified: no author, title, year, venue, id or DOI. This is
the provenance hole behind the cards that quote a source's *number* — B45, B69, B83 quote a definite number attributed
to a source they do not name — and it is the same class of defect as "citation not verified", one step worse: not
unverified but unverifiable.

## 3. Table — the Atlas as an artefact (the "211 cards" premise)

| claim | how checked | answer | verdict |
|---|---|---|---|
| `results/atlas_bridges.md` has **211** cards | `grep -c '^## B'`; ids parsed with a regex | 211 headers, 211 **unique** ids, B1…B211, no duplicates | **verified** |
| the v5 render has the same 211 cards | `<article class="card" id="B\d+">` over `results/atlas/operator_first_atlas_continuous_v5.html` | 211 articles, same id set | **verified** |
| "the parsed cards are `results/atlas_bridges.json`" | length of the JSON list, id set | **207 cards**; missing exactly **B208, B209, B210, B211**; for the 207 shared ids the `hero`, `eq`, `grade`, `route` fields are identical to the md (0 differences) | **refuted as a description of the JSON**: four cards exist in the md and in the v5 HTML and in no JSON entry |
| where the divergence came from | `git log -- results/atlas_bridges.json`, `… .md` | JSON last written 2026-11-23 (`925cbe0`, "Add the fit audit"); md regenerated 2026-11-24 (`ec8a1f9`, "Regenerate atlas_bridges.md: it was stale against the committed v5 HTML") | the JSON was left behind when the md was regenerated; `results/specs/CORPUS.md` still says "All **207** bridges parsed" |
| a later render exists | same regex over `…_v6.html` (2026-11-27) | **212** cards: v6 = v5 + **B212** | the tree has three card counts, 207 / 211 / 212, for one Atlas |
| "the 48 cards whose reference was split carry `paper · plate · method · prior source · status`" | count REF lines containing all five labels | exactly **48**; 163 carry the original string; 48 + 163 = 211 | **verified** |
| the line pointers in the audit brief | `sed -n` at lines 60, 84, 412, 756, 858 | 60 = B7 body (square-knot double root); 84 = B10 body ("the determinant alone does not identify a knot"); 412 = B51 body (reciprocal symmetry, u = t + 1/t); 756 = B94 REF ("ten two-bridge knots, n = 6 to 96"); 858 = B107's `SAY` line and 860 its body (T(3,4) and the five loadings) | **verified**: every pointer lands inside the card the brief means, and B210's arithmetic `625/16 = 39.0625 > 5009/200 = 25.045` holds |

## 4. Two claims settled by computation, not by a database (marked as such)

* **B11**, "the figure-eight sits over the Eisenstein field, the Whitehead link over the Gaussian one". SnapPy 3.3.2,
  `Manifold('4_1').tetrahedra_shapes('rect', bits_prec=200)[0] = 0.5 + 0.8660254037844386…i`, minimal polynomial
  **x² − x + 1** (Φ₆, so Q(√−3) = Eisenstein); `Manifold('L5a1')` (the Whitehead link) shape `1 + i`, minimal
  polynomial **x² − 2x + 2**, so Q(i) = Gaussian. **Both attributions hold.** This is a computation, not a database
  row; SnapPy is not one of the four assigned skills.
* **B77**, `sin²60° = ¾` in the `EQ` line: exact.

## 5. What I could not reach, and why

1. **Whether a cited source actually says what the card attributes to it.** zbMATH holds records but no reviews or
   summaries for any of the math items here (checked: all `work/zb/*.txt` say "No review or summary"), and the
   physics venues (PRL, RMP, ApJ) are not in zbMATH at all. Settling "the source's theorem is X" needs the full
   text, which this tree does not hold for the external papers. Only identity and pagination are database-settled.
2. **B89** (Mahaux–Weidenmüller 1969) — not found with two zbMATH queries; not a refutation.
3. **The unnamed sources** (B33, B52, B62, B77) — unidentifiable by construction; no database can be pointed at them.
4. **"Sofic trace" (B94, B96)** — no corpus document of that name; I did not try to guess which paper contains it.
5. **The three version mismatches** (Connection Energy v16, Black Hole v8.4, IQGT v7.3.1) — I can show the cited
   version is absent from the corpus; I cannot show whether the cited version would change any card's content,
   because the version is not in the tree.
6. **Math-databases' value lane** (C_5a, Erdős 30, OEIS A003022/A143824/A227590, LJCR difference sets) is held by
   d2 and was not re-run by me, except OEIS A001116/A257479 for the kissing-number card above.
