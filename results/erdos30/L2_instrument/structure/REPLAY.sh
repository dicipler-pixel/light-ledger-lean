#!/bin/sh
# d8 replay: regenerates every number in REPORT.md from constructions256.json, from scratch.
# usage:  bash REPLAY.sh            (~45 s, single core)
set -e
cd "$(dirname "$0")"
echo "== 1/7 input data is a perfect (v,k,1) difference set, 0 in D anomaly =="
python3 check01_data.py | tail -4
echo "== 2/7 multiplier orbit: H=<p>, |H|=3m, K=<p,-1>, Gamma on K-cosets =="
python3 check02_orbit.py > /dev/null
python3 - <<'EOF'
import json
d=json.load(open('orbit.json'))
print('sets checked:', len(d))
print('H==<p> (stab==ordp) and |H|==3m for all:', all(r['stab']==r['ordp']==3*r['m'] for r in d))
print('|K|==6m for all:', all(r['ordK']==6*r['m'] for r in d))
print('Gamma constant on K-cosets for all:', all(r['gamma_on_K'] for r in d))
print('pD is a translate of D for all:', all(r['frob_pD_translate'] for r in d))
print('images*stab==phi for all:', all(r['images']*r['stab']==r['phi'] for r in d))
print('sum phi =', sum(r['phi'] for r in d), ' sum distinct images =', sum(r['images'] for r in d))
EOF
echo "== 3/7 ratio structure r(u)=|D cap uD| =="
python3 check03_ratios.py > /dev/null
echo "== 4/7 summary table -> structure.csv, congruence law =="
python3 check04_summary.py | head -2
echo "== 5/7 aggregates =="
python3 check05_aggregates.py | head -12
echo "== 6/7 gcd classes of D =="
python3 check06_gcdclasses.py | tail -4
echo "== 7/7 exact gcd-stratified ratio identity =="
python3 check07_ratio_identity.py
echo "== done; table in structure.csv =="
