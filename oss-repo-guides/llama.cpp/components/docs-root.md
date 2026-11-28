# Docs Root

This documentation module records user-visible behavior, model/backend workflows, or contribution/build expectations. Treat examples and protocol claims as contracts, then follow links into implementation and tests.

**Scope:** 21 tracked paths. **Pinned snapshot:** 786da85942d2.

## How the files work together

Treat these files as one module: start at a public declaration, entry point, or build target; follow calls/imports through paired implementations and helpers; use tests, fixtures, or consumers to see the behavior contract. Related routes: [Repository Root And Governance](repository-root-and-governance.md).

For C/C++, read declarations beside definitions and trace ownership across create/use/free. For GPU code, follow type/shape dispatch before launch details. For UI, trace an event through state and the service boundary. File notes identify a symbol or likely role; they are navigation aids, not claims of complete line-by-line review.

## Reading path

1. Inspect build/configuration files to learn target membership, feature flags, and platform constraints.
2. Read the interface and entry point, then follow one representative call/data path across paired source files.
3. Read the narrowest test or fixture and map each assertion to the implementation branch it exercises.
4. Read the remaining checklist by dependency order and note path/type/device or lifetime assumptions.

## Tracked file checklist

Every tracked path assigned to this module appears once. Check each file off as you read it.

- [ ] [docs/android.md:L1](../../../../OSS/llama.cpp/docs/android.md#L1) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/docs/android.md#L1) — Documentation or explanatory fixture; follow its code links into the implementation.
- [ ] [docs/autoparser.md:L223](../../../../OSS/llama.cpp/docs/autoparser.md#L223) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/docs/autoparser.md#L223) — Defines or implements autoparser at L223, common_chat_params at L239.
- [ ] [docs/build-profiling.md:L1](../../../../OSS/llama.cpp/docs/build-profiling.md#L1) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/docs/build-profiling.md#L1) — Documentation or explanatory fixture; follow its code links into the implementation.
- [ ] [docs/build-riscv64-spacemit.md:L1](../../../../OSS/llama.cpp/docs/build-riscv64-spacemit.md#L1) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/docs/build-riscv64-spacemit.md#L1) — Documentation or explanatory fixture; follow its code links into the implementation.
- [ ] [docs/build-s390x.md:L1](../../../../OSS/llama.cpp/docs/build-s390x.md#L1) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/docs/build-s390x.md#L1) — Documentation or explanatory fixture; follow its code links into the implementation.
- [ ] [docs/build.md:L879](../../../../OSS/llama.cpp/docs/build.md#L879) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/docs/build.md#L879) — Defines or implements set at L879, add_library at L880.
- [ ] [docs/completions.md:L1](../../../../OSS/llama.cpp/docs/completions.md#L1) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/docs/completions.md#L1) — Documentation or explanatory fixture; follow its code links into the implementation.
- [ ] [docs/docker.md:L1](../../../../OSS/llama.cpp/docs/docker.md#L1) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/docs/docker.md#L1) — Documentation or explanatory fixture; follow its code links into the implementation.
- [ ] [docs/function-calling.md:L1](../../../../OSS/llama.cpp/docs/function-calling.md#L1) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/docs/function-calling.md#L1) — Documentation or explanatory fixture; follow its code links into the implementation.
- [ ] [docs/install.md:L1](../../../../OSS/llama.cpp/docs/install.md#L1) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/docs/install.md#L1) — Documentation or explanatory fixture; follow its code links into the implementation.
- [ ] [docs/llguidance.md:L1](../../../../OSS/llama.cpp/docs/llguidance.md#L1) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/docs/llguidance.md#L1) — Documentation or explanatory fixture; follow its code links into the implementation.
- [ ] [docs/models.md:L1](../../../../OSS/llama.cpp/docs/models.md#L1) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/docs/models.md#L1) — Documentation or explanatory fixture; follow its code links into the implementation.
- [ ] [docs/moe-cache.md:L1](../../../../OSS/llama.cpp/docs/moe-cache.md#L1) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/docs/moe-cache.md#L1) — Documentation or explanatory fixture; follow its code links into the implementation.
- [ ] [docs/multi-gpu.md:L1](../../../../OSS/llama.cpp/docs/multi-gpu.md#L1) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/docs/multi-gpu.md#L1) — Documentation or explanatory fixture; follow its code links into the implementation.
- [ ] [docs/multimodal.md:L1](../../../../OSS/llama.cpp/docs/multimodal.md#L1) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/docs/multimodal.md#L1) — Documentation or explanatory fixture; follow its code links into the implementation.
- [ ] [docs/ops.md:L1](../../../../OSS/llama.cpp/docs/ops.md#L1) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/docs/ops.md#L1) — Documentation or explanatory fixture; follow its code links into the implementation.
- [ ] [docs/preset.md:L1](../../../../OSS/llama.cpp/docs/preset.md#L1) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/docs/preset.md#L1) — Documentation or explanatory fixture; follow its code links into the implementation.
- [ ] [docs/release.md:L16](../../../../OSS/llama.cpp/docs/release.md#L16) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/docs/release.md#L16) — Defines or implements set at L16.
- [ ] [docs/speculative.md:L25](../../../../OSS/llama.cpp/docs/speculative.md#L25) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/docs/speculative.md#L25) — Defines or implements supported at L25, decoding at L302.
- [ ] [docs/tts-norm-patterns.md:L1](../../../../OSS/llama.cpp/docs/tts-norm-patterns.md#L1) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/docs/tts-norm-patterns.md#L1) — Documentation or explanatory fixture; follow its code links into the implementation.
- [ ] [docs/xcframework.md:L1](../../../../OSS/llama.cpp/docs/xcframework.md#L1) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/docs/xcframework.md#L1) — Documentation or explanatory fixture; follow its code links into the implementation.

## Contribution practice

Before changing this module, read the exact implementation and callers, preserve local conventions, and update the smallest relevant test. For numeric/backend work, state supported types, shapes, layouts, devices, and correctness evidence. For API/protocol changes, trace compatibility through examples, bindings, server/UI clients, and cleanup/error paths.

[Back to the llama.cpp repo map](../README.md)
