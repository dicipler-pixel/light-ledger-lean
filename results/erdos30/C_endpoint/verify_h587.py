#!/usr/bin/env python3
"""Independent integer-only verification of the construction half at N=587.
The maximality premise a(28)=585 is published OGR-28/A003022, not reproved here.
"""
from itertools import combinations, combinations_with_replacement
from hashlib import sha256
import json
# distributed.net OGR-28 witness (also OEIS A106683), shifted by +1.
S = [1,4,16,42,67,96,98,107,143,153,221,222,226,243,296,331,339,
     355,383,389,403,416,487,505,524,547,554,586]
assert len(S) == 28 and S == sorted(set(S))
assert min(S) >= 1 and max(S) <= 587
D = [b-a for a,b in combinations(S,2)]
assert len(D) == 28*27//2 == 378
assert len(set(D)) == 378
Sums = [a+b for a,b in combinations_with_replacement(S,2)]
assert len(Sums) == 28*29//2 == 406
assert len(set(Sums)) == 406
out = {
  'N': 587, 'h_lower': len(S), 'h_upper': 28, 'h_exact': 28,
  'witness_marks': S, 'diameter': max(S)-min(S),
  'positive_differences': len(D), 'distinct_positive_differences': len(set(D)),
  'pairwise_sums_a_le_b': len(Sums), 'distinct_pairwise_sums': len(set(Sums)),
  'upper_proof': 'Any 29-set has two 28-subsets obtained by deleting an endpoint. Since every 28-ruler has diameter at least 585 and the ambient diameter is at most 586, both outer gaps equal 1, repeating a difference.',
  'external_maximality_premise': 'a(28)=585: distributed.net OGR-28, completed 2022-11-23; OEIS A003022. Not independently re-searched in this run.',
  'next_N': 588,
  'next_N_possibilities': [28,29],
  'next_N_reduction': 'A 29-mark ruler of diameter <=587 has, after translation and if necessary reflection, marks 0,1,585,587. Existence remains unsettled.'
}
b = json.dumps(out, indent=2, sort_keys=True) + '\n'
open('h587_certificate.json','w').write(b)
print(b, end='')
print('certificate_sha256=' + sha256(b.encode()).hexdigest())
