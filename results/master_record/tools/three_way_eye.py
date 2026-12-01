# SCRIPT: THREE_WAY_EYE
# Splits the third-rung ratio count T(rho) into its three sources in the underlying plane:
#   (1) FROBENIUS PACKING: the multiplier group <p> mod v (order 3m, the field's own symmetry) maps the invariant
#       translate D' to itself and keeps every ratio (d3-d1)/(d2-d1), so triples come in packs. Reading: share of rho
#       with T(rho) divisible by 3m, and the packing-free count n(rho) = T(rho)/(3m).
#   (2) INCIDENCE (named lines): rho in {-1, 2, 1/2} (three-term progressions, Sidon forces T = 0) and the heavy
#       family rho = p^i + p^(-i). Reading: their T values and their share of the variance.
#   (3) ROTATION RESIDUAL: what is left on generic rho. Reading: dispersion index Var(n)/mean(n) of the packing-free
#       counts (1 = Poisson-like scatter, no further structure), and Var(T)/(3mq) with and without the named lines.
# Why this tests what it claims: if Var(T) = 3m q comes ONLY from packing, then n(rho) scatters like a Poisson count,
# dispersion near 1. A dispersion away from 1 means the rotation or the incidence carries structure of its own.
import sys, subprocess, numpy as np
BE = '/home/claude/bb/false_r2/break_eye'
def pp(q):
    for r in range(2, q + 1):
        if q % r == 0:
            m, t = 0, q
            while t % r == 0: t //= r; m += 1
            return r, m
def isprime(n):
    if n < 2: return False
    i = 2
    while i * i <= n:
        if n % i == 0: return False
        i += 1
    return True
def T_of(D, v):
    inv = np.array([0] + [pow(i, v - 2, v) for i in range(1, v)], dtype=np.int64)
    T = np.zeros(v, np.int64)
    for d1 in D:
        e = (D - d1) % v; e = e[e != 0]
        R = (e[None, :] * inv[e][:, None]) % v
        msk = ~np.eye(len(e), dtype=bool)
        np.add.at(T, R[msk], 1)
    return T
def main():
    print('q | p m | 3m | share T divisible by 3m | dispersion of n=T/3m (generic) | Var/(3mq) all | without named lines | T at -1,2,1/2 | heavy family closed under rho->1-rho, 1/rho: size, distinct T values, share of Var | largest T on any line')
    for q in [int(z) for z in sys.argv[1:]]:
        p, m = pp(q); v = q * q + q + 1
        if not isprime(v): print(q, 'skipped: v composite'); continue
        D = np.array(subprocess.run([BE, 'S', str(q), str(p), str(m), 'dump', '1'], capture_output=True, text=True).stdout.split(), dtype=np.int64)
        T = T_of(D, v)
        rho = np.arange(v); gen = (rho != 0) & (rho != 1)
        pack = 3 * m
        share = float(np.mean(T[gen] % pack == 0))
        inv = lambda a: pow(int(a), v - 2, v)
        prog = sorted({(v - 1) % v, 2 % v, inv(2)})
        heavy = set()
        for i in range(1, 3 * m):
            a = pow(p, i, v); heavy.add((a + inv(a)) % v)
        # close the family under the anharmonic group (rho -> 1 - rho, rho -> 1/rho), which keeps T unchanged
        changed = True
        while changed:
            changed = False
            for r in list(heavy):
                for s2 in ((1 - r) % v, inv(r) if r else 0):
                    if s2 not in heavy:
                        heavy.add(s2); changed = True
        heavy -= set(prog) | {0, 1}
        named = set(prog) | heavy
        mask_g = gen.copy(); mask_g[list(named)] = False
        n = T[mask_g] / pack
        disp = float(n.var() / n.mean())
        tg = T[gen]; mu = tg.mean()
        var_all = float(tg.var()); var_wo = float(T[mask_g].var())
        hv = sorted(set(int(T[h]) for h in heavy), reverse=True)
        hshare = float(sum((T[h] - mu) ** 2 for h in heavy) / (gen.sum() * var_all)) if heavy else 0.0
        print(q, '|', p, m, '|', pack, '|', round(share, 4), '|', round(disp, 4), '|', round(var_all / (pack * q), 4), '|', round(var_wo / (pack * q), 4),
              '|', [int(T[r]) for r in prog], '|', len(heavy), 'distinct T', hv, round(hshare, 4), '| max T anywhere', int(T[gen].max()))
        sys.stdout.flush()

if __name__ == '__main__':
    main()
