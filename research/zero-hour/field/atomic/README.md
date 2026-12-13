# A1 · Does the optical record keep probe orientation?

[Gannan et al., methods and Fig. 3](https://arxiv.org/pdf/2501.18083) excited Li⁺ 1s electrons in a 20 nm LiF film and changed the infrared probe waveplate from 0° to 45° at each delay, giving parallel and perpendicular polarizations. They report peak absorption at time zero of 51 ± 5 and 4 ± 1 mOD. This fresh analysis uses finite windows, so target the direction and specificity rather than exact published peaks. The polarization run lacked active delay stabilization.

A1a. See plan.md. Each setting has ten camera repetitions at 100 delays. Compute on minus off per pixel per exposure, then subtract a reference at 20–30 fs. Absorption is negative on this scale. Separately take 1000 log10(sum off / sum on) within each gate, then subtract the reference. Stronger absorption is positive in these milli-optical density units. Compare parallel minus crossed within each scan.

| Gate | Parallel median mOD | Crossed median mOD | Median paired gap mOD | Positive |
|---|---:|---:|---:|---:|
| 62.5 eV, overlap | 46.31 | 5.98 | 41.56 | 9/9 |
| 62.5 eV, late control | 5.98 | −0.07 | 5.29 | 9/9 |
| 60 eV, overlap | 0.53 | 2.40 | −1.97 | 2/9 |
| 65 eV, overlap | −0.55 | −0.69 | 0.38 | 5/9 |

Overlap is |delay| ≤ 1.5 fs, frames 79–83. Late control is 40–50 fs, frames 6–20. Reference frames 36–50. Half-width 0.15 eV selects pixels 1091–1097 at 62.5 eV. All indices zero-based. Raw paired gap −659.57 detector units per pixel per exposure. Setting medians −764.54 and −104.09. All nine gaps remain negative at half-widths 0.08 and 0.30 eV. Per-file background adjustment gives a median paired gap of 42.46 mOD. No simulations or filters. Camera intensities are not direct photon counts.

A1b. Exploratory follow-up. Changing reference to 40–50 fs still gives nine negative gaps at overlap, median −569.87. Predict each waveplate setting by nearest training median of its raw change excluding both settings from that scan. At 62.5 eV the score is 18/18 near overlap, **17/18 for the late control**, and 10/18 for the off-only overlap test. Label prediction alone cannot localize the effect in time. All scans share a run. A persistent response, drift and detector effects remain unresolved. The result supports orientation-sensitive core excitation. It does not measure a trapped photon.

## Replay

[Kylie Gannan and colleagues, Zenodo 14783448](https://doi.org/10.5281/zenodo.14783448), CC BY 4.0. The author list is at the deposit. record.json contains selected filenames and checksums. selected.npz contains a lossless subset of 39 original pixels, all delays, repetitions, waveplates, beam states and matching background. Axes in obs are scan, on/off, delay, waveplate, repetition, selected pixel. After fetching from the study root, run RAW=raw python lif.py then python check.py in this folder. The HDF5 MD5 digests were matched to the deposit. Python 3.12.16, NumPy 2.3.5, h5py 3.16.0. The deposited script supplies axis definitions only. check.py verifies 54 raw-scale differences by rational arithmetic to 1e−9. Sliding gates overlap the reference in places, descriptive only.

## Related experiments

- [Krypton, 16 November 2026](https://journals.aps.org/prresearch/pdf/10.1103/9533-wm2s). SOLEIL and BESSY II. Up to four electrons and one UV photon recorded in coincidence. Early Auger channels largely carried over to clusters. Later decay involved neighbors, sometimes beyond the first coordination shell. Data by request.
- [SF₆, 30 June 2026](https://doi.org/10.1038/s41567-026-03363-8). Hard X-rays track changing radial pair density during core decay.
- [He and Ne streaking](https://doi.org/10.1038/s41566-026-02020-z). Both [Han image ZIPs](https://doi.org/10.5281/zenodo.22098834) matched their checksums. Each contains 121 RGBA plots at 800 × 800. Rendered plots excluded from count-level replay.
