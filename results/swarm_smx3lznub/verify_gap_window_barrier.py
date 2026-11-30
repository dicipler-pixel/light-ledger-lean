"""Exact checks for gap_window_barrier.md; no floating point or asymptotic fitting."""
import sympy as s
K,J,U,G=s.symbols('k j u gamma', positive=True)
T=J*(J+1)/2
m=K-J+1
count_gap=s.factor(K*(K-1)/2-(m*(m-1)/2+T-1))
assert s.factor(count_gap-((J-1)*K-J**2+1)) == 0
D0=s.expand(m**2+T-1)
base_delta=s.factor(D0-K**2+U*0) # deliberately expanded separately below
expected=K**2-(J-1)*(2*K-s.Rational(3,2)*J)
assert s.factor(D0-expected)==0
# Candidate identity in Section 3, with J=U+1.
DU=s.expand(D0.subs(J,U+1))
expected_u=K**2-U*(2*K-s.Rational(3,2)*(U+1))
assert s.factor(DU-expected_u)==0
# The last decomposition used to bound Delta.
E=-2*U*K+s.Rational(3,2)*U*(U+1)+s.Rational(3,2)*G*U*s.sqrt(K)
F=s.Rational(3,2)*U*(U-K)+U*s.sqrt(K)*(s.Rational(3,2)*G-s.Rational(1,2)*s.sqrt(K))+s.Rational(3,2)*U
assert s.expand(E-F)==0

# Independent exhaustive integer check of the greedy formula and tail bound
# against the supplied exact optimal diameters through 28 marks.
d=[0,1,3,6,11,17,25,34,44,55,72,85,106,127,151,177,199,216,246,283,333,356,372,425,480,492,553,585]
for n in range(2,29):
    # All tails, including the full-window tail inequality (1).
    assert all(d[n-1] >= d[n-j]+j*(j+1)//2-1 for j in range(1,n))
    if n>=3:
        B=max(d[n-j]+j*(j+1)//2-2 for j in range(2,n))
        items=[(q+1,rr) for rr in range(1,n-1) for q in [rr] for _ in range(n-rr)]
        # items carry release index m=r+1; sort by release value d[m-1]
        items.sort(key=lambda z:d[z[0]-1])
        used=set(); last=0
        for mval,_ in items:
            v=max(d[mval-1],last+1)
            while v in used: v+=1
            used.add(v); last=v
        assert last==B,(n,last,B)
print('All exact symbolic identities and all integer checks through k=28 passed.')

# Exhaustive monotone-release tests: b[2]=1 and every successive increment is 0 or 1.
def sequences(start, remaining):
    if remaining == 0:
        yield [start]
    else:
        for inc in (0,1):
            for tail in sequences(start+inc,remaining-1):
                yield [start]+tail

for n in range(3,13):
    for vals in sequences(1,n-3):
        b=[0,0]+vals  # b[m], 2<=m<=n-1
        B=max(b[n-j+1]+j*(j+1)//2-2 for j in range(2,n))
        releases=[]
        for r in range(1,n-1):
            releases.extend([b[r+1]]*(n-r))
        releases.sort()
        last=0
        for release in releases:
            last=max(last+1,release)
        assert last==B,(n,vals,last,B)
print('All exhaustive monotone-release tests through k=12 passed.')
