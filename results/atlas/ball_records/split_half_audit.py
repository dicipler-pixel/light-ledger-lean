#!/usr/bin/env python3
"""Disjoint-half stability audit prompted by Atlas card B120.

No float is used in any comparison. The two half-windows are disjoint in the
starting point p; this is a deterministic stability diagnostic, not a claim
that prime counts are statistically independent.
"""
from collections import defaultdict
from fractions import Fraction
from pathlib import Path
import json
import math
import numpy as np
from prime_gap_exact import GAPS, singular_series, odd_kernel, sieve


def block_count(s, lo, hi, h):
    return int(np.count_nonzero(s[lo:hi] & s[lo+h:hi+h]))


def direct_admissible_count(h):
    """Direct finite CRT census, not the factored formula, on Z/qZ."""
    q = 2 * odd_kernel(h)
    return sum(math.gcd(a * (a+h), q) == 1 for a in range(q))


def main():
    # Certify the local formula by explicitly enumerating every residue class.
    local_checks = []
    for h in GAPS:
        ah = direct_admissible_count(h)
        a2 = direct_admissible_count(2) if odd_kernel(h) == odd_kernel(2) else None
        # Both counts must use the same modulus q=2*odd_kernel(h).
        qmod = 2 * odd_kernel(h)
        a2same = sum(math.gcd(a * (a+2), qmod) == 1 for a in range(qmod))
        predicted = singular_series(h)
        passed = Fraction(ah, a2same) == predicted
        local_checks.append({"h": h, "modulus": qmod, "A_h": ah,
                             "A_2_same_modulus": a2same, "target": str(predicted),
                             "pass": passed})
    assert all(x["pass"] for x in local_checks)

    N = 50_000_000
    s = sieve(N + max(GAPS))
    blocks = {"first_half_[0,25000000)": (0, 25_000_000),
              "second_half_[25000000,50000000)": (25_000_000, 50_000_000)}
    out = {"local_residue_checks": local_checks, "blocks": {}}
    for name, (lo, hi) in blocks.items():
        counts = {h: block_count(s, lo, hi, h) for h in GAPS}
        base = counts[2]
        rows = []
        groups = defaultdict(list)
        for h in GAPS:
            q = singular_series(h)
            d = counts[h]*q.denominator - base*q.numerator
            sign = "below" if d < 0 else "above" if d > 0 else "equal"
            rows.append({"h": h, "count": counts[h], "base_C2": base,
                         "difference_numerator": d, "sign": sign,
                         "ratio_exact": str(Fraction(counts[h], base))})
            if h != 2:
                groups[odd_kernel(h)].append(h)
        out["blocks"][name] = {"base_C2": base, "rows": rows}

    names = list(blocks)
    b0, b1 = (out["blocks"][n] for n in names)
    r0 = {r["h"]: r for r in b0["rows"]}
    r1 = {r["h"]: r for r in b1["rows"]}
    stable, changed = [], []
    for h in GAPS:
        rec = {"h": h, "first": r0[h]["sign"], "second": r1[h]["sign"]}
        (stable if r0[h]["sign"] == r1[h]["sign"] else changed).append(rec)
    out["gap_specific_sign_stability"] = {"stable": stable, "changed": changed}

    # Coarser feature: pool all gaps within each odd-kernel equivalence class.
    # Since each block's ratios have the same denominator, pooled comparisons
    # reduce to integer sums and cross multiplication.
    kernels = sorted({odd_kernel(h) for h in GAPS})
    pooled = []
    for k in kernels:
        hs = [h for h in GAPS if odd_kernel(h) == k]
        q = singular_series(hs[0])
        rec = {"odd_kernel": k, "gaps": hs, "target": str(q)}
        signs = []
        for name, block in out["blocks"].items():
            total = sum(next(r for r in block["rows"] if r["h"] == h)["count"] for h in hs)
            d = len(hs)*block["base_C2"]*q.numerator
            lhs = total*q.denominator
            sign = "below" if lhs < d else "above" if lhs > d else "equal"
            rec[name] = {"summed_count": total, "sign": sign,
                         "comparison": [lhs, d]}
            signs.append(sign)
        rec["stable"] = signs[0] == signs[1]
        pooled.append(rec)
    out["kernel_pooled_sign_stability"] = pooled

    Path("split_half_audit.json").write_text(json.dumps(out, indent=2) + "\n")
    print(f"Direct finite-residue census checks: {sum(x['pass'] for x in local_checks)}/{len(local_checks)} pass")
    for name, block in out["blocks"].items():
        print(f"\n{name}: C_2={block['base_C2']}")
        print("gap signs:", " ".join(f"{r['h']}:{r['sign'][0]}" for r in block["rows"]))
    print(f"\nGap-specific residual signs stable: {len(stable)}/{len(GAPS)}")
    print("Stable:", stable)
    print("Changed:", changed)
    pst = [x for x in pooled if x["stable"]]
    print(f"\nKernel-pooled residual signs stable: {len(pst)}/{len(pooled)}")
    print("Unstable kernel classes:", [x for x in pooled if not x["stable"]])


if __name__ == "__main__":
    main()
