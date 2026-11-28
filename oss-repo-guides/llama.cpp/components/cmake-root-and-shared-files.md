# CMake Root And Shared Files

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

- [ ] [cmake/arm64-apple-clang.cmake:L1](../../../../OSS/llama.cpp/cmake/arm64-apple-clang.cmake#L1) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/cmake/arm64-apple-clang.cmake#L1) — Defines or implements set at L1.
- [ ] [cmake/arm64-linux-clang.cmake:L1](../../../../OSS/llama.cpp/cmake/arm64-linux-clang.cmake#L1) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/cmake/arm64-linux-clang.cmake#L1) — Defines or implements set at L1.
- [ ] [cmake/arm64-windows-llvm.cmake:L1](../../../../OSS/llama.cpp/cmake/arm64-windows-llvm.cmake#L1) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/cmake/arm64-windows-llvm.cmake#L1) — Defines or implements set at L1.
- [ ] [cmake/arm64-windows-msvc-cuda.cmake:L2](../../../../OSS/llama.cpp/cmake/arm64-windows-msvc-cuda.cmake#L2) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/cmake/arm64-windows-msvc-cuda.cmake#L2) — Defines or implements set at L2, file at L6.
- [ ] [cmake/build-info.cmake:L1](../../../../OSS/llama.cpp/cmake/build-info.cmake#L1) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/cmake/build-info.cmake#L1) — Defines or implements set at L1.
- [ ] [cmake/common.cmake:L3](../../../../OSS/llama.cpp/cmake/common.cmake#L3) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/cmake/common.cmake#L3) — Defines or implements function at L3, list at L6.
- [ ] [cmake/download-models.cmake:L1](../../../../OSS/llama.cpp/cmake/download-models.cmake#L1) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/cmake/download-models.cmake#L1) — Defines or implements get_filename_component at L1, file at L2.
- [ ] [cmake/git-vars.cmake:L1](../../../../OSS/llama.cpp/cmake/git-vars.cmake#L1) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/cmake/git-vars.cmake#L1) — Defines or implements find_package at L1.
- [ ] [cmake/license.cmake:L6](../../../../OSS/llama.cpp/cmake/license.cmake#L6) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/cmake/license.cmake#L6) — Defines or implements function at L6, set at L8.
- [ ] [cmake/llama-config.cmake.in:L1](../../../../OSS/llama.cpp/cmake/llama-config.cmake.in#L1) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/cmake/llama-config.cmake.in#L1) — Defines or implements set at L1.
- [ ] [cmake/llama.pc.in:L1](../../../../OSS/llama.cpp/cmake/llama.pc.in#L1) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/cmake/llama.pc.in#L1) — Tracked resource or fixture; use neighboring source/configuration to identify the consumer and intended invariant.
- [ ] [cmake/riscv64-spacemit-linux-gnu-gcc.cmake:L1](../../../../OSS/llama.cpp/cmake/riscv64-spacemit-linux-gnu-gcc.cmake#L1) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/cmake/riscv64-spacemit-linux-gnu-gcc.cmake#L1) — Defines or implements set at L1.
- [ ] [cmake/win-app.cmake:L1](../../../../OSS/llama.cpp/cmake/win-app.cmake#L1) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/cmake/win-app.cmake#L1) — Defines or implements set at L1, else at L6.
- [ ] [cmake/x64-windows-llvm.cmake:L1](../../../../OSS/llama.cpp/cmake/x64-windows-llvm.cmake#L1) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/cmake/x64-windows-llvm.cmake#L1) — Defines or implements set at L1.

## Contribution practice

Before changing this module, read the exact implementation and callers, preserve local conventions, and update the smallest relevant test. For numeric/backend work, state supported types, shapes, layouts, devices, and correctness evidence. For API/protocol changes, trace compatibility through examples, bindings, server/UI clients, and cleanup/error paths.

[Back to the llama.cpp repo map](../README.md)
