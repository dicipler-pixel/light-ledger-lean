# Provenance

The inherited Lean modules were copied from verified sources in the private
`operator-first` repository. `LightSpectral.lean` and its two additional false
controls were written for this public repository, as distinguished below.

| Files | Source | Verified at |
| :--- | :--- | :--- |
| `LightBridges.lean`, `LightBridges/*.lean`, `Rigidity.lean`, `LightCompletion.lean` | PR #7, "Light ledger: verify 82 supplement theorems and add 9 finite completion steps" | commit `41d9523a53ad`, Actions run 34015381110 |
| `OpticalMetric.lean` | PR #11, `proofs/peel_constitutive/OpticalMetric.lean`: the original 12 declarations plus 4 peel results | commit `4675da5baf7c` |
| The four original `FalseControls/` files (oblique trace, zero regulator, sheet absorption, tune-out metric) | PR #7, `verification/light/false_*.lean` | commit `41d9523a53ad` |
| `LightSpectral.lean`, `FalseControls/false_static_bound_reversed.lean`, `FalseControls/false_target_without_regulator.lean` | Written for this repository from Edition 7.2 (Sections 4.9e, 4.10a and 5.2, package `Light_Research_Edition_7_2_Proofs_and_Code`) | checked on every push |

The same PR #7 sources are archived, with matching hashes, in the Edition 7.2 package
`Light_Research_Edition_7_2_Proofs_and_Code` (`archive/original_supplement/`), and the PR #11
file in its `archive/peel_archived/`. The SHA-256 of every checked file is written to
`verification/report.json` on each run.

## Zero Hour

[FourDoors](LightBridges/FourDoors.lean) and its [negative control](FalseControls/false_four_doors_unique.lean) were written for this public repository as an extension. The module is imported by the root and added to the kernel and axiom inventory. Its five statements are independent of the earlier paper counts.
