# Tests Quantization And Numeric Formats

This test module expresses a behavioral or numerical contract for its subsystem. Read fixtures before assertions, then connect each assertion to the production path. Distinguish correctness tests from benchmarks and compatibility fixtures.

**Scope:** 8 tracked paths. **Pinned snapshot:** 786da85942d2.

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

- [ ] [tests/test-fp8.cpp:L25](../../../../OSS/llama.cpp/tests/test-fp8.cpp#L25) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/tests/test-fp8.cpp#L25) — Defines or implements nmse at L25, get_tokens at L41.
- [ ] [tests/test-quant-type-selection.cpp:L20](../../../../OSS/llama.cpp/tests/test-quant-type-selection.cpp#L20) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/tests/test-quant-type-selection.cpp#L20) — Defines or implements ftype_name_entry at L20, llama_ftype_from_name at L62.
- [ ] [tests/test-quantize-be.sh:L63](../../../../OSS/llama.cpp/tests/test-quantize-be.sh#L63) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/tests/test-quantize-be.sh#L63) — Defines or implements check_sha256 at L63, run_logged at L78.
- [ ] [tests/test-quantize-fns.cpp:L38](../../../../OSS/llama.cpp/tests/test-quantize-fns.cpp#L38) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/tests/test-quantize-fns.cpp#L38) — Defines or implements generate_data at L38, array_rmse at L45.
- [ ] [tests/test-quantize-perf.cpp:L31](../../../../OSS/llama.cpp/tests/test-quantize-perf.cpp#L31) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/tests/test-quantize-perf.cpp#L31) — Defines or implements quantize_perf_params at L31, cpu_cycles at L46.
- [ ] [tests/test-quantize-stats.cpp:L28](../../../../OSS/llama.cpp/tests/test-quantize-stats.cpp#L28) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/tests/test-quantize-stats.cpp#L28) — Defines or implements quantize_stats_params at L28, error_stats at L42.
- [ ] [tests/test-quantize-target.cpp:L35](../../../../OSS/llama.cpp/tests/test-quantize-target.cpp#L35) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/tests/test-quantize-target.cpp#L35) — Defines or implements set_tensor_data at L35, save_model at L44.
- [ ] [tests/test_conversion_fp8.py:L32](../../../../OSS/llama.cpp/tests/test_conversion_fp8.py#L32) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/tests/test_conversion_fp8.py#L32) — Defines or implements ForcedF16Model at L32, tensor_force_quant at L35.

## Contribution practice

Before changing this module, read the exact implementation and callers, preserve local conventions, and update the smallest relevant test. For numeric/backend work, state supported types, shapes, layouts, devices, and correctness evidence. For API/protocol changes, trace compatibility through examples, bindings, server/UI clients, and cleanup/error paths.

[Back to the llama.cpp repo map](../README.md)
