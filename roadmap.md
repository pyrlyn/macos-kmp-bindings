# Approved work remaining

- Expand reviewed public C framework batches, availability constraints and per-symbol exclusions.
- Objective-C pilot: Foundation/AppKit reuse, then additional public module maps, ownership/nullability, blocks and protocol tests.
- C++: review only supported public C interfaces and explicit C ABI wrappers; do not promise unsupported direct C++ ABI.
- Reproducible per-module KLIB packaging, local Maven resolution, checksums and portable metadata. Verify licensing before any distribution.
- Separate legacy x64 packaging decision; Kotlin/Native 2.5.0 removed this target. Legacy 2.4.21 cross-link evidence is not current default support or a runtime guarantee.
