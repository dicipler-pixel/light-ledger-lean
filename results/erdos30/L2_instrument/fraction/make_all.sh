#!/bin/bash
# Regenerate and recheck every number in bridge.md.  Exact arithmetic throughout.
# Usage: bash make_all.sh      (about 30 s on one core)
set -euo pipefail
cd "$(dirname "$0")"

echo "== 1. model formulas + brute-force check (7 exact cases) =="
python3 -B model_gapcount.py

echo; echo "== 2. model fraction by full enumeration (small cases) =="
python3 -B model_TRUE_fraction.py

echo; echo "== 3. independent replays: q=25,r=100 (A-lane) and q=32,r=115 (B-lane) =="
python3 -B replay.py

echo; echo "== 4. ledger on the record's 375 exact rows; CS vs Stein =="
python3 -B bridge_analysis.py

echo; echo "== 5. sharpness + dominance of the two-moment bound (269 rows) =="
python3 -B two_moment_bound.py

echo; echo "== 6. three moments do not decide B* =="
python3 -B three_moment_no_go.py

echo; echo "== 7. Singer vs model at r = round(c k log k) =="
python3 -B singer_vs_model.py | tail -36

echo; echo "== 8. the c-transition in the Singer data =="
python3 -B transition.py

echo; echo "== 9. new rows at q > 81 (the record stops at 81) =="
timeout 600 python3 -B extend_surface.py 101 121 128 169 243 256

echo; echo "== 10. the model at unbounded k =="
timeout 300 python3 -B model_large_k.py

echo; echo "ALL CHECKS PASSED"
