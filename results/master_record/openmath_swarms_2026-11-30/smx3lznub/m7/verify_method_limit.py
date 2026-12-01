"""Exact integer/Fraction checks used alongside method_limit.md."""
from fractions import Fraction
from math import isqrt

def certificate(k, s):
    q = s*(s+1)//2
    m = k*s-q
    return Fraction(m*(m+1), s*(s+1))

def expanded_certificate(k, s):
    K = Fraction(2*k-s-1, 2)
    return K*K-(K*K-K)/(s+1)

def curvature_extra(ell):
    # Sum over u, with exact integer binomial arithmetic.
    total = sum(Fraction(u*(u+1),2)*(4*(ell-u)-1)
                for u in range(1,ell))
    closed = Fraction(ell*(ell-1)*(ell+1)**2,6)
    assert total == closed
    assert closed.denominator == 1
    return closed

for ell in range(2,200):
    curvature_extra(ell)

for k in range(16,400):
    root = isqrt(k)
    assert root*root <= k < (root+1)*(root+1)
    for s in range(1,k):
        if k*s-s*(s+1)//2 <= 0:
            continue
        assert certificate(k,s) == expanded_certificate(k,s)
print('Exact certificate identities passed for k=16..399, all valid s.')
print('Closed form of curvature extra passed for ell=2..199.')

def refined_certificate_audit(A, ell):
    """Verify the weighted curvature identity and integer lower bound."""
    k = len(A)
    assert 2*ell < k
    D = A[-1]-A[0]
    differences, weights = [], []
    for r in range(1,ell+1):
        for i in range(k-r):
            differences.append(A[i+r]-A[i])
            weights.append(1)
    assert len(differences) == len(set(differences))
    for u in range(1,ell):
        for index in (ell-u-1, k-1-(ell-u)):
            weights[index] += u*(u+1)//2
    q = ell*(ell+1)//2
    assert sum(w*d for w,d in zip(weights,differences)) == q*D
    minimum = sum((j+1)*w for j,w in enumerate(sorted(weights,reverse=True)))
    m = len(differences)
    assert minimum == m*(m+1)//2 + curvature_extra(ell)
    assert q*D >= minimum

# Includes the k=5, ell=2 rank-indexing regression.
for ruler in ([0,1,4,9,11], [0,1,4,10,12,17], [0,1,4,10,18,23,25]):
    for ell in range(1,len(ruler)):
        if 2*ell < len(ruler):
            refined_certificate_audit(ruler,ell)
print('Weighted curvature identities and rank formulas passed on k=5,6,7 rulers.')
