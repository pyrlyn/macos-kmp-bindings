# Contributor instructions

- Reproduce the inventory and generation from a locally licensed Xcode SDK. Never commit SDK headers, binaries, raw implementation, generated .def files with machine-specific paths, or unsigned/published artifacts.
- Treat inventory candidates and installed platform modules as discovery evidence, not comprehensive API support. Record exact architecture, SDK and toolchain versions, compile/link/runtime distinctions and exclusions.
- Use Kotlin/Native platform libraries when available; generate C interop only for uncovered APIs. Do not duplicate Foundation/CoreFoundation types or invent direct C++ ABI support.
- Every change uses a separate pull request. Do not activate CI, paid services, publication, or modify Natigen without explicit authorization. Use at most two local build workers.
- If an AGENTS.md or CLAUDE.md exists higher in the tree, follow it too; on conflict, ask the creator.
