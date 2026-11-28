# Examples Lookup

This example is a small executable lesson. Read build files, entry point, inputs, model/context creation, operation, output ownership, and cleanup as a unit. Compare API usage with library declarations and implementation.

**Scope:** 6 tracked paths. **Pinned snapshot:** 786da85942d2.

## How the files work together

Treat these files as one module: start at a public declaration, entry point, or build target; follow calls/imports through paired implementations and helpers; use tests, fixtures, or consumers to see the behavior contract. Related routes: [GGML Public Headers](ggml-public-headers.md), [Common Core Arguments Chat And Io](common-core-arguments-chat-and-io.md), [Src Core API And Runtime Support](src-core-api-and-runtime-support.md).

For C/C++, read declarations beside definitions and trace ownership across create/use/free. For GPU code, follow type/shape dispatch before launch details. For UI, trace an event through state and the service boundary. File notes identify a symbol or likely role; they are navigation aids, not claims of complete line-by-line review.

## Reading path

1. Inspect build/configuration files to learn target membership, feature flags, and platform constraints.
2. Read the interface and entry point, then follow one representative call/data path across paired source files.
3. Read the narrowest test or fixture and map each assertion to the implementation branch it exercises.
4. Read the remaining checklist by dependency order and note path/type/device or lifetime assumptions.

## Tracked file checklist

Every tracked path assigned to this module appears once. Check each file off as you read it.

- [ ] [examples/lookup/CMakeLists.txt:L1](../../../../OSS/llama.cpp/examples/lookup/CMakeLists.txt#L1) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/examples/lookup/CMakeLists.txt#L1) — Defines or implements set at L1, add_executable at L2.
- [ ] [examples/lookup/README.md:L1](../../../../OSS/llama.cpp/examples/lookup/README.md#L1) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/examples/lookup/README.md#L1) — Human-facing entry point describing this subproject, workflow, or supported behavior.
- [ ] [examples/lookup/lookup-create.cpp:L10](../../../../OSS/llama.cpp/examples/lookup/lookup-create.cpp#L10) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/examples/lookup/lookup-create.cpp#L10) — Defines or implements main at L10.
- [ ] [examples/lookup/lookup-merge.cpp:L15](../../../../OSS/llama.cpp/examples/lookup/lookup-merge.cpp#L15) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/examples/lookup/lookup-merge.cpp#L15) — Defines or implements print_usage at L15, main at L20.
- [ ] [examples/lookup/lookup-stats.cpp:L16](../../../../OSS/llama.cpp/examples/lookup/lookup-stats.cpp#L16) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/examples/lookup/lookup-stats.cpp#L16) — Defines or implements main at L16.
- [ ] [examples/lookup/lookup.cpp:L18](../../../../OSS/llama.cpp/examples/lookup/lookup.cpp#L18) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/examples/lookup/lookup.cpp#L18) — Defines or implements main at L18, common_sampler at L119.

## Contribution practice

Before changing this module, read the exact implementation and callers, preserve local conventions, and update the smallest relevant test. For numeric/backend work, state supported types, shapes, layouts, devices, and correctness evidence. For API/protocol changes, trace compatibility through examples, bindings, server/UI clients, and cleanup/error paths.

[Back to the llama.cpp repo map](../README.md)
