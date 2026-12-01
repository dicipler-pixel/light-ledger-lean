#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
lean finite_combinatorics.lean > finite_combinatorics.out 2>&1
if rg -n 'sorryAx|error:' finite_combinatorics.out; then
  echo 'unexpected error or sorryAx above' >&2
  exit 1
fi
printf 'Finite injection and Singer fibre lemmas compiled; no errors or sorryAx.\n'
