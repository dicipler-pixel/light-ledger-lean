"""Exact decision for every singular Gram arising from a P4 map (det=0, adj(G)1=0, rank 2).
For such G: 1 is in range(G) (since v=0 = c(u'1)u means u'1=0, so 1 in u^perp = range).
Solve Gz = 1 exactly, let S = 1'z, lambda = 1/S. The critical set is {w = lambda*z + t*u}.
Q(w) = lambda for every member. So a counterexample exists iff lambda < 0 and some t gives w > 0."""
import sympy as sp
bad=[]; n=0; lampos=0; lamzero=0; nosol=0
for line in open(".scratch/vp/pat/singular_grams.txt"):
    a,b,e,d,f,c = [int(x) for x in line.split()]
    G=sp.Matrix([[a,b,e],[b,d,f],[e,f,c]])
    n+=1
    if G.det()!=0: continue
    adj=G.adjugate()
    v=adj*sp.Matrix([1,1,1])
    if v != sp.Matrix([0,0,0]): continue
    # solve Gz = 1
    sol=sp.linsolve((G, sp.Matrix([1,1,1])))
    if not sol: nosol+=1; continue
    tup=list(sol)[0]
    free=set().union(*[s.free_symbols for s in tup]) if any(hasattr(s,'free_symbols') for s in tup) else set()
    # pick the particular solution with free parameters = 0
    z=[s.subs({f:0 for f in free}) for s in tup]
    S=sp.simplify(sum(z))
    if S==0:
        lamzero+=1; continue
    lam=sp.Rational(1,1)/S
    if lam>0: lampos+=1; continue
    # lam < 0: does a positive member of the critical set exist?
    u=[sp.simplify(adj[i,0]) for i in range(3)]      # a column of adj spans the kernel
    if all(s==0 for s in u): lampos+=1; continue
    tt=sp.symbols('t')
    ws=[sp.simplify(lam*z[i]+tt*u[i]) for i in range(3)]
    # find whether all three can be > 0 simultaneously
    lo=-sp.oo; hi=sp.oo; ok=True
    for wv,uv in zip(ws,u):
        if uv==0:
            if not (wv>0): ok=False; break
        elif uv>0: lo=max(lo, sp.solve(sp.Eq(wv,0),tt)[0])
        else: hi=min(hi, sp.solve(sp.Eq(wv,0),tt)[0])
    if ok and lo<hi:
        bad.append((G,lam,lo,hi))
print("grams examined:",n)
print("  lambda>0 (safe):",lampos,"  lambda=0 (value 0, safe):",lamzero,"  no solution:",nosol)
print("  COUNTEREXAMPLES:",len(bad))
for G,lam,lo,hi in bad[:3]: print("   G =",G.tolist()," lambda =",lam," t in (",lo,",",hi,")")
