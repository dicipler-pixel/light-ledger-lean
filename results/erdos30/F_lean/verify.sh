#!/usr/bin/env bash
set -euo pipefail

cd "$(dirname "$0")"
mkdir -p results
export LEAN_PATH="$PWD${LEAN_PATH:+:$LEAN_PATH}"

lean -o SidonCert.olean SidonCert.lean
/usr/bin/time -f 'elapsed=%e maxrss=%MKB' lean KernelValues.lean \
  2>&1 | tee results/kernel-values.log
/usr/bin/time -f 'elapsed=%e maxrss=%MKB' lean ExactValues.lean \
  2>&1 | tee results/native-values.log
/usr/bin/time -f 'elapsed=%e maxrss=%MKB' lean -o Plateau.olean Plateau.lean \
  2>&1 | tee results/plateau.log

# Optional timing/display run (about two minutes in this VM):
# /usr/bin/time -f 'elapsed=%e maxrss=%MKB' lean Bench.lean \
#   2>&1 | tee results/bench-0-18.log
