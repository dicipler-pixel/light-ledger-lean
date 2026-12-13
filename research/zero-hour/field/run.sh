#!/usr/bin/env bash
set -euo pipefail
export OPENBLAS_NUM_THREADS=1
export RAW=raw
mkdir -p log
run_replay() {
  local dir="$1" name="$2"
  shift 2
  echo "$dir/$name"
  (cd "$dir" && python "$name.py" "$@") >"log/${dir//\//-}-$name.log"
}
(cd phase && python extract.py eth.zip)
for module in four balanced sensitivity verify;do run_replay color "$module";done
run_replay phase replay
run_replay phase check
run_replay atomic lif
run_replay atomic check
run_replay adversary cross ../../lab/Beuting2020_ApplPhysB_Raw-data.zip
run_replay quantum replay
run_replay quantum coincidence
run_replay storage peaks
run_replay storage robust
run_replay storage unfiltered
run_replay storage/ensemble timing
run_replay storage/ensemble recheck
run_replay comparison check
python pairing.py >pairing.log
python build.py
node verify_atlas.js
