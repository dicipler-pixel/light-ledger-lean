# SCRIPT: RUN_OCC
# Window-count moments for three dense Sidon families against hypergeometric (random k-subset) values:
# does the third/fourth-moment shortfall and the vacancy shortfall at t=6 belong to Singer, or to every dense Sidon set,
# and does it shrink like 1/L as q grows (finite-size Sidon effect) or persist?
import subprocess, json, math
from math import comb
def pp(q):
    for p in range(2,q+1):
        if q%p==0:
            m,t=0,q
            while t%p==0: t//=p; m+=1
            return (p,m) if t==1 else None
def ff(n,j):
    r=1
    for i in range(j): r*=(n-i)
    return r
jobs=[('S',q) for q in (101,127,251,509,1021)]+[('B',q) for q in (101,251,509,1021)]+[('R',q) for q in (101,251,509,1021)]
out=open('occ.jsonl','w')
for f,q in jobs:
    p,m=pp(q); cap = 300 if q<500 else 120
    r=subprocess.run(['./break_eye2',f,str(q),str(p),str(m),'occ','3',str(cap)],capture_output=True,text=True).stdout.strip().split('\n')
    for line in r:
        d=json.loads(line); v,k=d['v'],d['k']
        for row in d['rows']:
            L=row['L']; hyp=[ff(L,j)*ff(k,j)/ff(v,j) for j in (1,2,3,4)]
            row['ratio']=[row['m'][j]/hyp[j] for j in range(4)]
            # vacancy for a random k-subset: C(v-L,k)/C(v,k)
            lv=sum(math.log(v-L-i)-math.log(v-i) for i in range(k)); row['vac_hyp']=math.exp(lv); row['vac_ratio']=row['vac']/row['vac_hyp']
        out.write(json.dumps(d)+'\n'); out.flush()
        print(f,q,d['which'],d['nimg'],' '.join('t%d:[%s] vac %.3f'%(row['t'],','.join('%.4f'%x for x in row['ratio'][2:]),row['vac_ratio']) for row in d['rows'] if row['t'] in (1,2,4,6)),flush=True)
