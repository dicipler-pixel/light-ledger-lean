"""Independent verification of the two Erdős 30 deliverables, written from scratch.

Nothing here imports the members' code. Every number is recomputed from the
OEIS b-files (fetched fresh by the caller) or from the members' CSVs, and the
Sidon predicate is re-implemented from the definition.
"""
import csv, json, math, sys
from fractions import Fraction
from pathlib import Path

HERE = Path(__file__).resolve().parent
DATA = HERE / "fetched"          # freshly fetched b-files (see fetch_data.sh)

def _pick(*cands):
    for c in cands:
        if c.exists():
            return c
    raise SystemExit(f"none of these exist: {cands}")

M1 = _pick(HERE / "A_upper_bounds", HERE / "m1")   # upper-bound certificates
M3 = _pick(HERE / "B_table_audit",  HERE / "m3")   # table audit
FAIL = []

def check(ok, msg):
    print(("PASS  " if ok else "FAIL  ") + msg)
    if not ok:
        FAIL.append(msg)

def isqrt(n): return math.isqrt(n)

def is_sidon(A):
    """Distinct pairwise positive differences (the definition, verbatim)."""
    seen = set()
    for i in range(len(A)):
        for j in range(i + 1, len(A)):
            d = A[j] - A[i]
            if d <= 0 or d in seen:
                return False
            seen.add(d)
    return len(seen) == len(A) * (len(A) - 1) // 2

def read_b(path):
    vals = {}
    for line in Path(path).read_text().replace("\r", "").splitlines():
        line = line.strip()
        if not line or line.startswith("#"):
            continue
        n, v = line.split()
        vals[int(n)] = int(v)
    return vals

# ---------------------------------------------------------------- 1. inputs
G = read_b(DATA / "A003022.txt")            # G(k) = optimal k-mark ruler length
flat = read_b(DATA / "A106683.txt")         # all optimal rulers, concatenated
a143824 = read_b(DATA / "A143824.txt")      # h(N)
a227590 = read_b(DATA / "A227590.txt")      # first N with h(N) >= k
check(sorted(G) == list(range(2, 29)), f"A003022 covers k=2..28 ({len(G)} values)")
check(max(flat) == 406, f"A106683 has 406 entries, i.e. sum of k=1..28 marks (got {max(flat)})")

# my own memory of the classical table, as a second source on the numbers
REMEMBERED = [0,1,3,6,11,17,25,34,44,55,72,85,106,127,151,177,199,216,246,
              283,333,356,372,425,480,492,553,585]
got = [0] + [G[k] for k in range(2, 29)]
check(got == REMEMBERED, "A003022 k=1..28 matches the classical OGR table independently")

# ------------------------------------------------------- 2. rulers are Sidon
pos, rulers = 1, {}
for k in range(1, 29):
    marks = [flat[pos + i] for i in range(k)]
    pos += k
    rulers[k] = marks
    check(is_sidon(marks), f"A106683 {k}-mark ruler is Sidon: {marks[:4]}...")
check(pos - 1 == 406, "A106683 parsed exactly to its last term")
for k in range(1, 29):
    check(max(rulers[k]) == (0 if k == 1 else G[k]),
          f"k={k}: ruler diameter {max(rulers[k])} equals tabulated G({k})")

# --------------------------------------------------- 3. h(N) from the table
def h_from_G(N):
    """h(N) = max{k : G(k) <= N-1}; valid for N <= 586 by the deletion argument."""
    k = 1
    for kk in range(1, 29):
        if (0 if kk == 1 else G[kk]) <= N - 1:
            k = kk
    return k

m3_rows = {int(r["N"]): int(r["h_N"]) for r in csv.DictReader(
    open(M3 / "results" / "h_values.csv", encoding="utf-8-sig"))}
check(len(m3_rows) == 586, f"m3 h_values.csv has {len(m3_rows)} rows")
bad = [N for N in range(1, 587) if m3_rows[N] != h_from_G(N)]
check(not bad, f"m3 h(N) equals max{{k : G(k)<=N-1}} for all N<=586 (bad: {bad[:5]})")

# A143824 is h(N) itself, from n=0
bad = [N for N in range(1, 587) if a143824[N] != m3_rows[N]]
check(not bad, f"m3 h(N) reproduces OEIS A143824 term by term (bad: {bad[:5]})")
check(a143824[0] == 0, "A143824(0)=0 as m3 states")

bad = [k for k in range(1, 29) if a227590[k] != (1 if k == 1 else G[k] + 1)]
check(not bad, f"m3 thresholds equal OEIS A227590 (bad: {bad[:5]})")

