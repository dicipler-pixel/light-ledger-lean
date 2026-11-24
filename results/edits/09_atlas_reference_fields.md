# Edit 9 — five Atlas reference fields the provenance pass identified

**Where:** `results/atlas/prov_fields.json`, five entries. **Not applied.** Applying changes the Atlas HTML,
which is the author's document, so it waits for his word.

The Atlas's own "What is still open" list says five cards name a source and do not identify it. **Four of the
five are now identified**, from the card's own quoted numbers, and a fifth reference field has a wrong locator.
The strings below are in the field format the generator expects (`prov_fields.json` uses HTML entities and
`<i>`/`<b>` because it is inserted into the HTML).

## B62 — "an unnamed galaxy scaling study"

**Current:** `an unnamed galaxy scaling study`

**Replace with:**

```
M. Sosna, arXiv:2608.08945 (2026) &mdash; its own partial correlation after mass control is r = 0.301; the card&rsquo;s &asymp;1 is the exact-degeneracy idealisation, not that number
```

**Why.** arXiv:2608.08945 is *An Identifiability Audit of One-Parameter Structural Corrections to the Radial
Acceleration Relation in SPARC*. Its numbers are the card's (the per-galaxy nuisance floor, the compactness
partial correlation); the card's `≈ 1` is **not** its `r = 0.301` — it is his exact identity
(`C = M/R`, `Σ = M/πR²` ⇒ partial correlation 1 exactly, checked). Keeping that distinction inside the field is
the point of the replacement. Status stays **F**.


## B33 — "an unnamed tomography paper"

**Current:** `an unnamed tomography paper` · status **F**

**Replace with:**

```
C.-R. Yi, J. Yu, H. Yuan, R.-H. Jiao, Y.-M. Yang, X. Jiang, J.-Y. Zhang, S. Chen, J.-W. Pan, arXiv:2301.06090 (2023) &mdash; its value is C = &minus;1.00 &plusmn; 0.02; the card&rsquo;s &minus;0.99931 is a recomputation on its parameters, not its printed number
```

**Why.** arXiv:2301.06090 is *Extracting the Quantum Geometric Tensor of an Optical Raman Lattice by Bloch State
Tomography*; it matches every discriminating feature the card states at once (Raman lattice, tomography,
`⟨σ(q)⟩` skyrmion textures, `(V₀,Ω₀,δ) = (4.0,1.0,−0.2)E_r`, `C = −1`). But **`−0.99931` does not appear in
that paper**, which prints `−1.00 ± 0.02`: the card's number is his own recomputation, and its `closed` sentence
says the opposite. The field records both facts because the distinction is the audit's finding.

## B76 — "a 2026 counterexample to the Maxwell bound"

**Current:** `a 2026 counterexample to the Maxwell bound` · status **E**

**Replace with:**

```
Arathoon&ndash;Ball&ndash;Kvalheim, arXiv:2607.27197 (2026): five point charges with at least 24 non-degenerate critical points; Maxwell&rsquo;s (n&minus;1)&sup2; bound quoted in Edelsbrunner&ndash;Fillmore&ndash;Oliveira, arXiv:2501.05315
```

**Status E → F.** The card's content is the source's count (24 = 3 + 21); the card itself names the count as
the source's. E ("named but not identified") no longer applies.

## B77 — "kissing records" (unnamed table)

**Current:** `"kissing records" (unnamed table)` · status **E**

**Replace with:**

```
Bianchi&ndash;Kwon&ndash;Pappu&ndash;Zou, arXiv:2606.10402 (2026): the best known dimension-11 kissing lower bound improved from 593 to 604
```

**Status E → F.** Same reason. The card's `604` is a lower-bound record and the exact 11-dimensional kissing
number is open — which the card says, and which the field now does not obscure.

## B53 — the reference names the wrong paper for the claim

**Current:** `S. Garoufalidis, T. T. Q. Le, Geom. Topol. 9 (2005) 1253–1295, doi:10.2140/gt.2005.9.1253`

**Replace with:**

```
S. Garoufalidis, T. T. Q. Le, <i>Geom. Topol.</i> <b>9</b> (2005) 1253&ndash;1295, doi:10.2140/gt.2005.9.1253 &middot; the two-bridge case itself: T. T. Q. L&ecirc;, arXiv:math/0407521 (2004)
```

**Why.** Garoufalidis–Lê 2005 proves q-holonomicity of the coloured Jones function; the card's sentence
"proved for many two-bridge knots" is the AJ case, which Lê 2004 proves (wider class Lê–Tran
arXiv:1111.5258). The card's claim is right; the locator is the thing that needs the second paper.

## What applying it does — measured, not predicted

I tested the five strings by running the generator on a patched copy and then restoring the tree:

* `make_atlas_v5.py` changes **exactly five lines** of the HTML — the five cards' reference rows. The graph
  block is untouched (211 bridges, 638 links, 174 crossing, 37 internal, 53 joins, grades T153 V34 D6 C10 H8).
* `prov_doc.py` then prints **E 0 cards, F 12 cards** (was E 2, F 10); A17 B10 C2 D7 are unchanged.
* The restored tree reproduces the committed HTML **byte for byte** (sha256 `5e2640507df7e5d7…`), so nothing
  else drifts.

Applying it is: edit `prov_fields.json`, `python3 results/atlas/make_atlas_v5.py`,
`python3 results/atlas/prov_doc.py`, commit the three files.

## Not in this edit: the card-text defects

Ten card *texts* also carry defects or precision problems found while matching them to sources. They are
recorded with their witnesses in [`../prior_sources.md`](../prior_sources.md) §"Defects in the cards found by
this pass"; none is drafted as an edit here because each needs its exact HTML sentence lifted before a patch can
be written:

* **equation-level, and the card is wrong as printed:** B28's decomposition is missing an `i`
  (`¼F_ij + (1/8)Tr(ρ[L_i,L_j])` is the identity; verified numerically); B33's `closed` calls `−0.99931` the
  source's when it is his recomputation; B29's heat-kernel index is off by one (a convention clash, the series
  is right).
* **over-strong wording:** B9's integer wind (it is `π mod 2π` in the natural normalisation) and its "codimension
  two" (generic Hermitian is three); B23's "at any non-Hermiticity" (it needs non-normality); B65's "neither
  bounds" (it should be "neither determines"); B155's Gram read as the shape-space metric.
* **a stale value and an unattributed number:** B61 quotes CODATA-2018; B45's `−5√2/16` is called "the
  source's" with no source named, and no source was found.
