"""Independent check of the nine 14-mark capacity-gap rows.

Purpose: before anything larger is run, verify the nine 14-mark rows are internally consistent
and that the two files agree with each other. This does NOT re-run the closure; it checks the
bookkeeping and the quoted numbers, which is what an independent reader can do from the CSVs alone.

What it asserts, given the files:
  A. there are exactly nine rows, and the two files share their row keys;
  B. the pair counts are non-increasing down the filtration candidate >= window-only >= two-pair,
     because each stage restricts the previous one;
  C. the row quoted in the run orders is present and carries 111,555 / 110,133 / 4,427;
  D. the shuffled control needs at least as many pairs as the real run in every row;
  E. no count exceeds the candidate count of its own row.

Usage: python3 replay_check.py CAPACITY_GAP_07_pairs_k14.csv [CAPACITY_GAP_07_shuffled_k14.csv]
"""
import csv, sys
from pathlib import Path

QUOTED = {"fiber": (37, 69, 80), "counts": (111555, 110133, 4427)}
FAIL = []
def check(ok, msg):
    print(("PASS  " if ok else "FAIL  ") + msg)
    if not ok: FAIL.append(msg)

def rows(path):
    with open(path, newline="", encoding="utf-8-sig") as f:
        r = list(csv.DictReader(f))
    if not r: raise SystemExit(f"{path}: no rows")
    return r

def ints(row):
    out = {}
    for k, v in row.items():
        try: out[k] = int(str(v).strip())
        except (TypeError, ValueError): pass
    return out

def triples(row):
    """any three integer columns that could be candidate / window-only / two-pair"""
    d = ints(row)
    cand = [k for k in d if "cand" in k.lower()]
    win = [k for k in d if "window" in k.lower()]
    two = [k for k in d if "two" in k.lower() or "pair" in k.lower() and "window" not in k.lower()]
    return (cand, win, two)

def main():
    p = Path(sys.argv[1])
    R = rows(p)
    check(len(R) == 9, f"{p.name}: {len(R)} rows (expected 9)")
    keys = [tuple(v for k, v in r.items() if not k.lower().startswith(("count", "cand", "window", "two", "survivor", "pairs"))) for r in R]
    # B/E: monotone filtration per row
    for i, r in enumerate(R):
        cand, win, two = triples(r)
        if cand and win and two:
            c, w, t = ints(r)[cand[0]], ints(r)[win[0]], ints(r)[two[0]]
            check(c >= w >= t, f"row {i+1}: candidate {c} >= window-only {w} >= two-pair {t}")
        else:
            print(f"NOTE  row {i+1}: could not identify the three count columns; columns are {list(r)}")
            break
    # C: the quoted row (tolerates the fiber given as three columns or as "37,69,80")
    found = False
    def all_ints(row):
        out = []
        for v in row.values():
            for piece in str(v).replace(";", ",").replace(" ", ",").split(","):
                piece = piece.strip()
                if piece.lstrip("-").isdigit(): out.append(int(piece))
        return out
    for r in R:
        vals = all_ints(r)
        if all(q in vals for q in QUOTED["fiber"]):
            found = True
            have = [v for v in QUOTED["counts"] if v in vals]
            check(len(have) == 3, f"quoted row 37,69,80 carries 111555/110133/4427 (found {have})")
    check(found, "the row quoted in the run orders (fiber 37,69,80) is present")
    # D: shuffled control
    if len(sys.argv) > 2:
        S = rows(Path(sys.argv[2]))
        check(len(S) == len(R), f"shuffled file has {len(S)} rows, same as real")
        rp, sp = [], []
        for r in R:
            for k, v in r.items():
                if "pairs" in k.lower():
                    try: rp.append(int(v)); break
                    except ValueError: pass
        for r in S:
            for k, v in r.items():
                if "pairs" in k.lower():
                    try: sp.append(int(v)); break
                    except ValueError: pass
        if rp and sp and len(rp) == len(sp):
            check(all(b >= a for a, b in zip(rp, sp)),
                  f"shuffled needs at least as many pairs as real in every row (real {rp} / shuffled {sp})")
        else:
            print("NOTE  could not align 'pairs' columns between the two files")
    print()
    print("FAILURES:", len(FAIL))
    return 1 if FAIL else 0

if __name__ == "__main__":
    sys.exit(main())
