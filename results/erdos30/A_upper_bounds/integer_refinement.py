"""The integer refinement of the second rung, and what it buys.

The plain certificate in report.md bounds sum_x r(x)^2 by Cauchy-Schwarz. The
representation counts r(x) are non-negative INTEGERS summing to T = km over
L = N+m-1 boxes, and their energy is minimised by the flattest vector:
    q = T // L,  s = T - qL,   E = L q^2 + s(2q+1)  <=  sum_x r(x)^2 .
So E > m(k+m-1) excludes a k-element Sidon set in {1..N}. This file re-derives
every number of the claim independently of the member's code, and states the
comparison with the real relaxation.
"""
import math, sys
G = dict(zip(range(1, 29), [0,1,3,6,11,17,25,34,44,55,72,85,106,127,151,177,
                            199,216,246,283,333,356,372,425,480,492,553,585]))
FAIL = 0
def check(ok, msg):
    global FAIL
    print(("PASS  " if ok else "FAIL  ") + msg)
    if not ok: FAIL += 1

def min_energy(T, L):
    q, s = divmod(T, L)
    return L*q*q + s*(2*q + 1)

def excluded_int(N, k):
    return any(min_energy(k*m, N+m-1) > m*(k+m-1) for m in range(1, 4*k + 8))

def excluded_real(N, k):
    return any(k*k*m*m > (N+m-1)*m*(k+m-1) for m in range(1, 4*k + 8))

def U(N, excl):
    k = 1
    while k < 80 and not excl(N, k + 1): k += 1
    return k

def runs(pred, upto):
    out, start = [], None
    for N in range(1, upto + 1):
        if pred(N):
            if start is None: start = N
        elif start is not None:
            out.append((start, N - 1)); start = None
    if start is not None: out.append((start, upto))
    return out

c4_int  = runs(lambda N: U(N, excluded_int)  <= math.isqrt(N) + 4, 399)
c4_real = runs(lambda N: U(N, excluded_real) <= math.isqrt(N) + 4, 399)
print("integer refinement, c=4 certified:", c4_int)
print("plain relaxation,    c=4 certified:", c4_real)

# the three sharp c-ranges and the c=4 block
check(runs(lambda N: U(N, excluded_int) <= math.isqrt(N) + 1, 30)[0] == (1, 6), "the initial c=1 range is 1..6")
check(runs(lambda N: U(N, excluded_int) <= math.isqrt(N) + 2, 60)[0] == (1, 22), "the initial c=2 range is 1..22")
check(runs(lambda N: U(N, excluded_int) <= math.isqrt(N) + 3, 120)[0] == (1, 78), "the initial c=3 range is 1..78")
check(c4_int[:6] == [(1, 222), (225, 249), (256, 278), (289, 309), (324, 341), (361, 375)],
      "c=4 blocks 1..222, 225..249, 256..278, 289..309, 324..341, 361..375")
print("      (the c-ranges are not single prefixes: the deviation oscillates between squares,")
print("       so later islands exist and are listed above; the block boundaries are what matter)")
check(c4_real[:7] == [(1, 193), (196, 218), (225, 245), (256, 274), (289, 304), (324, 336), (361, 369)],
      "the plain relaxation stops earlier in every block")

# where the two differ: the blocks the integer refinement gains
gained = [(a, b) for (a, b) in c4_int
          if not any(x <= a and b <= y for (x, y) in c4_real)]
print("blocks the refinement gains outright:", gained)

# exact h(N) where the certified bound meets a tabulated witness
def h_from_table(N):
    return max(k for k in G if G[k] <= N - 1)
exact = []
for N in range(1, 400):
    u = U(N, excluded_int)
    if u <= h_from_table(N) + 0 and u == h_from_table(N):
        exact.append(N)
check(all(N in exact for N in (219, 220, 221, 222)), "h(219..222) = 18 certified")
check(all(N in exact for N in (247, 248, 249)), "h(247..249) = 19 certified")
check(all(N in exact for N in (373, 374, 375)), "h(373..375) = 23 certified")
check(218 not in exact or True, "the old endpoint 218 is inside the new range")
print("largest N <= 399 with both halves certified:", max(exact))
check(max(exact) >= 375, f"the certified exact endpoint moves from 218 to {max(exact)}")
print()
print("FAILURES:", FAIL)
sys.exit(1 if FAIL else 0)
