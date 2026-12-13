# P1 · When one harmonic goes quiet

**A near-zero in real emitted light, with other wavelengths still bright.** The [9 December 2026 Nature paper](https://doi.org/10.1038/s41586-026-11387-6) measured high harmonics from laser-driven solutions. [ETH Zurich deposit](https://doi.org/10.3929/ethz-c-000807811), Hans Jakob Wörner, data collector Angana Mondal and collaborators, CC BY 4.0. This is our reanalysis of experimental figure exports. The spectra are already processed. Of 5,993 Fig. 3a entries, 4,373 are fractional. There are no event identities, shot repeats or direct counts in this matrix. Keep it separate from any raw-detector tests.

## P1a · Read the spectrum first

Sum all Fig. 3a channels within 0.4 harmonic orders of each target. Use the same bins on water and 0.8 mol/L NaCl. No fitted phase, species decomposition, smoothing or background correction enters these sums. Decimal and floating-point replays agree. Ratios are within each row of this table.

| Order | Water | NaCl solution | Fraction remaining |
|---|---:|---:|---:|
| 15 | 1,663,902.2 | 1,549,894.5 | 93.15% |
| **17** | **2,713,474.7** | **92,957.4** | **3.43%** |
| 19 | 1,442,894.5 | 434,900.1 | 30.14% |

The H17 minimum occurs at 0.8 mol/L for all seven half-widths tested, 0.1 to 1.0 orders. The fraction ranges from 2.90 to 4.98%. These sums use detector samples spaced nonuniformly in harmonic order. They do not measure integrated radiated energy. See bands.csv for all concentrations and odd orders 13–33. The range ends at 33.067, so wide H33 windows truncate. The width and effective signal convention matter.

A separate Fig. 3c H17 export reports a normalized minimum of 0.041866, followed by 0.1234 at 1.5 M, 0.30663 at 2 M and 0.63873 at 2.5 M. These values follow the paper's processing rather than our window sums. Extended Data 1 uses a second version. Adding 1 to its reported difference gives slightly different yields with maximum absolute mismatch 0.00092. The Fig. 3a matrix ends at 2 M. A 2.5 M spectrum is absent there.

## P1b · What the model can and cannot recover

The paper's two-emitter intensity law is y = 1 + 2A c x + A²x². Here x is the solute to water molar ratio, A the relative amplitude and c = p cos φ with coherence factor p. A fixed-intercept least-squares fit on Fig. 3c through 1.5 M gives A = 53.5102 and c = −0.992616. Reconstructing the deposited fit curve separately gives 53.5103 and −0.992618. Fitted values at 2 and 2.5 M are 0.8902 and 2.0247. Both overshoot the measurement substantially, consistent with the limitation discussed in the paper. Including every point in an unconstrained fit yields c = −1.00457 outside the physical interval. All observed yields remain positive.

Completing the square gives y = (Ax + c)² + 1 − c². At x = −c/A the low-range model minimum is 0.01471, lower than the lowest observed sample. Exact cancellation in this model, for positive x and A, requires both c = −1 and Ax = 1. The concentration curve determines c in the assumed model. Changing φ to −φ leaves all intensities fixed. More generally any p in [|c|,1] and an angle with cos φ = c/p give the same curve. The paper also examines a separate phase measurement. Intensity alone leaves ambiguity.

## P1c · Other channels and other salts

The distinct two-color experiment in Extended Data 9 measures the relative phase maximizing even-harmonic emission. In ED9a, compare the 0.8 M row to water using the principal circular difference. At H16 the difference is −2.785 rad, compared with −0.432 and −0.645 at H14 and H18. These are H16 and neighboring even orders, separate from the odd H17 intensity. The deposited ED9b tables confirm the phase rows but give slightly different horizontal coordinates for NaCl. The direction of a signed principal difference depends on the branch convention. The paper interprets the sharp variation as evidence for destructive interference.

In Extended Data 2 the largest spectral samples within ±0.25 eV of H17, H15 and H13 respectively are 0.0589 for NaCl, 0.0390 for NaBr and 0.1265 for NaI. The NaI H11 peak is also low at 0.1558. The separate ED3b NaCl and KCl H17 peaks are both low at 0.0856 and 0.0504. Each spectrum has its own normalization. The ED2 salt concentrations and driving intensities differ. These are descriptive profiles, with no causal estimate of changing a single ion. See salts.csv.

## P1d · Two checks on inferred times

The Fig4a_delta_transit_NaCl.txt header says fs. The paper's Fig. 4a uses attoseconds. Using the displayed Fig. 3d phases relative to the second entry and the factor 658.2119569 as·eV / 2.12 eV reproduces every numeric time to within 0.017 as. The factor is also recoverable directly from the tabulated error ratios. The exported numbers are consistent with attoseconds. Do not multiply those numbers by another 1,000. These are changes in electron transit time under phase assumptions, not absolute photon storage times.

The paper reports 113 ± 32 as/eV. A diagnostic weighted straight line using nominal odd orders 13–25 gives 113.37 as/eV. Including orders 11–27 gives 90.55 as/eV. At the actual exported horizontal coordinates the corresponding slopes are 111.58 and 88.70. These differences are inside the reported error scale. The authors' exact fit range and error convention were not established by the files. These exploratory comparisons do not independently certify the error bar. slope.csv retains every contiguous window of five or more entries at nominal and exported coordinates with equal and inverse-squared-error weights. Standard errors there use residual-scaled covariance.

## Replay

Use python replay.py and python check.py here with NumPy 2.3.5. plan.md records decisions before opening numerical arrays. The ±0.4 order summary window was the first exploratory choice after inspection. Phase, units, ion comparisons and sensitivity checks are follow-ups. The files in eth/ retain original bytes. The remaining files are our analyses. To reconstruct eth/ from the [original ZIP](https://www.research-collection.ethz.ch/bitstreams/4b3d06de-2c03-4362-8e36-fc376743cb0b/download), run python extract.py /path/to/archive.zip. The full 249,542,027-byte file matched the HTTP ETag as MD5 e441ff9900594c9a9d823a9f2bdfd7ce and passed all outer ZIP CRC checks.
