#!/usr/bin/env python3
"""Independent recomputation of results/erdos30/L2_instrument/lambda/PROJECTION_TABLE.md.

Nothing is imported from the tree: v, k, p_min, d* are arithmetic; the
enumeration of prime powers q <= 500 is mine; M(q) is recomputed from the
shipped difference sets in D_constructions/constructions256.json using the
definition the tree states (PROJECTION_TABLE.md line 6):

    M(q) = max over proper d | v, over u0 in (Z/d)^*, of cyc_d(u0 * pi_d(D))

with cyc_d(S) = the largest gap of S round Z_d (STATE.md line 1068).
"""
import json
import math
import re

ROOT = "../../.."


def factor(n):
    f = {}
    d = 2
    while d * d <= n:
        while n % d == 0:
            f[d] = f.get(d, 0) + 1
            n //= d
        d += 1 if d == 2 else 2
    if n > 1:
        f[n] = f.get(n, 0) + 1
    return f


def is_prime(n):
    return n >= 2 and len(factor(n)) == 1 and list(factor(n).values())[0] == 1


def prime_power(n):
    return len(factor(n)) == 1


def largest_gap(S, d):
    """Largest run of consecutive residues of Z_d absent from the set S."""
    if d == 1:
        return 0
    pts = sorted(set(x % d for x in S))
    if len(pts) == d:
        return 0
    best = 0
    for i in range(len(pts)):
        a = pts[i]
        b = pts[(i + 1) % len(pts)]
        best = max(best, (b - a - 1) % d)
    return best


def cyc_max(d, proj):
    return max(largest_gap([u * x for x in proj], d)
               for u in range(1, d) if math.gcd(u, d) == 1)


def M_from_D(q, D):
    v = q * q + q + 1
    best, arg = 0, None
    for d in range(2, v):
        if v % d:
            continue
        c = cyc_max(d, [x % d for x in D])
        if c > best:
            best, arg = c, d
    return best, arg


rows = []
for line in open(ROOT + "/results/erdos30/L2_instrument/lambda/PROJECTION_TABLE.md"):
    m = re.match(r"^\|\s*(\d+)\s*\|\s*(\d+)\s*\|\s*(\d+)\s*\|\s*(\d+)\s*\|"
                 r"\s*(\d+)\s*\|\s*(\d+)\s*\|\s*([\d.]+)\s*\|\s*([\d.]+)\s*\|\s*$", line)
    if m:
        rows.append(dict(q=int(m.group(1)), v=int(m.group(2)), k=int(m.group(3)),
                         pmin=int(m.group(4)), dstar=int(m.group(5)), M=int(m.group(6)),
                         ratio=float(m.group(7)), Moverk=float(m.group(8))))
print("parsed rows:", len(rows), " distinct q:", len({r['q'] for r in rows}))

