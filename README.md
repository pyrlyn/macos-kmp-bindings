# macOS KMP bindings

Modular Kotlin Multiplatform access to the macOS SDK. The project generates only uncovered public C API bindings with Natigen and official Kotlin/Native cinterop; it reuses `platform.*` for bindings already shipped by Kotlin/Native. Objective-C and C++ coverage will be developed in separate batches.

## First pilot

The modules `corefoundation`, `coregraphics` and `coreservices` prove reuse of existing platform libraries. Their small facade functions are examples, not replacements for complete platform packages. `lsm` adds a genuinely uncovered public C framework (LatentSemanticMapping) via Natigen, and `sample` is a KMP consumer. It exercises actual native calls, including direct imports of generated C declarations and shared CoreFoundation types.

| Module | Binding source | 2.5.0 macOS arm64 | 2.5.0 macOS x64 |
| --- | --- | --- | --- |
| CoreFoundation | `platform.CoreFoundation` | representative runtime PASS | unsupported by toolchain |
| CoreGraphics | `platform.CoreGraphics` | representative runtime PASS | unsupported by toolchain |
| CoreServices | `platform.CoreServices` | representative runtime PASS | unsupported by toolchain |
| LatentSemanticMapping | Natigen 0.1.0 + cinterop | generated, compiled, linked, representative runtime PASS | unsupported by toolchain |

These are framework-level representative checks, not claims that every public symbol works. macOS x64 is deprecated in Kotlin/Native 2.4.21 and removed from the 2.5.0 target list. A separate cached 2.4.21 toolchain can cross-compile/link the pilot, but does not establish native x64 runtime or default KMP packaging support.

## Install and reproduce locally

Use a licensed local Xcode SDK, Python 3 and `mise` tools pinned in `mise.toml`. Obtain the Natigen 0.1.0 arm64 archive and SHA256SUMS from the [official project release](https://github.com/pyrlyn/natigen/releases/tag/v0.1.0). Verify checksum before extracting the executable. Keep it in `.build/natigen/` (ignored), or specify the absolute path to an already installed matching Natigen. No SDK header, SDK binary, generated KLIB or `.def` containing absolute local paths belongs in Git.

```sh
mise install
mise x -- gradle --offline --no-daemon --max-workers=2 :sample:runDebugExecutableMacosArm64 -Pnatigen="$PWD/.build/natigen/natigen"
python3 tools/generate_lsm.py --natigen .build/natigen/natigen --target macos_arm64 --output lsm/build/generated/lsm.def --check
python3 -m unittest discover -s tools -p 'test_*.py' -v
```

The Gradle command assumes plugin and compiler caches are already available; for a new machine, provision the pinned toolchain before using `--offline`. A successful sample prints `PASS: CoreFoundation, CoreGraphics, CoreServices and Natigen LSM`. Generation occurs on each build to avoid stale definitions when the locally installed SDK changes. The definition and KLIB remain local. The sample tests a representative API call from each module and verifies generated declarations reuse `CFTypeID` from `platform.CoreFoundation`.

To regenerate the metadata-only SDK inventory, using your installed distribution:

```sh
python3 tools/inventory_sdk.py \
  --native-home "$HOME/.konan/kotlin-native-prebuilt-macos-aarch64-2.5.0" \
  --natigen .build/natigen/natigen --output .build/inventory.json
cmp inventory/sdk-27.2.json .build/inventory.json
```

The checked-in snapshot applies specifically to Xcode 27.2 (27B52), SDK 27.2, Kotlin/Native 2.5.0 and Natigen 0.1.0; different SDK/tool versions can legitimately change inventory output. It lists relative header names, module-map names, coarse language hints and framework target status, not header contents or local SDK paths. The 379 framework rows include nested frameworks; 275 have candidate public headers/module maps; 6,321 headers require review. Candidate status does not establish public API documentation, availability, ABI or usable symbols. The standalone `usr/include` root additionally contains 1,424 header candidates and 61 public-layout module maps; their library grouping and availability remain unreviewed. `PrivateFrameworks`, private-named headers, underscore implementation modules and symlinks outside scope are excluded. Swift-only modules without C-family headers are not claimed as bindable.

### Optional legacy x64 check

Only use an existing cached 2.4.21 compiler; this command does not change the project's default toolchain or download dependencies:

```sh
tools/verify_legacy_x64.sh "$PWD/.build/natigen/natigen" "$HOME/.konan/kotlin-native-prebuilt-macos-aarch64-2.4.21"
```

A linked Mach-O x86_64 executable is cross-link evidence, not native runtime acceptance. Do not run it automatically under Rosetta or publish it as a supported architecture.

## Distribution status

This is private development, not a release or SDK redistribution. Public release, Maven packaging, Apple SDK license review, portable metadata and broad framework coverage are separate gates. No paid CI is configured. See `plan/T1/` and `roadmap.md` for scope and evidence.
