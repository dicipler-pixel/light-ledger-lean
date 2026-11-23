"""Independent S1 checks. No result is read from the corpus output files."""
import numpy as np
import sympy as sp

np.set_printoptions(precision=15, suppress=False)
print('=== exact ground-row dictionary and Holder step ===')
t = np.array([1.0, 1.5, 3.0])
w = np.array([0.5, 0.3, 0.2])
S = lambda k: np.sum(w*t**k)
g, alpha, F, M3 = S(-2), 2*S(-1), S(1), S(-3)
rhs = 2*(g*g*F)**(1/3)
print(f't={t}, w={w}')
print(f'S_-2=g={g:.15g}; 2S_-1=alpha={alpha:.15g}; S_+1=F={F:.15g}; S_-3=M3={M3:.15g}')
print(f'Holder: S_-1={S(-1):.15g} <= S_-2^(2/3) S_+1^(1/3)={g**(2/3)*F**(1/3):.15g}')
print(f'alpha={alpha:.15g} <= 2(g^2 F)^(1/3)={rhs:.15g}; slack={rhs-alpha:.15g}')
print(f'CS identity alpha^2={alpha**2:.15g} <= 4 F M3={4*F*M3:.15g}')

print('\n=== equality and zero-support edge cases ===')
# Positive support at two different gaps makes Holder strict.
for gaps,weights in [([2.0],[3.0]), ([1.0,2.0],[1.0,1.0]), ([1.0,1.0],[1.0,2.0])]:
    t1,w1=np.array(gaps),np.array(weights)
    sm=lambda k:np.sum(w1*t1**k)
    gg,aa,ff=sm(-2),2*sm(-1),sm(1)
    bound=2*(gg*gg*ff)**(1/3)
    print(f'gaps={gaps}, weights={weights}: alpha/bound={aa/bound:.15g}, residual={bound-aa:.15g}')
# K=diag(1,0) has no off-diagonal ground coupling.
Szero=0.0; az=gz=Fz=0.0
print(f'K=diag(1,0), H=diag(0,1): every ground-row S_k={Szero}, alpha=g=F=0')
print(f'Corollary 7 numerical equality: alpha - 2(g^2F)^(1/3) = {az-2*(gz*gz*Fz)**(1/3)}; no active gap; log(S_k) is undefined')

print('\n=== symbolic divided-difference / Light secant identity ===')
t0,w0,y1,y2=sp.symbols('t w y1 y2', nonzero=True)
R=lambda y:2*t0*w0/(t0**2-y)
expr=sp.factor((R(y2)-R(y1))/(y2-y1))
B=2*t0*w0/((t0**2-y1)*(t0**2-y2))
print('(R(y2)-R(y1))/(y2-y1) =',expr)
print('minus Light secant =',sp.simplify(expr-B))
print('at y1=y2=0 Light secant =',sp.simplify(B.subs({y1:0,y2:0})),'; Atlas divided difference is 0/0')

print('\n=== Atlas B131 shipped numerical witness, recomputed ===')
y1,y2=0.0,0.5
a=1.0
response=lambda y:np.sum(2*t*w/(t*t-y))
Bnum=(response(y2)-response(y1))/(y2-y1)
beta=2*a**3/((a*a-y1)*(a*a-y2))
lo=Bnum/beta
hi=F**0.25*(Bnum/2)**0.75
print(f'R(0)={response(y1):.15g}, R(.5)={response(y2):.15g}')
print(f'B={Bnum:.15g}, beta={beta:.15g}, B/2={Bnum/2:.15g}, 2 M3={2*M3:.15g}')
print(f'B/beta={lo:.15g} <= g={g:.15g} <= F^(1/4)(B/2)^(3/4)={hi:.15g}')
print(f'2 a g={2*a*g:.15g} <= alpha={alpha:.15g} <= 2(g^2F)^(1/3)={rhs:.15g}; alpha^2-2FB={alpha**2-2*F*Bnum:.15g}')

