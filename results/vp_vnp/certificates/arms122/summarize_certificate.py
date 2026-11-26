#!/usr/bin/env python3
"""Account for every visited candidate and merge singular records, exactly."""
from pathlib import Path
import re

ROOT = Path('certificate_run')
FIELDS = ('candidate','afterLeaf','foldok','pdok','stationaryok',
          'zeroRow','dupRow','singular','negative')
totals = {k: 0 for k in FIELDS}
singular_records = {}
for job in range(4):
    lines = (ROOT / ('run_%d.log' % job)).read_text().splitlines()
    final = next(x for x in reversed(lines) if x.startswith('JOB '))
    vals = {}
    for key in FIELDS:
        shown = {'foldok':'fold','pdok':'pd','stationaryok':'stationary',
                 'zeroRow':'zero','dupRow':'dup','negative':'NEG'}.get(key,key)
        match = re.search(r'(?:^| )%s (\d+)(?: |$)' % shown, final)
        if not match:
            raise AssertionError((job,key,final))
        vals[key] = int(match.group(1))
        totals[key] += vals[key]
    assert vals['candidate'] == vals['afterLeaf']
    neg_lines = (ROOT / ('negative_%d.txt' % job)).read_text().splitlines()
    assert len(neg_lines) == vals['negative'] == 0
    singular_lines = 0
    with (ROOT / ('singular_%d.txt' % job)).open() as f:
        for line in f:
            singular_lines += 1
            fields = line.rstrip().split(' ')
            key = tuple(map(int,fields[1:]))
            assert len(fields[0].split(',')) == 16 and len(key) == 15
            if key not in singular_records:
                singular_records[key] = fields[0]
    print('job',job,'final',final)
    print('job',job,'unique singular records written',singular_lines)
with (ROOT / 'singular_grams_unique.txt').open('w') as out:
    for key in sorted(singular_records):
        out.write(singular_records[key]+' '+' '.join(map(str,key))+'\n')
print('TOTALS',totals)
accounted = (totals['foldok'] + totals['pdok'] + totals['stationaryok'] +
             totals['zeroRow'] + totals['dupRow'] + totals['singular'] +
             totals['negative'])
assert accounted == totals['candidate'], (accounted,totals['candidate'])
assert totals['candidate'] == 22781583457
assert len(singular_records) == 134605
print('every candidate accounted for:',accounted)
print('negative nonsingular stationary points:',totals['negative'])
print('union of distinct singular Gram matrices:',len(singular_records))
print('NONSINGULAR CERTIFICATE PASS; singular records ready for exact RREF/Fourier--Motzkin')
