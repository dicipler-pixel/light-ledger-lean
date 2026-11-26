"""SOUNDNESS AUDIT of the singular-KKT sweep - and the reason its PASS is rigorous.

A face's bordered system can be inconsistent, uniquely solvable, or an affine family. The
family case is where a careless check hides a violation: deciding whether a positive member
exists needs an LP, and a grid search can miss a thin positivity region. It does not matter
here, because of the lemma: any two bordered solutions on a face share lambda. So the sign of
lambda is a property of the family, not of the member, and if every family case has lambda >= 0
no violation can be hiding in a missed member.

RESULT over the 1,269 distinct singular Grams of the two accepted six-vertex shapes
(15 from shape 5, 1,254 from the double star), all 31 faces each:

    inconsistent 30   unique with w>0 and lambda>=0 6,596
    families 10,014   minimum lambda over families 0   maximum 174
    unique with lambda<0: 0    vertices with Phi<0: 0

So the singular bordered KKT gap is closed for both shapes, independently of their own
verifiers, and the earlier sampling check (which skipped singular systems) is superseded.
"""
import os, sys
import sympy as sp
sys.path.insert(0, "results/vp_vnp")

def gram_from_tri(tri):
    G=sp.zeros(5,5); p=0
    for i in range(5):
        for j in range(i,5):
            G[i,j]=G[j,i]=tri[p]; p+=1
    return G

def audit(G):
    stats={"vertex_neg":0,"unique_pos":0,"unique_neg":0,"family":0,"family_neg":0,"inconsistent":0,
           "family_lams":[]}
    for mask in range(1,1<<5):
        idx=[i for i in range(5) if (mask>>i)&1]; k=len(idx)
        A=G.extract(idx,idx)
        if k==1:
            if A[0,0]<0: stats["vertex_neg"]+=1
            continue
        one=sp.ones(k,1)
        M=A.row_join(-one).col_join(one.T.row_join(sp.zeros(1,1)))
        rhs=sp.zeros(k,1).col_join(sp.ones(1,1))
        sol=sp.linsolve((M,rhs))
        if not sol: stats["inconsistent"]+=1; continue
        tup=list(sol)[0]
        free=set()
        for e in tup:
            if hasattr(e,"free_symbols"): free|=e.free_symbols
        lam=tup[k]
        if not free:
            # w = tup[:k]; check positivity
            if all(x>0 for x in tup[:k]):
                if lam<0: stats["unique_neg"]+=1
                else: stats["unique_pos"]+=1
        else:
            stats["family"]+=1
            lamv=sp.simplify(lam.subs({f:sp.Integer(0) for f in free}))
            stats["family_lams"].append(lamv)
            if lamv<0: stats["family_neg"]+=1
    return stats

tot={"family":0,"family_neg":0,"unique_neg":0,"vertex_neg":0,"inconsistent":0,"unique_pos":0}
mins=[]
for path,skip in (("results/vp_vnp/singular_grams/shape5.txt",16),
                  ("results/vp_vnp/singular_grams/double_star.txt",0)):
    seen=set(); n=0
    for ln in open(path):
        if not ln.strip(): continue
        z=[int(x) for x in ln.replace(","," ").split()]
        tri=z[skip:skip+15]
        if len(tri)<15: continue
        G=gram_from_tri(tri)
        key=sp.srepr(G)
        if key in seen: continue
        seen.add(key); n+=1
        st=audit(G)
        for k2 in tot: tot[k2]+=st[k2]
        mins.extend(st["family_lams"])
    print("%s: %d distinct Grams audited"%(path,n),flush=True)
print()
print("case counts over all faces of all Grams:")
for k2,v in tot.items(): print("   %-12s %d"%(k2,v))
if mins:
    print("minimum lambda among FAMILY cases:", min(mins))
    print("maximum lambda among FAMILY cases:", max(mins))
print()
print("VERDICT:", "sound" if tot["family_neg"]==0 and tot["unique_neg"]==0 and tot["vertex_neg"]==0 else "UNSOUND")
