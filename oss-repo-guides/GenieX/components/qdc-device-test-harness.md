# Qdc Device Test Harness

**Repository:** GenieX · **Pinned revision:** [`cbc93b313d6524b056d67975b8cc9f1f9977727b`](https://github.com/qualcomm/GenieX/tree/cbc93b313d6524b056d67975b8cc9f1f9977727b) · **Tracked files in this component:** 7

## Responsibility and boundaries

Qdc Device Test Harness groups a set of related repository files. Read the assigned paths as one subsystem: identify shared inputs, state ownership, outputs, and the neighboring component that consumes each result.

This page owns the files listed below and follows their contracts with adjacent components. Keep three questions in view: who creates the inputs, which state this component owns, and which output/error contract crosses its boundary. The repo-wide traversal and architecture are in the [GenieX README](../README.md); this component page explains its assigned files individually.

## Traversal

1. Start at [`tests/qdc/android/android_deploy.py:L31-L51`](../../../../OSS/GenieX/tests/qdc/android/android_deploy.py#L31-L51) and identify public types, entry functions, and initialization assumptions.
2. Follow declarations and headings from the file map to their callers and consumers. Separate API shape from implementation details.
3. Pair source files with the closest test and build target; pair docs/config/assets with the page, package, or CI job that consumes them.
4. Record error behavior, resource ownership, platform assumptions, and which neighboring component takes over next.

## File-by-file guide

The notes below are extracted from tracked source declarations and document headings at this commit. Read the complete file and trace its callers; this index is a starting point, not a substitute for understanding the implementation.

| Tracked file | Declarations, headings, or role |
|---|---|
| [`tests/qdc/android/android_deploy.py:L31-L51`](../../../../OSS/GenieX/tests/qdc/android/android_deploy.py#L31-L51) | Declarations: def adb (L33); def adb_shell (L50); def _ar_members (L71); def fetch_termux_usr (L83) — Fetch Termux aarch64 debs and lay their usr/ tree at `dest`.; def _push_tree (L115); def _device_py_site (L134); … 3 more |
| [`tests/qdc/android/conftest.py:L25-L45`](../../../../OSS/GenieX/tests/qdc/android/conftest.py#L25-L45) | Declarations: def _adb (L27); def _prepare_device_for_appium (L31); def _options (L44); def driver (L56); def pytest_sessionfinish (L61) |
| [`tests/qdc/android/requirements.txt:L1-L3`](../../../../OSS/GenieX/tests/qdc/android/requirements.txt#L1-L3) | .txt file, 3 lines; inspect its callers and package contract. |
| [`tests/qdc/android/test_run_device.py:L26-L46`](../../../../OSS/GenieX/tests/qdc/android/test_run_device.py#L26-L46) | Declarations: def _collect (L28); def test_run_device (L37) |
| [`tests/qdc/linux/run_pytest.sh:L1-L19`](../../../../OSS/GenieX/tests/qdc/linux/run_pytest.sh#L1-L19) | Build/config artifact; begins: #!/bin/bash; # Copyright 2024-2026 Qualcomm Technologies, Inc. and/or its subsidiaries. |
| [`tests/qdc/run_qdc_pytest.py:L53-L73`](../../../../OSS/GenieX/tests/qdc/run_qdc_pytest.py#L53-L73) | Declarations: def _stage_common (L55); def _build_windows_artifact (L64); def _build_linux_artifact (L75); def _build_android_artifact (L86); def _failure_bodies (L137); def _rows_from_stdout (L155); … 9 more |
| [`tests/qdc/windows/run_pytest.ps1:L1-L19`](../../../../OSS/GenieX/tests/qdc/windows/run_pytest.ps1#L1-L19) | Build/config artifact; begins: # Copyright 2024-2026 Qualcomm Technologies, Inc. and/or its subsidiaries.; # SPDX-License-Identifier: BSD-3-C |

## Study questions

- What is the component's stable input and output? Which values are borrowed, copied, allocated, or persisted?
- Which file owns the main decision, and which files only translate or execute it?
- What happens for invalid input, missing runtime/dependency, cancellation, and partial failure?
- Which tests or docs define the behavior that a contribution must preserve?

**Read ledger:** every row is assigned from `git ls-files` at `cbc93b313d6524b056d67975b8cc9f1f9977727b`. Check a path off only after reading the whole file and explaining its role; generated, binary, vendored, and fixture files require provenance-aware review.
