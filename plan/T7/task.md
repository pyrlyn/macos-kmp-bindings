---
status: in progress
priority: P0
complexity: 4
readiness: 100%
agent: OpenAI / Pickme
---

# T7. Utility C and header-only scopes with explicit coverage granularity

Part of SDK issue #1, stack on T6. Review APR/APR-util version and base64 APIs, modern Mach-O architecture lookup, Mach-O fat structure layout, Spatial angle math, and Net-SNMP version metadata. Only synthetic local data, no network/device/auth/file or system activity. Verify actual imported symbols where present and distinguish header-only bridges/layout from SDK native imports.

## Execution

1. Use the discovery shortlist, verify local SDK public headers, existing platform metadata and linker stubs; probe Natigen and cinterop.
2. Group related shared-header inputs into one module when needed; preserve exact header roots and no duplicate platform types.
3. Run representative semantic checks, automated per-scope compile/link checks and cached legacy x64 where practical. Distinguish no imported SDK symbol for header-only scopes.
4. Add discovery-vs-measured coverage granularity metrics, preserve blockers, open private stacked draft. No SDK copying, paid CI or publication.
