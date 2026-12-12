---
status: in progress
priority: P0
complexity: 4
readiness: 100%
agent: OpenAI / Pickme
---

# T2. Second uncovered C framework batch

Part of SDK issue #1, based on the T1 pilot branch. Review ColorSync, PCSC, OpenAL, OpenCL and DiscRecording public C headers; test generation and official interop on SDK 27.2. Reuse platform dependencies, preserve generated definitions as local artifacts only, record per-framework progress and explicit limitations. No hardware operations or privileged actions in the consumer.

## Execution

1. Inspect public umbrella maps and selected header scopes, excluding private interfaces.
2. Probe Natigen 0.1.0 on each reviewed public header, then compile with official Kotlin/Native cinterop.
3. Generalize the existing definition generation/Gradle setup, add independent KMP modules for successful candidates and a synthetic consumer using safe representative calls.
4. Verify Gradle execution, deterministic definitions and target-specific report. Keep unresolved candidates explicit. Optional legacy cross-link only with cached 2.4.21.
