# What travels together? · 13 December 2026

Two independent recalculations for the Zero Hour audit. These data measure different systems. The only common starting point is the question of what one reading discards.

## Q1 · Electron–photon coincidences, 9 December 2026

[Preimesberger et al., Nature Physics](https://doi.org/10.1038/s41567-026-03506-x) used a transmission electron microscope and photon masks. They collected electron positions or transverse momenta together with photons. Their fitted position–momentum uncertainty witness is 0.321 ± 0.027 against a separable bound of one. This audit does **not** reproduce that witness. It tests whether a visible pattern depends on pairing the right observables.

Use the original site’s [Fig. 4 workbook](https://static-content.springer.com/esm/art%3A10.1038%2Fs41567-026-03506-x/MediaObjects/41567_2026_3506_MOESM2_ESM.xlsx) and [Extended Data Fig. 2 workbook](https://static-content.springer.com/esm/art%3A10.1038%2Fs41567-026-03506-x/MediaObjects/41567_2026_3506_MOESM4_ESM.xlsx). Keep every pixel. The matched images in Fig. 4b are already background subtracted. Their signed totals are 104,625 and 104,439. They include 3,232 and 5,145 negative cells respectively. For each Extended Data image subtract its supplied false-coincidence image. No smoothing, clipping, fitted image or fitted calibration parameters enter this test. The article makes the underlying unprocessed stream available by request. This is a secondary test on published images.

Divide each image by its signed total. Compute the magnitude of the 2D Fourier coefficient of the difference from the no-mask control at each spatial frequency. Find the strongest mode of the matched image with radial frequency in [1,128) cycles per image. Compare the mixed-basis control at that same frequency. Use position versus position and momentum versus momentum for the matched setting. In the control, switch the photon's basis only.

| Electron setting | Peak row, column frequency | Matched | Mixed, same mode | Strongest mixed, any tested mode |
|---|---|---:|---:|---:|
| Position | 1, 6 | 0.0702 | 0.0059 | 0.0270 |
| Momentum | 7, −7 | 0.1410 | 0.0214 | 0.0419 |

The selected pattern weakens sharply when the photon basis changes. In an exploratory sensitivity test, choose the peak on alternate rows, columns or checkerboard pixels, evaluate on the complementary pixels and swap roles. Repeat for four frequency ranges. The matched contrast is larger in 19 of 24 position checks and all 24 momentum checks. All five position misses occur when excluding frequencies below 10, which removes the principal position mode. Pixel subsets share the same instrument and exposures. These are dependent diagnostics. Exposure lengths, false coincidences, alignment and distinct images limit inference. The pattern is consistent with how strongly the chosen measurements correlate. A classical model can also produce correlations. Neither this contrast nor the paper’s entanglement result locates a photon inside a shell.

A second independent paper on the same publication date, [Henke et al.](https://doi.org/10.1038/s41567-026-03508-9), used electron path and photon polarization tomography at Göttingen. [Dataset](https://doi.org/10.5281/zenodo.22145272), 368 MB. Its metadata were located. Its tomography was not replayed.

## Q2 · Squeezing as a testable term

[Tohermes et al., New Journal of Physics, Figs. 3–5](https://doi.org/10.1088/1367-2630/ae0512). [Hamburg measurements by Benedict Tohermes and Sophie Verclas, Zenodo v1.0](https://doi.org/10.5281/zenodo.15040029). Two pumped nonlinear crystal resonators, two homodyne detectors, 14 spectrum analyzer exports of 32,000 samples each, all four archive hashes verified. These are instrument spectra with 300 kHz resolution bandwidth. Adjacent frequencies are correlated. No independent-photon assumption.

Use physical windows on native frequency axes since some axes start at 1 MHz and others at zero. Convert dBm to mW and compute 10 log10 of the ratio of window means to vacuum. No dark subtraction in the main result. An independent detector control uses three local oscillator powers P, 2P and 4P with blocked signal. For a linear power response plus a constant dark contribution, the ratio of successive power differences equals 2 or 3.010 dB. Pure quadratic scaling would give 4 or 6.021 dB.

| System and sideband window | Squeezed vs vacuum | Orthogonal vs vacuum | Power difference ratio in dB |
|---|---:|---:|---:|
| 1, 20–40 MHz | −4.294 | +6.710 | 3.340 |
| 2, 20–40 MHz | −5.997 | +18.929 | 3.002 |
| 2, 1090–1110 MHz | −0.220 | +3.010 | −0.099 |

In the second system, all 320 points at 20–40 MHz fall below vacuum. Their median pointwise difference is −6.588 dB, close to the paper’s approximately 6.5 dB suppression at 30 MHz. Dark-corrected window means give −8.409 dB. This is an engineered quadrature effect. Narrowing of emission lines or arrival-time distributions alone cannot establish it.

**Miss worth keeping.** At 1095–1105 MHz the linear-power result is −3.465 dB, close to the reported 3.5 dB at 1.1 GHz. Widening by just 5 MHz on each side gives −0.220 dB even though 309/320 points are below vacuum and the median difference is −3.402 dB. A single dark-trace sample near 1092.60 MHz supplies 18.83% of that window's dark power sum. The dark mean exceeds the vacuum mean. A dark-subtracted ratio is invalid there. No peaks were removed. At 830 MHz the system 1 power difference test also fails. The distinction between a typical bin and an integrated window matters.

## Q3–Q7 · Selected international comparisons

| System | Evidence and boundary |
|---|---|
| Q3. [Fudan and Shanxi, China, 2026](https://doi.org/10.1038/s41377-026-02428-w) | Thirty beam channels coupled via collective spin coherence in atomic vapor. Up to 2.03 ± 0.02 dB polarization squeezing. A useful controlled example of fields sharing a medium. |
| Q4. [Calgary, Canada, 2026](https://doi.org/10.1103/6rns-8wj3) | On-demand recall of weak coherent pulses in an erbium crystal up to 1 ms. Efficiency of 10.36% was measured at 300 microseconds. A separate [spin-rephased memory experiment](https://doi.org/10.1103/ftkb-pkvp) reported classical echoes to approximately 3 ms and nonclassical cross-correlations to 180 microseconds. The criteria are different. |
| Q5. [White et al., 2026](https://doi.org/10.1103/456m-lvq9) | Single photons from a hexagonal boron nitride emitter exhibited spatial localization in a disordered waveguide array downstream. The lattice supplies the disorder. A separate [June 2026 preprint](https://arxiv.org/abs/2606.04897) concerns three-dimensional microwave localization in metal aggregates. |
| Q6. [Chang, Beijing, 2026](https://doi.org/10.1103/8mrx-82gp) | Theory of a giant atom coupled to a waveguide. One modulation opens and closes radiative access. Another changes the relative weights of matter and field while preserving destructive interference. This provides a precise theoretical case where a silent output has many internal realizations. It is a designed coupling geometry. |
| Q7. [Babushkin et al., 2026](https://doi.org/10.1038/s41467-026-77059-1) | Theoretical time confinement inside a moving pulse in a nonlinear medium. A model to compare against measured pulse propagation, without evidence for universal shell residence. |

A decisive comparison must name the observable. For spatial localization, measure the width versus propagation and disorder. For reversible memory, vary the retrieval time and test phase or pair correlations. For quantum squeezing, measure two quadratures with vacuum, dark and detector controls. For photon residence in individual shells, require shell-selective state information and independent spatial field evidence. None of the records here identify that last mechanism.

## Replay

Run `python replay.py` and `python coincidence.py` from this directory. Python 3.12.16, NumPy 2.3.5 and openpyxl 3.1.5. Both scripts are deterministic. windows.csv contains all 30 settings, with blank values for invalid corrected powers or linearity ratios. detail.csv adds the follow-up peak checks. contrast.csv contains every image comparison. The manifest includes the supplementary spectral workbook MOESM3 for provenance. Use the study-level fetch.py to check all input digests.

The original workbooks and archives remain with the authors and publishers credited above. Respect the terms of each deposit. The derived diagnostics are independent. The analysis is exploratory and makes no claim of preregistration, physical replication or novelty.
