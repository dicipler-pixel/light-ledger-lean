"""The certified excess records, checked from the definition and re-scanned.

Two independent things, neither using the member's code:

 1. every ruler in results/record_witnesses.txt is a Sidon ruler of its stated
    size and diameter -- so each gives h(L+1) >= k outright;
 2. L_k rebuilt from the published metadata (shortest line per order) plus
    A003022 for k <= 28, then the integer scan over 1..max(L_k+1) re-run with
    math.isqrt, and compared with results/excess_records.csv.

Needs data/ from ./fetch_data.sh (~22 MB of zips, not vendored).
"""
import csv, math, re, sys, zipfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
DATA = HERE / "data"
RES = HERE / "results"
FAIL = 0
def check(ok, msg):
    global FAIL
    print(("PASS  " if ok else "FAIL  ") + msg)
    if not ok: FAIL += 1

def is_sidon(A):
    seen = set()
    for i in range(len(A)):
        for j in range(i + 1, len(A)):
            d = A[j] - A[i]
            if d <= 0 or d in seen: return False
            seen.add(d)
    return len(seen) == len(A) * (len(A) - 1) // 2

# ---------------------------------------------------------- 1. the witnesses
rows = []
for line in (RES / "record_witnesses.txt").read_text().splitlines():
    m = re.match(r"^(\d+)\s+(\d+):\s*(.*)$", line.strip())
    if not m: continue
    k, L = int(m.group(1)), int(m.group(2))
    marks = [int(x) for x in m.group(3).split()]
    rows.append((k, L, marks))
check(len(rows) == 168, f"{len(rows)} rulers in record_witnesses.txt")
bad = [(k, L) for (k, L, mk) in rows
       if not (len(mk) == k and len(set(mk)) == k and min(mk) == 0
               and max(mk) == L and is_sidon(mk))]
check(not bad, f"all {len(rows)} rulers are Sidon with the stated size and diameter (bad: {bad[:3]})")
check(any(k == 2046 and L == 4118063 for (k, L, _) in rows),
      "the largest record's ruler is present: 2046 marks, diameter 4118063")

# ------------------------------------------------------------- 2. the scan
if not DATA.exists():
    print("SKIP  data/ absent: run ./fetch_data.sh for the rescan")
else:
    best = {}
    for z in sorted(DATA.glob("golomb-all-*.zip")):
        with zipfile.ZipFile(z) as f:
            name = f.namelist()[0]
            for line in f.read(name).decode().splitlines():
                p = line.split()
                if len(p) < 2: continue
                k, L = int(p[0]), int(p[1])
                best[k] = min(best.get(k, 10**18), L)
    tab = {}
    for line in (DATA / "b003022.txt").read_text().splitlines():
        if line.startswith("#") or not line.strip(): continue
        k, v = line.split(); tab[int(k)] = int(v)
    for k, v in tab.items():
        best[k] = min(best.get(k, 10**18), v)
    best[1] = 0          # a one-mark ruler has length 0: h(1) = 1 at N = 1
    check(min(best) <= 5 and max(best) == 3999,
          f"metadata covers orders {min(best)}..{max(best)} ({len(best)} orders)")
    ev = sorted((L + 1, k) for k, L in best.items())
    Nmax = ev[-1][0]
    check(Nmax == 15875645, f"the scan range ends at N = {Nmax}")
    recs, maxk, i, best_d = [], 0, 0, -1
    for N in range(1, Nmax + 1):
        while i < len(ev) and ev[i][0] <= N:
            if ev[i][1] > maxk: maxk = ev[i][1]
            i += 1
        d = maxk - math.isqrt(N)
        if d > best_d:
            best_d = d; recs.append((d, N, maxk))
    got = {int(r["d"]): (int(r["first_N"]), int(r["k"]))
           for r in csv.DictReader((RES / "excess_records.csv").open(encoding="utf-8-sig"))}
    mine = {d: (N, k) for (d, N, k) in recs}
    mism = {d: (mine.get(d), got.get(d)) for d in set(mine) | set(got) if mine.get(d) != got.get(d)}
    check(not mism, f"the record list recomputes exactly ({len(got)} rows; mismatches: {mism})")
    check(mine.get(17) == (4118064, 2046),
          f"floor-excess 17 first at N = {mine.get(17)}")

# ------------------------------------------------------- 3. the arithmetic
check(math.isqrt(624) == 24 and 24**2 <= 624 < 25**2, "isqrt(624) = 24")
check(2029**2 <= 4118064 < 2030**2, "2029^2 <= 4118064 < 2030^2, so floor-excess is 2046-2029 = 17")
check(2046 - math.isqrt(4118064) == 17, "h(4118064) - isqrt >= 17")
print()
print("FAILURES:", FAIL)
sys.exit(1 if FAIL else 0)
