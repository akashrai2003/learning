# Scripts

**Repository:** ExecuTorch · **Pinned revision:** [`48afcd7b824eb6e1a8e82c5916699c9a0812fa28`](https://github.com/pytorch/executorch/tree/48afcd7b824eb6e1a8e82c5916699c9a0812fa28) · **Tracked files:** 19

## Component responsibility

This study unit covers `scripts` and the files assigned below. Treat them as a module boundary: start with its public inputs or build entry, identify the graph/runtime/device state it owns, follow the call to the neighboring layer, then read the matching tests. The complete repository flow is in the [ExecuTorch traversal guide](../README.md).

## File-by-file map

Each tracked file is linked to a local code location when it has a readable declaration. The role/symbol cue gives you an entry point; read through callers, helpers, cleanup/error paths and the relevant test before marking a file understood.

| Tracked file | Entry symbol and role |
|---|---|
| [`scripts/__init__.py`](../../../../OSS/executorch/scripts/__init__.py) | Empty marker/namespace file; its package boundary is represented by neighboring source modules. |
| [`scripts/build_android_library.sh#L1`](../../../../OSS/executorch/scripts/build_android_library.sh#L1) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. |
| [`scripts/build_apple_frameworks.sh#L1`](../../../../OSS/executorch/scripts/build_apple_frameworks.sh#L1) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. |
| [`scripts/build_apple_llm_demo.sh#L1`](../../../../OSS/executorch/scripts/build_apple_llm_demo.sh#L1) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. |
| [`scripts/build_wasm_tests.sh#L1`](../../../../OSS/executorch/scripts/build_wasm_tests.sh#L1) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. |
| [`scripts/check_binary_dependencies.py#L66`](../../../../OSS/executorch/scripts/check_binary_dependencies.py#L66) | A script to help check binary dependencies and disallowed symbols in intermediate build files. **Symbols:** `Symbol` (L66), `error` (L80), `get_tool_output` (L86), `read_nm` (L93), `get_object_symbols` (L113), `get_elf_dependencies` (L132), `get_binary_dynamic_symbols` (L145), `demangle_symbols` (L157). |
| [`scripts/create_frameworks.sh#L1`](../../../../OSS/executorch/scripts/create_frameworks.sh#L1) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. |
| [`scripts/file_size_compare.py#L46`](../../../../OSS/executorch/scripts/file_size_compare.py#L46) | Compare binary file sizes. Used by the Skycastle workflow to ensure no change adds excessive size to executorch. **Symbols:** `create_file_path` (L46), `get_file_size` (L55), `print_ansi` (L60), `print_size_diff` (L66), `print_size_error` (L76), `compare_against_base` (L83), `compare_against_max` (L102), `main` (L116). |
| [`scripts/lint_file_size.sh#L1`](../../../../OSS/executorch/scripts/lint_file_size.sh#L1) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. |
| [`scripts/lint_urls.sh#L1`](../../../../OSS/executorch/scripts/lint_urls.sh#L1) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. |
| [`scripts/lint_xrefs.sh#L1`](../../../../OSS/executorch/scripts/lint_xrefs.sh#L1) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. |
| [`scripts/pick_doc_commits.py#L38`](../../../../OSS/executorch/scripts/pick_doc_commits.py#L38) | Helps find commits to cherrypick into a release branch. **Symbols:** `debug_log` (L38), `run_git` (L45), `Commit` (L79), `__init__` (L82), `from_line` (L99), `__repr__` (L106), `__str__` (L109), `is_doc_only_commit` (L113). |
| [`scripts/print_exported_headers.py#L23`](../../../../OSS/executorch/scripts/print_exported_headers.py#L23) | Prints the headers that are listed as exported headers for the **Symbols:** `run` (L23), `query` (L29), `exported_headers` (L45), `expand_target` (L62), `main` (L70). |
| [`scripts/print_public_headers.py#L29`](../../../../OSS/executorch/scripts/print_public_headers.py#L29) | Prints headers that are visible to executorch clients. **Symbols:** `BuildTarget` (L29), `query_targets` (L38), `targets_exported_by` (L71), `find_visible_targets` (L85), `index_headers` (L101), `main` (L122). |
| [`scripts/release/apply-release-changes.sh#L1`](../../../../OSS/executorch/scripts/release/apply-release-changes.sh#L1) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. |
| [`scripts/release/cut-release-branch.sh#L1`](../../../../OSS/executorch/scripts/release/cut-release-branch.sh#L1) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. |
| [`scripts/run_android_emulator.sh#L1`](../../../../OSS/executorch/scripts/run_android_emulator.sh#L1) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. |
| [`scripts/strip_binary.py#L25`](../../../../OSS/executorch/scripts/strip_binary.py#L25) | Strip a binary file using the ELF `strip` tool specified by a Skycastle workflow. **Symbols:** `main` (L25). |
| [`scripts/test_ios.sh#L1`](../../../../OSS/executorch/scripts/test_ios.sh#L1) | Test/support file: fixtures or test setup. Read the fixture, assertion and implementation contract together. |

## How to learn this module

1. Identify the input contract: model graph, exported program, serialized buffer, runtime value, delegate request, build option, or test fixture.
2. Follow one representative operation through this module. Record data layout, dtype, device, memory ownership, error propagation, and whether control returns to Python, the portable runtime, or a delegated backend.
3. Pair implementation with its closest test and docs. For generated files, locate the generator; for binary/model artifacts, identify the producer and consumer.
4. Compare the local path with the repository-wide diagram in the [traversal guide](../README.md), then write one invariant and one smallest contribution-sized exercise. No build or test is run as part of this guide.

## Questions to answer

- Which layer owns this decision and which layer only executes it?
- What representation crosses the boundary, and who owns/frees each buffer?
- What fallback or error is selected when an operator/backend/target is unsupported?
- Which test demonstrates the behavior on the actual public or runtime path?

**Coverage ledger:** 19 Git-tracked paths at `48afcd7b824eb6e1a8e82c5916699c9a0812fa28` are assigned to this component. The ledger is not evidence that every source line or binary byte was reviewed.
