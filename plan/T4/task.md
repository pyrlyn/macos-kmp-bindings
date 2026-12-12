---
status: in progress
priority: P0
complexity: 4
readiness: 100%
agent: OpenAI / Pickme
---

# T4. Nested C framework and Objective-C platform pilot

Part of SDK issue #1, stack on T3. Review public leaf scopes HIToolbox, CoreMediaIO, VideoDecodeAcceleration, and NetFS; add Foundation/AppKit platform reuse pilot with exact shared NSObject type. Do not perform network, device, hardware, user-input, or GUI interactions. Natigen Objective-C support is a separate future task.

## Execution

1. Probe selected C headers with pinned Natigen and official cinterop. Record parse and declaration failures.
2. Extend reviewed catalog to nested SDK frameworks and explicitly needed compiler options only. Reuse platform types.
3. Add separate KMP C modules for successful scopes and safe local runtime or declaration/link-only checks; use Foundation/AppKit existing platform classes for Objective-C compatibility.
4. Verify regressions, deterministic definitions, and target-specific coverage. Preserve unresolved blockers and publish separate stacked draft, no Apple SDK content or CI/publication.