# --------------------------------- 4. h(N) by my own exhaustive search, N<=40
def h_bruteforce(N):
    best = 0
    def rec(start, A, diffs):
        nonlocal best
        if len(A) > best:
            best = len(A)
        # a Sidon set of size m in [start..N] can still add up to ... just recurse
        for x in range(start, N + 1):
            new = {x - a for a in A} | {a - x for a in A}
            if new & diffs:
                continue
            rec(x + 1, A + [x], diffs | new)
    rec(1, [], set())
    return best

small = {N: h_bruteforce(N) for N in range(1, 41)}
bad = [N for N in small if small[N] != m3_rows[N]]
check(not bad, f"exhaustive search agrees with the table for N<=40 (bad: {bad})")
print("     exhaustive h(N), N=1..40:", [small[N] for N in range(1, 41)])

# --------------------------------------------- 5. m1's upper certificates
rows = list(csv.DictReader(open(M1 / "uniform_c_certificates.csv", encoding="utf-8-sig")))
check(len(rows) == 112, f"m1 uniform certificates: {len(rows)} rows")
worst = {}
for r in rows:
    n, c, K, m, g = int(r["n"]), int(r["c"]), int(r["k"]), int(r["m"]), int(r["g"])
    K2 = isqrt(n) + c + 1
    g2 = m * K2 * K2 - (n + m - 1) * (K2 + m - 1)
    if not (K == K2 and g == g2 and g > 0 and m >= 1):
        check(False, f"certificate row n={n} c={c} does not verify")
        break
    # g(0) <= 0 and g(K) > 0 with m>0 forces g(j) > 0 for every j >= K
    assert -((n + m - 1) * (m - 1)) <= 0
    worst.setdefault(c, 0)
    worst[c] = max(worst[c], n)
else:
    check(True, f"all {len(rows)} rows: K=isqrt(n)+c+1 and g(n,m,K)>0 by integer arithmetic")
check(worst == {1: 6, 2: 21, 3: 62, 4: 218},
      f"the four sharp c-ranges cover exactly N<=6,21,62 and [196,218] (got {worst})")
covered = set()
for r in rows:
    if int(r["c"]) == 4 and int(r["n"]) >= 196:
        covered.add(int(r["n"]))
check(covered == set(range(196, 219)), f"c=4 rows cover 196..218 exactly ({len(covered)} rows)")

# sharpness witnesses: c-1 must fail somewhere in the same range
for (c, witness, size, dev) in [(1, [1,2], 2, 1), (2, [1,2,5,7], 4, 2),
                                (3, [1,2,5,10,16,23,33,35], 8, 3),
                                (4, [1,3,11,23,54,57,83,84,90,99,131,149,154,168,189,193,206,217], 18, 4)]:
    N = max(witness)
    check(is_sidon(witness), f"c={c} sharpness witness is Sidon ({size} marks, max {N})")
    check(len(witness) == size and len(witness) - isqrt(N) == dev,
          f"c={c} witness forces h({N})-isqrt({N}) = {dev}, so c-1 fails in range")

# the 54 exact values: upper from a certificate, lower from a ruler shifted by 1
exact = list(csv.DictReader(open(M1 / "exact_h_certificates.csv", encoding="utf-8-sig")))
check(len(exact) == 54, f"m1 exact_h_certificates.csv has {len(exact)} rows")
seen_n = set()
for r in exact:
    n, h = int(r["n"]), int(r["h"])
    method, m = r["method"], int(r["m"])
    if method == "ET":
        K = h + 1
        g = m * K * K - (n + m - 1) * (K + m - 1)
        if not g > 0:
            check(False, f"exact row n={n}: h<={h} not implied (g={g})")
            break
    else:
        # h marks <- (h+1) marks would need C(h+1,2) distinct differences, but [1,n]
        # holds only n-1 of them
        if not (h + 1) * h // 2 > n - 1:
            check(False, f"exact row n={n}: pair-count bound gives h>{h}")
            break
    w = [x + 1 for x in rulers[h]]
    if max(w) > n or not is_sidon(w):
        check(False, f"exact row n={n}: no valid {h}-element witness in [1,{n}]")
        break
    seen_n.add(n)
else:
    check(True, "all 54 exact values: upper bound holds and a valid witness exists")
