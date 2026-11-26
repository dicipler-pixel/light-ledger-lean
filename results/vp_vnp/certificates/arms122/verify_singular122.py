#!/usr/bin/env python3
"""Exact independent treatment of the singular arms(1,2,2) bordered systems.

Input records are: 16 comma-separated vertex labels, then the 15 upper-triangular
Gram entries. All arithmetic is fractions.Fraction. No floating point is used.
"""
from fractions import Fraction
from collections import Counter
import itertools

F = Fraction

def rref_solve(a, b):
    """Return (particular, nullspace basis), or None if inconsistent."""
    n = len(a)
    m = len(a[0])
    z = [[F(x) for x in row] + [F(b[i])] for i, row in enumerate(a)]
    pivots = []
    r = 0
    for c in range(m):
        p = next((i for i in range(r, n) if z[i][c]), None)
        if p is None:
            continue
        z[r], z[p] = z[p], z[r]
        q = z[r][c]
        z[r] = [x / q for x in z[r]]
        for i in range(n):
            if i != r and z[i][c]:
                q = z[i][c]
                z[i] = [x - q*y for x, y in zip(z[i], z[r])]
        pivots.append(c)
        r += 1
    for i in range(r, n):
        if all(x == 0 for x in z[i][:m]) and z[i][m] != 0:
            return None
    particular = [F(0)] * m
    for i, c in enumerate(pivots):
        particular[c] = z[i][m]
    pc = set(pivots)
    basis = []
    for c in range(m):
        if c in pc:
            continue
        v = [F(0)]*m
        v[c] = F(1)
        for i, d in enumerate(pivots):
            v[d] = -z[i][c]
        basis.append(v)
    return particular, basis

def unpack(line):
    fields = line.split()
    labels = tuple(map(int, fields[0].split(',')))
    nums = list(map(int, fields[1:]))
    assert len(labels) == 16 and len(nums) == 15
    g = [[0]*5 for _ in range(5)]
    k = 0
    for i in range(5):
        for j in range(i, 5):
            g[i][j] = g[j][i] = nums[k]
            k += 1
    return labels, g

def direct_gram(labels):
    blocks = [0]*6
    for x, v in enumerate(labels):
        blocks[v] |= 1 << x
    sp = (blocks[1], blocks[2] | blocks[3], blocks[3],
          blocks[4] | blocks[5], blocks[5])
    def weight(x, y):
        z = x ^ y
        if not z:
            return 0
        a, b, c, d = (z >> 3)&1, (z >> 2)&1, (z >> 1)&1, z&1
        return -9 if ((a*d) ^ (b*c)) else 10
    out = [[0]*5 for _ in range(5)]
    for e in range(5):
        for f in range(5):
            out[e][f] = sum(weight(x, y) for x in range(16) for y in range(x+1, 16)
                if (((sp[e]>>x)&1) != ((sp[e]>>y)&1)) and
                   (((sp[f]>>x)&1) != ((sp[f]>>y)&1)))
    return out

def q_direct(labels, lengths):
    adj = [[] for _ in range(6)]
    for x,y,w in ((0,1,lengths[0]),(0,2,lengths[1]),(2,3,lengths[2]),
                  (0,4,lengths[3]),(4,5,lengths[4])):
        adj[x].append((y,w)); adj[y].append((x,w))
    def dist(src,dst):
        seen = {src}; todo = [(src,F(0))]
        while todo:
            v,d = todo.pop()
            if v == dst: return d
            for u,w in adj[v]:
                if u not in seen:
                    seen.add(u); todo.append((u,d+w))
        raise AssertionError('disconnected')
    ans = F(0)
    for x in range(16):
        for y in range(x+1,16):
            z = x^y
            a,b,c,d = (z>>3)&1,(z>>2)&1,(z>>1)&1,z&1
            wt = -9 if ((a*d)^(b*c)) else 10
            ans += wt * dist(labels[x],labels[y])**2
    return ans

def main(path='singular_grams_unique.txt'):
    counts = Counter()
    negative = []
    with open(path) as f:
        for line_no,line in enumerate(f,1):
            labels,g = unpack(line)
            assert direct_gram(labels) == g, ('bad Gram', line_no)
            a = [[g[i][j] for j in range(5)] + [-1] for i in range(5)]
            a.append([1]*5+[0])
            sol = rref_solve(a,[0]*5+[1])
            if sol is None:
                counts['inconsistent'] += 1
                continue
            w,basis = sol
            lam = w[5]
            # Independent substitution check, not just trusting elimination.
            for i in range(5):
                assert sum(g[i][j]*w[j] for j in range(5)) == lam
            assert sum(w[:5]) == 1
            assert all(sum(a[i][j]*v[j] for j in range(6)) == 0
                       for v in basis for i in range(6))
            counts['consistent'] += 1
            counts['nullity_%d' % len(basis)] += 1
            if lam > 0:
                counts['lambda_positive'] += 1
            elif lam == 0:
                counts['lambda_zero'] += 1
            else:
                counts['lambda_negative'] += 1
                if all(x > 0 for x in w[:5]):
                    counts['negative_and_particular_positive'] += 1
                    assert q_direct(labels,w[:5]) == lam < 0
                negative.append((labels,g,lam,w,basis,line_no))
            if line_no % 10000 == 0:
                print('progress',line_no,dict(counts),flush=True)
    print('FINAL COUNTS',dict(counts))
    print('negative-lambda consistent systems:',len(negative))
    with open('singular_negative_lambda.txt','w') as out:
        for labels,g,lam,w,basis,line_no in negative:
            out.write('line %d labels %s lambda %s w %s\n' %
                      (line_no,','.join(map(str,labels)),lam,
                       ','.join(str(x) for x in w)))
            out.write('G '+repr(g)+'\n')
            out.write('nullspace '+repr(basis)+'\n')
    if any(x[3][5] < 0 and all(t > 0 for t in x[3][:5]) for x in negative):
        print('FAIL: explicit negative stationary point')
        return 1
    if not negative:
        print('PASS: every consistent singular system has lambda >= 0')
    else:
        print('UNRESOLVED: negative lambda but particular solution not strictly positive')
    return 0

if __name__ == '__main__':
    import sys
    raise SystemExit(main(sys.argv[1] if len(sys.argv) > 1 else 'singular_grams_unique.txt'))
