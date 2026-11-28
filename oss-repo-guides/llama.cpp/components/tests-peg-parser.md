# Tests Peg Parser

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

- [ ] [tests/peg-parser/simple-tokenize.cpp:L3](../../../../OSS/llama.cpp/tests/peg-parser/simple-tokenize.cpp#L3) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/tests/peg-parser/simple-tokenize.cpp#L3) — Defines or implements simple_tokenize at L3.
- [ ] [tests/peg-parser/simple-tokenize.h:L1](../../../../OSS/llama.cpp/tests/peg-parser/simple-tokenize.h#L1) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/tests/peg-parser/simple-tokenize.h#L1) — Test or fixture material for the neighboring runtime; inspect assertions and expected data to learn its contract.
- [ ] [tests/peg-parser/test-basic.cpp:L4](../../../../OSS/llama.cpp/tests/peg-parser/test-basic.cpp#L4) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/tests/peg-parser/test-basic.cpp#L4) — Defines or implements test_basic at L4, build_peg_parser at L271.
- [ ] [tests/peg-parser/test-gbnf-generation.cpp:L7](../../../../OSS/llama.cpp/tests/peg-parser/test-gbnf-generation.cpp#L7) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/tests/peg-parser/test-gbnf-generation.cpp#L7) — Defines or implements trim_leading_space at L7, assert_gbnf_equal at L12.
- [ ] [tests/peg-parser/test-json-parser.cpp:L3](../../../../OSS/llama.cpp/tests/peg-parser/test-json-parser.cpp#L3) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/tests/peg-parser/test-json-parser.cpp#L3) — Defines or implements test_json_parser at L3.
- [ ] [tests/peg-parser/test-python-dict-parser.cpp:L3](../../../../OSS/llama.cpp/tests/peg-parser/test-python-dict-parser.cpp#L3) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/tests/peg-parser/test-python-dict-parser.cpp#L3) — Defines or implements test_python_dict_parser at L3.
- [ ] [tests/peg-parser/test-unicode.cpp:L10](../../../../OSS/llama.cpp/tests/peg-parser/test-unicode.cpp#L10) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/tests/peg-parser/test-unicode.cpp#L10) — Defines or implements assert_result_equal at L10, hex_dump at L14.
- [ ] [tests/peg-parser/tests.h:L13](../../../../OSS/llama.cpp/tests/peg-parser/tests.h#L13) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/tests/peg-parser/tests.h#L13) — Defines or implements bench_tool_call at L13.

## Contribution practice

Before changing this module, read the exact implementation and callers, preserve local conventions, and update the smallest relevant test. For numeric/backend work, state supported types, shapes, layouts, devices, and correctness evidence. For API/protocol changes, trace compatibility through examples, bindings, server/UI clients, and cleanup/error paths.

[Back to the llama.cpp repo map](../README.md)
