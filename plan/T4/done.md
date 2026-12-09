# T4 result

Four partial C scopes generated and compiled/linked: HIToolbox `CarbonEventsCore.h` (nested Carbon umbrella), CoreMediaIO `CMIOSampleBuffer.h`, VideoDecodeAcceleration `VDADecoder.h`, NetFS `NetFS.h`. Actual ARM64 Gradle sample passes event-clock monotonicity, synthetic in-memory CoreMedia marker sequence and VDA public key. NetFS typed function reference compiles and links; the native import symbol and load command were inspected, with no call made. Natigen excludes unsupported `NetFSMountURLAsync` block callback explicitly.

Foundation and AppKit platform reuse pilot passes fixed NSUUID and in-memory NSColor checks through the same `platform.darwin.NSObject` API, without duplicating Objective-C bindings or invoking UI. Natigen 0.1.0 accepts C/C++ only; future missing Objective-C generation requires separate work.

All 13 generated definitions `--check` PASS; separate cached Kotlin/Native 2.4.21 full x64 generation and link PASS (runtime not run); earlier regressions pass and DiscRecording remains BLOCKED. Cumulative report 19 partial scopes, 17 representative runtime PASS, one runtime-blocked and one declaration-only. Four inventory/coverage unit tests PASS. No SDK materials, paid CI, release, network/device actions, or other repo changes.
