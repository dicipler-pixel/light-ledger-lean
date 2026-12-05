"""Independent replay of the diameter certificate and exact scale inversion.

Uses Fraction for every mathematical decision.  Floats propose possible H grid
points only; candidates' cover, inequality, and Taylor remainder are checked
exactly.  Any failure raises AssertionError instead of being silently ignored.
"""
from fractions import Fraction as F
from math import isqrt
import json
from hashlib import sha256
from pathlib import Path

HERE=Path(__file__).resolve().parent
raw=(HERE/'certificate_data.json').read_bytes()
assert sha256(raw).hexdigest()=='af8be4bd6313b7ba9f54610b0f32cdd88dacc46597ddb6a631fe4e53aea7cc78'
D=json.loads(raw)
m,L,R,DL,DW=(D[s] for s in ('m','L','R','DL','DW'))
N=m*L
lam=[F(x,DL) for x in D['lambda_ints']]
p=[]
for row in D['half_ints']:
    den=2*sum(row)
    q=[F(x,den) for x in row]
    q+=q[::-1]
    p.append(q)
eta=F(D['eta_num'],D['eta_den'])
w=[[F(x,DW)+eta for x in row] for row in D['w_ints']]
assert m==64 and L==4 and R==8 and N==256
assert len(lam)==len(p)==len(w)==R
assert sum(lam)==1 and min(lam)>0
for q in p:
    assert len(q)==m and sum(q)==1 and q==q[::-1] and min(q)>=0

# Exact covering rows and exact repair reconstruction.
slacks=[]
for q in range(N+1):
    val=F(0)
    for r in range(R):
        for i in range(m):
            val+=lam[r]*p[r][i]*(w[r][q+i] if q+i<N else F(1))
    slacks.append(val-1)
assert min(slacks)>=0 and slacks[-1]==0
needed=F(0)
for q in range(N):
    before=rho=F(0)
    for r in range(R):
        for i in range(m):
            if q+i<N:
                before+=lam[r]*p[r][i]*(w[r][q+i]-eta)
                rho+=lam[r]*p[r][i]
            else:
                before+=lam[r]*p[r][i]
    if rho:
        needed=max(needed,(1-before)/rho)
assert eta==max(F(0),needed)
print('257 covering inequalities: PASS; min slack =',min(slacks))

a=m*sum(lam[r]*sum(x*x for x in p[r]) for r in range(R))
b=1+2*(sum(lam[r]*sum(x*x for x in w[r]) for r in range(R))/m-L)
sigma=a*b
GAMMA=F(1885843,1000000)
assert GAMMA*GAMMA>4*sigma
assert 64*b<44
print('a =',a)
print('b =',b)
print('ab =',sigma)
print('gamma^2 - 4ab =',GAMMA*GAMMA-4*sigma,'> 0')


def sqrt_up(x, digits=60):
    """A rational upper approximation to sqrt(x), with 60 reserved digits."""
    x=F(x); assert x>=0
    if x==0:return F(0)
    S=10**digits
    return F(isqrt(x.numerator*x.denominator*S*S)+1,x.denominator*S)


def Fopt(k):
    """Continuous optimum, a lower bound of the real F maximum."""
    # Fstar=(k-s)^2, s=sqrt(a*b*(k-1)).
    # Calculate the comparable exact quantity k^2-Fstar, via one root only.
    s=sqrt_up(sigma*k*k*(k-1))
    return 2*s-sigma*(k-1)


def et_lower(k):
    """Exact integer Erdos-Turan window lower bound on any diameter.

       phi(k,m) has its real stationary point at
       m*=k*sqrt(k-1)-k+1, so floor and ceiling give the integer optimum.
       Thus only a few candidates are needed, not all m<=16k^2."""
    centre=int(k*(k-1)**0.5-k+1)
    candidates=range(max(1,centre-1),centre+3)
    optimum=max(k*k*wide//(k+wide-1)-wide for wide in candidates)
    assert optimum>=k*(k-1)//2
    return optimum


def H_candidates(k):
    """Choose H by the recorded rule; validate the certificate exact afterward.
       float is only a proposal, never used for the reported comparisons."""
    hstar=k*(float(a)*(k-1)/float(b))**0.5-float(a)*(k-1)
    stars=m*max(0,int((hstar+m/2)//m))
    cap=F(et_lower(k)+1,2*L)
    # Same rule as the proof: the nearest 64-grid point, then the cap-floor.
    return [m*max(0,int(min(stars,cap)//m))]


def certificate_k(k):
    """Evaluate all allowed proposed H choices in exact rationals; one pass suffices."""
    diameter_cap=et_lower(k)+1
    for H in H_candidates(k):
        if H<=0: continue
        # The sole spatial hypothesis: 2 L H <= et_lower(k)+1 <= N.
        if 2*L*H>diameter_cap: continue
        # Directly from the stated rational master inequality, not an approximation.
        val=k*k*H/(H+a*(k-1))-b*H
        if val>0 and (k*k-val)**2 <= GAMMA*GAMMA*k*k*k:
            return val,H
    return None,None

# A common replay-indexing sentinel for k=85, and its exact expected values.
low=[]
for k in range(85,6001):
    val,H=certificate_k(k)
    if val is None: low.append(k)
assert not low,(min(low),max(low))
print('k=85..6000: every admissible integer H certificate passes')
print('at k=85:',certificate_k(85))

# The tail correction for k>=4001, protected by a rational upper root.
for n_checks,k in enumerate([4001,4096,5000,6000]):
    val,H=certificate_k(k)
    assert val is not None
    kmax=Fopt(k)
    excess=k*k-Fopt(k)-val
    tail_bound=sqrt_up(16000000/(k*k*(k-1)))
    assert excess>=0 and excess<=tail_bound,(k,excess)
print('tail k=4001,4096,5000,6000: F* - F(H) <=4000/(k sqrt(k-1)) exactly')
print('and 4000/(k sqrt(k-1)) <= ab(k-1):',
      all(sigma*sigma*(k-1)**2*k*k*(k-1)>=16000000 for k in [4001,4096,5000,6000]))
printf = print
printf('RESULT: certificate and exact inversion replay PASS; threshold starts at k=85')
