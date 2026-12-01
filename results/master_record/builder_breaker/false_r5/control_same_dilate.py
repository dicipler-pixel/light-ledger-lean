# SCRIPT: CONTROL_SAME_DILATE
# Item 1, the control first. The "half the cost" reading of the doubling fixed point says: a window centred on the
# fixed point 0 needs only its odd sites empty, so its emptiness costs about half as much as an ordinary window.
# Treated here as a MODEL TO TEST. Inside the SAME dilate image u*D' (every image), with the SAME window length l mean
# gaps and the SAME deletion budget m (marks allowed inside), compare
#   centre window  (-l mu/2, l mu/2) around the fixed point 0, against
#   off-centre windows of the same length at 8 fixed generic centres z (far from 0 and from the period-2,3,4 points
#   j v/3, j v/7, j v/15, where weaker doubling resonances sit),
# for the real set and for all dilates of ONE random union of full doubling orbits (rinv, 2 seeds: symmetry kept, Sidon
# removed), and against two models: (P) independent marks, Poisson(l); (CP) the half-cost model: odd sites independent
# with density 1/2 per mean gap, each odd mark x forcing its doubles 2x, 4x, ... inside the window (compound Poisson).
# Readings per l: P(N <= m) for m = 0, 1, 2, 4 (centre / off-centre / model); the cost ratio
# [-ln P_centre(N=0)] / [-ln P_off(N=0)] (half-cost model: 1/2); dispersion Var/mean of N (CP model: 3 for long windows).
import numpy as np, subprocess, sys, math
BE='/home/claude/bb/false_r2/break_eye'
L_LIST=(2,4,6,8,10,12); MS=(0,1,2,4)
def units(v,o):
    seen=np.zeros(v,bool); g=np.gcd(np.arange(v,dtype=np.int64),v); us=[]
    for u in range(1,v):
        if seen[u] or g[u]!=1: continue
        w=u
        for j in range(o): seen[w]=True; seen[v-w]=True; w=w*2%v
        us.append(u)
    return np.array(us,dtype=np.int64)
def counts(S,v,us,centres,mu):
    out={l:{'c':[],'o':[]} for l in L_LIST}
    for s in range(0,len(us),1500):
        X=np.sort((us[s:s+1500,None]*S[None,:])%v,axis=1); n=X.shape[1]
        XX=np.concatenate([X-v,X,X+v],axis=1)
        for l in L_LIST:
            h=l*mu/2
            for key,zs in (('c',[0]),('o',centres)):
                cs=[]
                for z in zs:
                    lo=np.array([np.searchsorted(r,z-h,side='right') for r in XX]); hi=np.array([np.searchsorted(r,z+h,side='left') for r in XX])
                    cs.append(hi-lo)
                out[l][key].append(np.stack(cs,axis=1))
    return {l:{k_:np.concatenate(out[l][k_]) for k_ in ('c','o')} for l in L_LIST}
def cp_model(l,rng,n=400000):
    # odd sites on (-l/2, l/2): Poisson(l/2) roots, uniform; a root at |x| = s carries 1 + floor(log2(l/(2s))) marks
    r=rng.poisson(l/2,n); tot=r.sum(); s=rng.uniform(0,l/2,tot)
    c=1+np.floor(np.log2((l/2)/s)).astype(int); idx=np.repeat(np.arange(n),r)
    return np.bincount(idx,weights=c,minlength=n)
fam,q=sys.argv[1],int(sys.argv[2]); nseed=int(sys.argv[3]); m2=int(round(math.log2(q)))
v=q*q+q+1 if fam=='S' else q*q-1
D=np.array(subprocess.run([BE,fam,str(q),'2',str(m2),'dump','1'],capture_output=True,text=True).stdout.split(),dtype=np.int64)
k=len(D); mu=v/k
o=1; t=2%v
while t!=1: t=t*2%v; o+=1
us=units(v,o)
rng=np.random.default_rng(5); bad=[0]+[j*v/3 for j in (1,2)]+[j*v/7 for j in range(1,7)]+[j*v/15 for j in range(1,15)]
centres=[]
while len(centres)<8:
    z=int(rng.integers(0,v)); d=min(min(abs(z-b),v-abs(z-b)) for b in bad)
    if d>60*mu: centres.append(z)
seen=np.zeros(v,bool); full=[]
for x in range(1,v):
    if seen[x]: continue
    oo=[x]; seen[x]=True; y=2*x%v
    while y!=x: seen[y]=True; oo.append(y); y=2*y%v
    if len(oo)==o: full.append(oo)
sets=[('real',D)]
for s in range(nseed):
    r2=np.random.default_rng(300+s); N=round(k/o); sets.append(('rinv%d'%s,np.concatenate([np.array(full[i],dtype=np.int64) for i in r2.choice(len(full),N,replace=False)])))
print("%s q=%d images %d, k=%d, orbit length %d, centres %s"%(fam,q,len(us),k,o,[round(z/mu,1) for z in centres]),flush=True)
mrng=np.random.default_rng(9)
for lab,S in sets:
    C=counts(S,v,us,centres,v/len(S))
    for l in L_LIST:
        c=C[l]['c'][:,0]; off=C[l]['o'].ravel(); md=cp_model(l,mrng)
        pc=[(c<=m).mean() for m in MS]; po=[(off<=m).mean() for m in MS]; pm=[(md<=m).mean() for m in MS]
        pois=[sum(math.exp(-l)*l**j/math.factorial(j) for j in range(m+1)) for m in MS]
        ratio=(-math.log(pc[0])/-math.log(po[0])) if pc[0]>0 and po[0]>0 else float('nan')
        # paired, same dilate: fraction of images where the centre window has fewer marks than the mean off-centre window
        paired=float((c<C[l]['o'].mean(axis=1)).mean())
        print("  %-6s l=%2d | P(N<=m) m=0,1,2,4: centre %s | off-centre %s | half-cost model %s | Poisson %s | cost ratio centre/off %.3f (model 0.5) | dispersion centre %.2f off %.2f model %.2f | same-dilate: centre fewer marks in %.3f of images"%(
            lab,l," ".join("%.2e"%x for x in pc)," ".join("%.2e"%x for x in po)," ".join("%.2e"%x for x in pm)," ".join("%.2e"%x for x in pois),
            ratio,c.var()/c.mean(),off.var()/off.mean(),md.var()/md.mean(),paired),flush=True)
