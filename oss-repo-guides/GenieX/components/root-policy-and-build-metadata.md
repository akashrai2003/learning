# Root Policy And Build Metadata

**Repository:** GenieX · **Pinned revision:** [`cbc93b313d6524b056d67975b8cc9f1f9977727b`](https://github.com/qualcomm/GenieX/tree/cbc93b313d6524b056d67975b8cc9f1f9977727b) · **Tracked files in this component:** 23

## Responsibility and boundaries

Root Policy And Build Metadata groups a set of related repository files. Read the assigned paths as one subsystem: identify shared inputs, state ownership, outputs, and the neighboring component that consumes each result.

This page owns the files listed below and follows their contracts with adjacent components. Keep three questions in view: who creates the inputs, which state this component owns, and which output/error contract crosses its boundary. The repo-wide traversal and architecture are in the [GenieX README](../README.md); this component page explains its assigned files individually.

## Traversal

1. Start at [`.bazelignore:L1-L3`](../../../../OSS/GenieX/.bazelignore#L1-L3) and identify public types, entry functions, and initialization assumptions.
2. Follow declarations and headings from the file map to their callers and consumers. Separate API shape from implementation details.
3. Pair source files with the closest test and build target; pair docs/config/assets with the page, package, or CI job that consumes them.
4. Record error behavior, resource ownership, platform assumptions, and which neighboring component takes over next.

## File-by-file guide

The notes below are extracted from tracked source declarations and document headings at this commit. Read the complete file and trace its callers; this index is a starting point, not a substitute for understanding the implementation.

| Tracked file | Declarations, headings, or role |
|---|---|
| [`.bazelignore:L1-L3`](../../../../OSS/GenieX/.bazelignore#L1-L3) | extensionless file, 3 lines; inspect its callers and package contract. |
| [`.bazelrc:L1-L19`](../../../../OSS/GenieX/.bazelrc#L1-L19) | extensionless file, 27 lines; inspect its callers and package contract. |
| [`.bazelversion:L1-L1`](../../../../OSS/GenieX/.bazelversion#L1-L1) | extensionless file, 1 lines; inspect its callers and package contract. |
| [`.clang-format:L1-L9`](../../../../OSS/GenieX/.clang-format#L1-L9) | extensionless file, 9 lines; inspect its callers and package contract. |
| [`.gitignore:L1-L19`](../../../../OSS/GenieX/.gitignore#L1-L19) | extensionless file, 31 lines; inspect its callers and package contract. |
| [`.gitmodules:L1-L6`](../../../../OSS/GenieX/.gitmodules#L1-L6) | extensionless file, 6 lines; inspect its callers and package contract. |
| [`.mailmap:L1-L1`](../../../../OSS/GenieX/.mailmap#L1-L1) | extensionless file, 1 lines; inspect its callers and package contract. |
| [`.semgrepignore:L1-L18`](../../../../OSS/GenieX/.semgrepignore#L1-L18) | extensionless file, 18 lines; inspect its callers and package contract. |
| [`BUILD.bazel:L1-L13`](../../../../OSS/GenieX/BUILD.bazel#L1-L13) | Build/config artifact; begins: load("@bazel_gazelle//:def.bzl", "gazelle") |
| [`CLAUDE.md:L1-L19`](../../../../OSS/GenieX/CLAUDE.md#L1-L19) | Sections: L1 CLAUDE.md; L3 Project; L9 Hard constraints; L16 Where things are |
| [`CODE-OF-CONDUCT.md:L1-L19`](../../../../OSS/GenieX/CODE-OF-CONDUCT.md#L1-L19) | Sections: L1 Contributor Covenant Code of Conduct; L3 Our Pledge; L15 Our Standards; L39 Enforcement Responsibilities; L51 Scope |
| [`CODEOWNERS:L1-L1`](../../../../OSS/GenieX/CODEOWNERS#L1-L1) | extensionless file, 1 lines; inspect its callers and package contract. |
| [`CONTRIBUTING.md:L1-L19`](../../../../OSS/GenieX/CONTRIBUTING.md#L1-L19) | Sections: L1 Contributing to geniex; L7 Getting started; L24 Running tests; L44 Project structure; L58 Making a change |
| [`GenieX-Logo-Hor-1-Black.png`](../../../../OSS/GenieX/GenieX-Logo-Hor-1-Black.png) | Binary asset (43954 bytes); trace its packaging or documentation consumer. |
| [`GenieX-Logo-Hor-1-White.png`](../../../../OSS/GenieX/GenieX-Logo-Hor-1-White.png) | Binary asset (46829 bytes); trace its packaging or documentation consumer. |
| [`LICENSE:L1-L19`](../../../../OSS/GenieX/LICENSE#L1-L19) | extensionless file, 29 lines; inspect its callers and package contract. |
| [`MODULE.bazel:L1-L19`](../../../../OSS/GenieX/MODULE.bazel#L1-L19) | Build/config artifact; begins: module(name = "geniex") |
| [`MODULE.bazel.lock:L1-L19`](../../../../OSS/GenieX/MODULE.bazel.lock#L1-L19) | .lock file, 774 lines; inspect its callers and package contract. |
| [`NOTICE:L1-L19`](../../../../OSS/GenieX/NOTICE#L1-L19) | extensionless file, 285 lines; inspect its callers and package contract. |
| [`README.md:L1-L19`](../../../../OSS/GenieX/README.md#L1-L19) | Sections: L9 The easiest way to run frontier LLMs & VLMs locally on Qualcomm devices; L29 Supported platforms; L44 Quickstart; L48 CLI; L63 GGUF from Hugging Face → llama.cpp (NPU / GPU / CPU) |
| [`README_zh-CN.md:L1-L19`](../../../../OSS/GenieX/README_zh-CN.md#L1-L19) | Sections: L9 在高通设备上本地运行前沿 LLM 与 VLM 的最简方式; L31 支持的平台; L46 快速入门; L50 CLI; L65 来自 Hugging Face 的 GGUF → llama.cpp（NPU / GPU / CPU） |
| [`SECURITY.md:L1-L19`](../../../../OSS/GenieX/SECURITY.md#L1-L19) | Sections: L21 Coordinated Disclosure |
| [`repolint.json:L1-L19`](../../../../OSS/GenieX/repolint.json#L1-L19) | Build/config artifact; begins: {; "$schema": "https://raw.githubusercontent.com/todogroup/repolinter/master/rulesets/schema.json", |

## Study questions

- What is the component's stable input and output? Which values are borrowed, copied, allocated, or persisted?
- Which file owns the main decision, and which files only translate or execute it?
- What happens for invalid input, missing runtime/dependency, cancellation, and partial failure?
- Which tests or docs define the behavior that a contribution must preserve?

**Read ledger:** every row is assigned from `git ls-files` at `cbc93b313d6524b056d67975b8cc9f1f9977727b`. Check a path off only after reading the whole file and explaining its role; generated, binary, vendored, and fixture files require provenance-aware review.
