# The Drive folder and the Zenodo deposits: names, sizes, checksums

Checked 26 Nov 2026. The Drive folder `1gYJ6922nWVhSFpI9tzCL_9KigC3ZOg05` ("dicipler downloads") **reads
now** through `https://drive.google.com/embeddedfolderview?id=<id>#list` — the earlier attempt got the JS
shell and nothing else. It has six subfolders; the papers are in **"disciplers current papers"**
(`1eTsvaoD4fLfrZZdjoL7nRi4PWnizWccq`, 48 entries) and the recent ones in **"nov 26 updates"**
(`1H7Mkl9kr7VIXHmPm-XCXDs0sZdvc7ikZ`, 422 entries).

## Every deposited paper is byte-identical to its Drive copy

Each Zenodo PDF was matched to its Drive id by name, downloaded, and compared by md5 and size:

| Zenodo DOI | file | size | md5 (Drive = Zenodo) |
|---|---|---|---|
| 23043570 | `Light_Research_Edition_7_2_Full(2).pdf` | 1 348 518 | `57647fc0…` ✓ |
| 22959910 | `Gravity_Ledger_Full_Research_Edition_6_20260924.pdf` | 1 609 083 | `54d4a176…` ✓ |
| 22019893 | `matter_at_a_scale_v5.pdf` | 365 378 | `42a8f2b5…` ✓ |
| 23847114 | `Two_Trees_in_One_Ball_v4_20261030.pdf` | 1 923 917 | `fcef3841…` ✓ |
| 23969285 | `weight_between_exit_line_v4 (1).pdf` | 695 336 | `3bbcee56…` ✓ |
| 23340757 | `VOTKP_ELEMENTAL_PEELING_PAPER_v2_9_20261013.pdf` | 18 183 391 | `6ddfe492…` ✓ |
| 22555919 | `the_offset_belongs_to_the_boundary_v31.pdf` | 919 098 | `9c587dbf…` ✓ |

The exit-line record's other two files also match exactly — `…(1).html` `110 627` / `bf961371…` and
`…code_and_proofs (1).zip` `516 638` / `70cb5e69…` — and the Drive's **no-suffix** copies
(`weight_between_exit_line_v4.pdf/.html/…_code_and_proofs.zip`) are byte-identical to the `(1)` copies, so
nothing was lost or diverged between the two names. The workspace copies agree too:
`.scratch/fit/src/wb_exit_v4.pdf` is `3bbcee56…` and the offset PDF and its reproduction zip are
`9c587dbf…` / `cd268136…`, i.e. the same files the audit has been running against.

## Six things to fix at the deposit, all visible from the API

1. **The exit-line record's title is mangled.** Zenodo has *"Opened matter · the boundary census The Weight
   Between and the Exit Line"* — the page's eyebrow line has been concatenated onto the title. The paper's
   own title is *The Weight Between and the Exit Line*.
2. **Filenames carry browser-download suffixes on a permanent record**: `…Full(2).html`/`.pdf` (Light),
   `…20260924 (1).html`/`.zip` (Gravity Ledger), all three exit-line files `(1)`, and on the Matter record
   an accidental **`ChatGPT Image Aug 19, 2026, 07_57_13 PM.png`** (699 855 bytes) sitting beside the paper.
3. **No version strings on any of the seven** (`version: None`), although the filenames say v4, v31, v2.9,
   Edition 6. Zenodo's own version field is what a reader looks at.
4. **Every record has a concept DOI**, so a corrected deposit should be published as a *new version* of the
   same concept, keeping the DOI stable: 23043570 ← `22123115`; 22959910 ← `22023237`; 22019893 ←
   `22019892`; 23847114 ← `23847113`; 23969285 ← `23969284`; 23340757 ← `23011139`; 22555919 ← `22181748`.
5. **The deposited exit-line package contains the Lean tree but not the file the paper now cites.** The zip
   has `lean/formal_suite/{MatterGas,FalseControls}` and `lean/votkp/VOTKP/MatterDisk.lean`; it has **no**
   `Section2.lean` (grep count `0`). The Prop 2.1 sentence added today points at `formal/Section2.lean`, so
   either that file goes into the zip before the next deposit, or the sentence names the audit repository
   instead. This is exactly the badge standard the audit applied: a badge must be backed by what the
   deposit contains.
   **Status (after the final pass):** the file is now in the package tree, at
   `lean/formal_suite/Section2.lean` (md5 `873bf19c…`, identical to `results/formal/Section2.lean`, compiles
   against the prebuilt Mathlib), and the paper's sentence says "`Section2.lean` of the accompanying formal
   suite" with no repository path. So a *rebuilt zip* now backs the sentence; the deposited zip still does
   not, and the version under concept DOI `23969284` is unchanged.
6. **The deposit predates today's ten changes.** Deposited PDF `695 336` bytes (`3bbcee56…`); the rebuilt one
   with edits 07/10/11/12/13 and A11 was `783 271` bytes, and with the final pass (P1–P6 and `edits/04`) is
   `783 861` bytes (`.tex` md5 `cd444596…`). A re-deposit is a new version under the same concept DOI, with
   the filenames cleaned and the version field set.

## What is in the folder that is not on Zenodo

`disciplers current papers` holds 48 files, of which the seven above are deposited. The rest is a working
set: `foft_v2.pdf`, `ladder_v4.pdf`, `price_of_a_direction_v4.pdf`, `suns_v1_5.pdf`,
`three_body_operator_first_v3.pdf`, `paper_XI_v21_final.pdf`, `iqgt_grassmannian_v6/v7_2/v7_3_1`,
`nonnormality_is_connection_energy_v7.pdf`, `THE_OPERATOR_FIRST_ATLAS.pdf`, `what_russell_saw_v1.pdf`,
`Two Trees in One Ball v2/v3`, `VOTKP` v2.1 and v2.9 sets, and others — plus
`CURRENT_PAPERS_20261011.md` / `_20261013.md`, which are his own index files and are the natural place to
check titles against what was deposited.
