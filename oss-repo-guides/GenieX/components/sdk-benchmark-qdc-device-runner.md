# Sdk Benchmark Qdc Device Runner

**Repository:** GenieX · **Pinned revision:** [`cbc93b313d6524b056d67975b8cc9f1f9977727b`](https://github.com/qualcomm/GenieX/tree/cbc93b313d6524b056d67975b8cc9f1f9977727b) · **Tracked files in this component:** 11

## Responsibility and boundaries

Sdk Benchmark Qdc Device Runner groups a set of related repository files. Read the assigned paths as one subsystem: identify shared inputs, state ownership, outputs, and the neighboring component that consumes each result.

This page owns the files listed below and follows their contracts with adjacent components. Keep three questions in view: who creates the inputs, which state this component owns, and which output/error contract crosses its boundary. The repo-wide traversal and architecture are in the [GenieX README](../README.md); this component page explains its assigned files individually.

## Traversal

1. Start at [`sdk/benchmark/qdc/_qdc.py:L54-L74`](../../../../OSS/GenieX/sdk/benchmark/qdc/_qdc.py#L54-L74) and identify public types, entry functions, and initialization assumptions.
2. Follow declarations and headings from the file map to their callers and consumers. Separate API shape from implementation details.
3. Pair source files with the closest test and build target; pair docs/config/assets with the page, package, or CI job that consumes them.
4. Record error behavior, resource ownership, platform assumptions, and which neighboring component takes over next.

## File-by-file guide

The notes below are extracted from tracked source declarations and document headings at this commit. Read the complete file and trace its callers; this index is a starting point, not a substitute for understanding the implementation.

| Tracked file | Declarations, headings, or role |
|---|---|
| [`sdk/benchmark/qdc/_qdc.py:L54-L74`](../../../../OSS/GenieX/sdk/benchmark/qdc/_qdc.py#L54-L74) | Declarations: def _is_quota_error (L56); def _is_transient_error (L72); def _call_with_retry (L78); def make_client (L98); def resolve_target (L107); def _wait_for_job (L114); … 4 more |
| [`sdk/benchmark/qdc/bench-models.json:L1-L19`](../../../../OSS/GenieX/sdk/benchmark/qdc/bench-models.json#L1-L19) | Build/config artifact; begins: [; {"model": "ggml-org/Qwen3-0.6B-GGUF:Q4_0", "compute": ["cpu", "npu", "gpu"]}, |
| [`sdk/benchmark/qdc/linux/run_linux.sh:L1-L19`](../../../../OSS/GenieX/sdk/benchmark/qdc/linux/run_linux.sh#L1-L19) | Build/config artifact; begins: #!/bin/bash; # Copyright 2024-2026 Qualcomm Technologies, Inc. and/or its subsidiaries. |
| [`sdk/benchmark/qdc/prompts/accuracy_prompts.txt:L1-L19`](../../../../OSS/GenieX/sdk/benchmark/qdc/prompts/accuracy_prompts.txt#L1-L19) | .txt file, 199 lines; inspect its callers and package contract. |
| [`sdk/benchmark/qdc/prompts/grade-rules.md:L1-L19`](../../../../OSS/GenieX/sdk/benchmark/qdc/prompts/grade-rules.md#L1-L19) | Sections: read front matter, examples, and links |
| [`sdk/benchmark/qdc/run_qdc_jobs.py:L67-L87`](../../../../OSS/GenieX/sdk/benchmark/qdc/run_qdc_jobs.py#L67-L87) | Declarations: def platform_for (L69); def entry_slug (L79) — File- and artifact-safe name for an entry; prefixes its cell ids.; def _csv (L85); def plan (L89) — Resolve the workflow inputs into (device, entry) jobs.; def write_plan (L154); def model_rows (L167) — The pipe-delimited row the device-side run scripts consume. Schema:; … 38 more |
| [`sdk/benchmark/qdc/tests/conftest.py:L13-L25`](../../../../OSS/GenieX/sdk/benchmark/qdc/tests/conftest.py#L13-L25) | Declarations: def driver (L15); def pytest_sessionfinish (L21) |
| [`sdk/benchmark/qdc/tests/requirements.txt:L1-L3`](../../../../OSS/GenieX/sdk/benchmark/qdc/tests/requirements.txt#L1-L3) | .txt file, 3 lines; inspect its callers and package contract. |
| [`sdk/benchmark/qdc/tests/test_bench.py:L50-L70`](../../../../OSS/GenieX/sdk/benchmark/qdc/tests/test_bench.py#L50-L70) | Declarations: def stage_device (L52) — Push the bundle and inputs; return the chipset slug and matrix rows.; def push_tsv (L64); def cell_rows (L70) — Matrix TSV lines for one ctx. The plugin and columns 5/6; def test_bench (L85); def test_accuracy (L111) |
| [`sdk/benchmark/qdc/tests/utils.py:L32-L52`](../../../../OSS/GenieX/sdk/benchmark/qdc/tests/utils.py#L32-L52) | Declarations: def run_adb_command (L34) — Run a command on-device via ``adb shell`` with an exit-code sentinel.; def push_bundle_if_needed (L59) — Push pkg-geniex to the device once, making bin/ executable.; def write_qdc_log (L74) — Push content to /data/local/tmp/QDC_logs/<filename> for QDC collection |
| [`sdk/benchmark/qdc/windows/run_windows.ps1:L1-L19`](../../../../OSS/GenieX/sdk/benchmark/qdc/windows/run_windows.ps1#L1-L19) | Build/config artifact; begins: # Copyright 2024-2026 Qualcomm Technologies, Inc. and/or its subsidiaries.; # SPDX-License-Identifier: BSD-3-C |

## Study questions

- What is the component's stable input and output? Which values are borrowed, copied, allocated, or persisted?
- Which file owns the main decision, and which files only translate or execute it?
- What happens for invalid input, missing runtime/dependency, cancellation, and partial failure?
- Which tests or docs define the behavior that a contribution must preserve?

**Read ledger:** every row is assigned from `git ls-files` at `cbc93b313d6524b056d67975b8cc9f1f9977727b`. Check a path off only after reading the whole file and explaining its role; generated, binary, vendored, and fixture files require provenance-aware review.
