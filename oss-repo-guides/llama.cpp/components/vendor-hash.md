# Vendor Hash

This is a coherent repository/build/support module. Its files are grouped by directory and workflow; read configuration and interfaces first, then implementations, fixtures, and callers.

**Scope:** 13 tracked paths. **Pinned snapshot:** 786da85942d2.

## How the files work together

Treat these files as one module: start at a public declaration, entry point, or build target; follow calls/imports through paired implementations and helpers; use tests, fixtures, or consumers to see the behavior contract. Related routes: [Repository Root And Governance](repository-root-and-governance.md), [Docs Root](docs-root.md).

For C/C++, read declarations beside definitions and trace ownership across create/use/free. For GPU code, follow type/shape dispatch before launch details. For UI, trace an event through state and the service boundary. File notes identify a symbol or likely role; they are navigation aids, not claims of complete line-by-line review.

## Reading path

1. Inspect build/configuration files to learn target membership, feature flags, and platform constraints.
2. Read the interface and entry point, then follow one representative call/data path across paired source files.
3. Read the narrowest test or fixture and map each assertion to the implementation branch it exercises.
4. Read the remaining checklist by dependency order and note path/type/device or lifetime assumptions.

## Tracked file checklist

Every tracked path assigned to this module appears once. Check each file off as you read it.

- [ ] [vendor/hash/CMakeLists.txt:L1](../../../../OSS/llama.cpp/vendor/hash/CMakeLists.txt#L1) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/vendor/hash/CMakeLists.txt#L1) — Defines or implements set at L1, llama_add_compile_flags at L3.
- [ ] [vendor/hash/hash.cpp:L7](../../../../OSS/llama.cpp/vendor/hash/hash.cpp#L7) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/vendor/hash/hash.cpp#L7) — Defines or implements to_hex at L7, hash_sha256 at L19.
- [ ] [vendor/hash/hash.h:L1](../../../../OSS/llama.cpp/vendor/hash/hash.h#L1) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/vendor/hash/hash.h#L1) — Declarations, types, templates, or shared helpers used by the corresponding implementation.
- [ ] [vendor/hash/rotate-bits/LICENSE.md:L1](../../../../OSS/llama.cpp/vendor/hash/rotate-bits/LICENSE.md#L1) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/vendor/hash/rotate-bits/LICENSE.md#L1) — Documentation or explanatory fixture; follow its code links into the implementation.
- [ ] [vendor/hash/rotate-bits/rotate-bits.h:L1](../../../../OSS/llama.cpp/vendor/hash/rotate-bits/rotate-bits.h#L1) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/vendor/hash/rotate-bits/rotate-bits.h#L1) — Declarations, types, templates, or shared helpers used by the corresponding implementation.
- [ ] [vendor/hash/sha1/sha1.c:L6](../../../../OSS/llama.cpp/vendor/hash/sha1/sha1.c#L6) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/vendor/hash/sha1/sha1.c#L6) — Defines or implements Vectors at L6.
- [ ] [vendor/hash/sha1/sha1.h:L1](../../../../OSS/llama.cpp/vendor/hash/sha1/sha1.h#L1) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/vendor/hash/sha1/sha1.h#L1) — Declarations, types, templates, or shared helpers used by the corresponding implementation.
- [ ] [vendor/hash/sha256/LICENSE:L1](../../../../OSS/llama.cpp/vendor/hash/sha256/LICENSE#L1) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/vendor/hash/sha256/LICENSE#L1) — Tracked resource or fixture; use neighboring source/configuration to identify the consumer and intended invariant.
- [ ] [vendor/hash/sha256/sha256.c:L13](../../../../OSS/llama.cpp/vendor/hash/sha256/sha256.c#L13) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/vendor/hash/sha256/sha256.c#L13) — Defines or implements sha256_init at L13, R at L60.
- [ ] [vendor/hash/sha256/sha256.h:L1](../../../../OSS/llama.cpp/vendor/hash/sha256/sha256.h#L1) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/vendor/hash/sha256/sha256.h#L1) — Declarations, types, templates, or shared helpers used by the corresponding implementation.
- [ ] [vendor/hash/xxhash/LICENSE:L1](../../../../OSS/llama.cpp/vendor/hash/xxhash/LICENSE#L1) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/vendor/hash/xxhash/LICENSE#L1) — Tracked resource or fixture; use neighboring source/configuration to identify the consumer and intended invariant.
- [ ] [vendor/hash/xxhash/xxhash.c:L1](../../../../OSS/llama.cpp/vendor/hash/xxhash/xxhash.c#L1) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/vendor/hash/xxhash/xxhash.c#L1) — Implementation translation unit for the subsystem named by its path; trace its callers and tests.
- [ ] [vendor/hash/xxhash/xxhash.h:L1655](../../../../OSS/llama.cpp/vendor/hash/xxhash/xxhash.h#L1655) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/vendor/hash/xxhash/xxhash.h#L1655) — Defines or implements XXH32_state_s at L1655, XXH64_state_s at L1679.

## Contribution practice

Before changing this module, read the exact implementation and callers, preserve local conventions, and update the smallest relevant test. For numeric/backend work, state supported types, shapes, layouts, devices, and correctness evidence. For API/protocol changes, trace compatibility through examples, bindings, server/UI clients, and cleanup/error paths.

[Back to the llama.cpp repo map](../README.md)
