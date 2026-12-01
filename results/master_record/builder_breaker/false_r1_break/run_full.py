# SCRIPT: RUN_FULL
# Drives break_eye in full mode over three dense Sidon families (Singer S, Bose-Chowla B, Ruzsa R)
# and many characteristics; one JSON line per run into full.jsonl. Images capped at 150000 (random order) for big prime q.
import subprocess, json, concurrent.futures as cf, time
def pp(q):
    for p in range(2,q+1):
        if q%p==0:
            m,t=0,q
            while t%p==0: t//=p; m+=1
            return (p,m) if t==1 else None
S=[16,32,64,128,256,512,1024,2048, 27,81,243,729,2187, 25,125,625, 49,343, 121,169,289,361,529,841,961, 101,127,251,257,509,521,1021,1031,2039,2053]
B=[16,32,64,128,256,512,1024,2048, 27,81,243,729, 25,125,625, 49,343, 121,169, 101,251,509,1021,2039]
R=[101,251,509,1021,2039]
jobs=[('S',q) for q in S]+[('B',q) for q in B]+[('R',q) for q in R]
def run(j):
    f,q=j; p,m=pp(q); t=time.time()
    r=subprocess.run(['./break_eye2',f,str(q),str(p),str(m),'full','5','150000'],capture_output=True,text=True)
    return (r.stdout.strip() or json.dumps({'fam':f,'q':q,'err':r.stderr[-300:]})), time.time()-t, j
import os
done=set()
if os.path.exists('full.jsonl'):
    for l in open('full.jsonl'):
        d=json.loads(l)
        if 'err' not in d: done.add((d['fam'],d['q']))
jobs=[j for j in jobs if j not in done]
out=open('full.jsonl','a')
with cf.ThreadPoolExecutor(2) as ex:
    for line,dt,j in ex.map(run,jobs):
        out.write(line+'\n'); out.flush(); print(j,round(dt,1),flush=True)
