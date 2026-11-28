# Cli Build And Module Metadata

**Repository:** GenieX · **Pinned revision:** [`cbc93b313d6524b056d67975b8cc9f1f9977727b`](https://github.com/qualcomm/GenieX/tree/cbc93b313d6524b056d67975b8cc9f1f9977727b) · **Tracked files in this component:** 5

## Responsibility and boundaries

Cli Build And Module Metadata groups a set of related repository files. Read the assigned paths as one subsystem: identify shared inputs, state ownership, outputs, and the neighboring component that consumes each result.

This page owns the files listed below and follows their contracts with adjacent components. Keep three questions in view: who creates the inputs, which state this component owns, and which output/error contract crosses its boundary. The repo-wide traversal and architecture are in the [GenieX README](../README.md); this component page explains its assigned files individually.

## Traversal

1. Start at [`cli/BUILD.bazel:L1-L19`](../../../../OSS/GenieX/cli/BUILD.bazel#L1-L19) and identify public types, entry functions, and initialization assumptions.
2. Follow declarations and headings from the file map to their callers and consumers. Separate API shape from implementation details.
3. Pair source files with the closest test and build target; pair docs/config/assets with the page, package, or CI job that consumes them.
4. Record error behavior, resource ownership, platform assumptions, and which neighboring component takes over next.

## File-by-file guide

The notes below are extracted from tracked source declarations and document headings at this commit. Read the complete file and trace its callers; this index is a starting point, not a substitute for understanding the implementation.

| Tracked file | Declarations, headings, or role |
|---|---|
| [`cli/BUILD.bazel:L1-L19`](../../../../OSS/GenieX/cli/BUILD.bazel#L1-L19) | Build/config artifact; begins: load("@rules_pkg//pkg:mappings.bzl", "pkg_attributes", "pkg_filegroup", "pkg_files", "strip_prefix"); load("@r |
| [`cli/README.md:L1-L19`](../../../../OSS/GenieX/cli/README.md#L1-L19) | Sections: L1 GenieX CLI; L5 Logging; L35 Sliding window (qairt only); L52 Model pull; L70 hf download <model> --local-dir /path/to/modeldir |
| [`cli/README_zh.md:L1-L19`](../../../../OSS/GenieX/cli/README_zh.md#L1-L19) | Sections: L1 GenieX CLI; L5 日志; L35 滑动窗口（仅 qairt）; L47 模型拉取; L65 hf download <model> --local-dir /path/to/modeldir |
| [`cli/go.mod:L1-L19`](../../../../OSS/GenieX/cli/go.mod#L1-L19) | Build/config artifact; begins: module github.com/qualcomm/GenieX/cli |
| [`cli/go.sum:L1-L19`](../../../../OSS/GenieX/cli/go.sum#L1-L19) | Build/config artifact; begins: github.com/MakeNowJust/heredoc v1.0.0 h1:cXCdzVdstXyiTqTvfqk9SDHpKNjxuom+DOlyEeQ4pzQ=; github.com/MakeNowJust/ |

## Study questions

- What is the component's stable input and output? Which values are borrowed, copied, allocated, or persisted?
- Which file owns the main decision, and which files only translate or execute it?
- What happens for invalid input, missing runtime/dependency, cancellation, and partial failure?
- Which tests or docs define the behavior that a contribution must preserve?

**Read ledger:** every row is assigned from `git ls-files` at `cbc93b313d6524b056d67975b8cc9f1f9977727b`. Check a path off only after reading the whole file and explaining its role; generated, binary, vendored, and fixture files require provenance-aware review.
