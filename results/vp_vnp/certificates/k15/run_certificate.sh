#!/usr/bin/env bash
set -euo pipefail
export LC_ALL=C
cd "$(dirname "$0")"
CXX=${CXX:-g++}
CXXFLAGS=(-O3 -std=c++17 -march=native)
"$CXX" "${CXXFLAGS[@]}" test_exact_kkt.cpp -o test_exact_kkt
"$CXX" "${CXXFLAGS[@]}" -fopenmp triangle_exact.cpp -o triangle_exact
"$CXX" "${CXXFLAGS[@]}" -fopenmp c5_exact.cpp -o c5_exact
python3 independent_identities.py
./test_exact_kkt
OMP_NUM_THREADS=${OMP_NUM_THREADS:-4} ./triangle_exact
OMP_NUM_THREADS=${OMP_NUM_THREADS:-4} ./c5_exact
printf 'FULL K_{1,5} CERTIFICATE: PASS\n'
