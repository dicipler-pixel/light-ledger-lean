# Pressure audit · The delay depends on which part of the signal you count

**A1 · Raw observation reproduced.** Independently downloaded the [Beuting, Dreier, Schulz and Endres archive](https://doi.org/10.5281/zenodo.3980951) and checked the original ZIP MD5, d32fb8b08d2585c7d05c7b4d994457d3. All 293 time traces have nonnegative integer values. Averaging duplicate widths by nominal condition gives 280 cells, eight pressures in each of 35 sweeps. Four toluene and three anisole trials each share five temperatures. Width means the first bin reaching 90% less the first reaching 10% of the accumulated signal, in units of 125/1024 ns. For 100 to 2,000 mbar the raw toluene widths shrink in 20/20 comparisons, median −15.747 ns. Anisole shrinks in 9/15 with three ties, median −0.122 ns.

**A2 · The background matters.** Every time trace has zeros in bins 0–199 and 3887–4095. Those edge bins are poor candidates for estimating baseline. This identifies where no events were recorded, without explaining why. The authors subtracted a noise floor and fitted the instrument response and a prompt stray-light component in [§3.2.1, Eq. 6](https://link.springer.com/article/10.1007/s00340-021-07605-w). Their fitted lifetime differs from the width studied here.

For a sensitivity test, subtract each trace's mean on bins [300,700) from each sample on [825,3800), using zero-based half-open indices. The calibration peak is 825. Use the first crossing of each target fraction of the signed final total. Residuals can go negative, so this is a signed cumulative statistic. No fitted decay or clipping enters this test.

| 100 to 2,000 mbar | Toluene median change, ns | Anisole median change, ns | Toluene repeat separation, ns |
|---|---:|---:|---:|
| Full original trace | −15.747 | −0.122 | 15.991 |
| Same restricted window, no subtraction | −15.625 | −0.122 | 15.259 |
| Restricted, constant offset removed | −9.216 | +0.244 | 0.488 |
| Same, linear within-bin crossing | −9.129 | +0.272 | 0.606 |
| Instead clip negative residuals to zero | −10.010 | +0.122 | 0.977 |

The repeat column compares trial 2, +1 °C, 100 mbar, IDs 27 and 28. The large same-setting difference nearly disappears. Both samples have the same nominal pressure. Their difference never estimates the effect of changing pressure.

With offsets from [300,500), [500,700) or [300,700) and exclusive stops 3700, 3800 or 3887, all nine combinations give 20/20 shorter toluene widths and 15/15 longer anisole widths. Under clipping, anisole lengthens 11 times, shortens once and ties three times. The anisole median is only two bins under the signed calculation. Real delayed emission from preceding pulses, a nonconstant baseline and prompt contamination remain possible. These choices were explored **after** examining the data. The offset-sensitive sign is a reason to reject a universal interpretation.

**A3 · Test a different reading without estimating the offset.** In three successive equal windows count A, B, C. Define D=(B−C)/(A−B). This cancels a common additive offset and multiplicative gain. For a single exponential of time constant τ, identical windows of duration h give D=exp(−h/τ). The identity motivates the direction only. We calculate D directly with no fit. Distinct physical or instrumental processes can change it.

For toluene from 100 to 400 mbar, raw widths shrink in all 12 cold comparisons (≤1 °C) and all four warm ones (19 °C). Start windows at the calibration peak.

| Window duration | D rises, cold | D rises, warm |
|---|---:|---:|
| 31.25 ns | 12/12 | 4/4 |
| 62.5 ns | 12/12 | 0/4 |
| 97.65625 ns | 2/12 | 0/4 |

The middle row agrees in direction with the original authors' low-pressure fitted lifetime crossover in [§4.2, Fig. 11](https://doi.org/10.1007/s00340-021-07605-w). This was one of 24 window/lag combinations. Delaying the 62.5 ns windows by 80 bins cuts the cold rise count to 5/12. A single ideal exponential plus constant offset would give the same D at every starting lag for fixed duration in the noiseless decay region. Changing gate dependence warrants instrument and noise checks before inferring extra modes.

**A4 · Check the crossing directly.** For each pressure average unit-normalized cumulative traces across duplicates, then subtract the 100 mbar curve from 400 mbar. With the full trace denominator, 11/12 cold comparisons are negative around 10 ns after the calibration peak and 12/12 are positive around 100 ns. Starting normalization at the peak reduces the early negative count to 7/12. No universal earlier arrival or shell-confined field follows from a change in width.

## Reproduce

Run from this directory with Python, NumPy and pandas. Input is the [unmodified original ZIP](https://zenodo.org/records/3980951/files/Beuting2020_ApplPhysB_Raw-data.zip?download=1), CC BY 4.0. Running cross.py also runs check.py.

    python cross.py ../../lab/Beuting2020_ApplPhysB_Raw-data.zip

cells.csv lists per-file summaries, totals.csv the pooled counts and cross.csv the timing comparisons. In summary.csv, raw uses all bins. U gives a stop without subtraction. G gives baseline start, baseline stop and signal stop. F records a preliminary, edge-contaminated baseline starting at zero. W starts at the listed lag in bins from the calibration peak. L is second over first window with width 256 bins. D gives lag and width in bins. Cold is ≤1 °C, cool 10 °C and warm 19 °C. These sweeps share data. They do not constitute independent new experiments.
