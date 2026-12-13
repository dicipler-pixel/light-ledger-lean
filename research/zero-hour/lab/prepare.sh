#!/usr/bin/env bash
set -euo pipefail
mkdir -p logs
for part in cache gated; do
  if [[ -e "$part" ]]; then
    echo "Existing $part. Use a fresh working copy for a new draw." >&2
    exit 1
  fi
done
python -u sample.py >logs/sample.log &
first=$!
python -u gates.py >logs/gates.log &
second=$!
failed=0
wait "$first" || failed=1
wait "$second" || failed=1
exit "$failed"
