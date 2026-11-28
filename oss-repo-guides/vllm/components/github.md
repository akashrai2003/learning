# .Github

**Repository:** vLLM · **Pinned revision:** [`d9c167204953cfa654e512b96453524f756e64e6`](https://github.com/vllm-project/vllm/tree/d9c167204953cfa654e512b96453524f756e64e6) · **Tracked files:** 53

## Component responsibility

This guide groups the tracked files owned by `.github` (or this directory’s direct files) into one study unit. Read the files as a connected subsystem: locate the public or local entry point, identify the state it creates and mutates, follow calls into adjacent components, and finish at the tests/build/configuration that enforce its contract. The repository-wide process and request path is in the [vLLM traversal README](../README.md).

## File-by-file map

Each row links to a real source line when the file has a discoverable declaration; the name/docstring note helps you choose what to read first. For every implementation file, continue beyond the first symbol to its callers, helpers, error path, and nearest test.

| Tracked file | Entry symbols / file role |
|---|---|
| [`.github/CODEOWNERS#L1`](../../../../OSS/vllm/.github/CODEOWNERS#L1) | Tracked support artifact; identify its producer, consumer, provenance, and whether it is source, generated data, or binary content. |
| [`.github/CODE_OF_CONDUCT.md#L1`](../../../../OSS/vllm/.github/CODE_OF_CONDUCT.md#L1) | Documentation contract or contributor workflow; connect its promises to the implementation and tests. |
| [`.github/CONTRIBUTING.md#L1`](../../../../OSS/vllm/.github/CONTRIBUTING.md#L1) | Documentation contract or contributor workflow; connect its promises to the implementation and tests. |
| [`.github/FUNDING.yml#L1`](../../../../OSS/vllm/.github/FUNDING.yml#L1) | Configuration consumed by its adjacent build, runtime, or CI entry point; identify the reader and the default/override semantics. |
| [`.github/ISSUE_TEMPLATE/100-documentation.yml#L1`](../../../../OSS/vllm/.github/ISSUE_TEMPLATE/100-documentation.yml#L1) | Configuration consumed by its adjacent build, runtime, or CI entry point; identify the reader and the default/override semantics. |
| [`.github/ISSUE_TEMPLATE/200-installation.yml#L1`](../../../../OSS/vllm/.github/ISSUE_TEMPLATE/200-installation.yml#L1) | Configuration consumed by its adjacent build, runtime, or CI entry point; identify the reader and the default/override semantics. |
| [`.github/ISSUE_TEMPLATE/300-usage.yml#L1`](../../../../OSS/vllm/.github/ISSUE_TEMPLATE/300-usage.yml#L1) | Configuration consumed by its adjacent build, runtime, or CI entry point; identify the reader and the default/override semantics. |
| [`.github/ISSUE_TEMPLATE/400-bug-report.yml#L1`](../../../../OSS/vllm/.github/ISSUE_TEMPLATE/400-bug-report.yml#L1) | Configuration consumed by its adjacent build, runtime, or CI entry point; identify the reader and the default/override semantics. |
| [`.github/ISSUE_TEMPLATE/450-ci-failure.yml#L1`](../../../../OSS/vllm/.github/ISSUE_TEMPLATE/450-ci-failure.yml#L1) | Configuration consumed by its adjacent build, runtime, or CI entry point; identify the reader and the default/override semantics. |
| [`.github/ISSUE_TEMPLATE/500-feature-request.yml#L1`](../../../../OSS/vllm/.github/ISSUE_TEMPLATE/500-feature-request.yml#L1) | Configuration consumed by its adjacent build, runtime, or CI entry point; identify the reader and the default/override semantics. |
| [`.github/ISSUE_TEMPLATE/700-performance-discussion.yml#L1`](../../../../OSS/vllm/.github/ISSUE_TEMPLATE/700-performance-discussion.yml#L1) | Configuration consumed by its adjacent build, runtime, or CI entry point; identify the reader and the default/override semantics. |
| [`.github/ISSUE_TEMPLATE/750-RFC.yml#L1`](../../../../OSS/vllm/.github/ISSUE_TEMPLATE/750-RFC.yml#L1) | Configuration consumed by its adjacent build, runtime, or CI entry point; identify the reader and the default/override semantics. |
| [`.github/ISSUE_TEMPLATE/config.yml#L1`](../../../../OSS/vllm/.github/ISSUE_TEMPLATE/config.yml#L1) | Configuration consumed by its adjacent build, runtime, or CI entry point; identify the reader and the default/override semantics. |
| [`.github/PULL_REQUEST_TEMPLATE.md#L1`](../../../../OSS/vllm/.github/PULL_REQUEST_TEMPLATE.md#L1) | Documentation contract or contributor workflow; connect its promises to the implementation and tests. |
| [`.github/actionlint.yaml#L1`](../../../../OSS/vllm/.github/actionlint.yaml#L1) | Configuration consumed by its adjacent build, runtime, or CI entry point; identify the reader and the default/override semantics. |
| [`.github/codecov.yml#L1`](../../../../OSS/vllm/.github/codecov.yml#L1) | Configuration consumed by its adjacent build, runtime, or CI entry point; identify the reader and the default/override semantics. |
| [`.github/dependabot.yml#L1`](../../../../OSS/vllm/.github/dependabot.yml#L1) | Configuration consumed by its adjacent build, runtime, or CI entry point; identify the reader and the default/override semantics. |
| [`.github/mergify.yml#L1`](../../../../OSS/vllm/.github/mergify.yml#L1) | Configuration consumed by its adjacent build, runtime, or CI entry point; identify the reader and the default/override semantics. |
| [`.github/scale-config.yml#L1`](../../../../OSS/vllm/.github/scale-config.yml#L1) | Configuration consumed by its adjacent build, runtime, or CI entry point; identify the reader and the default/override semantics. |
| [`.github/workflows/_reusable-add-label-automerge.yml#L1`](../../../../OSS/vllm/.github/workflows/_reusable-add-label-automerge.yml#L1) | Configuration consumed by its adjacent build, runtime, or CI entry point; identify the reader and the default/override semantics. |
| [`.github/workflows/_reusable-notify-ci-authorized.yml#L1`](../../../../OSS/vllm/.github/workflows/_reusable-notify-ci-authorized.yml#L1) | Configuration consumed by its adjacent build, runtime, or CI entry point; identify the reader and the default/override semantics. |
| [`.github/workflows/_reusable-pre-commit.yml#L1`](../../../../OSS/vllm/.github/workflows/_reusable-pre-commit.yml#L1) | Configuration consumed by its adjacent build, runtime, or CI entry point; identify the reader and the default/override semantics. |
| [`.github/workflows/_reusable-record-ci-approval.yml#L1`](../../../../OSS/vllm/.github/workflows/_reusable-record-ci-approval.yml#L1) | Configuration consumed by its adjacent build, runtime, or CI entry point; identify the reader and the default/override semantics. |
| [`.github/workflows/_reusable-rocm-image-cache.yml#L1`](../../../../OSS/vllm/.github/workflows/_reusable-rocm-image-cache.yml#L1) | Configuration consumed by its adjacent build, runtime, or CI entry point; identify the reader and the default/override semantics. |
| [`.github/workflows/_reusable-run-ci-command.yml#L1`](../../../../OSS/vllm/.github/workflows/_reusable-run-ci-command.yml#L1) | Configuration consumed by its adjacent build, runtime, or CI entry point; identify the reader and the default/override semantics. |
| [`.github/workflows/add_label_automerge.yml#L1`](../../../../OSS/vllm/.github/workflows/add_label_automerge.yml#L1) | Configuration consumed by its adjacent build, runtime, or CI entry point; identify the reader and the default/override semantics. |
| [`.github/workflows/buf.yml#L1`](../../../../OSS/vllm/.github/workflows/buf.yml#L1) | Configuration consumed by its adjacent build, runtime, or CI entry point; identify the reader and the default/override semantics. |
| [`.github/workflows/ci-command-tests.yml#L1`](../../../../OSS/vllm/.github/workflows/ci-command-tests.yml#L1) | Configuration consumed by its adjacent build, runtime, or CI entry point; identify the reader and the default/override semantics. |
| [`.github/workflows/issue_autolabel.yml#L1`](../../../../OSS/vllm/.github/workflows/issue_autolabel.yml#L1) | Configuration consumed by its adjacent build, runtime, or CI entry point; identify the reader and the default/override semantics. |
| [`.github/workflows/macos-smoke-test.yml#L1`](../../../../OSS/vllm/.github/workflows/macos-smoke-test.yml#L1) | Configuration consumed by its adjacent build, runtime, or CI entry point; identify the reader and the default/override semantics. |
| [`.github/workflows/matchers/actionlint.json#L1`](../../../../OSS/vllm/.github/workflows/matchers/actionlint.json#L1) | Configuration consumed by its adjacent build, runtime, or CI entry point; identify the reader and the default/override semantics. |
| [`.github/workflows/matchers/markdownlint.json#L1`](../../../../OSS/vllm/.github/workflows/matchers/markdownlint.json#L1) | Configuration consumed by its adjacent build, runtime, or CI entry point; identify the reader and the default/override semantics. |
| [`.github/workflows/matchers/mypy.json#L1`](../../../../OSS/vllm/.github/workflows/matchers/mypy.json#L1) | Configuration consumed by its adjacent build, runtime, or CI entry point; identify the reader and the default/override semantics. |
| [`.github/workflows/matchers/shellcheck.json#L1`](../../../../OSS/vllm/.github/workflows/matchers/shellcheck.json#L1) | Configuration consumed by its adjacent build, runtime, or CI entry point; identify the reader and the default/override semantics. |
| [`.github/workflows/new_pr_bot.yml#L1`](../../../../OSS/vllm/.github/workflows/new_pr_bot.yml#L1) | Configuration consumed by its adjacent build, runtime, or CI entry point; identify the reader and the default/override semantics. |
| [`.github/workflows/notify-ci-authorized.yml#L1`](../../../../OSS/vllm/.github/workflows/notify-ci-authorized.yml#L1) | Configuration consumed by its adjacent build, runtime, or CI entry point; identify the reader and the default/override semantics. |
| [`.github/workflows/pip-compile-drift.yml#L1`](../../../../OSS/vllm/.github/workflows/pip-compile-drift.yml#L1) | Configuration consumed by its adjacent build, runtime, or CI entry point; identify the reader and the default/override semantics. |
| [`.github/workflows/pr-title.yml#L1`](../../../../OSS/vllm/.github/workflows/pr-title.yml#L1) | Configuration consumed by its adjacent build, runtime, or CI entry point; identify the reader and the default/override semantics. |
| [`.github/workflows/pre-commit.yml#L1`](../../../../OSS/vllm/.github/workflows/pre-commit.yml#L1) | Configuration consumed by its adjacent build, runtime, or CI entry point; identify the reader and the default/override semantics. |
| [`.github/workflows/proto-crate.yml#L1`](../../../../OSS/vllm/.github/workflows/proto-crate.yml#L1) | Configuration consumed by its adjacent build, runtime, or CI entry point; identify the reader and the default/override semantics. |
| [`.github/workflows/recipes-preview.yml#L1`](../../../../OSS/vllm/.github/workflows/recipes-preview.yml#L1) | Configuration consumed by its adjacent build, runtime, or CI entry point; identify the reader and the default/override semantics. |
| [`.github/workflows/recipes.yml#L1`](../../../../OSS/vllm/.github/workflows/recipes.yml#L1) | Configuration consumed by its adjacent build, runtime, or CI entry point; identify the reader and the default/override semantics. |
| [`.github/workflows/record-ci-approval.yml#L1`](../../../../OSS/vllm/.github/workflows/record-ci-approval.yml#L1) | Configuration consumed by its adjacent build, runtime, or CI entry point; identify the reader and the default/override semantics. |
| [`.github/workflows/rocm-image-cache.yml#L1`](../../../../OSS/vllm/.github/workflows/rocm-image-cache.yml#L1) | Configuration consumed by its adjacent build, runtime, or CI entry point; identify the reader and the default/override semantics. |
| [`.github/workflows/run-ci-command.yml#L1`](../../../../OSS/vllm/.github/workflows/run-ci-command.yml#L1) | Configuration consumed by its adjacent build, runtime, or CI entry point; identify the reader and the default/override semantics. |
| [`.github/workflows/scripts/build.sh#L1`](../../../../OSS/vllm/.github/workflows/scripts/build.sh#L1) | Tracked support artifact; identify its producer, consumer, provenance, and whether it is source, generated data, or binary content. |
| [`.github/workflows/scripts/create_release.js#L1`](../../../../OSS/vllm/.github/workflows/scripts/create_release.js#L1) | Tracked support artifact; identify its producer, consumer, provenance, and whether it is source, generated data, or binary content. |
| [`.github/workflows/scripts/cuda-install.sh#L1`](../../../../OSS/vllm/.github/workflows/scripts/cuda-install.sh#L1) | Tracked support artifact; identify its producer, consumer, provenance, and whether it is source, generated data, or binary content. |
| [`.github/workflows/scripts/env.sh#L1`](../../../../OSS/vllm/.github/workflows/scripts/env.sh#L1) | Tracked support artifact; identify its producer, consumer, provenance, and whether it is source, generated data, or binary content. |
| [`.github/workflows/scripts/pytorch-install.sh#L1`](../../../../OSS/vllm/.github/workflows/scripts/pytorch-install.sh#L1) | Tracked support artifact; identify its producer, consumer, provenance, and whether it is source, generated data, or binary content. |
| [`.github/workflows/scripts/run_ci_command.py#L127`](../../../../OSS/vllm/.github/workflows/scripts/run_ci_command.py#L127) | Return the commits that trusted reviewers' latest reviews approved. **Symbols:** `ApiError` (L127), `__init__` (L128), `CiPreparationError` (L133), `rate_limit_jitter` (L137), `HttpTransport` (L141), `__init__` (L142), `request` (L153), `_error_message` (L206). |
| [`.github/workflows/scripts/test_run_ci_command.py#L65`](../../../../OSS/vllm/.github/workflows/scripts/test_run_ci_command.py#L65) | A CI build of PR #42 that a write user requested and that pushed a stack. **Symbols:** `make_pr` (L65), `make_event` (L85), `FakeGitHub` (L99), `__init__` (L100), `get_commits_behind_base` (L129), `get_pr` (L133), `get_permission` (L139), `list_pulls_for_commit` (L142). |
| [`.github/workflows/stale.yml#L1`](../../../../OSS/vllm/.github/workflows/stale.yml#L1) | Configuration consumed by its adjacent build, runtime, or CI entry point; identify the reader and the default/override semantics. |

## Read the component as a system

1. Start from the file that accepts the component’s input: route/CLI, engine request, model/config loader, operator wrapper, or build target. Write down the exact input type and which validation belongs here.
2. Follow the main implementation symbol into the next owner. Record state before and after, allocations/ownership, synchronization, errors, and observable output.
3. Pair each behavior with the closest test. For CUDA/native code, also trace Python/custom-op registration, CMake source selection, architecture guards, and fallback behavior.
4. Return to the [repository traversal](../README.md) to connect this local module to the full request lifecycle. Read repository `AGENTS.md` before changing a domain; this guide performs no build or tests.

## Questions to answer while reading

- Which invariant does this component own, and which neighboring layer assumes it?
- What happens for unsupported dtype/shape/device, missing dependency, cancellation, and partial failure?
- Which values are borrowed, copied, persisted, sent over IPC, or freed here?
- Which test fails if its public or cross-process contract changes?

**Coverage ledger:** 53 tracked paths at `d9c167204953cfa654e512b96453524f756e64e6` are assigned to this page. A file is understood only after you have read its full implementation or identified its generated/binary/vendor provenance and followed its producer/consumer.
