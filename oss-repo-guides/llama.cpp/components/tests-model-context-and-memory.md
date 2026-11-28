# Tests Model Context And Memory

This test module expresses a behavioral or numerical contract for its subsystem. Read fixtures before assertions, then connect each assertion to the production path. Distinguish correctness tests from benchmarks and compatibility fixtures.

**Scope:** 6 tracked paths. **Pinned snapshot:** 786da85942d2.

## How the files work together

Treat these files as one module: start at a public declaration, entry point, or build target; follow calls/imports through paired implementations and helpers; use tests, fixtures, or consumers to see the behavior contract. Related routes: [GGML Core Graph And Tensor](ggml-core-graph-and-tensor.md), [Src Context Decode And Memory](src-context-decode-and-memory.md), [Tools Server Task And Slot Runtime](tools-server-task-and-slot-runtime.md).

For C/C++, read declarations beside definitions and trace ownership across create/use/free. For GPU code, follow type/shape dispatch before launch details. For UI, trace an event through state and the service boundary. File notes identify a symbol or likely role; they are navigation aids, not claims of complete line-by-line review.

## Reading path

1. Inspect build/configuration files to learn target membership, feature flags, and platform constraints.
2. Read the interface and entry point, then follow one representative call/data path across paired source files.
3. Read the narrowest test or fixture and map each assertion to the implementation branch it exercises.
4. Read the remaining checklist by dependency order and note path/type/device or lifetime assumptions.

## Tracked file checklist

Every tracked path assigned to this module appears once. Check each file off as you read it.

- [ ] [tests/test-kv-cache.cpp:L8](../../../../OSS/llama.cpp/tests/test-kv-cache.cpp#L8) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/tests/test-kv-cache.cpp#L8) — Defines or implements init_model at L8, main at L19.
- [ ] [tests/test-llama-archs.cpp:L28](../../../../OSS/llama.cpp/tests/test-llama-archs.cpp#L28) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/tests/test-llama-archs.cpp#L28) — Defines or implements arch_matches at L28, nmse at L36.
- [ ] [tests/test-llama-context.cpp:L29](../../../../OSS/llama.cpp/tests/test-llama-context.cpp#L29) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/tests/test-llama-context.cpp#L29) — Defines or implements test_state_path at L29, test_opt at L35.
- [ ] [tests/test-llama-mmap.cpp:L25](../../../../OSS/llama.cpp/tests/test-llama-mmap.cpp#L25) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/tests/test-llama-mmap.cpp#L25) — Defines or implements test_byte at L25, matches at L33.
- [ ] [tests/test-model-load-cancel.cpp:L6](../../../../OSS/llama.cpp/tests/test-model-load-cancel.cpp#L6) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/tests/test-model-load-cancel.cpp#L6) — Defines or implements main at L6.
- [ ] [tests/test-model-resolution.cpp:L56](../../../../OSS/llama.cpp/tests/test-model-resolution.cpp#L56) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/tests/test-model-resolution.cpp#L56) — Defines or implements serve_repos at L56, model_ref at L81.

## Contribution practice

Before changing this module, read the exact implementation and callers, preserve local conventions, and update the smallest relevant test. For numeric/backend work, state supported types, shapes, layouts, devices, and correctness evidence. For API/protocol changes, trace compatibility through examples, bindings, server/UI clients, and cleanup/error paths.

[Back to the llama.cpp repo map](../README.md)
