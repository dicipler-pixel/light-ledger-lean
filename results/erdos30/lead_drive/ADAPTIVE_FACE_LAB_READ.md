# Face Lab: six marks and the exact ball that adapts to each ruler
29 Nov 2026 UTC · Geometry and tree-arm comparison supplied by Jeromie; independent reconstruction and adaptive reading by Dot. Scope: ordinary interval, fixed total length, Euclidean gap metric, antipodal probes. No original HTML edited.

[Original Face Lab](https://chatgpt.com/library?file_id=libfile_fde3_f-164e8facf06c819193d254400f123045_ea4e520c657081918696167b9513e64f&account_id=personal) · [Replay source](https://drive.google.com/file/d/1U4SWLYCWFD2-b1Tud55CjQuJbdBaQnP6/view?usp=drivesdk) · [Output](https://drive.google.com/file/d/1z90tb72YAd0-FY4NQwlbg9YdP5ThEx2g/view?usp=drivesdk)

## Five-mark audit
Reading the original aligned mesh and, independently, intersecting the reconstructed oriented normal half-spaces at support 1 both yield 58 vertices, 90 edges, 34 faces. The independent scoring reproduced the four supplied numerical rows over 12,178 oriented rulers: icosahedron 2,630 exact and 9.54% worst; p=7+11 7,658 exact and 41.42% worst; p=5+7+11 8,400 exact and 10.55% worst; adding the full (3,1,1) orbit 12,178 exact, as for the aligned mesh. The 17 underlying axes split 6 face diagonals, 4 body diagonals, 1 coordinate axis and 6 (3,1,1)-type. The 50-probe shell includes other axes not required by the universal wall set. Zero error means all considered nearest boundary distances are measured exactly, not that every probe hits every wall head-on.

For k≥5, there are k−1 gap collapses, C(k,3) AP walls and C(k,4) four-mark walls. For a<b<c<d, the only nontrivial collision equation on all four marks is b−a=d−c, equivalently c−a=d−b. Nested strict intervals cannot have equal lengths in the positive chamber. Project each row w to w−mean(w)1. A three-level {-1,0,1} row is parallel to another three-level row only if they agree up to sign; a two-level collision row is an AP whose intervals fill the whole ruler with a single split. The two extreme splits are parallel to endpoint-gap collapses. Thus the fixed aligned face count is 2[C(k,3)+C(k,4)+k−3]: 34, 76, 2,022 and 2,752 at k=5,6,13,14.

## Six marks: fixed 4D probe libraries
Panel: all 60,010 normalized six-mark rulers of diameter 17 through 36, with both reflection orientations (when distinct). Squared shell length is measured in centered, primitive integer five-gap normals. These are the four-dimensional wall shells, not the literal 3D p=5,7,11 probes. The regular libraries use one stated Helmert orientation; no optimization over rotations is claimed.

Faces | Source | Median excess | Worst excess | Exact on
8 | axial normals (tesseract facets) | 24.72% | 46.06% | 3,055
16 | sign-pattern normals (16-cell facets) | 19.00% | 100% | 0
24 | 24-cell | 10.04% | 41.42% | 0
20 | centered primitive norm²≤2 | 18.32% | 54.92% | 15,112
26 | norm²≤4 | 11.55% | 26.49% | 23,178
36 | norm²≤20 | 9.54% | 18.32% | 25,414
40 | norm²≤30 | 0% | 18.32% | 30,332
64 | norm²≤70 | 0% | 14.29% | 50,826
76 | all aligned, norm²≤80 | 0% | 0% | 60,010

The norm² shell sizes in unoriented axes are 10, 3, 5, 2, 12 and 6. “Exact on” in the fixed menu uses numerical tolerance; the adaptive check below uses integer cross products.

## Exact adaptive sub-menu at every order
Sort the positive span lengths at the actual ruler: d₁<⋯<d_M with M=C(k,2). Keep the two marks behind each span. Instead of forming the wall for every span pair, keep only the walls d_{i+1}=d_i, plus all k−1 gap collapses. Each order chamber is bounded by these consecutive comparisons. For a direct distance proof, let v_i be the projected normal of the ith comparison and g_i=d_{i+1}−d_i. If r=min_i g_i/‖v_i‖, then Σg_i ≥ r Σ‖v_i‖ ≥ r‖Σv_i‖. So a nonconsecutive pair, whose slack and normal telescope, cannot have smaller distance. Add the gap-collapse minimum. This is a pointwise exact theorem, not a fitted shell or an FFT approximation.

Result: at most 2(M+k−2) antipodal directions, before deduplication. With six marks the bound is 38; the observed maximum is 34 and median 22. At 13 marks the bound is 178, against 2,022 fixed faces; the checked optimal ruler at D=106 actually uses 98 directions. At 14 marks the bound is 206, against 2,752; the checked optimal ruler at D=127 uses 116. Exact comparison of squared distances passed all 72,188 enumerated five- and six-mark rulers and the two reported optimum examples. The script also checks a 13-mark Bose cut. The norm computation can use interval lengths and overlaps: ‖P(1_I−1_J)‖²=|I|+|J|−2|I∩J|−(|I|−|J|)²/(k−1).

**Next use:** construct the next ball's face directions from the sorted, labelled distances of the input, not from a fixed set of shells. In four or more gap dimensions, a 3D preview cannot contain the entire exact space; keep the exact reading in gap space and show a labelled slice. This reads a given ruler and its local stability. It does not prune unknown placements in the capacity archive or furnish a new bound for Erdős 30.

