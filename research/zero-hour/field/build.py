import json, csv
from pathlib import Path

cards = []


def add(i, *a):
    cards.append(
        [
            [
                "Who paired?",
                "Where did it wait?",
                "What changed nearby?",
                "What was lost?",
            ][i],
            *a,
        ]
    )


add(
    0,
    "Austria · Replayed · 2026",
    "Four counters and six pairs",
    "Vary the optical delay. All six minus scans show a large fall in crossing share near the middle. In the plus scans the response depends strongly on the analyzer setting.",
    "https://zenodo.org/records/18833943",
)
add(
    0,
    "Austria · Published images replayed · Dec 2026",
    "Change which photon measurement goes with an electron",
    "In the position comparison, a matched pattern exceeded the mixed-basis control in 19 of 24 pixel checks. All five misses excluded the strongest low frequencies. The authors used a separate entanglement witness.",
    "https://doi.org/10.1038/s41567-026-03506-x",
)
add(
    0,
    "Germany · Paper · Dec 2026",
    "Electron path and photon polarization",
    "A second group used tomography. Measurements on joint states address a question single-channel intensity cannot settle.",
    "https://doi.org/10.1038/s41567-026-03508-9",
)
add(
    0,
    "Germany and France · Paper · Nov 2026",
    "A vacancy in a krypton cluster",
    "Coincidences of up to four electrons and one UV photon reveal where the decay route changes. Early intra-atomic steps largely persist. Later channels can transfer energy or charge to neighbors. Event records are available on request.",
    "https://doi.org/10.1103/9533-wm2s",
)
add(
    2,
    "United States · Replayed · 2025 deposit",
    "Probe a lithium core excitation from two directions",
    "Nine of nine LiF scans show stronger absorption with parallel polarization near 62.5 eV. Median paired difference 41.56 mOD. A late control retained 5.29 mOD, so the size depends on the timing reference.",
    "https://doi.org/10.5281/zenodo.14783448",
)
add(
    2,
    "Switzerland · Figure data replayed · Dec 2026",
    "Turn down one harmonic with salt",
    "H17 nearly disappears. At higher concentrations the signal returns. A low-concentration quadratic extrapolation dramatically overshoots the high-concentration measurements.",
    "https://doi.org/10.1038/s41586-026-11387-6",
)
add(
    2,
    "Germany · Replayed · 2024",
    "Same molecule, different substrate underneath",
    "Bare silver versus two sodium chloride layers shifts a broad emission peak by about 21 meV. The largest single pixel failed as a peak measure. The current metadata also conflict.",
    "https://doi.org/10.1038/s41467-024-53707-2",
)
add(
    2,
    "Germany · Replayed · 2020 deposit",
    "Change nitrogen pressure",
    "The toluene timing width shrank in all 20 comparisons. A background control reduced the median change from about 16 to 9 ns. The much smaller anisole sign reversed.",
    "https://doi.org/10.5281/zenodo.3980951",
)
add(
    1,
    "France · Replayed · 2026",
    "Rotate the detector or measure the whole cloud",
    "Cold-atom brightness ordering reversed in selected windows on May 16 but held on May 15. Directional light and total excited population are distinct measurements.",
    "https://doi.org/10.5281/zenodo.17672297",
)
add(
    1,
    "France · Paper · 2026",
    "Look at light and matter separately",
    "Spatial excited-state population and emitted light were measured in a cold ensemble. This is an experimental template for the second reading.",
    "https://pubmed.ncbi.nlm.nih.gov/41759149/",
)
add(
    1,
    "Canada · Paper · 2026",
    "Read out an engineered optical memory",
    "An erbium crystal can return a deliberately written excitation. Retrieval efficiency, delay and noise can be measured separately. This is evidence under a specific preparation.",
    "https://doi.org/10.1103/6rns-8wj3",
)
add(
    1,
    "Japan · Research announcement · 2026",
    "Separate an atom array into optical channels",
    "Osaka and NICT report a ten-channel neutral-atom interface. Addressing the emitter can make the source of a signal testable.",
    "https://www.nict.go.jp/en/press/2026/09/09-1.html",
)
add(
    1,
    "China · Theory · 2026",
    "A giant atom in a waveguide",
    "Two controls change coupling and field weight in a model with destructive interference. This suggests a test on an engineered emitter. Natural shells are outside that derivation.",
    "https://doi.org/10.1103/8mrx-82gp",
)
add(
    3,
    "Germany · Analyzer traces replayed",
    "What optical squeezing requires",
    "At 20–40 MHz two quadrature readings were about −6.00 and +18.93 dB relative to vacuum. A wider high-frequency window failed the dark-noise control. Shorter decay time alone gives no quadrature measurement.",
    "https://doi.org/10.5281/zenodo.15040029",
)
add(
    3,
    "China · Paper · 2026",
    "Collective spin and thirty beam channels",
    "Polarization squeezing in atomic vapor is measured against a noise reference. A spectrum compressed in width would answer another question.",
    "https://doi.org/10.1038/s41377-026-02428-w",
)
add(
    3,
    "United States · Los Alamos · Paper · 2025",
    "Does the shortest path end at the same gray?",
    "The initial and final grays differed significantly but the aggregate effect was tiny. Response bias prevented a decisive inference of distinct paths. This is a perceptual metric experiment.",
    "https://doi.org/10.1111/cgf.70136",
)
add(
    3,
    "Canada · Computed data · 2026",
    "Same color under one light source",
    "Metamer mismatch bodies describe possible color responses when illumination changes. These are computed color constraints, separate from optical storage measurements.",
    "https://zenodo.org/records/22683533",
)
add(
    3,
    "France · Spectral export replayed",
    "Two bands can conceal 78 channels",
    "Three pairs of frames agree on both band totals. In one pair 67 of 78 channels differ. The recorded values are underdispersed relative to an independent photon allocation. Noise remains a possible cause.",
    "https://zenodo.org/records/7938744",
)
add(
    0,
    "Brazil · Paper · 2025",
    "Conditional momentum and polarization",
    "An entangled-photon experiment connects momentum transfer with a separate polarization measurement. This is another reason to retain the pairing of channels.",
    "https://doi.org/10.1103/q93f-b32w",
)
add(
    1,
    "Integrated photonics · Paper · 2026",
    "Test retrieval rather than a tail",
    "A rare-earth microcavity experiment reports 69.8% efficiency for telecom-heralded single photons. A write and read protocol supplies the missing test of recoverability.",
    "https://doi.org/10.1038/s41566-026-01845-y",
)
add(
    3,
    "Jeromie Beasley · Calculated thresholds",
    "The elemental ladder",
    "Eight of 5,714 adjacent ratios cross the disk boundary in the mixed-grade archive. Multiple nearby boundaries pick exactly those same steps. A spectral phase cannot be inferred from a ratio of ionization energies.",
    "https://doi.org/10.5281/zenodo.23340757",
)
add(
    3,
    "Jeromie Beasley · Ideal dielectric model",
    "When does one extra reading suffice?",
    "For at most K distinct relaxation times, use K−1 paired readings of recovery and rapid-charge decay. One later steady-charge decay reading identifies the aggregate distribution in exact arithmetic. The extension has a written proof.",
    "https://github.com/dicipler-pixel/maxwell-lean/tree/94fe3cd",
)
a = Path("atlas.template").read_text()
data = json.load(open("doors.json"))["data"]
assert len(data) == 12 and all(len(x) == 99 for x in data.values())
s = list(csv.DictReader(open("phase/bands.csv")))
for h, expected in [(15, 93.15), (17, 3.43), (19, 30.14)]:
    (x,) = [
        r
        for r in s
        if int(r["harmonic"]) == h
        and float(r["halfwidth"]) == 0.4
        and float(r["M"]) == 0.8
    ]
    assert round(100 * float(x["vsWater"]), 2) == expected
vals = {
    (float(r["M"]), int(r["harmonic"])): float(r["vsWater"])
    for r in s
    if float(r["halfwidth"]) == 0.4
}
salt = [
    [m] + [vals[m, h] for h in (15, 17, 19)] for m in sorted(set(k[0] for k in vals))
]
assert len(salt) == 13 and salt[5][0] == 0.8
a = a.replace("__SALT__", json.dumps(salt))
Path("Zero-Hour-Atlas.html").write_text(
    a.replace(
        "__DATA__", json.dumps(data, ensure_ascii=False, separators=(",", ":"))
    ).replace("__PAPERS__", json.dumps(cards, ensure_ascii=False))
)
print(len(cards), "entries")
