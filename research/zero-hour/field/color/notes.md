# Four doors, two kinds of count

Jeromie Beasley research map · 13 December 2026 · Exploratory reanalysis

## C4 · Direct optical comparison, executed

[Tommaso Faleo, Fabian Steinhauser, Gregor Weihs, Stefan Frick and Robert Keil](https://arxiv.org/abs/2603.03428), Fig. 5 and Appendix D, University of Innsbruck (the dataset also lists Waterloo). [Zenodo record 18833943](https://doi.org/10.5281/zenodo.18833943), March 2, 2026, original dataset.zip (7,819,697 bytes, MD5 65c4046f9f891c44532aa429353341a4) and meta.json, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). CSV comparisons and mathematical bounds below are independent derivatives. Source ZIP is unchanged.

An optical delay was varied before interference. Two outputs were each analyzed with two detectors, giving four singles channels and six two-detector coincidence bins. The plus and minus labels refer to polarization Bell preparations with a common frequency-entangled component. The exchange symmetry changes the interference pattern. Photons remain bosons. Detector coincidences do not track individually identified photons through a material.

I read all 12 polarization-resolved intra-pair Hong–Ou–Mandel CSVs, two preparations × six analyzer settings × 99 stage positions. The header has 16 columns despite the metadata's 15. Equal integration time of 20 s, 1,000 ps coincidence window. The 99 stage positions agree across paired files. These are recorded counts, without background subtraction, visibility fits or event timestamps. Twofold histograms may include overlapping higher-order detections. A single-detector counter is different from the total incidence of its coincidence bins.

### What the counters actually read

HH minus, zero-based center and two endpoints, detector order T1, R1, T2, R2. T and R identify the transmitted and reflected channels within one analyzer. "Cross" sums the four pairs between different analyzer stages. Both within-stage pairs go into the denominator too.

| Row | Stage mm | T1 | R1 | T2 | R2 | Cross / all six | Fraction |
|---|---:|---:|---:|---:|---:|---:|---:|
| 0 | 2.02 | 323642 | 330166 | 254666 | 348068 | 67628 / 133851 | 50.525% |
| 49 | 3.62 | 322320 | 330208 | 255252 | 347031 | 8855 / 132094 | 6.704% |
| 98 | 5.22 | 325464 | 331003 | 256817 | 345071 | 66956 / 131902 | 50.762% |

From row 0 to 49 the largest relative change among four singles was 0.40931%, measured against each channel's two-reading mean. Half the absolute differences summed over the normalized six-bin coincidence profiles was 0.43821. Dividing each pair count by its associated product of singles before renormalizing still gave 0.43594. This second calculation only tests rate sensitivity. It assumes no physical calibration. For HH plus, cross fractions were 52.83%, 94.63%, 52.93% respectively. DD plus was high even at the edges. The plus and minus scans occurred on different days. A center-vs-edge comparison within a scan avoids this particular between-day difference.

**An important miss.** Comparing plus against minus at matching HH positions, none of 99 row pairs matched every single to 2%. The closest by maximum relative gap was row 33 at 3.10% and six-bin distance 0.0956. DD also had zero such 2% matches. Raw equality was never achieved in this primary comparison. See plan.md, contrasts.csv and check.txt. In check.txt the columns after positions are maximum relative singles difference, singles distance, six-bin distance, product-adjusted distance, cross-only distance and the two cross fractions. The comparisons were chosen after inspecting the archive description and, for within-run comparisons, the first HH rows. This is a retrospective audit.

## C5 · Exact equalization test, executed after C4

Ask a harsher version of the question. Can deleting coincidence counts from the measured bins make the pair patterns agree while giving every detector exactly the same incidence total K? Keep twofold counts as nonnegative integers at or below their original values. No additions. The test equalizes incidences in derived histograms. It leaves raw single-detector counts untouched.

Number detectors 1 through 4 in table order. Equal degrees force retained counts on opposite edges to be equal. Adding degrees 1 and 2 and subtracting 3 and 4 gives twice the difference between counts 12 and 34. Repeat for the other two partitions. Consequently the only possibilities are

    n12 = n34 = a,    n13 = n24 = b,    n14 = n23 = c
    a + b + c = K.

Let A, B, C be the smaller observed count in each opposite pair. Every triple of nonnegative integers bounded by A, B, C is feasible for its corresponding K. Thus K cannot exceed A+B+C, and the exact attainable cross fraction lies on the grid

    max(0, K−A) ≤ b+c ≤ min(K, B+C),    fraction = (b+c)/K.

All integers between those endpoints occur by splitting b+c up to B first, then filling c. The script constructs and checks both endpoints in every case. This proof does not assume a probability law.

For **all six minus settings together** at the first, middle and last rows, the largest common K is 58,656. Every retained table contains 117,312 twofold counts, keeping 87.64–91.89% of the original six-bin sums. Even the most unfavorable deletions cannot make these intervals touch.

| Settings | Maximum center fraction | Minimum edge fraction |
|---|---:|---:|
| Six minus settings, central row vs either endpoint | 4099/58656 = 6.9882% | 25687/58656 = 43.7926% |

The strongest center cross capacity is 4,099. The largest endpoint within-stage capacity is 32,969. The strict gap persists for every integer K from 37,069 through 58,656. At 37,068 the two extremal intervals meet. This is an exact result for the specified tables. Detector thresholds, same-port losses and overlapping coincidences remain physical limitations. These mathematical subcounts do not assert that an apparatus would select this event subset.

**Breaking the result.** At each window's largest common K, the guaranteed gap survives the middle seven rows versus ten rows on each end by 11.61 percentage points, then fails for the middle nine versus the same edge windows. For just the two endpoints it survives nine middle rows and fails at eleven. The plus data fail the same low-center criterion. Forcing a common K on all 1,188 rows gives only 6,854. That destroys the strong guarantee. These are deliberate changes of scope. Full grid in windows.csv. No inference of storage, squeezing, entanglement certification from this statistic alone or a new force.

## C1–C3 · Color sources, read separately

- **C1, US.** [Bujack et al., 2025](https://onlinelibrary.wiley.com/doi/10.1111/cgf.70136), Results of Studies 1 and 2, discussion and conclusion. [January 2026 LANL announcement](https://www.newswise.com/articles/research-formalizes-definitions-essential-to-understanding-color-perception) discusses this work. Correction to the earlier summary of a null result. Initial and final gray choices **did differ significantly**, with aggregate d = 0.073 in Study 1. The follow-up response bias exceeded the meaningful differences in the same direction. The experiment left coincident shortest paths plausible. It did not establish their equality. Perceptual geometry provides no mechanism for storing photons in matter.
- **C2, Germany.** [Koenderink et al., 2026](https://pmc.ncbi.nlm.nih.gov/articles/PMC13549400/) studied eight observers at 35 reference colors with seven orientations. Their local ellipsoids describe small discrimination thresholds. Extending a local metric to large perceived distances requires additional evidence.
- **C3, Canada.** [Forsythe et al., October 19, 2026](https://doi.org/10.5281/zenodo.22683533) released software and 345 computed metamer mismatch bodies spanning six observer models and 38 illuminant pairs. These give limits on color changes when an illuminant changes. They are calculated sets for reflectances. Zero Hour's source spectra and time gates require different constraints. A shared mathematical question is what variation remains after fixing a measurement.

## Replay

Run in this folder with Python 3.12 and assertions enabled. Only the standard library is needed. The pipeline reads the original ZIP twice by distinct parsing paths. balanced.csv uses the all-rows K. The focused 18-row result is in balanced.txt and windows.csv. No files from the ZIP are executed.

    python four.py > check.txt
    python balanced.py > all-balances.txt
    head -25 all-balances.txt > balanced.txt
    python sensitivity.py
    python verify.py

The 88-window sensitivity ledger contains two states × eleven central half-widths × four edge widths. The counts were inspected before C5. Its algebra is universal for four-channel histograms, while the numerical gap is dataset-specific.

verify.py independently compares 3,564 opposite-edge capacities obtained using header names versus fixed columns. Every value matched. Direct enumeration of all subhistograms of each of 729 six-bin inputs over 0, 1 and 2 also matched the formula at every feasible K.
