#!/usr/bin/env python3
"""Exact quantitative audit of tabulated h(N), N=1..586.

No floating point is used. The non-integer quantities k-sqrt(N) are
represented symbolically in CSV output and compared by integer tests.
The minimality of G(k) is INPUT from OEIS A003022, not proved here.
"""
from pathlib import Path
from math import isqrt
from fractions import Fraction
import csv
import hashlib
import json
from collections import Counter

ROOT = Path(__file__).resolve().parent
DATA = ROOT / "data"
OUT = ROOT / "results"
OUT.mkdir(exist_ok=True)


def read_indexed(path):
    rows = {}
    for raw in path.read_text().splitlines():
        raw = raw.strip()
        if not raw or raw.startswith("#"):
            continue
        fields = raw.split()
        assert len(fields) == 2, (path, raw)
        index, value = map(int, fields)
        assert index not in rows
        rows[index] = value
    return rows


def sign(x):
    return (x > 0) - (x < 0)


# G(k) = minimum diameter of a k-mark Golomb ruler.
g_oeis = read_indexed(DATA / "A003022-b003022.txt")
assert sorted(g_oeis) == list(range(2, 29))
G = {1: 0, **g_oeis}

# Check the explicit rulers in A106683. This certifies G(k) <= table value.
flat = read_indexed(DATA / "A106683-b106683.txt")
assert sorted(flat) == list(range(1, 407))
pos = 1
rulers = {}
for k in range(1, 29):
    rulers[k] = [flat[pos+j] for j in range(k)]
    pos += k
assert pos == 407

