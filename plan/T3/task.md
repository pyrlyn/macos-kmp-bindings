---
status: in progress
priority: P0
complexity: 4
readiness: 100%
agent: OpenAI / Pickme
---

# T3. Public C libraries and framework batch

Part of SDK issue #1, stack on T2. Review LDAP, Kerberos, Tcl and DirectoryService, with safe local synthetic calls only. Detect SDK framework aliases and standalone header providers to avoid duplicate generation. Preserve unresolved previous statuses. No service contacts, credentials, device interactions or global system changes.

## Execution

1. Probe the public headers with pinned Natigen and official cinterop; verify actual declarations.
2. Extend catalog to support reviewed standalone SDK headers where framework wrapper merely redirects. Avoid duplicate platform types and alias generation.
3. Add successful independent modules and actual representative arm64 sample calls. Verify deterministic generation and inventory; optional cached legacy cross-link.
4. Record exact partial scope and blockers in a stacked draft PR, without SDK material, publication or hosted CI.
