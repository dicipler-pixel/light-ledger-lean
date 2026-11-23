#!/usr/bin/env bash
set -euo pipefail
# One BLAS thread is enforced by the Python scripts themselves.
python3 c1_coefficient.py --quick-check --outdir run_full
python3 c1_slope.py --quick-check --sizes 200,400,800,1200,1600,2400,3200,4800,6400,8000,10000,12000,16000,24000 --outdir run_slope
python3 c1_dense_analysis.py --spectra-dir run_slope/spectra --outdir run_safe
python3 validate_c1.py
