#!/usr/bin/env python3
"""Independent exact Burnside count for b1112_certificate.cpp (stdlib only)."""
from itertools import permutations

cell=lambda r,c:4*r+c
block1=[cell(r,c) for r in range(1,4) for c in range(1,4)]
block2=[cell(0,c) for c in range(1,4)]+[cell(r,0) for r in range(1,4)]
leaf_perms=[(0,)+tuple(x+1 for x in p)+(4,5) for p in permutations(range(3))]

def compose_transpose(p):
    return tuple(p[cell(c,r)] for r in range(4) for c in range(4))
geos=[]
for rp in permutations(range(4)):
    if rp[0]:continue
    for cp in permutations(range(4)):
        if cp[0]:continue
        geos.append(tuple(cell(rp[r],cp[c]) for r in range(4) for c in range(4)))
geos += [compose_transpose(p) for p in list(geos)]
assert len(geos)==72 and len(set(geos))==72
assert all(p[0]==0 for p in geos)

def cycles(p,positions):
    seen=set();out=[]
    for i in positions:
        if i in seen:continue
        c=[];j=i
        while j not in seen:
            seen.add(j);c.append(j);j=p[j]
        out.append(c)
    return out

def tau_power(t,n):
    # label t^n(a)
    out=list(range(6))
    for _ in range(n):out=[t[a] for a in out]
    return out

first_total=0;full_total=0
for p in geos:
    first_cycles=cycles(p,block1)
    all_cycles=cycles(p,range(1,16)) # cell 0 is forced to label zero separately
    for t in leaf_perms:
        n=1
        for c in first_cycles:
            tp=tau_power(t,len(c))
            n*=sum(tp[a]==a for a in range(6))
        first_total+=n
        for forbidden in range(32):
            m=1
            for c in all_cycles:
                tp=tau_power(t,len(c))
                def allowed(a):
                    if tp[a]!=a:return False
                    for _ in range(len(c)):
                        if a and (forbidden>>(a-1))&1:return False
                        a=t[a]
                    return True
                m*=sum(allowed(a) for a in range(6))
            # Inclusion-exclusion over missing nonempty-vertex labels 1,...,5.
            full_total += (-1)**forbidden.bit_count()*m
assert first_total%432==0 and full_total%432==0
print("actions",len(geos)*len(leaf_perms))
print("first_block_orbits_Burnside",first_total//432)
print("surjective_normalized_orbits_Burnside",full_total//432)
print("expected_from_certificate",28279,762737095)
assert first_total//432==28279
assert full_total//432==762737095
