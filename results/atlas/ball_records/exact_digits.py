#!/usr/bin/env python3
"""Exact higher-order tests for the twin-start end-digit chain in OTES v2.

The sieve and selection reproduce WHAT-BENDS-01.  All counts and chi-square
statistics are integer/rational; mpmath is used only to print their decimals.
"""
from fractions import Fraction
from pathlib import Path
import json
import numpy as np

N = 50_000_000
DIGITS = (1, 7, 9)

# Match data.py's longer sieve so every displayed gap through 2310 can be
# verified from the same array, not just the gap-2 digit chain.
s = np.ones(N + 4096, dtype=bool)
s[:2] = False
for p in range(2, int((N + 4096) ** 0.5) + 1):
    if s[p]:
        s[p*p::p] = False

twins = np.nonzero(s[:N] & s[2:N+2])[0]
twins = twins[twins >= 11]
lookup = np.zeros(10, dtype=np.int8)
for i, d in enumerate(DIGITS):
    lookup[d] = i
a = lookup[twins % 10]
assert np.all((twins % 10) != 3)  # twin starts >= 11 lie in 1,7,9 mod 10

# Matrices are indexed by the digit order 1,7,9.
def counts2(x, y):
    out = np.zeros((3, 3), dtype=np.int64)
    np.add.at(out, (x, y), 1)
    return out

C1 = counts2(a[:-1], a[1:])
C2 = counts2(a[:-2], a[2:])
C3 = np.zeros((3, 3, 3), dtype=np.int64)
np.add.at(C3, (a[:-2], a[1:-1], a[2:]), 1)

# A first-order Markov chain implies X _|_ Z | Y for every triple (X,Y,Z).
# For fixed middle state j, use the triple table's own adjacent-pair margins.
# This gives three rational covariance matrices and 4 df per middle state.
chi3 = Fraction(0)
conditional_tables = []
cell3 = []
for j in range(3):
    T = C3[:, j, :].astype(object)
    left = np.asarray(T.sum(axis=1), dtype=object)    # (i,j), within triples
    right = np.asarray(T.sum(axis=0), dtype=object)   # (j,k), within triples
    middle = int(sum(left))
    rows = []
    for i in range(3):
        row = []
        for k in range(3):
            observed = int(T[i, k])
            expected = Fraction(int(left[i]) * int(right[k]), middle)
            contribution = Fraction((observed - expected) ** 2, expected)
            chi3 += contribution
            row.append({"observed": observed,
                        "expected": str(expected),
                        "pearson_numerator": str((observed-expected)**2),
                        "pearson_denominator": str(expected)})
            cell3.append({"ij k": [i, j, k], "observed": observed,
                          "expected": str(expected),
                          "contribution": str(contribution)})
        rows.append(row)
    conditional_tables.append({"middle_digit": DIGITS[j], "n": middle,
                               "left_margin": [int(x) for x in left],
                               "right_margin": [int(x) for x in right],
                               "cells": rows})

# Also square the measured one-step transition matrix.  For each start digit i,
# scale P^2 to the observed number of two-step pairs starting with i.
R1 = C1.sum(axis=1)
R2 = C2.sum(axis=1)
chi2 = Fraction(0)
two_step = []
for i in range(3):
    rows = []
    for k in range(3):
        prob = sum((Fraction(int(C1[i, j]), int(R1[i])) *
                    Fraction(int(C1[j, k]), int(R1[j]))
                    for j in range(3)), Fraction(0))
        expected = Fraction(int(R2[i])) * prob
        observed = int(C2[i, k])
        contribution = Fraction((observed-expected)**2, expected)
        chi2 += contribution
        rows.append({"observed": observed, "expected": str(expected),
                     "contribution": str(contribution)})
    two_step.append(rows)

result = {
    "N": N,
    "digits": DIGITS,
    "twin_count": int(len(twins)),
    "first_twin_starts": [int(x) for x in twins[:10]],
    "last_twin_starts": [int(x) for x in twins[-10:]],
    "digit_counts": [int(x) for x in np.bincount(a, minlength=3)],
    "C1": C1.tolist(),
    "C2": C2.tolist(),
    "C3": C3.tolist(),
    "conditional_chi_square": str(chi3),
    "conditional_df": 12,
    "conditional_chi_square_gt_10000": chi3 > 10000,
    "conditional_tables": conditional_tables,
    "P_squared_chi_square": str(chi2),
    "P_squared_chi_square_gt_10000": chi2 > 10000,
    "P_squared_tables": two_step,
}
Path(__file__).with_name("exact_digits.json").write_text(json.dumps(result, indent=2))

print(f"N={N}, twins={len(twins)}, transitions={len(a)-1}, triples={len(a)-2}")
print("digits:", dict(zip(DIGITS, result["digit_counts"])))
print("C1 rows=from 1,7,9; columns=to 1,7,9:\n", C1)
print("C2 lag two:\n", C2)
print("C3 previous x middle x next:\n", C3)
print("conditional-independence chi-square (12 df):")
print("  exact =", chi3)
print("  decimal =", float(chi3), "; >10000:", chi3 > 10000)
print("P^2 discrepancy chi-square (descriptive; fitted P):")
print("  exact =", chi2)
print("  decimal =", float(chi2), "; >10000:", chi2 > 10000)
