# Corpus map — fit check of the Light/Gravity corpus against Matter/Present

Project root = repo root. All paths below are relative to it.

## Primary documents (the "new" side)
| Path | What it is |
|---|---|
| `attachments/we-are-going-to-vt2t/operator_first_atlas_continuous_v4 (3).html` | *The Operator-First Atlas* v4 (continuous edition), 207 bridges B1–B207 across 8 strata L0–L7. Each card carries: route, grade (theorem/measured/derived/conjecture/reading), hero sentence, equation, "why it holds", the witness/computation, and a **Reference** row naming the source paper(s). |
| `attachments/we-are-going-to-vt2t/what_the_present_must_keep_v1_1 (1).pdf` | *What the Present Must Keep* v1.1 (2 Nov 2026), 15 pp. Memory, weight between, gap ladder, offset speed limit, two readers of a constant, sign wall, neutrinos. |
| `attachments/we-are-going-to-vt2t/matter_then_on_down_v1.pdf` | *Matter, Then On Down* v1 draft (3 Nov 2026), 21 pp. Zero/span, Γ=(z−1)/(z+1), offset, warm census, gas, peel ladder, atom, nucleus, opened matter, exit law. |
| `attachments/we-are-going-to-vt2t/Matter_Source_Reading_and_Zero_Span_Checks.html` | Independent source audit (3 Nov 2026) of seven papers, Zero/Span corrections, nine protocol checks. |

## Derived copies (cheap to read; produced from the above)
| Path | What it is |
|---|---|
| `atlas_bridges.json` / `atlas_bridges.md` | All 207 bridges parsed: id, route, grade, hero, equation, say, closed, why, witness, REF, link chips. |
| `txt/what_the_present_must_keep_v1_1 (1).txt` | pdftotext -layout of WPMK. |
| `txt/matter_then_on_down_v1.txt` | pdftotext -layout of MTOD. |
| `txt/matter_source_reading.txt` | text of the audit HTML. |

## Code and proofs shipped with the new side
| Path | What it is |
|---|---|
| `corpus/What_the_Present_Must_Keep_v1_1_code_and_proofs/` | WPMK v1.1 package: `paper_source/…tex`, `lean/` (Neutrinos.Memory), `neutrinos/ledger_test/` (burst/ledger/predict scripts + JSON logs), `checks/`, `figures/`. |
| `corpus/Matter_Gases_VOTKP_Formal_Reproduction_20261103/` | Formal reproduction package: `lean/MatterGas/` (+ `theorem_manifest.json`, `verify_formal.py`), `gas/` (Saha peel scripts, formal_gas_response.md), `manuscript/`, `review/` (adversarial + exit-filter protocols), `incoming_disk/` (source texts of the 3 Nov work), `SHA256SUMS.txt`. |

## The "old" side, already in this repository (Light Keeps the Ledger)
The repository root *is* `light-ledger-lean`: Light 7.2 formalized.
| Path | What it is |
|---|---|
| `README.md`, `PAPER_SCOPE.md`, `LIMITATIONS.md`, `PROVENANCE.md` | Scope map: 122 named theorems, 6 false controls, what is *not* proved. |
| `LightBridges/*.lean` (Algebra, Gram, Census, Coherence, Boundary, Ledger, ScalarOptics, Examples) | 62 bridge theorems. |
| `OpticalMetric.lean` (16), `Rigidity.lean` (8), `LightCompletion.lean` (9), `LightSpectral.lean` (27) | Optical response as weighted metric; regularized rigidity; completion steps; Edition 7.2 bounds and the confined oscillator. |
| `FalseControls/*.lean` | Six statements that must fail to compile. |
