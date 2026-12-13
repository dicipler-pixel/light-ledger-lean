# Zero Hour · Who left together?

Jeromie Beasley · Experimental records and counterexamples · 13 December 2026

**Four detectors can look almost unchanged while the pairings move sharply.** On the minus HH scan, no detector single changed by more than 0.410% from first to middle using the two-value mean. Yet the share of the six coincidence bins that ran between the two outputs dropped from 50.525% to 6.704%. The plus scan moves the other way. The within-scan comparison was chosen after inspection. Matching both preparations at one stage position to within 2% on every single failed.

[Download the field atlas](field/Zero-Hour-Atlas.html) · [Download the optical laboratory](lab/Zero-Hour.html) · [Experimental audit](field/Audit.md) · [Pressure, frames and color](lab/Findings.md) · [Sources](SOURCES.md)

On GitHub use **Download raw file** on either HTML page and open the saved file in a browser. Both displays work offline. They are included so the observations can be inspected before downloading the original datasets.

## What the tests can distinguish

| Question | Record | Main limit |
|---|---|---|
| Do four counts identify the partners? | [Faleo detector scans](field/color/notes.md), [explicit witnesses](field/pairing.py) | Measured singles are close. Exact ties are constructed from the pair bins. Pooled across preparations the separation guarantee fails. |
| Can one channel go nearly dark? | [Water and salt](field/phase/README.md) | The 17th harmonic falls to 3.43% of the water reference at 0.8 M with the specified window. A processed intensity cannot separate phase from coherence by itself. |
| Can an excited sample retain a direction? | [Nine LiF scans](field/atomic/README.md) | A delayed control retains a smaller effect. Magnitude depends on the reference window. |
| Do all denser environments shorten the response? | [Gas records](lab/Findings.md), [independent background tests](field/adversary/notes.md) | The raw toluene endpoint direction repeats in all 20 comparisons. Anisole is mixed. Background and timing matter. |
| Does delayed emission establish a trapped photon? | [Ensembles and molecular films](field/storage/notes.md) | Multiple decay routes can change the detected signal. A layer-by-layer optical storage claim remains open. |
| Does spectral narrowing imply quantum squeezing? | [Quadrature and coincidence studies](field/quantum/notes.md) | The observables differ. A quantum noise claim requires a calibrated reference. |

### Keep the three levels separate

1. **Observed.** Published detector bins, histograms, processed spectra and workbooks have different data levels. Check the linked notes before treating a value as a photon count.
2. **Constructed.** Editing the four-detector tables to equalize incidence is a mathematical stress test. At K = 52,204 across all minus rows, the central versus edge guarantee survives a seven-row center and fails at nine rows. The [integer proof](https://github.com/dicipler-pixel/light-ledger-lean/pull/1) is reviewed separately. Overlapping coincidences limit event-level interpretations.
3. **Inferred.** A [finite Maxwell model](https://github.com/dicipler-pixel/maxwell-lean/tree/a8f6c1774abcf7b2b02c002c80a5c2ee141ec2e9/research/recovery) shows how a second preparation resolves some ambiguities. The [elemental comparisons](https://github.com/dicipler-pixel/elemental-peeling-lean/blob/dd385ed9df9d20f1631ededbd5cebef429a6dada/EXTENDED_WINDOWS.md) concern energy ratios. Neither assigns these measured delays to photons sitting in atomic shells.

For a discriminating experiment, independently change the optical boundary and the local material environment. Measure reflected and transmitted phase, the emitted field, energy balance and a separate material excitation proxy. Keep the prompt response, path-length control, delays and partner channels. The [proposed test](field/Audit.md#z6--what-would-change-the-verdict) retains the failure outcome.

## Reproduce from a fresh checkout

Use Bash, Python 3.12 and Node 24. Start inside this directory in a clean working copy. The scripts write derived files in place. Leave Python assertions enabled. No credentials are required.

    python -m pip install -r requirements.txt
    python fetch.py
    bash replay.sh

The downloader verifies 38 inputs totaling 446,123,021 bytes. An existing mismatched file stops that download. Resolve the mismatch in a separate fresh checkout. No code from the input archives runs. After fetching, the analyses run offline. A full run needs several hundred MB of additional working space and can take an hour or more on slower machines.

| Command after fetching | Scope |
|---|---|
| `python fetch.py --offline` | Check every input digest without network access. |
| `bash replay.sh field` | Re-extract ETH and LiF data, execute the field studies, regenerate the first display and check 27 products. Also uses the pressure ZIP from the lab folder. |
| `bash replay.sh lab` | Regenerate three sets of quantile bins from the 293 pressure files, run the independent rank sampler and optical comparisons, rebuild the second display and check 36 products. |
| `python check.py` | Check all 63 products against [the expected digests](expected.json). |

The 63 products are 57 derived CSVs, two HTML files, one JSON table and three arrays hashed as little-endian int16 in C order. Seeded sampling is conditional on recorded bins. It does not create new experiments. Partial sampling caches are refused by the full preparation step. To rerun analyses on already generated arrays, use `(cd lab && bash replay.sh)`, then `python check.py --group lab`. Never use cached outputs to claim fresh regeneration. Byte comparisons can vary by runtime, solver or platform. Investigate a mismatch before drawing a scientific conclusion.

The [laboratory protocol](lab/protocol.md) and individual plans record the order of exploratory decisions. The JavaScript checks exercise controls with a simulated document. They do not validate visual layout. AI tools assisted with literature search, scripts and mathematical review. Numerical receipts stand apart from the repository's Lean inventory.
