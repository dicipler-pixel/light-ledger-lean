#!/usr/bin/env bash
set -euo pipefail
threads="${OMP_NUM_THREADS:-4}"
export OMP_NUM_THREADS="$threads"
CXX="${CXX:-g++}"
flags=(-O3 -march=native -fopenmp -std=c++17)
python3 audit122_arithmetic.py | tee audit122_arithmetic.out
"$CXX" -O3 -march=native laminar_selftest.cpp -o laminar_selftest
./laminar_selftest | tee laminar_selftest.out
python3 audit_full122.py | tee audit_full122.out
python3 audit_empty122.py | tee audit_empty122.out
"$CXX" "${flags[@]}" full122_certificate.cpp -o full122_certificate
/usr/bin/time -f 'full wall=%e user=%U rss=%MKB' ./full122_certificate > full122_certificate.out
"$CXX" "${flags[@]}" empty122_certificate.cpp -o empty122_certificate
/usr/bin/time -f 'empty wall=%e user=%U rss=%MKB' ./empty122_certificate > empty122_certificate.out
python3 verify_certificate_outputs.py
printf 'FULL arms (1,2,2) CERTIFICATE: PASS\n'
