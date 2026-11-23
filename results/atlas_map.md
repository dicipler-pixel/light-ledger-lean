# The Atlas read as a map

`operator_first_atlas_continuous_v4 (3).html` — 207 cards, every one parsed (`atlas_bridges.json`
holds them all; 207 article elements, 207 ids, no card missed). This note reads the structure the
parse threw away, and corrects one sentence this audit had got wrong about the Atlas.

## The eight strata

| | L0 | L1 | L2 | L3 | L4 | L5 | L6 | L7 |
|---|---|---|---|---|---|---|---|---|
| | Calibration | Subspace | Spectrum | **Wall** | Census | Memory | Volume | Realizations |

Grades: **149 theorem**, 34 measured, 6 derived, 10 conjecture, 8 reading.

## The map is dense and connected

Every card carries a route `Lᵢ → Lⱼ`. Of the **28** unordered stratum pairs, **26 are bridged**; the
only two with no direct bridge are `L0–L3` (Calibration–Wall) and `L0–L4` (Calibration–Census), and
both are two hops apart (L0–L1–L3, L0–L1–L4). **Every stratum is reachable from L0.**

The busiest nodes by route:

| pair | n | pair | n |
|---|---:|---|---:|
| Wall → Realizations (L3→L7) | 13 | Memory → Realizations (L5→L7) | 12 |
| Subspace → Spectrum (L1→L2) | 10 | Subspace → Realizations (L1→L7) | 10 |
| Census → Memory (L4→L5) | 9 | Spectrum → Memory (L2→L5) | 9 |

**54 of the 207 bridges touch the Wall stratum** — more than any other. The non-normal material is
not a corner of this map; it is its largest district.

The `closed` fields carry a second, directed graph: **30 cross-references** between cards, naming the
conditions under which a bridge dies. The most cited are **B179** (3), then B23, B60, B91, B70, B90
(2 each). That graph is the honest one for "where the map is weak", and it is what a reader should
follow rather than the citation counts.

## The correction

This audit's fit report says the Atlas "keeps the light lane and the gravity lane apart". That was
measured from the *reference* fields — which papers each bridge cites — and it is a statement about
**provenance**, not about the map. As a map of the ideas the Atlas is dense and connected: 26 of 28
stratum pairs, no island, and the Wall stratum as the hub. The report's sentence is now qualified.

## The hole

Searching all 207 cards for the offset and the speed limit returns no card for it: the closest are
B109 (the moving subspace has a Fisher speed), B27 (turning costs) and B30 (refraction is
kinematics). So the Atlas has the **sibling** bound of the offset speed limit — B1/B23/B54/B60/B91,
the quantum-geometric-tensor bound `4 det g ≥ |Ω|²` — with its non-normal analysis complete, and it
does **not** have the offset speed limit itself, although that is a headline result of WPMK.

That is a hole in the map exactly where the papers are strongest, and it is the one thing worth
adding rather than auditing. Three draft cards are in [`atlas_cards/`](atlas_cards/), in the Atlas's
own field structure, ready to transcribe:

* [`offset_speed_limit.md`](atlas_cards/offset_speed_limit.md) — the bound itself, L4 → L5;
* [`saturation_is_alignment.md`](atlas_cards/saturation_is_alignment.md) — B60's sibling for the
  offset, and why the two-level case is automatic;
* [`nonnormal_breaks_it.md`](atlas_cards/nonnormal_breaks_it.md) — B23's sibling: the bound dies off
  the orthogonal locus, exactly, and what survives there.

Each carries the `why`, a `witness` with numbers from this repository's scripts, and a `closed`
naming the condition under which it dies — which is the Atlas's own grammar.
