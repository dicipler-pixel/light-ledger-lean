#!/usr/bin/env bash
# The four OEIS b-files this audit reads. They are not vendored (OEIS content is
# CC BY-SA 4.0; this repository is MIT / CC BY 4.0), so fetch them before running
# audit.py. Nothing here sends anything about the problem: it is a plain GET.
set -euo pipefail
cd "$(dirname "$0")"
mkdir -p data
for a in A003022 A106683 A143824 A227590; do
  curl -fsSL "https://oeis.org/$a/b${a:1}.txt" -o "data/$a-b${a:1}.txt"
  printf '%s  %s\n' "$(sha256sum "data/$a-b${a:1}.txt" | cut -d' ' -f1)" "$a-b${a:1}.txt"
done
