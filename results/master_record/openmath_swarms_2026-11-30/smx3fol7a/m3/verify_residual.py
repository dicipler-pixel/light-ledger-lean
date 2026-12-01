#!/usr/bin/env python3
"""Replayable exact tests of the residual/gap-excess identity.
Run: python3 verify_residual.py
"""
import math
import random
from singer_gap_b import exact_unit_check, gap_excess


def direct_empty_starts(Q, d, r):
    Q = {x % d for x in Q}
    return sum(all((x + j) % d not in Q for j in range(r)) for x in range(d))


def integrated_excess(g, R):
    return sum((R * g - R * (R + 1) // 2) if R < g else g * (g - 1) // 2
               for g in g)


def abstract_tests():
    rng = random.Random(314159265)
    for d in range(1, 25):
        for _ in range(100):
            Q = {x for x in range(d) if rng.randrange(3) == 0}
            if not Q:
                Q.add(rng.randrange(d))
            ordered = sorted(Q)
            gaps = [((ordered[(i + 1) % len(ordered)] - ordered[i]) % d) or d
                    for i in range(len(ordered))]
            assert sum(gaps) == d
            for r in range(d + 1):
                E = gap_excess(gaps, r)
                assert E == direct_empty_starts(Q, d, r), (d, Q, r, gaps, E)
                if 1 <= r < d:
                    assert E <= max(0, d - len(Q) - r + 1)
            R = rng.randrange(d + 1)
            assert sum(gap_excess(gaps, r) for r in range(1, R + 1)) == integrated_excess(gaps, R)


def singer_tests():
    cases = []
    # Exhaustive in the units and all meaningful interval lengths at q=4.
    for u in range(1, 7):
        if math.gcd(u, 7) == 1:
            for r in range(1, 7):
                cases.append((4, 2, 2, u, r))
    # All units at six lengths at q=7; these include E>0 and E=0 examples.
    for u in range(1, 19):
        if math.gcd(u, 19) == 1:
            for r in (1, 2, 3, 7, 8, 12):
                cases.append((7, 7, 1, u, r))
    # Prime and non-prime prime-power cross-checks.
    for u in (1, 2, 7, 12, 30, 60):
        if math.gcd(u, 61) == 1:
            for r in (1, 10, 11, 12, 20):
                cases.append((13, 13, 1, u, r))
    for u in (1, 2, 3, 5):
        for r in (1, 15, 17, 18):
            cases.append((16, 2, 4, u, r))
    cases.append((19, 19, 1, 1, 19))
    positive = zero = 0
    for q, p, m, u, r in cases:
        ans = exact_unit_check(q, p, m, u, r)
        assert ans['predicted_b'] == ans['T'] + 3 * ans['E']
        if ans['E']:
            positive += 1
        else:
            zero += 1
        if (q, u, r) == (7, 18, 3):
            assert ans['P'] == [0, 8, 10, 12, 13, 15, 18]
            assert (ans['sum_C'], ans['sum_C2']) == (24, 48)
            # C<=3 in this construction, so the review's C<=4 bound is valid.
            assert ans['max_C'] <= 4
            assert -ans['sum_C2'] + 5 * ans['sum_C'] - 4 * ans['d'] == -4
            assert (ans['E'], ans['predicted_b']) == (5, 30)
        if (q, u, r) == (7, 18, 8):
            assert ans['E'] == 0 and ans['predicted_b'] == ans['T']
        if (q, u, r) == (16, 1, 15):
            assert (ans['E'], ans['T'], ans['predicted_b']) == (2, 492, 498)
    return len(cases), positive, zero


if __name__ == '__main__':
    abstract_tests()
    total, positive, zero = singer_tests()
    print(f'PASS: abstract cyclic-set tests and {total} Singer cases '
          f'({positive} with E>0, {zero} with E=0); all line counts, '
          'moments, cubic evaluations and unit lifts agree.')
