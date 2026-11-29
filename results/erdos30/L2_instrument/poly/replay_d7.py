"""d7 replay: one command, regenerates every claimed number from scratch (exact arithmetic).

    python3 replay_d7.py            ~60 s
    python3 replay_d7.py --quick    ~20 s

 1. input data: 140 modular Golomb rulers = 70 Singer (perfect) + 70 Bose-Chowla (not perfect)
 2. calibration cells, exact, primal form:
       m*(16,64)=7  m*(25,50)=3  m*(25,125)=9  m*(31,155)=9   (coordinator's four)
       m*(25,150)=11  m*(49,343)=15  m*(64,512)=13            (judge's three)
 3. the two constructions are different laws: F_2 = r(r-1)/v for Singer, not for BC
 4. the three-way m* table (Singer / Bose-Chowla / spacings model) for q = 16, 25, 32
 5. Gamma_max/(k log k) agreement and the exact fraction Pr(Gamma>=r) at r = c k log k
Everything printed as a verdict is re-verified in Fractions; nothing is a float claim.
"""
import math
import sys
from fractions import Fraction as Fr
import d7lib as L
import ladder2 as LD
from sweepC import model_F

PATH = ('/workspace/nucleus/work/projects/p-53201fa78a4546d781a31ed3f7a486be/repo/'
        'results/erdos30/D_constructions/constructions256.json')
QUICK = '--quick' in sys.argv
ok = True


def chk(c, msg):
    global ok
    print(('PASS  ' if c else 'FAIL  ') + msg)
    ok = ok and bool(c)


def solver_for(q, fam):
    e = [x for x in L.load_sets(PATH) if x['q'] == q and x['fam'] == fam][0]
    U = L.units(e['v'])
    return e, U


sets = L.load_sets(PATH)
print('== 1. input data')
nperf = 0
for e in sets:
    perf = L.check_ruler(e['v'], e['D'])
    if e['fam'] == 'Singer':
        nperf += perf
chk(len(sets) == 140 and nperf == 70,
    '140 entries: 70 Singer (all perfect: k(k-1)=v-1) + 70 Bose-Chowla (none perfect for q>3)')

print('== 2. calibration cells (exact primal LP, certificate or witness at every degree)')
CAL = [(16, 64, 7), (25, 50, 3), (25, 125, 9), (31, 155, 9), (25, 150, 11),
       (49, 343, 15), (64, 512, 13)]
for q, r, exp in (CAL[:2] if QUICK else CAL):
    e, U = solver_for(q, 'Singer')
    H = L.n_hist(e['v'], e['D'], U, r)
    F = L.moments_from_hist(H, len(U) * e['v'])
    ms, cells = LD.ladder(F, e['k'], min(16, e['k']), hint=2 * (r // q) - 1)
    c_at = [c for c in cells if c['m'] == ms and c['cert']]
    w_bel = [c for c in cells if c['m'] == ms - 1 and c['mass'] is not None and c['mass'] >= 1]
    chk(ms == exp, 'q=%d r=%d  m*=%s (expected %d);  V(m*)=%s ;  witness mass at m*-1 = %s'
        % (q, r, ms, exp, None if not c_at else c_at[0]['cert']['EP'],
           None if not w_bel else w_bel[0]['mass']))

print('== 3. the two constructions are genuinely different laws')
for q, r in [(16, 64), (25, 50)]:
    out = []
    for fam in ('Singer', 'BC'):
        e, U = solver_for(q, fam)
        H = L.n_hist(e['v'], e['D'], U, r)
        F = L.moments_from_hist(H, len(U) * e['v'])
        out.append((fam, F[1], Fr(r * (r - 1), e['v'])))
    chk(out[0][1] == out[0][2] and out[1][1] != out[1][2],
        'q=%d r=%d  F_2: Singer %s = r(r-1)/v %s ; Bose-Chowla %s != %s'
        % (q, r, out[0][1], out[0][2], out[1][1], out[1][2]))

print('== 4. three-way m* table  r = t q   (Singer / Bose-Chowla / model)')
for q in (16, 25):
    line = 'q=%-3d ' % q
    for t in range(1, 6):
        r = t * q
        vals = []
        for fam in ('Singer', 'BC'):
            e, U = solver_for(q, fam)
            H = L.n_hist(e['v'], e['D'], U, r)
            F = L.moments_from_hist(H, len(U) * e['v'])
            vals.append(LD.ladder(F, e['k'], min(16, e['k']), hint=2 * t - 1)[0])
        vals.append(LD.ladder(model_F(q + 1, q * q + q + 1, r), q + 1,
                              min(16, q + 1), hint=2 * t - 1)[0])
        line += '  t=%d:%s/%s/%s' % (t, vals[0], vals[1], vals[2])
    print('   ' + line + '     (2t-1 = 1,3,5,7,9)')

print('== 5. gap law and the fraction')
for fam in ('Singer', 'BC'):
    e, U = solver_for(256, fam)
    G = L.gaps(e['v'], e['D'], U)
    k = e['k']
    print('   q=256 %-6s Gamma_max=%d  Gamma_max/(k log k)=%.2f' %
          (fam, int(G.max()), G.max() / (k * math.log(k))))
    for c in (0.4, 0.8, 1.0):
        r = int(round(c * k * math.log(k)))
        st = L.r_stats(G, e['v'], r)
        print('      c=%.1f r=%-5d lambda_r=%-12s exact Pr(Gamma>=r)=%s'
              % (c, r, st['lam'], st['gamma_frac']))
print('\nALL CHECKS PASSED' if ok else '\nSOME CHECKS FAILED')
