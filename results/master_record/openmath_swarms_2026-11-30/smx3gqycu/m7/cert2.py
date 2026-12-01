import numpy as np, time
from fractions import Fraction as Fr
from lib import nnls_res
from exact import certify_system

def trial(m,L,kern_float,lams_float,tag):
    N=L*m
    mu,resf = nnls_res(m,N,kern_float,lams_float)
    best=None
    for tol in (1e-6,1e-8,1e-10,1e-12):
        try:
            out=certify_system(m,L,[tuple(Fr(float(x)).limit_denominator(10**6) for x in p) for p in kern_float],
                               [Fr(float(x)).limit_denominator(10**6) for x in lams_float], mu, support_tol=tol)
        except ZeroDivisionError:
            continue
        if out['ok']['mu_nonneg'] and out['ok']['feasible'] and out['ok']['identity']:
            best=out; break
        if best is None: best=out
    print(f"{tag}: L={L} floatF={float(best['F']):.12f} exactF={best['F']}")
    print(f"   ok={best['ok']} minrow={float(best['minrow']):.2e} support={best['nmu']} P={best['P']}")
    return best

def k5(s,t):
    return (s,t,1-2*s-2*t,t,s)
def k6(s,t):
    u=0.5-s-t; return (s,t,u,u,t,s)

print("== m=5 single kernel (s,t)=(3/40,11/60) ==")
for L in (6,8,10):
    trial(5,L,[k5(0.075,11/60)],[1.0],f"m5 R1")
print()
print("== m=4 nested boxes lam=(1,8)/9 ==")
for L in (6,8):
    trial(4,L,[(0.0,0.5,0.5,0.0),(0.25,0.25,0.25,0.25)],[1/9,8/9],f"m4 boxes")
