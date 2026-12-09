---
status: in progress
priority: P0
complexity: 4
readiness: 100%
agent: OpenAI / Pickme
---

# T1. Inventory macOS SDK and pilot public C bindings

Issue #1. Generate an SDK inventory without distributing Apple SDK material. Detect Kotlin/Native-provided bindings and reuse them; generate additional bindings with pinned Natigen for reviewed public C headers only. Build KMP modules and a consumer with Kotlin/Native 2.5.0; verify macOS arm64 runtime and macOS x64 linking where supported by the requested SDK target. Record exact coverage, tool versions and unsupported cases. No public release, CI, or copied SDK headers.

## Execution

1. Inspect Xcode public frameworks, module maps, public headers and platform definitions for both Kotlin targets.
2. Produce deterministic JSON metadata with no SDK paths; keep SDK contents and .def output local.
3. Implement per-framework KMP modules: CoreFoundation, CoreGraphics and CoreServices reuse platform libraries; review a small additional C framework for real Natigen generation.
4. Compile/link/run a representative consumer and record target-specific results. Test generator and inventory safety and reproducibility.
