#!/usr/bin/env python3
"""Independent integer-only verifier; imports nothing from the generator."""
from math import isqrt
import csv
import json


def read_csv(name):
    with open(name,newline='') as f:
        return [{k:(v if k in ('label','method') else int(v)) for k,v in row.items()}
                for row in csv.DictReader(f)]


def is_sidon(r):
    d=[r[j]-r[i] for i in range(len(r)) for j in range(i+1,len(r))]
    return r==sorted(r) and len(d)==len(set(d))


def relaxed_upper(n):
    if n<1: return 0
    result=1
    for k in range(2,n+1):
        if k*(k-1)//2>n-1: break
        t=k*k-n-k+2
        if t<=0 or t*t<=4*(n-1)*(k-1):
            result=k
    return result

with open('rulers.json') as f:
    rulers={int(k):v for k,v in json.load(f).items()}
for k,r in rulers.items():
    assert len(r)==k and r[0]==0 and is_sidon(r)

# g(n,m,k)>0 has a direct completeness consequence: g is an upward
# quadratic, g(0)<=0, so its non-leading root is <=0.  Hence g(k)>0 puts
# k to the right of both roots and g(j)>0 for every integer j>=k.  An
# actual j-mark Sidon set, however, has g<=0 by the ET inequality.
for row in read_csv('uniform_c_certificates.csv'):
    n,c,k,m,recorded=row['n'],row['c'],row['k'],row['m'],row['g']
    assert n>=1 and c>=0 and m>=1
    assert k==isqrt(n)+c+1 and row['bound']==k-1
    value=m*k*k-(n+m-1)*(k+m-1)
    assert value==recorded>0

expected_groups={('sharp_prefix_c1',1,1,6),
                 ('sharp_prefix_c2',2,1,21),
                 ('sharp_prefix_c3',3,1,62),
                 ('sharp_interval_c4',4,196,218)}
rows=read_csv('uniform_c_certificates.csv')
for label,c,lo,hi in expected_groups:
    got=[r['n'] for r in rows if r['label']==label]
    assert got==list(range(lo,hi+1))
    assert all(r['c']==c for r in rows if r['label']==label)

# Lower halves of all four sharp uniform-c claims.
for n,c,k in [(2,1,2),(7,2,4),(35,3,8),(217,4,18)]:
    shifted=[a+1 for a in rulers[k]]
    assert max(shifted)<=n and is_sidon(shifted)
    assert k-isqrt(n)==c

exact=read_csv('exact_h_certificates.csv')
assert len(exact)==54
for row in exact:
    n,h,order,m,k,recorded=(row[x] for x in ('n','h','witness_order','m','k','g'))
    assert order==h
    r=[a+1 for a in rulers[h]]
    assert k==h+1 and max(r)<=n and is_sidon(r)
    if row['method']=='ET':
        value=m*k*k-(n+m-1)*(k+m-1)
        assert m>=1 and value==recorded>0
    else:
        assert row['method']=='pair_count' and m==0
        assert recorded==k*(k-1)//2-(n-1)>0
assert max(row['n'] for row in exact)==218
expected_intervals=[(1,1,1),(2,3,2),(4,6,3),(7,10,4),(12,15,5),
                    (18,21,6),(26,29,7),(35,39,8),(45,49,9),(56,62,10),
                    (73,76,11),(86,91,12),(107,109,13),(217,218,18)]
assert [(r['n'],r['h']) for r in exact]==[(n,k) for lo,hi,k in expected_intervals for n in range(lo,hi+1)]

# Each prefix endpoint M has every n<=M checked; the first excluded N is
# also recomputed.  These are endpoints of the METHOD, not claims about h.
prefixes=read_csv('analytic_prefixes.csv')
assert len(prefixes)==9
for i,row in enumerate(prefixes):
    assert row['c']==i
    M=row['last_n']; bad=row['first_uncertified_n']
    assert M+1==bad
    for n in range(1,M+1):
        assert relaxed_upper(n)-isqrt(n)<=i
    assert relaxed_upper(bad)-isqrt(bad)>i
    assert row['relaxation_upper']==relaxed_upper(bad)
    assert row['floor_sqrt']==isqrt(bad)
    assert row['relaxation_slack']==relaxed_upper(bad)-isqrt(bad)

print('OK: 14 lower rulers checked; 54 exact h values checked (max N=218).')
print('OK: 112 fixed-m upper certificates checked; four c claims are sharp.')
print('OK: all 9 analytic prefix endpoints rechecked over N=1..3358.')
