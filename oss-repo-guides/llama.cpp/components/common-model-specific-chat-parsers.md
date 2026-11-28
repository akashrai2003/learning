# Common Model Specific Chat Parsers

The common module is the boundary between user-facing arguments/prompts and inference. Argument defaults, chat/template parsing, token helpers, IO, and parsers feed tools and examples; trace a setting or message from parse through prompt construction to the runtime API.

**Scope:** 24 tracked paths. **Pinned snapshot:** 786da85942d2.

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

- [ ] [common/parsers/cohere2moe.cpp:L1](../../../../OSS/llama.cpp/common/parsers/cohere2moe.cpp#L1) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/common/parsers/cohere2moe.cpp#L1) — Implementation translation unit for the subsystem named by its path; trace its callers and tests.
- [ ] [common/parsers/deepseek.cpp:L7](../../../../OSS/llama.cpp/common/parsers/deepseek.cpp#L7) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/common/parsers/deepseek.cpp#L7) — Defines or implements deepseek_v4_sort_tool_results at L7, foreach_function at L195.
- [ ] [common/parsers/functionary-v3-2.cpp:L45](../../../../OSS/llama.cpp/common/parsers/functionary-v3-2.cpp#L45) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/common/parsers/functionary-v3-2.cpp#L45) — Defines or implements foreach_function at L45.
- [ ] [common/parsers/gemma4.cpp:L14](../../../../OSS/llama.cpp/common/parsers/gemma4.cpp#L14) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/common/parsers/gemma4.cpp#L14) — Defines or implements depth_guard at L14, gemma4_value_rules at L25.
- [ ] [common/parsers/gigachat-v3.cpp:L1](../../../../OSS/llama.cpp/common/parsers/gigachat-v3.cpp#L1) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/common/parsers/gigachat-v3.cpp#L1) — Implementation translation unit for the subsystem named by its path; trace its callers and tests.
- [ ] [common/parsers/gpt-oss.cpp:L108](../../../../OSS/llama.cpp/common/parsers/gpt-oss.cpp#L108) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/common/parsers/gpt-oss.cpp#L108) — Defines or implements foreach_function at L108.
- [ ] [common/parsers/harmony-xml.cpp:L117](../../../../OSS/llama.cpp/common/parsers/harmony-xml.cpp#L117) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/common/parsers/harmony-xml.cpp#L117) — Defines or implements foreach_function at L117, foreach_parameter at L122.
- [ ] [common/parsers/inkling.cpp:L3](../../../../OSS/llama.cpp/common/parsers/inkling.cpp#L3) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/common/parsers/inkling.cpp#L3) — Defines or implements is_inkling_template at L3, inkling_split_media at L10.
- [ ] [common/parsers/k2-horizon.cpp:L118](../../../../OSS/llama.cpp/common/parsers/k2-horizon.cpp#L118) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/common/parsers/k2-horizon.cpp#L118) — Defines or implements foreach_function at L118, foreach_parameter at L124.
- [ ] [common/parsers/kimi-k2.cpp:L82](../../../../OSS/llama.cpp/common/parsers/kimi-k2.cpp#L82) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/common/parsers/kimi-k2.cpp#L82) — Defines or implements foreach_function at L82.
- [ ] [common/parsers/kimi-k3.cpp:L98](../../../../OSS/llama.cpp/common/parsers/kimi-k3.cpp#L98) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/common/parsers/kimi-k3.cpp#L98) — Defines or implements foreach_function at L98.
- [ ] [common/parsers/lfm2.cpp:L5](../../../../OSS/llama.cpp/common/parsers/lfm2.cpp#L5) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/common/parsers/lfm2.cpp#L5) — Defines or implements is_lfm2_template at L5.
- [ ] [common/parsers/ling3.cpp:L121](../../../../OSS/llama.cpp/common/parsers/ling3.cpp#L121) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/common/parsers/ling3.cpp#L121) — Defines or implements foreach_function at L121, foreach_parameter at L130.
- [ ] [common/parsers/llm-jp-harmony.cpp:L109](../../../../OSS/llama.cpp/common/parsers/llm-jp-harmony.cpp#L109) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/common/parsers/llm-jp-harmony.cpp#L109) — Defines or implements foreach_function at L109.
- [ ] [common/parsers/minicpm5.cpp:L71](../../../../OSS/llama.cpp/common/parsers/minicpm5.cpp#L71) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/common/parsers/minicpm5.cpp#L71) — Defines or implements foreach_function at L71, foreach_parameter at L76.
- [ ] [common/parsers/minimax-m3.cpp:L88](../../../../OSS/llama.cpp/common/parsers/minimax-m3.cpp#L88) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/common/parsers/minimax-m3.cpp#L88) — Defines or implements foreach_function at L88.
- [ ] [common/parsers/ministral3.cpp:L89](../../../../OSS/llama.cpp/common/parsers/ministral3.cpp#L89) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/common/parsers/ministral3.cpp#L89) — Defines or implements foreach_function at L89.
- [ ] [common/parsers/muse-glimmer.cpp:L85](../../../../OSS/llama.cpp/common/parsers/muse-glimmer.cpp#L85) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/common/parsers/muse-glimmer.cpp#L85) — Defines or implements foreach_function at L85, foreach_parameter at L90.
- [ ] [common/parsers/muse-spark.cpp:L93](../../../../OSS/llama.cpp/common/parsers/muse-spark.cpp#L93) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/common/parsers/muse-spark.cpp#L93) — Defines or implements foreach_function at L93, foreach_parameter at L98.
- [ ] [common/parsers/parsers.cpp:L5](../../../../OSS/llama.cpp/common/parsers/parsers.cpp#L5) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/common/parsers/parsers.cpp#L5) — Defines or implements foreach_function at L5, foreach_parameter at L16.
- [ ] [common/parsers/parsers.h:L1](../../../../OSS/llama.cpp/common/parsers/parsers.h#L1) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/common/parsers/parsers.h#L1) — Declarations, types, templates, or shared helpers used by the corresponding implementation.
- [ ] [common/parsers/qwen3-coder.cpp:L100](../../../../OSS/llama.cpp/common/parsers/qwen3-coder.cpp#L100) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/common/parsers/qwen3-coder.cpp#L100) — Defines or implements foreach_function at L100, foreach_parameter at L107.
- [ ] [common/parsers/sources.cmake:L1](../../../../OSS/llama.cpp/common/parsers/sources.cmake#L1) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/common/parsers/sources.cmake#L1) — Build rules for this directory: target membership, options, dependencies, or platform wiring.
- [ ] [common/parsers/translate-gemma.cpp:L1](../../../../OSS/llama.cpp/common/parsers/translate-gemma.cpp#L1) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/common/parsers/translate-gemma.cpp#L1) — Implementation translation unit for the subsystem named by its path; trace its callers and tests.

## Contribution practice

Before changing this module, read the exact implementation and callers, preserve local conventions, and update the smallest relevant test. For numeric/backend work, state supported types, shapes, layouts, devices, and correctness evidence. For API/protocol changes, trace compatibility through examples, bindings, server/UI clients, and cleanup/error paths.

[Back to the llama.cpp repo map](../README.md)
