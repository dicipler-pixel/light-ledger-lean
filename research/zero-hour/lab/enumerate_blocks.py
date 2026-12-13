"""Independent check by explicit enumeration, no use of switches.py or its outputs."""

from math import prod
from itertools import combinations
from collections import Counter
from decimal import Decimal
from statistics import median

rows = [
    s.split()
    for s in open("search/7938744_fig1c.dat")
    if s.strip() and not s.startswith("#")
]
X = [[int(Decimal(y)) for y in r[1:]] for r in rows]
bands = [
    [r for r, s in enumerate(rows) if (Decimal(s[0]) < Decimal("436.30")) == side]
    for side in [True, False]
]
F = list(zip(*X))
groups = lambda k: [(sum(t[:k]), sum(t[k:])) for t in F]


def repeats(g):
    return sum(n * (n - 1) // 2 for n in Counter(g).values())


base = groups(40)
a = [repeats(groups(k)) for k in range(1, 78)]
b = [repeats(zip(groups(k), base)) for k in range(1, 78)]
assert (min(a), median(a), max(a), b.count(0)) == (1, 6, 23, 70)
print("matches", min(a), median(a), max(a), "separate all", b.count(0))
for d, pattern in enumerate([[1, -1], [1, -2, 1], [1, -3, 3, -1], [1, -4, 6, -4, 1]]):
    size = len(pattern)
    choices = []
    for band in bands:
        for offset in range(0, len(band) - size + 1, size):
            ids = band[offset : offset + size]
            for k in range(d + 1):
                assert sum((r**k) * u for r, u in zip(ids, pattern)) == 0
            for j in range(0, 150, 2):
                v = [(X[r][j], X[r][j + 1], p) for r, p in zip(ids, pattern)]
                # The first channel alone bounds the search as its coefficient is +1.
                ok = [
                    t
                    for t in range(-v[0][0], v[0][1] + 1)
                    if all(0 <= x + t * p <= x + y for x, y, p in v)
                ]
                assert 0 in ok
                choices.append(len(ok))
    N = prod(choices)
    q = [13360, 6924, 4201, 2313][d]
    assert 2**q <= N < 2 ** (q + 1)
    print("degree", d, "blocks", len(choices), "floor log2", q)
