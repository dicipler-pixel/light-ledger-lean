# Where did the excitation wait?

Research ledger · 13 December 2026 · Exploratory source review and two independent data reanalyses

A dark detector can mean a collective excitation is radiating slowly, emission is directed elsewhere, or energy has gone to other degrees of freedom. Separately, repeated scattering can delay the escape of radiation. Each possibility suggests a different second measurement. None of these measurements locates a persistent photon in every electron shell.

## S1 · When brightness and timing disagree

Benedicto Orenes et al., Nice and Bordeaux, [Physical Review Research, 18 August 2026](https://doi.org/10.1103/kqr8-h1m5), abstract and Fig. 3 [deposited data](https://doi.org/10.5281/zenodo.17672297). The authors distinguish decay of intensity collected at a particular angle from the decay of the total excited population. For some observation directions the light can change from slow to fast collective decay while their global population calculation shows no superradiance. The angular experimental check has narrower scope than that prediction.

**Independent check.** Use every integer fluorescence histogram in Figure3.zip, 4,000 bins of 5 ns each. Ignore theory folders. After inspecting coarse histograms, compare [9,10) with [11,12) microseconds from the file origin. The 5 May recording switches earlier, so only for that file move both windows earlier by 2 microseconds. No subtraction, decay fitting or simulated counts. Drive is the authors' dimensionless Ω/Γ from the deposited description.

| May 2025 | Drive | First count | Second count | Second / first |
|---|---:|---:|---:|---:|
| 5 | 8.24 | 25,682 | 6,555 | 25.52% |
| 15 | 2.90 | 11,914 | 4,320 | 36.26% |
| 15 | 7.83 | 23,962 | 5,526 | 23.06% |
| 16 | 0.94 | 12,171 | 7,594 | 62.39% |
| 16 | 6.43 | 26,191 | 5,596 | 21.37% |

On 16 May the brighter trace becomes the dimmer trace. On 15 May the absolute ordering never flips. The lower drive retains a greater fraction on both dates for all 12 choices per date (four second windows at one-microsecond intervals, with both windows translated by −250, 0 or +250 ns). The overlapping tests are sensitivity checks and provide no additional independent trials. Absolute counts can depend on exposure and gain. Fractions can depend on background and trigger timing. No lifetime or subradiance classification follows from these ratios alone.

We verified the shapes and finite values of the 35 averaged population images. The dates in the description differ from the light measurement dates. They cannot supply matched event-by-event evidence. No population fit or theory result entered this computation. The authors' fitted decay rates were not reproduced here.

## S2 · What adding two layers changed

Friedrich et al., [Nature Communications 2024](https://doi.org/10.1038/s41467-024-53707-2), Fig. 2a and [original SPE files](https://doi.org/10.5281/zenodo.13841357). The same PTCDA molecule on a tip was studied above Ag and above Ag covered by two NaCl layers. The three-layer measurement changes molecular geometry and bias. It is unsuitable as the next step of a thickness series.

- **Failure.** Direct full-detector maxima of averaged pixels yield 1392.58 and 1178.70 meV, dominated by isolated spikes, and disagree with the reported 21 meV shift. Simple three- and nine-pixel sums also fail. The sidecar for two layers reads 5.098 pA whereas the published caption lists 50 pA for that measurement. This discrepancy remains unresolved.
- **Unfiltered secondary check.** Compare mean raw pixel values within two 5 meV bands centered on 1327 and 1348 meV, 18 pixels each. Lower minus higher values are −194.28, −448.00 and −178.56 above silver, and +211.00, +213.94 and +223.89 above two layers. The signs persist at widths 10, 15 and 20 meV. Bands were chosen after viewing the spectra. One of five background frames showed −1913.72 in the narrow comparison, larger than the sample contrasts. Exposure differs and spikes matter. These frames are technical repeats.
- **Processed secondary check.** Median across frames then running median over 15 pixels, using the detector's wavelength calibration and E=hc/λ, gives 1347.64 to 1326.87 meV (−20.77 meV). Nine- and 31-pixel medians yield shifts near −20.2 and −20.8 meV. This agrees in scale with the article's fitted −21 meV. A change of emitted energy can originate in a shifted transition under a local electric field. These spectra provide no direct residence time.
- **Other scans.** Three voltage sidecars repeat 2.6 V, so we avoided a slope fit. The approach series also changes current. Fig. 3 peaks are sensitive to filter width. No quantitative defect effect is claimed from file order alone.

## What to measure next

| Evidence inspected | Consequence for the next experiment |
|---|---|
| S3 · [Glicenstein et al., March 2026](https://doi.org/10.1364/OL.573926), abstract. Depletion imaging resolves excited Yb population in space and time alongside scattered-light intensity. | Record the population independently and collect light at multiple angles. A single direction need not track the population. |
| S4 · [Gold et al., Wisconsin, 2025](https://doi.org/10.1103/6xnl-814s), abstract. A collective delay in absorption disappeared after a 60 μK temperature increase in their dilute rubidium sample. | Test motional dephasing and the turn-on rise as well as the tail. Many atoms can participate beyond nearest neighbors. |
| S5 · [Hutson et al., 2024](https://doi.org/10.1126/science.adh4477), abstract. Dipolar interactions in a strontium clock lattice cause position-dependent frequency shifts. | Change spacing or orientation while independently measuring transition frequency and width. |
| S6 · [Ferioli et al., 2021](https://doi.org/10.1103/PhysRevX.11.021031), release experiment. A second laser triggered emission from long-lived collective excitations. | Compare controlled release with a sham pulse, record energy delivered by the second pulse and monitor matter populations. |
| S7 · [Weiss et al., 2018](https://doi.org/10.1088/1367-2630/aac5d0), abstract. Intermediate multiple scattering tracked detuning-dependent optical depth, late subradiance behaved differently in their regime. | Vary detuning and path length independently from density. A universal time cutoff is unwarranted. |
| S8 · [Beuting et al., 2021](https://doi.org/10.1007/s00340-021-07605-w), photophysics discussion. Nonradiative channels and vibrational relaxation compete with fluorescence. | In the gas work vary bath gas and monitor oxygen and tracer partial pressure, absolute photon yield and deposited energy. A shorter distribution could arise from extra nonradiative loss. |

## Reproduction

Python 3.12.16, NumPy 2.3.5. From this folder run the following in a working copy.

    python peaks.py
    python robust.py
    python unfiltered.py
    cd ensemble
    python timing.py
    python recheck.py

The latter standard-library computation independently confirmed all 60 window pairs and compared fractions by exact arithmetic. Native archive checksums match repository MD5 values. See plan.md for the staged choices. Experimental data by Niklas Friedrich et al. and Daniel Benedicto Orenes at the two data links above are under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The renamed experimental.zip and original Figure3.zip are unchanged. Derived CSV files and scripts implement this independent analysis. No content in the theory directories was used.
