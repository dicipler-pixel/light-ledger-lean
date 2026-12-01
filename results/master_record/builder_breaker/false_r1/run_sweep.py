# SCRIPT: RUN_SWEEP
# Drives singer_bubble_eye over many prime powers q; writes one JSON line per q to sweep.jsonl.
import subprocess, sys, json, os
def factor_pp(q):
    for p in range(2, q+1):
        if q % p == 0:
            m, t = 0, q
            while t % p == 0: t//=p; m+=1
            return (p, m) if t == 1 else None
def isprime(n): return n>1 and all(n%d for d in range(2,int(n**.5)+1))
qs = [q for q in range(2, 401) if factor_pp(q)]
qs += [409,512,521,625,641,729,733,841,853,961,967,1024,1031,1327,1331,1369,1373,1681,1693,2048,2053,2187,2179]
occ_max = 211
out = open('sweep.jsonl','w')
import concurrent.futures as cf
def run(q):
    p,m = factor_pp(q)
    r = subprocess.run(['./singer_bubble_eye',str(q),str(p),str(m),'7','1' if q<=occ_max else '0'],capture_output=True,text=True)
    return r.stdout.strip() or json.dumps({'q':q,'err':r.stderr})
with cf.ThreadPoolExecutor(2) as ex:
    for line in ex.map(run, qs):
        out.write(line+'\n'); out.flush()
