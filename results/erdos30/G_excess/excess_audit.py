#!/usr/bin/env python3
"""Exact lower-bound records from independently checked Golomb-ruler witnesses.

Inputs are OEIS A106683 (orders 1..28) and Rokicki--Dogon's cube20
rulers-all-{00,01,02,03}.zip (orders 5..3999).  The latter contain several
weaker small-order rulers, so orders <=28 come only from A106683.
No square root or floating-point operation is used.
"""
from __future__ import annotations
import argparse
import csv
import hashlib
import json
import math
from pathlib import Path
import zipfile

OPTIMAL_LENGTHS = [0, 0, 1, 3, 6, 11, 17, 25, 34, 44, 55, 72, 85,
                   106, 127, 151, 177, 199, 216, 246, 283, 333, 356,
                   372, 425, 480, 492, 553, 585]


def read_oeis(path: Path, length_path: Path) -> dict[int, list[int]]:
    published_lengths = {}
    for line in length_path.read_text().splitlines():
        line = line.split('#', 1)[0].strip()
        if line:
            k, L = map(int, line.split())
            published_lengths[k] = L
    assert set(published_lengths) == set(range(2, 29))
    assert all(OPTIMAL_LENGTHS[k] == published_lengths[k] for k in range(2, 29))
    flat = []
    for line in path.read_text().splitlines():
        line = line.split('#', 1)[0].strip()
        if not line:
            continue
        fields = line.split()
        flat.extend(map(int, fields[1:]))
    out, at = {}, 0
    for k in range(1, len(OPTIMAL_LENGTHS)):
        L = OPTIMAL_LENGTHS[k]
        marks = flat[at:at+k]
        at += k
        assert len(marks) == k
        out[k] = marks
        validate_ruler(k, L, marks)
    assert at == len(flat), (at, len(flat))
    return out


def read_cube(directory: Path):
    lengths: dict[int, tuple[int, str]] = {}
    rulers: dict[int, list[int]] = {}
    digests = {}
    for suffix in ('00', '01', '02', '03'):
        meta_path = directory / f'golomb-all-{suffix}.zip'
        ruler_path = directory / f'rulers-all-{suffix}.zip'
        digests[meta_path.name] = hashlib.sha256(meta_path.read_bytes()).hexdigest()
        digests[ruler_path.name] = hashlib.sha256(ruler_path.read_bytes()).hexdigest()
        with zipfile.ZipFile(meta_path) as z:
            assert len(z.namelist()) == 1
            for line in z.read(z.namelist()[0]).decode().splitlines():
                p = line.split()
                k, L = int(p[0]), int(p[1])
                assert p[2] in ('pp', 'ap')
                if k > 28 and (k not in lengths or L < lengths[k][0]):
                    lengths[k] = (L, line)
        with zipfile.ZipFile(ruler_path) as z:
            assert len(z.namelist()) == 1
            for line in z.read(z.namelist()[0]).decode().splitlines():
                left, right = line.split(':', 1)
                k, L = map(int, left.split())
                marks = list(map(int, right.split()))
                if k > 28:
                    # The files have one actual ruler per order and its declared length.
                    assert k not in rulers
                    rulers[k] = marks
                    assert len(marks) == k and marks[-1] == L
    assert set(lengths) == set(rulers) == set(range(29, 4000))
    for k, marks in rulers.items():
        # Metadata picks the shortest line, but the ruler file has one line/order.
        # Verify consistency with that line, not an unrelated construction.
        assert lengths[k][0] == marks[-1], (k, lengths[k], marks[-1])
    return lengths, rulers, digests


