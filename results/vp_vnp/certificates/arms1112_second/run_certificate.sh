#!/bin/sh
# Full exact arms-(1,1,1,2) certificate. Expected runtime: a few minutes.
set -eu
mkdir -p results
CXX=${CXX:-g++}
"$CXX" -O3 -march=native -fopenmp -Wall -Wextra certify_1112.cpp -o certify_1112
OMP_NUM_THREADS=${OMP_NUM_THREADS:-4} ./certify_1112 path > results/path_full.stdout 2> results/path_full.out
cat results/path_full.out
OMP_NUM_THREADS=${OMP_NUM_THREADS:-4} ./certify_1112 triangle > results/triangle_full.stdout 2> results/triangle_full.out
cat results/triangle_full.out
OMP_NUM_THREADS=${OMP_NUM_THREADS:-4} ./certify_1112 emptycentre > results/emptycentre_full.stdout 2> results/emptycentre_full.out
cat results/emptycentre_full.out
python3 independent_audit.py | tee results/independent_audit.out
python3 test_core.py | tee results/test_core.out
# All six files must be empty. The C++ exit status already enforces this,
# and these checks make the deliverable explicit.
test ! -s results/singular_path.txt
test ! -s results/negative_path.txt
test ! -s results/singular_triangle.txt
test ! -s results/negative_triangle.txt
test ! -s results/singular_emptycentre.txt
test ! -s results/negative_emptycentre.txt
printf '%s\n' 'PASS: arms (1,1,1,2), all maps, all exact census, stationary and audit checks.'
