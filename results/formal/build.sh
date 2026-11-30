#!/usr/bin/env bash
# Build the formal side of the fit audit.
#
# Needs Lean 4.35.0 on PATH with Mathlib prebuilt (the VM's LEAN_PATH already points at it),
# and the oleans of the three sibling libraries. Point these three at wherever you built them:
#   LIGHT      the light-ledger-lean modules   (LightBridges, LightSpectral, ...)
#   MATTERGAS  the MatterGas modules           (MatterGas.Scalar, MatterGas.Boundary, ...)
#   VOTKP      the votkp-lean modules          (VOTKP.Smith, ...)
set -euo pipefail
HERE=$(cd "$(dirname "$0")" && pwd)
REPO=$(cd "$HERE/../.." && pwd)

LIGHT=${LIGHT:-$REPO/.scratch/build}
MATTERGAS=${MATTERGAS:-$REPO/.scratch/mg}
VOTKP=${VOTKP:-$REPO/.scratch/fit/vkfull/votkp-lean-881386a}

export LEAN_PATH="$HERE:$LIGHT:$MATTERGAS:$VOTKP:${LEAN_PATH:-}"

echo "== Seams.lean"
lean "$HERE/Seams.lean"
echo "== Refutations.lean"
lean "$HERE/Refutations.lean"
echo "== Joins.lean"
lean "$HERE/Joins.lean"
echo "== Thm38_one_mode.lean"
lean "$HERE/Thm38_one_mode.lean"
echo "== VpVnp.lean"
lean "$HERE/VpVnp.lean"
echo "== Section2.lean"
lean "$HERE/Section2.lean"
echo "== SingerSelection.lean (Erdos 30 gap lane, external review: extremal selection lemmas)"
lean "$HERE/SingerSelection.lean"
echo "== SingerFourier.lean (Erdos 30 gap lane: the six-term quadratic-form contradiction)"
lean "$HERE/SingerFourier.lean"
echo "== SingerFibre.lean (Erdos 30 gap lane: joint block capacity and the Singer fibre identities)"
lean "$HERE/SingerFibre.lean"
echo "== Seams, Refutations, Joins, Thm38_one_mode, VpVnp, Section2 and the three Singer files compiled"
