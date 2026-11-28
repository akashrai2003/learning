# Models Chat Templates T Z

This model-template/metadata module connects tokenizer special tokens and conversation conventions to common template rendering and server requests. Compare templates, token metadata, parser support, and rendering tests.

**Scope:** 7 tracked paths. **Pinned snapshot:** 786da85942d2.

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

- [ ] [models/templates/Zyphra-ZONOS3-Mini-tts.jinja:L1](../../../../OSS/llama.cpp/models/templates/Zyphra-ZONOS3-Mini-tts.jinja#L1) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/models/templates/Zyphra-ZONOS3-Mini-tts.jinja#L1) — Tracked resource or fixture; use neighboring source/configuration to identify the consumer and intended invariant.
- [ ] [models/templates/tencent-Hy3.jinja:L1](../../../../OSS/llama.cpp/models/templates/tencent-Hy3.jinja#L1) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/models/templates/tencent-Hy3.jinja#L1) — Tracked resource or fixture; use neighboring source/configuration to identify the consumer and intended invariant.
- [ ] [models/templates/thinkingmachines-Inkling-2-Small.jinja:L1](../../../../OSS/llama.cpp/models/templates/thinkingmachines-Inkling-2-Small.jinja#L1) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/models/templates/thinkingmachines-Inkling-2-Small.jinja#L1) — Tracked resource or fixture; use neighboring source/configuration to identify the consumer and intended invariant.
- [ ] [models/templates/thinkingmachines-Inkling.jinja:L1](../../../../OSS/llama.cpp/models/templates/thinkingmachines-Inkling.jinja#L1) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/models/templates/thinkingmachines-Inkling.jinja#L1) — Tracked resource or fixture; use neighboring source/configuration to identify the consumer and intended invariant.
- [ ] [models/templates/unsloth-Apriel-1.5.jinja:L1](../../../../OSS/llama.cpp/models/templates/unsloth-Apriel-1.5.jinja#L1) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/models/templates/unsloth-Apriel-1.5.jinja#L1) — Tracked resource or fixture; use neighboring source/configuration to identify the consumer and intended invariant.
- [ ] [models/templates/unsloth-mistral-Devstral-Small-2507.jinja:L1](../../../../OSS/llama.cpp/models/templates/unsloth-mistral-Devstral-Small-2507.jinja#L1) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/models/templates/unsloth-mistral-Devstral-Small-2507.jinja#L1) — Tracked resource or fixture; use neighboring source/configuration to identify the consumer and intended invariant.
- [ ] [models/templates/upstage-Solar-Open-100B.jinja:L1](../../../../OSS/llama.cpp/models/templates/upstage-Solar-Open-100B.jinja#L1) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/models/templates/upstage-Solar-Open-100B.jinja#L1) — Tracked resource or fixture; use neighboring source/configuration to identify the consumer and intended invariant.

## Contribution practice

Before changing this module, read the exact implementation and callers, preserve local conventions, and update the smallest relevant test. For numeric/backend work, state supported types, shapes, layouts, devices, and correctness evidence. For API/protocol changes, trace compatibility through examples, bindings, server/UI clients, and cleanup/error paths.

[Back to the llama.cpp repo map](../README.md)
