#!/usr/bin/env python3
"""Brute-force mathematical cross-checks; this is not an ATP/model finder.

No code from make_fof.py is imported. Solutions are enumerated from the plain
mathematical definitions, independently of the generated FOF text.
"""
from itertools import combinations


def cyclic_difference_sets(v):
    answer = []
    for bits in range(1 << v):
        D = [i for i in range(v) if bits & (1 << i)]
        counts = [0] * v
        for x in D:
            for y in D:
                if x != y:
                    counts[(x - y) % v] += 1
        if all(counts[d] == 1 for d in range(1, v)):
            assert len(D) * (len(D) - 1) == v - 1
            answer.append(tuple(D))
    return answer


def rulers(k, length):
    answer = []
    for marks in combinations(range(length + 1), k):
        distances = [y - x for x, y in combinations(marks, 2)]
        if len(set(distances)) == len(distances):
            answer.append((marks, tuple(sorted(distances))))
    return answer


def sidon_by_sums(marks):
    pairs = {}
    for i, x in enumerate(marks):
        for j in range(i, len(marks)):
            y = marks[j]
            s = x + y
            if s in pairs:
                return False
            pairs[s] = (i, j)
    return True


def check_singer(v, witness=None):
    solutions = cyclic_difference_sets(v)
    print(f"Z/{v}: {len(solutions)} exact ordered-difference sets")
    if solutions:
        sizes = sorted({len(D) for D in solutions})
        print(f"  sizes k={sizes}; examples={solutions[:8]}")
    if witness is not None:
        witness = tuple(witness)
        assert witness in solutions, (v, witness)
        counts = {(x-y) % v: (x, y) for x in witness for y in witness if x != y}
        assert set(counts) == set(range(1, v))
        print(f"  witness {witness} checked; k(k-1)={len(witness)*(len(witness)-1)}, v-1={v-1}")
        print(f"  ordered differences: {dict(sorted(counts.items()))}")
    return solutions


def check_golomb(k, length, witness=None):
    solutions = rulers(k, length)
    print(f"{k} marks on 0..{length}: {len(solutions)} Golomb rulers")
    for marks, distances in solutions:
        print(f"  {marks}; distances={distances}")
    if witness is not None:
        witness = tuple(witness)
        assert any(marks == witness for marks, _ in solutions), witness
        assert sidon_by_sums(witness)
        sums = sorted(x+y for i, x in enumerate(witness) for y in witness[i:])
        assert len(sums) == len(set(sums))
        print(f"  witness {witness} checked; unordered sums with repetition={sums}")
    return solutions


def main():
    assert not check_singer(5)
    assert len(check_singer(7, [0, 1, 3])) > 0
    assert len(check_singer(13, [0, 1, 4, 6])) > 0
    assert not check_golomb(4, 5)
    sols6 = check_golomb(4, 6, [0, 1, 4, 6])
    assert all(sidon_by_sums(marks) for marks, _ in sols6)
    print("All exhaustive assertions passed. These results are computations, not SZS outputs.")


if __name__ == "__main__":
    main()
