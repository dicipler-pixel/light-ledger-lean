#!/usr/bin/env python3
"""Independent exact checks of the star Gram convention and the extremal value."""
from fractions import Fraction
import itertools, random
N=16
PAIRS=list(itertools.combinations(range(N),2))
def rank(x):
    if x==0:return 0
    a,b,c,d=(x>>3)&1,(x>>2)&1,(x>>1)&1,x&1
    return 2 if ((a*d)^(b*c)) else 1
def c(x,y):return 10 if rank(x^y)==1 else -9
assert sum(rank(x^y)==1 for x,y in PAIRS)==72
assert sum(rank(x^y)==2 for x,y in PAIRS)==48

def direct(labels,w):
    q=Fraction(0);s1=Fraction(0);s2=Fraction(0)
    for x,y in PAIRS:
        ix,iy=labels[x],labels[y]
        if ix==iy:d2=Fraction(0)
        else:
            dx=Fraction(0) if ix==0 else w[ix-1]
            dy=Fraction(0) if iy==0 else w[iy-1]
            d2=(dx+dy)**2
        if rank(x^y)==1:s1+=d2
        else:s2+=d2
    return 10*s1-9*s2,s1,s2

def gram_value(labels,w):
    blocks=[frozenset(x for x in range(N) if labels[x]==i) for i in range(1,6)]
    G=[[Fraction(0) for _ in range(5)] for _ in range(5)]
    for i,A in enumerate(blocks):
        for x,y in PAIRS:
            inx,iny=x in A,y in A
            if inx!=iny:G[i][i]+=c(x,y)
            for j in range(i):
                B=blocks[j]
                if (x in A and y in B) or (y in A and x in B):G[i][j]+=c(x,y)
    for i in range(5):
        for j in range(i):G[j][i]=G[i][j]
    return sum(G[i][j]*w[i]*w[j] for i in range(5) for j in range(5))

rng=random.Random(150328)
checked=0
for trial in range(1000):
    while True:
        labels=[rng.randrange(6) for _ in range(N)]
        if len(set(labels))==6:break
    w=[Fraction(rng.randrange(1,20),rng.randrange(1,8)) for _ in range(5)]
    q,_,_=direct(labels,w)
    g=gram_value(labels,w)
    assert q==g,(trial,q,g)
    checked+=1
legs=[{3,12,15},{1,4,5},{2,8,10}]
labels=[]
for x in range(N):
    labels.append(next((i+1 for i,A in enumerate(legs) if x in A),0))
q,s1,s2=direct(labels+[0]*0,[Fraction(1),Fraction(1),Fraction(1),Fraction(1),Fraction(1)])
# direct() can have extra zero-weight classes, so labels 4,5 are absent here;
# this is a valid degenerate five-leg map and equals the three-line star.
assert (q,s1,s2)==(0,81,90),(q,s1,s2)
print('INDEPENDENT IDENTITIES PASS:',checked,'surjective maps with rational weights; direct Q == w^T G w exactly')
print('three-line star: S1 =',s1,', S2 =',s2,', Q =',q,', R = 90/54 = 5/3')
