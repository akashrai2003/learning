# Tools Cli

This executable/tool module is a focused client of llama.cpp or GGML. Read entry point, argument handling, core algorithm, API calls, tests, and build rules as one unit, then follow API calls into model/context ownership or backend computation.

**Scope:** 10 tracked paths. **Pinned snapshot:** 786da85942d2.

## How the files work together

Treat these files as one module: start at a public declaration, entry point, or build target; follow calls/imports through paired implementations and helpers; use tests, fixtures, or consumers to see the behavior contract. Related routes: [Common Core Arguments Chat And Io](common-core-arguments-chat-and-io.md), [Src Core API And Runtime Support](src-core-api-and-runtime-support.md).

For C/C++, read declarations beside definitions and trace ownership across create/use/free. For GPU code, follow type/shape dispatch before launch details. For UI, trace an event through state and the service boundary. File notes identify a symbol or likely role; they are navigation aids, not claims of complete line-by-line review.

## Reading path

1. Inspect build/configuration files to learn target membership, feature flags, and platform constraints.
2. Read the interface and entry point, then follow one representative call/data path across paired source files.
3. Read the narrowest test or fixture and map each assertion to the implementation branch it exercises.
4. Read the remaining checklist by dependency order and note path/type/device or lifetime assumptions.

## Tracked file checklist

Every tracked path assigned to this module appears once. Check each file off as you read it.

- [ ] [tools/cli/CMakeLists.txt:L3](../../../../OSS/llama.cpp/tools/cli/CMakeLists.txt#L3) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/tools/cli/CMakeLists.txt#L3) — Defines or implements set at L3, set_target_properties at L8.
- [ ] [tools/cli/README.md:L1](../../../../OSS/llama.cpp/tools/cli/README.md#L1) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/tools/cli/README.md#L1) — Human-facing entry point describing this subproject, workflow, or supported behavior.
- [ ] [tools/cli/cli-client.cpp:L17](../../../../OSS/llama.cpp/tools/cli/cli-client.cpp#L17) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/tools/cli/cli-client.cpp#L17) — Defines or implements join_path at L17.
- [ ] [tools/cli/cli-client.h:L7](../../../../OSS/llama.cpp/tools/cli/cli-client.h#L7) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/tools/cli/cli-client.h#L7) — Defines or implements cli_client at L7.
- [ ] [tools/cli/cli-context.cpp:L20](../../../../OSS/llama.cpp/tools/cli/cli-context.cpp#L20) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/tools/cli/cli-context.cpp#L20) — Defines or implements cli_context_impl at L20, should_stop at L36.
- [ ] [tools/cli/cli-context.h:L14](../../../../OSS/llama.cpp/tools/cli/cli-context.h#L14) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/tools/cli/cli-context.h#L14) — Defines or implements cli_timings at L14, cli_context_impl at L19.
- [ ] [tools/cli/cli-server.h:L11](../../../../OSS/llama.cpp/tools/cli/cli-server.h#L11) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/tools/cli/cli-server.h#L11) — Defines or implements cli_server at L11, stop at L21.
- [ ] [tools/cli/cli-ui.h:L24](../../../../OSS/llama.cpp/tools/cli/cli-ui.h#L24) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/tools/cli/cli-ui.h#L24) — Defines or implements auto_completion_callback at L24, init at L132.
- [ ] [tools/cli/cli.cpp:L18](../../../../OSS/llama.cpp/tools/cli/cli.cpp#L18) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/tools/cli/cli.cpp#L18) — Defines or implements signal_handler at L18, llama_cli at L33.
- [ ] [tools/cli/main.cpp:L3](../../../../OSS/llama.cpp/tools/cli/main.cpp#L3) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/tools/cli/main.cpp#L3) — Defines or implements main at L3.

## Contribution practice

Before changing this module, read the exact implementation and callers, preserve local conventions, and update the smallest relevant test. For numeric/backend work, state supported types, shapes, layouts, devices, and correctness evidence. For API/protocol changes, trace compatibility through examples, bindings, server/UI clients, and cleanup/error paths.

[Back to the llama.cpp repo map](../README.md)
