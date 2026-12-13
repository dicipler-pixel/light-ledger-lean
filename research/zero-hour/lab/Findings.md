# Zero Hour · What survives when we peel a layer?

Research audit for Jeromie Beasley · 13 December 2026

**The measurements carry more information than the count. Where the delay happened remains open.** Gas pressure changes the spread of recorded arrival times in one molecule very consistently. A different molecule gives a much smaller and less stable answer. An emitter record supplies a real version of the two books. The Maxwell calculation explains why even a full recovery trace can give an ambiguous answer, and how a second preparation resolves one part of it.

Download [Zero-Hour.html](Zero-Hour.html) and open it offline. Try the matched frames first. Keep the first boundary, move the second one, then ask which pairs remain indistinguishable. In the stack view compare A and D, switch from R to S and watch the two curves separate.

## 1 · Three distinct hypotheses

| Claim | What could settle it | Result here |
|---|---|---|
| A total or a few channels discard information | Two actual records agree there and differ on finer channels | Yes, exactly, for the recorded detector values |
| The optical response changes with the surroundings | Repeated changes within the same material under controlled settings | Strong descriptive pressure association for toluene. Other records show sensitivity and confounds |
| Light physically remains in each electronic shell, and neighboring atoms or fields compress it | A spatially and temporally resolved field measurement that separates storage from excitation, quenching, propagation and the instrument | Unresolved. No shell-resolved field measurement in the tested files |

These are exploratory checks. The instrument files were collected by other groups. No new physical trials took place. The protocols record decisions in stages, including those made after earlier results were known. Counts, time profiles, calculated examples and formal statements have separate roles.

## 2 · “I asked you who”

