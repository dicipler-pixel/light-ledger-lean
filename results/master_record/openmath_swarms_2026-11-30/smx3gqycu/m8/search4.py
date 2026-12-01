import numpy as np, itertools, random
from fractions import Fraction as Fr
from qp import *

random.seed(1)
def abf(comps,m,L):
    N=L*m
    R,sol=rz_float(comps,m,L)
    P=sum(w*sum(x*x for x in p) for w,p in comps)
    return P*(m-2*R)

def ker4(s): return [s,0.5-s,0.5-s,s]
best=[]
for L in (1,2,3):
    bb=(9,None)
    for trial in range(4000):
        s1=random.random()/2; s2=random.random()/2; lam=random.random()
        if trial%3==0: s1,s2=sorted([s1,s2])
        comps=[(lam,ker4(s1)),(1-lam,ker4(s2))]
        v=abf(comps,4,L)
        if v<bb[0]: bb=(v,(s1,s2,lam))
    print("m=4 L=",L,"best R=2 random:",bb)
# grid refinement
for L in (1,2,3):
    bb=(9,None)
    for a in range(1,25):
        for b in range(1,25):
            for c in range(1,12):
                s1=a/48; s2=b/48; lam=c/12
                comps=[(lam,ker4(s1)),(1-lam,ker4(s2))]
                v=abf(comps,4,L)
                if v<bb[0]: bb=(v,(s1,s2,lam))
    print("m=4 L=",L,"best R=2 grid:",bb)
