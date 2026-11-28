# GGML Build And Project Documentation

This guide covers one coherent GGML tensor/runtime/backend module. Public declarations, operation construction, buffer planning, backend dispatch, kernels, and tests describe one contract: which graph nodes can run for which tensor types, shapes, and devices. Read paired headers and implementations together, then follow one operation to its numerical test.

**Scope:** 6 tracked paths. **Pinned snapshot:** 786da85942d2.

## How the files work together

Treat these files as one module: start at a public declaration, entry point, or build target; follow calls/imports through paired implementations and helpers; use tests, fixtures, or consumers to see the behavior contract. Related routes: [Src Model Graph Construction](src-model-graph-construction.md), [Src Model Loading GGUF And Vocabulary](src-model-loading-gguf-and-vocabulary.md), [GGML Quantization Reference And Types](ggml-quantization-reference-and-types.md).

For C/C++, read declarations beside definitions and trace ownership across create/use/free. For GPU code, follow type/shape dispatch before launch details. For UI, trace an event through state and the service boundary. File notes identify a symbol or likely role; they are navigation aids, not claims of complete line-by-line review.

## Reading path

1. Inspect build/configuration files to learn target membership, feature flags, and platform constraints.
2. Read the interface and entry point, then follow one representative call/data path across paired source files.
3. Read the narrowest test or fixture and map each assertion to the implementation branch it exercises.
4. Read the remaining checklist by dependency order and note path/type/device or lifetime assumptions.

## Tracked file checklist

Every tracked path assigned to this module appears once. Check each file off as you read it.

- [ ] [ggml/.gitignore:L1](../../../../OSS/llama.cpp/ggml/.gitignore#L1) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/ggml/.gitignore#L1) — Repository or subproject tooling/configuration file; its consumers are determined by the adjacent build workflow.
- [ ] [ggml/CMakeLists.txt:L3](../../../../OSS/llama.cpp/ggml/CMakeLists.txt#L3) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/ggml/CMakeLists.txt#L3) — Defines or implements project at L3, set at L6.
- [ ] [ggml/cmake/FindNCCL.cmake:L24](../../../../OSS/llama.cpp/ggml/cmake/FindNCCL.cmake#L24) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/ggml/cmake/FindNCCL.cmake#L24) — Defines or implements set at L24, add_library at L28.
- [ ] [ggml/cmake/GitVars.cmake:L1](../../../../OSS/llama.cpp/ggml/cmake/GitVars.cmake#L1) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/ggml/cmake/GitVars.cmake#L1) — Defines or implements find_package at L1.
- [ ] [ggml/cmake/common.cmake:L1](../../../../OSS/llama.cpp/ggml/cmake/common.cmake#L1) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/ggml/cmake/common.cmake#L1) — Defines or implements function at L1, set at L2.
- [ ] [ggml/cmake/ggml-config.cmake.in:L7](../../../../OSS/llama.cpp/ggml/cmake/ggml-config.cmake.in#L7) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/ggml/cmake/ggml-config.cmake.in#L7) — Defines or implements find_dependency at L7, set at L9.

## Contribution practice

Before changing this module, read the exact implementation and callers, preserve local conventions, and update the smallest relevant test. For numeric/backend work, state supported types, shapes, layouts, devices, and correctness evidence. For API/protocol changes, trace compatibility through examples, bindings, server/UI clients, and cleanup/error paths.

[Back to the llama.cpp repo map](../README.md)