print('\n=== independent randomized checks (dense positive support) ===')
rng=np.random.default_rng(5102026)
max_comm=0.; max_divdiff=0.; max_mid=0.; max_holder=0.; nviol=0
for _ in range(1000):
    n=int(rng.integers(2,7))
    d=np.sort(rng.uniform(0,5,n))
    # Repel accidental near-zero gaps for stable negative powers.
    while np.min(np.diff(d))<1e-4:
        d=np.sort(rng.uniform(0,5,n))
    X=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)); K=(X+X.conj().T)/2
    H=np.diag(d); delta=d[1:]-d[0]; weights=np.abs(K[1:,0])**2
    sm=lambda k:np.sum(weights*delta**k)
    dc=(K@(H@K-K@H)-(H@K-K@H)@K)[0,0].real/2
    max_comm=max(max_comm,abs(sm(1)-dc)/max(1,abs(dc)))
    gg,aa,ff=sm(-2),2*sm(-1),sm(1)
    lhs=sm(-1); r=gg**(2/3)*ff**(1/3)
    nviol += int(lhs>r*(1+1e-12))
    max_holder=max(max_holder,lhs/r)
    max_mid=max(max_mid,sm(0)**2/(sm(-2)*sm(2)))
    ya,yb=np.sort(rng.uniform(0,0.9*delta.min()**2,2))
    if yb==ya: yb+=1e-6
    rr=lambda y:np.sum(2*delta*weights/(delta**2-y))
    bd=(rr(yb)-rr(ya))/(yb-ya)
    bs=np.sum(2*delta*weights/((delta**2-ya)*(delta**2-yb)))
    max_divdiff=max(max_divdiff,abs(bd-bs)/max(1,abs(bs)))
print(f'1000 cases: Holder violations={nviol} at tolerance 1+1e-12')
print(f'rung+1 commutator worst abs/scale error={max_comm:.3e}')
print(f'divided-difference vs secant worst abs/scale error={max_divdiff:.3e}')

print('\n=== hypothesis stress tests (outside the stated domains) ===')
# Dropping the ground-row positive-gap hypothesis invalidates the real-valued bound.
ts=np.array([-100.,1.]); ws=np.array([1.,50.])
gs=np.sum(ws/ts**2); als=2*np.sum(ws/ts); Fs=np.sum(ws*ts)
rhss=2*np.cbrt(gs**2*Fs)
print(f'signed gaps t={ts}, w={ws}: alpha={als:.15g}, 2(g^2F)^(1/3)={rhss:.15g}, alpha<=rhs is {als<=rhss}; S_+1={Fs} so log S_+1 is not real')
# Dropping nonnegative weights defeats even the finite CS inequality.
ts=np.array([1.,2.]); ws=np.array([1.,-3.])
alw=2*np.sum(ws/ts); Fw=np.sum(ws*ts); Mw=np.sum(ws/ts**3); gw=np.sum(ws/ts**2)
print(f'signed weights t={ts}, w={ws}: alpha^2={alw**2:.15g}, 4FM_-3={4*Fw*Mw:.15g}, alpha^2<=rhs is {alw**2<=4*Fw*Mw}')
print(f'also alpha={alw:.15g}, 2(g^2F)^(1/3)={2*np.cbrt(gw**2*Fw):.15g}')

print('\n=== Light 4.7 logarithmic derivative (raw-source check) ===')
tt,ya,yb=sp.symbols('t ya yb', positive=True)
logbeta=sp.log(2)+3*sp.log(tt)-sp.log(tt**2-ya)-sp.log(tt**2-yb)
der=sp.factor(sp.diff(logbeta,tt))
expected=3/tt-2*tt/(tt**2-ya)-2*tt/(tt**2-yb)
print('simplified d log(beta)/dt =',der)
print('difference from quoted expression =',sp.simplify(der-expected))
print('numerator over t*(t^2-ya)*(t^2-yb) =',sp.factor(sp.numer(sp.together(der))))
print('at t=1,ya=0,yb=.5 derivative =',float(der.subs({tt:1,ya:0,yb:sp.Rational(1,2)})))
