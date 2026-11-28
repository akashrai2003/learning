# Models Chat Templates A F

This model-template/metadata module connects tokenizer special tokens and conversation conventions to common template rendering and server requests. Compare templates, token metadata, parser support, and rendering tests.

**Scope:** 14 tracked paths. **Pinned snapshot:** 786da85942d2.

## How the files work together

Treat these files as one module: start at a public declaration, entry point, or build target; follow calls/imports through paired implementations and helpers; use tests, fixtures, or consumers to see the behavior contract. Related routes: [Common Jinja Template Engine](common-jinja-template-engine.md), [Src Tokenizer Sampler And Grammar](src-tokenizer-sampler-and-grammar.md).

For C/C++, read declarations beside definitions and trace ownership across create/use/free. For GPU code, follow type/shape dispatch before launch details. For UI, trace an event through state and the service boundary. File notes identify a symbol or likely role; they are navigation aids, not claims of complete line-by-line review.

## Reading path

1. Inspect build/configuration files to learn target membership, feature flags, and platform constraints.
2. Read the interface and entry point, then follow one representative call/data path across paired source files.
3. Read the narrowest test or fixture and map each assertion to the implementation branch it exercises.
4. Read the remaining checklist by dependency order and note path/type/device or lifetime assumptions.

## Tracked file checklist

Every tracked path assigned to this module appears once. Check each file off as you read it.

- [ ] [models/templates/Apertus-8B-Instruct.jinja:L1](../../../../OSS/llama.cpp/models/templates/Apertus-8B-Instruct.jinja#L1) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/models/templates/Apertus-8B-Instruct.jinja#L1) — Tracked resource or fixture; use neighboring source/configuration to identify the consumer and intended invariant.
- [ ] [models/templates/Apriel-1.6-15b-Thinker-fixed.jinja:L1](../../../../OSS/llama.cpp/models/templates/Apriel-1.6-15b-Thinker-fixed.jinja#L1) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/models/templates/Apriel-1.6-15b-Thinker-fixed.jinja#L1) — Tracked resource or fixture; use neighboring source/configuration to identify the consumer and intended invariant.
- [ ] [models/templates/Bielik-11B-v3.0-Instruct.jinja:L1](../../../../OSS/llama.cpp/models/templates/Bielik-11B-v3.0-Instruct.jinja#L1) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/models/templates/Bielik-11B-v3.0-Instruct.jinja#L1) — Tracked resource or fixture; use neighboring source/configuration to identify the consumer and intended invariant.
- [ ] [models/templates/ByteDance-Seed-OSS.jinja:L1](../../../../OSS/llama.cpp/models/templates/ByteDance-Seed-OSS.jinja#L1) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/models/templates/ByteDance-Seed-OSS.jinja#L1) — Tracked resource or fixture; use neighboring source/configuration to identify the consumer and intended invariant.
- [ ] [models/templates/Cohere2MoE.jinja:L1](../../../../OSS/llama.cpp/models/templates/Cohere2MoE.jinja#L1) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/models/templates/Cohere2MoE.jinja#L1) — Tracked resource or fixture; use neighboring source/configuration to identify the consumer and intended invariant.
- [ ] [models/templates/CohereForAI-c4ai-command-r-plus-tool_use.jinja:L1](../../../../OSS/llama.cpp/models/templates/CohereForAI-c4ai-command-r-plus-tool_use.jinja#L1) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/models/templates/CohereForAI-c4ai-command-r-plus-tool_use.jinja#L1) — Tracked resource or fixture; use neighboring source/configuration to identify the consumer and intended invariant.
- [ ] [models/templates/CohereForAI-c4ai-command-r7b-12-2024-tool_use.jinja:L1](../../../../OSS/llama.cpp/models/templates/CohereForAI-c4ai-command-r7b-12-2024-tool_use.jinja#L1) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/models/templates/CohereForAI-c4ai-command-r7b-12-2024-tool_use.jinja#L1) — Tracked resource or fixture; use neighboring source/configuration to identify the consumer and intended invariant.
- [ ] [models/templates/deepseek-ai-DeepSeek-R1-Distill-Llama-8B.jinja:L1](../../../../OSS/llama.cpp/models/templates/deepseek-ai-DeepSeek-R1-Distill-Llama-8B.jinja#L1) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/models/templates/deepseek-ai-DeepSeek-R1-Distill-Llama-8B.jinja#L1) — Tracked resource or fixture; use neighboring source/configuration to identify the consumer and intended invariant.
- [ ] [models/templates/deepseek-ai-DeepSeek-R1-Distill-Qwen-32B.jinja:L1](../../../../OSS/llama.cpp/models/templates/deepseek-ai-DeepSeek-R1-Distill-Qwen-32B.jinja#L1) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/models/templates/deepseek-ai-DeepSeek-R1-Distill-Qwen-32B.jinja#L1) — Tracked resource or fixture; use neighboring source/configuration to identify the consumer and intended invariant.
- [ ] [models/templates/deepseek-ai-DeepSeek-V3.1.jinja:L1](../../../../OSS/llama.cpp/models/templates/deepseek-ai-DeepSeek-V3.1.jinja#L1) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/models/templates/deepseek-ai-DeepSeek-V3.1.jinja#L1) — Tracked resource or fixture; use neighboring source/configuration to identify the consumer and intended invariant.
- [ ] [models/templates/deepseek-ai-DeepSeek-V3.2.jinja:L1](../../../../OSS/llama.cpp/models/templates/deepseek-ai-DeepSeek-V3.2.jinja#L1) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/models/templates/deepseek-ai-DeepSeek-V3.2.jinja#L1) — Tracked resource or fixture; use neighboring source/configuration to identify the consumer and intended invariant.
- [ ] [models/templates/deepseek-ai-DeepSeek-V4-Flash-0731.jinja:L1](../../../../OSS/llama.cpp/models/templates/deepseek-ai-DeepSeek-V4-Flash-0731.jinja#L1) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/models/templates/deepseek-ai-DeepSeek-V4-Flash-0731.jinja#L1) — Tracked resource or fixture; use neighboring source/configuration to identify the consumer and intended invariant.
- [ ] [models/templates/deepseek-ai-DeepSeek-V4.jinja:L1](../../../../OSS/llama.cpp/models/templates/deepseek-ai-DeepSeek-V4.jinja#L1) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/models/templates/deepseek-ai-DeepSeek-V4.jinja#L1) — Tracked resource or fixture; use neighboring source/configuration to identify the consumer and intended invariant.
- [ ] [models/templates/fireworks-ai-llama-3-firefunction-v2.jinja:L1](../../../../OSS/llama.cpp/models/templates/fireworks-ai-llama-3-firefunction-v2.jinja#L1) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/models/templates/fireworks-ai-llama-3-firefunction-v2.jinja#L1) — Tracked resource or fixture; use neighboring source/configuration to identify the consumer and intended invariant.

## Contribution practice

Before changing this module, read the exact implementation and callers, preserve local conventions, and update the smallest relevant test. For numeric/backend work, state supported types, shapes, layouts, devices, and correctness evidence. For API/protocol changes, trace compatibility through examples, bindings, server/UI clients, and cleanup/error paths.

[Back to the llama.cpp repo map](../README.md)
