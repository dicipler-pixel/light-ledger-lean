# SCRIPT: SIDON_VS_SYMMETRY
# Item 5: split the best-excess gap between Singer/Bose (q = 2^m) and random sets into a symmetry part and a Sidon part,
# using the round-1 full sweep (break_eye full mode: set = Sidon + x2-symmetric, rinv = x2-symmetric random orbit union
# (not Sidon), rand = uniform random k-subset (neither)). Readings: largest gap ratio Gamma/(mu ln k), empty-bubble excess
# E0 = k - sqrt(v - L0), best excess E* = max_m (k - m - sqrt(v - L_m)) and the inside-mark gain E* - E0.
# symmetry part = rinv - rand ; Sidon part (at the fixed point) = set - rinv ; generic Sidon part (no symmetry, prime q) = set - rand.
import json, math
rows=[json.loads(l) for l in open('/home/claude/bb/false_r1_break/full.jsonl')]
def E(d,st,m): L=st['Lmax'][m]; return d['k']-m-math.sqrt(d['v']-L)
def Es(d,st): return max(E(d,st,m) for m in range(25) if st['Lmax'][m]>0)
print("fam q    | Gamma ratio set rinv rand | E0 set rinv rand | E* set rinv rand | inside gain set rinv rand | symmetry part E* | Sidon part E* (set-rinv)")
for d in rows:
    if d['p']!=2 or d['q']<128 or 'rinv' in d and False: continue
    if 'rinv' not in d: continue
    mu=d['v']/d['k']; g=lambda st: st['Gmax']/(mu*math.log(d['k']))
    S,RI,R=d['set'],d['rinv'],d['rand']
    print("%s %5d | %.2f %.2f %.2f | %.2f %.2f %.2f | %.2f %.2f %.2f | %.2f %.2f %.2f | %+.2f | %+.2f"%(d['fam'],d['q'],g(S),g(RI),g(R),E(d,S,0),E(d,RI,0),E(d,R,0),Es(d,S),Es(d,RI),Es(d,R),
          Es(d,S)-E(d,S,0),Es(d,RI)-E(d,RI,0),Es(d,R)-E(d,R,0),Es(d,RI)-Es(d,R),Es(d,S)-Es(d,RI)))
print("\nGeneric Sidon part (q not a power of 2, q >= 500): E* set - rand, and mean outer-size-biased gap")
for d in rows:
    if d['p']!=2 and d['q']>=500:
        print("%s %5d p=%d  E* set %.2f rand %.2f diff %+.2f | 2*size-biased mean gap set %.3f rand %.3f"%(d['fam'],d['q'],d['p'],Es(d,d['set']),Es(d,d['rand']),Es(d,d['set'])-Es(d,d['rand']),2*d['set']['mean_sizebiased'],2*d['rand']['mean_sizebiased']))
