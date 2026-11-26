#!/usr/bin/env bash
set -euo pipefail
# Full exact certificate; four CPU cores recommended. No floating-point arithmetic.
g++ -O3 -std=c++17 arms122_certificate.cpp -o arms122_certificate
g++ -O3 -std=c++17 selftest_certificate122.cpp -o selftest_certificate122
mkdir -p certificate_run
./selftest_certificate122 > certificate_run/selftest.out 2>&1
cat certificate_run/selftest.out
pids=()
for j in 0 1 2 3; do
  (cd certificate_run && ../arms122_certificate "$j" 4 > "run_${j}.out" 2> "run_${j}.log") &
  pids+=("$!")
done
for p in "${pids[@]}"; do wait "$p"; done
python3 summarize_certificate.py | tee certificate_run/summary.out
python3 verify_singular122.py certificate_run/singular_grams_unique.txt \
  > certificate_run/verify_singular.out
cat certificate_run/verify_singular.out
python3 resolve_singular122.py certificate_run/singular_grams_unique.txt \
  | tee certificate_run/resolve_singular.out
sha256sum arms122_certificate.cpp selftest_certificate122.cpp \
  verify_singular122.py resolve_singular122.py summarize_certificate.py \
  certificate_run/run_*.log certificate_run/singular_grams_unique.txt \
  certificate_run/summary.out certificate_run/verify_singular.out \
  certificate_run/resolve_singular.out > certificate_run/SHA256SUMS.final
cat certificate_run/SHA256SUMS.final
printf '%s\n' 'ARMS (1,2,2) CERTIFICATE PASS'