def validate_ruler(k: int, L: int, marks: list[int]) -> tuple[int, int]:
    """Full independent integer certificate: counts, order, differences and sums."""
    assert len(marks) == k
    assert marks == sorted(set(marks))
    assert marks[0] == 0 and marks[-1] == L
    assert all(type(x) is int and x >= 0 for x in marks)
    differences = set()
    sums = set()
    for i, a in enumerate(marks):
        for b in marks[:i]:
            d = a - b
            assert d > 0 and d not in differences, (k, 'repeated difference', d)
            differences.add(d)
        for b in marks[:i+1]:
            s = a + b
            assert s not in sums, (k, 'repeated sum', s)
            sums.add(s)
    assert len(differences) == k*(k-1)//2
    assert len(sums) == k*(k+1)//2
    return len(differences), len(sums)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--data', type=Path, default=Path('data'))
    ap.add_argument('--out', type=Path, default=Path('results'))
    args = ap.parse_args()
    args.out.mkdir(exist_ok=True)
    small = read_oeis(args.data / 'b106683.txt', args.data / 'b003022.txt')
    lengths, large, digests = read_cube(args.data)
    for name in ('b003022.txt', 'b106683.txt'):
        digests[name] = hashlib.sha256((args.data / name).read_bytes()).hexdigest()
    best = {k: (OPTIMAL_LENGTHS[k], 'OEIS A106683/A003022')
            for k in range(1, 29)}
    best.update(lengths)
    assert set(best) == set(range(1, 4000))
    Ls = [best[k][0] for k in range(1, 4000)]
    assert all(a < b for a, b in zip(Ls, Ls[1:])), 'lengths must be strictly increasing'

    # ell(N) is only a lower bound for h(N): a ruler of length L translates
    # by +1 into {1,...,L+1}.  Scan exact integers, including every square.
    records = []
    record_sites = []
    record_trace = []
    record_ks = []
    k = 0
    maximum_d = -1
    for N in range(1, Ls[-1] + 2):
        while k < 3999 and Ls[k] + 1 <= N:
            k += 1
        d = k - math.isqrt(N)
        if d > maximum_d:
            maximum_d = d
            records.append({'d': d, 'first_N': N, 'k': k,
                            'L': Ls[k-1], 'source': best[k][1]})
            record_sites.append([])
            record_trace.append([])
            record_ks.append(set())
        if d == maximum_d:
            # Record every N attaining the CURRENT record; condense below.
            record_sites[-1].append(N)
            record_trace[-1].append((N, k))
            record_ks[-1].add(k)

    def intervals(sites):
        out = []
        start = previous = sites[0]
        for n in sites[1:]:
            if n != previous + 1:
                out.append([start, previous])
                start = n
            previous = n
        out.append([start, previous])
        return out

    for r, sites, trace in zip(records, record_sites, record_trace):
        r['record_N_count'] = len(sites)
        r['record_intervals'] = intervals(sites)
        runs = []
        start = previous = trace[0][0]
        current_k = trace[0][1]
        for n, next_k in trace[1:]:
            if n != previous + 1 or next_k != current_k:
                runs.append({'start_N': start, 'end_N': previous,
                             'k': current_k, 'L': Ls[current_k-1]})
                start, current_k = n, next_k
            previous = n
        runs.append({'start_N': start, 'end_N': previous,
                     'k': current_k, 'L': Ls[current_k-1]})
        r['record_runs'] = runs

    # Validate every ruler used at ANY site attaining a running record, not
    # merely the first site: later intervals can use different orders.
    validated = {}
    for r, used_ks in zip(records, record_ks):
        r['record_k_values'] = sorted(used_ks)
        for used_k in used_ks:
            if used_k not in validated:
                marks = small[used_k] if used_k <= 28 else large[used_k]
                validated[used_k] = (validate_ruler(used_k, marks[-1], marks), marks)
        k = r['k']
        r['differences'], r['sums_a_le_b'] = validated[k][0]
        r['N_minus_square'] = r['first_N'] - math.isqrt(r['first_N'])**2
        r['next_square_minus_N'] = (math.isqrt(r['first_N'])+1)**2 - r['first_N']
        r['marks'] = validated[k][1]
    assert len(validated) == 168

    final_d = records[-1]['d']
    final_sites = record_sites[-1]
    summary = {
        'scope': 'lower bounds only; h(N) is not assumed equal to ell(N)',
        'orders_in_metadata': 3999,
        'largest_N_scanned': Ls[-1]+1,
        'record_count': len(records),
        'certified_record_envelope_witness_count': len(validated),
        'largest_record': records[-1],
        'largest_record_attainment_count': len(final_sites),
        'largest_record_interval_count': len(records[-1]['record_intervals']),
        'input_sha256': digests,
        'records': records,
    }
    (args.out / 'excess_summary.json').write_text(
        json.dumps(summary, indent=2, separators=(',', ': ')) + '\n')
    with (args.out / 'excess_records.csv').open('w', newline='') as f:
        w = csv.writer(f)
        w.writerow(['d', 'first_N', 'k', 'L', 'differences', 'sums_a_le_b',
                    'N_minus_square', 'next_square_minus_N', 'source'])
        for r in records:
            w.writerow([r[x] for x in ('d', 'first_N', 'k', 'L', 'differences',
                        'sums_a_le_b', 'N_minus_square', 'next_square_minus_N', 'source')])
    with (args.out / 'excess_record_runs.csv').open('w', newline='') as f:
        w = csv.writer(f)
        w.writerow(['d', 'start_N', 'end_N', 'k', 'L'])
        for r in records:
            for run in r['record_runs']:
                w.writerow([r['d'], run['start_N'], run['end_N'], run['k'], run['L']])
    with (args.out / 'record_witnesses.txt').open('w') as f:
        for used_k in sorted(validated):
            marks = validated[used_k][1]
            f.write(f"{used_k} {marks[-1]}:" + ''.join(f" {x}" for x in marks) + '\n')
    print('validated strict records (168 record-envelope rulers checked in total):')
    for r in records:
        print(f"d>={r['d']:2d} at N={r['first_N']:8d}: k={r['k']:4d}, "
              f"L={r['L']:8d}, differences={r['differences']}, sums={r['sums_a_le_b']}")
    print('largest:', final_d, 'N range', min(final_sites), max(final_sites),
          'number of integer N', len(final_sites),
          'number of intervals', len(records[-1]['record_intervals']))

if __name__ == '__main__':
    main()
