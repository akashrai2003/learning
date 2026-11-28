# Github Issue Template

This build/automation module orchestrates compilation, validation, packaging, or release. Trace environment assumptions through workflows/scripts into CMake targets and test commands.

**Scope:** 7 tracked paths. **Pinned snapshot:** 786da85942d2.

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

- [ ] [.github/ISSUE_TEMPLATE/010-bug-compilation.yml:L1](../../../../OSS/llama.cpp/.github/ISSUE_TEMPLATE/010-bug-compilation.yml#L1) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/.github/ISSUE_TEMPLATE/010-bug-compilation.yml#L1) — Defines or implements Bug at L1.
- [ ] [.github/ISSUE_TEMPLATE/011-bug-results.yml:L1](../../../../OSS/llama.cpp/.github/ISSUE_TEMPLATE/011-bug-results.yml#L1) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/.github/ISSUE_TEMPLATE/011-bug-results.yml#L1) — Defines or implements Bug at L1.
- [ ] [.github/ISSUE_TEMPLATE/019-bug-misc.yml:L1](../../../../OSS/llama.cpp/.github/ISSUE_TEMPLATE/019-bug-misc.yml#L1) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/.github/ISSUE_TEMPLATE/019-bug-misc.yml#L1) — Defines or implements Bug at L1.
- [ ] [.github/ISSUE_TEMPLATE/020-enhancement.yml:L1](../../../../OSS/llama.cpp/.github/ISSUE_TEMPLATE/020-enhancement.yml#L1) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/.github/ISSUE_TEMPLATE/020-enhancement.yml#L1) — Configuration or structured metadata consumed by the named build, test, UI, or runtime workflow.
- [ ] [.github/ISSUE_TEMPLATE/030-research.yml:L1](../../../../OSS/llama.cpp/.github/ISSUE_TEMPLATE/030-research.yml#L1) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/.github/ISSUE_TEMPLATE/030-research.yml#L1) — Configuration or structured metadata consumed by the named build, test, UI, or runtime workflow.
- [ ] [.github/ISSUE_TEMPLATE/040-refactor.yml:L1](../../../../OSS/llama.cpp/.github/ISSUE_TEMPLATE/040-refactor.yml#L1) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/.github/ISSUE_TEMPLATE/040-refactor.yml#L1) — Defines or implements Refactor at L1.
- [ ] [.github/ISSUE_TEMPLATE/config.yml:L1](../../../../OSS/llama.cpp/.github/ISSUE_TEMPLATE/config.yml#L1) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/.github/ISSUE_TEMPLATE/config.yml#L1) — Configuration or structured metadata consumed by the named build, test, UI, or runtime workflow.

## Contribution practice

Before changing this module, read the exact implementation and callers, preserve local conventions, and update the smallest relevant test. For numeric/backend work, state supported types, shapes, layouts, devices, and correctness evidence. For API/protocol changes, trace compatibility through examples, bindings, server/UI clients, and cleanup/error paths.

[Back to the llama.cpp repo map](../README.md)
