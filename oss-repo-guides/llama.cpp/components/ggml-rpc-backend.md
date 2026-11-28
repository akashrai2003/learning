# GGML RPC Backend

This guide covers one coherent GGML tensor/runtime/backend module. Public declarations, operation construction, buffer planning, backend dispatch, kernels, and tests describe one contract: which graph nodes can run for which tensor types, shapes, and devices. Read paired headers and implementations together, then follow one operation to its numerical test.

**Scope:** 8 tracked paths. **Pinned snapshot:** 786da85942d2.

## How the files work together

Treat these files as one module: start at a public declaration, entry point, or build target; follow calls/imports through paired implementations and helpers; use tests, fixtures, or consumers to see the behavior contract. Related routes: [Src Model Graph Construction](src-model-graph-construction.md), [Src Model Loading GGUF And Vocabulary](src-model-loading-gguf-and-vocabulary.md), [GGML Quantization Reference And Types](ggml-quantization-reference-and-types.md).

For C/C++, read declarations beside definitions and trace ownership across create/use/free. For GPU code, follow type/shape dispatch before launch details. For UI, trace an event through state and the service boundary. File notes identify a symbol or likely role; they are navigation aids, not claims of complete line-by-line review.

## Reading path

1. Inspect build/configuration files to learn target membership, feature flags, and platform constraints.
2. Read the interface and entry point, then follow one representative call/data path across paired source files.
3. Read the narrowest test or fixture and map each assertion to the implementation branch it exercises.
4. Read the remaining checklist by dependency order and note path/type/device or lifetime assumptions.

## Tracked file checklist

Every tracked path assigned to this module appears once. Check each file off as you read it.

- [ ] [ggml/src/ggml-rpc/CMakeLists.txt:L1](../../../../OSS/llama.cpp/ggml/src/ggml-rpc/CMakeLists.txt#L1) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/ggml/src/ggml-rpc/CMakeLists.txt#L1) — Defines or implements message at L1, target_link_libraries at L10.
- [ ] [ggml/src/ggml-rpc/ggml-rpc.cpp:L37](../../../../OSS/llama.cpp/ggml/src/ggml-rpc/ggml-rpc.cpp#L37) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/ggml/src/ggml-rpc/ggml-rpc.cpp#L37) — Defines or implements rpc_tensor at L37, rpc_cmd at L58.
- [ ] [ggml/src/ggml-rpc/log.cpp:L6](../../../../OSS/llama.cpp/ggml/src/ggml-rpc/log.cpp#L6) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/ggml/src/ggml-rpc/log.cpp#L6) — Defines or implements rpc_log_format_size at L6, rpc_log_format_tensor at L25.
- [ ] [ggml/src/ggml-rpc/log.h:L13](../../../../OSS/llama.cpp/ggml/src/ggml-rpc/log.h#L13) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/ggml/src/ggml-rpc/log.h#L13) — Defines or implements rpc_log_debug_level at L13.
- [ ] [ggml/src/ggml-rpc/transport-apple.cpp:L44](../../../../OSS/llama.cpp/ggml/src/ggml-rpc/transport-apple.cpp#L44) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/ggml/src/ggml-rpc/transport-apple.cpp#L44) — Defines or implements rdma_seg_hdr at L44, apple_rdma_caps at L50.
- [ ] [ggml/src/ggml-rpc/transport-apple.h:L7](../../../../OSS/llama.cpp/ggml/src/ggml-rpc/transport-apple.h#L7) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/ggml/src/ggml-rpc/transport-apple.h#L7) — Defines or implements apple_rdma at L7, impl at L24.
- [ ] [ggml/src/ggml-rpc/transport.cpp:L57](../../../../OSS/llama.cpp/ggml/src/ggml-rpc/transport.cpp#L57) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/ggml/src/ggml-rpc/transport.cpp#L57) — Defines or implements rdma_conn at L57, ibv_context at L58.
- [ ] [ggml/src/ggml-rpc/transport.h:L7](../../../../OSS/llama.cpp/ggml/src/ggml-rpc/transport.h#L7) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/ggml/src/ggml-rpc/transport.h#L7) — Defines or implements socket_t at L7, impl at L33.

## Contribution practice

Before changing this module, read the exact implementation and callers, preserve local conventions, and update the smallest relevant test. For numeric/backend work, state supported types, shapes, layouts, devices, and correctness evidence. For API/protocol changes, trace compatibility through examples, bindings, server/UI clients, and cleanup/error paths.

[Back to the llama.cpp repo map](../README.md)
