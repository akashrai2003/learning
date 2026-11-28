# Docs Multimodal

This documentation module records user-visible behavior, model/backend workflows, or contribution/build expectations. Treat examples and protocol claims as contracts, then follow links into implementation and tests.

**Scope:** 14 tracked paths. **Pinned snapshot:** 786da85942d2.

## How the files work together

Treat these files as one module: start at a public declaration, entry point, or build target; follow calls/imports through paired implementations and helpers; use tests, fixtures, or consumers to see the behavior contract. Related routes: [Repository Root And Governance](repository-root-and-governance.md), [Docs Root](docs-root.md).

For C/C++, read declarations beside definitions and trace ownership across create/use/free. For GPU code, follow type/shape dispatch before launch details. For UI, trace an event through state and the service boundary. File notes identify a symbol or likely role; they are navigation aids, not claims of complete line-by-line review.

## Reading path

1. Inspect build/configuration files to learn target membership, feature flags, and platform constraints.
2. Read the interface and entry point, then follow one representative call/data path across paired source files.
3. Read the narrowest test or fixture and map each assertion to the implementation branch it exercises.
4. Read the remaining checklist by dependency order and note path/type/device or lifetime assumptions.

## Tracked file checklist

Every tracked path assigned to this module appears once. Check each file off as you read it.

- [ ] [docs/multimodal/MobileVLM.md:L1](../../../../OSS/llama.cpp/docs/multimodal/MobileVLM.md#L1) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/docs/multimodal/MobileVLM.md#L1) — Documentation or explanatory fixture; follow its code links into the implementation.
- [ ] [docs/multimodal/gemma3.md:L1](../../../../OSS/llama.cpp/docs/multimodal/gemma3.md#L1) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/docs/multimodal/gemma3.md#L1) — Documentation or explanatory fixture; follow its code links into the implementation.
- [ ] [docs/multimodal/glmedge.md:L1](../../../../OSS/llama.cpp/docs/multimodal/glmedge.md#L1) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/docs/multimodal/glmedge.md#L1) — Documentation or explanatory fixture; follow its code links into the implementation.
- [ ] [docs/multimodal/granitevision.md:L31](../../../../OSS/llama.cpp/docs/multimodal/granitevision.md#L31) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/docs/multimodal/granitevision.md#L31) — Defines or implements ValueError at L31.
- [ ] [docs/multimodal/llava.md:L1](../../../../OSS/llama.cpp/docs/multimodal/llava.md#L1) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/docs/multimodal/llava.md#L1) — Documentation or explanatory fixture; follow its code links into the implementation.
- [ ] [docs/multimodal/minicpmo2.6.md:L29](../../../../OSS/llama.cpp/docs/multimodal/minicpmo2.6.md#L29) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/docs/multimodal/minicpmo2.6.md#L29) — Defines or implements files at L29.
- [ ] [docs/multimodal/minicpmo4.0.md:L28](../../../../OSS/llama.cpp/docs/multimodal/minicpmo4.0.md#L28) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/docs/multimodal/minicpmo4.0.md#L28) — Defines or implements files at L28.
- [ ] [docs/multimodal/minicpmv2.5.md:L28](../../../../OSS/llama.cpp/docs/multimodal/minicpmv2.5.md#L28) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/docs/multimodal/minicpmv2.5.md#L28) — Defines or implements files at L28.
- [ ] [docs/multimodal/minicpmv2.6.md:L28](../../../../OSS/llama.cpp/docs/multimodal/minicpmv2.6.md#L28) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/docs/multimodal/minicpmv2.6.md#L28) — Defines or implements files at L28.
- [ ] [docs/multimodal/minicpmv4.0.md:L28](../../../../OSS/llama.cpp/docs/multimodal/minicpmv4.0.md#L28) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/docs/multimodal/minicpmv4.0.md#L28) — Defines or implements files at L28.
- [ ] [docs/multimodal/minicpmv4.5.md:L28](../../../../OSS/llama.cpp/docs/multimodal/minicpmv4.5.md#L28) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/docs/multimodal/minicpmv4.5.md#L28) — Defines or implements files at L28.
- [ ] [docs/multimodal/minicpmv4.6.md:L1](../../../../OSS/llama.cpp/docs/multimodal/minicpmv4.6.md#L1) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/docs/multimodal/minicpmv4.6.md#L1) — Documentation or explanatory fixture; follow its code links into the implementation.
- [ ] [docs/multimodal/minicpmv4.7.md:L1](../../../../OSS/llama.cpp/docs/multimodal/minicpmv4.7.md#L1) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/docs/multimodal/minicpmv4.7.md#L1) — Documentation or explanatory fixture; follow its code links into the implementation.
- [ ] [docs/multimodal/tts.md:L1](../../../../OSS/llama.cpp/docs/multimodal/tts.md#L1) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/docs/multimodal/tts.md#L1) — Documentation or explanatory fixture; follow its code links into the implementation.

## Contribution practice

Before changing this module, read the exact implementation and callers, preserve local conventions, and update the smallest relevant test. For numeric/backend work, state supported types, shapes, layouts, devices, and correctness evidence. For API/protocol changes, trace compatibility through examples, bindings, server/UI clients, and cleanup/error paths.

[Back to the llama.cpp repo map](../README.md)
