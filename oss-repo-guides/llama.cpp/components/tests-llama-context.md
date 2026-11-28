# Tests Llama Context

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

- [ ] [tests/llama-context/cases-kv.cpp:L30](../../../../OSS/llama.cpp/tests/llama-context/cases-kv.cpp#L30) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/tests/llama-context/cases-kv.cpp#L30) — Defines or implements case_baseline at L30, case_seq_rm_isolated at L75.
- [ ] [tests/llama-context/cases-rs.cpp:L21](../../../../OSS/llama.cpp/tests/llama-context/cases-rs.cpp#L21) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/tests/llama-context/cases-rs.cpp#L21) — Defines or implements case_multi_seq_split_replay at L21, case_rollback at L191.
- [ ] [tests/llama-context/test-case.cpp:L5](../../../../OSS/llama.cpp/tests/llama-context/test-case.cpp#L5) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/tests/llama-context/test-case.cpp#L5) — Defines or implements test_status_str at L5, test_status_width at L15.
- [ ] [tests/llama-context/test-case.h:L13](../../../../OSS/llama.cpp/tests/llama-context/test-case.h#L13) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/tests/llama-context/test-case.h#L13) — Defines or implements test_status at L13, test_group at L28.
- [ ] [tests/llama-context/test-log.cpp:L19](../../../../OSS/llama.cpp/tests/llama-context/test-log.cpp#L19) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/tests/llama-context/test-log.cpp#L19) — Defines or implements level_char at L19, test_log_level at L31.
- [ ] [tests/llama-context/test-log.h:L1](../../../../OSS/llama.cpp/tests/llama-context/test-log.h#L1) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/tests/llama-context/test-log.h#L1) — Test or fixture material for the neighboring runtime; inspect assertions and expected data to learn its contract.
- [ ] [tests/llama-context/test-runner.cpp:L11](../../../../OSS/llama.cpp/tests/llama-context/test-runner.cpp#L11) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/tests/llama-context/test-runner.cpp#L11) — Defines or implements select_cases at L11, run_cases at L34.
- [ ] [tests/llama-context/test-runner.h:L12](../../../../OSS/llama.cpp/tests/llama-context/test-runner.h#L12) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/tests/llama-context/test-runner.h#L12) — Defines or implements case_run at L12.
- [ ] [tests/llama-context/test-util.cpp:L23](../../../../OSS/llama.cpp/tests/llama-context/test-util.cpp#L23) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/tests/llama-context/test-util.cpp#L23) — Defines or implements logit_diff at L23, compare_logits at L62.
- [ ] [tests/llama-context/test-util.h:L26](../../../../OSS/llama.cpp/tests/llama-context/test-util.h#L26) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/tests/llama-context/test-util.h#L26) — Defines or implements logits_diff at L26, generation_result at L46.

## Contribution practice

Before changing this module, read the exact implementation and callers, preserve local conventions, and update the smallest relevant test. For numeric/backend work, state supported types, shapes, layouts, devices, and correctness evidence. For API/protocol changes, trace compatibility through examples, bindings, server/UI clients, and cleanup/error paths.

[Back to the llama.cpp repo map](../README.md)
