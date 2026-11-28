# Sdk Build Configuration

**Repository:** GenieX · **Pinned revision:** [`cbc93b313d6524b056d67975b8cc9f1f9977727b`](https://github.com/qualcomm/GenieX/tree/cbc93b313d6524b056d67975b8cc9f1f9977727b) · **Tracked files in this component:** 10

## Responsibility and boundaries

Sdk Build Configuration groups a set of related repository files. Read the assigned paths as one subsystem: identify shared inputs, state ownership, outputs, and the neighboring component that consumes each result.

This page owns the files listed below and follows their contracts with adjacent components. Keep three questions in view: who creates the inputs, which state this component owns, and which output/error contract crosses its boundary. The repo-wide traversal and architecture are in the [GenieX README](../README.md); this component page explains its assigned files individually.

## Traversal

1. Start at [`sdk/.gitignore:L1-L6`](../../../../OSS/GenieX/sdk/.gitignore#L1-L6) and identify public types, entry functions, and initialization assumptions.
2. Follow declarations and headings from the file map to their callers and consumers. Separate API shape from implementation details.
3. Pair source files with the closest test and build target; pair docs/config/assets with the page, package, or CI job that consumes them.
4. Record error behavior, resource ownership, platform assumptions, and which neighboring component takes over next.

## File-by-file guide

The notes below are extracted from tracked source declarations and document headings at this commit. Read the complete file and trace its callers; this index is a starting point, not a substitute for understanding the implementation.

| Tracked file | Declarations, headings, or role |
|---|---|
| [`sdk/.gitignore:L1-L6`](../../../../OSS/GenieX/sdk/.gitignore#L1-L6) | extensionless file, 6 lines; inspect its callers and package contract. |
| [`sdk/BUILD.bazel:L1-L19`](../../../../OSS/GenieX/sdk/BUILD.bazel#L1-L19) | Build/config artifact; begins: load("@bazel_skylib//rules:common_settings.bzl", "string_flag"); load("@rules_cc//cc:defs.bzl", "cc_import", " |
| [`sdk/CMakeLists.txt:L1-L19`](../../../../OSS/GenieX/sdk/CMakeLists.txt#L1-L19) | .txt file, 230 lines; inspect its callers and package contract. |
| [`sdk/CMakePresets.json:L1-L19`](../../../../OSS/GenieX/sdk/CMakePresets.json#L1-L19) | Build/config artifact; begins: {; "version": 5, |
| [`sdk/README.md:L1-L19`](../../../../OSS/GenieX/sdk/README.md#L1-L19) | Sections: L1 GenieX SDK; L9 Backends; L34 Layout; L48 Build; L54 Bindings |
| [`sdk/cmake/arm64-android-llvm-cpu.cmake:L1-L7`](../../../../OSS/GenieX/sdk/cmake/arm64-android-llvm-cpu.cmake#L1-L7) | Build/config artifact; begins: set(ANDROID_NDK_ROOT "$ENV{ANDROID_NDK_ROOT}"); include("${ANDROID_NDK_ROOT}/build/cmake/android.toolchain.cma |
| [`sdk/cmake/arm64-android-llvm.cmake:L1-L5`](../../../../OSS/GenieX/sdk/cmake/arm64-android-llvm.cmake#L1-L5) | Build/config artifact; begins: set(ANDROID_NDK_ROOT "$ENV{ANDROID_NDK_ROOT}"); include("${ANDROID_NDK_ROOT}/build/cmake/android.toolchain.cma |
| [`sdk/cmake/arm64-linux-gnu-cpu.cmake:L1-L13`](../../../../OSS/GenieX/sdk/cmake/arm64-linux-gnu-cpu.cmake#L1-L13) | Build/config artifact; begins: set(CMAKE_SYSTEM_NAME Linux); set(CMAKE_SYSTEM_PROCESSOR aarch64) |
| [`sdk/cmake/arm64-linux-gnu.cmake:L1-L11`](../../../../OSS/GenieX/sdk/cmake/arm64-linux-gnu.cmake#L1-L11) | Build/config artifact; begins: set(CMAKE_SYSTEM_NAME Linux); set(CMAKE_SYSTEM_PROCESSOR aarch64) |
| [`sdk/cmake/arm64-windows-llvm.cmake:L1-L18`](../../../../OSS/GenieX/sdk/cmake/arm64-windows-llvm.cmake#L1-L18) | Build/config artifact; begins: set( CMAKE_SYSTEM_NAME Windows ); set( CMAKE_SYSTEM_PROCESSOR arm64 ) |

## Study questions

- What is the component's stable input and output? Which values are borrowed, copied, allocated, or persisted?
- Which file owns the main decision, and which files only translate or execute it?
- What happens for invalid input, missing runtime/dependency, cancellation, and partial failure?
- Which tests or docs define the behavior that a contribution must preserve?

**Read ledger:** every row is assigned from `git ls-files` at `cbc93b313d6524b056d67975b8cc9f1f9977727b`. Check a path off only after reading the whole file and explaining its role; generated, binary, vendored, and fixture files require provenance-aware review.