check(len(seen_n) == 54, f"the 54 exact values are at 54 distinct N (got {len(seen_n)})")
bad = [n for n in seen_n if m3_rows[n] != next(int(r["h"]) for r in exact if int(r["n"]) == n)]
check(not bad, f"m1's exact values agree with m3's table at every shared N (bad: {bad[:5]})")

# ------------------------------- 6. the analytic relaxation, recomputed
def U(N):
    best = 1
    for k in range(1, N + 1):
        if k * (k - 1) // 2 > N - 1:
            break
        t = k * k - N - k + 2
        if t <= 0 or t * t <= 4 * (N - 1) * (k - 1):
            best = k
    return best

pref = {}
for N in range(1, 3360):
    slack = U(N) - isqrt(N)
    for c in range(9):
        if slack <= c and c not in pref:
            pref[c] = N - 1  # last N with slack <= c, updated below
for c in range(9):
    M = 0
    for N in range(1, 3360):
        if U(N) - isqrt(N) <= c:
            M = N
        else:
            break
    pref[c] = M
check([pref[c] for c in range(9)] == [1, 6, 21, 62, 193, 480, 1019, 1930, 3357],
      f"prefix endpoints recomputed: {[pref[c] for c in range(9)]}")
check(U(63) == 11 and U(63) - isqrt(63) == 4,
      f"the relaxation is the reason c=3 stops at 63: U(63)={U(63)}, slack {U(63)-isqrt(63)} > 3")
check(U(219) - isqrt(219) == 5, f"c=4 stops after 218: U(219)-isqrt(219) = {U(219)-isqrt(219)}")

# ------------------------------------ 7. records, maximum, and D(N)
E = {N: (m3_rows[N], N) for N in range(1, 587)}
# exact integer comparison of k-sqrt(N) vs k'-sqrt(N')
def cmpE(a, b):
    (ka, Na), (kb, Nb) = a, b
    if Na < Nb:
        return -cmpE(b, a)
    if Na == Nb:
        return (ka > kb) - (ka < kb)
    d = ka - kb                      # >= 0 along the table
    c = Na - Nb - d * d              # sign of 2d sqrt(Nb) - c decides
    if d == 0:
        return -1 if Na > Nb else 0
    if c <= 0:
        return 1
    lhs = 4 * d * d * Nb
    return 1 if lhs > c * c else (-1 if lhs < c * c else 0)

best = 1
for N in range(2, 587):
    if cmpE((m3_rows[N], N), (m3_rows[best], best)) > 0:
        best = N
check(best == 493, f"the maximiser of h(N)-sqrt(N) on N<=586 is {best}")
check(m3_rows[493] == 26, f"h(493) = {m3_rows[493]}")
check(23 ** 2 > 493 and 22 ** 2 < 493, "3 < 26-sqrt(493) < 4 by integer squaring")

D = {N: m3_rows[N] - isqrt(N) for N in range(1, 587)}
first4 = min(N for N in range(1, 587) if D[N] == 4)
check(first4 == 217, f"first N with D(N)=4 is {first4}")
check(max(D.values()) == 4, f"max D(N) = {max(D.values())}")
from collections import Counter
cnt = Counter(D.values())
check([cnt[i] for i in range(5)] == [1, 11, 97, 347, 130], f"D distribution {[cnt[i] for i in range(5)]}")
sites = [N for N in range(1, 587) if D[N] == 4]
runs, start = [], sites[0]
for a, b in zip(sites, sites[1:] + [None]):
    if b != a + 1:
        runs.append((start, a)); start = b
check([list(r) for r in runs] == [[217,224],[247,255],[284,288],[357,360],[373,399],
                                  [426,440],[481,483],[493,528],[554,575],[586,586]],
      f"D=4 sites: {runs}")
# E(N) >= 0 and E(N) < N^(1/4) for every N in range, by integer squaring
bad = [N for N in range(1, 587) if m3_rows[N] ** 2 < N]
check(not bad, f"h(N) >= sqrt(N) fails at {bad[:5]}")
# exact test for k - sqrt(N) < N^(1/4): use B^2 < D0^2*N with B, D0 as m3 states, recomputed here
def quartic_ok(N):
    k = m3_rows[N]
    B = k**4 + 6*k*k*N + N*N - N
    D0 = 4*k*(k*k + N)
    if B <= 0:
        return True
    return B*B < D0*D0*N
bad = [N for N in range(1, 587) if not quartic_ok(N)]
check(not bad, f"h(N)-sqrt(N) < N^(1/4) fails at {bad[:5]}")

print()
print("FAILURES:", len(FAIL))
sys.exit(1 if FAIL else 0)
