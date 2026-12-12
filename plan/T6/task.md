---
status: in progress
priority: P0
complexity: 4
readiness: 100%
agent: OpenAI / Pickme
---

# T6. Useful standalone C scopes from the discovery queue

Part of SDK issue #1, stack on T5. Review AppleArchive, libtidy, libexslt, curl, ICU and libffi public C scopes. Test only memory-local allocation/version/metadata or pure layout operations, no archives/files/transforms/network, credentials, device interactions, or dynamic code invocation. Report failed generation or unsupported declarations explicitly.

## Execution

1. Probe public headers using Natigen 0.1.0 and official cinterop, inspect real symbols and type dependencies.
2. Create separate modules for viable reviewed scopes using the existing catalog and local SDK roots. Reuse existing platform declarations where available.
3. Run real safe representative ARM64 sample and existing regressions. Verify deterministic generation; cached legacy x64 cross-link where supported.
4. Update measured coverage and shortlist, publish private stacked draft. No CI, paid services, public publication or copied SDK material.
