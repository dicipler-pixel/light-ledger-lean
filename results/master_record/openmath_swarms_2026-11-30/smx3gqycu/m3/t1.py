from fractions import Fraction as Fr
import core, time

def refl(k):
    m=4*k; p=[Fr(0)]*m
    for i in range(0,k): p[i]=Fr(1,6*k)
    for i in range(k,3*k): p[i]=Fr(1,3*k)
    for i in range(3*k,4*k): p[i]=Fr(1,6*k)
    return m,p
t0=time.time()
for k in [1,2,3]:
    m,p=refl(k)
    ab,S,P=core.ab_exact(m,m,[p],[Fr(1)],verbose=True)
    print("refl k=",k,"S",S,"claimed 34k/9=",Fr(34*k,9),"P",P,"ab",ab,float(ab) if ab is not None else None)
print("---- m3")
for p,lab in [([Fr(1,4),Fr(1,2),Fr(1,4)],"(1/4,1/2,1/4)"),([Fr(1,3)]*3,"uniform"),([Fr(0),Fr(1),Fr(0)],"delta")]:
    ab,S,P=core.ab_exact(3,3,[p],[Fr(1)],verbose=True)
    print("m3",lab,"S",S,float(S) if S is not None else None,"P",P,"ab",ab,float(ab) if ab is not None else None)
print("time",time.time()-t0)
