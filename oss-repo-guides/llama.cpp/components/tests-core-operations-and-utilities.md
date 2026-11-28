# Tests Core Operations And Utilities

This test module expresses a behavioral or numerical contract for its subsystem. Read fixtures before assertions, then connect each assertion to the production path. Distinguish correctness tests from benchmarks and compatibility fixtures.

**Scope:** 25 tracked paths. **Pinned snapshot:** 786da85942d2.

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

- [ ] [tests/.gitignore:L1](../../../../OSS/llama.cpp/tests/.gitignore#L1) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/tests/.gitignore#L1) — Test or fixture material for the neighboring runtime; inspect assertions and expected data to learn its contract.
- [ ] [tests/CMakeLists.txt:L1](../../../../OSS/llama.cpp/tests/CMakeLists.txt#L1) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/tests/CMakeLists.txt#L1) — Defines or implements find_package at L1, llama_add_compile_flags at L3.
- [ ] [tests/test-autorelease.cpp:L9](../../../../OSS/llama.cpp/tests/test-autorelease.cpp#L9) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/tests/test-autorelease.cpp#L9) — Defines or implements main at L9.
- [ ] [tests/test-barrier.cpp:L14](../../../../OSS/llama.cpp/tests/test-barrier.cpp#L14) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/tests/test-barrier.cpp#L14) — Defines or implements test_barrier at L14, ggml_init_params at L15.
- [ ] [tests/test-c.c:L3](../../../../OSS/llama.cpp/tests/test-c.c#L3) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/tests/test-c.c#L3) — Defines or implements main at L3.
- [ ] [tests/test-col2im-1d.cpp:L23](../../../../OSS/llama.cpp/tests/test-col2im-1d.cpp#L23) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/tests/test-col2im-1d.cpp#L23) — Defines or implements col2im_case at L23, frand at L51.
- [ ] [tests/test-conv-1d.cpp:L20](../../../../OSS/llama.cpp/tests/test-conv-1d.cpp#L20) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/tests/test-conv-1d.cpp#L20) — Defines or implements conv_1d_case at L20, frand at L43.
- [ ] [tests/test-double-float.cpp:L18](../../../../OSS/llama.cpp/tests/test-double-float.cpp#L18) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/tests/test-double-float.cpp#L18) — Defines or implements round_orig at L18, silu_orig at L21.
- [ ] [tests/test-gbnf-validator.cpp:L11](../../../../OSS/llama.cpp/tests/test-gbnf-validator.cpp#L11) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/tests/test-gbnf-validator.cpp#L11) — Defines or implements llama_grammar_validate at L11, print_error_message at L39.
- [ ] [tests/test-gelu-quick.cpp:L21](../../../../OSS/llama.cpp/tests/test-gelu-quick.cpp#L21) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/tests/test-gelu-quick.cpp#L21) — Defines or implements gelu_quick_ref at L21, frand at L27.
- [ ] [tests/test-log.cpp:L6](../../../../OSS/llama.cpp/tests/test-log.cpp#L6) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/tests/test-log.cpp#L6) — Defines or implements main at L6.
- [ ] [tests/test-lora-conversion-inference.sh:L30](../../../../OSS/llama.cpp/tests/test-lora-conversion-inference.sh#L30) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/tests/test-lora-conversion-inference.sh#L30) — Defines or implements trim_leading_whitespace at L30, extract_starting_substring at L35.
- [ ] [tests/test-opt.cpp:L18](../../../../OSS/llama.cpp/tests/test-opt.cpp#L18) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/tests/test-opt.cpp#L18) — Defines or implements almost_equal at L18, helper_ctx_data at L26.
- [ ] [tests/test-reasoning-budget.cpp:L131](../../../../OSS/llama.cpp/tests/test-reasoning-budget.cpp#L131) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/tests/test-reasoning-budget.cpp#L131) — Defines or implements get_forced_token at L131, test_reasoning_budget_clone_mid_counting at L154.
- [ ] [tests/test-rope.cpp:L51](../../../../OSS/llama.cpp/tests/test-rope.cpp#L51) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/tests/test-rope.cpp#L51) — Defines or implements frand at L51, irand at L55.
- [ ] [tests/test-rpc-multi-server.cpp:L7](../../../../OSS/llama.cpp/tests/test-rpc-multi-server.cpp#L7) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/tests/test-rpc-multi-server.cpp#L7) — Defines or implements main at L7.
- [ ] [tests/test-rpc-multi-server.sh:L12](../../../../OSS/llama.cpp/tests/test-rpc-multi-server.sh#L12) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/tests/test-rpc-multi-server.sh#L12) — Defines or implements cleanup at L12, wait_for_port at L18.
- [ ] [tests/test-rpc-unreachable.cpp:L20](../../../../OSS/llama.cpp/tests/test-rpc-unreachable.cpp#L20) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/tests/test-rpc-unreachable.cpp#L20) — Defines or implements main at L20.
- [ ] [tests/test-rset-release.cpp:L14](../../../../OSS/llama.cpp/tests/test-rset-release.cpp#L14) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/tests/test-rset-release.cpp#L14) — Defines or implements wired_memory at L14, main at L23.
- [ ] [tests/test-server-component.cpp:L27](../../../../OSS/llama.cpp/tests/test-server-component.cpp#L27) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/tests/test-server-component.cpp#L27) — Defines or implements test_server_tokens_basic at L27, test_server_tokens_pos at L56.
- [ ] [tests/test-sleep.cpp:L20](../../../../OSS/llama.cpp/tests/test-sleep.cpp#L20) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/tests/test-sleep.cpp#L20) — Defines or implements test_result at L20, test_sleep at L26.
- [ ] [tests/test-thread-safety.cpp:L16](../../../../OSS/llama.cpp/tests/test-thread-safety.cpp#L16) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/tests/test-thread-safety.cpp#L16) — Defines or implements main at L16.
- [ ] [tests/test-tiled-mulmat.cpp:L18](../../../../OSS/llama.cpp/tests/test-tiled-mulmat.cpp#L18) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/tests/test-tiled-mulmat.cpp#L18) — Defines or implements gen_rand_f32 at L18, compare_f32 at L28.
- [ ] [tests/test_kv_cache_scales.py:L21](../../../../OSS/llama.cpp/tests/test_kv_cache_scales.py#L21) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/tests/test_kv_cache_scales.py#L21) — Defines or implements TestKVCacheScales at L21, test_projection_names at L22.
- [ ] [tests/testing.h:L10](../../../../OSS/llama.cpp/tests/testing.h#L10) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/tests/testing.h#L10) — Defines or implements testing at L10, indent at L32.

## Contribution practice

Before changing this module, read the exact implementation and callers, preserve local conventions, and update the smallest relevant test. For numeric/backend work, state supported types, shapes, layouts, devices, and correctness evidence. For API/protocol changes, trace compatibility through examples, bindings, server/UI clients, and cleanup/error paths.

[Back to the llama.cpp repo map](../README.md)
