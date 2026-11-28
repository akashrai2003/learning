# Common Jinja Template Engine

The common module is the boundary between user-facing arguments/prompts and inference. Argument defaults, chat/template parsing, token helpers, IO, and parsers feed tools and examples; trace a setting or message from parse through prompt construction to the runtime API.

**Scope:** 14 tracked paths. **Pinned snapshot:** 786da85942d2.

## How the files work together

Treat these files as one module: start at a public declaration, entry point, or build target; follow calls/imports through paired implementations and helpers; use tests, fixtures, or consumers to see the behavior contract. Related routes: [Src Core API And Runtime Support](src-core-api-and-runtime-support.md), [Tools Server Entry And Model Lifecycle](tools-server-entry-and-model-lifecycle.md).

For C/C++, read declarations beside definitions and trace ownership across create/use/free. For GPU code, follow type/shape dispatch before launch details. For UI, trace an event through state and the service boundary. File notes identify a symbol or likely role; they are navigation aids, not claims of complete line-by-line review.

## Reading path

1. Inspect build/configuration files to learn target membership, feature flags, and platform constraints.
2. Read the interface and entry point, then follow one representative call/data path across paired source files.
3. Read the narrowest test or fixture and map each assertion to the implementation branch it exercises.
4. Read the remaining checklist by dependency order and note path/type/device or lifetime assumptions.

## Tracked file checklist

Every tracked path assigned to this module appears once. Check each file off as you read it.

- [ ] [common/jinja/README.md:L1](../../../../OSS/llama.cpp/common/jinja/README.md#L1) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/common/jinja/README.md#L1) — Human-facing entry point describing this subproject, workflow, or supported behavior.
- [ ] [common/jinja/caps.cpp:L24](../../../../OSS/llama.cpp/common/jinja/caps.cpp#L24) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/common/jinja/caps.cpp#L24) — Defines or implements caps_apply_preserve_reasoning at L24, caps_apply_reasoning_effort at L31.
- [ ] [common/jinja/caps.h:L11](../../../../OSS/llama.cpp/common/jinja/caps.h#L11) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/common/jinja/caps.h#L11) — Defines or implements caps at L11.
- [ ] [common/jinja/lexer.cpp:L16](../../../../OSS/llama.cpp/common/jinja/lexer.cpp#L16) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/common/jinja/lexer.cpp#L16) — Defines or implements string_lstrip at L16, string_rstrip at L25.
- [ ] [common/jinja/lexer.h:L13](../../../../OSS/llama.cpp/common/jinja/lexer.h#L13) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/common/jinja/lexer.h#L13) — Defines or implements token at L13, type at L14.
- [ ] [common/jinja/parser.cpp:L17](../../../../OSS/llama.cpp/common/jinja/parser.cpp#L17) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/common/jinja/parser.cpp#L17) — Defines or implements is_type at L17, parser at L21.
- [ ] [common/jinja/parser.h:L16](../../../../OSS/llama.cpp/common/jinja/parser.h#L16) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/common/jinja/parser.h#L16) — Defines or implements parser_exception at L16.
- [ ] [common/jinja/runtime.cpp:L18](../../../../OSS/llama.cpp/common/jinja/runtime.cpp#L18) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/common/jinja/runtime.cpp#L18) — Defines or implements enable_debug at L18, exec_statements at L22.
- [ ] [common/jinja/runtime.h:L19](../../../../OSS/llama.cpp/common/jinja/runtime.h#L19) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/common/jinja/runtime.h#L19) — Defines or implements statement at L19, extract_pointee_unique at L25.
- [ ] [common/jinja/string.cpp:L161](../../../../OSS/llama.cpp/common/jinja/string.cpp#L161) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/common/jinja/string.cpp#L161) — Defines or implements apply_transform at L161.
- [ ] [common/jinja/string.h:L16](../../../../OSS/llama.cpp/common/jinja/string.h#L16) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/common/jinja/string.h#L16) — Defines or implements string_part at L16, string at L24.
- [ ] [common/jinja/utils.h:L13](../../../../OSS/llama.cpp/common/jinja/utils.h#L13) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/common/jinja/utils.h#L13) — Defines or implements string_replace_all at L13, peak_source at L31.
- [ ] [common/jinja/value.cpp:L90](../../../../OSS/llama.cpp/common/jinja/value.cpp#L90) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/common/jinja/value.cpp#L90) — Defines or implements slice at L90, empty_value_fn at L137.
- [ ] [common/jinja/value.h:L21](../../../../OSS/llama.cpp/common/jinja/value.h#L21) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/common/jinja/value.h#L21) — Defines or implements value_t at L21, value_kind at L24.

## Contribution practice

Before changing this module, read the exact implementation and callers, preserve local conventions, and update the smallest relevant test. For numeric/backend work, state supported types, shapes, layouts, devices, and correctness evidence. For API/protocol changes, trace compatibility through examples, bindings, server/UI clients, and cleanup/error paths.

[Back to the llama.cpp repo map](../README.md)
