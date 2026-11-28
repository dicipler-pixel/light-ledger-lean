# The third family: Ruzsa's CRT construction, p ≤ 499, exactly minimised

**COMPUTATION**, construction side only. Ruzsa's construction with prime modulus `p` and primitive
root `g` builds `p−1` residues in `Z_{p(p−1)}` from the CRT conditions `a_i ≡ i (mod p−1)`,
`a_i ≡ g^i (mod p)`. For **every odd prime `3 ≤ p ≤ 499`** this minimises the integer interval over
every primitive root, every unit rescaling `u` with `gcd(u, p(p−1)) = 1`, every translation and every
cyclic cut — the exact minimum, not a sample: `N = p(p−1) − (largest circular gap) + 1`, minimised
over all `u`.

Best in the family: **`p = 397`, 396 marks, `N = 151,833`**, so

$$h(151833) \ge 396, \qquad h(151833) - \lfloor\sqrt{151833}\rfloor \ge 396 - 389 = 7 .$$

The deviation `h(N) − ⌊√N⌋` reaches 7 twice (p = 397, 479) and never 8 within this family and range.

**It is not a record, and the report says so.** [`../`](../README.md) is Singer and Bose–Chowla;
[`../../G_excess`](../../G_excess/README.md) scans the *best published* rulers, which already certify
excess 10 at `N = 80,637` and 17 at `N = 4,118,064`. So at comparable `N` the Ruzsa family is behind,
which is the measured version of a known expectation. What this adds is a complete decision over one
family rather than a sample of it, and `h(151833)` itself is *not* computed — only the lower bound.

## What I checked

I rebuilt the construction and the minimisation from scratch and compared with `results/ruzsa_all_p499.csv`
for `p = 5, 7, 11, 13`: identical `N`, identical winning primitive root, identical winning unit and
identical max gap (10 / 21 / 79 / 113), with the modular Sidon property verified on each. I also
checked the best row directly: 396 marks in `[1, 151833]` with `max = N` and all differences
distinct, and `⌊√151833⌋ = 389`.

```sh
python3 ruzsa.py --p-min 3 --p-max 499        # the family, smaller range for a quick look
python3 verify_results.py results/ruzsa_all_p499.csv
```

`certificates/p397.txt` is the best row's witness; `ruzsa_parallel.cpp` and `ruzsa_independent.cpp`
are the two C++ implementations the report used.
