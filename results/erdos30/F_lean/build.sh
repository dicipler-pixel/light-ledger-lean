#!/usr/bin/env bash
# Rebuild the Erdős 30 Lean development. Lean 4.35.0 with the prebuilt Mathlib at
# /opt/mathlib, so `lake` is not used: plain `lean` with LEAN_PATH, one file at a time,
# in dependency order. Measure: 4.4 s, 4.5 s, 23 s, 90 s (ExactValues uses native_decide).
set -euo pipefail
cd "$(dirname "$0")"
export LEAN_PATH="$PWD:${LEAN_PATH:-}"
lean -o SidonCert.olean     SidonCert.lean
lean -o Plateau.olean       Plateau.lean        # prints #print axioms for the deletion theorems
lean -o KernelValues.olean  KernelValues.lean   # h(0..9) by `decide`
lean -o ExactValues.olean   ExactValues.lean    # h(10..18) by `native_decide`
python3 check_results.py
