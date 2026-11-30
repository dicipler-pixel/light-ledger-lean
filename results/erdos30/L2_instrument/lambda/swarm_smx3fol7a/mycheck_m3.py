from math import gcd
from itertools import combinations

def is_singer(v,k,D):
    cnt={}
    for x in D:
        for y in D:
            if x!=y:
                r=(y-x)%v; cnt[r]=cnt.get(r,0)+1
    return len(cnt)==v-1 and all(c==1 for c in cnt.values())

def find_singer(v,k):
    # backtracking
    best=None
    def rec(D, used):
        nonlocal best
        if best: return
        if len(D)==k:
            if is_singer(v,k,D): best=list(D)
            return
        start = D[-1]+1 if D else 0
        for x in range(start, v):
            newdiffs=[]
            ok=True
            for y in D:
                for dlt in ((x-y)%v, (y-x)%v):
                    if dlt in used: ok=False; break
                if not ok: break
            if not ok: continue
            nd=set(used)
            for y in D: nd.add((x-y)%v); nd.add((y-x)%v)
            rec(D+[x], nd)
            if best: return
    rec([0], set())
    return best

def check(q):
    v=q*q+q+1; k=q+1
    D=find_singer(v,k)
    assert D is not None, q
    D=[0]+D[1:] if D[0]==0 else D
    # divisors d with n>=2
    out=[]
    for d in range(2,v):
        if v%d: continue
        n=v//d
        P=sorted(set(x%d for x in D))
        for u in range(1,d):
            if gcd(u,d)!=1: continue
            Q=sorted((u*x)%d for x in P)
            gaps=[(Q[(i+1)%len(Q)]-Q[i])%d for i in range(len(Q))]
            for r in range(1,d):
                E=sum(max(g-r,0) for g in gaps)
                # S = {x mod v : x mod d in u^{-1}*J_r}
                J=set((pow(u,-1,d)*j)%d for j in range(r))
                S=set(x for x in range(v) if x%d in J)
                L0=0
                for c in range(v):
                    line=set((y+c)%v for y in D)
                    if not (line & S): L0+=1
                ms=[len(set((y+c)%v for y in D) & S) for c in range(v)]
                b=sum(m-1 for m in ms if m>=2)
                N=n*r
                assert L0==n*E, (q,d,u,r,L0,n*E)
                assert b==N*(q+1)-v+n*E, (q,d,u,r,b,N*(q+1)-v+n*E)
                # (7)
                C=[sum(1 for y in D if (y+c)%v in S) for c in range(d)]  # C_x for x via line offsets 0..d-1? use x directly
                Cx=[]
                for x in range(d):
                    line=set((y+x)%v for y in D)
                    Cx.append(len(line & S))
                assert sum(Cx)==r*k, (sum(Cx), r*k)
                assert sum(c*c for c in Cx)==r*(q+n*r), (sum(c*c for c in Cx), r*(q+n*r))
                out.append((d,u,r,E,L0,b))
    return v,k,D,out

for q in [4,7]:
    v,k,D,out=check(q)
    print(f"q={q} v={v} k={k} Singer D={D[:6]}{'...' if len(D)>6 else ''} cases={len(out)} ALL IDENTITIES HOLD")
    # show the specific rows in m3's table
    for row in out:
        if q==7 and row[0]==19 and row[1]==18 and row[2] in (3,7,8):
            print("   q=7 u=18 d=19 r=%d: E=%d T=%d b=%d L0=%d"%(row[2],row[3],(3*row[2]*8-57),row[5],row[4]))
