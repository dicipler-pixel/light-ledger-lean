import numpy as np
from lib import nnls_res
from fractions import Fraction as Fr

def F(m,L,ks,ls):
    N=L*m
    _,res = nnls_res(m,N,ks,ls)
    P=sum(l*sum(x*x for x in p) for l,p in zip(ls,ks))
    return P*(m-res/2), P, res

def box(m,w):
    """uniform on the centred box of width w inside a length-m window"""
    p=[0.0]*m
    start=(m-w)//2
    for i in range(start,start+w): p[i]=1.0/w
    return tuple(p)

print("=== nested boxes family, weights lam_l prop l^3 ===")
for m in (4,6,8,10):
    n=m//2
    widths=list(range(2,m+1,2)) if m%2==0 else list(range(1,m+1,2))
    l3=[l**3 for l in range(1,n+1)]
    lam=[x/sum(l3) for x in l3]
    ks=[box(m,w) for w in widths]
    for L in (1,2,3,6):
        f,P,res=F(m,L,ks,lam)
        print(f"  m={m} L={L}  F={f:.9f}  P={P:.6f} a={m*P:.6f}")
    nn=len(widths)
    print(f"   predicted (v): a=(4n^2-1)/(3n^2)={(4*n*n-1)/(3*n*n):.6f} b={(2*n*n+1)/(3*n*n):.6f} ab={(4*n*n-1)*(2*n*n+1)/(9*n**4):.6f}")

print()
print("=== m=4: pair of nested boxes with lam free ===")
best=(9,None)
for i in range(0,101):
    l=i/100.0
    f,P,res=F(4,4,[box(4,2),box(4,4)],[l,1-l])
    if f<best[0]: best=(f,(l,))
print("m=4 boxes L=4 best:",best, " predicted 15/16=",15/16)

print()
print("=== m=5: pairs of boxes / kernels, lam free ===")
for L in (1,2,4):
    best=(9,None)
    ks5=[box(5,w) for w in (1,3,5)]
    for a in range(3):
        for b in range(3):
            for i in range(1,100):
                l=i/100.0
                f,P,res=F(5,L,[ks5[a],ks5[b]],[l,1-l])
                if f<best[0]: best=(f,(a,b,l))
    print(f"  m=5 L={L} boxes best F={best[0]:.9f} at {best[1]}")
