# Sdk Api Tests And Fixtures

**Repository:** GenieX · **Pinned revision:** [`cbc93b313d6524b056d67975b8cc9f1f9977727b`](https://github.com/qualcomm/GenieX/tree/cbc93b313d6524b056d67975b8cc9f1f9977727b) · **Tracked files in this component:** 10

## Responsibility and boundaries

Sdk Api Tests And Fixtures groups a set of related repository files. Read the assigned paths as one subsystem: identify shared inputs, state ownership, outputs, and the neighboring component that consumes each result.

This page owns the files listed below and follows their contracts with adjacent components. Keep three questions in view: who creates the inputs, which state this component owns, and which output/error contract crosses its boundary. The repo-wide traversal and architecture are in the [GenieX README](../README.md); this component page explains its assigned files individually.

## Traversal

1. Start at [`tests/README.md:L1-L19`](../../../../OSS/GenieX/tests/README.md#L1-L19) and identify public types, entry functions, and initialization assumptions.
2. Follow declarations and headings from the file map to their callers and consumers. Separate API shape from implementation details.
3. Pair source files with the closest test and build target; pair docs/config/assets with the page, package, or CI job that consumes them.
4. Record error behavior, resource ownership, platform assumptions, and which neighboring component takes over next.

## File-by-file guide

The notes below are extracted from tracked source declarations and document headings at this commit. Read the complete file and trace its callers; this index is a starting point, not a substitute for understanding the implementation.

| Tracked file | Declarations, headings, or role |
|---|---|
| [`tests/README.md:L1-L19`](../../../../OSS/GenieX/tests/README.md#L1-L19) | Sections: L1 SDK pytest suite; L20 What each plugin covers; L49 Marker registry; L71 Running; L74 Anywhere — model-free API checks only |
| [`tests/_models.py:L15-L35`](../../../../OSS/GenieX/tests/_models.py#L15-L35) | Declarations: class TestModel (L17); def _manifest_path (L31); def _load (L36); def primary (L63); def _marks (L67); def matrix (L71); … 1 more |
| [`tests/_quality_data.py:L105-L125`](../../../../OSS/GenieX/tests/_quality_data.py#L105-L125) | Declarations: def parity_softmax (L107); def parity_kl_divergence (L114); def parity_top1_agreement (L120) |
| [`tests/assets/NOTICE.md:L1-L18`](../../../../OSS/GenieX/tests/assets/NOTICE.md#L1-L18) | Sections: L1 Test asset attributions; L3 quality_dog.jpg |
| [`tests/assets/quality_dog.jpg`](../../../../OSS/GenieX/tests/assets/quality_dog.jpg) | Binary asset (45551 bytes); trace its packaging or documentation consumer. |
| [`tests/conftest.py:L32-L52`](../../../../OSS/GenieX/tests/conftest.py#L32-L52) | Declarations: def _is_snapdragon_host (L34); def device_tests_enabled (L46); def pytest_collection_modifyitems (L53); def pytest_runtest_setup (L77); def geniex_session (L87); def cached (L96); … 7 more |
| [`tests/models.json:L1-L19`](../../../../OSS/GenieX/tests/models.json#L1-L19) | Build/config artifact; begins: {; "models": { |
| [`tests/pytest.ini:L1-L17`](../../../../OSS/GenieX/tests/pytest.ini#L1-L17) | .ini file, 17 lines; inspect its callers and package contract. |
| [`tests/ruff.toml:L1-L7`](../../../../OSS/GenieX/tests/ruff.toml#L1-L7) | Build/config artifact; begins: line-length = 120 |
| [`tests/test_api.py:L10-L30`](../../../../OSS/GenieX/tests/test_api.py#L10-L30) | Declarations: def test_version_nonempty (L12); def test_llama_cpp_plugin_version_nonempty (L17); def test_qairt_plugin_version_nonempty (L22); def test_runtime_list_is_non_empty_string_list (L29); def test_runtime_list_contains_llama_cpp (L36); def test_compute_unit_list_shape_for_each_runtime (L40); … 10 more |

## Study questions

- What is the component's stable input and output? Which values are borrowed, copied, allocated, or persisted?
- Which file owns the main decision, and which files only translate or execute it?
- What happens for invalid input, missing runtime/dependency, cancellation, and partial failure?
- Which tests or docs define the behavior that a contribution must preserve?

**Read ledger:** every row is assigned from `git ls-files` at `cbc93b313d6524b056d67975b8cc9f1f9977727b`. Check a path off only after reading the whole file and explaining its role; generated, binary, vendored, and fixture files require provenance-aware review.
