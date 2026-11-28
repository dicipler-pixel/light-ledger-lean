#!/usr/bin/env bash
# Verify every entry point in results/erdos30, then pack the tree for transfer.
set -euo pipefail
cd "$(dirname "$0")"
fail=0
run() { echo "== $*"; if ! "$@"; then echo "   FAILED: $*"; fail=1; fi; }

run bash    -c 'cd A_upper_bounds && python3 verify_certificates.py && python3 integer_refinement.py'
run bash    -c 'cd A_upper_bounds && sha256sum -c SHA256SUMS >/dev/null && echo "A hashes OK"'
[ -d fetched ] || run bash fetch_data.sh
[ -d B_table_audit/data ] || run bash B_table_audit/fetch_data.sh
run bash    -c 'cd B_table_audit && python3 audit.py >/dev/null && echo "B audit OK"'
run python3 check_independent.py
run python3 C_endpoint/check_endpoint.py
run python3 F_lean/check_results.py
[ -d G_excess/data ] || run bash G_excess/fetch_data.sh
run python3 G_excess/check_excess.py
run bash    -c 'cd D_constructions && python3 -B verify_certificates.py constructions256.json >/dev/null && echo "D OK"'
run bash    -c 'cd E_modular && python3 verify.py modular_1_100.csv --powerset-max 16 --decision-max 47 >/dev/null && echo "E OK"'

mkdir -p handoff
tar --exclude='./handoff' --exclude='*/data' --exclude='*/fetched' --exclude='*.olean' \
    -czf handoff/erdos30.tar.gz .
echo "== packed $(du -h handoff/erdos30.tar.gz | cut -f1) into handoff/erdos30.tar.gz"
[ "$fail" -eq 0 ] && echo "== ALL ENTRY POINTS PASS" || echo "== SOME ENTRY POINTS FAILED"
exit "$fail"
