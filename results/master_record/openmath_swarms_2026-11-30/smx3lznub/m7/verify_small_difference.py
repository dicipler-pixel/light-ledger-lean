"""Exact integer verification of small-difference observations."""
from math import isqrt
RULERS = {
24: [0,9,33,37,38,97,122,129,140,142,152,191,205,208,252,278,286,326,332,353,368,384,403,425],
26: [0,1,33,83,104,110,124,163,185,200,203,249,251,258,314,318,343,356,386,430,440,456,464,475,487,492],
28: [0,3,15,41,66,95,97,106,142,152,220,221,225,242,295,330,338,354,382,388,402,415,486,504,523,546,553,585],
}
EXPECTED_RUN = {24: 127, 26: 158, 28: 171}
for k, A in RULERS.items():
    assert len(A) == k and A[0] == 0 and A == sorted(set(A))
    differences = [A[j]-A[i] for i in range(k) for j in range(i+1,k)]
    assert len(differences) == len(set(differences)) == k*(k-1)//2
    D = set(differences)
    H = 0
    while H+1 in D:
        H += 1
    assert H == EXPECTED_RUN[k], (k,H)
    assert H >= isqrt(k*k*k), (k,H,isqrt(k*k*k))
    print(f"k={k}: distinct differences={len(D)}, initial run={H}, floor(k^(3/2))={isqrt(k*k*k)}")
