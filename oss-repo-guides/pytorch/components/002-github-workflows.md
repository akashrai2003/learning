# Component 002: .github / workflows

> **Pinned snapshot:** [`ec57b6910b07`](https://github.com/pytorch/pytorch/tree/ec57b6910b07c180a33fc6ad614effe5e9772ffd) · **Assigned tracked files:** 161 · **Common types:** `.yml` 160, `.md` 1

## Responsibility and collaboration

This repository family supports PyTorch development, packaging or platform integration. Its role is defined by file-level hints and callers that include or execute it.

**Exact scope:** `.github/workflows`. Each path in the ledger is assigned to this guide exactly once.



## Subsystem flow and neighboring code

**GitHub automation:** For an automation change, trace the event trigger in the workflow or issue template, then follow its reusable action, script, environment inputs and artifact/status outputs. The workflow is the orchestrator; composite actions/scripts own reusable mechanics. Review permissions, checkout/ref selection, secrets, caches and failure propagation at each boundary.

**Scope-specific walk:** These files are workflow orchestrators. Follow `on`/`workflow_call` triggers, job dependencies, permissions, matrix inputs and called actions; then open the action/script that owns each step. Component 001 contains reusable actions and templates referenced by those workflows.

Use the exact-scope list and role hints below to map its owned files; confirm call edges in the source because directory co-location alone does not establish a runtime dependency. Neighboring routes: [001](../components/001-github-direct-files-issue-template-actions-auto-pr-triage-more.md) and the matching phase in [repo traversal Phase 0](../README.md#phase-0). These links connect the scope to the generator/runtime/test boundaries; they are not inferred ownership claims.

**Line anchors to open first:**

- [`.github/workflows/REVIEW.md` — viable/strict CI Job Placement](<../../../../OSS/pytorch/.github/workflows/REVIEW.md#L1>) · [pinned upstream](https://github.com/pytorch/pytorch/blob/ec57b6910b07c180a33fc6ad614effe5e9772ffd/.github/workflows/REVIEW.md#L1)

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
| [`.github/workflows/REVIEW.md`](../../../../OSS/pytorch/.github/workflows/REVIEW.md) | Documentation: viable/strict CI Job Placement; opening: `pull.yml` and `trunk.yml` gate every PR merge and the progression of `viable/strict` (the stable branch), so slow or fl… |
| [`.github/workflows/_binary-build-flash-attention-wheel-linux.yml`](../../../../OSS/pytorch/.github/workflows/_binary-build-flash-attention-wheel-linux.yml) | YML data/config; leading keys: name, on, workflow_dispatch, inputs, test, description, required, default |
| [`.github/workflows/_binary-build-flash-attention-wheel-windows.yml`](../../../../OSS/pytorch/.github/workflows/_binary-build-flash-attention-wheel-windows.yml) | YML data/config; leading keys: name, on, workflow_dispatch, inputs, test, description, required, default |
| [`.github/workflows/_binary-build-linux.yml`](../../../../OSS/pytorch/.github/workflows/_binary-build-linux.yml) | YML data/config; leading keys: name, on, workflow_call, inputs, build_name, required, type, build_environment |
| [`.github/workflows/_binary-test-linux.yml`](../../../../OSS/pytorch/.github/workflows/_binary-test-linux.yml) | YML data/config; leading keys: name, on, workflow_call, inputs, build_name, required, type, build_environment |
| [`.github/workflows/_binary-test-macos.yml`](../../../../OSS/pytorch/.github/workflows/_binary-test-macos.yml) | YML data/config; leading keys: name, on, workflow_call, inputs, build_name, required, type, description |
| [`.github/workflows/_binary-test-rocm-linux.yml`](../../../../OSS/pytorch/.github/workflows/_binary-test-rocm-linux.yml) | YML data/config; leading keys: name, on, workflow_call, inputs, build_name, required, type, PYTORCH_ROOT |
| [`.github/workflows/_binary-test-xpu-linux.yml`](../../../../OSS/pytorch/.github/workflows/_binary-test-xpu-linux.yml) | YML data/config; leading keys: name, on, workflow_call, inputs, build_name, required, type, PYTORCH_ROOT |
| [`.github/workflows/_binary-upload-flash-attention-wheel.yml`](../../../../OSS/pytorch/.github/workflows/_binary-upload-flash-attention-wheel.yml) | YML data/config; leading keys: name, on, workflow_dispatch, inputs, linux_run_id, description, required, type |
| [`.github/workflows/_binary-upload.yml`](../../../../OSS/pytorch/.github/workflows/_binary-upload.yml) | YML data/config; leading keys: name, on, workflow_call, inputs, build_name, required, type, description |
| [`.github/workflows/_build-triton-wheel-linux.yml`](../../../../OSS/pytorch/.github/workflows/_build-triton-wheel-linux.yml) | YML data/config; leading keys: name, on, workflow_call, inputs, device, required, type, runs_on |
| [`.github/workflows/_build-triton-wheel-windows.yml`](../../../../OSS/pytorch/.github/workflows/_build-triton-wheel-windows.yml) | YML data/config; leading keys: name, on, workflow_call, inputs, device, required, type, jobs |
| [`.github/workflows/_check-ci.yml`](../../../../OSS/pytorch/.github/workflows/_check-ci.yml) | YML data/config; leading keys: name, on, workflow_call, jobs, check-ci, if, runs-on, steps |
| [`.github/workflows/_docs.yml`](../../../../OSS/pytorch/.github/workflows/_docs.yml) | YML data/config; leading keys: name, on, workflow_call, inputs, build-environment, required, type, description |
| [`.github/workflows/_dynamo-unittest-python.yml`](../../../../OSS/pytorch/.github/workflows/_dynamo-unittest-python.yml) | YML data/config; leading keys: name, on, workflow_call, inputs, python-version, required, type, runner |
| [`.github/workflows/_get-changed-files.yml`](../../../../OSS/pytorch/.github/workflows/_get-changed-files.yml) | YML data/config; leading keys: name, on, workflow_call, inputs, all_files, description, required, type |
| [`.github/workflows/_link_check.yml`](../../../../OSS/pytorch/.github/workflows/_link_check.yml) | YML data/config; leading keys: on, workflow_call, inputs, runner, type, required, docker-image, ref |
| [`.github/workflows/_lint.yml`](../../../../OSS/pytorch/.github/workflows/_lint.yml) | YML data/config; leading keys: name, on, workflow_call, inputs, runner, required, type, description |
| [`.github/workflows/_linux-build.yml`](../../../../OSS/pytorch/.github/workflows/_linux-build.yml) | YML data/config; leading keys: name, on, workflow_call, inputs, build-environment, required, type, description |
| [`.github/workflows/_linux-test-stable-fa3.yml`](../../../../OSS/pytorch/.github/workflows/_linux-test-stable-fa3.yml) | YML data/config; leading keys: name, on, workflow_call, inputs, build-environment, required, type, description |
| [`.github/workflows/_linux-test.yml`](../../../../OSS/pytorch/.github/workflows/_linux-test.yml) | YML data/config; leading keys: name, on, workflow_call, inputs, build-environment, required, type, description |
| [`.github/workflows/_mac-build.yml`](../../../../OSS/pytorch/.github/workflows/_mac-build.yml) | YML data/config; leading keys: name, on, workflow_call, inputs, build-environment, required, type, description |
| [`.github/workflows/_mac-test.yml`](../../../../OSS/pytorch/.github/workflows/_mac-test.yml) | YML data/config; leading keys: name, on, workflow_call, inputs, build-environment, required, type, description |
| [`.github/workflows/_rocm-test-no-dind.yml`](../../../../OSS/pytorch/.github/workflows/_rocm-test-no-dind.yml) | YML data/config; leading keys: name, on, workflow_call, inputs, build-environment, required, type, description |
| [`.github/workflows/_rocm-test.yml`](../../../../OSS/pytorch/.github/workflows/_rocm-test.yml) | YML data/config; leading keys: name, on, workflow_call, inputs, build-environment, required, type, description |
| [`.github/workflows/_runner-determinator.yml`](../../../../OSS/pytorch/.github/workflows/_runner-determinator.yml) | YML data/config; leading keys: name, on, workflow_call, inputs, check_experiments, required, type, description |
| [`.github/workflows/_s390x-build.yml`](../../../../OSS/pytorch/.github/workflows/_s390x-build.yml) | YML data/config; leading keys: name, on, workflow_call, inputs, build-environment, required, type, description |
| [`.github/workflows/_s390x-test.yml`](../../../../OSS/pytorch/.github/workflows/_s390x-test.yml) | YML data/config; leading keys: name, on, workflow_call, inputs, build-environment, required, type, description |
| [`.github/workflows/_select-release-runner.yml`](../../../../OSS/pytorch/.github/workflows/_select-release-runner.yml) | YML data/config; leading keys: name, on, workflow_call, inputs, include-nightly, description, type, default |
| [`.github/workflows/_tpu-test.yml`](../../../../OSS/pytorch/.github/workflows/_tpu-test.yml) | YML data/config; leading keys: name, on, workflow_call, inputs, build-environment, required, type, description |
| [`.github/workflows/_upload-triton-wheel.yml`](../../../../OSS/pytorch/.github/workflows/_upload-triton-wheel.yml) | YML data/config; leading keys: name, on, workflow_call, inputs, artifact_pattern, description, required, type |
| [`.github/workflows/_win-build.yml`](../../../../OSS/pytorch/.github/workflows/_win-build.yml) | YML data/config; leading keys: name, on, workflow_call, inputs, build-environment, required, type, description |
| [`.github/workflows/_win-test.yml`](../../../../OSS/pytorch/.github/workflows/_win-test.yml) | YML data/config; leading keys: name, on, workflow_call, inputs, build-environment, required, type, description |
| [`.github/workflows/_xpu-test.yml`](../../../../OSS/pytorch/.github/workflows/_xpu-test.yml) | YML data/config; leading keys: name, on, workflow_call, inputs, keep-going, required, type, default |
| [`.github/workflows/apply-lint.yml`](../../../../OSS/pytorch/.github/workflows/apply-lint.yml) | YML data/config; leading keys: name, on, repository_dispatch, types, jobs, apply-lint, runs-on, environment |
| [`.github/workflows/assigntome-docathon.yml`](../../../../OSS/pytorch/.github/workflows/assigntome-docathon.yml) | YML data/config; leading keys: name, on, workflow_dispatch, issue_comment, types, jobs, assign, runs-on |
| [`.github/workflows/attention_op_microbenchmark.yml`](../../../../OSS/pytorch/.github/workflows/attention_op_microbenchmark.yml) | YML data/config; leading keys: name, on, push, tags, workflow_dispatch, schedule, cron, concurrency |
| [`.github/workflows/auto-pr-triage.yml`](../../../../OSS/pytorch/.github/workflows/auto-pr-triage.yml) | YML data/config; leading keys: name, on, pull_request_target, types, concurrency, group, cancel-in-progress, env |
| [`.github/workflows/auto_request_review.yml`](../../../../OSS/pytorch/.github/workflows/auto_request_review.yml) | YML data/config; leading keys: name, on, pull_request, types, jobs, auto-request-review, if, permissions |
| [`.github/workflows/b200-cuspy.yml`](../../../../OSS/pytorch/.github/workflows/b200-cuspy.yml) | YML data/config; leading keys: name, on, pull_request, paths, workflow_dispatch, push, tags, concurrency |
| [`.github/workflows/b200-distributed.yml`](../../../../OSS/pytorch/.github/workflows/b200-distributed.yml) | YML data/config; leading keys: name, on, pull_request, paths, workflow_dispatch, push, tags, schedule |
| [`.github/workflows/b200-symm-mem.yml`](../../../../OSS/pytorch/.github/workflows/b200-symm-mem.yml) | YML data/config; leading keys: name, on, pull_request, paths, workflow_dispatch, push, tags, schedule |
| [`.github/workflows/better-benchmark-b200.yml`](../../../../OSS/pytorch/.github/workflows/better-benchmark-b200.yml) | YML data/config; leading keys: name, on, schedule, cron, workflow_dispatch, concurrency, group, cancel-in-progress |
| [`.github/workflows/build-almalinux-images.yml`](../../../../OSS/pytorch/.github/workflows/build-almalinux-images.yml) | YML data/config; leading keys: name, on, workflow_dispatch, push, branches, tags, paths, env |
| [`.github/workflows/build-magma-linux.yml`](../../../../OSS/pytorch/.github/workflows/build-magma-linux.yml) | YML data/config; leading keys: name, on, push, branches, paths, pull_request, defaults, run |
| [`.github/workflows/build-magma-windows.yml`](../../../../OSS/pytorch/.github/workflows/build-magma-windows.yml) | YML data/config; leading keys: name, on, push, branches, paths, pull_request, concurrency, group |
| [`.github/workflows/build-manywheel-images-s390x.yml`](../../../../OSS/pytorch/.github/workflows/build-manywheel-images-s390x.yml) | YML data/config; leading keys: name, on, workflow_dispatch, pull_request, paths, push, tags, env |
| [`.github/workflows/build-manywheel-images.yml`](../../../../OSS/pytorch/.github/workflows/build-manywheel-images.yml) | YML data/config; leading keys: name, on, workflow_dispatch, push, branches, tags, paths, env |
| [`.github/workflows/build-triton-wheel.yml`](../../../../OSS/pytorch/.github/workflows/build-triton-wheel.yml) | YML data/config; leading keys: name, on, push, branches, tags, paths, workflow_dispatch, pull_request |
| [`.github/workflows/build-vllm-wheel.yml`](../../../../OSS/pytorch/.github/workflows/build-vllm-wheel.yml) | YML data/config; leading keys: name, on, push, branches, paths, workflow_dispatch, pull_request, schedule |
| [`.github/workflows/check_mergeability_ghstack.yml`](../../../../OSS/pytorch/.github/workflows/check_mergeability_ghstack.yml) | YML data/config; leading keys: name, on, pull_request, types, branches-ignore, jobs, ghstack-mergeability-check, if |
| [`.github/workflows/cherry-pick.yml`](../../../../OSS/pytorch/.github/workflows/cherry-pick.yml) | YML data/config; leading keys: name, on, repository_dispatch, types, jobs, cherry-pick, runs-on, environment |
| [`.github/workflows/claude-autorevert-advisor.yml`](../../../../OSS/pytorch/.github/workflows/claude-autorevert-advisor.yml) | YML data/config; leading keys: name, on, workflow_dispatch, inputs, suspect_commit, description, required, type |
| [`.github/workflows/claude-code.yml`](../../../../OSS/pytorch/.github/workflows/claude-code.yml) | YML data/config; leading keys: name, on, issue_comment, types, issues, jobs, claude-code, uses |
| [`.github/workflows/close-nonexistent-disable-issues.yml`](../../../../OSS/pytorch/.github/workflows/close-nonexistent-disable-issues.yml) | YML data/config; leading keys: name, on, schedule, cron, jobs, close-nonexistent-disable-issues, environment, permissions |
| [`.github/workflows/cpp-faketensor-weekly.yml`](../../../../OSS/pytorch/.github/workflows/cpp-faketensor-weekly.yml) | YML data/config; leading keys: name, on, schedule, cron, push, tags, workflow_dispatch, concurrency |
| [`.github/workflows/create_release.yml`](../../../../OSS/pytorch/.github/workflows/create_release.yml) | YML data/config; leading keys: name, on, push, branches, tags, release, types, pull_request |
| [`.github/workflows/delete_old_branches.yml`](../../../../OSS/pytorch/.github/workflows/delete_old_branches.yml) | YML data/config; leading keys: name, on, schedule, cron, workflow_dispatch, concurrency, group, cancel-in-progress |
| [`.github/workflows/docker-builds.yml`](../../../../OSS/pytorch/.github/workflows/docker-builds.yml) | YML data/config; leading keys: name, on, workflow_dispatch, push, branches, tags, paths, schedule |
| [`.github/workflows/docker-cache-rocm.yml`](../../../../OSS/pytorch/.github/workflows/docker-cache-rocm.yml) | YML data/config; leading keys: name, on, workflow_run, workflows, branches, types, workflow_dispatch, inputs |
| [`.github/workflows/docker-release.yml`](../../../../OSS/pytorch/.github/workflows/docker-release.yml) | YML data/config; leading keys: name, on, workflow_dispatch, pull_request, paths, push, branches, tags |
| [`.github/workflows/docs-build.yml`](../../../../OSS/pytorch/.github/workflows/docs-build.yml) | YML data/config; leading keys: name, on, pull_request, branches-ignore, push, branches, tags, workflow_dispatch |
| [`.github/workflows/dtensor.yml`](../../../../OSS/pytorch/.github/workflows/dtensor.yml) | YML data/config; leading keys: name, on, push, tags, workflow_call, pull_request, paths, concurrency |
| [`.github/workflows/dynamo-unittest.yml`](../../../../OSS/pytorch/.github/workflows/dynamo-unittest.yml) | YML data/config; leading keys: name, on, workflow_call, pull_request, paths, concurrency, group, cancel-in-progress |
| [`.github/workflows/experimental-unstable.yml`](../../../../OSS/pytorch/.github/workflows/experimental-unstable.yml) | YML data/config; leading keys: name, on, pull_request, paths, concurrency, group, cancel-in-progress, permissions |
| [`.github/workflows/generated-linux-aarch64-binary-manywheel-nightly.yml`](../../../../OSS/pytorch/.github/workflows/generated-linux-aarch64-binary-manywheel-nightly.yml) | YML data/config; leading keys: name, on, push, branches, tags, workflow_dispatch, permissions, id-token |
| [`.github/workflows/generated-linux-binary-manywheel-nightly.yml`](../../../../OSS/pytorch/.github/workflows/generated-linux-binary-manywheel-nightly.yml) | YML data/config; leading keys: name, on, push, branches, tags, workflow_dispatch, permissions, id-token |
| [`.github/workflows/generated-linux-s390x-binary-manywheel-nightly.yml`](../../../../OSS/pytorch/.github/workflows/generated-linux-s390x-binary-manywheel-nightly.yml) | YML data/config; leading keys: name, on, push, branches, tags, workflow_dispatch, permissions, id-token |
| [`.github/workflows/generated-macos-arm64-binary-wheel-nightly.yml`](../../../../OSS/pytorch/.github/workflows/generated-macos-arm64-binary-wheel-nightly.yml) | YML data/config; leading keys: name, on, push, branches, tags, workflow_dispatch, env, ALPINE_IMAGE |
| [`.github/workflows/generated-windows-arm64-binary-wheel-nightly.yml`](../../../../OSS/pytorch/.github/workflows/generated-windows-arm64-binary-wheel-nightly.yml) | YML data/config; leading keys: name, on, push, branches, tags, workflow_dispatch, env, ALPINE_IMAGE |
| [`.github/workflows/generated-windows-binary-wheel-nightly.yml`](../../../../OSS/pytorch/.github/workflows/generated-windows-binary-wheel-nightly.yml) | YML data/config; leading keys: name, on, push, branches, tags, workflow_dispatch, env, ALPINE_IMAGE |
| [`.github/workflows/h100-cutlass-backend.yml`](../../../../OSS/pytorch/.github/workflows/h100-cutlass-backend.yml) | YML data/config; leading keys: name, on, pull_request, paths, workflow_dispatch, schedule, cron, push |
| [`.github/workflows/h100-distributed.yml`](../../../../OSS/pytorch/.github/workflows/h100-distributed.yml) | YML data/config; leading keys: name, on, pull_request, paths, workflow_dispatch, push, tags, schedule |
| [`.github/workflows/h100-symm-mem.yml`](../../../../OSS/pytorch/.github/workflows/h100-symm-mem.yml) | YML data/config; leading keys: name, on, pull_request, paths, workflow_dispatch, push, tags, schedule |
| [`.github/workflows/hardened-pr-review-run.yml`](../../../../OSS/pytorch/.github/workflows/hardened-pr-review-run.yml) | YML data/config; leading keys: name, on, workflow_run, workflows, types, permissions, env, REVIEW_ROLE |
| [`.github/workflows/hardened-pr-review.yml`](../../../../OSS/pytorch/.github/workflows/hardened-pr-review.yml) | YML data/config; leading keys: name, on, pull_request_target, types, permissions, env, REVIEW_LABEL, OPT_OUT_LABEL |
| [`.github/workflows/inductor-micro-benchmark-x86.yml`](../../../../OSS/pytorch/.github/workflows/inductor-micro-benchmark-x86.yml) | YML data/config; leading keys: name, on, schedule, cron, push, tags, workflow_dispatch, concurrency |
| [`.github/workflows/inductor-micro-benchmark.yml`](../../../../OSS/pytorch/.github/workflows/inductor-micro-benchmark.yml) | YML data/config; leading keys: name, on, schedule, cron, push, tags, workflow_dispatch, concurrency |
| [`.github/workflows/inductor-nightly.yml`](../../../../OSS/pytorch/.github/workflows/inductor-nightly.yml) | YML data/config; leading keys: name, on, pull_request, paths, workflow_dispatch, schedule, cron, concurrency |
| [`.github/workflows/inductor-pallas.yml`](../../../../OSS/pytorch/.github/workflows/inductor-pallas.yml) | YML data/config; leading keys: name, on, push, branches, tags, workflow_dispatch, concurrency, group |
| [`.github/workflows/inductor-perf-compare.yml`](../../../../OSS/pytorch/.github/workflows/inductor-perf-compare.yml) | YML data/config; leading keys: name, on, push, tags, workflow_dispatch, concurrency, group, cancel-in-progress |
| [`.github/workflows/inductor-perf-test-b200.yml`](../../../../OSS/pytorch/.github/workflows/inductor-perf-test-b200.yml) | YML data/config; leading keys: name, on, schedule, cron, workflow_dispatch, inputs, training, description |
| [`.github/workflows/inductor-perf-test-nightly-aarch64.yml`](../../../../OSS/pytorch/.github/workflows/inductor-perf-test-nightly-aarch64.yml) | YML data/config; leading keys: name, on, schedule, cron, workflow_dispatch, inputs, runner, description |
| [`.github/workflows/inductor-perf-test-nightly-h100.yml`](../../../../OSS/pytorch/.github/workflows/inductor-perf-test-nightly-h100.yml) | YML data/config; leading keys: name, on, schedule, cron, workflow_dispatch, inputs, training, description |
| [`.github/workflows/inductor-perf-test-nightly-macos.yml`](../../../../OSS/pytorch/.github/workflows/inductor-perf-test-nightly-macos.yml) | YML data/config; leading keys: name, on, schedule, cron, workflow_dispatch, inputs, training, description |
| [`.github/workflows/inductor-perf-test-nightly-rocm-mi300.yml`](../../../../OSS/pytorch/.github/workflows/inductor-perf-test-nightly-rocm-mi300.yml) | YML data/config; leading keys: name, on, push, tags, schedule, cron, workflow_dispatch, inputs |
| [`.github/workflows/inductor-perf-test-nightly-rocm-mi350.yml`](../../../../OSS/pytorch/.github/workflows/inductor-perf-test-nightly-rocm-mi350.yml) | YML data/config; leading keys: name, on, push, tags, schedule, cron, workflow_dispatch, inputs |
| [`.github/workflows/inductor-perf-test-nightly-x86-zen.yml`](../../../../OSS/pytorch/.github/workflows/inductor-perf-test-nightly-x86-zen.yml) | YML data/config; leading keys: name, on, push, tags, schedule, cron, workflow_dispatch, inputs |
| [`.github/workflows/inductor-perf-test-nightly-x86.yml`](../../../../OSS/pytorch/.github/workflows/inductor-perf-test-nightly-x86.yml) | YML data/config; leading keys: name, on, pull_request, paths, schedule, cron, workflow_dispatch, inputs |
| [`.github/workflows/inductor-perf-test-nightly-xpu.yml`](../../../../OSS/pytorch/.github/workflows/inductor-perf-test-nightly-xpu.yml) | YML data/config; leading keys: name, on, push, tags, schedule, cron, workflow_dispatch, inputs |
| [`.github/workflows/inductor-perf-test-nightly.yml`](../../../../OSS/pytorch/.github/workflows/inductor-perf-test-nightly.yml) | YML data/config; leading keys: name, on, schedule, cron, workflow_dispatch, inputs, training, description |
| [`.github/workflows/inductor-periodic.yml`](../../../../OSS/pytorch/.github/workflows/inductor-periodic.yml) | YML data/config; leading keys: name, on, push, tags, workflow_dispatch, schedule, cron, concurrency |
| [`.github/workflows/inductor-rocm-mi200.yml`](../../../../OSS/pytorch/.github/workflows/inductor-rocm-mi200.yml) | YML data/config; leading keys: name, on, schedule, cron, push, tags, workflow_dispatch, concurrency |
| [`.github/workflows/inductor-rocm-mi300.yml`](../../../../OSS/pytorch/.github/workflows/inductor-rocm-mi300.yml) | YML data/config; leading keys: name, on, schedule, cron, push, branches, tags, workflow_dispatch |
| [`.github/workflows/inductor-rocm-mi350.yml`](../../../../OSS/pytorch/.github/workflows/inductor-rocm-mi350.yml) | YML data/config; leading keys: name, on, workflow_dispatch, concurrency, group, cancel-in-progress, permissions, id-token |
| [`.github/workflows/inductor-unittest.yml`](../../../../OSS/pytorch/.github/workflows/inductor-unittest.yml) | YML data/config; leading keys: name, on, workflow_call, schedule, cron, pull_request, paths, concurrency |
| [`.github/workflows/inductor.yml`](../../../../OSS/pytorch/.github/workflows/inductor.yml) | YML data/config; leading keys: name, on, push, branches, tags, workflow_dispatch, concurrency, group |
| [`.github/workflows/issue-triage-pi.yml`](../../../../OSS/pytorch/.github/workflows/issue-triage-pi.yml) | YML data/config; leading keys: name, on, workflow_run, workflows, types, workflow_dispatch, inputs, issues |
| [`.github/workflows/issue-triage.yml`](../../../../OSS/pytorch/.github/workflows/issue-triage.yml) | YML data/config; leading keys: name, on, issues, types, workflow_dispatch, inputs, issue_number, description |
| [`.github/workflows/job-filter.yml`](../../../../OSS/pytorch/.github/workflows/job-filter.yml) | YML data/config; leading keys: name, on, workflow_call, inputs, jobs-to-include, required, type, default |
| [`.github/workflows/lint-bc.yml`](../../../../OSS/pytorch/.github/workflows/lint-bc.yml) | YML data/config; leading keys: name, on, pull_request, types, branches-ignore, push, tags, workflow_dispatch |
| [`.github/workflows/lint.yml`](../../../../OSS/pytorch/.github/workflows/lint.yml) | YML data/config; leading keys: name, on, pull_request, branches-ignore, push, branches, tags, workflow_dispatch |
| [`.github/workflows/llm_td_retrieval.yml`](../../../../OSS/pytorch/.github/workflows/llm_td_retrieval.yml) | YML data/config; leading keys: name, on, workflow_call, permissions, contents, jobs, get-label-type, if |
| [`.github/workflows/mac-mps.yml`](../../../../OSS/pytorch/.github/workflows/mac-mps.yml) | YML data/config; leading keys: name, on, push, tags, workflow_dispatch, concurrency, group, cancel-in-progress |
| [`.github/workflows/native-aot.yml`](../../../../OSS/pytorch/.github/workflows/native-aot.yml) | YML data/config; leading keys: name, on, pull_request, paths, workflow_dispatch, schedule, cron, push |
| [`.github/workflows/nightly-s3-uploads.yml`](../../../../OSS/pytorch/.github/workflows/nightly-s3-uploads.yml) | YML data/config; leading keys: name, on, schedule, cron, pull_request, paths, concurrency, group |
| [`.github/workflows/nightly.yml`](../../../../OSS/pytorch/.github/workflows/nightly.yml) | YML data/config; leading keys: name, on, schedule, cron, push, tags, workflow_dispatch, concurrency |
| [`.github/workflows/operator_benchmark.yml`](../../../../OSS/pytorch/.github/workflows/operator_benchmark.yml) | YML data/config; leading keys: name, on, push, tags, workflow_dispatch, inputs, test_mode, type |
| [`.github/workflows/operator_microbenchmark.yml`](../../../../OSS/pytorch/.github/workflows/operator_microbenchmark.yml) | YML data/config; leading keys: name, on, push, tags, workflow_dispatch, schedule, cron, concurrency |
| [`.github/workflows/operator_microbenchmark_compare.yml`](../../../../OSS/pytorch/.github/workflows/operator_microbenchmark_compare.yml) | YML data/config; leading keys: name, on, workflow_dispatch, inputs, operator, type, description, options |
| [`.github/workflows/periodic-rocm-mi200.yml`](../../../../OSS/pytorch/.github/workflows/periodic-rocm-mi200.yml) | YML data/config; leading keys: name, on, schedule, cron, push, tags, workflow_dispatch, concurrency |
| [`.github/workflows/periodic-rocm-mi300.yml`](../../../../OSS/pytorch/.github/workflows/periodic-rocm-mi300.yml) | YML data/config; leading keys: name, on, schedule, cron, push, tags, branches, workflow_dispatch |
| [`.github/workflows/periodic-rocm-mi350.yml`](../../../../OSS/pytorch/.github/workflows/periodic-rocm-mi350.yml) | YML data/config; leading keys: name, on, schedule, cron, push, tags, workflow_dispatch, concurrency |
| [`.github/workflows/periodic-strict.yml`](../../../../OSS/pytorch/.github/workflows/periodic-strict.yml) | YML data/config; leading keys: name, on, pull_request, paths, schedule, cron, push, tags |
| [`.github/workflows/periodic.yml`](../../../../OSS/pytorch/.github/workflows/periodic.yml) | YML data/config; leading keys: name, on, schedule, cron, push, tags, branches, workflow_dispatch |
| [`.github/workflows/pi-agent-tests.yml`](../../../../OSS/pytorch/.github/workflows/pi-agent-tests.yml) | YML data/config; leading keys: name, on, push, branches, paths, pull_request, permissions, contents |
| [`.github/workflows/pi-triage-tests.yml`](../../../../OSS/pytorch/.github/workflows/pi-triage-tests.yml) | YML data/config; leading keys: name, on, push, branches, paths, pull_request, permissions, contents |
| [`.github/workflows/populate-clickhouse-owners.yml`](../../../../OSS/pytorch/.github/workflows/populate-clickhouse-owners.yml) | YML data/config; leading keys: name, on, pull_request, paths, schedule, cron, workflow_dispatch, concurrency |
| [`.github/workflows/pr-review-scripts-test.yml`](../../../../OSS/pytorch/.github/workflows/pr-review-scripts-test.yml) | YML data/config; leading keys: name, on, push, branches, paths, pull_request, permissions, contents |
| [`.github/workflows/pull.yml`](../../../../OSS/pytorch/.github/workflows/pull.yml) | YML data/config; leading keys: name, on, pull_request, branches-ignore, push, branches, tags, workflow_dispatch |
| [`.github/workflows/quack-vendor-reproducibility.yml`](../../../../OSS/pytorch/.github/workflows/quack-vendor-reproducibility.yml) | YML data/config; leading keys: name, on, pull_request, paths, workflow_dispatch, concurrency, group, cancel-in-progress |
| [`.github/workflows/release-runner-groups-refresh.yml`](../../../../OSS/pytorch/.github/workflows/release-runner-groups-refresh.yml) | YML data/config; leading keys: name, on, push, tags, workflow_dispatch, inputs, apply, description |
| [`.github/workflows/revert.yml`](../../../../OSS/pytorch/.github/workflows/revert.yml) | YML data/config; leading keys: name, on, repository_dispatch, types, jobs, do_revert, runs-on, environment |
| [`.github/workflows/riscv64.yml`](../../../../OSS/pytorch/.github/workflows/riscv64.yml) | YML data/config; leading keys: name, on, push, tags, workflow_dispatch, concurrency, group, cancel-in-progress |
| [`.github/workflows/rocm-mi200.yml`](../../../../OSS/pytorch/.github/workflows/rocm-mi200.yml) | YML data/config; leading keys: name, on, push, tags, workflow_dispatch, schedule, cron, concurrency |
| [`.github/workflows/rocm-mi300.yml`](../../../../OSS/pytorch/.github/workflows/rocm-mi300.yml) | YML data/config; leading keys: name, on, push, branches, tags, workflow_dispatch, schedule, cron |
| [`.github/workflows/rocm-mi350.yml`](../../../../OSS/pytorch/.github/workflows/rocm-mi350.yml) | YML data/config; leading keys: name, on, workflow_dispatch, concurrency, group, cancel-in-progress, permissions, id-token |
| [`.github/workflows/rocm-preview.yml`](../../../../OSS/pytorch/.github/workflows/rocm-preview.yml) | YML data/config; leading keys: name, on, push, tags, workflow_dispatch, schedule, cron, concurrency |
| [`.github/workflows/rocm-rx7900.yml`](../../../../OSS/pytorch/.github/workflows/rocm-rx7900.yml) | YML data/config; leading keys: name, on, push, tags, workflow_dispatch, schedule, cron, concurrency |
| [`.github/workflows/s390.yml`](../../../../OSS/pytorch/.github/workflows/s390.yml) | YML data/config; leading keys: name, on, push, tags, workflow_dispatch, concurrency, group, cancel-in-progress |
| [`.github/workflows/s390x-periodic.yml`](../../../../OSS/pytorch/.github/workflows/s390x-periodic.yml) | YML data/config; leading keys: name, on, schedule, cron, push, tags, workflow_dispatch, concurrency |
| [`.github/workflows/scorecards.yml`](../../../../OSS/pytorch/.github/workflows/scorecards.yml) | YML data/config; leading keys: name, on, branch_protection_rule, workflow_dispatch, schedule, cron, push, branches |
| [`.github/workflows/slow-rocm-mi200.yml`](../../../../OSS/pytorch/.github/workflows/slow-rocm-mi200.yml) | YML data/config; leading keys: name, on, push, tags, workflow_dispatch, concurrency, group, cancel-in-progress |
| [`.github/workflows/slow.yml`](../../../../OSS/pytorch/.github/workflows/slow.yml) | YML data/config; leading keys: name, on, push, branches, tags, schedule, cron, workflow_dispatch |
| [`.github/workflows/stale.yml`](../../../../OSS/pytorch/.github/workflows/stale.yml) | YML data/config; leading keys: name, on, schedule, cron, workflow_dispatch, jobs, stale, if |
| [`.github/workflows/target-determination-indexer.yml`](../../../../OSS/pytorch/.github/workflows/target-determination-indexer.yml) | YML data/config; leading keys: name, on, workflow_dispatch, schedule, cron, permissions, contents, jobs |
| [`.github/workflows/target_determination.yml`](../../../../OSS/pytorch/.github/workflows/target_determination.yml) | YML data/config; leading keys: name, on, workflow_call, permissions, id-token, contents, jobs, get-label-type |
| [`.github/workflows/td-holdout-unstable.yml`](../../../../OSS/pytorch/.github/workflows/td-holdout-unstable.yml) | YML data/config; leading keys: name, on, pull_request, branches-ignore, types, concurrency, group, cancel-in-progress |
| [`.github/workflows/test-b200.yml`](../../../../OSS/pytorch/.github/workflows/test-b200.yml) | YML data/config; leading keys: name, on, pull_request, paths, workflow_dispatch, schedule, cron, push |
| [`.github/workflows/test-check-binary.yml`](../../../../OSS/pytorch/.github/workflows/test-check-binary.yml) | YML data/config; leading keys: name, on, pull_request, paths, concurrency, group, cancel-in-progress, jobs |
| [`.github/workflows/test-gb300.yml`](../../../../OSS/pytorch/.github/workflows/test-gb300.yml) | YML data/config; leading keys: name, on, pull_request, paths, workflow_dispatch, schedule, cron, push |
| [`.github/workflows/test-h100.yml`](../../../../OSS/pytorch/.github/workflows/test-h100.yml) | YML data/config; leading keys: name, on, pull_request, paths, workflow_dispatch, schedule, cron, push |
| [`.github/workflows/torchtitan.yml`](../../../../OSS/pytorch/.github/workflows/torchtitan.yml) | YML data/config; leading keys: name, on, push, branches, tags, workflow_dispatch, concurrency, group |
| [`.github/workflows/trunk-rocm-sandbox.yml`](../../../../OSS/pytorch/.github/workflows/trunk-rocm-sandbox.yml) | YML data/config; leading keys: name, on, workflow_dispatch, schedule, cron, concurrency, group, cancel-in-progress |
| [`.github/workflows/trunk-tagging.yml`](../../../../OSS/pytorch/.github/workflows/trunk-tagging.yml) | YML data/config; leading keys: name, on, push, branches, workflow_dispatch, inputs, commit_sha, description |
| [`.github/workflows/trunk.yml`](../../../../OSS/pytorch/.github/workflows/trunk.yml) | YML data/config; leading keys: name, on, push, branches, tags, workflow_dispatch, inputs, jobs-to-include |
| [`.github/workflows/trymerge.yml`](../../../../OSS/pytorch/.github/workflows/trymerge.yml) | YML data/config; leading keys: name, on, repository_dispatch, types, jobs, do_merge, runs-on, environment |
| [`.github/workflows/tryrebase.yml`](../../../../OSS/pytorch/.github/workflows/tryrebase.yml) | YML data/config; leading keys: name, on, repository_dispatch, types, jobs, do_rebase, runs-on, environment |
| [`.github/workflows/tsan.yml`](../../../../OSS/pytorch/.github/workflows/tsan.yml) | YML data/config; leading keys: name, on, push, tags, workflow_dispatch, concurrency, group, cancel-in-progress |
| [`.github/workflows/unstable-periodic.yml`](../../../../OSS/pytorch/.github/workflows/unstable-periodic.yml) | YML data/config; leading keys: name, on, schedule, cron, push, tags, workflow_dispatch, concurrency |
| [`.github/workflows/unstable.yml`](../../../../OSS/pytorch/.github/workflows/unstable.yml) | YML data/config; leading keys: name, on, push, branches, tags, workflow_dispatch, concurrency, group |
| [`.github/workflows/update-viablestrict.yml`](../../../../OSS/pytorch/.github/workflows/update-viablestrict.yml) | YML data/config; leading keys: name, on, schedule, cron, workflow_dispatch, concurrency, group, cancel-in-progress |
| [`.github/workflows/update_pytorch_labels.yml`](../../../../OSS/pytorch/.github/workflows/update_pytorch_labels.yml) | YML data/config; leading keys: name, on, label, workflow_dispatch, concurrency, group, cancel-in-progress, jobs |
| [`.github/workflows/upload-docs-preview.yml`](../../../../OSS/pytorch/.github/workflows/upload-docs-preview.yml) | YML data/config; leading keys: name, on, workflow_run, workflows, types, permissions, id-token, contents |
| [`.github/workflows/upload-test-stats-while-running.yml`](../../../../OSS/pytorch/.github/workflows/upload-test-stats-while-running.yml) | YML data/config; leading keys: name, on, schedule, cron, concurrency, group, cancel-in-progress, permissions |
| [`.github/workflows/upload-test-stats.yml`](../../../../OSS/pytorch/.github/workflows/upload-test-stats.yml) | YML data/config; leading keys: name, on, workflow_run, workflows, types, jobs, upload-test-stats, if |
| [`.github/workflows/upload-torch-dynamo-perf-stats.yml`](../../../../OSS/pytorch/.github/workflows/upload-torch-dynamo-perf-stats.yml) | YML data/config; leading keys: name, on, workflow_run, workflows, types, jobs, get-conclusion, runs-on |
| [`.github/workflows/upload_test_stats_intermediate.yml`](../../../../OSS/pytorch/.github/workflows/upload_test_stats_intermediate.yml) | YML data/config; leading keys: name, on, workflow_dispatch, inputs, workflow_id, description, required, permissions |
| [`.github/workflows/weekly.yml`](../../../../OSS/pytorch/.github/workflows/weekly.yml) | YML data/config; leading keys: name, on, schedule, cron, workflow_dispatch, permissions, jobs, update-slow-tests |
| [`.github/workflows/win-arm64-build-test.yml`](../../../../OSS/pytorch/.github/workflows/win-arm64-build-test.yml) | YML data/config; leading keys: name, on, push, tags, schedule, cron, env, GIT_DEFAULT_BRANCH |
| [`.github/workflows/xpu.yml`](../../../../OSS/pytorch/.github/workflows/xpu.yml) | YML data/config; leading keys: name, on, push, branches, tags, workflow_dispatch, schedule, cron |

</details>
