#!/usr/bin/env bash
set -euo pipefail
if [ "$#" -ne 2 ]; then
  echo 'Usage: tools/verify_legacy_x64.sh <Natigen 0.1.0 executable> <Kotlin/Native 2.4.21 home>' >&2
  exit 2
fi
natigen="$1"
kn="$2"
cd "$(dirname "$0")/.."
"$kn/bin/konanc" -version 2>&1 | grep -F 'Kotlin/Native: 2.4.21'
"$kn/bin/konanc" -list-targets | grep -F 'macos_x64'
mkdir -p .build/legacy
python3 tools/generate_lsm.py --natigen "$natigen" --target macos_x64 --output .build/legacy/lsm.def
python3 tools/generate_lsm.py --natigen "$natigen" --target macos_x64 --output .build/legacy/lsm.def --check
"$kn/bin/cinterop" -def .build/legacy/lsm.def -target macos_x64 -Xoverride-konan-properties airplaneMode=true -o .build/legacy/lsm
# Source-only compatibility check, not a published Gradle target or runtime result.
"$kn/bin/konanc" -target macos_x64 -Xoverride-konan-properties=airplaneMode=true -library .build/legacy/lsm.klib \
  corefoundation/src/macosArm64Main/kotlin/dev/pyrlyn/macos/corefoundation/CoreFoundation.kt \
  coregraphics/src/macosArm64Main/kotlin/dev/pyrlyn/macos/coregraphics/CoreGraphics.kt \
  coreservices/src/macosArm64Main/kotlin/dev/pyrlyn/macos/coreservices/CoreServices.kt \
  lsm/src/macosArm64Main/kotlin/dev/pyrlyn/macos/lsm/LatentSemanticMapping.kt \
  sample/src/macosArm64Main/kotlin/dev/pyrlyn/macos/sample/Main.kt \
  -o .build/legacy/sample -entry dev.pyrlyn.macos.sample.main
file .build/legacy/sample.kexe | grep -F 'x86_64'
