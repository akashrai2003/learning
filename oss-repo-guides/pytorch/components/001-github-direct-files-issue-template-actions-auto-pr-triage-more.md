# Component 001: .github / direct files, ISSUE_TEMPLATE, actions, auto-pr-triage, more

> **Pinned snapshot:** [`ec57b6910b07`](https://github.com/pytorch/pytorch/tree/ec57b6910b07c180a33fc6ad614effe5e9772ffd) · **Assigned tracked files:** 179 · **Common types:** `.py` 57, `.yml` 42, `.txt` 17, `.sh` 15, `.md` 10, `.json` 7, `.j2` 5, `.mjs` 4

## Responsibility and collaboration

This repository family supports PyTorch development, packaging or platform integration. Its role is defined by file-level hints and callers that include or execute it.

**Exact scope:** `.github`, `.github/ISSUE_TEMPLATE`, `.github/actions/auto-pr-triage`, `.github/actions/binary-docker-build`, `.github/actions/build-external-packages`, `.github/actions/check-tpu`, `.github/actions/checkout-pytorch`, `.github/actions/chown-workspace`, `.github/actions/diskspace-cleanup`, `.github/actions/download-build-artifacts`, `.github/actions/download-td-artifacts`, `.github/actions/ecr-login`, `.github/actions/filter-test-configs`, `.github/actions/get-workflow-job-id`, `.github/actions/pi-agent`, `.github/actions/pi-agent/extensions`; further path groups are listed below. Each path in the ledger is assigned to this guide exactly once.



## Subsystem flow and neighboring code

**GitHub automation:** For an automation change, trace the event trigger in the workflow or issue template, then follow its reusable action, script, environment inputs and artifact/status outputs. The workflow is the orchestrator; composite actions/scripts own reusable mechanics. Review permissions, checkout/ref selection, secrets, caches and failure propagation at each boundary.

**Scope-specific walk:** Issue forms and repository action definitions form the reusable building blocks; the workflow layer that invokes them is in component 002. Start from the action metadata and follow its inputs/outputs into the scripts or generated artifacts before reading a workflow consumer.

Use the exact-scope list and role hints below to map its owned files; confirm call edges in the source because directory co-location alone does not establish a runtime dependency. Neighboring routes: [002](../components/002-github-workflows.md) and the matching phase in [repo traversal Phase 0](../README.md#phase-0). These links connect the scope to the generator/runtime/test boundaries; they are not inferred ownership claims.



**Line anchors to open first:**

- [`.github/scripts/gitutils.py` — parse_fuller_format](<../../../../OSS/pytorch/.github/scripts/gitutils.py#L90>) · [pinned upstream](https://github.com/pytorch/pytorch/blob/ec57b6910b07c180a33fc6ad614effe5e9772ffd/.github/scripts/gitutils.py#L90)
- [`.github/scripts/test_check_ci.py` — class TestCheckCI](<../../../../OSS/pytorch/.github/scripts/test_check_ci.py#L16>) · [pinned upstream](https://github.com/pytorch/pytorch/blob/ec57b6910b07c180a33fc6ad614effe5e9772ffd/.github/scripts/test_check_ci.py#L16)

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
| [`.github/ISSUE_TEMPLATE/blank.md`](../../../../OSS/pytorch/.github/ISSUE_TEMPLATE/blank.md) | Documentation; opening: --- name: Blank Issue about: Are you sure other templates don't apply? title: '' labels: '' assignees: '' --- |
| [`.github/ISSUE_TEMPLATE/bug-report.yml`](../../../../OSS/pytorch/.github/ISSUE_TEMPLATE/bug-report.yml) | YML data/config; leading keys: name, description, body, type, attributes, value, label, placeholder |
| [`.github/ISSUE_TEMPLATE/ci-sev.md`](../../../../OSS/pytorch/.github/ISSUE_TEMPLATE/ci-sev.md) | Documentation: Current Status; Error looks like; Incident timeline (all times pacific); User impact; opening: --- name: "⚠️ CI SEV" about: Tracking incidents for PyTorch's CI infra. title: '' labels: '' assigne… |
| [`.github/ISSUE_TEMPLATE/config.yml`](../../../../OSS/pytorch/.github/ISSUE_TEMPLATE/config.yml) | YML data/config; leading keys: blank_issues_enabled, contact_links, name, url, about |
| [`.github/ISSUE_TEMPLATE/deprecation.yml`](../../../../OSS/pytorch/.github/ISSUE_TEMPLATE/deprecation.yml) | YML data/config; leading keys: name, description, title, labels, body, type, attributes, value |
| [`.github/ISSUE_TEMPLATE/disable-autorevert.md`](../../../../OSS/pytorch/.github/ISSUE_TEMPLATE/disable-autorevert.md) | Documentation: Why are you disabling autorevert?; Links to any issues/commits/errors that shows the source of problem; opening: --- name: "D❌​\U0001F519​ ISABLE AUTOREVERT" about: Disables autorevert when open … |
| [`.github/ISSUE_TEMPLATE/disable-ci-jobs.md`](../../../../OSS/pytorch/.github/ISSUE_TEMPLATE/disable-ci-jobs.md) | Documentation: Reason; opening: --- name: Disable CI jobs (PyTorch Dev Infra only) about: Use this template to disable CI jobs title: DISABLED [WORKFLOW… |
| [`.github/ISSUE_TEMPLATE/documentation.yml`](../../../../OSS/pytorch/.github/ISSUE_TEMPLATE/documentation.yml) | YML data/config; leading keys: name, description, body, type, attributes, value, label, validations |
| [`.github/ISSUE_TEMPLATE/feature-request.yml`](../../../../OSS/pytorch/.github/ISSUE_TEMPLATE/feature-request.yml) | YML data/config; leading keys: name, description, body, type, attributes, value, label, validations |
| [`.github/ISSUE_TEMPLATE/pt2-bug-report.yml`](../../../../OSS/pytorch/.github/ISSUE_TEMPLATE/pt2-bug-report.yml) | YML data/config; leading keys: name, description, labels, body, type, attributes, value, Note |
| [`.github/ISSUE_TEMPLATE/release-feature-request.yml`](../../../../OSS/pytorch/.github/ISSUE_TEMPLATE/release-feature-request.yml) | YML data/config; leading keys: name, description, labels, body, type, attributes, label, Example |
| [`.github/PULL_REQUEST_TEMPLATE.md`](../../../../OSS/pytorch/.github/PULL_REQUEST_TEMPLATE.md) | Documentation: Linked issue or supporting maintainer; BC-breaking?; Summary (human written only); Agent details (if applicable); opening: Please open this PR as a draft and mark it ready for review once the des… |
| [`.github/actionlint.yaml`](../../../../OSS/pytorch/.github/actionlint.yaml) | YAML data/config; leading keys: self-hosted-runner, labels |
| [`.github/actions/auto-pr-triage/action.yml`](../../../../OSS/pytorch/.github/actions/auto-pr-triage/action.yml) | YML data/config; leading keys: name, description, inputs, repository, required, pr-number, workflow-sha, output-dir |
| [`.github/actions/binary-docker-build/action.yml`](../../../../OSS/pytorch/.github/actions/binary-docker-build/action.yml) | YML data/config; leading keys: name, description, inputs, docker-image-name, required, docker-build-dir, custom-tag-prefix, DOCKER_TOKEN |
| [`.github/actions/build-external-packages/action.yml`](../../../../OSS/pytorch/.github/actions/build-external-packages/action.yml) | YML data/config; leading keys: name, description, inputs, cuda-version, type, required, default, cuda-arch-list |
| [`.github/actions/check-tpu/action.yml`](../../../../OSS/pytorch/.github/actions/check-tpu/action.yml) | YML data/config; leading keys: name, description, outputs, has_tpu, value, runs, using, steps |
| [`.github/actions/checkout-pytorch/action.yml`](../../../../OSS/pytorch/.github/actions/checkout-pytorch/action.yml) | YML data/config; leading keys: name, description, inputs, no-sudo, required, submodules, default, fetch-depth |
| [`.github/actions/chown-workspace/action.yml`](../../../../OSS/pytorch/.github/actions/chown-workspace/action.yml) | YML data/config; leading keys: name, description, inputs, ALPINE_IMAGE, type, required, default, runs |
| [`.github/actions/diskspace-cleanup/action.yml`](../../../../OSS/pytorch/.github/actions/diskspace-cleanup/action.yml) | YML data/config; leading keys: name, description, inputs, diskspace-cutoff, required, default, runs, using |
| [`.github/actions/download-build-artifacts/action.yml`](../../../../OSS/pytorch/.github/actions/download-build-artifacts/action.yml) | YML data/config; leading keys: name, description, inputs, required, use-gha, s3-bucket, default, runs |
| [`.github/actions/download-td-artifacts/action.yml`](../../../../OSS/pytorch/.github/actions/download-td-artifacts/action.yml) | YML data/config; leading keys: name, description, inputs, use-gha, required, runs, using, steps |
| [`.github/actions/ecr-login/action.yml`](../../../../OSS/pytorch/.github/actions/ecr-login/action.yml) | YML data/config; leading keys: name, description, inputs, aws-role-to-assume, required, default, aws-region, role-duration-seconds |
| [`.github/actions/filter-test-configs/action.yml`](../../../../OSS/pytorch/.github/actions/filter-test-configs/action.yml) | YML data/config; leading keys: name, description, inputs, github-token, required, test-matrix, type, selected-test-configs |
| [`.github/actions/get-workflow-job-id/action.yml`](../../../../OSS/pytorch/.github/actions/get-workflow-job-id/action.yml) | YML data/config; leading keys: name, description, inputs, github-token, required, outputs, job-id, value |
| [`.github/actions/pi-agent/README.md`](../../../../OSS/pytorch/.github/actions/pi-agent/README.md) | Documentation: pi Agent (Bedrock); Usage; Lockdown; Models; opening: Runs one hermetic, non-interactive [pi](https://github.com/earendil-works/pi) session against Amazon Bedrock: an alterna… |
| [`.github/actions/pi-agent/action.yml`](../../../../OSS/pytorch/.github/actions/pi-agent/action.yml) | YML data/config; leading keys: name, description, inputs, model, required, allow-unlisted-model, default, prompt |
| [`.github/actions/pi-agent/allowed-models.json`](../../../../OSS/pytorch/.github/actions/pi-agent/allowed-models.json) | JSON data/config; inspect entries as data/config |
| [`.github/actions/pi-agent/claude-execution.jq`](../../../../OSS/pytorch/.github/actions/pi-agent/claude-execution.jq) | .jq text/data; first record: def iso: (. / 1000 \| todate); |
| [`.github/actions/pi-agent/extensions/submit-result.ts`](../../../../OSS/pytorch/.github/actions/pi-agent/extensions/submit-result.ts) | .ts text/data; first record: import { readFileSync, writeFileSync } from "node:fs"; |
| [`.github/actions/pi-agent/extensions/tool-guard.ts`](../../../../OSS/pytorch/.github/actions/pi-agent/extensions/tool-guard.ts) | .ts text/data; first record: import { realpathSync } from "node:fs"; |
| [`.github/actions/pi-agent/install-tools.sh`](../../../../OSS/pytorch/.github/actions/pi-agent/install-tools.sh) | .sh text/data; first record: set -euo pipefail |
| [`.github/actions/pi-agent/models.json`](../../../../OSS/pytorch/.github/actions/pi-agent/models.json) | JSON data/config; inspect entries as data/config |
| [`.github/actions/pi-agent/package-lock.json`](../../../../OSS/pytorch/.github/actions/pi-agent/package-lock.json) | JSON data/config; inspect entries as data/config |
| [`.github/actions/pi-agent/package.json`](../../../../OSS/pytorch/.github/actions/pi-agent/package.json) | JSON data/config; inspect entries as data/config |
| [`.github/actions/pi-agent/run.sh`](../../../../OSS/pytorch/.github/actions/pi-agent/run.sh) | .sh text/data; first record: set -euo pipefail |
| [`.github/actions/pi-agent/tests/real-tools.mjs`](../../../../OSS/pytorch/.github/actions/pi-agent/tests/real-tools.mjs) | .mjs text/data; first record: import assert from "node:assert/strict"; |
| [`.github/actions/pi-agent/tests/submit-result.mjs`](../../../../OSS/pytorch/.github/actions/pi-agent/tests/submit-result.mjs) | .mjs text/data; first record: import assert from "node:assert/strict"; |
| [`.github/actions/pi-agent/tests/test_install_tools.py`](../../../../OSS/pytorch/.github/actions/pi-agent/tests/test_install_tools.py) | Python module; top-level: INSTALLER, SearchToolInstallTest; Fail closed if a search-tool download does not match its pinned digest. |
| [`.github/actions/pi-agent/tests/test_run.py`](../../../../OSS/pytorch/.github/actions/pi-agent/tests/test_run.py) | Python module; top-level: ACTION, MODEL, FAKE_PI, events, TestRun, TestExtensions; Offline action behavior: python3 -m unittest discover -s .github/actions/pi-agent/tests -v. |
| [`.github/actions/pi-agent/tests/tool-guard.mjs`](../../../../OSS/pytorch/.github/actions/pi-agent/tests/tool-guard.mjs) | .mjs text/data; first record: import assert from "node:assert/strict"; |
| [`.github/actions/pytest-cache-download/action.yml`](../../../../OSS/pytorch/.github/actions/pytest-cache-download/action.yml) | YML data/config; leading keys: name, description, inputs, cache_dir, required, job_identifier, s3_bucket, default |
| [`.github/actions/pytest-cache-upload/action.yml`](../../../../OSS/pytorch/.github/actions/pytest-cache-upload/action.yml) | YML data/config; leading keys: name, description, inputs, cache_dir, required, shard, default, sha |
| [`.github/actions/reuse-old-whl/action.yml`](../../../../OSS/pytorch/.github/actions/reuse-old-whl/action.yml) | YML data/config; leading keys: name, description, inputs, build-environment, required, run-id, github-token, job-id |
| [`.github/actions/reuse-old-whl/reuse_old_whl.py`](../../../../OSS/pytorch/.github/actions/reuse-old-whl/reuse_old_whl.py) | Python module; top-level: REPO_ROOT, FORCE_REBUILD_LABEL, get_merge_base, get_head_sha, is_main_branch, query_github_api, check_labels_for_pr |
| [`.github/actions/setup-linux/action.yml`](../../../../OSS/pytorch/.github/actions/setup-linux/action.yml) | YML data/config; leading keys: name, description, inputs, use-arc, required, default, python-version, compiler |
| [`.github/actions/setup-rocm/action.yml`](../../../../OSS/pytorch/.github/actions/setup-rocm/action.yml) | YML data/config; leading keys: name, description, runs, using, steps, if, shell, run |
| [`.github/actions/setup-win/action.yml`](../../../../OSS/pytorch/.github/actions/setup-win/action.yml) | YML data/config; leading keys: name, description, inputs, cuda-version, required, python-version, type, default |
| [`.github/actions/setup-xpu/action.yml`](../../../../OSS/pytorch/.github/actions/setup-xpu/action.yml) | YML data/config; leading keys: name, description, runs, using, steps, if, shell, run |
| [`.github/actions/teardown-rocm/action.yml`](../../../../OSS/pytorch/.github/actions/teardown-rocm/action.yml) | YML data/config; leading keys: name, description, runs, using, steps, if, shell, run |
| [`.github/actions/teardown-win/action.yml`](../../../../OSS/pytorch/.github/actions/teardown-win/action.yml) | YML data/config; leading keys: name, description, inputs, extra-delete-dir, required, default, runs, using |
| [`.github/actions/teardown-xpu/action.yml`](../../../../OSS/pytorch/.github/actions/teardown-xpu/action.yml) | YML data/config; leading keys: name, description, runs, using, steps, if, shell, run |
| [`.github/actions/test-pytorch-binary/action.yml`](../../../../OSS/pytorch/.github/actions/test-pytorch-binary/action.yml) | YML data/config; leading keys: name, description, runs, using, steps, shell, run, if |
| [`.github/actions/upload-build-artifacts/action.yml`](../../../../OSS/pytorch/.github/actions/upload-build-artifacts/action.yml) | YML data/config; leading keys: name, description, inputs, required, use-gha, s3-bucket, default, runs |
| [`.github/actions/upload-sccache-stats/action.yml`](../../../../OSS/pytorch/.github/actions/upload-sccache-stats/action.yml) | YML data/config; leading keys: name, description, inputs, github-token, required, build-time, runs, using |
| [`.github/actions/upload-test-artifacts/action.yml`](../../../../OSS/pytorch/.github/actions/upload-test-artifacts/action.yml) | YML data/config; leading keys: name, description, inputs, use-gha, Deprecated, required, file-suffix, s3-bucket |
| [`.github/actions/upload-utilization-stats/action.yml`](../../../../OSS/pytorch/.github/actions/upload-utilization-stats/action.yml) | YML data/config; leading keys: name, description, inputs, workflow_run_id, type, required, workflow_attempt, workflow_name |
| [`.github/allowlist.yml`](../../../../OSS/pytorch/.github/allowlist.yml) | YML data/config; leading keys: L1, events, L2, L3, npu, crcr-test |
| [`.github/arc.yaml`](../../../../OSS/pytorch/.github/arc.yaml) | YAML data/config; leading keys: lf_allowlist, mode, runners |
| [`.github/auto-pr-triage/extra_ownership_metadata.json`](../../../../OSS/pytorch/.github/auto-pr-triage/extra_ownership_metadata.json) | JSON data/config; inspect entries as data/config |
| [`.github/auto-pr-triage/team_members.json`](../../../../OSS/pytorch/.github/auto-pr-triage/team_members.json) | JSON data/config; inspect entries as data/config |
| [`.github/auto_request_review.yml`](../../../../OSS/pytorch/.github/auto_request_review.yml) | YML data/config; leading keys: reviewers, groups, symbolic-shapes, per_author, Chillee, files, options, ignore_draft |
| [`.github/ci_commit_pins/attention-gym.txt`](../../../../OSS/pytorch/.github/ci_commit_pins/attention-gym.txt) | Documentation; opening: 32bbc90a802dd09baa7c77719217010606d8ed26 |
| [`.github/ci_commit_pins/audio.txt`](../../../../OSS/pytorch/.github/ci_commit_pins/audio.txt) | Documentation; opening: efaadd2ab0a31d871c9bb6b05262e302d07d4fe8 |
| [`.github/ci_commit_pins/better-benchmark.txt`](../../../../OSS/pytorch/.github/ci_commit_pins/better-benchmark.txt) | Documentation; opening: 225af6d85d284016fcb8226aa8bde1d6d53f2ab4 |
| [`.github/ci_commit_pins/data.txt`](../../../../OSS/pytorch/.github/ci_commit_pins/data.txt) | Documentation; opening: 11bb5b847ea8b9e0d9bb82db3304daf383008d3f |
| [`.github/ci_commit_pins/fbgemm.txt`](../../../../OSS/pytorch/.github/ci_commit_pins/fbgemm.txt) | Documentation; opening: c363b1b1077680d198235233f34af253f880d1fe |
| [`.github/ci_commit_pins/fbgemm_rocm.txt`](../../../../OSS/pytorch/.github/ci_commit_pins/fbgemm_rocm.txt) | Documentation; opening: bf6dce360a4fe133bc779e2fd036277678509f95 |
| [`.github/ci_commit_pins/spmd_types.txt`](../../../../OSS/pytorch/.github/ci_commit_pins/spmd_types.txt) | Documentation; opening: e3398c986caced40aa305cd75b94be3babe5939e |
| [`.github/ci_commit_pins/sycl-tla.txt`](../../../../OSS/pytorch/.github/ci_commit_pins/sycl-tla.txt) | Documentation; opening: 2fc09973bfdf15755090fcb0e3b6ad236408a992 |
| [`.github/ci_commit_pins/torch_tpu.txt`](../../../../OSS/pytorch/.github/ci_commit_pins/torch_tpu.txt) | Documentation; opening: 676d795ab231f97103c52d1b7261d6b6487f7c48 |
| [`.github/ci_commit_pins/torchao.txt`](../../../../OSS/pytorch/.github/ci_commit_pins/torchao.txt) | Documentation; opening: 9e5ea7fde7132df0c09b2acb12c2defad90aecb9 |
| [`.github/ci_commit_pins/torchrec.txt`](../../../../OSS/pytorch/.github/ci_commit_pins/torchrec.txt) | Documentation; opening: 988654f55b9674a7cd7dcc9a5fa7be87397fc8d6 |
| [`.github/ci_commit_pins/torchtitan.txt`](../../../../OSS/pytorch/.github/ci_commit_pins/torchtitan.txt) | Documentation; opening: 90ae735851d35b2e52b6740719ab9f7ba1ebed04 |
| [`.github/ci_commit_pins/triton.txt`](../../../../OSS/pytorch/.github/ci_commit_pins/triton.txt) | Documentation; opening: b7ddcf86c095de79527ba3098503e73158bb94bd |
| [`.github/ci_commit_pins/vision.txt`](../../../../OSS/pytorch/.github/ci_commit_pins/vision.txt) | Documentation; opening: 4174d08e42fb04453a373a1208bb086913347adf |
| [`.github/ci_commit_pins/vllm.txt`](../../../../OSS/pytorch/.github/ci_commit_pins/vllm.txt) | Documentation; opening: 9f03b510c33575fe40c320b2d266a289e8a4b83a |
| [`.github/copilot-instructions.md`](../../../../OSS/pytorch/.github/copilot-instructions.md) | Documentation: PyTorch Copilot Instructions; Architecture Overview; Core Components; The Code Generation Workflow; opening: This is the PyTorch machine learning framework codebase. These instructions help AI ag… |
| [`.github/dependabot.yml`](../../../../OSS/pytorch/.github/dependabot.yml) | YML data/config; leading keys: version, updates, package-ecosystem, directory, schedule, interval, target-branch, allow |
| [`.github/label_to_label.yml`](../../../../OSS/pytorch/.github/label_to_label.yml) | YML data/config; leading keys: any, then |
| [`.github/labeler.yml`](../../../../OSS/pytorch/.github/labeler.yml) | YML data/config; inspect entries as data/config |
| [`.github/merge_rules.yaml`](../../../../OSS/pytorch/.github/merge_rules.yaml) | YAML data/config; leading keys: name, patterns, approved_by, mandatory_checks_name |
| [`.github/nitpicks.yml`](../../../../OSS/pytorch/.github/nitpicks.yml) | YML data/config; leading keys: markdown, pathFilter |
| [`.github/pi/extensions/github-issue-tools.ts`](../../../../OSS/pytorch/.github/pi/extensions/github-issue-tools.ts) | .ts text/data; first record: import { execFile } from "node:child_process"; |
| [`.github/pi/schemas/issue-triage-plan.json`](../../../../OSS/pytorch/.github/pi/schemas/issue-triage-plan.json) | JSON data/config; inspect entries as data/config |
| [`.github/pi/tests/github-issue-tools.mjs`](../../../../OSS/pytorch/.github/pi/tests/github-issue-tools.mjs) | .mjs text/data; first record: import assert from "node:assert/strict"; |
| [`.github/pytorch-probot.yml`](../../../../OSS/pytorch/.github/pytorch-probot.yml) | YML data/config; leading keys: tracking_issue, ciflow_tracking_issue, ciflow_push_tags, retryable_workflows, retryable_step_names, labeler_config, label_to_label_config, nitpicks_config |
| [`.github/regenerate.sh`](../../../../OSS/pytorch/.github/regenerate.sh) | .sh text/data; first record: cd "$(dirname "$0")" |
| [`.github/requirements-gha-cache.txt`](../../../../OSS/pytorch/.github/requirements-gha-cache.txt) | Documentation: This file is to cache other dependencies not specified elsewhere in:; requirements.txt; requirements-build.txt; docs/requirements.txt |
| [`.github/requirements/README.md`](../../../../OSS/pytorch/.github/requirements/README.md) | Documentation: Cached requirements and consolidation of conda and pip installation; opening: At the moment, the installation of conda and pip dependencies happens at different places in the CI depending at the … |
| [`.github/requirements/regenerate-requirements.txt`](../../../../OSS/pytorch/.github/requirements/regenerate-requirements.txt) | Documentation; opening: typing-extensions&gt;=4.8.0 jinja2 |
| [`.github/scripts/README.md`](../../../../OSS/pytorch/.github/scripts/README.md) | Documentation: pytorch/.github; Workflows; Templates; (Re)Generating workflow files; opening: &gt; NOTE: This README contains information for the `.github` directory but cannot be located there because it will … |
| [`.github/scripts/amd/package_triton_wheel.sh`](../../../../OSS/pytorch/.github/scripts/amd/package_triton_wheel.sh) | .sh text/data; first record: set -ex |
| [`.github/scripts/amd/patch_triton_wheel.sh`](../../../../OSS/pytorch/.github/scripts/amd/patch_triton_wheel.sh) | .sh text/data; first record: set -x |
| [`.github/scripts/build_triton_wheel.py`](../../../../OSS/pytorch/.github/scripts/build_triton_wheel.py) | Python module; top-level: SCRIPT_DIR, REPO_DIR, read_triton_pin, read_triton_version, check_and_replace, patch_init_py, build_triton |
| [`.github/scripts/build_with_remote_buildkit.sh`](../../../../OSS/pytorch/.github/scripts/build_with_remote_buildkit.sh) | .sh text/data; first record: set -euo pipefail |
| [`.github/scripts/check_doc_redirects.py`](../../../../OSS/pytorch/.github/scripts/check_doc_redirects.py) | Python module; top-level: run_git, get_doc_changes, path_to_key, path_to_url, parse_existing_redirects, find_missing_redirects, update_redirects_file; Check for moved/deleted doc files and optionally auto-updat… |
| [`.github/scripts/cherry_pick.py`](../../../../OSS/pytorch/.github/scripts/cherry_pick.py) | Python module; top-level: REQUIRES_ISSUE, RELEASE_BRANCH_REGEX, parse_args, get_merge_commit_sha, is_ancestor, find_revert_commit_sha, resolve_trunk_revert |
| [`.github/scripts/close_nonexistent_disable_issues.py`](../../../../OSS/pytorch/.github/scripts/close_nonexistent_disable_issues.py) | Python module; top-level: REPO_ROOT, LOGS_QUERY, TEST_EXISTS_QUERY, CLOSING_COMMENT, DISABLED_TESTS_JSON, query_db, parse_args |
| [`.github/scripts/collect_ciflow_labels.py`](../../../../OSS/pytorch/.github/scripts/collect_ciflow_labels.py) | Python module; top-level: GITHUB_DIR, get_workflows_push_tags, filter_ciflow_tags, read_probot_config, update_probot_config |
| [`.github/scripts/comment_on_pr.py`](../../../../OSS/pytorch/.github/scripts/comment_on_pr.py) | Python module; top-level: parse_args, main |
| [`.github/scripts/convert_lintrunner_annotations_to_github.py`](../../../../OSS/pytorch/.github/scripts/convert_lintrunner_annotations_to_github.py) | Python module; top-level: GitHubAnnotationLevel, GitHubAnnotation, PYTORCH_ROOT, annotations |
| [`.github/scripts/delete_old_branches.py`](../../../../OSS/pytorch/.github/scripts/delete_old_branches.py) | Python module; top-level: SEC_IN_DAY, CLOSED_PR_RETENTION, NO_PR_RETENTION, PR_WINDOW, REPO_OWNER, REPO_NAME, ESTIMATED_TOKENS |
| [`.github/scripts/drci_mocks.json.gz`](../../../../OSS/pytorch/.github/scripts/drci_mocks.json.gz) | Binary asset/fixture (.gz, 9,155 bytes); locate its consumer in adjacent tests, models, or tooling. |
| [`.github/scripts/ensure_actions_will_cancel.py`](../../../../OSS/pytorch/.github/scripts/ensure_actions_will_cancel.py) | Python module; top-level: REPO_ROOT, WORKFLOWS, EXPECTED_GROUP_PREFIX, EXPECTED_GROUP_STANDARD, EXPECTED_GROUP_CONCURRENT, should_check |
| [`.github/scripts/export_pytorch_labels.py`](../../../../OSS/pytorch/.github/scripts/export_pytorch_labels.py) | Python module; top-level: parse_args, main; Test ownership was introduced in (PyTorch repository reference in source file) |
| [`.github/scripts/file_io_utils.py`](../../../../OSS/pytorch/.github/scripts/file_io_utils.py) | Python module; top-level: zip_folder, unzip_folder, ensure_dir_exists, copy_file, load_json_file, write_json_file, sanitize_for_s3 |
| [`.github/scripts/filter_test_configs.py`](../../../../OSS/pytorch/.github/scripts/filter_test_configs.py) | Python module; top-level: REENABLE_TEST_REGEX, MAIN_BRANCH, PREFIX, SUPPORTED_PERIODICAL_MODES, DISABLED_JOBS_URL, UNSTABLE_JOBS_URL, JOB_NAME_SEP |
| [`.github/scripts/generate_binary_build_matrix.py`](../../../../OSS/pytorch/.github/scripts/generate_binary_build_matrix.py) | Python module; top-level: SCRIPT_DIR, REPO_ROOT, CUDA_ARCHES, CUDA_WINDOWS_ARCHES, CUDA_STABLE, CUDA_ARCHES_FULL_VERSION, CUDA_ARCHES_RUNTIME_IMAGE_ONLY; Generates a matrix to be utilized through github actions… |
| [`.github/scripts/generate_ci_workflows.py`](../../../../OSS/pytorch/.github/scripts/generate_ci_workflows.py) | Python module; top-level: Arch, GITHUB_DIR, LABEL_CIFLOW_TRUNK, LABEL_CIFLOW_UNSTABLE, LABEL_CIFLOW_BINARIES, LABEL_CIFLOW_PERIODIC, LABEL_CIFLOW_BINARIES_LIBTORCH |
| [`.github/scripts/generate_docker_release_matrix.py`](../../../../OSS/pytorch/.github/scripts/generate_docker_release_matrix.py) | Python module; top-level: DOCKER_IMAGE_TYPES, generate_docker_matrix; Generates a matrix for docker releases through github actions Will output a condensed version of the matrix. |
| [`.github/scripts/generate_pytorch_version.py`](../../../../OSS/pytorch/.github/scripts/generate_pytorch_version.py) | Python module; top-level: REPO_ROOT, LEADING_V_PATTERN, TRAILING_RC_PATTERN, LEGACY_BASE_VERSION_SUFFIX_PATTERN, NoGitTagException, get_pytorch_root, get_tag |
| [`.github/scripts/get_aws_session_tokens.py`](../../../../OSS/pytorch/.github/scripts/get_aws_session_tokens.py) | Python module; top-level: main |
| [`.github/scripts/get_ci_variable.py`](../../../../OSS/pytorch/.github/scripts/get_ci_variable.py) | Python module; top-level: main; Helper script - Return CI variables such as stable cuda, min python version, etc. |
| [`.github/scripts/get_workflow_job_id.py`](../../../../OSS/pytorch/.github/scripts/get_workflow_job_id.py) | Python module; top-level: parse_json_and_links, retry_delay, fetch_url, parse_args, fetch_jobs, find_job_id_name, set_output |
| [`.github/scripts/github_utils.py`](../../../../OSS/pytorch/.github/scripts/github_utils.py) | Python module; top-level: GITHUB_API_URL, GitHubComment, gh_fetch_url_and_headers, gh_fetch_url, gh_fetch_json, _gh_fetch_json_any, gh_fetch_json_list; GitHub Utilities |
| [`.github/scripts/gitutils.py`](../../../../OSS/pytorch/.github/scripts/gitutils.py) | Python module; top-level: T, RE_GITHUB_URL_MATCH, get_git_remote_name, get_git_repo_dir, fuzzy_list_to_dict, _check_output, GitCommit |
| [`.github/scripts/gql_mocks.json.gz`](../../../../OSS/pytorch/.github/scripts/gql_mocks.json.gz) | Binary asset/fixture (.gz, 272,170 bytes); locate its consumer in adjacent tests, models, or tooling. |
| [`.github/scripts/greenlight_guard.py`](../../../../OSS/pytorch/.github/scripts/greenlight_guard.py) | Python module; top-level: MAX_WAIT_MINUTES, MAX_WAIT, TRANSPORT_MAX_WAIT_MINUTES, TRANSPORT_MAX_WAIT, DEAD_REVIEW_AGE, NEGATIVE_STATUSES, _SHA_RE; Land-time verification that greenlight reviewed the commit that… |
| [`.github/scripts/greenlight_identity.py`](../../../../OSS/pytorch/.github/scripts/greenlight_identity.py) | Python module; top-level: GREENLIGHT_LOGIN, BOT_LOGIN_SUFFIX, BOT_LOGINS, normalize_login, is_greenlight, is_known_bot; One way to compare GitHub logins across the greenlight guard, and who greenlight is. |
| [`.github/scripts/greenlight_ledger.py`](../../../../OSS/pytorch/.github/scripts/greenlight_ledger.py) | Python module; top-level: STATUS_LAND, STATUS_NO_LAND, STATUS_CANCELLED, STATUS_FAILED, STATUS_REVERTED, STATUS_AI_REVIEW_STARTED, STATUS_AI_REVIEW_DISPATCHED; Client for greenlight's authoritative per-PR verdi… |
| [`.github/scripts/greenlight_messages.py`](../../../../OSS/pytorch/.github/scripts/greenlight_messages.py) | Python module; top-level: GREENLIGHT_JOB_URL, _REVIEWS_RUN_AT, _ONLY_AUTHORITY, _UNREADABLE_AUTHORITY, FIX_HUMAN, FIX_RETRIGGER, FIX_UNSETTLED; Render greenlight guard outcomes as the text a user reads. |
| [`.github/scripts/greenlight_preflight.py`](../../../../OSS/pytorch/.github/scripts/greenlight_preflight.py) | Python module; top-level: STALE_LABEL, EXCLUDED_LABELS, REVIEW_WINDOW, _label_phrase, EXCLUDED_LABELS_PHRASE, FIX_REVERTED, FIX_CHANGES_REQUESTED; Detect PRs greenlight will never produce a verdict for, so a me… |
| [`.github/scripts/kill_active_ssh_sessions.ps1`](../../../../OSS/pytorch/.github/scripts/kill_active_ssh_sessions.ps1) | .ps1 text/data; first record: function Get-SSH-Sessions { |
| [`.github/scripts/label_utils.py`](../../../../OSS/pytorch/.github/scripts/label_utils.py) | Python module; top-level: BOT_AUTHORS, NOT_USER_FACING_LABEL, LABEL_ERR_MSG_TITLE, LABEL_ERR_MSG, request_for_labels, update_labels, get_last_page_num_from_header; GitHub Label Utilities. |
| [`.github/scripts/lint_native_functions.py`](../../../../OSS/pytorch/.github/scripts/lint_native_functions.py) | Python module; top-level: fn, yaml, r, string_stream, new_contents; Verify that it is possible to round-trip native_functions.yaml via ruamel under some configuration. |
| [`.github/scripts/lintrunner.sh`](../../../../OSS/pytorch/.github/scripts/lintrunner.sh) | .sh text/data; first record: set -ex |
| [`.github/scripts/mergebot_status.py`](../../../../OSS/pytorch/.github/scripts/mergebot_status.py) | Python module; top-level: Command, Result, Status, Tag, MERGE_SUCCESS, MERGE_FAILURE, REVERT_SUCCESS; Machine-readable status of mergebot's replies to merge and revert commands. |
| [`.github/scripts/native_stack.py`](../../../../OSS/pytorch/.github/scripts/native_stack.py) | Python module; top-level: GH_GET_PR_STACK_QUERY, RE_GHSTACK_HEAD_REF, PULL_REQUEST_RESOLVED, STACK_DEPENDENCIES, PR_UPDATED_ERROR, REBASE_HINT, NativeStackError; GitHub-native PR stacks for the merge bot: readi… |
| [`.github/scripts/parse_ref.py`](../../../../OSS/pytorch/.github/scripts/parse_ref.py) | Python module; top-level: set_output, main |
| [`.github/scripts/pr-sanity-check.sh`](../../../../OSS/pytorch/.github/scripts/pr-sanity-check.sh) | .sh text/data; first record: set -eou pipefail |
| [`.github/scripts/prepare_vllm_wheels.sh`](../../../../OSS/pytorch/.github/scripts/prepare_vllm_wheels.sh) | .sh text/data; first record: set -eux |
| [`.github/scripts/pytest_cache.py`](../../../../OSS/pytorch/.github/scripts/pytest_cache.py) | Python module; top-level: TEMP_DIR, parse_args, main |
| [`.github/scripts/pytest_caching_utils.py`](../../../../OSS/pytorch/.github/scripts/pytest_caching_utils.py) | Python module; top-level: PYTEST_CACHE_KEY_PREFIX, PYTEST_CACHE_DIR_NAME, BUCKET, LASTFAILED_FILE_PATH, TD_HEURISTIC_PREVIOUSLY_FAILED_ADDITIONAL, ZIP_UPLOAD, CACHE_ZIP_DOWNLOADS |
| [`.github/scripts/report_git_status.sh`](../../../../OSS/pytorch/.github/scripts/report_git_status.sh) | .sh text/data; first record: set -eux |
| [`.github/scripts/rockset_mocks.json.gz`](../../../../OSS/pytorch/.github/scripts/rockset_mocks.json.gz) | Binary asset/fixture (.gz, 213,144 bytes); locate its consumer in adjacent tests, models, or tooling. |
| [`.github/scripts/runner_determinator.py`](../../../../OSS/pytorch/.github/scripts/runner_determinator.py) | Python module; top-level: GITHUB_OUTPUT, GH_OUTPUT_KEY_AMI, GH_OUTPUT_KEY_LABEL_TYPE, GH_OUTPUT_KEY_AMD_SANDBOX_LABEL_TYPE, GH_OUTPUT_KEY_AMD_DPX_LABEL_TYPE, GH_OUTPUT_KEY_SCALE_CONFIG_LABEL_TYPE, GH_OUTPUT_KEY… |
| [`.github/scripts/s390x-ci/README.md`](../../../../OSS/pytorch/.github/scripts/s390x-ci/README.md) | Documentation: Configuring the builder.; Install prerequisites.; Add services.; Download qemu-user-static image; opening: First build s390x builder image `docker.io/pytorch/manylinuxs390x-builder`, using follow… |
| [`.github/scripts/s390x-ci/self-hosted-builder/actions-runner.Dockerfile`](../../../../OSS/pytorch/.github/scripts/s390x-ci/self-hosted-builder/actions-runner.Dockerfile) | .dockerfile text/data; first record: FROM --platform=linux/amd64 docker.io/ubuntu:24.04 as ld-prefix |
| [`.github/scripts/s390x-ci/self-hosted-builder/actions-runner@.service`](../../../../OSS/pytorch/.github/scripts/s390x-ci/self-hosted-builder/actions-runner%40.service) | .service text/data; first record: [Unit] |
| [`.github/scripts/s390x-ci/self-hosted-builder/fs/usr/bin/actions-runner`](../../../../OSS/pytorch/.github/scripts/s390x-ci/self-hosted-builder/fs/usr/bin/actions-runner) | extensionless text/data; first record: set -e -u |
| [`.github/scripts/s390x-ci/self-hosted-builder/fs/usr/bin/entrypoint`](../../../../OSS/pytorch/.github/scripts/s390x-ci/self-hosted-builder/fs/usr/bin/entrypoint) | extensionless text/data; first record: set -e -u |
| [`.github/scripts/s390x-ci/self-hosted-builder/helpers/app_token.sh`](../../../../OSS/pytorch/.github/scripts/s390x-ci/self-hosted-builder/helpers/app_token.sh) | .sh text/data; first record: set -o pipefail |
| [`.github/scripts/s390x-ci/self-hosted-builder/helpers/gh_cat_token.sh`](../../../../OSS/pytorch/.github/scripts/s390x-ci/self-hosted-builder/helpers/gh_cat_token.sh) | .sh text/data; first record: TOKEN_FILE=$1 |
| [`.github/scripts/s390x-ci/self-hosted-builder/helpers/gh_token_generator.sh`](../../../../OSS/pytorch/.github/scripts/s390x-ci/self-hosted-builder/helpers/gh_token_generator.sh) | .sh text/data; first record: SCRIPT_DIR=$(dirname "$0") |
| [`.github/scripts/s390x-ci/self-hosted-builder/podman-patches/podman-25102-backport.patch`](../../../../OSS/pytorch/.github/scripts/s390x-ci/self-hosted-builder/podman-patches/podman-25102-backport.patch) | .patch text/data; first record: diff --git a/cmd/podman/system/prune.go b/cmd/podman/system/prune.go |
| [`.github/scripts/s390x-ci/self-hosted-builder/podman-patches/podman-25245.patch`](../../../../OSS/pytorch/.github/scripts/s390x-ci/self-hosted-builder/podman-patches/podman-25245.patch) | .patch text/data; first record: diff --git a/pkg/rootless/rootless_linux.c b/pkg/rootless/rootless_linux.c |
| [`.github/scripts/s390x-ci/self-hosted-builder/qemu-user-static.service`](../../../../OSS/pytorch/.github/scripts/s390x-ci/self-hosted-builder/qemu-user-static.service) | .service text/data; first record: [Unit] |
| [`.github/scripts/stop_runner_service.sh`](../../../../OSS/pytorch/.github/scripts/stop_runner_service.sh) | .sh text/data; first record: set +e |
| [`.github/scripts/test_check_ci.py`](../../../../OSS/pytorch/.github/scripts/test_check_ci.py) | Python module; top-level: ROOT, WORKFLOWS, TestCheckCI |
| [`.github/scripts/test_cherry_pick.py`](../../../../OSS/pytorch/.github/scripts/test_cherry_pick.py) | Python module; top-level: LANDED, REVERT, OTHER_LANDED, make_repo, make_pr, TestGetMergeCommitSha, TestFindRevertCommitSha |
| [`.github/scripts/test_delete_old_branches.py`](../../../../OSS/pytorch/.github/scripts/test_delete_old_branches.py) | Python module; top-level: TestDeleteTag, TestKeepBranches |
| [`.github/scripts/test_filter_test_configs.py`](../../../../OSS/pytorch/.github/scripts/test_filter_test_configs.py) | Python module; top-level: MOCKED_DISABLED_UNSTABLE_JOBS, MOCKED_PR_INFO, TestConfigFilter |
| [`.github/scripts/test_gitutils.py`](../../../../OSS/pytorch/.github/scripts/test_gitutils.py) | Python module; top-level: BASE_DIR, TestPeekableIterator, TestPattern, TestRetriesDecorator, TestGitRepo, TestGitRepoPush |
| [`.github/scripts/test_greenlight_guard.py`](../../../../OSS/pytorch/.github/scripts/test_greenlight_guard.py) | Python module; top-level: NOW, MERGE_SHA, OTHER_SHA, REPO, make_pr, make_state, evaluate |
| [`.github/scripts/test_greenlight_ledger.py`](../../../../OSS/pytorch/.github/scripts/test_greenlight_ledger.py) | Python module; top-level: LARGE_RUN_ID, LEDGER_TOKEN, REJECTED_TOKEN, _FutureVerdict, make_row, evaluate, LedgerReadTestCase |
| [`.github/scripts/test_greenlight_preflight.py`](../../../../OSS/pytorch/.github/scripts/test_greenlight_preflight.py) | Python module; top-level: IN_WINDOW, OUT_OF_WINDOW, REDISPATCHABLE, SETTLED, TestBlockingReviewers, TestHumanApproval, TestRecencyFilterMirror |
| [`.github/scripts/test_label_utils.py`](../../../../OSS/pytorch/.github/scripts/test_label_utils.py) | Python module; top-level: release_notes_labels, TestLabelUtils |
| [`.github/scripts/test_mergebot_status.py`](../../../../OSS/pytorch/.github/scripts/test_mergebot_status.py) | Python module; top-level: SCRIPTS, WORKFLOWS, TestStatusTag, workflow_jobs, workflow_steps, COMMENT_ID, CANCELED; Tests for mergebot_status.py, and guards that keep mergebot's replies tagged. |
| [`.github/scripts/test_native_stack.py`](../../../../OSS/pytorch/.github/scripts/test_native_stack.py) | Python module; top-level: ORG, PROJECT, TRUNK, GIT_ENV, BOT_NAME, BOT_EMAIL, TRUNK_REF |
| [`.github/scripts/test_pytest_caching_utils.py`](../../../../OSS/pytorch/.github/scripts/test_pytest_caching_utils.py) | Python module; top-level: TestPytestCachingUtils |
| [`.github/scripts/test_runner_determinator.py`](../../../../OSS/pytorch/.github/scripts/test_runner_determinator.py) | Python module; top-level: USER_BRANCH, EXCEPTION_BRANCH, TestRunnerDeterminatorIssueParser, TestRunnerDeterminatorGetRunnerPrefix, TestRunnerDeterminatorAmdSandboxExperiment, TestRunnerDeterminatorAmdDpxExperim… |
| [`.github/scripts/test_time_budget.py`](../../../../OSS/pytorch/.github/scripts/test_time_budget.py) | Python module; top-level: REPO, SCRIPT, WORKFLOW, SKILL, REUSABLE_WORKFLOW, PROJECT_DIR, BASH; Tests for .claude/hooks/claude_code/time-budget.sh and its claude-code.yml wiring. |
| [`.github/scripts/test_trymerge.py`](../../../../OSS/pytorch/.github/scripts/test_trymerge.py) | Python module; top-level: GQL_MOCKS, DRCI_MOCKS, MALFORMED_TEAM_REF, mock_query, mocked_gh_graphql, mocked_drci_classifications, mock_parse_args |
| [`.github/scripts/test_tryrebase.py`](../../../../OSS/pytorch/.github/scripts/test_tryrebase.py) | Python module; top-level: mocked_rev_parse, MAIN_BRANCH, VIABLE_STRICT_BRANCH, FORK_POINT, make_mocked_run_git, TestRebase, merged |
| [`.github/scripts/trymerge.py`](../../../../OSS/pytorch/.github/scripts/trymerge.py) | Python module; top-level: MERGE_IN_PROGRESS_LABEL, MERGE_COMPLETE_LABEL, JobCheckState, JobNameToStateDict, WorkflowCheckState, GH_PR_REVIEWS_FRAGMENT, GH_CHECKSUITES_FRAGMENT |
| [`.github/scripts/trymerge_explainer.py`](../../../../OSS/pytorch/.github/scripts/trymerge_explainer.py) | Python module; top-level: BOT_COMMANDS_WIKI, CIFLOW_LABEL, CIFLOW_TRUNK_LABEL, OFFICE_HOURS_LINK, CONTACT_US, ALTERNATIVES, has_label |
| [`.github/scripts/tryrebase.py`](../../../../OSS/pytorch/.github/scripts/tryrebase.py) | Python module; top-level: VIABLE_STRICT_BRANCH, SAME_SHA_ERROR, parse_args, post_already_uptodate, rebase_onto, rebase_native_stack_onto, rebase_ghstack_onto |
| [`.github/scripts/update_metamates_rule.py`](../../../../OSS/pytorch/.github/scripts/update_metamates_rule.py) | Python module; top-level: MIN_APPROVALS, SINCE, MERGE_RULES, METAMATES_RULE, fetch_metamates, fetch_approvers, collect_other_wildcard_approvers; Update the "Metamates" rule in merge_rules.yaml. |
| [`.github/scripts/upload_aws_ossci.sh`](../../../../OSS/pytorch/.github/scripts/upload_aws_ossci.sh) | .sh text/data; first record: set -euo pipefail |
| [`.github/scripts/wait_for_ssh_to_drain.ps1`](../../../../OSS/pytorch/.github/scripts/wait_for_ssh_to_drain.ps1) | .ps1 text/data; first record: function Get-SSH-Users { |
| [`.github/scripts/windows/build_magma.bat`](../../../../OSS/pytorch/.github/scripts/windows/build_magma.bat) | .bat text/data; first record: @setlocal |
| [`.github/scripts/windows/build_triton.bat`](../../../../OSS/pytorch/.github/scripts/windows/build_triton.bat) | .bat text/data; first record: @echo on |
| [`.github/scripts/windows/install_vs2022.ps1`](../../../../OSS/pytorch/.github/scripts/windows/install_vs2022.ps1) | .ps1 text/data; first record: Set-ItemProperty -Path "HKLM:\\SYSTEM\CurrentControlSet\Control\FileSystem" -Name "LongPathsEnabled" -Value 1 |
| [`.github/templates/common.yml.j2`](../../../../OSS/pytorch/.github/templates/common.yml.j2) | .j2 text/data; first record: {%- set upload_artifact_s3_action = "seemethere/upload-artifact-s3@baba72d0712b404f646cebe0730933554ebce96a # v5.1.0" -%} |
| [`.github/templates/linux_binary_build_workflow.yml.j2`](../../../../OSS/pytorch/.github/templates/linux_binary_build_workflow.yml.j2) | .j2 text/data; first record: {% import 'common.yml.j2' as common %} |
| [`.github/templates/macos_binary_build_workflow.yml.j2`](../../../../OSS/pytorch/.github/templates/macos_binary_build_workflow.yml.j2) | .j2 text/data; first record: {% import 'common.yml.j2' as common %} |
| [`.github/templates/upload.yml.j2`](../../../../OSS/pytorch/.github/templates/upload.yml.j2) | .j2 text/data; first record: {% import 'common.yml.j2' as common %} |
| [`.github/templates/windows_binary_build_workflow.yml.j2`](../../../../OSS/pytorch/.github/templates/windows_binary_build_workflow.yml.j2) | .j2 text/data; first record: {% import 'common.yml.j2' as common %} |

</details>
