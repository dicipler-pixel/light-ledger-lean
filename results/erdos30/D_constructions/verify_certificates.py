#!/usr/bin/env python3
"""Independent checker for constructions*.json (stdlib, integers only).

This does not import the finite-field generator.  It checks the published
integer witnesses, the full modular Singer/Bose certificates, reconstruction
of every chosen affine image, and minimality over ALL unit multipliers.
"""
import argparse, json, math


def sidon_by_sums_and_differences(A):
    k=len(A)
    assert A == sorted(A) and len(set(A)) == k
    sums=set(); diffs=set()
    for i,a in enumerate(A):
        for b in A[:i]:
            assert a-b not in diffs
            diffs.add(a-b)
        for b in A[:i+1]:
            assert a+b not in sums
            sums.add(a+b)
    assert len(diffs)==k*(k-1)//2
    assert len(sums)==k*(k+1)//2


def check_record(r):
    q,k,v=r['q'],r['size'],r['period']
    D=r['original_D']
    assert len(D)==k and len(set(D))==k and all(0<=d<v for d in D)
    if r['construction'].startswith('Singer'):
        assert k==q+1 and v==q*q+q+1
        seen=[False]*v
        for a in D:
            for b in D:
                if a!=b:
                    d=(a-b)%v
                    assert d!=0 and not seen[d]
                    seen[d]=True
        assert all(seen[1:])
    else:
        assert r['construction'].startswith('Bose') and k==q and v==q*q-1
        seen=[False]*v
        for i,a in enumerate(D):
            for b in D[:i+1]:
                s=(a+b)%v
                assert not seen[s]
                seen[s]=True
        assert sum(seen)==k*(k+1)//2

    u,start=r['best_unit'],r['best_start']
    assert 1<=u<v and math.gcd(u,v)==1 and 0<=start<v
    R=sorted((u*d-start)%v for d in D)
    assert R==r['best_residues'] and R[0]==0
    A=[x+1 for x in R]
    assert A==r['witness'] and max(A)==r['N']==r['diameter']+1
    assert min(A)==1 and max(A)-min(A)==r['diameter']
    sidon_by_sums_and_differences(A)

    # Independent exhaustive brute force.  For each u, taking the largest
    # circular gap is equivalent to scanning all rotations because every
    # rotation has diameter v minus its wrap-around gap.
    minimum=None; units=0
    for u in range(1,v):
        if math.gcd(u,v)!=1: continue
        units+=1
        arr=sorted((u*d)%v for d in D)
        gaps=[arr[i+1]-arr[i] for i in range(k-1)]+[arr[0]+v-arr[-1]]
        diameter=v-max(gaps)
        if minimum is None or diameter<minimum: minimum=diameter
    assert units==r['unit_multipliers_checked']
    assert minimum==r['diameter']


def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('json',nargs='?',default='constructions256.json')
    args=ap.parse_args()
    records=json.load(open(args.json))
    qseen=set(); pairchecks=0; unitchecks=0
    for r in records:
        check_record(r); qseen.add(r['q'])
        pairchecks+=r['size']*(r['size']-1)//2
        unitchecks+=r['unit_multipliers_checked']
    assert len(records)==2*len(qseen)
    print(f'PASS: {len(records)} constructions at {len(qseen)} prime powers; '
          f'max q={max(qseen)}; {pairchecks} integer positive-difference checks; '
          f'{unitchecks} complete unit-multiplier scans.')
    print('Each witness passed both integer-sum and integer-difference checks; '
          'each original modular certificate and affine minimum passed independently.')

if __name__=='__main__': main()
