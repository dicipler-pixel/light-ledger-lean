# The paper corpus, fetched from the owner's Drive

**This directory lifts the standing blocker that "17 of the owner's papers are named by the Atlas but absent
from the workspace".** They were not absent — they are in a public Drive folder, and the folder is readable
without a browser.

Source: `drive.google.com/drive/folders/1eTsvaoD4fLfrZZdjoL7nRi4PWnizWccq` ("disciplers current papers"),
reached from `1gYJ6922nWVhSFpI9tzCL_9KigC3ZOg05` ("dicipler downloads"). Fetched 30 Nov 2026. `MANIFEST_drive.json`
records, per file, the Drive file id, byte count and SHA-256 of the downloaded PDF, and the path of the
extracted text here — so every text file is re-fetchable and checkable.

## How the folder is read (recorded because it was thought impossible)

* List: fetch `https://drive.google.com/drive/folders/<FOLDER_ID>`; the page embeds the full listing as
  `window['_DRIVE_ivd'] = '<escaped JSON>'`. Decode with `json.loads(lit.encode().decode('unicode_escape'))`
  and walk for tuples `[file_id, [parent_id], name, mime, …]`.
* Fetch: `https://drive.google.com/uc?export=download&id=<file_id>`.
* PDFs stay in `.scratch/drive/papers/` (gitignored, re-fetchable); only the **text** is committed here,
  so the corpus is greppable and durable without bloating the repository.

## What is here

The 28 concept records of `CURRENT_PAPERS_20261013.md`, which also maps each paper to its Zenodo record and
DOI. The three the owner named on 30 Nov:

| work | file | record |
|---|---|---|
| *Light Keeps the Ledger: Matter, Direction, and the Wall Between Them*, research edition 7.2, 24 Sep 2026, 82 pp | `Light_Research_Edition_7_2_Full.txt` | Zenodo 23043570 |
| *The Ledger Outlives the Metric*, full research edition 6, 24 Sep 2026, 30 pp | `Gravity_Ledger_Full_Research_Edition_6_20260924.txt` | Zenodo 22959910 |
| *Non-Normality Is Connection Energy*, 17 Sep 2026, **1 p** | `connection_energy_v7.txt` | Zenodo 22804072 |

plus the Atlas, `What Transport Keeps`, `Matter at a Scale`, `VOTKP` (v2.1 and v2.9), `IQGT` v7.2, `UPG`,
`The Price of a Direction`, the three-body, ladder, black-hole, FOFT, Suns, Russell, screening, projector
calibration, `obs`, `4_Body_Prob`, `Directional Transport Geometry`, `Filament Operator`, the two
`Two Trees in One Ball` files, and the Dirac-time long form. Zip code packages were **not** fetched; their
ids are in the manifest.

## Three things established by reading them, which the record had been guessing at

0. **CORRECTION (30 Nov, after the owner pointed at the newer folder).** The file I read first,
   `nonnormality_is_connection_energy_v7.pdf`, is a **one-page** note — but it is *not* the current
   version. The current one is **`nonnormality_is_connection_energy_v15.pdf`, 94 pages**, Zenodo record
   **23787997**, DOI `10.5281/zenodo.23787997`, published 30 October 2026, SHA-256
   `ef551a910ec431359f918cd5f8c6ad3c0252694e482294a34606e442add32436`, subtitle *"...and its opposite"*.
   It is embedded, byte-identical, in a **223-page volume**
   `nonnormality_connection_energy_complete_v1.pdf` (built 30 Oct 2026) that also carries the claim→Lean
   theorem map, headline theorems, the full Lean source, an independent verification record and the
   numerical scripts — repository `github.com/dicipler-pixel/nonnormality-connection-energy-lean`, commit
   `a98c881`, Lean 4.34.1, Mathlib `d13f23b`. My "one page" description was of the older preprint and was
   wrong about the current work. What survives: a grep of the **whole 223-page volume** for `Sidon`,
   `2√2/3`, `0.9428`, `8/9`, `N^{1/4}`, `Akwei`, `Erdős` returns **0 hits**, so the provenance conclusion
   below is unchanged.

1. **The one-page `v7` preprint is a single identity**, not a framework:
   `(1/8)‖[H,H*]‖_F² = Σ_{edges} ‖D_i − A_ij D_j A_ij*‖_F²` for `H = D + A` with block-diagonal Hermitian `D`
   and skew block-unitary `A` on the edges; `H` is normal **iff** `D` is parallel for the induced connection,
   and `ker E_A ≅ Fix_Herm Hol_Ad(i₀)`. The paper says itself that the identity and the graph-connection
   framework are classical and the observation is the exact identification. **It contains nothing about
   Sidon sets, marks, four-mark locality, or `2√2/3`.**
2. **Neither book mentions the Sidon problem, `2√2/3`, `8/9`, `N^{1/4}`, Erdős, or Akwei.** A grep for all of
   these across both texts returns nothing. So the floor claim's provenance is unchanged: a second-hand
   attribution, recorded as unrefereed.
3. **The arity-4 bound and the adaptive face menu are not in any of the three.** They live in the three Drive
   files now copied to `results/erdos30/lead_drive/`, which are the owner's instrument reconstructed by "Dot".
   So the earlier speculation that this material might be *Connection Energy* was wrong, and the record now
   says so.

## The one structural analogy worth keeping

*Gravity Ledger* §4 is titled **"A negative direction forces local overlap above the cap"** — a lemma of the
form "if the configuration is not optimal, a descent direction exists; conversely a negative direction
forces a local violation". That is exactly the lemma type the floor's variational lane needs (is `8/9` a
local minimum of `ab`, or is there a descent direction?), and it is the owner's own pattern. Attributed here
rather than re-derived.
