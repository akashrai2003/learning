# Decision Algorithm Tests

**Repository:** GenieX · **Pinned revision:** [`cbc93b313d6524b056d67975b8cc9f1f9977727b`](https://github.com/qualcomm/GenieX/tree/cbc93b313d6524b056d67975b8cc9f1f9977727b) · **Tracked files in this component:** 4

## Responsibility and boundaries

Decision Algorithm Tests groups a set of related repository files. Read the assigned paths as one subsystem: identify shared inputs, state ownership, outputs, and the neighboring component that consumes each result.

This page owns the files listed below and follows their contracts with adjacent components. Keep three questions in view: who creates the inputs, which state this component owns, and which output/error contract crosses its boundary. The repo-wide traversal and architecture are in the [GenieX README](../README.md); this component page explains its assigned files individually.

## Traversal

1. Start at [`tests/decision/CMakeLists.txt:L1-L19`](../../../../OSS/GenieX/tests/decision/CMakeLists.txt#L1-L19) and identify public types, entry functions, and initialization assumptions.
2. Follow declarations and headings from the file map to their callers and consumers. Separate API shape from implementation details.
3. Pair source files with the closest test and build target; pair docs/config/assets with the page, package, or CI job that consumes them.
4. Record error behavior, resource ownership, platform assumptions, and which neighboring component takes over next.

## File-by-file guide

The notes below are extracted from tracked source declarations and document headings at this commit. Read the complete file and trace its callers; this index is a starting point, not a substitute for understanding the implementation.

| Tracked file | Declarations, headings, or role |
|---|---|
| [`tests/decision/CMakeLists.txt:L1-L19`](../../../../OSS/GenieX/tests/decision/CMakeLists.txt#L1-L19) | .txt file, 29 lines; inspect its callers and package contract. |
| [`tests/decision/README.md:L1-L19`](../../../../OSS/GenieX/tests/decision/README.md#L1-L19) | Sections: L1 Native decision adapter tests; L23 Real CPU inference and native reference; L73 CLI JSON and independent HTTP comparison; L110 Each source directory should contain only the requested language GGUF.; L126 CI and scope |
| [`tests/decision/compare_systemone.py:L38-L58`](../../../../OSS/GenieX/tests/decision/compare_systemone.py#L38-L58) | Declarations: def main (L40) |
| [`tests/decision/test_decision.cpp:L33-L53`](../../../../OSS/GenieX/tests/decision/test_decision.cpp#L33-L53) | Declarations: struct FixtureDirectory { (L35); std::filesystem::temp_directory_path() / ("geniex-decision-" + std::to_string(std::rando (L40); std::filesystem::remove_all(path, ignored); (L45) |

## Study questions

- What is the component's stable input and output? Which values are borrowed, copied, allocated, or persisted?
- Which file owns the main decision, and which files only translate or execute it?
- What happens for invalid input, missing runtime/dependency, cancellation, and partial failure?
- Which tests or docs define the behavior that a contribution must preserve?

**Read ledger:** every row is assigned from `git ls-files` at `cbc93b313d6524b056d67975b8cc9f1f9977727b`. Check a path off only after reading the whole file and explaining its role; generated, binary, vendored, and fixture files require provenance-aware review.
