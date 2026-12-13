#!/usr/bin/env bash
# This command never accesses the network. Use fetch.py first.
set -euo pipefail
cd "$(dirname "$0")"
[[ -z "${PYTHONOPTIMIZE:-}" ]] || { echo 'Enable Python assertions' >&2; exit 1; }
python fetch.py --offline
case "${1:-full}" in
  field)
    (cd field && bash run.sh)
    python check.py --group field
    ;;
  lab)
    (cd lab && bash prepare.sh && bash replay.sh)
    python check.py --group lab
    ;;
  full)
    (cd field && bash run.sh)
    (cd lab && bash prepare.sh && bash replay.sh)
    python check.py
    ;;
  *) echo 'Choose field, lab, or full' >&2; exit 2 ;;
esac
