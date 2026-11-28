# Tools Mtmd Vision Model Adapters

This multimodal module connects image/audio preprocessing and model-specific adapters to text inference. Shared interfaces carry encoded inputs and embeddings; model files specialize preprocessing/tensor contracts; tests and tools show end-to-end behavior.

**Scope:** 12 tracked paths. **Pinned snapshot:** 786da85942d2.

## How the files work together

Treat these files as one module: start at a public declaration, entry point, or build target; follow calls/imports through paired implementations and helpers; use tests, fixtures, or consumers to see the behavior contract. Related routes: [Src Model Graph Construction](src-model-graph-construction.md).

For C/C++, read declarations beside definitions and trace ownership across create/use/free. For GPU code, follow type/shape dispatch before launch details. For UI, trace an event through state and the service boundary. File notes identify a symbol or likely role; they are navigation aids, not claims of complete line-by-line review.

## Reading path

1. Inspect build/configuration files to learn target membership, feature flags, and platform constraints.
2. Read the interface and entry point, then follow one representative call/data path across paired source files.
3. Read the narrowest test or fixture and map each assertion to the implementation branch it exercises.
4. Read the remaining checklist by dependency order and note path/type/device or lifetime assumptions.

## Tracked file checklist

Every tracked path assigned to this module appears once. Check each file off as you read it.

- [ ] [tools/mtmd/models/gemma4a.cpp:L13](../../../../OSS/llama.cpp/tools/mtmd/models/gemma4a.cpp#L13) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/tools/mtmd/models/gemma4a.cpp#L13) — Defines or implements list_gemma4a_state_slots at L13.
- [ ] [tools/mtmd/models/gemma4ua.cpp:L1](../../../../OSS/llama.cpp/tools/mtmd/models/gemma4ua.cpp#L1) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/tools/mtmd/models/gemma4ua.cpp#L1) — Implementation translation unit for the subsystem named by its path; trace its callers and tests.
- [ ] [tools/mtmd/models/gemma4uv.cpp:L1](../../../../OSS/llama.cpp/tools/mtmd/models/gemma4uv.cpp#L1) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/tools/mtmd/models/gemma4uv.cpp#L1) — Implementation translation unit for the subsystem named by its path; trace its callers and tests.
- [ ] [tools/mtmd/models/gemma4v.cpp:L1](../../../../OSS/llama.cpp/tools/mtmd/models/gemma4v.cpp#L1) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/tools/mtmd/models/gemma4v.cpp#L1) — Implementation translation unit for the subsystem named by its path; trace its callers and tests.
- [ ] [tools/mtmd/models/granite4-vision.cpp:L1](../../../../OSS/llama.cpp/tools/mtmd/models/granite4-vision.cpp#L1) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/tools/mtmd/models/granite4-vision.cpp#L1) — Implementation translation unit for the subsystem named by its path; trace its callers and tests.
- [ ] [tools/mtmd/models/internvl.cpp:L1](../../../../OSS/llama.cpp/tools/mtmd/models/internvl.cpp#L1) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/tools/mtmd/models/internvl.cpp#L1) — Implementation translation unit for the subsystem named by its path; trace its callers and tests.
- [ ] [tools/mtmd/models/llama4.cpp:L1](../../../../OSS/llama.cpp/tools/mtmd/models/llama4.cpp#L1) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/tools/mtmd/models/llama4.cpp#L1) — Implementation translation unit for the subsystem named by its path; trace its callers and tests.
- [ ] [tools/mtmd/models/minicpmv.cpp:L24](../../../../OSS/llama.cpp/tools/mtmd/models/minicpmv.cpp#L24) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/tools/mtmd/models/minicpmv.cpp#L24) — Defines or implements ggml_tensor at L24.
- [ ] [tools/mtmd/models/pixtral.cpp:L1](../../../../OSS/llama.cpp/tools/mtmd/models/pixtral.cpp#L1) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/tools/mtmd/models/pixtral.cpp#L1) — Implementation translation unit for the subsystem named by its path; trace its callers and tests.
- [ ] [tools/mtmd/models/qwen2vl.cpp:L1](../../../../OSS/llama.cpp/tools/mtmd/models/qwen2vl.cpp#L1) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/tools/mtmd/models/qwen2vl.cpp#L1) — Implementation translation unit for the subsystem named by its path; trace its callers and tests.
- [ ] [tools/mtmd/models/qwen3a.cpp:L1](../../../../OSS/llama.cpp/tools/mtmd/models/qwen3a.cpp#L1) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/tools/mtmd/models/qwen3a.cpp#L1) — Implementation translation unit for the subsystem named by its path; trace its callers and tests.
- [ ] [tools/mtmd/models/qwen3vl.cpp:L1](../../../../OSS/llama.cpp/tools/mtmd/models/qwen3vl.cpp#L1) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/tools/mtmd/models/qwen3vl.cpp#L1) — Implementation translation unit for the subsystem named by its path; trace its callers and tests.

## Contribution practice

Before changing this module, read the exact implementation and callers, preserve local conventions, and update the smallest relevant test. For numeric/backend work, state supported types, shapes, layouts, devices, and correctness evidence. For API/protocol changes, trace compatibility through examples, bindings, server/UI clients, and cleanup/error paths.

[Back to the llama.cpp repo map](../README.md)
