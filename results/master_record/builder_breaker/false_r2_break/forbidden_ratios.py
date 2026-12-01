# SCRIPT: FORBIDDEN_RATIOS
# Sidon repulsion at the multiplier fixed point.
# Theorem (derived in BREAK_FALSE_R2.md section 4.2): if S is p-invariant and Sidon in Z_v, then two
# p-chains {p^a x} and {p^b y} near 0 (no wrap-around) can only coexist if their union is Sidon as a
# set of integers. Example p = 2: x in S forces 2x, 4x in S, and then 3x - x = 4x - 2x, so 3x is not in S.
# Part 1: list which ratios c = y/x of chain roots (y > x, both prime to p) are forbidden, with chains
#         truncated at a common ceiling, and their density among small ratios.
# Part 2: on real Singer and Bose sets (invariant translate D' from break_eye) count, over many images,
#         pairs of chain roots near 0 whose chains violate Sidon (must be 0), and the same count for random
#         p-invariant orbit unions (the round-2 baseline class), to measure how much of the baseline's
#         configuration space is impossible for a Sidon set.
import sys, subprocess, math, numpy as np
from fractions import Fraction
BE='/home/claude/bb/false_r2/break_eye'
def chain(x,p,top):
    out=[]; 
    while x<=top: out.append(x); x*=p
    return out
def sidon(L):
    d=set()
    L=sorted(L)
    for i in range(len(L)):
        for j in range(i):
            t=L[i]-L[j]
            if t in d: return False
            d.add(t)
    return True
def forbidden(x,y,p,top):
    return not sidon(set(chain(x,p,top))|set(chain(y,p,top)))
p=2
print("Part 1, p=2: integer ratios c (odd, 3..61) forbidden for roots (1, c), chains up to 2^14*c:")
F=[c for c in range(3,62,2) if forbidden(1,c,2,c*2**14)]
print("  forbidden:",F); print("  allowed:",[c for c in range(3,62,2) if c not in F])
# rational ratios y/x with x,y odd, x<y<=4x (ratios in (1,4]); fraction forbidden as a function of root size
for X in (15,63,255):
    tot=bad=0
    for x in range(1,X+1,2):
        for y in range(x+2,4*x+1,2):
            if math.gcd(x,y)!=1: continue
            tot+=1; bad+=forbidden(x,y,2,4096*y)
    print("  coprime odd root pairs x<=%d, x<y<=4x: %d pairs, forbidden %d (%.3f)"%(X,tot,bad,bad/tot))
print("Part 2: real sets versus random p-invariant orbit unions")
def pp(q):
    for pr in range(2,q+1):
        if q%pr==0:
            m,t=0,q
            while t%pr==0: t//=pr; m+=1
            return pr,m
rng=np.random.default_rng(11)
for fam,q in (('S',1024),('S',2048),('B',1024),('B',2048)):
    pr,m=pp(q)
    D=np.array(subprocess.run([BE,fam,str(q),str(pr),str(m),'dump','1'],capture_output=True,text=True).stdout.split(),dtype=np.int64)
    v=q*q+q+1 if fam=='S' else q*q-1; k=len(D); mu=v/k
    assert set(((pr*D)%v).tolist())==set(D.tolist())
    W=int(40*mu)
    def roots_near0(S):
        S=np.asarray(S); r=[]
        for side in (S, (v-S)%v):
            near=side[(side>0)&(side<=W)]
            r.append(sorted(int(x) for x in near if x%pr))
        return r
    def count_bad(S):
        bad=pairs=0
        for side in roots_near0(S):
            for i in range(len(side)):
                for j in range(i):
                    pairs+=1
                    if forbidden(side[j],side[i],pr,v//2): bad+=1
        return bad,pairs
    units=[u for u in rng.integers(1,v,4000) if math.gcd(int(u),v)==1][:400]
    rb=rp=0
    for u in units:
        b,pq=count_bad((int(u)*D)%v); rb+=b; rp+=pq
    # random p-invariant orbit unions with about k marks
    ob=op=0
    for t in range(400):
        seen=set(); S=[]
        while len(S)<k:
            x=int(rng.integers(1,v))
            if x in seen: continue
            o=[]; y=x
            while y not in seen: seen.add(y); o.append(y); y=y*pr%v
            S+=o
        b,pq=count_bad(np.array(S)); ob+=b; op+=pq
    print("  %s q=%d: real images 400: root pairs within 40 mean gaps of 0: %d, Sidon-forbidden: %d | random invariant unions 400: pairs %d, forbidden %d (%.3f)"%(fam,q,rp,rb,op,ob,ob/max(op,1)))
