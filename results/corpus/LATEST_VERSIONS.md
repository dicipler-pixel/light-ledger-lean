# What "the latest versions" turned out to be (checked 30 Nov)

The owner pointed at `drive.google.com/drive/folders/1gYJ6922nWVhSFpI9tzCL_9KigC3ZOg05` ("dicipler
downloads"). Its subfolders are the version history. **The paginated folder listing caps at 51 entries per
folder** (`_DRIVE_ivd` gives one page), so the flat view is needed to see everything:
`drive.google.com/embeddedfolderview?id=<FOLDER_ID>#list` returns all names plus
`/file/d/<ID>` links. "nov 26 updates" holds **422 entries, 174 of them documents** — that is where the
current work lives, and the older "disciplers current papers" folder I fetched first is a **July–September**
snapshot.

## The one that matters: Connection Energy is 94 pages, not one

| | |
|---|---|
| current paper | `nonnormality_is_connection_energy_v15.pdf`, **94 pp**, Zenodo **23787997**, DOI `10.5281/zenodo.23787997`, 30 Oct 2026, SHA-256 `ef551a91…dd32436`, subtitle *"…and its opposite"* |
| the volume | `nonnormality_connection_energy_complete_v1.pdf`, **223 pp**, built 30 Oct 2026: paper + claim→Lean map + headline theorems + full Lean source + independent verification record + scripts + Mathlib-fit and AI-use notes |
| the formalisation | `github.com/dicipler-pixel/nonnormality-connection-energy-lean`, commit `a98c881`, Lean 4.34.1, Mathlib `d13f23b` |

The file I read first (`…_v7.pdf`, one page) is an **older preprint** from the J–S snapshot. So my statement
that "Connection Energy is one page and one identity" described the wrong document, and the record is
corrected.

**What this does not change:** a grep of the entire 223-page volume for `Sidon`, `2√2/3`, `0.9428`, `8/9`,
`N^{1/4}`, `Akwei`, `Erdős` returns **zero hits**. The floor claim's provenance is untouched by the newer
version.

## Other current editions now identified (not all fetched)

`Atlas_II_Past_the_Wall_ed1_2026-11-03`, `Matter_All_We_Have_ed1_2026-11-03`,
`Matter_Gases_VOTKP_Formal_Edition_20261103`, `bh_paper_v10`, `Two_Trees_in_One_Ball_v4_20261030`,
`What_the_Neutrino_State_Must_Keep_v6_2026-11-11`, `neutrinos_leave_v5_1`,
`weight_between_exit_line_v4`, `The_Weight_Between_v1_1_2026-10-26`,
`The_Offset_Speed_Limit_v1_1_2026-10-26`, `Colour_Selects_the_Leader_v1_2`,
`SCREEN-PROG-05_complete`, `matter_then_on_down_v4`, `The_Standard_Model_in_the_Ball`,
`SM369_straw_man_v2`, `one_tree_one_ball_Seiberg_Witten`, `Knot_Atlas_3D_Commutator_Eye_v3_20261030`,
and the `OPEN_QUESTIONS_TESTS_VOTKP_20261110_*` series. **`Light` and `Gravity Ledger` have no newer
edition in that folder** — 7.2 and 6 remain current, so the two books I read are the current ones.

## Practical note

The listing method matters and cost me a wrong claim once already: `_DRIVE_ivd` is paginated, the flat
`embeddedfolderview` is not. Use the flat view to enumerate, `_DRIVE_ivd` (or a name→ID join) to fetch.
