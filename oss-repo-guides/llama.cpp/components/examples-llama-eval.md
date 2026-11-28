# Examples Llama Eval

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

- [ ] [examples/llama-eval/README.md:L1](../../../../OSS/llama.cpp/examples/llama-eval/README.md#L1) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/examples/llama-eval/README.md#L1) — Human-facing entry point describing this subproject, workflow, or supported behavior.
- [ ] [examples/llama-eval/agentic_eval.py:L44](../../../../OSS/llama.cpp/examples/llama-eval/agentic_eval.py#L44) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/examples/llama-eval/agentic_eval.py#L44) — Defines or implements LangSpec at L44, source_files at L58.
- [ ] [examples/llama-eval/eval_sandbox.py:L42](../../../../OSS/llama.cpp/examples/llama-eval/eval_sandbox.py#L42) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/examples/llama-eval/eval_sandbox.py#L42) — Defines or implements ExecResult at L42, summary at L50.
- [ ] [examples/llama-eval/llama-eval.py:L29](../../../../OSS/llama.cpp/examples/llama-eval/llama-eval.py#L29) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/examples/llama-eval/llama-eval.py#L29) — Defines or implements ServerConfig at L29, is_opencode at L35.
- [ ] [examples/llama-eval/llama-server-simulator.py:L21](../../../../OSS/llama.cpp/examples/llama-eval/llama-server-simulator.py#L21) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/examples/llama-eval/llama-server-simulator.py#L21) — Defines or implements dice at L21, _bigrams at L26.
- [ ] [examples/llama-eval/test-simulator.sh:L24](../../../../OSS/llama.cpp/examples/llama-eval/test-simulator.sh#L24) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/examples/llama-eval/test-simulator.sh#L24) — Defines or implements make_request at L24.

## Contribution practice

Before changing this module, read the exact implementation and callers, preserve local conventions, and update the smallest relevant test. For numeric/backend work, state supported types, shapes, layouts, devices, and correctness evidence. For API/protocol changes, trace compatibility through examples, bindings, server/UI clients, and cleanup/error paths.

[Back to the llama.cpp repo map](../README.md)
