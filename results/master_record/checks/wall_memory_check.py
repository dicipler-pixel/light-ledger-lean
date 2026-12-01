# SCRIPT: WALL_MEMORY_CHECK
# One-step memory of the signed wall flow f_t = (R - L) * C(I, 2) on the homometric pair, every width, plus mirrors.
# L = 1 if a mark leaves at the left wall (mark at t), R = 1 if a mark enters at the right wall (mark at t + w),
# I = marks strictly between them (positions t+1 .. t+w-1), the interior shared by windows [t, t+w-1] and [t+1, t+w].
# Sweep t from -w to N so every mark enters and leaves once.
from math import comb
A = [0, 2, 7, 18, 22, 31]; B = [0, 2, 15, 20, 24, 31]
def flows(S, w):
    s = set(S); N = max(S); out = []
    for t in range(-w, N + 1):
        L = 1 if t in s else 0; R = 1 if t + w in s else 0
        I = sum(1 for x in range(t + 1, t + w) if x in s)
        out.append((R - L) * comb(I, 2))
    return out
def read(S, w):
    f = flows(S, w)
    return sum(f), sum(x * x for x in f), sum(f[i] * f[i + 1] for i in range(len(f) - 1))
mir = lambda S: sorted(max(S) - x for x in S)
print("pair distances equal:", sorted(abs(a - b) for a in A for b in A if a < b) == sorted(abs(a - b) for a in B for b in B if a < b))
print("w | A: sum, sum sq, adjacent | B: ... | mirror A | mirror B")
for w in range(2, 32):
    ra, rb, ma, mb = read(A, w), read(B, w), read(mir(A), w), read(mir(B), w)
    flag = "  <- adjacent differs" if ra[2] != rb[2] else ""
    print(w, ra, rb, ma, mb, flag)
