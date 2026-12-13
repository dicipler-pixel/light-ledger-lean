#!/usr/bin/env bash
set -euo pipefail
mkdir -p logs
export OPENBLAS_NUM_THREADS=1
run_check() {
 echo "$1"
 python "$1.py" >"logs/$1.log" 2>&1 || { tail -12 "logs/$1.log"; exit 1; }
}
run_check sampling-audit
run_check rare
python score.py full >logs/full.log
run_check score
python -c "from score import compute,np;[compute(np.load(f'gate{H}.npz')['q'],str(H)) for H in (100,200)]" >logs/gated.log
for check in ratios exceptions order readjoint joint dots peak frames reorder field equal-frames switches enumerate_blocks compare scale spectra controls pressure-independent colors robust-color lab; do
 run_check "$check"
done
node lab-test.js |tee logs/interaction.log
