# The cyclic model: exact maxima in `Z_v`, `v ≤ 100`

**COMPUTATION**, and deliberately *not* about the interval problem. With the directed-difference
definition (every nonzero residue at most once as `a−b`, `a ≠ b`), let `m(v)` be the largest size of
a modular Sidon set in `Z_v` and `b(v) = max{k : k(k−1) ≤ v−1}` the counting bound. Then
`m(v) = b(v)` for every `v ≤ 100` except 33 moduli, where `m(v) = b(v) − 1`:

`22; 32–34; 43–47; 58–62; 74–79; 81–84; 92–100`.

Direction of transfer, in the only direction that holds: a modular witness on `0,…,v−1` is also an
integer Sidon set, so `h(v) ≥ m(v)` — a weak lower bound; a cyclic maximum says nothing about `h`.

Why it is here: Singer and Bose–Chowla are cyclic constructions, so an exact cyclic table is the
honest baseline for them, and it keeps the two notions of Sidon apart.

Independent check: I enumerated every subset for `v ≤ 24` from the definition and matched the table
exactly (including `v = 22`, where size 5 is impossible), rechecked all 100 witnesses, and confirmed
the 33 exception moduli are exactly the `v ≤ 100` with `b(v) ≠ m(v)`.

```sh
g++ -O3 -std=c++17 modular_sidon.cpp -o modular_sidon && ./modular_sidon 100 > modular_1_100.csv
python3 verify.py modular_1_100.csv --powerset-max 16 --decision-max 47
```

The binary is not shipped; the source and the table are.
