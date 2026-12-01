# SCRIPT: RUN_DEFICIENCY_SWEEP
# Drives deficiency_eye over prime powers q; writes deficiency.jsonl.
import subprocess, json
import concurrent.futures as cf
def factor_pp(q):
    for p in range(2, q+1):
        if q % p == 0:
            m, t = 0, q
            while t % p == 0: t//=p; m+=1
            return (p, m) if t == 1 else None
qs=[q for q in range(16,401) if factor_pp(q)]+[521,625,729,733,961,967,1024,1031,1369,2048]
def run(q):
    p,m=factor_pp(q)
    return subprocess.run(['./deficiency_eye',str(q),str(p),str(m),'11','0'],capture_output=True,text=True).stdout.strip()
with open('deficiency.jsonl','w') as out, cf.ThreadPoolExecutor(2) as ex:
    for line in ex.map(run,qs): out.write(line+'\n'); out.flush()
