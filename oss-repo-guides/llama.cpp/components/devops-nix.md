# Devops Nix

This build/automation module orchestrates compilation, validation, packaging, or release. Trace environment assumptions through workflows/scripts into CMake targets and test commands.

**Scope:** 10 tracked paths. **Pinned snapshot:** 786da85942d2.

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

- [ ] [.devops/nix/apps.nix:L1](../../../../OSS/llama.cpp/.devops/nix/apps.nix#L1) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/.devops/nix/apps.nix#L1) — Tracked resource or fixture; use neighboring source/configuration to identify the consumer and intended invariant.
- [ ] [.devops/nix/devshells.nix:L1](../../../../OSS/llama.cpp/.devops/nix/devshells.nix#L1) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/.devops/nix/devshells.nix#L1) — Tracked resource or fixture; use neighboring source/configuration to identify the consumer and intended invariant.
- [ ] [.devops/nix/docker.nix:L1](../../../../OSS/llama.cpp/.devops/nix/docker.nix#L1) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/.devops/nix/docker.nix#L1) — Tracked resource or fixture; use neighboring source/configuration to identify the consumer and intended invariant.
- [ ] [.devops/nix/jetson-support.nix:L1](../../../../OSS/llama.cpp/.devops/nix/jetson-support.nix#L1) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/.devops/nix/jetson-support.nix#L1) — Tracked resource or fixture; use neighboring source/configuration to identify the consumer and intended invariant.
- [ ] [.devops/nix/nixpkgs-instances.nix:L1](../../../../OSS/llama.cpp/.devops/nix/nixpkgs-instances.nix#L1) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/.devops/nix/nixpkgs-instances.nix#L1) — Tracked resource or fixture; use neighboring source/configuration to identify the consumer and intended invariant.
- [ ] [.devops/nix/package-gguf-py.nix:L1](../../../../OSS/llama.cpp/.devops/nix/package-gguf-py.nix#L1) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/.devops/nix/package-gguf-py.nix#L1) — Tracked resource or fixture; use neighboring source/configuration to identify the consumer and intended invariant.
- [ ] [.devops/nix/package.nix:L75](../../../../OSS/llama.cpp/.devops/nix/package.nix#L75) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/.devops/nix/package.nix#L75) — Defines or implements inherit at L75.
- [ ] [.devops/nix/python-scripts.nix:L1](../../../../OSS/llama.cpp/.devops/nix/python-scripts.nix#L1) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/.devops/nix/python-scripts.nix#L1) — Tracked resource or fixture; use neighboring source/configuration to identify the consumer and intended invariant.
- [ ] [.devops/nix/scope.nix:L19](../../../../OSS/llama.cpp/.devops/nix/scope.nix#L19) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/.devops/nix/scope.nix#L19) — Defines or implements inherit at L19.
- [ ] [.devops/nix/sif.nix:L1](../../../../OSS/llama.cpp/.devops/nix/sif.nix#L1) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/.devops/nix/sif.nix#L1) — Tracked resource or fixture; use neighboring source/configuration to identify the consumer and intended invariant.

## Contribution practice

Before changing this module, read the exact implementation and callers, preserve local conventions, and update the smallest relevant test. For numeric/backend work, state supported types, shapes, layouts, devices, and correctness evidence. For API/protocol changes, trace compatibility through examples, bindings, server/UI clients, and cleanup/error paths.

[Back to the llama.cpp repo map](../README.md)
