# m=6 floor and diameter inversion — replay bundle

Two independent artifacts. Each has its real certificate data, not merely a printed
constant. Upload is a fast-forward commit on the existing `handoff/erdos30` branch.

## 1. Whole-class lower bound at $m=6$

- `m6_certificate/proof.md` — normalisation, tail, simplex, interval and sequence-cover proof.
- `m6_certificate/certificate.json` — 23 rational multiplier sequences, ending with
  alternating tails.
- `m6_certificate/verify_certificate.py` — recomputes every convolution, all 46 exact
  endpoint simplex minima, exact interval overlap and the tail $\tau\ge1000$.
- `m6_certificate/verification.txt` — the recorded verifier output.

Run:

```bash
cd results/delivery/m6_certificate
python3 verify_certificate.py
```

Expected final lines include `ALL 23 RECORDS PASS; EXACT COVER [0,1000] AND TAIL PASS`
and `ab >= 9/10`. This is a **proved lower bound** for all eligible $m=6$ systems,
every $L\ge1$, arbitrary finite R and arbitrary admissible real boundary vectors—not
a claimed exact infimum.

## 2. Diameter inversion

- `diameter_certificate/certificate_data.json` — the original $m=64,L=4,R=8$ data;
  SHA-256 `af8be4bd6313b7ba9f54610b0f32cdd88dacc46597ddb6a631fe4e53aea7cc78`.
- `diameter_certificate/replay_diameter.py` — verifies every covering inequality,
  reconstructs `eta`, calculates a,b, checks $k=85,\ldots,6000$, and checks the tail
  with square-rational bounds.
- `diameter_certificate/proof_and_conversion.md` — the exact concave inversion and
  the $h(N)$ conversion.

Run:

```bash
cd results/delivery/diameter_certificate
python3 replay_diameter.py
```

Expected final lines:
```text
k=85..6000: every admissible integer H certificate passes
tail k=4001,4096,5000,6000: F* - F(H) <=4000/(k sqrt(k-1)) exactly
and 4000/(k sqrt(k-1)) <= ab(k-1): True
RESULT: certificate and exact inversion replay PASS; threshold starts at k=85
```

The diameter coefficient has full rational enclosure
$1885842/1000000<2\sqrt{ab}<1885843/1000000$ for the checked data. Its implied leading
coefficient for the comparable $h(N)$ normalisation is $\gamma/2$. Compare with COT
at pointwise small $k$ where applicable; keep each threshold explicit. The script uses
floating point **only** to propose H grid candidate points; every admitted candidate,
covering inequality, coefficient comparison and tail remainder is checked with exact
rational arithmetic.
