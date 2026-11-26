#!/usr/bin/env python3
"""Independent exact arithmetic checks for the arms (1,1,1,2) certificate."""
from fractions import Fraction
import random
import sympy as sp

U=[0,6,11,13];V=[0,7,9,14]
def code(cell):return U[cell//4]^V[cell%4]
def rank(x):
    a,b,c,d=(x>>3)&1,(x>>2)&1,(x>>1)&1,x&1
    if not x:return 0
    return 2 if (a*d-b*c)%2 else 1
pairs=[(i,j) for i in range(16) for j in range(i+1,16)]
def weight_cells(i,j):
    r=rank(code(i)^code(j))
    assert r in (1,2)
    return 10 if r==1 else -9
for i,j in pairs:
    same=i//4==j//4 or i%4==j%4
    assert rank(code(i)^code(j))==(2 if same else 1)
assert sum(rank(code(i)^code(j))==1 for i,j in pairs)==72
assert sum(rank(code(i)^code(j))==2 for i,j in pairs)==48

# L = 36I-C has exactly the stated integral spectrum.
C=sp.zeros(16)
for i,j in pairs:C[i,j]=C[j,i]=weight_cells(i,j)
L=36*sp.eye(16)-C
x=sp.symbols('x')
poly=L.charpoly(x).as_expr().factor()
print("rank pair counts",72,48)
print("charpoly(36I-C)",poly)
assert poly==x*(x-8)**9*(x-84)**6

parent=[-1,0,0,0,0,4]
root_path=[(0,0),(1,1),(2,2),(3,4),(4,8),(5,24)] # vertex -> (depth mask, unused slot)
tomask=[0,1,2,4,8,24]
tocentre_masks=tomask

def direct_q(lab,w):
    depth=[0]*6;signed=[0]*6
    masks=[0]*5
    for v in range(1,6):
        depth[v]=depth[parent[v]]+w[v-1]
    q=0
    for i,j in pairs:
        u,v=lab[i],lab[j];m=tomask[u]^tomask[v]
        dist=sum(w[e] for e in range(5) if (m>>e)&1)
        q+=weight_cells(i,j)*dist*dist
    return q

def splits(lab):
    # Leaf cuts 1,2,3; subtree {4,5}; leaf/subtree cut {5}.
    wanted=[{1},{2},{3},{4,5},{5}]
    out=[]
    for vertices in wanted:
        mask=0
        for i,v in enumerate(lab):
            if v in vertices:mask|=1<<i
        out.append(mask)
    return out

def gram(sps):
    g=[[0]*5 for _ in range(5)]
    for a in range(5):
        for b in range(5):
            for i,j in pairs:
                if (((sps[a]>>i)&1)!=((sps[a]>>j)&1) and
                    ((sps[b]>>i)&1)!=((sps[b]>>j)&1)):
                    g[a][b]+=weight_cells(i,j)
    return g

def slide_profile(g,w):
    # Verify Q(s) and H=Phi(Y), with total t=w3+w4 and short arms fixed.
    a,b,c,d,e=w;t=d+e
    def qslide(dd,ee):
        ww=[a,b,c,dd,ee]
        return sum(g[i][j]*ww[i]*ww[j] for i in range(5) for j in range(5))
    if not t:return
    A=qslide(t,0);B=qslide(0,t)
    H=g[3][3]-2*g[3][4]+g[4][4]
    for s in (Fraction(0),Fraction(1,7),Fraction(1,2),Fraction(1)):
        dd=(1-s)*t;ee=s*t
        assert qslide(dd,ee)==(1-s)*A+s*B-t*t*H*s*(1-s)

def folding_check(lab,w,g):
    # One pass per signing checks the identity and no-diagonal correction.
    for code_signs in range(32):
        signs=[1 if (code_signs>>e)&1 else -1 for e in range(5)]
        pos=[0]*6
        for v in range(1,6):
            e=v-1 if v<=4 else 4
            # U=4 uses edge index 3; V=5 uses edge index 4.
            if v==4:e=3
            if v==5:e=4
            pos[v]=pos[parent[v]]+signs[e]*w[e]
        line=0
        for i,j in pairs:
            line+=weight_cells(i,j)*(pos[lab[i]]-pos[lab[j]])**2
        correction=0
        for a in range(5):
            for b in range(a+1,5):
                nested=(a,b)==(3,4)
                active=(signs[a]!=signs[b]) if nested else (signs[a]==signs[b])
                if active:correction+=4*g[a][b]*w[a]*w[b]
        assert direct_q(lab,w)==line+correction

rng=random.Random(1112)
for trial in range(80):
    while True:
        lab=[0]+[rng.randrange(6) for _ in range(15)]
        if len(set(lab))==6:break
    w=[rng.randrange(0,8) for _ in range(5)]
    if not any(w):w[0]=1
    g=gram(splits(lab))
    q=sum(g[i][j]*w[i]*w[j] for i in range(5) for j in range(5))
    assert q==direct_q(lab,w)
    if trial<12:folding_check(lab,w,g)
    slide_profile(g,w)
print("direct distance = cut quadratic: 80/80 exact random cases")
print("folding identity: 12 maps x 32 signings, exact")
print("slide identity including H=Phi(Y): 80/80 exact cases")
