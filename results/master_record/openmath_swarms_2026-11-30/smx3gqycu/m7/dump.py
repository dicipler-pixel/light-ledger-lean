import numpy as np
from fractions import Fraction as Fr
from lib import nnls_res
from exact import certify_system
def cerr(m,L,kern,lams,tag,out):
    N=L*m
    mu,resf=nnls_res(m,N,[[float(x) for x in p] for p in kern],[float(x) for x in lams])
    best=None
    for tol in (1e-6,1e-8,1e-10,1e-12,1e-14):
        try: o=certify_system(m,L,kern,lams,mu,support_tol=tol)
        except ZeroDivisionError: continue
        if o['ok']['mu_nonneg'] and o['ok']['feasible'] and o['ok']['identity']: best=o; break
        if best is None: best=o
    ok=best['ok']
    out.write(f"[{tag}] m={m} L={L} N={N} R={len(kern)}\n")
    out.write(f"  kernels: {[str(p) for p in kern]}\n  lams: {[str(x) for x in lams]}\n")
    out.write(f"  checks: mu>=0 {ok['mu_nonneg']}, all covering rows >=0 {ok['feasible']}, cost(w)= -res/4 {ok['identity']}\n")
    out.write(f"  min row = {best['minrow']}\n  P = {best['P']}\n  S = {best['S']}\n  ab = P*(m+2(S-N)) = {best['F']}\n  ab (decimal) = {float(best['F']):.12f}\n")
    out.write(f"  8/9 = {float(Fr(8,9)):.12f}   margin = {float(best['F']-Fr(8,9)):.12f}\n\n")
    return best
out=open('results.txt','w')
cerr(4,6,[(0,Fr(1,2),Fr(1,2),0),(Fr(1,4),)*4],[Fr(1,9),Fr(8,9)],"m=4 nested boxes, lam=(1,8)/9",out)
cerr(5,6,[(0,Fr(1,3),Fr(1,3),Fr(1,3),0),(Fr(1,5),)*5],[Fr(233,1000),Fr(767,1000)],"m=5 width-3 box + uniform",out)
cerr(6,6,[(0,0,Fr(1,2),Fr(1,2),0,0),(0,Fr(1,4),Fr(1,4),Fr(1,4),Fr(1,4),0),(Fr(1,6),)*6],
       [Fr(1,36),Fr(8,36),Fr(27,36)],"m=6 nested boxes, lam=(1,8,27)/36",out)
out.write("""Structural facts (proved in report.md):
Lemma 1 (L-monotonicity): S_N - N is nonincreasing in N, hence P*(m+2(S_N-N)) is
nonincreasing in L.  So the floor for all L is equivalent to its statement at L=inf;
finite-L bounds do NOT cover larger L, and a refutation must persist as L->inf.
Lemma 2 (dual): with b=w-1 supported on [0,N-1] the covering rows are
E_r(p^r*b^r)_q>=0 and S-N = -(1/4) min_{mu>=0} sum_r lam_r sum_{j<N} ((E^r mu)_j-2)^2.
The primal optimum is w^r_j = (E^r mu)_j/2, so the certificate is the pair (mu,w).
Extremal family: for even m, nested centred boxes with weights lam_l prop l^3 give,
as L->inf, a = 2(2n+1)/(3(n+1)), b = (2n+1)/(3n), ab = (8/9)(1+1/(m(m+2))).
m=4: 25/27 = 0.9259259 (reproduces the project's 0.926 estimate) ; m=6: 49/54 = 0.9074074.
""" )
out.close()
print(open('results.txt').read())
