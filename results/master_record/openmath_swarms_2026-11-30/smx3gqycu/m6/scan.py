from core import *
from fractions import Fraction as F
from itertools import product

def kernel(m, params):
    # symmetric kernel from free params p_0..p_{h-1}; m even: p_h..p_{m-1-h} = rest split among middle? use canonical:
    return None

def param_kernel(m, xs):
    """build a symmetric kernel from xs = p_0..p_{ceil(m/2)-1}, last ones determined by symmetry and normalisation"""
    h = (m+1)//2
    assert len(xs) == h-1, (m, xs)
    p = [F(0)]*m
    s = F(0)
    for i in range(h-1):
        p[i] = xs[i]; p[m-1-i] = xs[i]; s += 2*xs[i]
    rem = 1 - s
    if m % 2 == 1:
        c = (m-1)//2
        p[c] = rem
        if rem < 0: return None
    else:
        c = m//2
        p[c-1] = rem/2; p[c] = rem/2
        if rem < 0: return None
    return tuple(p)

def Bbound(p):
    m = len(p); Fs = []; acc = F(0)
    for t in range(1, m):
        acc = F(0)
        for i in range(t): acc += p[i]
        Fs.append(acc*acc)
    return sum(Fs)

def grid(m, den):
    h = (m+1)//2
    out = []
    # compositions: xs >= 0 with 2*sum(xs) <= 1  (m odd) ; m even same with sum(xs)<=1/2
    def rec(prefix, rem):
        if len(prefix) == h-1:
            out.append(tuple(prefix)); return
        k = h-2-len(prefix)
        if k < 0: return
        n = 0
        while rem - 2*F(n,den) >= 0:
            rec(prefix+[F(n,den)], rem - 2*F(n,den)); n += 1
    rec([], F(1))
    return out
