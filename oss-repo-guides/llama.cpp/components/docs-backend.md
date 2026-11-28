# Docs Backend

This documentation module records user-visible behavior, model/backend workflows, or contribution/build expectations. Treat examples and protocol claims as contracts, then follow links into implementation and tests.

**Scope:** 18 tracked paths. **Pinned snapshot:** 786da85942d2.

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

- [ ] [docs/backend/AOCL.md:L1](../../../../OSS/llama.cpp/docs/backend/AOCL.md#L1) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/docs/backend/AOCL.md#L1) — Documentation or explanatory fixture; follow its code links into the implementation.
- [ ] [docs/backend/BLIS.md:L1](../../../../OSS/llama.cpp/docs/backend/BLIS.md#L1) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/docs/backend/BLIS.md#L1) — Documentation or explanatory fixture; follow its code links into the implementation.
- [ ] [docs/backend/CANN.md:L1](../../../../OSS/llama.cpp/docs/backend/CANN.md#L1) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/docs/backend/CANN.md#L1) — Documentation or explanatory fixture; follow its code links into the implementation.
- [ ] [docs/backend/CUDA-FEDORA.md:L1](../../../../OSS/llama.cpp/docs/backend/CUDA-FEDORA.md#L1) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/docs/backend/CUDA-FEDORA.md#L1) — Documentation or explanatory fixture; follow its code links into the implementation.
- [ ] [docs/backend/ET.md:L1](../../../../OSS/llama.cpp/docs/backend/ET.md#L1) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/docs/backend/ET.md#L1) — Documentation or explanatory fixture; follow its code links into the implementation.
- [ ] [docs/backend/OPENCL.md:L1](../../../../OSS/llama.cpp/docs/backend/OPENCL.md#L1) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/docs/backend/OPENCL.md#L1) — Documentation or explanatory fixture; follow its code links into the implementation.
- [ ] [docs/backend/OPENVINO.md:L1](../../../../OSS/llama.cpp/docs/backend/OPENVINO.md#L1) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/docs/backend/OPENVINO.md#L1) — Documentation or explanatory fixture; follow its code links into the implementation.
- [ ] [docs/backend/SYCL.md:L986](../../../../OSS/llama.cpp/docs/backend/SYCL.md#L986) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/docs/backend/SYCL.md#L986) — Defines or implements Intel at L986.
- [ ] [docs/backend/VirtGPU.md:L35](../../../../OSS/llama.cpp/docs/backend/VirtGPU.md#L35) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/docs/backend/VirtGPU.md#L35) — Defines or implements App at L35.
- [ ] [docs/backend/VirtGPU/configuration.md:L1](../../../../OSS/llama.cpp/docs/backend/VirtGPU/configuration.md#L1) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/docs/backend/VirtGPU/configuration.md#L1) — Documentation or explanatory fixture; follow its code links into the implementation.
- [ ] [docs/backend/VirtGPU/development.md:L1](../../../../OSS/llama.cpp/docs/backend/VirtGPU/development.md#L1) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/docs/backend/VirtGPU/development.md#L1) — Documentation or explanatory fixture; follow its code links into the implementation.
- [ ] [docs/backend/ZenDNN.md:L1](../../../../OSS/llama.cpp/docs/backend/ZenDNN.md#L1) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/docs/backend/ZenDNN.md#L1) — Documentation or explanatory fixture; follow its code links into the implementation.
- [ ] [docs/backend/snapdragon/CMakeUserPresets.json:L1](../../../../OSS/llama.cpp/docs/backend/snapdragon/CMakeUserPresets.json#L1) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/docs/backend/snapdragon/CMakeUserPresets.json#L1) — Configuration or structured metadata consumed by the named build, test, UI, or runtime workflow.
- [ ] [docs/backend/snapdragon/README.md:L195](../../../../OSS/llama.cpp/docs/backend/snapdragon/README.md#L195) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/docs/backend/snapdragon/README.md#L195) — Defines or implements MB at L195.
- [ ] [docs/backend/snapdragon/developer.md:L1](../../../../OSS/llama.cpp/docs/backend/snapdragon/developer.md#L1) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/docs/backend/snapdragon/developer.md#L1) — Documentation or explanatory fixture; follow its code links into the implementation.
- [ ] [docs/backend/snapdragon/linux.md:L1](../../../../OSS/llama.cpp/docs/backend/snapdragon/linux.md#L1) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/docs/backend/snapdragon/linux.md#L1) — Documentation or explanatory fixture; follow its code links into the implementation.
- [ ] [docs/backend/snapdragon/windows.md:L21](../../../../OSS/llama.cpp/docs/backend/snapdragon/windows.md#L21) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/docs/backend/snapdragon/windows.md#L21) — Defines or implements libraries at L21.
- [ ] [docs/backend/zDNN.md:L1](../../../../OSS/llama.cpp/docs/backend/zDNN.md#L1) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/docs/backend/zDNN.md#L1) — Documentation or explanatory fixture; follow its code links into the implementation.

## Contribution practice

Before changing this module, read the exact implementation and callers, preserve local conventions, and update the smallest relevant test. For numeric/backend work, state supported types, shapes, layouts, devices, and correctness evidence. For API/protocol changes, trace compatibility through examples, bindings, server/UI clients, and cleanup/error paths.

[Back to the llama.cpp repo map](../README.md)
