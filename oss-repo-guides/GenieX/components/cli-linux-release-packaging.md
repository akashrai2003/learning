# Cli Linux Release Packaging

**Repository:** GenieX · **Pinned revision:** [`cbc93b313d6524b056d67975b8cc9f1f9977727b`](https://github.com/qualcomm/GenieX/tree/cbc93b313d6524b056d67975b8cc9f1f9977727b) · **Tracked files in this component:** 7

## Responsibility and boundaries

Cli Linux Release Packaging groups a set of related repository files. Read the assigned paths as one subsystem: identify shared inputs, state ownership, outputs, and the neighboring component that consumes each result.

This page owns the files listed below and follows their contracts with adjacent components. Keep three questions in view: who creates the inputs, which state this component owns, and which output/error contract crosses its boundary. The repo-wide traversal and architecture are in the [GenieX README](../README.md); this component page explains its assigned files individually.

## Traversal

1. Start at [`cli/release/linux/BUILD.bazel:L1-L19`](../../../../OSS/GenieX/cli/release/linux/BUILD.bazel#L1-L19) and identify public types, entry functions, and initialization assumptions.
2. Follow declarations and headings from the file map to their callers and consumers. Separate API shape from implementation details.
3. Pair source files with the closest test and build target; pair docs/config/assets with the page, package, or CI job that consumes them.
4. Record error behavior, resource ownership, platform assumptions, and which neighboring component takes over next.

## File-by-file guide

The notes below are extracted from tracked source declarations and document headings at this commit. Read the complete file and trace its callers; this index is a starting point, not a substitute for understanding the implementation.

| Tracked file | Declarations, headings, or role |
|---|---|
| [`cli/release/linux/BUILD.bazel:L1-L19`](../../../../OSS/GenieX/cli/release/linux/BUILD.bazel#L1-L19) | Build/config artifact; begins: load("@aspect_bazel_lib//lib:copy_file.bzl", "copy_file"); load("@rules_oci//oci:defs.bzl", "oci_image", "oci_ |
| [`cli/release/linux/check.sh:L1-L19`](../../../../OSS/GenieX/cli/release/linux/check.sh#L1-L19) | Build/config artifact; begins: #!/bin/sh; # Copyright 2024-2026 Qualcomm Technologies, Inc. and/or its subsidiaries. |
| [`cli/release/linux/dedup_tar.bzl:L1-L19`](../../../../OSS/GenieX/cli/release/linux/dedup_tar.bzl#L1-L19) | Build/config artifact; begins: """Merge tars with last-writer-wins dedup on path collisions. |
| [`cli/release/linux/entrypoint.sh:L1-L19`](../../../../OSS/GenieX/cli/release/linux/entrypoint.sh#L1-L19) | Build/config artifact; begins: #!/bin/sh; # Copyright 2024-2026 Qualcomm Technologies, Inc. and/or its subsidiaries. |
| [`cli/release/linux/install.sh:L1-L19`](../../../../OSS/GenieX/cli/release/linux/install.sh#L1-L19) | Build/config artifact; begins: #!/bin/sh; # Copyright 2024-2026 Qualcomm Technologies, Inc. and/or its subsidiaries. |
| [`cli/release/linux/trixie.lock.json:L1-L19`](../../../../OSS/GenieX/cli/release/linux/trixie.lock.json#L1-L19) | Build/config artifact; begins: {; "packages": [ |
| [`cli/release/linux/trixie.yaml:L1-L19`](../../../../OSS/GenieX/cli/release/linux/trixie.yaml#L1-L19) | Build/config artifact; begins: # Runtime apt packages layered on top of debian:13 for the GenieX-CLI; # docker image. Mirrors the `apt-get in |

## Study questions

- What is the component's stable input and output? Which values are borrowed, copied, allocated, or persisted?
- Which file owns the main decision, and which files only translate or execute it?
- What happens for invalid input, missing runtime/dependency, cancellation, and partial failure?
- Which tests or docs define the behavior that a contribution must preserve?

**Read ledger:** every row is assigned from `git ls-files` at `cbc93b313d6524b056d67975b8cc9f1f9977727b`. Check a path off only after reading the whole file and explaining its role; generated, binary, vendored, and fixture files require provenance-aware review.
