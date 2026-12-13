# Zero Hour • What does the second reading reveal?

Jeromie Beasley research map · 13 December 2026 · Independent exploratory audit

The strongest match to the song is in the four-detector data. The strongest match to the proposed physical mechanism is narrower. Neighboring atoms can redirect the decay of a vacancy. Neither finding locates a stored photon inside each electronic shell.

Download [Zero-Hour-Atlas.html](Zero-Hour-Atlas.html) and open it offline. The first display compares two actual records. Move the position slider, then change the preparation from minus to plus. Scroll down to force equal counts in the constructed tables. The third slider changes salt concentration. The final section links 22 research entries by the question asked. The included notes and scripts cover the calculations and sources. This is an international selection through 13 December 2026, not a systematic census of every laboratory or a review of every VOTKP edition.

## Z1 · Four doors

[Faleo et al., Optica Quantum](https://doi.org/10.1364/OPTICAQ.596943) · [Deposited records](https://zenodo.org/records/18833943) · color/notes.md and pairing.py

Two photons interfere at a beam splitter. Two detectors monitor each output. The apparatus changes the relative arrival time. HH is an analyzer setting. It does not say that the input pair consists of two horizontally polarized photons. “Cross” sums the four twofold channels with one detector at each output. The denominator is the sum over all six twofold channels. It can include overlapping events.

| Minus preparation, HH | First | Middle | Last |
|---|---:|---:|---:|
| Stage, mm | 2.02 | 3.62 | 5.22 |
| T1 | 323,642 | 322,320 | 325,464 |
| R1 | 330,166 | 330,208 | 331,003 |
| T2 | 254,666 | 255,252 | 256,817 |
| R2 | 348,068 | 347,031 | 345,071 |
| T1 with R1 | 33,254 | 61,779 | 32,447 |
| T1 with R2 | 38,130 | 4,982 | 37,408 |
| Across both outputs | 67,628 | 8,855 | 66,956 |
| All six pair bins | 133,851 | 132,094 | 131,902 |
| Cross share | 50.525% | 6.704% | 50.762% |

Each row of the scan took 20 seconds. First to middle, no single detector changed by more than 0.410% relative to the two-value mean. T1 hardly moved, but which detector fired with T1 changed sharply. The raw singles are close, never assumed equal. The plus HH scan goes the other way, from 52.83% to 94.63%. A plus versus minus comparison at the same stage position has a different problem. No HH position matched all four singles within 2% across preparations, which were measured on different days. The within-scan comparison was added after inspecting the records.

**An independent check for gain.** Take the geometric mean of the two opposite edge counts in each of the three possible perfect matchings. A multiplicative detector factor enters all three means through the same square root of the product of the four gains. Normalize by the sum of the three means. This changes minus HH from about 50.21% at first to 6.55% at middle. It cannot remove accidental coincidences, additive background or nonlinear detector effects. No fidelity or visibility is being estimated here.

## Z2 · What if the doors must tie exactly?

Label the six pair counts by edges of a four-vertex graph. If every vertex has the same retained incidence K, opposite edges must have equal counts. Add the first two vertex totals and subtract the other two. All edges between the groups cancel, leaving twice the difference between the opposite edges. Repeat for the other two partitions.

Let u, v, w be the smaller counts in each opposite pair, with u the same-output pair. All nonnegative integer histograms obtainable by deletions with equal incidence therefore have values a,b,c on the opposite pairs, with a+b+c=K and 0≤a≤u, 0≤b≤v, 0≤c≤w. The exact range of crossing fractions is

    max(0,K−u)/K  through  min(K,v+w)/K,  when 0<K≤u+v+w.

Both endpoints are attained by filling the two cross pairs up to the desired combined count, one after the other. The greatest common K over multiple histograms is the minimum of u+v+w. This is a stress test on numbers. It does not reconstruct individual events.

| Scope used to set K | K | Center ceiling | Edge floor | Guaranteed separation |
|---|---:|---:|---:|---:|
| Only the 18 minus anchor records | 58,656 | 4,099/K | 25,687/K | 36.80 percentage points |
| Every minus record, compare three anchor locations | 52,204 | 4,099/K | 19,235/K | 28.99 points |
| Every minus record, seven central rows vs four at each end | 52,204 | 15,311/K | 19,235/K | 7.52 points |
| Every minus record, nine central rows vs five at each end | 52,204 | 21,842/K | 19,235/K | No guarantee |

The last two rows use the same K over all 594 minus records. At that K the retained share of pair-bin mass ranges from 77.64% to 85.70%. Pooling all 1,188 records forces K down to 6,854. Even the three-location guarantee fails. This is a limit of the deletion test. It does not reverse the measured interference.

We checked the integer construction against numerical linear programs at both endpoints for all rows, both pooled and by preparation, 4,752 optimizations. Algebra and explicit witnesses certify the bounds. The separate color/verify.py parser agrees on all 3,564 capacities and checks 729 small histograms by exhaustive enumeration. The 13 radius controls in the atlas are row windows, not equal widths in mm. See robust.csv and color/windows.csv for the two definitions of scope.

## Z3 · A near-zero that returns

[Mondal et al., Nature, December 9](https://doi.org/10.1038/s41586-026-11387-6) · [ETH data](https://doi.org/10.3929/ethz-c-000807811) · phase/README.md

The H17 signal in 0.8 mol/L NaCl was 3.43% of pure water in a ±0.4-order sum of Fig. 3a. H15 and H19 retained 93.15% and 30.14%. All seven window widths place the H17 minimum at 0.8 M. The neighboring-order result matters because an overall loss of detector sensitivity would affect all three together. The authors attribute the minimum to destructive interference. A separate even-harmonic phase measurement helps distinguish mechanisms. It does not measure the odd H17 phase directly.

For the paper's two-emitter model, y=(Ax+c)²+1−c², with c=p cos φ. Intensity determines a product under the assumed model. It cannot tell φ from −φ. An exact zero requires c=−1 and Ax=1. Their measured minimum is nonzero. A check fit through 1.5 M predicts 202.47% at 2.5 M against a published 63.87%. Do not extrapolate this curve. Figure exports are processed, unevenly spaced samples. The separate Fig. 3c yield uses a different convention. The time-unit discrepancy in Fig. 4a is detailed in phase/README.md.

## Z4 · Where did the energy go?

| Question | Evidence | Limitation and location |
|---|---|---|
| Do neighbors change the channel after an electron is removed? | [Krypton clusters, November 16](https://doi.org/10.1103/9533-wm2s). Up to four electrons and one UV photon in coincidence. Later decay can involve neighboring atoms beyond the first coordination shell. | Paper only. A coordination shell means a group of surrounding atoms. It is different from an electronic shell. Event records by request. |
| Does a core response keep field direction? | [LiF](https://zenodo.org/records/14783448). Nine scans gave a 41.56 mOD median parallel-minus-crossed contrast near 62.5 eV. | A late control gave +5.29 mOD and 17/18 polarization classifications. Same run. See atomic/README.md for detector windows. |
| Is delay the same as trapping? | Cold-atom count ordering reverses in one run but holds in another. A molecule above two NaCl layers shifts by about 21 meV under a robust peak method. | Direction, molecular state and surface coupling matter. Raw maxima failed. The current metadata conflict. See storage/notes.md. |
| Is pressure shortening universal? | Width fell in all 20 toluene endpoint comparisons. | A background sensitivity control reduces the matched-window median change from −15.625 to −9.216 ns. Anisole reverses from −0.122 to +0.244 ns. The 15.99 ns repeat discrepancy becomes 0.49 ns under that control. Keep raw and conditional results. See adversary/notes.md. |
| Can photons and electrons carry joint information? | [Preimesberger et al.](https://doi.org/10.1038/s41567-026-03506-x) and [Henke et al.](https://doi.org/10.1038/s41567-026-03508-9), December 9. | We tested patterns in processed images from the first study. Five of 24 position checks missed. We did not reproduce either entanglement witness. See quantum/notes.md. |
| What counts as quantum squeezing? | [Hamburg data](https://zenodo.org/records/15040029). Two phase-sensitive noise readings at 20–40 MHz give −6.00 and +18.93 dB relative to vacuum. | High-frequency control fails in a wider band. A line shift or shorter duration does not measure this noise. See quantum/notes.md. |

**Correction to the prior audit.** [Bujack et al., 2025](https://doi.org/10.1111/cgf.70136) did see significant differences between gray choices. In the first study the aggregate effect was negligible, d=0.073. The follow-up identified larger response bias where differences mattered. They did not establish that the perceptual paths diverged. The earlier wording conflated those two findings. Their question concerns perception. Our two constructed spectra and the real hBN frame matches concern information discarded by a measurement.

**The earlier hBN check recovered.** Two calculations agree on the bounds 13,360, 6,924, 4,201 and 2,313 for floor log₂ of the number of disjoint-block choices retaining moments through degree 0, 1, 2 and 3. The single-cut counts and 70 resolving second cuts also agree. See [the lab](../lab/Findings.md) for two local methods and the [original file](https://zenodo.org/records/7938744). A combinatorial number of possible tables is not a count of distinct physical states.

## Z5 · A finite test for Maxwell's model

The sharp question was how many times to measure, and when. For positive weights summing to one, let m be the weighted mean relaxation time and assume at most K distinct positive times, including any hidden one. Define rapid-charge decay S, steady-charge decay P and recovery R=P−S as in the linked sampling note below. They satisfy P′=−S/m. P is a separate calibrated preparation.

**Take K−1 paired readings of R and S at distinct positive times. Take one direct P later than all of them. Those 2K−1 numbers determine the aggregate distribution in exact arithmetic.** This is a sampling theorem. It cannot reconstruct layer order. It assumes a known bound on distinct times. If direct P is unavailable, take both readings again. A different design using only S also achieves 2K−1 scalar readings.

For two candidates the difference H=P₁−P₂ is zero at the paired times and at zero. If the means differ, all K derivatives at these zeros have the same nonzero sign because the measured S is positive. Between every two of these zeros lies another zero by continuity. That uses up 2K−1 zeros. One later match is impossible for a nonzero sum of at most 2K distinct real exponentials. With equal means all K zeros have multiplicity at least two and the curves already agree. See [the written proof, counterexample and literature](https://github.com/dicipler-pixel/maxwell-lean/blob/a8f6c1774abcf7b2b02c002c80a5c2ee141ec2e9/research/recovery/Sampling.md).

The [finite integral](https://github.com/dicipler-pixel/maxwell-lean/blob/978070229c344a6e3ad6c0f6d4188f62956741d1/Maxwell/Modern/RecoveryWindow.lean) has a [Lean 4.36 check](https://github.com/dicipler-pixel/maxwell-lean/actions/runs/49105303026). The sampling argument is a written extension. The [elemental snapshot and comparison](https://github.com/dicipler-pixel/elemental-peeling-lean/blob/dd385ed9df9d20f1631ededbd5cebef429a6dada/EXTENDED_WINDOWS.md) give eight central crossings in 5,714 adjacent steps. Four use a theoretical upper entry. The reciprocal chart supplies no conversion from ionization energy to optical dwell time.

## Z6 · What would change the verdict?

Choose a single resolved excitation with two independently controllable optical boundaries. Randomize boundary setting, neighbor density and field orientation independently. On held-out runs record the incoming pulse, angular emission, complex transmitted and reflected field, an independent excited-population probe, and delayed retrieval into a specified mode. Where particles leave, retain coincidence identities, including charge state. Match rate and optical depth, test blank and off-resonant controls, and report the energy budget. A phase-sensitive noise reference is a separate requirement for squeezing.

First try to explain the delayed field with measured material decay, propagation, reabsorption and collection geometry. A repeatable, boundary-controlled, phase-preserving excess that survives those controls would justify a field-storage model. Assigning it to a specific electronic shell needs an additional shell-selective measurement. A universal claim about every shell is further away. None of the retrieved experiments satisfies all these conditions.

## Z7 · Reproducible comparisons

The independent parsers agree on all 3,564 opposite-edge capacities. The [HH table](comparison/hh.tsv) records total, middle, first and last values from a separate calculation on each of 20 channels. [The check](comparison/check.py) recomputes all 80 cells from the original deposit. It does not depend on an external chat or worker count. Local mathematical, numerical and Open Math cross-checks shared sources. None provides an independent experiment.