with (OUT / "witness_checks.csv").open("w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["k", "diameter", "A003022_G_k", "pairs", "distinct_differences", "valid"])
    for k, marks in rulers.items():
        assert marks == sorted(set(marks)) and marks[0] == 0
        differences = [marks[j] - marks[i] for i in range(k) for j in range(i+1, k)]
        valid = len(set(differences)) == len(differences) and marks[-1] == G[k]
        assert valid, (k, marks)
        w.writerow([k, marks[-1], G[k], len(differences), len(set(differences)), int(valid)])

with (OUT / "witnesses.txt").open("w") as f:
    f.write("Validated normalized Sidon sets from OEIS A106683; add 1 to lie in {1,...,G(k)+1}.\n")
    for k, marks in rulers.items():
        f.write(f"k={k} G={G[k]}: " + " ".join(map(str, marks)) + "\n")

# A k-subset of {1,...,N}, normalized by subtracting its least element, is
# a k-mark ruler of diameter <= N-1; conversely translate a ruler by +1.
# With G(k) tabulated only through k=28, this determines h through N=586.
NMAX = G[28] + 1
assert NMAX == 586
h = {}
for N in range(1, NMAX + 1):
    h[N] = max(k for k in G if G[k] <= N-1)
assert all(h[N] <= h[N+1] for N in range(1, NMAX))

# Reproduce, rather than consume, A143824 and A227590.
a143824 = read_indexed(DATA / "A143824-b143824.txt")
assert sorted(a143824) == list(range(0, NMAX+1))
for N in range(1, NMAX+1):
    assert a143824[N] == h[N], (N, a143824[N], h[N])
assert a143824[0] == 0

a227590 = read_indexed(DATA / "A227590-b227590.txt")
assert a227590[1] == 1
for k in range(2, 29):
    assert a227590[k] == G[k] + 1


def cmp_delta(N, M):
    """Return sign((h(N)-sqrt(N))-(h(M)-sqrt(M))) for N>M.

    Put a=h(N)-h(M)>=0. Compare a+sqrt(M) with sqrt(N). After
    squaring, with c=N-M-a^2, its sign is sign(2*a*sqrt(M)-c).
    If c<=0 this is positive. If c>0, compare 4*a^2*M with c^2.
    Only integer arithmetic is used. Equality is handled exactly.
    """
    assert N > M >= 1
    a = h[N] - h[M]
    assert a >= 0
    c = N - M - a*a
    if c <= 0:
        return 1
    return sign(4*a*a*M - c*c)


# A close comparison at N=493 and N=586 has exact margin 33 below.
assert cmp_delta(2, 1) > 0
assert cmp_delta(3, 2) < 0
assert 89*89 - 16*493 == 33

records = [1]
for N in range(2, NMAX+1):
    if cmp_delta(N, records[-1]) > 0:
        records.append(N)

max_delta_N = records[-1]
def compare_any(N, M):
    if N == M:
        return 0
    if N > M:
        return cmp_delta(N, M)
    return -cmp_delta(M, N)
assert all(compare_any(max_delta_N, N) > 0
           for N in range(1, NMAX+1) if N != max_delta_N)
assert max_delta_N == 493

# Independent certified cross-check using rational sqrt brackets only.
# q/s <= sqrt(N) < (q+1)/s for q=isqrt(N*s^2). All record margins
# and the global maximum are separated already at s=10^6. No approximation
# decides a comparison: lower(delta(N)) > upper(delta(M)) is a proof.
def delta_interval(N, scale=10**6):
    lo = Fraction(isqrt(N*scale*scale), scale)
    hi = Fraction(isqrt(N*scale*scale)+1, scale)
    return h[N]-hi, h[N]-lo
for previous, current in zip(records, records[1:]):
    assert delta_interval(current)[0] > delta_interval(previous)[1]
for N in range(1, NMAX+1):
    if N != max_delta_N:
        assert delta_interval(max_delta_N)[0] > delta_interval(N)[1]

floor_deviation = {N: h[N] - isqrt(N) for N in h}
max_floor_deviation = max(floor_deviation.values())
max_floor_sites = [N for N in h if floor_deviation[N] == max_floor_deviation]
assert max_floor_deviation == 4

floor_records = []
best = -1
for N in range(1, NMAX+1):
    if floor_deviation[N] > best:
        best = floor_deviation[N]
        floor_records.append(N)
assert floor_records == [1, 2, 7, 35, 217]

# Exact sign and bounds on E(N)=h(N)-sqrt(N).
for N in h:
    # E>=0, with equality exactly when h(N)^2=N.
    assert h[N]*h[N] >= N
    if N >= 2:
        assert h[N]*h[N] > N

    # E<4. If h<=4 this is immediate since sqrt(N)>=1; otherwise square
    # the equivalent positive inequality h-4<sqrt(N).
    if h[N] > 4:
        assert (h[N]-4)**2 < N

    # E<N^(1/4). Since E>=0 this is E^4<N. Expanding
    # (h-sqrt(N))^4 and isolating the surd gives B < D*sqrt(N), where
    # B=h^4+6h^2N+N^2-N>0 and D=4h(h^2+N)>0. Square once more.
    k = h[N]
    B = k**4 + 6*k*k*N + N*N - N
    D = 4*k*(k*k+N)
    assert B > 0 and D > 0
    assert B*B < D*D*N, N

# The global maximum is strictly between 3 and 4.
assert h[493] == 26 and 23*23 > 493 and 22*22 < 493
# E(493)>E(586): sqrt(586)-sqrt(493)>2 iff 89^2>16*493.
assert 89*89 > 16*493

with (OUT / "h_values.csv").open("w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["N", "h_N", "floor_sqrt_N", "h_minus_floor_sqrt", "h_minus_sqrt_exact", "delta_sign"])
    for N in range(1, NMAX+1):
        w.writerow([N, h[N], isqrt(N), floor_deviation[N], f"{h[N]}-sqrt({N})", sign(h[N]*h[N]-N)])

with (OUT / "sqrt_record_maxima.csv").open("w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["record_index", "N", "h_N", "h_minus_sqrt_exact", "h_minus_floor_sqrt"])
    for i, N in enumerate(records, 1):
        w.writerow([i, N, h[N], f"{h[N]}-sqrt({N})", floor_deviation[N]])

with (OUT / "thresholds.csv").open("w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["k", "G_k_tabulated", "first_N_with_h_at_least_k", "h_at_first_N", "h_minus_floor_sqrt", "h_minus_sqrt_exact"])
    for k in range(1, 29):
        N = G[k]+1
        w.writerow([k, G[k], N, h[N], floor_deviation[N], f"{h[N]}-sqrt({N})"])

# Compress all sites of the maximum integer deviation into intervals.
intervals = []
start = previous = max_floor_sites[0]
for N in max_floor_sites[1:]:
    if N != previous+1:
        intervals.append((start, previous))
        start = N
    previous = N
intervals.append((start, previous))

summary = {
    "range": [1, NMAX],
    "rows_reproduced_from_A143824": NMAX+1,
    "validated_Sidon_witnesses": len(rulers),
    "sqrt_record_sites": records,
    "sqrt_record_values": {str(N): f"{h[N]}-sqrt({N})" for N in records},
    "global_max_h_minus_sqrt": {"N": max_delta_N, "value": f"{h[max_delta_N]}-sqrt({max_delta_N})"},
    "global_min_h_minus_sqrt": {"N": 1, "value": "0"},
    "floor_deviation_minimum": min(floor_deviation.values()),
    "floor_deviation_maximum": max_floor_deviation,
    "floor_deviation_counts": dict(sorted(Counter(floor_deviation.values()).items())),
    "floor_record_sites_and_values": {str(N): floor_deviation[N] for N in floor_records},
    "independent_rational_interval_checks": "all record steps and all 585 global-max comparisons separated with denominator 10^6",
    "maximum_floor_deviation_intervals": intervals,
    "range_bounds_verified": "0 <= h(N)-sqrt(N) < 4 and h(N)-sqrt(N) < N^(1/4), all 1<=N<=586",
    "near_tie_exact_margin": "89^2-16*493=33, proving E(493)>E(586)",
    "input_sha256": {p.name: hashlib.sha256(p.read_bytes()).hexdigest() for p in sorted(DATA.glob('*.txt'))},
}
(OUT / "summary.json").write_text(json.dumps(summary, indent=2) + "\n")

print(json.dumps(summary, indent=2))
print("All assertions passed; no floating point used.")
