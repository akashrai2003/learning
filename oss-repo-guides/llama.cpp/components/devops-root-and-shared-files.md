# Devops Root And Shared Files

This build/automation module orchestrates compilation, validation, packaging, or release. Trace environment assumptions through workflows/scripts into CMake targets and test commands.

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

- [ ] [.devops/cann.Dockerfile:L1](../../../../OSS/llama.cpp/.devops/cann.Dockerfile#L1) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/.devops/cann.Dockerfile#L1) — Tracked resource or fixture; use neighboring source/configuration to identify the consumer and intended invariant.
- [ ] [.devops/cpu.Dockerfile:L1](../../../../OSS/llama.cpp/.devops/cpu.Dockerfile#L1) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/.devops/cpu.Dockerfile#L1) — Tracked resource or fixture; use neighboring source/configuration to identify the consumer and intended invariant.
- [ ] [.devops/cuda.Dockerfile:L1](../../../../OSS/llama.cpp/.devops/cuda.Dockerfile#L1) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/.devops/cuda.Dockerfile#L1) — Tracked resource or fixture; use neighboring source/configuration to identify the consumer and intended invariant.
- [ ] [.devops/intel.Dockerfile:L1](../../../../OSS/llama.cpp/.devops/intel.Dockerfile#L1) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/.devops/intel.Dockerfile#L1) — Tracked resource or fixture; use neighboring source/configuration to identify the consumer and intended invariant.
- [ ] [.devops/llama-cli-cann.Dockerfile:L1](../../../../OSS/llama.cpp/.devops/llama-cli-cann.Dockerfile#L1) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/.devops/llama-cli-cann.Dockerfile#L1) — Tracked resource or fixture; use neighboring source/configuration to identify the consumer and intended invariant.
- [ ] [.devops/llama-cpp-cuda.srpm.spec:L1](../../../../OSS/llama.cpp/.devops/llama-cpp-cuda.srpm.spec#L1) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/.devops/llama-cpp-cuda.srpm.spec#L1) — Tracked resource or fixture; use neighboring source/configuration to identify the consumer and intended invariant.
- [ ] [.devops/llama-cpp.srpm.spec:L1](../../../../OSS/llama.cpp/.devops/llama-cpp.srpm.spec#L1) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/.devops/llama-cpp.srpm.spec#L1) — Tracked resource or fixture; use neighboring source/configuration to identify the consumer and intended invariant.
- [ ] [.devops/musa.Dockerfile:L1](../../../../OSS/llama.cpp/.devops/musa.Dockerfile#L1) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/.devops/musa.Dockerfile#L1) — Tracked resource or fixture; use neighboring source/configuration to identify the consumer and intended invariant.
- [ ] [.devops/openvino.Dockerfile:L1](../../../../OSS/llama.cpp/.devops/openvino.Dockerfile#L1) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/.devops/openvino.Dockerfile#L1) — Tracked resource or fixture; use neighboring source/configuration to identify the consumer and intended invariant.
- [ ] [.devops/rocm.Dockerfile:L1](../../../../OSS/llama.cpp/.devops/rocm.Dockerfile#L1) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/.devops/rocm.Dockerfile#L1) — Tracked resource or fixture; use neighboring source/configuration to identify the consumer and intended invariant.
- [ ] [.devops/s390x.Dockerfile:L1](../../../../OSS/llama.cpp/.devops/s390x.Dockerfile#L1) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/.devops/s390x.Dockerfile#L1) — Tracked resource or fixture; use neighboring source/configuration to identify the consumer and intended invariant.
- [ ] [.devops/tools.sh:L1](../../../../OSS/llama.cpp/.devops/tools.sh#L1) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/.devops/tools.sh#L1) — Automation script that orchestrates a build, test, release, or developer workflow.
- [ ] [.devops/vulkan.Dockerfile:L1](../../../../OSS/llama.cpp/.devops/vulkan.Dockerfile#L1) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/.devops/vulkan.Dockerfile#L1) — Tracked resource or fixture; use neighboring source/configuration to identify the consumer and intended invariant.
- [ ] [.devops/zendnn.Dockerfile:L1](../../../../OSS/llama.cpp/.devops/zendnn.Dockerfile#L1) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/.devops/zendnn.Dockerfile#L1) — Tracked resource or fixture; use neighboring source/configuration to identify the consumer and intended invariant.

## Contribution practice

Before changing this module, read the exact implementation and callers, preserve local conventions, and update the smallest relevant test. For numeric/backend work, state supported types, shapes, layouts, devices, and correctness evidence. For API/protocol changes, trace compatibility through examples, bindings, server/UI clients, and cleanup/error paths.

[Back to the llama.cpp repo map](../README.md)
