# SCRIPT: CUMULANT_EYE
# Target (3): Conjecture R3 of the round-5 rebuild says the cubic vacancy term c t^3/q IS the third factorial cumulant
# of the window count. Test it directly. For the (u, a) ensemble (dilate images u, ALL translates a) and window length
# L = ceil(t v / k), the factorial moments are exact sums over the sorted marks x_i of each image:
#     E[(N)_j] = (j! / v) * sum_i sum_{b >= j-1} C(b-1, j-2) * (L - (x_{i+b} - x_i))_+          (j >= 2),
# because an ordered j-tuple is a set of j marks times j!, a set is (first mark i, last mark i+b, j-2 of the b-1 marks
# between), and the number of window starts holding the set is (L - span)_+. E[N] = k L / v exactly.
# "Far" restricts the window starts to those whose centre is more than R from the resonance points (same zones and R as
# the round-5 break's WINDOW_EYE), normalised by the far share of starts.
# Then the factorial cumulants kappa_2 = E(N)_2 - E(N)^2, kappa_3 = E(N)_3 - 3 E(N)_2 E(N) + 2 E(N)^3,
# kappa_4 = E(N)_4 - 4 E(N)_3 E(N) - 3 E(N)_2^2 + 12 E(N)_2 E(N)^2 - 6 E(N)^4, the same for the hypergeometric model
# (E(N)_j = L_(j) k_(j) / v_(j), falling factorials), and the vacancy prediction
#     ln P(N=0) - ln P_hyp(N=0) = sum_j (-1)^j (kappa_j - kappa_j_hyp) / j!       (log of E(1+z)^N at z = -1),
# truncated after j = 3 and after j = 4, against the measured far vacancy ratio (round-5 break window_sweep.jsonl).
# Why this tests R3: if the cubic term is the third cumulant, the j = 3 truncation alone reproduces -c t^3/q; if the
# sign of kappa_3 - kappa_3_hyp is the wrong one, R3 fails at the root.
# Usage: python3 cumulant_eye.py FAM q src maximg   (src = real or a rinv seed number, as in WINDOW_EYE)
import numpy as np, subprocess, sys, math, json, itertools
BE='/home/claude/bb/false_r2/break_eye'
def pp(q):
    for p in range(2,q+1):
        if q%p==0:
            m,t=0,q
            while t%p==0: t//=p; m+=1
            return p,m
fam,q,src=sys.argv[1],int(sys.argv[2]),sys.argv[3]; maximg=int(sys.argv[4])
TS=[4.0,6.0,8.0,10.0,12.0]
p,mexp=pp(q); v=q*q+q+1 if fam=='S' else q*q-1
D=np.array(subprocess.run([BE,fam,str(q),str(p),str(mexp),'dump','1'],capture_output=True,text=True).stdout.split(),dtype=np.int64)
k=len(D)
if src!='real':   # identical construction to WINDOW_EYE's dilate null
    seed=int(src); rng=np.random.default_rng(1000+seed)
    seen=np.zeros(v,bool); O=[]
    for x in range(1,v):
        if seen[x]: continue
        o=[]; y=x
        while not seen[y]: seen[y]=True; o.append(y); y=y*p%v
        O.append(o)
    Lm=max(len(o) for o in O); full=[o for o in O if len(o)==Lm]; short=[o for o in O if len(o)<Lm]
    nf=k//Lm; rem=k-nf*Lm; sz=[len(o) for o in short]; found=()
    for r in range(4):
        c=next((cm for cm in itertools.combinations(range(len(short)),r) if sum(sz[i] for i in cm)==rem),None)
        if c is not None: found=c; break
    D=np.array([x for i in rng.choice(len(full),nf,replace=False) for x in full[i]]+[x for i in found for x in short[i]],dtype=np.int64)
k=len(D); mu=v/k
o=1; tt=p%v
while tt!=1: tt=tt*p%v; o+=1
seen=np.zeros(v,bool); g=np.gcd(np.arange(v,dtype=np.int64),v); us=[]
for u in range(1,v):
    if seen[u] or g[u]!=1: continue
    w=u
    for j in range(o): seen[w]=True; seen[v-w]=True; w=w*p%v
    us.append(u)
us=np.array(us,dtype=np.int64)
if len(us)>maximg: us=np.random.default_rng(7).choice(us,maximg,replace=False)
zones=[0.0,v/3,2*v/3] if p==2 else ([0.0]+[j*v/(p-1) for j in range(1,p-1)] if p<=13 else [0.0])
R=min(100*mu,v/(4*len(zones))); nearfrac=len(zones)*2*R/v
B=int(max(TS)*1.0+8*math.sqrt(max(TS))+12)
S={(t,j,w):0.0 for t in TS for j in (2,3,4) for w in ('all','near')}
for s in range(0,len(us),500):
    X=np.sort((us[s:s+500,None]*D[None,:])%v,axis=1)
    XX=np.concatenate([X,X+v,X+2*v],axis=1); xi=XX[:,:k]
    for b in range(1,B+1):
        span=XX[:,b:b+k]-xi
        wj={2:1.0,3:float(b-1),4:(b-1)*(b-2)/2.0}
        for t in TS:
            L=math.ceil(t*v/k); w=np.clip(L-span,0,None).astype(np.float64)
            if not w.any(): continue
            # window starts a in [x_{i+b}-L+1, x_i]; near if centre a+L/2 within R of a zone point
            lo=(XX[:,b:b+k]-L+1).astype(np.float64); hi=xi.astype(np.float64)
            near=np.zeros_like(w)
            for z in zones:
                for zz in (z-v,z,z+v,z+2*v):
                    A0=zz-L/2-R; A1=zz-L/2+R
                    near+=np.clip(np.minimum(hi,A1)-np.maximum(lo,A0)+1,0,None)
            near=np.minimum(near,w)
            for j in (2,3,4):
                if wj[j]==0: continue
                S[(t,j,'all')]+=wj[j]*float(w.sum()); S[(t,j,'near')]+=wj[j]*float(near.sum())
M=len(us)
def ff(n,j):
    r=1.0
    for i in range(j): r*=(n-i)
    return r
def cumul(m1,m2,m3,m4):
    k2=m2-m1**2; k3=m3-3*m2*m1+2*m1**3; k4=m4-4*m3*m1-3*m2**2+12*m2*m1**2-6*m1**4
    return k2,k3,k4
out=dict(fam=fam,q=q,src=src,images=M,v=v,k=k,near_fraction=nearfrac,rows=[])
for t in TS:
    L=math.ceil(t*v/k); m1=k*L/v
    hyp=[ff(L,j)*ff(k,j)/ff(v,j) for j in (2,3,4)]; kh=cumul(m1,*hyp)
    row=dict(t=t,L=L,mean=m1)
    for w in ('all','far'):
        if w=='all': mom=[math.factorial(j)*S[(t,j,'all')]/(M*v) for j in (2,3,4)]
        else: mom=[math.factorial(j)*(S[(t,j,'all')]-S[(t,j,'near')])/(M*v*(1-nearfrac)) for j in (2,3,4)]
        kr=cumul(m1,*mom)
        d=[kr[i]-kh[i] for i in range(3)]
        row[w]=dict(moment_ratio=[mom[i]/hyp[i] for i in range(3)],kappa=kr,kappa_hyp=kh,
                    pred_ln_ratio_j3=-d[1]/6.0,pred_ln_ratio_j4=-d[1]/6.0+d[2]/24.0,kappa2_diff=d[0])
    out['rows'].append(row)
print(json.dumps(out),flush=True)