pp = [q for q in range(2, 501) if prime_power(q)]
print("prime powers q<=500 (mine):", len(pp))
info = {}
for q in pp:
    v = q * q + q + 1
    f = factor(v)
    info[q] = dict(v=v, k=q + 1, pmin=min(f), dstar=v // min(f), vprime=len(f) == 1 and f[min(f)] == 1)
nvp = [q for q in pp if info[q]['vprime']]
nvc = [q for q in pp if not info[q]['vprime']]
print("v prime:", len(nvp), " v composite:", len(nvc))
print("q = 1 mod 3 among prime powers:", sum(1 for q in pp if q % 3 == 1))
print("3 | v  iff  q = 1 mod 3 :", all((info[q]['v'] % 3 == 0) == (q % 3 == 1) for q in pp))

listed = []
for line in open(ROOT + "/results/erdos30/L2_instrument/lambda/PROJECTION_TABLE.md"):
    m = re.match(r"^\|\s*(\d+)\s*\|\s*`(\d+)`\s*\|\s*`(\d+)`\s*\|\s*$", line)
    if m:
        listed.append((int(m.group(1)), int(m.group(2)), int(m.group(3))))
print("tree lists", len(listed), "prime-v q's; my count", len(nvp),
      "; sets agree:", sorted(q for q, _, _ in listed) == sorted(nvp))
for q, v, k in listed:
    if not prime_power(q) or v != q * q + q + 1 or k != q + 1 or not is_prime(v):
        print("  bad listed row:", q, v, k)

bad = []
for r in rows:
    q = r['q']
    if not prime_power(q):
        bad.append((q, 'q not a prime power'))
    if r['v'] != q * q + q + 1:
        bad.append((q, 'v != q^2+q+1'))
    if r['k'] != q + 1:
        bad.append((q, 'k != q+1'))
    f = factor(r['v'])
    if r['pmin'] != min(f):
        bad.append((q, 'p_min wrong'))
    if r['dstar'] != r['v'] // r['pmin']:
        bad.append((q, 'd* != v/p_min'))
    if len(f) == 1 and f[min(f)] == 1:
        bad.append((q, 'row has prime v'))
    exp = r['M'] / (q * math.log(q))
    if abs(exp - r['ratio']) > 6e-5:
        bad.append((q, "M/(q ln q) prints %s but exact %0.6f" % (r['ratio'], exp)))
    exp2 = r['M'] / r['k']
    if abs(exp2 - r['Moverk']) > 6e-3:
        bad.append((q, "M/k prints %s but exact %0.6f" % (r['Moverk'], exp2)))
print("table rows with arithmetic problems:", len(bad))
for b in bad[:20]:
    print("   ", b)
print("composite-v q absent from table:", [q for q in nvc if q not in {r['q'] for r in rows}])

rs = [r['M'] / (r['q'] * math.log(r['q'])) for r in rows]
print("n>=1:", sum(1 for x in rs if x >= 1), [r['q'] for r, x in zip(rows, rs) if x >= 1])
print("n>=0.5:", sum(1 for x in rs if x >= 0.5), " n>=0.25:", sum(1 for x in rs if x >= 0.25),
      " n>=0.1:", sum(1 for x in rs if x >= 0.1))
srs = sorted(rs)
med = srs[len(srs) // 2] if len(srs) % 2 else (srs[len(srs) // 2 - 1] + srs[len(srs) // 2]) / 2
print("median M/(q ln q):", round(med, 4), " min:", round(min(rs), 4), " at q =", rows[rs.index(min(rs))]['q'])
by_pmin = {}
for r, x in zip(rows, rs):
    by_pmin.setdefault(r['pmin'], []).append(x)
for p in sorted(by_pmin):
    xs = sorted(by_pmin[p])
    m = xs[len(xs) // 2] if len(xs) % 2 else (xs[len(xs) // 2 - 1] + xs[len(xs) // 2]) / 2
    print("  p_min=%4d cases=%3d 2/p_min=%.3f median=%.3f" % (p, len(xs), 2 / p, m))
qs_1mod3 = [r for r in rows if r['q'] % 3 == 1]
xs = sorted(r['M'] / (r['q'] * math.log(r['q'])) for r in qs_1mod3)
m = xs[len(xs) // 2] if len(xs) % 2 else (xs[len(xs) // 2 - 1] + xs[len(xs) // 2]) / 2
print("q=1 mod 3 rows:", len(qs_1mod3), " range [%.3f, %.3f] mean %.3f median %.3f" %
      (min(xs), max(xs), sum(xs) / len(xs), m), " above 0.5:", sum(1 for x in xs if x > 0.5))
print("  below 0.5:", [(r['q'], r['M']) for r in qs_1mod3 if r['M'] / (r['q'] * math.log(r['q'])) < 0.5])

data = json.load(open(ROOT + "/results/erdos30/D_constructions/constructions256.json"))
D_for = {r['q']: r['original_D'] for r in data if r.get('original_D')}
table_M = {r['q']: r['M'] for r in rows}
agree, disagree, skipped = 0, [], 0
for q in sorted(table_M):
    if q not in D_for:
        skipped += 1
        continue
    mine, arg = M_from_D(q, D_for[q])
    if mine == table_M[q]:
        agree += 1
    else:
        disagree.append((q, table_M[q], mine, arg))
print("M from shipped D: agree %d, disagree %d, no D shipped %d" % (agree, len(disagree), skipped))
for d in disagree[:15]:
    print("   q=%d table M=%d mine=%d (my argmax d=%s)" % d)

bad_ds = []
for q, D in D_for.items():
    v, k = q * q + q + 1, q + 1
    D = sorted(set(D))
    if len(D) != k or max(D) >= v:
        bad_ds.append((q, 'size %d != %d' % (len(D), k)))
        continue
    diffs = [(a - b) % v for a in D for b in D if a != b]
    if len(set(diffs)) != v - 1 or 0 in diffs:
        bad_ds.append((q, 'diff multiset not Z_v minus 0'))
print("shipped D failing (v,k,1):", len(bad_ds), bad_ds[:8])
