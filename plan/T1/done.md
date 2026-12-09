# T1 result

- Metadata-only inventory: 380 framework rows, 275 candidate frameworks, 6,321 framework header candidates, 1,424 standalone header candidates, 61 standalone module maps. 180 installed arm64 platform libraries. Generated twice byte-for-byte identical; SHA-256 recorded in `inventory/pilot-results.json`.
- Public C pilot: reused platform CoreFoundation/CoreGraphics/CoreServices and generated new LatentSemanticMapping .def/KLIB with Natigen release 0.1.0. Gradle 9.9.3 offline, Kotlin/Native 2.5.0: separate KMP modules compile and link; `:sample:runDebugExecutableMacosArm64` passes, including direct generated API and shared `CFTypeID`.
- Kotlin/Native 2.5.0 target list does not include macos_x64. Separate cached 2.4.21 toolchain generated and linked an x86_64 Mach-O, without asserting native runtime or publishing legacy packages.
- Inventory test covers nested framework discovery, excludes private roots, headers and out-of-scope symlinks, and checks deterministic ordering/relative names/unsupported targets. Natigen `--check` passed locally. No SDK materials or machine-local generated artifacts in Git. No hosted CI or paid service.

Remaining tasks: broader reviewed batches, availability/per-symbol exclusions, Objective-C, C++ adapters, local artifact publishing and licensing. Existing native compiler produced debug-cache path warnings while linking; executable ran successfully. Do not treat this as complete framework support.