Fournier et al., [hBN quantum emitter](https://doi.org/10.5281/zenodo.7938744), fig1c.dat, 78 spectral channels, 150 two-second frames. Exclude the first wavelength column. Work in stored detector units. Split at 436.30 nm, with equality on the long side. Among 11,175 unordered pairs, 146 matched in total. Three matched in both bands.

| Frames, starting at 0 | Short | Long | Total | Channels different | Half the absolute differences summed |
|---|---:|---:|---:|---:|---:|
| 33 and 133 | 500 | 545 | 1,045 | 67 | 91 |
| 37 and 104 | 494 | 561 | 1,055 | 68 | 82 |
| 75 and 95 | 489 | 569 | 1,058 | 64 | 86 |

Among equal totals, no pair also had the same sum of channel index times detector value. This distinguishes entries in a finite file. Noise alone can make them different. A two-second frame does not measure the residence time of a photon.

**How special was that cut?** All 77 nonempty single boundaries leave matches, from 1 to 23 pairs, median 6. Keeping the original split and adding the next channel as a second boundary separates all three. So do 69 other added boundaries. The number of short channels for the seven cases that fail is 5, 10, 39, 40, 63, 68 or 77, including the original boundary itself.

**How much can still be missing?** Preserve the sum of every wavelength channel over the whole recording. Within each of the two bands preserve each frame's detector total and, optionally, its first few integer channel-index moments. The following are rigorous lower bounds on the number of nonnegative integer tables fitting these readings.

| Highest moment retained within each band | Disjoint blocks | At least this many tables |
|---|---:|---:|
| 0, totals only | 2,925 | 2^13360 |
| 1 | 1,875 | 2^6924 |
| 2 | 1,425 | 2^4201 |
| 3 | 1,125 | 2^2313 |

For degree k take k+2 consecutive channels and two consecutive frames. Add alternating binomial coefficients of order k+1 to one frame and subtract them from the other. A finite difference annihilates every polynomial of degree at most k. At k=1 the change is (1, −2, 1). Its sum and index-weighted sum vanish. Opposite changes keep each channel's sum over frames fixed. Use only disjoint blocks inside one band. In each block count every integer multiple that leaves all entries nonnegative, including zero. Different choices give distinct tables. Multiply those integers and take the bit length minus one. See switches.py and logs/switches.log. A second local implementation in enumerate_blocks.py explicitly enumerates each feasible integer step and independently counts the matches. The saved alternative is explicitly marked counterfactual. These bounds concern mathematical tables, with no assumptions about which could occur physically. Index moments differ from moments of the slightly irregular wavelengths.

**Failed drift check.** The long-band share changed by −0.06634 percentage points from first half to second. In 629,578 of one million random reorderings of intact frames the absolute change was at least as large. Reordering assumes exchangeable frames under its null. The serial statistic gave about 0.156 under intact-frame permutation. Neither resolves fast fluctuations. A simpler model allocating detections independently across the measured margins fits poorly. Pearson's sum is 3,931.10 on 11,473 nominal degrees of freedom. All 100,000 fixed-margin simulations were higher. The 1.0 in frames-results.csv is the **upper** tail. The lower-tail add-one estimate is 1/100001. Median channel variance divided by mean is 0.340. Integer exports alone do not certify raw independent photons.

## 3 · What changing the neighbors did

Beuting et al., [original archive](https://doi.org/10.5281/zenodo.3980951) and [paper](https://doi.org/10.1007/s00340-021-07605-w). Read all 293 integer time histograms without background subtraction, smoothing or exponential fits. The width W is the time between first reaching 10% and 90% of the stored cumulative total. Bin spacing is 125/1024 ns. This width depends on the recording window. It is not a fitted lifetime.

Average duplicate widths within the same compound, trial, nominal temperature and pressure. This leaves 280 cells, eight pressures each, four toluene trials and three anisole trials. Compare 100 to 2,000 mbar of nitrogen within each trial and nominal temperature. Five temperatures per trial share apparatus and conditions.

| Result | Toluene | Anisole |
|---|---:|---:|
| Shorter at higher endpoint pressure | 20/20 | 9/15 |
| Median change, ns | −15.747 | −0.122 |
| Strictly decreasing through all eight settings | 19/20 | 0/15 |
| Correct endpoint classifications holding out the trial, matching temperature | 36/38 | 18/30 |
| Holding out the trial and excluding that temperature | 28/40 | 14/30 |

The classifier compares absolute distances to the two training medians, with half credit for a tie. Some temperatures have no exact match in other trials. The toluene ordering score is 557/560 over pressure pairs, 297/300 excluding both endpoints. All three losses are within trial 2 at −8 °C. The comparisons share endpoints. There are four toluene trials here, far fewer than 560 independent tests.

**Equal totals and the late tail.** Start at bin 825, the response calibration maximum. Equalize all 79 endpoint files to 15,000 detections without replacement within each window. The middle column below uses the original unthinned data in that window. The last column is the fraction of a million redraws where all 20 toluene endpoints shortened together.

| Window after peak | Median original change | All 20 shorter |
|---|---:|---:|
| 100 ns | −1.068 ns | 193,498 / 1,000,000 |
| 200 ns | −7.904 ns | 957,083 / 1,000,000 |
| To last stored bin | −15.808 ns | 999,082 / 1,000,000 |

Keeping the entire original record including pre-peak bins and drawing 20,000 per file gave 999,874/1,000,000, including 28 ties and 98 reversals across individual comparisons. A second method with 10,000 direct redraws gave 9,997/10,000. Only a median 7 of 20 sweeps remained strictly ordered at every step after thinning. The late bins matter to this statistic. Window-dependent quantiles cannot tell us which excitation or field was delayed. Results measure stability conditioned on these files, never replication probabilities in a new lab.

**The strongest caution.** Two records at the same nominal 100 mbar and +1 °C in trial 2 differ by 15.991 ns, more than the median pressure contrast. The logged rates differ by a factor of 4.8. Seven file/log associations were flagged. Omitting them leaves 19/19 endpoint decreases. All 11 toluene pressure comparisons with rates within 10% also shortened. But even the fraction before bin 400 scored 30/40 and 26/30 on different-temperature classification. Instrument history, background or emissions from earlier pulses may carry labels. The pressure association survives multiple checks. Its physical cause remains underdetermined.

For paired spectral settings, two matching logbooks identify toluene trial 4 and anisole trial 1. We kept 96 spectra including 16 alternatives. The mainly ultraviolet range and separate detector channels preclude claiming identical visible color or determining the wavelength of each timed event. One wavelength step reverses slightly, and file order was preserved. See logs/spectra.log and the full and central-band contrasts.

## 4 · Maxwell and the disk

In [Jeromie's Maxwell work](https://github.com/dicipler-pixel/maxwell-lean/tree/94fe3cd), the normalized recovery voltage R is a signed sum. A zero terminal reading can conceal opposing layer contributions. **Even the complete R curve can match for different mean relaxation times.** In [the recovery examples](https://github.com/dicipler-pixel/maxwell-lean/blob/a8f6c1774abcf7b2b02c002c80a5c2ee141ec2e9/research/recovery/Proofs.md), A, C and D have identical R for all times, while their means are 2, 1.5 and 1.75. D has an extra time whose coefficient vanishes. A different example A versus B shows why picking a single second time without checking crossings can fail.

An additional preparation gives S, the normalized decay after a rapid charge from rest. With the same positive normalized layer weights and relaxation times, (R+S)′ = −S/m. Integrating gives, for T > 0,

    m = integral of S from 0 to T divided by [1 − R(T) − S(T)].

This recovers the mean without measuring the infinite tail. One positive-time S sample plus an exact continuous R history also distinguishes those means. A finite list of R samples plus one S has no such general guarantee. Spatial order and multiplicities at identical times are lost. Gain mismatch at small T can destroy the estimate. With a finite charging pulse, the example in [pulse.csv](https://github.com/dicipler-pixel/maxwell-lean/blob/a8f6c1774abcf7b2b02c002c80a5c2ee141ec2e9/research/recovery/expected/pulse.csv) gives 2.07539 instead of 2 if the pulse is ignored. No gate was fitted to the optical data.

The [finite integral](https://github.com/dicipler-pixel/maxwell-lean/blob/978070229c344a6e3ad6c0f6d4188f62956741d1/Maxwell/Modern/RecoveryWindow.lean) passed the [pinned Lean 4.36.0 check](https://github.com/dicipler-pixel/maxwell-lean/actions/runs/49105303026). The inverse and finite-pulse arguments are written mathematics with executable checks.

**What came back from the chart.** The two endpoint means for two visible times have a fixed product. Divide them by the geometric mean of those times and they are reciprocal. This gives the power-sum recurrence in [Count Me as One v4](https://zenodo.org/records/24403983). For p equal to the largest divided by the smallest relaxation time, the sharp coefficient bound is Γ(√p), where Γ(x) = (x−1)/(x+1). See [Cohen and Fausti](https://arxiv.org/abs/2309.02413) for the general total-variation bound. At p = 3 + 2√2 the coefficient is √2−1 and the peak bound is about 0.238192. The response is smooth there.

I reran the [archived elemental ladder](https://doi.org/10.5281/zenodo.23340757). The [exact comparison and sensitivity tests](https://github.com/dicipler-pixel/elemental-peeling-lean/blob/dd385ed9df9d20f1631ededbd5cebef429a6dada/EXTENDED_WINDOWS.md) cover all 5,847 thresholds. Four of the eight central crossings involve theoretical upper entries. The other four are Na, K, Rb and Cs. The uncertainty intervals for Fr span the cutoff. All 183,770 contiguous stretches of at least two jumps lie below the cutoff on geometric average at central values. There is no conversion to an optical lifetime here.

## 5 · Color, joint timing and fields

**Los Alamos and Schrödinger’s color theory.** [Bujack et al., 2025](https://doi.org/10.1111/cgf.70136) did see significant differences between gray choices. In the first study the aggregate effect was negligible, d=0.073. The follow-up identified larger response bias where differences mattered. They did not establish that the perceptual paths diverged. Their question concerns perception. Our two constructed spectra and the real hBN frame matches concern information discarded by a measurement.

- **Constructed example.** With six wavelengths and five linear constraints, the tabulated CIE 1931 observer admits two disjoint nonnegative spectra with identical energy, wavelength-weighted energy and XYZ. The weighted mean is 505.484264 nm. At equal radiated energy the wavelength sum weighted by energy fixes expected photon number through division by hc. It does not fix a realized photon count. Swap the spectra between early and late gates. The entire integrated spectrum agrees, yet a timed 490 nm channel distinguishes them. A shared +1 nm shift breaks the XYZ match by up to 0.02683 per unit energy.
- **Stricter construction.** With 21 bands of five consecutive wavelengths each, a rank-20 rational matrix matches energy, the wavelength moment and both [1931](https://doi.org/10.25039/CIE.DS.xvudnb9b) and [1964](https://doi.org/10.25039/CIE.DS.sqksu2n5) observers at shared offsets −1, 0, +1 nm. Supports contain 12 and 9 bands. Both ±2 nm controls break equality. This uses tabulated decimals and no human subjects.
- **Real joint exports.** [Slonimskiy et al.](https://doi.org/10.5281/zenodo.15575709) provide four 500 × 4096 matrices. Split at 650 nm and each matrix's cumulative median time, with the median bin on the early side. Longer minus shorter wavelength late fractions differ by +4.651, −0.675, +1.428 and +3.287 percentage points in none, alpha, beta and both conditions. All four matched the independent comparison within 10⁻¹⁴ as fractions. Of 8,192,000 entries, 6,596,829 are fractional. Treat as secondary exports. The product of the two marginals destroys the association by construction.
- **Changed surroundings.** In [Kowalik et al.](https://doi.org/10.5281/zenodo.18283453), from each trace's own peak through 5,000 native time units, cumulative widths increase from 1,689 to 1,992 for G and 2,285 to 3,369 for R after the MUA preparation. Both still increase at 2,500 and 7,500. The solvent and ligand changed together. The exports lack reliable time-unit labels. Open Math first used a peak-height crossing, a different statistic. R-MUA never reached that 10% level in the shortest window. We retained that miss and then matched 12/12 cumulative widths, counts and numbers of samples using the stored coordinates.
- **Magnetic field.** [Shin et al.](https://doi.org/10.5061/dryad.tht76hf6x), fig5.mat, x5d and y5d. Six analyzer amplitudes increase from 0.01598 to 0.07296 V at 0 through 0.2 T. This is a static instrument response. It gives no direct photon residence measurement.

## 6 · One experiment that can change the verdict

First isolate one preparation and one emitter species. Vary neighbor density and field independently in randomized blocks. Repeat at a second optical path length and matched detection rate. Record the input pulse, blank cell, instrument response, calibrated transmission and reflection including phase, prompt and delayed emission, and a separate proxy for excited matter. Retain joint time, wavelength and detector identity for each event where possible. Include pump-off and off-resonance controls. Lock the gates and predictions before opening held-out runs.

Predict the delayed signal from independently measured material decay, reabsorption and detector response. Ask whether changing the optical boundary at fixed material preparation produces a reproducible extra delayed optical field with a matching energy budget and the predicted change of phase or mode. A pressure-only width change cannot answer that. If the residual vanishes on controls, drop that storage explanation for the tested conditions. Even a positive result needs spatial or shell-selective evidence before assigning it to a particular electronic layer. A quantum squeezing claim would additionally require a calibrated noise measurement against the relevant reference.
