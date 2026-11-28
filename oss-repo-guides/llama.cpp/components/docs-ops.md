# Docs Ops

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

- [ ] [docs/ops/BLAS.csv:L1](../../../../OSS/llama.cpp/docs/ops/BLAS.csv#L1) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/docs/ops/BLAS.csv#L1) — Tracked resource or fixture; use neighboring source/configuration to identify the consumer and intended invariant.
- [ ] [docs/ops/CANN.csv:L1](../../../../OSS/llama.cpp/docs/ops/CANN.csv#L1) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/docs/ops/CANN.csv#L1) — Tracked resource or fixture; use neighboring source/configuration to identify the consumer and intended invariant.
- [ ] [docs/ops/CPU.csv:L1](../../../../OSS/llama.cpp/docs/ops/CPU.csv#L1) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/docs/ops/CPU.csv#L1) — Tracked resource or fixture; use neighboring source/configuration to identify the consumer and intended invariant.
- [ ] [docs/ops/CUDA.csv:L1](../../../../OSS/llama.cpp/docs/ops/CUDA.csv#L1) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/docs/ops/CUDA.csv#L1) — Tracked resource or fixture; use neighboring source/configuration to identify the consumer and intended invariant.
- [ ] [docs/ops/ET.csv:L1](../../../../OSS/llama.cpp/docs/ops/ET.csv#L1) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/docs/ops/ET.csv#L1) — Tracked resource or fixture; use neighboring source/configuration to identify the consumer and intended invariant.
- [ ] [docs/ops/Hexagon.csv:L1](../../../../OSS/llama.cpp/docs/ops/Hexagon.csv#L1) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/docs/ops/Hexagon.csv#L1) — Tracked resource or fixture; use neighboring source/configuration to identify the consumer and intended invariant.
- [ ] [docs/ops/Metal.csv:L1](../../../../OSS/llama.cpp/docs/ops/Metal.csv#L1) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/docs/ops/Metal.csv#L1) — Tracked resource or fixture; use neighboring source/configuration to identify the consumer and intended invariant.
- [ ] [docs/ops/OPENVINO.csv:L1](../../../../OSS/llama.cpp/docs/ops/OPENVINO.csv#L1) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/docs/ops/OPENVINO.csv#L1) — Tracked resource or fixture; use neighboring source/configuration to identify the consumer and intended invariant.
- [ ] [docs/ops/OpenCL.csv:L1](../../../../OSS/llama.cpp/docs/ops/OpenCL.csv#L1) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/docs/ops/OpenCL.csv#L1) — Tracked resource or fixture; use neighboring source/configuration to identify the consumer and intended invariant.
- [ ] [docs/ops/SYCL.csv:L1](../../../../OSS/llama.cpp/docs/ops/SYCL.csv#L1) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/docs/ops/SYCL.csv#L1) — Tracked resource or fixture; use neighboring source/configuration to identify the consumer and intended invariant.
- [ ] [docs/ops/Vulkan.csv:L1](../../../../OSS/llama.cpp/docs/ops/Vulkan.csv#L1) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/docs/ops/Vulkan.csv#L1) — Tracked resource or fixture; use neighboring source/configuration to identify the consumer and intended invariant.
- [ ] [docs/ops/WebGPU.csv:L1](../../../../OSS/llama.cpp/docs/ops/WebGPU.csv#L1) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/docs/ops/WebGPU.csv#L1) — Tracked resource or fixture; use neighboring source/configuration to identify the consumer and intended invariant.
- [ ] [docs/ops/ZenDNN.csv:L1](../../../../OSS/llama.cpp/docs/ops/ZenDNN.csv#L1) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/docs/ops/ZenDNN.csv#L1) — Tracked resource or fixture; use neighboring source/configuration to identify the consumer and intended invariant.
- [ ] [docs/ops/zDNN.csv:L1](../../../../OSS/llama.cpp/docs/ops/zDNN.csv#L1) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/docs/ops/zDNN.csv#L1) — Tracked resource or fixture; use neighboring source/configuration to identify the consumer and intended invariant.

## Contribution practice

Before changing this module, read the exact implementation and callers, preserve local conventions, and update the smallest relevant test. For numeric/backend work, state supported types, shapes, layouts, devices, and correctness evidence. For API/protocol changes, trace compatibility through examples, bindings, server/UI clients, and cleanup/error paths.

[Back to the llama.cpp repo map](../README.md)
