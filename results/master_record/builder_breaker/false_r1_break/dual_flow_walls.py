# SCRIPT: DUAL_FLOW_WALLS
# Owner's direction (push and pull from both sides, back-reaction across the multiplier orbit), read at the
# doubling fixed point of q = 2^m Singer sets, with signed walls.
# Derived model (Poisson heuristic on the free positions, see BREAK_FALSE_R1.md section 7):
#   right wall b of the fixed-point gap is odd; even positions in (b, 2b) are forbidden (their halves lie in the gap),
#   so beyond b the density is halved (PUSH out, odd arrival A ~ Exp(mean 2 mu)); but 2b is a forced echo mark at
#   distance exactly b (PULL in). Outer gap O_b = min(A, b).  E[O_b | b] = 2mu(1 - exp(-b/(2mu))); unconditionally
#   with b ~ Exp(2mu): E[O_b] = mu (push and pull cancel in the mean).
#   Echo mark 2b: inner gap (towards 0) = min(A', b)  [odd arrivals vs the wall b itself];
#   outer gap of 2b = min(A'', 2*O_b, 2b)  [odd arrivals, the doubled outer neighbour 2(b+O_b), the next echo 4b].
# Readings binned by b/mu, both walls (left wall read as mirror), Singer vs a random doubling-invariant set (rinv,
# random union of x2 orbits, same size) built here.
import numpy as np, math, subprocess, sys
def load(q):
    m=int(round(math.log2(q)))
    return np.array(subprocess.run(['./break_eye2','S',str(q),'2',str(m),'dump','1'],capture_output=True,text=True).stdout.split(),dtype=np.int64)
def rinv(v,k,rng):
    seen=np.zeros(v,bool); orbs=[]
    for a in range(1,v):
        if seen[a]: continue
        o=[];w=a
        while not seen[w]: seen[w]=True; o.append(w); w=2*w%v
        orbs.append(o)
    return orbs
def readings(sets,v,k):
    mu=v/k; rows=[]
    for x in sets:
        x=np.sort(x); n=len(x)
        for side in (0,1):
            y = x if side==0 else np.sort((v-x)%v)   # mirror: left wall becomes right wall
            b=int(y[0]); Ob=int(y[1]-y[0])
            i2=np.searchsorted(y,2*b%v); 
            if i2<n and y[i2]==2*b%v and 2*b<v//2:
                inner2=int(y[i2]-y[i2-1]); outer2=int((y[i2+1] if i2+1<n else y[0]+v)-y[i2])
            else: inner2=outer2=-1
            rows.append((b/mu,Ob/mu,inner2/mu,outer2/mu,(Ob==b)))
    return np.array(rows)
rng=np.random.default_rng(11)
for q in [int(a) for a in sys.argv[1:]]:
    v=q*q+q+1;k=q+1;mu=v/k; D=load(q)
    us=[u for u in rng.integers(1,v,4000) if math.gcd(int(u),v)==1][:3000]
    S=readings([(u*D)%v for u in us],v,k)
    orbs=rinv(v,k,rng); RI=[]
    for t in range(1500):
        idx=rng.permutation(len(orbs)); sel=[];n=0
        for j in idx:
            if n+len(orbs[j])>k+20: 
                if n>=k-20: break
                continue
            sel+=orbs[j]; n+=len(orbs[j])
        RI.append(np.array(sel,dtype=np.int64))
    R=readings(RI,v,len(RI[0]))
    print("q=%d  overall mean outer gap at fixed-point wall: Singer %.3f  rinv %.3f  (model 1.000); P(outer = echo 2b): Singer %.3f rinv %.3f (model 1/2)"%(q,S[:,1].mean(),R[:,1].mean(),S[:,4].mean(),R[:,4].mean()))
    print("   b/mu bin   n    E[O_b] Singer   rinv    model 2(1-e^{-b/2})   | echo 2b: inner Singer (model E[min(A,b)])  outer Singer")
    for lo,hi in ((0,0.5),(0.5,1),(1,2),(2,3),(3,5),(5,8),(8,99)):
        mS=(S[:,0]>=lo)&(S[:,0]<hi); mR=(R[:,0]>=lo)&(R[:,0]<hi)
        bb=S[mS,0]; model=np.mean(2*(1-np.exp(-bb/2))) if len(bb) else float('nan')
        ok=mS&(S[:,2]>=0); inner_model=np.mean(2*(1-np.exp(-S[ok,0]/2))) if ok.sum() else float('nan')
        print("   [%g,%g)  %5d   %.3f          %.3f    %.3f                 | %.3f (%.3f)   %.3f"%(lo,hi,mS.sum(),S[mS,1].mean() if mS.sum() else float('nan'),R[mR,1].mean() if mR.sum() else float('nan'),model,
              S[ok,2].mean() if ok.sum() else float('nan'),inner_model,S[ok,3].mean() if ok.sum() else float('nan')))
