# SCRIPT: TAIL_HINTS
# The two ~2 standard deviation hints of the round-4 build, retested with more seeds and at q = 4096:
#   (a) Singer fixed-point gap tail at 16 mean gaps (real 110 against the orbit law 134.5 at q = 2048);
#   (b) push-pull P(a>s, b>s)/(P(a>s)P(b>s)) at s = 8 (real 0.59 / 0.56 against about 0.87-0.90).
# Null: ALL dilate images of ONE random union of full doubling orbits with exactly k marks (rinv), several seeds.
# Read: real counts at x = 8, 12, 16, 20 and the push-pull at s = 6, 8, 10, against the seed mean and seed sd;
# z = (real - mean) / sd over seeds (the seed spread includes the dilate correlation that Poisson errors miss).
# "Backwards" reading: the same statistics at the antipode-free control point v/3 is not used; instead the
# sign of each deficit is reported per seed so a one-sided pattern can be seen.
import numpy as np, subprocess, sys, math, itertools
BE='/home/claude/bb/false_r2/break_eye'
def orbits(v,p):
    seen=np.zeros(v,bool); out=[]
    for x in range(1,v):
        if seen[x]: continue
        o=[]; y=x
        while not seen[y]: seen[y]=True; o.append(y); y=y*p%v
        out.append(o)
    return out
def units(v,o):
    seen=np.zeros(v,bool); g=np.gcd(np.arange(v,dtype=np.int64),v); us=[]
    for u in range(1,v):
        if seen[u] or g[u]!=1: continue
        w=u
        for j in range(o): seen[w]=True; seen[v-w]=True; w=w*2%v
        us.append(u)
    return np.array(us,dtype=np.int64)
def stats(S,v,us):
    k=len(S); mu=v/k; A=[];B=[]
    for s in range(0,len(us),3000):
        X=(us[s:s+3000,None]*S[None,:])%v; B.append(X.min(1)); A.append(v-X.max(1))
    a=np.concatenate(A)/mu; b=np.concatenate(B)/mu; G=a+b
    tail=[int((G>x).sum()) for x in (8,12,16,20)]
    pp=[]
    for s in (6,8,10):
        pa=(a>s).mean(); pb=(b>s).mean(); pab=((a>s)&(b>s)).mean()
        pp.append(pab/(pa*pb) if pa*pb>0 else float('nan'))
    return tail,pp
fam,q,nseed=sys.argv[1],int(sys.argv[2]),int(sys.argv[3])
v=q*q+q+1 if fam=='S' else q*q-1; k=q+1 if fam=='S' else q; m=int(round(math.log2(q)))
D=np.array(subprocess.run([BE,fam,str(q),'2',str(m),'dump','1'],capture_output=True,text=True).stdout.split(),dtype=np.int64)
o=1; t=2%v
while t!=1: t=t*2%v; o+=1
us=units(v,o)
rt,rp=stats(D,v,us)
O=orbits(v,2); L=max(len(z) for z in O); full=[z for z in O if len(z)==L]; short=[z for z in O if len(z)<L]
nfull=k//L; rem=k-nfull*L; sz=[len(z) for z in short]; found=()
for r in range(4):
    c=next((cm for cm in itertools.combinations(range(len(short)),r) if sum(sz[i] for i in cm)==rem),None)
    if c is not None: found=c; break
T=[];P=[]
for seed in range(1,nseed+1):
    rng=np.random.default_rng(100+seed)
    S=np.array([x for i in rng.choice(len(full),nfull,replace=False) for x in full[i]]+[x for i in found for x in short[i]],dtype=np.int64)
    tt,pq=stats(S,v,us); T.append(tt); P.append(pq)
    print("  seed %d: tail %s push-pull %s"%(seed,tt,["%.2f"%z for z in pq]),flush=True)
T=np.array(T,float); P=np.array(P,float)
print("%s q=%d images %d, rinv size %d, %d seeds"%(fam,q,len(us),len(S),nseed))
for i,x in enumerate((8,12,16,20)):
    mu_,sd_=T[:,i].mean(),T[:,i].std(ddof=1)
    print("  G0 > %d mean gaps: real %d ; rinv mean %.1f sd %.1f ; z %.2f ; seeds below real: %d of %d"%(x,rt[i],mu_,sd_,(rt[i]-mu_)/sd_ if sd_>0 else float('nan'),int((T[:,i]<rt[i]).sum()),nseed))
for i,s in enumerate((6,8,10)):
    col=P[:,i][~np.isnan(P[:,i])]
    if len(col)>1:
        print("  push-pull s=%d: real %.2f ; rinv mean %.2f sd %.2f ; z %.2f ; seeds below real %d of %d"%(s,rp[i],col.mean(),col.std(ddof=1),(rp[i]-col.mean())/col.std(ddof=1),int((col<rp[i]).sum()),len(col)))
