# Component 079: tools / stats, test, testing, torchtlx, more

> **Pinned snapshot:** [`ec57b6910b07`](https://github.com/pytorch/pytorch/tree/ec57b6910b07c180a33fc6ad614effe5e9772ffd) · **Assigned tracked files:** 155 · **Common types:** `.py` 100, `.txt` 14, `.json` 14, `.patch` 9, `.h` 5, `.lintrunner` 4, `.python` 3, `.md` 2

## Responsibility and collaboration

This repository family supports PyTorch development, packaging or platform integration. Its role is defined by file-level hints and callers that include or execute it.

**Exact scope:** `tools/stats`, `tools/stats/upload_utilization_stats`, `tools/test`, `tools/test/docstring_linter_testdata`, `tools/test/header_only_linter_testdata`, `tools/test/heuristics`, `tools/test/set_linter_testdata`, `tools/test/stable_shim_usage_linter_data`, `tools/testing`, `tools/testing/target_determination`, `tools/testing/target_determination/heuristics`, `tools/torchtlx`, `tools/vendoring/quack`, `tools/vendoring/quack/flex_gemm_patches`. Each path in the ledger is assigned to this guide exactly once.



## Subsystem flow and neighboring code

**Maintainer tool and generator flow:** A tool usually begins at a CLI/CI entry point, parses repository or build metadata, performs a transformation/check, then emits files, diagnostics or status. Find the caller in CI/build scripts and tests; for code generators, follow inputs and templates to generated consumers. Preserve idempotence, actionable errors, deterministic output and dry-run/validation behavior where present.

**Scope-specific walk:** These stats/testing utilities consume CI/test timing and metadata, compute aggregates or validate tooling behavior, then publish/report results. Trace data schema and error handling through upload/export steps; avoid conflating benchmark numbers with correctness tests. Components 021–023 hold benchmark producers and 078 holds adjacent tools.

Use the exact-scope list and role hints below to map its owned files; confirm call edges in the source because directory co-location alone does not establish a runtime dependency. Neighboring routes: [029](../components/029-repository-root-ci-claude-ctags-d-devcontainer-more.md), [032](../components/032-repository-root-functorch-mypy-plugins-scripts-third-party.md), [033](../components/033-repository-root-torchgen.md), [078](../components/078-tools-direct-files-alerts-amd-build-autograd-more.md), [001](../components/001-github-direct-files-issue-template-actions-auto-pr-triage-more.md), [002](../components/002-github-workflows.md) and the matching phase in [repo traversal Phase 0](../README.md#phase-0). These links connect the scope to the generator/runtime/test boundaries; they are not inferred ownership claims.



**Line anchors to open first:**

- [`tools/torchtlx/dev.py` — run](<../../../../OSS/pytorch/tools/torchtlx/dev.py#L65>) · [pinned upstream](https://github.com/pytorch/pytorch/blob/ec57b6910b07c180a33fc6ad614effe5e9772ffd/tools/torchtlx/dev.py#L65)
- [`tools/testing/test_run.py` — class TestRun](<../../../../OSS/pytorch/tools/testing/test_run.py#L12>) · [pinned upstream](https://github.com/pytorch/pytorch/blob/ec57b6910b07c180a33fc6ad614effe5e9772ffd/tools/testing/test_run.py#L12)

## Traversal method

1. Start with this scope's public headers, entry points, schemas, configuration and README files, identified by their path and role hints below.
2. For each source file, record inputs, owned state, side effects, errors and outward dependencies. For each test, identify setup, oracle, assertion and cleanup. For each fixture, find its consumer.
3. Follow each dependency into its owner component guide. Read the entire file when studying; do not infer full behavior from a filename or a symbol list.
4. Mark a file *deep-read* only after reviewing it in full and following its relevant callers/tests. Hints below are generated from full-file AST/declaration/heading/config scans; they are indexes, not claims that every line has been semantically reviewed.

## File-level coverage ledger

<details>
<summary>Expand the complete file list for this component</summary>

| Tracked file | Role hint from full-file scan |
|---|---|
| [`tools/stats/README.md`](../../../../OSS/pytorch/tools/stats/README.md) | Documentation: PyTorch CI Stats; opening: We track various stats about each CI job. |
| [`tools/stats/__init__.py`](../../../../OSS/pytorch/tools/stats/__init__.py) | Python module |
| [`tools/stats/check_disabled_tests.py`](../../../../OSS/pytorch/tools/stats/check_disabled_tests.py) | Python module; top-level: TESTCASE_TAG, SEPARATOR, process_report, get_test_reports, get_disabled_test_name, prepare_record, save_results |
| [`tools/stats/export_test_times.py`](../../../../OSS/pytorch/tools/stats/export_test_times.py) | Python module; top-level: REPO_ROOT, main |
| [`tools/stats/import_test_stats.py`](../../../../OSS/pytorch/tools/stats/import_test_stats.py) | Python module; top-level: REPO_ROOT, get_disabled_issues, DISABLED_TESTS_FILE, ADDITIONAL_CI_FILES_FOLDER, TEST_TIMES_FILE, TEST_CLASS_TIMES_FILE, TEST_FILE_RATINGS_FILE |
| [`tools/stats/monitor.py`](../../../../OSS/pytorch/tools/stats/monitor.py) | Python module; top-level: _HAS_PYNVML, _HAS_AMDSMI, _job_name, _job_id, _workflow_run_id, _workflow_name, UsageData; A Python script that logging the system-level utilization usage in json format. |
| [`tools/stats/sccache_stats_to_benchmark_format.py`](../../../../OSS/pytorch/tools/stats/sccache_stats_to_benchmark_format.py) | Python module; top-level: REPO_ROOT, flatten_data, main |
| [`tools/stats/test_dashboard.py`](../../../../OSS/pytorch/tools/stats/test_dashboard.py) | Python module; top-level: REGEX_JOB_INFO, get_job_name, get_build_name, get_test_config, get_td_exclusions, get_all_run_attempts, upload_additional_info |
| [`tools/stats/upload_artifacts.py`](../../../../OSS/pytorch/tools/stats/upload_artifacts.py) | Python module; top-level: ARTIFACTS, BUCKET_NAME, FILENAME_REGEX, TORCHCI_REPORTS_REGEX, upload_torchci_reports, get_artifacts |
| [`tools/stats/upload_dynamo_perf_stats.py`](../../../../OSS/pytorch/tools/stats/upload_dynamo_perf_stats.py) | Python module; top-level: ARTIFACTS, ARTIFACT_REGEX, get_perf_stats, generate_partition_key |
| [`tools/stats/upload_external_contrib_stats.py`](../../../../OSS/pytorch/tools/stats/upload_external_contrib_stats.py) | Python module; top-level: FILTER_OUT_USERS, _fetch_url, fetch_json, get_external_pr_data |
| [`tools/stats/upload_metrics.py`](../../../../OSS/pytorch/tools/stats/upload_metrics.py) | Python module; top-level: EMIT_METRICS, EnvVarMetric, global_metrics, add_global_metric, emit_metric |
| [`tools/stats/upload_package_sizes.py`](../../../../OSS/pytorch/tools/stats/upload_package_sizes.py) | Python module; top-level: package_sizes, main; Record the size of the torch wheel in a build's `dist` as a `package_size` metric. |
| [`tools/stats/upload_sccache_stats.py`](../../../../OSS/pytorch/tools/stats/upload_sccache_stats.py) | Python module; top-level: get_sccache_stats |
| [`tools/stats/upload_stats_lib.py`](../../../../OSS/pytorch/tools/stats/upload_stats_lib.py) | Python module; top-level: PYTORCH_REPO, get_s3_resource, GHA_ARTIFACTS_BUCKET, MAX_RETRY_IN_NON_DISABLED_MODE, _get_request_headers, _QUOTA_WAIT_DEADLINE, _github_get |
| [`tools/stats/upload_test_stats.py`](../../../../OSS/pytorch/tools/stats/upload_test_stats.py) | Python module; top-level: should_upload_full_test_run, parse_xml_report, process_xml_element, get_tests, backfill_test_jsons_while_running, summarize_test_cases |
| [`tools/stats/upload_test_stats_intermediate.py`](../../../../OSS/pytorch/tools/stats/upload_test_stats_intermediate.py) | Python module |
| [`tools/stats/upload_test_stats_running_jobs.py`](../../../../OSS/pytorch/tools/stats/upload_test_stats_running_jobs.py) | Python module; top-level: BUCKET_PREFIX, get_bucket, delete_obj, put_object, do_upload, get_workflow_ids, read_s3 |
| [`tools/stats/upload_utilization_stats/test_upload_utilization_stats.py`](../../../../OSS/pytorch/tools/stats/upload_utilization_stats/test_upload_utilization_stats.py) | Python module; top-level: TEST_DT_BASE, TEST_DT_PLUS_5S, TEST_DT_PLUS_10S, TEST_DT_PLUS_15S, TEST_DT_PLUS_30S, TEST_DT_PLUS_40S, TEST_TS_BASE |
| [`tools/stats/upload_utilization_stats/upload_utilization_stats.py`](../../../../OSS/pytorch/tools/stats/upload_utilization_stats/upload_utilization_stats.py) | Python module; top-level: TEST_USAGE_LOG_FILENAME, CMD_PYTHON_LEVEL, UTILIZATION_BUCKET, PYTORCH_REPO, JOB_TEST_ARTIFACT_PREFIX, SegmentGenerator, UtilizationDbConverter |
| [`tools/stats/utilization_stats_lib.py`](../../../../OSS/pytorch/tools/stats/utilization_stats_lib.py) | Python module; top-level: _DATA_MODEL_VERSION, UtilizationStats, UtilizationMetadata, GpuUsage, RecordData, UtilizationRecord, OssCiSegmentV1 |
| [`tools/test/codegen_test_utils.py`](../../../../OSS/pytorch/tools/test/codegen_test_utils.py) | Python module; top-level: TEMPLATES, gen_register_dispatch_key |
| [`tools/test/docstring_linter_testdata/block_names.py.txt`](../../../../OSS/pytorch/tools/test/docstring_linter_testdata/block_names.py.txt) | Documentation; opening: def top(number): if number == 0: |
| [`tools/test/docstring_linter_testdata/more_python_code.py.txt`](../../../../OSS/pytorch/tools/test/docstring_linter_testdata/more_python_code.py.txt) | Documentation; opening: def a_very_very_long(): # Lots of lines! # Lots of lines! # Lots of lines! # Lots of lines! pass |
| [`tools/test/docstring_linter_testdata/more_python_code.py.txt.after.json`](../../../../OSS/pytorch/tools/test/docstring_linter_testdata/more_python_code.py.txt.after.json) | JSON data/config; inspect entries as data/config |
| [`tools/test/docstring_linter_testdata/more_python_code.py.txt.after.txt`](../../../../OSS/pytorch/tools/test/docstring_linter_testdata/more_python_code.py.txt.after.txt) | Documentation |
| [`tools/test/docstring_linter_testdata/more_python_code.py.txt.before.json`](../../../../OSS/pytorch/tools/test/docstring_linter_testdata/more_python_code.py.txt.before.json) | JSON data/config; inspect entries as data/config |
| [`tools/test/docstring_linter_testdata/more_python_code.py.txt.before.txt`](../../../../OSS/pytorch/tools/test/docstring_linter_testdata/more_python_code.py.txt.before.txt) | Documentation; opening: tools/test/docstring_linter_testdata/more_python_code.py.txt:1: No docstring found for function 'a_very_very_long' (6 li… |
| [`tools/test/docstring_linter_testdata/more_python_code.py.txt.grandfather.json`](../../../../OSS/pytorch/tools/test/docstring_linter_testdata/more_python_code.py.txt.grandfather.json) | JSON data/config; inspect entries as data/config |
| [`tools/test/docstring_linter_testdata/python_code.py.txt`](../../../../OSS/pytorch/tools/test/docstring_linter_testdata/python_code.py.txt) | Documentation; opening: class ShortWithDocstring: """This docstring, while short, is enough""" pass |
| [`tools/test/docstring_linter_testdata/python_code.py.txt.json`](../../../../OSS/pytorch/tools/test/docstring_linter_testdata/python_code.py.txt.json) | JSON data/config; inspect entries as data/config |
| [`tools/test/docstring_linter_testdata/python_code.py.txt.lintrunner`](../../../../OSS/pytorch/tools/test/docstring_linter_testdata/python_code.py.txt.lintrunner) | .lintrunner text/data; first record: tools/test/docstring_linter_testdata/python_code.py.txt:17: No docstring found for class 'LongWithoutDocstring' (5 lines) |
| [`tools/test/docstring_linter_testdata/python_code.py.txt.recursive.json`](../../../../OSS/pytorch/tools/test/docstring_linter_testdata/python_code.py.txt.recursive.json) | JSON data/config; inspect entries as data/config |
| [`tools/test/docstring_linter_testdata/python_code.py.txt.recursive.terse.json`](../../../../OSS/pytorch/tools/test/docstring_linter_testdata/python_code.py.txt.recursive.terse.json) | JSON data/config; inspect entries as data/config |
| [`tools/test/docstring_linter_testdata/python_code.py.txt.recursive.terse.line.json`](../../../../OSS/pytorch/tools/test/docstring_linter_testdata/python_code.py.txt.recursive.terse.line.json) | JSON data/config; inspect entries as data/config |
| [`tools/test/docstring_linter_testdata/python_code.py.txt.report.json`](../../../../OSS/pytorch/tools/test/docstring_linter_testdata/python_code.py.txt.report.json) | JSON data/config; inspect entries as data/config |
| [`tools/test/docstring_linter_testdata/python_code.py.txt.single.line.json`](../../../../OSS/pytorch/tools/test/docstring_linter_testdata/python_code.py.txt.single.line.json) | JSON data/config; inspect entries as data/config |
| [`tools/test/docstring_linter_testdata/python_code.py.txt.terse.json`](../../../../OSS/pytorch/tools/test/docstring_linter_testdata/python_code.py.txt.terse.json) | JSON data/config; inspect entries as data/config |
| [`tools/test/docstring_linter_testdata/python_code.py.txt.terse.line.json`](../../../../OSS/pytorch/tools/test/docstring_linter_testdata/python_code.py.txt.terse.line.json) | JSON data/config; inspect entries as data/config |
| [`tools/test/gen_operators_yaml_test.py`](../../../../OSS/pytorch/tools/test/gen_operators_yaml_test.py) | Python module; top-level: _mock_options, _mock_load_op_dep_graph, GenOperatorsYAMLTest |
| [`tools/test/gen_oplist_test.py`](../../../../OSS/pytorch/tools/test/gen_oplist_test.py) | Python module; top-level: GenOplistTest |
| [`tools/test/header_only_linter_testdata/a.cpp`](../../../../OSS/pytorch/tools/test/header_only_linter_testdata/a.cpp) | C/C++ source/header; follow included declarations and callers |
| [`tools/test/header_only_linter_testdata/a.h`](../../../../OSS/pytorch/tools/test/header_only_linter_testdata/a.h) | C/C++ source/header; follow included declarations and callers |
| [`tools/test/header_only_linter_testdata/b.cpp`](../../../../OSS/pytorch/tools/test/header_only_linter_testdata/b.cpp) | C/C++ source/header; follow included declarations and callers |
| [`tools/test/header_only_linter_testdata/bad.txt`](../../../../OSS/pytorch/tools/test/header_only_linter_testdata/bad.txt) | Documentation: tools/test/header_only_linter_testdata/a.h; tools/test/header_only_linter_testdata/bbb.h |
| [`tools/test/header_only_linter_testdata/bbb.h`](../../../../OSS/pytorch/tools/test/header_only_linter_testdata/bbb.h) | C/C++ source/header; follow included declarations and callers |
| [`tools/test/header_only_linter_testdata/closure.txt`](../../../../OSS/pytorch/tools/test/header_only_linter_testdata/closure.txt) | Documentation: tools/test/header_only_linter_testdata/umbrella.h |
| [`tools/test/header_only_linter_testdata/empty.txt`](../../../../OSS/pytorch/tools/test/header_only_linter_testdata/empty.txt) | Documentation |
| [`tools/test/header_only_linter_testdata/good.txt`](../../../../OSS/pytorch/tools/test/header_only_linter_testdata/good.txt) | Documentation: tools/test/header_only_linter_testdata/a.h; tools/test/header_only_linter_testdata/bbb.h |
| [`tools/test/header_only_linter_testdata/missing.txt`](../../../../OSS/pytorch/tools/test/header_only_linter_testdata/missing.txt) | Documentation: tools/test/header_only_linter_testdata/a.h |
| [`tools/test/header_only_linter_testdata/umbrella.h`](../../../../OSS/pytorch/tools/test/header_only_linter_testdata/umbrella.h) | C/C++ source/header; follow included declarations and callers |
| [`tools/test/header_only_linter_testdata/unattributed.txt`](../../../../OSS/pytorch/tools/test/header_only_linter_testdata/unattributed.txt) | Documentation; opening: symC |
| [`tools/test/heuristics/__init__.py`](../../../../OSS/pytorch/tools/test/heuristics/__init__.py) | Python module |
| [`tools/test/heuristics/test_heuristics.py`](../../../../OSS/pytorch/tools/test/heuristics/test_heuristics.py) | Python module; top-level: REPO_ROOT, HEURISTIC_CLASS, EDITED_BY_PR, HEURISTIC_UTILS, mocked_file, gen_historical_class_failures, ALL_TESTS |
| [`tools/test/heuristics/test_interface.py`](../../../../OSS/pytorch/tools/test/heuristics/test_interface.py) | Python module; top-level: REPO_ROOT, TestTD, TestTestPrioritizations, TestAggregatedHeuristics, TestAggregatedHeuristicsTestStats, TestJsonParsing |
| [`tools/test/heuristics/test_scorer.py`](../../../../OSS/pytorch/tools/test/heuristics/test_scorer.py) | Python module; top-level: REPO_ROOT, START_UP, TODAY, TD_JOB_NOW, frozen_utc_now, make_model, make_budget |
| [`tools/test/heuristics/test_utils.py`](../../../../OSS/pytorch/tools/test/heuristics/test_utils.py) | Python module; top-level: REPO_ROOT, TestHeuristicsUtils |
| [`tools/test/linter_test_case.py`](../../../../OSS/pytorch/tools/test/linter_test_case.py) | Python module; top-level: LinterTestCase |
| [`tools/test/set_linter_testdata/includes.py.txt`](../../../../OSS/pytorch/tools/test/set_linter_testdata/includes.py.txt) | Documentation: mypy: ignore-errors; opening: import collections import types from typing import Any, Dict, List, Optional, TYPE_CHECKING |
| [`tools/test/set_linter_testdata/includes.py.txt.json`](../../../../OSS/pytorch/tools/test/set_linter_testdata/includes.py.txt.json) | JSON data/config; inspect entries as data/config |
| [`tools/test/set_linter_testdata/includes.py.txt.lintrunner`](../../../../OSS/pytorch/tools/test/set_linter_testdata/includes.py.txt.lintrunner) | .lintrunner text/data; first record: tools/test/set_linter_testdata/includes.py.txt:18:1: Add import for OrderedSet |
| [`tools/test/set_linter_testdata/includes.py.txt.python`](../../../../OSS/pytorch/tools/test/set_linter_testdata/includes.py.txt.python) | .python text/data; first record: import collections |
| [`tools/test/set_linter_testdata/includes_doesnt_change.py.txt`](../../../../OSS/pytorch/tools/test/set_linter_testdata/includes_doesnt_change.py.txt) | Documentation: mypy: ignore-errors; opening: import collections import types from typing import Any, Dict, List, Optional, TYPE_CHECKING |
| [`tools/test/set_linter_testdata/includes_doesnt_change.py.txt.json`](../../../../OSS/pytorch/tools/test/set_linter_testdata/includes_doesnt_change.py.txt.json) | JSON data/config; inspect entries as data/config |
| [`tools/test/set_linter_testdata/includes_doesnt_change.py.txt.lintrunner`](../../../../OSS/pytorch/tools/test/set_linter_testdata/includes_doesnt_change.py.txt.lintrunner) | .lintrunner text/data; first record: tools/test/set_linter_testdata/includes_doesnt_change.py.txt:24:21: Builtin `set` is deprecated |
| [`tools/test/set_linter_testdata/includes_doesnt_change.py.txt.python`](../../../../OSS/pytorch/tools/test/set_linter_testdata/includes_doesnt_change.py.txt.python) | .python text/data; first record: import collections |
| [`tools/test/set_linter_testdata/python_code.py.txt`](../../../../OSS/pytorch/tools/test/set_linter_testdata/python_code.py.txt) | Documentation: Basic tests; Non-sets; An f string as in (PyTorch repository reference in source file) Braced sets; opening: print(f"{tempfile.gettempdir()}/memory_snapshot.pickle") |
| [`tools/test/set_linter_testdata/python_code.py.txt.json`](../../../../OSS/pytorch/tools/test/set_linter_testdata/python_code.py.txt.json) | JSON data/config; inspect entries as data/config |
| [`tools/test/set_linter_testdata/python_code.py.txt.lintrunner`](../../../../OSS/pytorch/tools/test/set_linter_testdata/python_code.py.txt.lintrunner) | .lintrunner text/data; first record: tools/test/set_linter_testdata/python_code.py.txt:3:1: Add import for OrderedSet |
| [`tools/test/set_linter_testdata/python_code.py.txt.python`](../../../../OSS/pytorch/tools/test/set_linter_testdata/python_code.py.txt.python) | .python text/data; first record: import tempfile |
| [`tools/test/stable_shim_usage_linter_data/sample_shim.h`](../../../../OSS/pytorch/tools/test/stable_shim_usage_linter_data/sample_shim.h) | C/C++ source/header; notable declarations: OpaqueHandle, NewOpaqueStruct, NewOpaqueClass |
| [`tools/test/stable_shim_usage_linter_data/sample_usage.h`](../../../../OSS/pytorch/tools/test/stable_shim_usage_linter_data/sample_usage.h) | C/C++ source/header; follow included declarations and callers |
| [`tools/test/test_build_libtorch.py`](../../../../OSS/pytorch/tools/test/test_build_libtorch.py) | Python module; top-level: CONTROLLED_ENV_VARS, TestBuildLibtorch |
| [`tools/test/test_build_with_debinfo.py`](../../../../OSS/pytorch/tools/test/test_build_with_debinfo.py) | Python module; top-level: TestDebugify, TestCreateBuildPlan |
| [`tools/test/test_codegen.py`](../../../../OSS/pytorch/tools/test/test_codegen.py) | Python module; top-level: TestStringView, TestGenPyi, TestCreateDerivative, TestGenAutogradFunctions, TestGenSchemaRegistration, _build_backend_indices_from_yaml, TestNativeDeclDllExportMacro |
| [`tools/test/test_codegen_model.py`](../../../../OSS/pytorch/tools/test/test_codegen_model.py) | Python module; top-level: TestCodegenModel, TestAnnotation, TestBaseOperatorName |
| [`tools/test/test_create_alerts.py`](../../../../OSS/pytorch/tools/test/test_create_alerts.py) | Python module; top-level: JOB_NAME, MOCK_TEST_DATA, TestGitHubPR |
| [`tools/test/test_docstring_linter.py`](../../../../OSS/pytorch/tools/test/test_docstring_linter.py) | Python module; top-level: _PARENT, _PATH, ROOT, TEST_FILE, TEST_FILE2, TEST_BLOCK_NAMES, TEST_INTERFACE |
| [`tools/test/test_env_var_forwarding.py`](../../../../OSS/pytorch/tools/test/test_env_var_forwarding.py) | Python module; top-level: REPO, MODULE, PREFIX_NAME, PASSTHROUGH_NAME, PROBED, SCRUBBED, CMAKELISTS; Precedence of cmake/EnvVarForwarding.cmake, measured with a real configure. |
| [`tools/test/test_extract_scripts.py`](../../../../OSS/pytorch/tools/test/test_extract_scripts.py) | Python module; top-level: TestExtractScripts |
| [`tools/test/test_gb_registry_linter.py`](../../../../OSS/pytorch/tools/test/test_gb_registry_linter.py) | Python module; top-level: TestGraphBreakRegistryLinter |
| [`tools/test/test_gen_backend_stubs.py`](../../../../OSS/pytorch/tools/test/test_gen_backend_stubs.py) | Python module; top-level: TestGenBackendStubs |
| [`tools/test/test_generated_shims_version_linter.py`](../../../../OSS/pytorch/tools/test/test_generated_shims_version_linter.py) | Python module; top-level: REPO_ROOT, TestParseFallbackOps, TestGeneratedShimsVersionLinter |
| [`tools/test/test_header_only_linter.py`](../../../../OSS/pytorch/tools/test/test_header_only_linter.py) | Python module; top-level: TESTDATA, TestHeaderOnlyLinter |
| [`tools/test/test_native_aot.py`](../../../../OSS/pytorch/tools/test/test_native_aot.py) | Python module; top-level: NATIVE_YAML, _parse_fixture, _MIN_DECL, _write_declaration, TestDeclarationParsing, TestManifestValidation, TestHookCodegen |
| [`tools/test/test_native_aot_tools.py`](../../../../OSS/pytorch/tools/test/test_native_aot_tools.py) | Python module; top-level: _TOOLS_FILE, REPO, _RUNTIMES, SIDECAR, _fake_cute_compile, _no_ambient_arch, _manifest |
| [`tools/test/test_optional_submodules.py`](../../../../OSS/pytorch/tools/test/test_optional_submodules.py) | Python module; top-level: EIGEN_URL, LOW_SPEED, CLONE, GITLAB_LOAD, TRANSIENT, PERMANENT, result |
| [`tools/test/test_raw_throw_linter.py`](../../../../OSS/pytorch/tools/test/test_raw_throw_linter.py) | Python module; top-level: REPO_ROOT, PATH, JIT_PATH, code_of, comments_of, names, lines_flagged |
| [`tools/test/test_raw_vt_construction_linter.py`](../../../../OSS/pytorch/tools/test/test_raw_vt_construction_linter.py) | Python module; top-level: TestRawVTConstructionLinter |
| [`tools/test/test_repair_wheel.py`](../../../../OSS/pytorch/tools/test/test_repair_wheel.py) | Python module; top-level: REPO_ROOT, SCRIPT, TestRepairWheel |
| [`tools/test/test_rocm_preview_docker.py`](../../../../OSS/pytorch/tools/test/test_rocm_preview_docker.py) | Python module; top-level: REPO_ROOT, PREVIEW_PIN, load_module, TestRocmPreviewDocker, TestRocmPreviewWheels |
| [`tools/test/test_run_test_no_boto3.py`](../../../../OSS/pytorch/tools/test/test_run_test_no_boto3.py) | Python module; top-level: REPO_ROOT, _CHECK, TestRunTestNoBoto3 |
| [`tools/test/test_scoped_library_linter.py`](../../../../OSS/pytorch/tools/test/test_scoped_library_linter.py) | Python module; top-level: EXPECTED_DESCRIPTION, TestScopedLibraryLinter |
| [`tools/test/test_selective_build.py`](../../../../OSS/pytorch/tools/test/test_selective_build.py) | Python module; top-level: TestSelectiveBuild |
| [`tools/test/test_set_linter.py`](../../../../OSS/pytorch/tools/test/test_set_linter.py) | Python module; top-level: _PARENT, _PATH, TESTDATA, TESTFILE, INCLUDES_FILE, INCLUDES_FILE2, FILES |
| [`tools/test/test_stable_shim_usage_linter.py`](../../../../OSS/pytorch/tools/test/test_stable_shim_usage_linter.py) | Python module; top-level: REPO_ROOT, TestStableShimUsageLinter |
| [`tools/test/test_stable_shim_utils.py`](../../../../OSS/pytorch/tools/test/test_stable_shim_utils.py) | Python module; top-level: REPO_ROOT, TestStableShimUtils |
| [`tools/test/test_stable_shim_version_linter.py`](../../../../OSS/pytorch/tools/test/test_stable_shim_version_linter.py) | Python module; top-level: REPO_ROOT, TestStableShimVersionLinter |
| [`tools/test/test_stale_issues.py`](../../../../OSS/pytorch/tools/test/test_stale_issues.py) | Python module; top-level: _today, TestParseOlderThan |
| [`tools/test/test_strtobool.py`](../../../../OSS/pytorch/tools/test/test_strtobool.py) | Python module; top-level: TestStrtobool |
| [`tools/test/test_test_linter.py`](../../../../OSS/pytorch/tools/test/test_test_linter.py) | Python module; top-level: HC, _write, TestHwClassificationLinter; Tests for test_linter. |
| [`tools/test/test_test_run.py`](../../../../OSS/pytorch/tools/test/test_test_run.py) | Python module; top-level: REPO_ROOT, TestTestRun, TestShardedTest |
| [`tools/test/test_test_selections.py`](../../../../OSS/pytorch/tools/test/test_test_selections.py) | Python module; top-level: REPO_ROOT, gen_class_times, TestCalculateShards, TestGetJobBaseName |
| [`tools/test/test_unspecified_backend_linter.py`](../../../../OSS/pytorch/tools/test/test_unspecified_backend_linter.py) | Python module; top-level: TestUnspecifiedBackendLinter |
| [`tools/test/test_upload_artifacts.py`](../../../../OSS/pytorch/tools/test/test_upload_artifacts.py) | Python module; top-level: REPO_ROOT, REPO, RUN_ID, JOB_ID, REPORTS, TestUploadTorchciReports |
| [`tools/test/test_upload_gate.py`](../../../../OSS/pytorch/tools/test/test_upload_gate.py) | Python module; top-level: TestUploadGate |
| [`tools/test/test_upload_package_sizes.py`](../../../../OSS/pytorch/tools/test/test_upload_package_sizes.py) | Python module; top-level: REPO_ROOT, TestUploadPackageSizes |
| [`tools/test/test_upload_stats_lib.py`](../../../../OSS/pytorch/tools/test/test_upload_stats_lib.py) | Python module; top-level: REPO_ROOT, REPO, BUILD_ENV, TEST_CONFIG, WORKFLOW, JOB, RUN_ID |
| [`tools/test/test_upload_test_stats.py`](../../../../OSS/pytorch/tools/test/test_upload_test_stats.py) | Python module; top-level: IN_CI, _MINIMAL_JUNIT_XML, TestUploadTestStats |
| [`tools/test/test_utils.py`](../../../../OSS/pytorch/tools/test/test_utils.py) | Python module; top-level: TestNamespaceHelper |
| [`tools/test/test_vulkan_codegen.py`](../../../../OSS/pytorch/tools/test/test_vulkan_codegen.py) | Python module; top-level: test_shader, test_params_yaml, TestVulkanSPVCodegen |
| [`tools/test/test_workflow_duplicate_jobs_linter.py`](../../../../OSS/pytorch/tools/test/test_workflow_duplicate_jobs_linter.py) | Python module; top-level: REPO_ROOT, ON_MAIN, ON_SCHEDULE, ON_MEM_LEAK_CHECK, ON_PR, ON_CALL, RUNNER |
| [`tools/testing/__init__.py`](../../../../OSS/pytorch/tools/testing/__init__.py) | Python module |
| [`tools/testing/clickhouse.py`](../../../../OSS/pytorch/tools/testing/clickhouse.py) | Python module; top-level: get_clickhouse_client, query_clickhouse |
| [`tools/testing/discover_tests.py`](../../../../OSS/pytorch/tools/testing/discover_tests.py) | Python module; top-level: CPP_TEST_PREFIX, CPP_TEST_PATH, CPP_TESTS_DIR, REPO_ROOT, COMPILER_TEST_PREFIXES, parse_test_module, discover_tests |
| [`tools/testing/do_target_determination_for_s3.py`](../../../../OSS/pytorch/tools/testing/do_target_determination_for_s3.py) | Python module; top-level: REPO_ROOT, choose_scorer_block, import_results, main |
| [`tools/testing/explicit_ci_jobs.py`](../../../../OSS/pytorch/tools/testing/explicit_ci_jobs.py) | Python module; top-level: REPO_ROOT, WORKFLOWS_DIR, commit_ci |
| [`tools/testing/modulefinder_determinator.py`](../../../../OSS/pytorch/tools/testing/modulefinder_determinator.py) | Python module; top-level: REPO_ROOT, TARGET_DET_LIST, _DEP_MODULES_CACHE, should_run_test, test_impact_of_file, _split_path, log_test_reason |
| [`tools/testing/target_determination/determinator.py`](../../../../OSS/pytorch/tools/testing/target_determination/determinator.py) | Python module; top-level: get_test_prioritizations |
| [`tools/testing/target_determination/gen_artifact.py`](../../../../OSS/pytorch/tools/testing/target_determination/gen_artifact.py) | Python module; top-level: REPO_ROOT, gen_ci_artifact |
| [`tools/testing/target_determination/heuristics/__init__.py`](../../../../OSS/pytorch/tools/testing/target_determination/heuristics/__init__.py) | Python module; top-level: HEURISTICS |
| [`tools/testing/target_determination/heuristics/correlated_with_historical_failures.py`](../../../../OSS/pytorch/tools/testing/target_determination/heuristics/correlated_with_historical_failures.py) | Python module; top-level: CorrelatedWithHistoricalFailures |
| [`tools/testing/target_determination/heuristics/edited_by_pr.py`](../../../../OSS/pytorch/tools/testing/target_determination/heuristics/edited_by_pr.py) | Python module; top-level: ADDITIONAL_MAPPINGS, EditedByPR, _get_modified_tests |
| [`tools/testing/target_determination/heuristics/filepath.py`](../../../../OSS/pytorch/tools/testing/target_determination/heuristics/filepath.py) | Python module; top-level: REPO_ROOT, keyword_synonyms, custom_matchers, is_valid_keyword, get_keywords, sanitize_name, file_matches_keyword |
| [`tools/testing/target_determination/heuristics/historical_class_failure_correlation.py`](../../../../OSS/pytorch/tools/testing/target_determination/heuristics/historical_class_failure_correlation.py) | Python module; top-level: HistoricalClassFailurCorrelation, _get_historical_test_class_correlations, _get_ratings_for_tests, _rank_correlated_tests |
| [`tools/testing/target_determination/heuristics/historical_edited_files.py`](../../../../OSS/pytorch/tools/testing/target_determination/heuristics/historical_edited_files.py) | Python module; top-level: HistorialEditedFiles |
| [`tools/testing/target_determination/heuristics/interface.py`](../../../../OSS/pytorch/tools/testing/target_determination/heuristics/interface.py) | Python module; top-level: TestPrioritizations, AggregatedHeuristics, HeuristicInterface |
| [`tools/testing/target_determination/heuristics/llm.py`](../../../../OSS/pytorch/tools/testing/target_determination/heuristics/llm.py) | Python module; top-level: REPO_ROOT, LLM |
| [`tools/testing/target_determination/heuristics/mentioned_in_pr.py`](../../../../OSS/pytorch/tools/testing/target_determination/heuristics/mentioned_in_pr.py) | Python module; top-level: MentionedInPR |
| [`tools/testing/target_determination/heuristics/previously_failed_in_pr.py`](../../../../OSS/pytorch/tools/testing/target_determination/heuristics/previously_failed_in_pr.py) | Python module; top-level: REPO_ROOT, PreviouslyFailedInPR, get_previous_failures, _parse_prev_failing_test_files, gen_additional_test_failures_file, read_additional_test_failures_file |
| [`tools/testing/target_determination/heuristics/profiling.py`](../../../../OSS/pytorch/tools/testing/target_determination/heuristics/profiling.py) | Python module; top-level: Profiling |
| [`tools/testing/target_determination/heuristics/public_bindings.py`](../../../../OSS/pytorch/tools/testing/target_determination/heuristics/public_bindings.py) | Python module; top-level: PublicBindings |
| [`tools/testing/target_determination/heuristics/utils.py`](../../../../OSS/pytorch/tools/testing/target_determination/heuristics/utils.py) | Python module; top-level: REPO_ROOT, _github_api_json, _git_merge_base, _git_head, _get_pr_info, _get_pr_merge_base, _query_changed_files_from_github |
| [`tools/testing/target_determination/scorer.py`](../../../../OSS/pytorch/tools/testing/target_determination/scorer.py) | Python module; top-level: REPO_ROOT, TD_RESULTS_PATH, MAX_REASON_CHARS, MUST_RUN_HEURISTICS, TRIAL_HEURISTICS, MAX_MODEL_AGE_DAYS, BUDGET_STALE_DAYS; The TD scorer at runtime: the TD job's `scorer` block in td_… |
| [`tools/testing/target_determination/scorer_model.py`](../../../../OSS/pytorch/tools/testing/target_determination/scorer_model.py) | Python module; top-level: MAX_MODEL_BYTES, MAX_NAME_CHARS, MAX_HEURISTICS, MAX_BUILD_ENVS, MAX_TEST_CONFIGS, MAX_RISK_FEATURES, MAX_BREAKPOINTS; The TD scorer model file: validation, evaluation and the test bud… |
| [`tools/testing/target_determination/scorer_paths.py`](../../../../OSS/pytorch/tools/testing/target_determination/scorer_paths.py) | Python module; top-level: MAX_CHANGED_FILES, BUILD_DIRS, BUILD_FILES, BUILD_BASENAMES, BUILD_BASENAME_PREFIXES, BUILD_SUFFIXES, is_build_path; Which changed paths are build, dependency or test-infrastructure pa… |
| [`tools/testing/test_run.py`](../../../../OSS/pytorch/tools/testing/test_run.py) | Python module; top-level: TestRun, ShardedTest |
| [`tools/testing/test_selections.py`](../../../../OSS/pytorch/tools/testing/test_selections.py) | Python module; top-level: REPO_ROOT, IS_MEM_LEAK_CHECK, BUILD_ENVIRONMENT, IS_ROCM, NUM_PROCS, NUM_PROCS_FOR_SHARDING_CALC, THRESHOLD |
| [`tools/testing/update_slow_tests.py`](../../../../OSS/pytorch/tools/testing/update_slow_tests.py) | Python module; top-level: REPO_ROOT, QUERY, UPDATEBOT_TOKEN, PYTORCHBOT_TOKEN, git_api, make_pr, approve_pr |
| [`tools/testing/upload_artifacts.py`](../../../../OSS/pytorch/tools/testing/upload_artifacts.py) | Python module; top-level: REPO_ROOT, LAST_UPDATED, LOG_BUCKET_PREFIX, get_s3_resource, zip_artifact, concated_logs, upload_to_s3_artifacts |
| [`tools/torchtlx/README.md`](../../../../OSS/pytorch/tools/torchtlx/README.md) | Documentation: torchTLX bring-up; Compile caches; Why `doctor` exists; FBTriton &gt;= 3.8 is required; opening: This fork drives Inductor with [FBTriton](https://github.com/facebookexperimental/triton) instead … |
| [`tools/torchtlx/_probe.py`](../../../../OSS/pytorch/tools/torchtlx/_probe.py) | Python module; top-level: TLX_REGISTRY, TRITON_DISTRIBUTIONS, main; Report the active torch/Triton environment as JSON, for dev.py. |
| [`tools/torchtlx/dev.py`](../../../../OSS/pytorch/tools/torchtlx/dev.py) | Python module; top-level: REPO_ROOT, TRITON_DISTRIBUTIONS, TLX_REGISTRY, FBTRITON_MIN_VERSION, TLX_TEST_PATTERNS, run, uv_bin; TorchTLX dev helper: swap the Triton provider and run the checks against it. |
| [`tools/torchtlx/sanity.py`](../../../../OSS/pytorch/tools/torchtlx/sanity.py) | Python module; top-level: _check, _eager, _pointwise, _reduction, _backward, main; Fast plumbing check: torch.compile -&gt; Inductor -&gt; Triton -&gt; GPU. |
| [`tools/vendoring/quack/flex_gemm_patches/0001-semantic-tensorssa-frontend.patch`](../../../../OSS/pytorch/tools/vendoring/quack/flex_gemm_patches/0001-semantic-tensorssa-frontend.patch) | .patch text/data; first record: diff --git a/quack/autotuner.py b/quack/autotuner.py |
| [`tools/vendoring/quack/flex_gemm_patches/0002-grouped-local-reduction-sinks.patch`](../../../../OSS/pytorch/tools/vendoring/quack/flex_gemm_patches/0002-grouped-local-reduction-sinks.patch) | .patch text/data; first record: diff --git a/quack/epilogue/frontend.py b/quack/epilogue/frontend.py |
| [`tools/vendoring/quack/flex_gemm_patches/0003-caller-owned-grouped-layouts.patch`](../../../../OSS/pytorch/tools/vendoring/quack/flex_gemm_patches/0003-caller-owned-grouped-layouts.patch) | .patch text/data; first record: diff --git a/quack/epilogue/frontend.py b/quack/epilogue/frontend.py |
| [`tools/vendoring/quack/flex_gemm_patches/0004-cutlass-constexpr-converter.patch`](../../../../OSS/pytorch/tools/vendoring/quack/flex_gemm_patches/0004-cutlass-constexpr-converter.patch) | .patch text/data; first record: diff --git a/quack/cute_dsl_utils.py b/quack/cute_dsl_utils.py |
| [`tools/vendoring/quack/flex_gemm_patches/0007-nested-fragment-tensorssa-composition.patch`](../../../../OSS/pytorch/tools/vendoring/quack/flex_gemm_patches/0007-nested-fragment-tensorssa-composition.patch) | .patch text/data; first record: diff --git a/quack/epilogue/ops.py b/quack/epilogue/ops.py |
| [`tools/vendoring/quack/flex_gemm_patches/0008-plain-varlen-k-epimod.patch`](../../../../OSS/pytorch/tools/vendoring/quack/flex_gemm_patches/0008-plain-varlen-k-epimod.patch) | .patch text/data; first record: diff --git a/quack/epilogue/frontend.py b/quack/epilogue/frontend.py |
| [`tools/vendoring/quack/flex_gemm_patches/0009-sm100-m64-configs.patch`](../../../../OSS/pytorch/tools/vendoring/quack/flex_gemm_patches/0009-sm100-m64-configs.patch) | .patch text/data; first record: diff --git a/quack/gemm_config.py b/quack/gemm_config.py |
| [`tools/vendoring/quack/flex_gemm_patches/0010-explicit-constexpr-if.patch`](../../../../OSS/pytorch/tools/vendoring/quack/flex_gemm_patches/0010-explicit-constexpr-if.patch) | .patch text/data; first record: diff --git a/quack/copy_utils.py b/quack/copy_utils.py |
| [`tools/vendoring/quack/flex_gemm_patches/0011-sm110-configs.patch`](../../../../OSS/pytorch/tools/vendoring/quack/flex_gemm_patches/0011-sm110-configs.patch) | .patch text/data; first record: diff --git a/quack/gemm_config.py b/quack/gemm_config.py |
| [`tools/vendoring/quack/flex_gemm_patches/series`](../../../../OSS/pytorch/tools/vendoring/quack/flex_gemm_patches/series) | extensionless text/data; first record: 0001-semantic-tensorssa-frontend.patch |
| [`tools/vendoring/quack/vendor.sh`](../../../../OSS/pytorch/tools/vendoring/quack/vendor.sh) | .sh text/data; first record: set -euo pipefail |

</details>
