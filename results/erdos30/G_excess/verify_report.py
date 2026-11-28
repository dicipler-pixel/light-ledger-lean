#!/usr/bin/env python3
"""Check report.md's transcribed numbers against generated certificates."""
import csv
import json
import math
import re
from pathlib import Path

text = Path('report.md').read_text()
summary = json.loads(Path('results/excess_summary.json').read_text())
records = summary['records']

m = re.search(r'the order-29 witness has marks\n```text\n(.*?)```', text, re.S)
assert m
inline29 = list(map(int, m.group(1).split()))
expected29 = next(r['marks'] for r in records if r['k'] == 29)
assert inline29 == expected29

record_section = text.split('## All strict record lower bounds', 1)[1].split(
    'In particular, the order-29 witness', 1)[0]
rows = []
for line in record_section.splitlines():
    if re.match(r'^\| \d+ \|', line):
        rows.append(tuple(map(int, re.findall(r'\d+', line))))
expected_rows = [(r['d'], r['first_N'], r['k'], r['L'], r['differences']) for r in records]
assert rows == expected_rows, (rows, expected_rows)

final_section = text.split('## Every interval attaining the final 17-record', 1)[1].split(
    '## Witness completeness', 1)[0]
runs = []
for line in final_section.splitlines():
    if re.match(r'^\| \d+ \|', line):
        runs.append(tuple(map(int, re.findall(r'\d+', line))))
expected_runs = [(x['start_N'], x['end_N'], x['k'], x['L'])
                 for x in records[-1]['record_runs']]
assert runs == expected_runs, (runs, expected_runs)
assert sum(b-a+1 for a,b,_,_ in runs) == 26481
assert len(records[-1]['record_intervals']) == 10

with Path('results/excess_records.csv').open() as f:
    csv_rows = list(csv.DictReader(f))
assert len(csv_rows) == 18
for row, r in zip(csv_rows, records):
    assert int(row['d']) == r['d']
    assert int(row['first_N']) == r['first_N']
    assert int(row['k']) == r['k']
    assert int(row['L']) == r['L']
    assert int(row['differences']) == r['differences']
    assert int(row['sums_a_le_b']) == r['sums_a_le_b']

r = records[-1]
N, k, d = r['first_N'], r['k'], r['d']
q = math.isqrt(N)
assert (N, k, d, q, q*q, (q+1)**2) == (4118064, 2046, 17, 2029, 4116841, 4120900)
assert k-q == 17 and math.isqrt(624) == 24
assert summary['certified_record_envelope_witness_count'] == 168
assert summary['largest_N_scanned'] == 15875645
assert len(Path('results/record_witnesses.txt').read_text().splitlines()) == 168
print('report.md tables, inline order-29 witness, CSV/JSON counts, and square arithmetic: PASS')
