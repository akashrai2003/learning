# scripts: ci monitor

**Scope:** scripts/ci_monitor · **Tracked files:** 7 · **Revision:** 0d311f2508d8

Build, CI, release and repository maintenance workflows encode project assumptions. Trace inputs, environment and generated outputs before changing them.

## How the files collaborate

Trace the trigger or command entry, environment variables/secrets, called scripts and generated artifacts. CI configuration is executable control flow: permissions, matrix expansion, conditional skips and failure propagation determine which code is validated.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 7 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [scripts/ci_monitor/README.md :L1-L25](../../../../OSS/sglang/scripts/ci_monitor/README.md#L1-L25) | .md | Headings: SGLang CI failure monitoring; Tools; Installation; Usage; Failures Analyzer |
| [scripts/ci_monitor/ci_auto_bisect.py :L79-L103](../../../../OSS/sglang/scripts/ci_monitor/ci_auto_bisect.py#L79-L103) | .py | doc: SGLang CI Auto Bisect defines: FailureTarget, BisectionContext, BisectionResult, _gh_headers, _gh_get, _gh_get_all_pages, fetch_scheduled_runs, fetch_jobs_for_run … |
| [scripts/ci_monitor/ci_failures_analysis.py :L30-L54](../../../../OSS/sglang/scripts/ci_monitor/ci_failures_analysis.py#L30-L54) | .py | doc: SGLang CI Consecutive Failures Analyzer defines: _filter_legacy_amd_job_rows, SGLangFailuresAnalyzer, main |
| [scripts/ci_monitor/ci_failures_analysis_diffusion_npu.py :L41-L65](../../../../OSS/sglang/scripts/ci_monitor/ci_failures_analysis_diffusion_npu.py#L41-L65) | .py | doc: NPU diffusion CI artifact analysis. defines: NpuDiffusionFailuresAnalyzer, main |
| [scripts/ci_monitor/fixtures/xpu_diffusion_pytest_job.txt :L1-L25](../../../../OSS/sglang/scripts/ci_monitor/fixtures/xpu_diffusion_pytest_job.txt#L1-L25) | .txt | .txt file; use component purpose and neighboring imports/build rules/tests to assign exact role. |
| [scripts/ci_monitor/lark_notify.py :L48-L72](../../../../OSS/sglang/scripts/ci_monitor/lark_notify.py#L48-L72) | .py | doc: Post CUDA CI health cards to a Lark group via an incoming webhook. defines: GitHub, md, grey, kv_columns, button, chart, build_card, post_card … |
| [scripts/ci_monitor/test_ci_auto_bisect.py :L26-L50](../../../../OSS/sglang/scripts/ci_monitor/test_ci_auto_bisect.py#L26-L50) | .py | doc: Unit tests for ci_auto_bisect log parsing (no GitHub or Claude API calls). defines: _read_fixture, TestPytestSummary, TestPytestErrorSignature, TestFailureTargetLabel |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
