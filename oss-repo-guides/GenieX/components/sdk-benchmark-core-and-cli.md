# Sdk Benchmark Core And Cli

**Repository:** GenieX · **Pinned revision:** [`cbc93b313d6524b056d67975b8cc9f1f9977727b`](https://github.com/qualcomm/GenieX/tree/cbc93b313d6524b056d67975b8cc9f1f9977727b) · **Tracked files in this component:** 10

## Responsibility and boundaries

Sdk Benchmark Core And Cli groups a set of related repository files. Read the assigned paths as one subsystem: identify shared inputs, state ownership, outputs, and the neighboring component that consumes each result.

This page owns the files listed below and follows their contracts with adjacent components. Keep three questions in view: who creates the inputs, which state this component owns, and which output/error contract crosses its boundary. The repo-wide traversal and architecture are in the [GenieX README](../README.md); this component page explains its assigned files individually.

## Traversal

1. Start at [`sdk/benchmark/CMakeLists.txt:L1-L19`](../../../../OSS/GenieX/sdk/benchmark/CMakeLists.txt#L1-L19) and identify public types, entry functions, and initialization assumptions.
2. Follow declarations and headings from the file map to their callers and consumers. Separate API shape from implementation details.
3. Pair source files with the closest test and build target; pair docs/config/assets with the page, package, or CI job that consumes them.
4. Record error behavior, resource ownership, platform assumptions, and which neighboring component takes over next.

## File-by-file guide

The notes below are extracted from tracked source declarations and document headings at this commit. Read the complete file and trace its callers; this index is a starting point, not a substitute for understanding the implementation.

| Tracked file | Declarations, headings, or role |
|---|---|
| [`sdk/benchmark/CMakeLists.txt:L1-L19`](../../../../OSS/GenieX/sdk/benchmark/CMakeLists.txt#L1-L19) | .txt file, 35 lines; inspect its callers and package contract. |
| [`sdk/benchmark/README.md:L1-L19`](../../../../OSS/GenieX/sdk/benchmark/README.md#L1-L19) | Sections: L1 geniex-bench — C inference benchmark example; L24 Build; L30 Windows ARM64 (Snapdragon); L41 → build\benchmark\geniex-bench.exe; L45 Linux (cross-compile from x86_64) |
| [`sdk/benchmark/bench.h:L1-L19`](../../../../OSS/GenieX/sdk/benchmark/bench.h#L1-L19) | .h file, 266 lines; inspect its callers and package contract. |
| [`sdk/benchmark/benchmark.c:L1-L19`](../../../../OSS/GenieX/sdk/benchmark/benchmark.c#L1-L19) | .c file, 288 lines; inspect its callers and package contract. |
| [`sdk/benchmark/options.c:L1-L19`](../../../../OSS/GenieX/sdk/benchmark/options.c#L1-L19) | .c file, 533 lines; inspect its callers and package contract. |
| [`sdk/benchmark/report.c:L305-L325`](../../../../OSS/GenieX/sdk/benchmark/report.c#L305-L325) | Declarations: struct stat st; (L307) |
| [`sdk/benchmark/resolve.c:L58-L78`](../../../../OSS/GenieX/sdk/benchmark/resolve.c#L58-L78) | Declarations: struct stat st; (L60); struct stat st; (L268); struct dirent* e; (L320) |
| [`sdk/benchmark/run.c:L35-L55`](../../../../OSS/GenieX/sdk/benchmark/run.c#L35-L55) | Declarations: struct timespec t0, t1; (L37); struct timespec t; (L54) |
| [`sdk/benchmark/stats.c:L1-L19`](../../../../OSS/GenieX/sdk/benchmark/stats.c#L1-L19) | .c file, 69 lines; inspect its callers and package contract. |
| [`sdk/benchmark/util.c:L56-L76`](../../../../OSS/GenieX/sdk/benchmark/util.c#L56-L76) | Declarations: struct stat st; (L58); struct dirent* e; (L88) |

## Study questions

- What is the component's stable input and output? Which values are borrowed, copied, allocated, or persisted?
- Which file owns the main decision, and which files only translate or execute it?
- What happens for invalid input, missing runtime/dependency, cancellation, and partial failure?
- Which tests or docs define the behavior that a contribution must preserve?

**Read ledger:** every row is assigned from `git ls-files` at `cbc93b313d6524b056d67975b8cc9f1f9977727b`. Check a path off only after reading the whole file and explaining its role; generated, binary, vendored, and fixture files require provenance-aware review.
