#!/usr/bin/env bash
# Inputs for check_independent.py: the same four OEIS b-files the audit uses.
# Not vendored (OEIS content is CC BY-SA 4.0; this repository is MIT / CC BY 4.0).
set -euo pipefail
cd "$(dirname "$0")"
mkdir -p fetched
for a in A003022 A106683 A143824 A227590; do
  curl -fsSL "https://oeis.org/$a/b${a:1}.txt" -o "fetched/$a.txt"
done
printf 'fetched/ready: '; ls fetched | tr '\n' ' '; echo
