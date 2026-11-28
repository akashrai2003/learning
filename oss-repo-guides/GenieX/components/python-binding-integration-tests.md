# Python Binding Integration Tests

**Repository:** GenieX · **Pinned revision:** [`cbc93b313d6524b056d67975b8cc9f1f9977727b`](https://github.com/qualcomm/GenieX/tree/cbc93b313d6524b056d67975b8cc9f1f9977727b) · **Tracked files in this component:** 6

## Responsibility and boundaries

Python Binding Integration Tests groups a set of related repository files. Read the assigned paths as one subsystem: identify shared inputs, state ownership, outputs, and the neighboring component that consumes each result.

This page owns the files listed below and follows their contracts with adjacent components. Keep three questions in view: who creates the inputs, which state this component owns, and which output/error contract crosses its boundary. The repo-wide traversal and architecture are in the [GenieX README](../README.md); this component page explains its assigned files individually.

## Traversal

1. Start at [`bindings/python/tests/__init__.py:L1-L3`](../../../../OSS/GenieX/bindings/python/tests/__init__.py#L1-L3) and identify public types, entry functions, and initialization assumptions.
2. Follow declarations and headings from the file map to their callers and consumers. Separate API shape from implementation details.
3. Pair source files with the closest test and build target; pair docs/config/assets with the page, package, or CI job that consumes them.
4. Record error behavior, resource ownership, platform assumptions, and which neighboring component takes over next.

## File-by-file guide

The notes below are extracted from tracked source declarations and document headings at this commit. Read the complete file and trace its callers; this index is a starting point, not a substitute for understanding the implementation.

| Tracked file | Declarations, headings, or role |
|---|---|
| [`bindings/python/tests/__init__.py:L1-L3`](../../../../OSS/GenieX/bindings/python/tests/__init__.py#L1-L3) | .py file, 3 lines; inspect its callers and package contract. |
| [`bindings/python/tests/conftest.py:L33-L49`](../../../../OSS/GenieX/bindings/python/tests/conftest.py#L33-L49) | Declarations: def geniex_session (L35); def llama_cpp_paths (L45) |
| [`bindings/python/tests/test_cli.py:L22-L42`](../../../../OSS/GenieX/bindings/python/tests/test_cli.py#L22-L42) | Declarations: def test_cli_imports_only_public_surface (L24); def _run_cli (L36); def test_cli_devices_returns_zero (L45); def test_cli_ls_runs (L52); def test_cli_help_runs (L66); def test_cli_version_prints_four_lines (L77); … 5 more |
| [`bindings/python/tests/test_local_aihub_pull.py:L33-L53`](../../../../OSS/GenieX/bindings/python/tests/test_local_aihub_pull.py#L33-L53) | Declarations: def _write_extracted_aihub (L35) — Write an `aihub.ExtractFlat`-shaped directory: metadata.json + two; def _build_aihub_zip (L52) — Write a `.zip` whose `metadata.json` is STORED and `weights.bin`; def _unique_name (L80); def cleanup_model (L89) — Track names so each test's pulled model is removed even on failure.; def test_pull_from_extracted_dir_produces_qairt_paths (L105); def test_pull_from_extracted_dir_supports_vision_yields_vlm (L131); … 4 more |
| [`bindings/python/tests/test_model_manager.py:L13-L33`](../../../../OSS/GenieX/bindings/python/tests/test_model_manager.py#L13-L33) | Declarations: def test_get_paths_returns_existing_files (L15); def test_list_contains_pulled_model (L21); def test_ensure_cached_idempotent (L26); def test_get_type_for_llm (L40) |
| [`bindings/python/tests/test_progress.py:L12-L32`](../../../../OSS/GenieX/bindings/python/tests/test_progress.py#L12-L32) | Declarations: def _files (L14); def test_resolve_false_returns_none (L18); def test_resolve_callable_passthrough (L22); def test_resolve_none_returns_default (L27); def test_resolve_rejects_non_callable (L35); def test_finish_noop_on_none (L40); … 6 more |

## Study questions

- What is the component's stable input and output? Which values are borrowed, copied, allocated, or persisted?
- Which file owns the main decision, and which files only translate or execute it?
- What happens for invalid input, missing runtime/dependency, cancellation, and partial failure?
- Which tests or docs define the behavior that a contribution must preserve?

**Read ledger:** every row is assigned from `git ls-files` at `cbc93b313d6524b056d67975b8cc9f1f9977727b`. Check a path off only after reading the whole file and explaining its role; generated, binary, vendored, and fixture files require provenance-aware review.
