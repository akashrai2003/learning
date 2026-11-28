# Sdk Errors Logging Utils And Version

**Repository:** GenieX · **Pinned revision:** [`cbc93b313d6524b056d67975b8cc9f1f9977727b`](https://github.com/qualcomm/GenieX/tree/cbc93b313d6524b056d67975b8cc9f1f9977727b) · **Tracked files in this component:** 5

## Responsibility and boundaries

Sdk Errors Logging Utils And Version groups a set of related repository files. Read the assigned paths as one subsystem: identify shared inputs, state ownership, outputs, and the neighboring component that consumes each result.

This page owns the files listed below and follows their contracts with adjacent components. Keep three questions in view: who creates the inputs, which state this component owns, and which output/error contract crosses its boundary. The repo-wide traversal and architecture are in the [GenieX README](../README.md); this component page explains its assigned files individually.

## Traversal

1. Start at [`sdk/src/CMakeLists.txt:L1-L19`](../../../../OSS/GenieX/sdk/src/CMakeLists.txt#L1-L19) and identify public types, entry functions, and initialization assumptions.
2. Follow declarations and headings from the file map to their callers and consumers. Separate API shape from implementation details.
3. Pair source files with the closest test and build target; pair docs/config/assets with the page, package, or CI job that consumes them.
4. Record error behavior, resource ownership, platform assumptions, and which neighboring component takes over next.

## File-by-file guide

The notes below are extracted from tracked source declarations and document headings at this commit. Read the complete file and trace its callers; this index is a starting point, not a substitute for understanding the implementation.

| Tracked file | Declarations, headings, or role |
|---|---|
| [`sdk/src/CMakeLists.txt:L1-L19`](../../../../OSS/GenieX/sdk/src/CMakeLists.txt#L1-L19) | .txt file, 91 lines; inspect its callers and package contract. |
| [`sdk/src/error.cpp:L1-L19`](../../../../OSS/GenieX/sdk/src/error.cpp#L1-L19) | .cpp file, 97 lines; inspect its callers and package contract. |
| [`sdk/src/logging_bridge.cpp:L1-L19`](../../../../OSS/GenieX/sdk/src/logging_bridge.cpp#L1-L19) | .cpp file, 19 lines; inspect its callers and package contract. |
| [`sdk/src/utils.cpp:L17-L37`](../../../../OSS/GenieX/sdk/src/utils.cpp#L17-L37) | Declarations: return std::filesystem::path(buf).parent_path(); (L19); return std::filesystem::canonical(info.dli_fname).parent_path(); (L24); throw std::runtime_error("Cannot determine shared library directory"); (L26) |
| [`sdk/src/version.cpp:L1-L8`](../../../../OSS/GenieX/sdk/src/version.cpp#L1-L8) | .cpp file, 8 lines; inspect its callers and package contract. |

## Study questions

- What is the component's stable input and output? Which values are borrowed, copied, allocated, or persisted?
- Which file owns the main decision, and which files only translate or execute it?
- What happens for invalid input, missing runtime/dependency, cancellation, and partial failure?
- Which tests or docs define the behavior that a contribution must preserve?

**Read ledger:** every row is assigned from `git ls-files` at `cbc93b313d6524b056d67975b8cc9f1f9977727b`. Check a path off only after reading the whole file and explaining its role; generated, binary, vendored, and fixture files require provenance-aware review.

<!-- OSS_CURRICULUM_BACKLINKS:v1 -->
## Curriculum connections

These readings connect the implementation in this component to its theory and practice. Use the source line in each reading to follow the same behavior back into code.

### Original readings and projects
- [Week 24: Release engineering, portfolio and the next specialization](../../../originals/edge-inference-roadmap/weeks/week-24.md)

### Combined weekly plans
- [Week 34: Integrate the flagship](../../../weeks/week-34.md)
- [Week 37: Regression suite and reproducible release](../../../weeks/week-37.md)
