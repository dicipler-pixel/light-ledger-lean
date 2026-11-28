#!/usr/bin/env python3
"""Exact integer conversion of A003022 to h(N) comparisons. No floats."""
import argparse,csv,json,math
from pathlib import Path


def load_a003022(path):
    a={1:0}
    for line in Path(path).read_text().splitlines():
        if not line or line.startswith('#'):continue
        n,val=map(int,line.split())
        if n in a:assert a[n]==val
        a[n]=val
    assert sorted(a)==list(range(1,29))
    assert all(a[n]<a[n+1] for n in range(1,28))
    return a


def lower_order(a,N):
    return max(n for n,L in a.items() if L<=N-1)


def exact_h(a,N):
    # A003022 is available only through order 28.  Deleting an endpoint of
    # a (k+1)-mark ruler of length L leaves a k-mark ruler of length <=L-1,
    # hence a(k+1)>=a(k)+1.  Thus absence of order 29 is also certified at
    # N=a(28)+1, the largest N at which this table determines h exactly.
    return lower_order(a,N) if N<=a[28]+1 else None


def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('--json',default='constructions256.json')
    ap.add_argument('--bfile',default='A003022-b003022.txt')
    ap.add_argument('--csv',default='construction_summary.csv')
    ap.add_argument('--markdown',default='comparison_small.md')
    args=ap.parse_args()
    a=load_a003022(args.bfile)
    records=json.load(open(args.json))
    rows=[]
    for r in records:
        k,N,v=r['size'],r['N'],r['period']
        assert N<=v
        hN=exact_h(a,N); hv=exact_h(a,v)
        lowN=max(k,lower_order(a,N)); lowv=max(k,lower_order(a,v))
        minN=a[k]+1 if k in a else None
        row=dict(construction=r['construction'],q=r['q'],p=r['p'],m=r['m'],
                 size=k,period_v=v,N_naive=v,N_star=N,diameter_star=N-1,
                 interval_saving=v-N,k_squared_minus_N_star=k*k-N,
                 floor_sqrt_N_star=math.isqrt(N),
                 best_unit=r['best_unit'],best_start=r['best_start'],
                 unit_multipliers_checked=r['unit_multipliers_checked'],
                 tabulated_a_k=(a[k] if k in a else ''),
                 tabulated_min_N_for_k=(minN if minN else ''),
                 N_star_minus_tabulated_min_N=(N-minN if minN else ''),
                 h_at_N_star_from_A003022=(hN if hN is not None else ''),
                 deficit_h_minus_k_at_N_star=(hN-k if hN is not None else ''),
                 lower_bound_h_at_N_star=lowN,
                 h_at_naive_period_from_A003022=(hv if hv is not None else ''),
                 deficit_h_minus_k_at_naive_period=(hv-k if hv is not None else ''),
                 lower_bound_h_at_naive_period=lowv)
        if hN is not None:assert lowN==hN
        if hv is not None:assert lowv==hv
        if minN is not None:assert N>=minN  # a published conflict would stop here
        assert k*k>N  # exact, so k>sqrt(N) without evaluating a square root
        rows.append(row)
    with open(args.csv,'w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)

    small=[r for r in rows if r['q']<=27]
    lines=['# Small-$q$ comparison (tabulated values are not reproved here)','',
      '$a(k)$ denotes OEIS A003022; its tabulated range is $2\\le k\\le28$. '+
      '$N^*$ is the exact affine minimum found here, and $E=N^*-(a(k)+1)$. '+
      'A dash means the tabulated range does not determine $h(N)$.','',
      '| construction | $q$ | $k$ | period $v$ | $N^*$ | $E$ | $h(N^*)$ | $h(N^*)-k$ | lower bound at naive $N=v$ |',
      '|---|---:|---:|---:|---:|---:|---:|---:|---:|']
    for r in small:
        def val(key):return str(r[key]) if r[key]!='' else '—'
        hv=str(r['h_at_naive_period_from_A003022']) if r['h_at_naive_period_from_A003022']!='' else '$\\ge'+str(r['lower_bound_h_at_naive_period'])+'$'
        lines.append('| '+r['construction'].replace(' logarithmic set','').replace(' trace-zero hyperplane','')+
          f" | {r['q']} | {r['size']} | {r['period_v']} | {r['N_star']} | {val('N_star_minus_tabulated_min_N')} | {val('h_at_N_star_from_A003022')} | {val('deficit_h_minus_k_at_N_star')} | {hv} |")
    Path(args.markdown).write_text('\n'.join(lines)+'\n')

    singers=[r for r in small if r['construction'].startswith('Singer')]
    boses=[r for r in small if r['construction'].startswith('Bose')]
    for name,rr in [('Singer',singers),('Bose--Chowla',boses)]:
        exact=[r['q'] for r in rr if r['N_star_minus_tabulated_min_N']==0]
        misses=[(r['q'],r['N_star_minus_tabulated_min_N']) for r in rr if r['N_star_minus_tabulated_min_N']!=0]
        print(name,'zero diameter overhead q:',exact)
        print(name,'positive diameter overhead (q,E):',misses)
    exactcard=[r for r in small if r['h_at_N_star_from_A003022']!='']
    nonzero=[(r['construction'],r['q'],r['deficit_h_minus_k_at_N_star']) for r in exactcard if r['deficit_h_minus_k_at_N_star']!=0]
    print('Optimized constructions with N* at most 586:',len(exactcard))
    print('Nonzero exact h(N*)-k values:',nonzero)
    print('PASS: exact integer comparisons; CSV rows:',len(rows))

if __name__=='__main__':main()
