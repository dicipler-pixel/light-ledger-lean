#!/usr/bin/env python3
"""Independent rational audit of the finite arms-(1,1,1,2) certificate samples.

No copy of the C++ determinant or KKT code is used. Every logged split is
reconstructed from the original 16 matrices and every direct Q uses parent-
free tree distances. The all-sign-pattern check tests sector coverage again.
"""
from fractions import Fraction
from itertools import permutations
from core import (FULL, PAIRS, WEIGHT, splits, gram, q_direct, q_gram,
                  face_stationary, signing_exists)


def permutations_det(g):
    total = 0
    for p in permutations(range(5)):
        inversions = sum(p[i] > p[j] for i in range(5) for j in range(i+1, 5))
        term = -1 if inversions & 1 else 1
        for i in range(5):
            term *= g[i][p[i]]
        total += term
    return total


def placement_from_splits(sp, allow_empty_centre=False):
    a, b, c, d, v = sp
    u = d ^ v
    centre = FULL ^ (a | b | c | d)
    blocks = (centre, a, b, c, u, v)
    assert all(blocks[1:]) and (allow_empty_centre or centre != 0)
    union = 0
    for block in blocks:
        assert not (union & block)
        union |= block
    assert union == FULL
    labels = [None] * 16
    for vertex, block in enumerate(blocks):
        for i in range(16):
            if (block >> i) & 1:
                labels[i] = vertex
    return labels


def negative_connected(g):
    seen, queue = {0}, [0]
    while queue:
        i = queue.pop()
        for j in range(5):
            if g[i][j] < 0 and j not in seen:
                seen.add(j)
                queue.append(j)
    return len(seen) == 5


def graph_sector_covered(g):
    # Exhaustive, independent restatement of the three graph sectors.
    for i in range(5):
        for j in range(i+1, 5):
            for k in range(j+1, 5):
                if (i >= 3) + (j >= 3) + (k >= 3) > 1:
                    continue
                if g[i][j] < 0 and g[i][k] < 0 and g[j][k] < 0:
                    return True
    if g[3][4] < 0:
        for x, y in permutations((0, 1, 2), 2):
            if (g[x][y] < 0 and g[x][3] < 0 and g[x][4] >= 0
                    and g[y][4] < 0 and g[y][3] >= 0):
                return True
    if g[3][4] >= 0:
        for x, y, z in permutations((0, 1, 2)):
            if all(g[i][j] < 0 for i, j in
                   ((3, x), (x, 4), (4, y), (y, z), (z, 3))):
                return True
    return False


def check_all_sign_graphs():
    for bits in range(1 << 10):
        g = [[0]*5 for _ in range(5)]
        b = 0
        for i in range(5):
            for j in range(i+1, 5):
                if (bits >> b) & 1:
                    g[i][j] = g[j][i] = -1
                b += 1
        sat, _ = signing_exists(g)
        if not sat and negative_connected(g):
            assert graph_sector_covered(g), (bits, g)
    print('PASS: all 1024 negative-graph patterns agree with parity/brute sectors')


def audit_file(path):
    allow_empty_centre = 'emptycentre' in path
    records = 0
    positive = 0
    smallest = None
    smallest_record = None
    with open(path) as f:
        for line_number, line in enumerate(f, 1):
            fields = line.split()
            assert len(fields) == 4 and fields[0] == 'KKT', (path, line_number, line)
            assert fields[1].startswith('sector=') and fields[2].startswith('splits=')
            assert fields[3].startswith('G=')
            sp = tuple(map(int, fields[2][7:].split(',')))
            assert len(sp) == 5
            entries = list(map(int, fields[3][2:].split(',')))
            assert len(entries) == 25
            logged = tuple(tuple(entries[5*i+j] for j in range(5)) for i in range(5))
            # Rebuild masks from the original placement and rebuild all G entries.
            labels = placement_from_splits(sp, allow_empty_centre)


            assert splits(labels) == sp
            g = gram(sp)
            assert g == logged, (path, line_number, sp, g, logged)
            assert negative_connected(g)
            sat, _ = signing_exists(g)
            assert not sat
            det = permutations_det(g)
            assert det != 0, (path, line_number, 'singular')
            solution, basis = face_stationary(g, list(range(5)))
            assert solution is not None and not basis, (path, line_number, 'nonunique')
            lam = solution[-1]
            w = solution[:-1]
            assert sum(w) == 1
            for i in range(5):
                assert sum(Fraction(g[i][j])*w[j] for j in range(5)) == lam
            assert q_gram(g, w) == lam
            # Completely independent original-distance calculation.
            direct = q_direct(labels, w)
            assert direct == lam, (path, line_number, direct, lam)
            if all(x > 0 for x in w):
                positive += 1
                assert lam >= 0, (path, line_number, lam, sp, w)
                if smallest is None or lam < smallest:
                    smallest = lam
                    smallest_record = (sp, w, g)
            records += 1
    return records, positive, smallest, smallest_record


if __name__ == '__main__':
    check_all_sign_graphs()
    total = positive_total = 0
    overall_min = None
    for path in ('results/kkt_audit_path.txt', 'results/kkt_audit_triangle.txt',
                 'results/kkt_audit_emptycentre.txt'):
        n, pos, smallest, record = audit_file(path)
        total += n
        positive_total += pos
        print('PASS:', path, 'records', n, 'positive stationary', pos,
              'file minimum', smallest)
        if smallest is not None and (overall_min is None or smallest < overall_min):
            overall_min = smallest
    assert total > 0
    print('PASS: all', total, 'independent exact KKT audits;',
          positive_total, 'positive stationary points have lambda >= 0')
    print('smallest lambda among positive sampled stationary points:', overall_min)
    print('no singular or nonunique sampled system; all direct-distance Q values agree')
