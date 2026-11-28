# Tests Chat Templates And Grammar

This test module expresses a behavioral or numerical contract for its subsystem. Read fixtures before assertions, then connect each assertion to the production path. Distinguish correctness tests from benchmarks and compatibility fixtures.

**Scope:** 14 tracked paths. **Pinned snapshot:** 786da85942d2.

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

- [ ] [tests/test-arg-parser.cpp:L17](../../../../OSS/llama.cpp/tests/test-arg-parser.cpp#L17) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/tests/test-arg-parser.cpp#L17) — Defines or implements test at L17, main at L468.
- [ ] [tests/test-chat-analysis.cpp:L71](../../../../OSS/llama.cpp/tests/test-chat-analysis.cpp#L71) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/tests/test-chat-analysis.cpp#L71) — Defines or implements analysis_options at L71, read_file at L76.
- [ ] [tests/test-chat-auto-parser.cpp:L110](../../../../OSS/llama.cpp/tests/test-chat-auto-parser.cpp#L110) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/tests/test-chat-auto-parser.cpp#L110) — Defines or implements output_mode at L110, input_message_type at L116.
- [ ] [tests/test-chat-peg-parser.cpp:L28](../../../../OSS/llama.cpp/tests/test-chat-peg-parser.cpp#L28) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/tests/test-chat-peg-parser.cpp#L28) — Defines or implements main at L28, create_tools at L51.
- [ ] [tests/test-chat-template.cpp:L115](../../../../OSS/llama.cpp/tests/test-chat-template.cpp#L115) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/tests/test-chat-template.cpp#L115) — Defines or implements main at L115, run_multiple at L190.
- [ ] [tests/test-chat.cpp:L73](../../../../OSS/llama.cpp/tests/test-chat.cpp#L73) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/tests/test-chat.cpp#L73) — Defines or implements equals at L73, normalize at L77.
- [ ] [tests/test-grammar-integration.cpp:L18](../../../../OSS/llama.cpp/tests/test-grammar-integration.cpp#L18) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/tests/test-grammar-integration.cpp#L18) — Defines or implements build_grammar_with_root at L18, build_grammar at L22.
- [ ] [tests/test-grammar-llguidance.cpp:L13](../../../../OSS/llama.cpp/tests/test-grammar-llguidance.cpp#L13) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/tests/test-grammar-llguidance.cpp#L13) — Defines or implements match_string at L13, test_simple_grammar at L128.
- [ ] [tests/test-grammar-parser.cpp:L12](../../../../OSS/llama.cpp/tests/test-grammar-parser.cpp#L12) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/tests/test-grammar-parser.cpp#L12) — Defines or implements type_str at L12, verify_parsing at L25.
- [ ] [tests/test-jinja.cpp:L57](../../../../OSS/llama.cpp/tests/test-jinja.cpp#L57) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/tests/test-jinja.cpp#L57) — Defines or implements test_tts_dicts at L57, main at L72.
- [ ] [tests/test-json-schema-to-grammar.cpp:L14](../../../../OSS/llama.cpp/tests/test-json-schema-to-grammar.cpp#L14) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/tests/test-json-schema-to-grammar.cpp#L14) — Defines or implements trim at L14, TestCaseStatus at L21.
- [ ] [tests/test-json-schema.cpp:L11](../../../../OSS/llama.cpp/tests/test-json-schema.cpp#L11) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/tests/test-json-schema.cpp#L11) — Defines or implements parse at L11, as at L17.
- [ ] [tests/test-llama-grammar.cpp:L12](../../../../OSS/llama.cpp/tests/test-llama-grammar.cpp#L12) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/tests/test-llama-grammar.cpp#L12) — Defines or implements main at L12.
- [ ] [tests/test-peg-parser.cpp:L7](../../../../OSS/llama.cpp/tests/test-peg-parser.cpp#L7) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/tests/test-peg-parser.cpp#L7) — Defines or implements main at L7.

## Contribution practice

Before changing this module, read the exact implementation and callers, preserve local conventions, and update the smallest relevant test. For numeric/backend work, state supported types, shapes, layouts, devices, and correctness evidence. For API/protocol changes, trace compatibility through examples, bindings, server/UI clients, and cleanup/error paths.

[Back to the llama.cpp repo map](../README.md)
