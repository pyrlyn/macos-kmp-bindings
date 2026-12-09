---
status: in progress
priority: P0
complexity: 4
readiness: 100%
agent: OpenAI / Pickme
---

# T5. Standalone public C library scopes and candidate queue

Part of SDK issue #1, stack on T4. Review SQLite, libxslt, editline/readline and menu C headers and existing Expat platform declarations. Test only safe local memory or version/status operations, without filesystem/network/device/service side effects. Detect standalone header aliases and produce a deterministic discovery-only candidate shortlist for future review.

## Execution

1. Probe public headers using pinned Natigen and official cinterop; inspect actual declarations, dependencies and exclusions.
2. Extend catalog for reviewed SDK-local include roots without persisting absolute paths. Add separate modules without duplicate platform types.
3. Execute real ARM64 consumer checks, regenerate definitions and inventory reproducibly, keep unresolved statuses unchanged. Legacy cross-link only via cached compiler.
4. Update aggregate measured coverage and candidate queue, open private stacked draft PR. No hosted CI, publication or Apple SDK material.
