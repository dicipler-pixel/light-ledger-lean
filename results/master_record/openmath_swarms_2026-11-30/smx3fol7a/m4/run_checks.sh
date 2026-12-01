#!/usr/bin/env bash
set -euo pipefail

# Re-elaborate everything; no cached .olean files are needed.
lean selection.lean
lean fourier.lean

if rg -n '\b(sorry|admit|axiom)\b' selection.lean fourier.lean; then
    echo 'forbidden incomplete/custom declaration found' >&2
    exit 1
fi

echo 'All formal checks passed. See PROOF.md for the manual compactness/stationarity boundary.'
