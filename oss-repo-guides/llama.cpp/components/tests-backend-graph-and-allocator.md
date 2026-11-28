# Tests Backend Graph And Allocator

This test module expresses a behavioral or numerical contract for its subsystem. Read fixtures before assertions, then connect each assertion to the production path. Distinguish correctness tests from benchmarks and compatibility fixtures.

**Scope:** 10 tracked paths. **Pinned snapshot:** 786da85942d2.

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

- [ ] [tests/test-alloc.cpp:L16](../../../../OSS/llama.cpp/tests/test-alloc.cpp#L16) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/tests/test-alloc.cpp#L16) — Defines or implements dummy_backend_context at L16, allocated_total at L28.
- [ ] [tests/test-backend-ops.cpp:L51](../../../../OSS/llama.cpp/tests/test-backend-ops.cpp#L51) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/tests/test-backend-ops.cpp#L51) — Defines or implements test_hardware_concurrency at L51, test_parallel_workers at L66.
- [ ] [tests/test-backend-sampler.cpp:L24](../../../../OSS/llama.cpp/tests/test-backend-sampler.cpp#L24) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/tests/test-backend-sampler.cpp#L24) — Defines or implements test_args at L24, test_params at L30.
- [ ] [tests/test-backend-sched.cpp:L29](../../../../OSS/llama.cpp/tests/test-backend-sched.cpp#L29) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/tests/test-backend-sched.cpp#L29) — Defines or implements test_result at L29, GGML_ATTRIBUTE_FORMAT at L43.
- [ ] [tests/test-backend-tensor.cpp:L14](../../../../OSS/llama.cpp/tests/test-backend-tensor.cpp#L14) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/tests/test-backend-tensor.cpp#L14) — Defines or implements align_up at L14, alloc_tensors at L19.
- [ ] [tests/test-batch-alloc.cpp:L19](../../../../OSS/llama.cpp/tests/test-batch-alloc.cpp#L19) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/tests/test-batch-alloc.cpp#L19) — Defines or implements mock_memory at L19, batch_builder at L54.
- [ ] [tests/test-export-graph-ops.cpp:L20](../../../../OSS/llama.cpp/tests/test-export-graph-ops.cpp#L20) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/tests/test-export-graph-ops.cpp#L20) — Defines or implements set_tensor_data at L20, input_tensor at L25.
- [ ] [tests/test-fusion.cpp:L50](../../../../OSS/llama.cpp/tests/test-fusion.cpp#L50) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/tests/test-fusion.cpp#L50) — Defines or implements silent_model_load_progress at L50, gguf_context_ptr at L54.
- [ ] [tests/test-host-buffer-release.cpp:L10](../../../../OSS/llama.cpp/tests/test-host-buffer-release.cpp#L10) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/tests/test-host-buffer-release.cpp#L10) — Defines or implements phys_footprint at L10, test_release at L18.
- [ ] [tests/test-metal-graph-optimize.cpp:L24](../../../../OSS/llama.cpp/tests/test-metal-graph-optimize.cpp#L24) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/tests/test-metal-graph-optimize.cpp#L24) — Defines or implements device_case at L24, device_props at L32.

## Contribution practice

Before changing this module, read the exact implementation and callers, preserve local conventions, and update the smallest relevant test. For numeric/backend work, state supported types, shapes, layouts, devices, and correctness evidence. For API/protocol changes, trace compatibility through examples, bindings, server/UI clients, and cleanup/error paths.

[Back to the llama.cpp repo map](../README.md)
