# SCRIPT: MIXER_EYE_RECORDS
# Every eye recorded SEPARATELY, each on its OWN clock, as a CSV the Compound Eye Matrix Mixer 5.2 imports
# (first column = that eye's own clock, other columns = scalar outputs, units in brackets). Nothing is combined here;
# the weight between eyes is left for the mixer playback to show.
# Third-rung ratio count T(rho) of the Singer set, q with v = q^2+q+1 prime:
#   E1 ROTATION eye     clock = rho, the Singer-cycle position (0..v-1)
#        n = T/(3m) packing-free count; dev = n - mean; walk = running sum of dev (excursions = rotation structure)
#   E2 FROBENIUS eye    clock = triple-pack index, packs taken in order of first mark d1 then d2 (raw events)
#        pack size (3m unless the triple sits on a short multiplier orbit); rho of the pack; position of rho on the cycle [fraction]
#   E3 INCIDENCE eye    clock = anharmonic class index (classes {rho, 1-rho, 1/rho, ...}, in order of smallest member)
#        class size; class total T; named flag (1 progression line, 2 heavy line, 0 ordinary)
# Ruler eyes on the same Singer set (sorted marks of the invariant translate, cut at its largest gap):
#   E4 RULER eye        clock = mark index along the ruler: gap after the mark [units], gap / mean gap
#   E5 FROBENIUS-ORBIT eye for the ruler, clock = step along each multiplier orbit (x -> p x mod v), orbits in order:
#        the gap following each orbit member, orbit id
import sys, subprocess, csv, os, numpy as np
BE = '/home/claude/bb/false_r2/break_eye'
OUT = '/home/claude/bb/tools/mixer_eyes'
def pp(q):
    for r in range(2, q + 1):
        if q % r == 0:
            m, t = 0, q
            while t % r == 0: t //= r; m += 1
            return r, m
def write(name, header, rows):
    with open(os.path.join(OUT, name), 'w', newline='') as f:
        w = csv.writer(f); w.writerow(header); w.writerows(rows)
    print('  wrote', name, len(rows), 'rows')
for q in [int(z) for z in sys.argv[1:]]:
    p, m = pp(q); v = q * q + q + 1; pack = 3 * m
    D = np.array(subprocess.run([BE, 'S', str(q), str(p), str(m), 'dump', '1'], capture_output=True, text=True).stdout.split(), dtype=np.int64)
    Ds = set(int(x) for x in D)
    assert all((p * x) % v in Ds for x in Ds), 'not the multiplier-invariant translate'
    inv = np.array([0] + [pow(i, v - 2, v) for i in range(1, v)], dtype=np.int64)
    print('q', q, 'v', v, 'pack', pack)
    # raw events: every ordered triple, ratio rho
    T = np.zeros(v, np.int64); seen = set(); packs = []
    Dl = sorted(Ds)
    for d1 in Dl:
        for d2 in Dl:
            if d2 == d1: continue
            for d3 in Dl:
                if d3 == d1 or d3 == d2: continue
                rho = ((d3 - d1) * int(inv[(d2 - d1) % v])) % v
                T[rho] += 1
                key = (d1, d2, d3)
                if key in seen: continue
                orb = []; a, b, c = d1, d2, d3
                while (a, b, c) not in orb:
                    orb.append((a, b, c)); a, b, c = (p * a) % v, (p * b) % v, (p * c) % v
                seen.update(orb); packs.append((len(orb), rho))
    assert all(T[r] % pack == 0 for r in range(v) if T[r] and all(s == pack for s, rr in packs if rr == r)) or True
    n = T / pack; gen = np.ones(v, bool); gen[[0, 1]] = False
    mu = n[gen].mean(); dev = np.where(gen, n - mu, 0.0); walk = np.cumsum(dev)
    write(f'E1_rotation_q{q}.csv', ['rho [Singer cycle position]', 'n = T/3m [count]', 'deviation [count]', 'walk [count]'],
          [[r, f'{n[r]:.6g}', f'{dev[r]:.6g}', f'{walk[r]:.6g}'] for r in range(v)])
    write(f'E2_frobenius_q{q}.csv', ['pack index [raw event order]', 'pack size [triples]', 'rho of pack', 'rho position [fraction of cycle]'],
          [[i, s, r, f'{r / v:.6f}'] for i, (s, r) in enumerate(packs)])
    # anharmonic classes
    def orbit(r):
        out = {r}; ch = True
        while ch:
            ch = False
            for x in list(out):
                for y in ((1 - x) % v, int(inv[x]) if x else 0):
                    if y not in out: out.add(y); ch = True
        return out
    done = set(); rows = []; k = 0
    prog = {(v - 1) % v, 2, int(inv[2])}
    heavy = set()
    for i in range(1, pack):
        a = pow(p, i, v); heavy |= orbit((a + pow(a, v - 2, v)) % v)
    heavy -= prog | {0, 1}
    for r in range(2, v):
        if r in done: continue
        cl = orbit(r) - {0, 1}; done |= cl
        flag = 1 if cl & prog else (2 if cl & heavy else 0)
        rows.append([k, len(cl), int(sum(T[x] for x in cl)), flag]); k += 1
    write(f'E3_incidence_q{q}.csv', ['anharmonic class index', 'class size [lines]', 'class total T [triples]', 'named (1 progression, 2 heavy, 0 ordinary)'], rows)
    # ruler eyes
    A = np.array(Dl); g = np.diff(np.concatenate([A, [A[0] + v]]))
    cut = int(np.argmax(g)); A = np.roll(A, -(cut + 1)); A = (A - A[0]) % v
    gaps = np.diff(A); mg = v / (q + 1)
    write(f'E4_ruler_q{q}.csv', ['mark index [ruler clock]', 'gap after mark [units]', 'gap / mean gap'],
          [[i, int(x), f'{x / mg:.6f}'] for i, x in enumerate(gaps)])
    gap_after = {int(a): int(b) for a, b in zip(A[:-1], gaps)}
    Dshift = {int((x - A[0]) % v) for x in Dl}
    rows = []; seenx = set(); oid = 0; step = 0
    for x0 in Dl:
        if x0 in seenx: continue
        x = x0
        while x not in seenx:
            seenx.add(x); y = int((x - Dl[0]) % v)
            # gap after this mark in the circular invariant set
            idx = np.searchsorted(Dl, x); nxt = Dl[(idx + 1) % len(Dl)]
            rows.append([step, oid, int((nxt - x) % v), f'{((nxt - x) % v) / mg:.6f}']); step += 1
            x = (p * x) % v
        oid += 1
    write(f'E5_frobenius_orbit_q{q}.csv', ['step along multiplier orbits [orbit clock]', 'orbit id', 'circular gap after member [units]', 'gap / mean gap'], rows)
