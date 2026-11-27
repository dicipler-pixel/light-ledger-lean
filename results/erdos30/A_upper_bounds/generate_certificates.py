#!/usr/bin/env python3
"""Generate exact integer certificates for finite Erdos--Turan consequences."""
from math import isqrt
import csv
import json

# Candidate rulers starting at 0, transcribed from OEIS A106683.  Their
# Sidon property is checked independently; optimality is NEVER assumed.
RULERS = {
  1: [0],
  2: [0,1],
  3: [0,1,3],
  4: [0,1,4,6],
  5: [0,1,4,9,11],
  6: [0,1,4,10,12,17],
  7: [0,1,4,10,18,23,25],
  8: [0,1,4,9,15,22,32,34],
  9: [0,1,5,12,25,27,35,41,44],
 10: [0,1,6,10,23,26,34,41,53,55],
 11: [0,1,4,13,28,33,47,54,64,70,72],
 12: [0,2,6,24,29,40,43,55,68,75,76,85],
 13: [0,2,5,25,37,43,59,70,85,89,98,99,106],
 18: [0,2,10,22,53,56,82,83,89,98,130,148,153,167,188,192,205,216]
}

# (label,c,first N,last N, N at which an explicit ruler proves sharpness).
GROUPS = [
    ('sharp_prefix_c1',1,1,6,2),
    ('sharp_prefix_c2',2,1,21,7),
    ('sharp_prefix_c3',3,1,62,35),
    ('sharp_interval_c4',4,196,218,217),
]
EXPECTED_EXACT_INTERVALS = [
    (1,1,1),(2,3,2),(4,6,3),(7,10,4),(12,15,5),(18,21,6),
    (26,29,7),(35,39,8),(45,49,9),(56,62,10),(73,76,11),
    (86,91,12),(107,109,13),(217,218,18)
]


def g(n,m,k):
    """Cauchy--Schwarz residual: every actual k-mark Sidon set has g<=0."""
    return m*k*k - (n+m-1)*(k+m-1)


def first_m(n,k):
    """Find a short certificate forbidding k and all larger cardinalities."""
    # This range is merely where we look; failure is never used as a proof.
    for m in range(1,n+1):
        value = g(n,m,k)
        if value > 0:
            return m,value
    return None


def relaxed_upper(n):
    """Exact evaluation of the continuous-m ET relaxation plus pair count."""
    if n < 1:
        return 0
    if n == 1:
        return 1
    best = 1
    for k in range(2,n+1):
        if k*(k-1)//2 > n-1:
            break
        lhs = k*k - n - k + 2
        admissible = lhs <= 0 or lhs*lhs <= 4*(n-1)*(k-1)
        if admissible:
            best = k
    return best


def write_csv(name,fields,rows):
    with open(name,'w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=fields,lineterminator='\n')
        w.writeheader()
        w.writerows(rows)


def main():
    for k,r in RULERS.items():
        assert len(r)==k and r==sorted(r) and r[0]==0
        d=[r[j]-r[i] for i in range(k) for j in range(i+1,k)]
        assert len(set(d))==len(d)
    with open('rulers.json','w') as f:
        json.dump({str(k):v for k,v in RULERS.items()},f,indent=2,sort_keys=True)
        f.write('\n')

    rows=[]
    for label,c,lo,hi,sharp_n in GROUPS:
        ksharp=len(RULERS[{1:2,2:4,3:8,4:18}[c]])
        assert ksharp-isqrt(sharp_n)==c
        for n in range(lo,hi+1):
            k=isqrt(n)+c+1
            cert=first_m(n,k)
            assert cert is not None,(label,n,k)
            m,value=cert
            rows.append(dict(label=label,c=c,n=n,bound=k-1,k=k,m=m,g=value))
    fields=['label','c','n','bound','k','m','g']
    write_csv('uniform_c_certificates.csv',fields,rows)

    exact=[]
    intervals=[]
    for k in sorted(RULERS):
        r=RULERS[k]
        start=max(r)+1
        n=start
        while True:
            cert=first_m(n,k+1)
            if cert is None:
                # The distinct-difference count is a separate elementary
                # certificate (needed at N=10, k+1=5).
                excess=(k+1)*k//2-(n-1)
                if excess<=0:
                    break
                exact.append(dict(n=n,h=k,witness_order=k,method='pair_count',
                                  m=0,k=k+1,g=excess))
            else:
                m,value=cert
                exact.append(dict(n=n,h=k,witness_order=k,method='ET',
                                  m=m,k=k+1,g=value))
            n+=1
        if n>start:
            intervals.append((start,n-1,k))
    assert intervals==EXPECTED_EXACT_INTERVALS, intervals
    assert len(exact)==54
    write_csv('exact_h_certificates.csv',['n','h','witness_order','method','m','k','g'],exact)

    prefixes=[]
    for c in range(9):
        n=1
        while relaxed_upper(n)-isqrt(n)<=c:
            n+=1
        assert n<=10000
        prefixes.append(dict(c=c,last_n=n-1,first_uncertified_n=n,
                             relaxation_upper=relaxed_upper(n),
                             floor_sqrt=isqrt(n),
                             relaxation_slack=relaxed_upper(n)-isqrt(n)))
    write_csv('analytic_prefixes.csv',
              ['c','last_n','first_uncertified_n','relaxation_upper',
               'floor_sqrt','relaxation_slack'],prefixes)

    summary={
        'exact_h_point_count':len(exact),
        'exact_h_intervals':[{'first_n':a,'last_n':b,'h':k} for a,b,k in intervals],
        'largest_N_with_exact_h':max(x['n'] for x in exact),
        'uniform_certificate_row_count':len(rows),
        'sharp_witnesses':{},
        'analytic_prefixes':prefixes,
        'arithmetic':'Python arbitrary-precision integers and math.isqrt only; no floats'
    }
    for c,n in [(1,2),(2,7),(3,35),(4,217)]:
        r=[x+1 for x in RULERS[{1:2,2:4,3:8,4:18}[c]]]
        diffs=sorted(r[j]-r[i] for i in range(len(r)) for j in range(i+1,len(r)))
        assert len(diffs)==len(set(diffs)) and len(r)-isqrt(n)==c and max(r)<=n
        summary['sharp_witnesses'][str(n)]={'marks':r,'size_minus_floor_sqrt':c,
                                           'sorted_distinct_differences':diffs}
    with open('summary.json','w') as f:
        json.dump(summary,f,indent=2,sort_keys=True)
        f.write('\n')
    print(json.dumps({'exact_h_points':len(exact),'exact_h_intervals':len(intervals),
                      'largest_exact_N':summary['largest_N_with_exact_h'],
                      'uniform_rows':len(rows),'prefixes':prefixes},indent=2))

if __name__=='__main__':
    main()
