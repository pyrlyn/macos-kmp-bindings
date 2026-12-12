#!/usr/bin/env bash
set -euo pipefail
if [ "$#" -ne 1 ]; then
  echo 'Usage: tools/verify_spatial_double_blocker.sh <Kotlin/Native 2.5.0 home>' >&2
  exit 2
fi
kn="$1"
cd "$(dirname "$0")/.."
"$kn/bin/konanc" -version 2>&1 | grep -F 'Kotlin/Native: 2.5.0'
klib=spatial/build/classes/kotlin/macosArm64/main/cinterop/spatial-cinterop-spatial
test -f "$klib/default/manifest"
mkdir -p .build/spatial-blocker
log=.build/spatial-blocker/compile.log
if "$kn/bin/konanc" -target macos_arm64 -produce library -library "$klib" \
    tools/fixtures/spatial_double_byvalue.kt -o .build/spatial-blocker/fixture >"$log" 2>&1; then
  echo 'Double-precision direct consumer compiled unexpectedly; reassess the recorded blocker.' >&2
  exit 1
fi
grep -F 'is not supported here: not a structure or too complex' "$log"
# Match the double type exactly; SPPoint3DFloat must not satisfy this check.
grep -E 'SPPoint3D([^A-Za-z0-9_]|$)' "$log"
echo 'Confirmed known Kotlin/Native direct by-value compile blocker; runtime not established.'
