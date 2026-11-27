#!/usr/bin/env python3
"""Exact integer-count checks behind One Tree, Every Shape v2, eye 7.

Adapted from page/data.py and records/what-bends/prime_cov.py. NumPy only
performs Boolean sieving/counting; every count is converted to a Python int.
All comparisons with the singular-series model use cross multiplication.
"""
from collections import defaultdict
from fractions import Fraction
from pathlib import Path
import json
import math
import numpy as np

GAPS = list(range(2, 62, 2)) + [210, 2310]
CUTOFFS = [1_000_000, 5_000_000, 50_000_000]
ARTIFACT_DATA = Path("../../../.scratch/atlas/One_Tree_Every_Shape_v2_rebuild/page/data.json")


def factor_distinct(n):
    ans = []
    d = 2
    while d * d <= n:
        if n % d == 0:
            ans.append(d)
            while n % d == 0:
                n //= d
        d += 1
    if n > 1:
        ans.append(n)
    return ans


def odd_kernel(h):
    while h % 2 == 0:
        h //= 2
    return math.prod(factor_distinct(h))


def singular_series(h):
    """The exact local pair-count ratio against gap 2 for even h."""
    assert h % 2 == 0
    ans = Fraction(1)
    for p in factor_distinct(h):
        if p > 2:
            ans *= Fraction(p - 1, p - 2)
    return ans


def sieve(limit):
    s = np.ones(limit + 1, dtype=bool)
    s[:2] = False
    for p in range(2, math.isqrt(limit) + 1):
        if s[p]:
            s[p*p::p] = False
    return s


def ratio_lt(a, b, c, d):
    """Exact a/b < c/d for positive denominators."""
    assert b > 0 and d > 0
    return a*d < c*b


def fmtq(x):
    """Decimal display only; never used in a decision."""
    return f"{float(x):.9f}"


def main():
    s = sieve(max(CUTOFFS) + max(GAPS))
    result = {"gaps": GAPS, "cutoffs": {}, "singular_series": {}}
    for h in GAPS:
        q = singular_series(h)
        result["singular_series"][str(h)] = [q.numerator, q.denominator]

    for N in CUTOFFS:
        counts = {h: int(np.count_nonzero(s[:N] & s[h:N+h])) for h in GAPS}
        base = counts[2]
        twin_starts = np.nonzero(s[:N] & s[2:N+2])[0]
        filtered_twins = int(np.count_nonzero(twin_starts >= 11))
        rows = []
        groups = defaultdict(list)
        for h in GAPS:
            q = singular_series(h)
            # Difference numerator d satisfies
            # C_h/C_2 - q = d/(C_2*q.denominator).
            d = counts[h]*q.denominator - base*q.numerator
            rows.append({
                "h": h, "count": counts[h], "odd_kernel": odd_kernel(h),
                "target": str(q), "difference_numerator": d,
                "sign": "below" if d < 0 else "above" if d > 0 else "equal",
                "ratio": fmtq(Fraction(counts[h], base)),
                "scaled_error": fmtq(Fraction(d, base*q.numerator)),
            })
            groups[odd_kernel(h)].append(h)
        spread_rows = []
        for kernel, hs in sorted(groups.items()):
            if len(hs) < 2:
                continue
            lo = hs[0]
            hi = hs[0]
            for h in hs[1:]:
                if ratio_lt(counts[h], base, counts[lo], base):
                    lo = h
                if ratio_lt(counts[hi], base, counts[h], base):
                    hi = h
            spread = Fraction(counts[hi], counts[lo]) - 1
            spread_rows.append({
                "odd_kernel": kernel, "gaps": hs, "min_gap": lo,
                "max_gap": hi, "min_count": counts[lo],
                "max_count": counts[hi],
                "spread_relative": str(spread),
                "spread_display": fmtq(spread),
            })
        result["cutoffs"][str(N)] = {
            "base_C2_all": base,
            "filtered_twin_starts_at_least_11": filtered_twins,
            "rows": rows, "same_kernel_spreads": spread_rows,
        }

    # Verify embedded eye-7 values using exact decimal rounding intervals.
    embedded = json.loads(ARTIFACT_DATA.read_text())
    exact50 = result["cutoffs"]["50000000"]
    base = exact50["base_C2_all"]
    by_h = {r["h"]: r for r in exact50["rows"]}
    rounding_checks = []
    for h, shown in embedded["cov"]:
        c = by_h[h]["count"]
        shown_q = Fraction(str(shown))
        lo = shown_q - Fraction(1, 20000)
        hi = shown_q + Fraction(1, 20000)
        actual = Fraction(c, base)
        rounding_checks.append({"h": h, "shown": str(shown_q),
                                "inside_closed_rounding_interval": lo <= actual <= hi})
    result["rounding_checks"] = rounding_checks
    result["embedded_twins"] = embedded["twins"]
    Path("prime_gap_exact.json").write_text(json.dumps(result, indent=2) + "\n")

    for N in CUTOFFS:
        block = result["cutoffs"][str(N)]
        print(f"\nN={N}: C_2={block['base_C2_all']}; starts>=11={block['filtered_twin_starts_at_least_11']}")
        print(" h       C_h       C_h/C_2     target       exact sign   scaled error")
        for r in block["rows"]:
            print(f"{r['h']:4d} {r['count']:10d} {r['ratio']:>12} {r['target']:>8} "
                  f"{r['sign']:>12} {r['scaled_error']:>14}")
        print("same odd-kernel classes: exact maximum/minimum count ratios")
        for r in block["same_kernel_spreads"]:
            print(f" kernel={r['odd_kernel']:3d} gaps={r['gaps']} "
                  f"min={r['min_gap']}({r['min_count']}) max={r['max_gap']}({r['max_count']}) "
                  f"spread={r['spread_relative']}={r['spread_display']}")
    bad = [r for r in rounding_checks if not r['inside_closed_rounding_interval']]
    print(f"\nEmbedded eye-7 rounding checks: {len(rounding_checks)-len(bad)}/{len(rounding_checks)} pass; failures={bad}")
    print(f"Embedded twins={result['embedded_twins']}; filtered exact={exact50['filtered_twin_starts_at_least_11']}; C_2 denominator={base}")


if __name__ == "__main__":
    main()
