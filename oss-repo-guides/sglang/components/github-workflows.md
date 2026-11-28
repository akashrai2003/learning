# .github: workflows

**Scope:** .github/workflows · **Tracked files:** 135 · **Revision:** 0d311f2508d8

GitHub workflows, actions and policy files enforce automation; trace workflow triggers and secrets/permissions as configuration contracts.

## How the files collaborate

Trace the trigger or command entry, environment variables/secrets, called scripts and generated artifacts. CI configuration is executable control flow: permissions, matrix expansion, conditional skips and failure propagation determine which code is validated.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 135 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [.github/workflows/_diffusion-pr-test-stage.yml :L1-L25](../../../../OSS/sglang/.github/workflows/_diffusion-pr-test-stage.yml#L1-L25) | .yml | Config sections/keys: name, on, env, jobs |
| [.github/workflows/_docker-build-and-publish.yml :L1-L25](../../../../OSS/sglang/.github/workflows/_docker-build-and-publish.yml#L1-L25) | .yml | Config sections/keys: name, on, jobs |
| [.github/workflows/_docker-cleanup-nightly.yml :L1-L25](../../../../OSS/sglang/.github/workflows/_docker-cleanup-nightly.yml#L1-L25) | .yml | Config sections/keys: name, on, jobs |
| [.github/workflows/_npu-pr-test-stage.yml :L1-L25](../../../../OSS/sglang/.github/workflows/_npu-pr-test-stage.yml#L1-L25) | .yml | Config sections/keys: name, on, env, jobs |
| [.github/workflows/_npu-single-node-test-stage.yml :L1-L25](../../../../OSS/sglang/.github/workflows/_npu-single-node-test-stage.yml#L1-L25) | .yml | Config sections/keys: name, on, env, concurrency, jobs |
| [.github/workflows/_pr-test-check-changes.yml :L1-L25](../../../../OSS/sglang/.github/workflows/_pr-test-check-changes.yml#L1-L25) | .yml | Config sections/keys: name, on, jobs |
| [.github/workflows/_pr-test-detect-changes.yml :L1-L25](../../../../OSS/sglang/.github/workflows/_pr-test-detect-changes.yml#L1-L25) | .yml | Config sections/keys: name, on, jobs |
| [.github/workflows/_pr-test-rust-ext-build.yml :L1-L25](../../../../OSS/sglang/.github/workflows/_pr-test-rust-ext-build.yml#L1-L25) | .yml | Config sections/keys: name, on, env, jobs |
| [.github/workflows/_pr-test-sgl-kernel-build.yml :L1-L25](../../../../OSS/sglang/.github/workflows/_pr-test-sgl-kernel-build.yml#L1-L25) | .yml | Config sections/keys: name, on, env, jobs |
| [.github/workflows/_pr-test-sgl-router-build.yml :L1-L25](../../../../OSS/sglang/.github/workflows/_pr-test-sgl-router-build.yml#L1-L25) | .yml | Config sections/keys: name, on, env, jobs |
| [.github/workflows/_pr-test-simulator-cpu.yml :L1-L25](../../../../OSS/sglang/.github/workflows/_pr-test-simulator-cpu.yml#L1-L25) | .yml | Config sections/keys: name, on, env, jobs |
| [.github/workflows/_pr-test-simulator-gpu.yml :L1-L25](../../../../OSS/sglang/.github/workflows/_pr-test-simulator-gpu.yml#L1-L25) | .yml | Config sections/keys: name, on, env, jobs |
| [.github/workflows/_pr-test-stage-cpu.yml :L1-L25](../../../../OSS/sglang/.github/workflows/_pr-test-stage-cpu.yml#L1-L25) | .yml | Config sections/keys: name, on, env, jobs |
| [.github/workflows/_pr-test-stage.yml :L1-L25](../../../../OSS/sglang/.github/workflows/_pr-test-stage.yml#L1-L25) | .yml | Config sections/keys: name, on, env, jobs |
| [.github/workflows/_sgl-router-docker.yml :L1-L25](../../../../OSS/sglang/.github/workflows/_sgl-router-docker.yml#L1-L25) | .yml | Config sections/keys: name, on, jobs |
| [.github/workflows/amd-aiter-scout.yml :L1-L25](../../../../OSS/sglang/.github/workflows/amd-aiter-scout.yml#L1-L25) | .yml | Config sections/keys: name, on, permissions, concurrency, jobs |
| [.github/workflows/amd-ci-job-monitor.yml :L1-L25](../../../../OSS/sglang/.github/workflows/amd-ci-job-monitor.yml#L1-L25) | .yml | Config sections/keys: name, on, concurrency, jobs |
| [.github/workflows/auto-tune.yml :L1-L10](../../../../OSS/sglang/.github/workflows/auto-tune.yml#L1-L10) | .yml | Config sections/keys: name, on, jobs |
| [.github/workflows/bot-bump-docs-version.yml :L1-L25](../../../../OSS/sglang/.github/workflows/bot-bump-docs-version.yml#L1-L25) | .yml | Config sections/keys: name, on, permissions, jobs |
| [.github/workflows/bot-bump-flashinfer-version.yml :L1-L25](../../../../OSS/sglang/.github/workflows/bot-bump-flashinfer-version.yml#L1-L25) | .yml | Config sections/keys: name, on, permissions, jobs |
| [.github/workflows/bot-bump-kernel-version-to-sglang.yml :L1-L25](../../../../OSS/sglang/.github/workflows/bot-bump-kernel-version-to-sglang.yml#L1-L25) | .yml | Config sections/keys: name, on, permissions, jobs |
| [.github/workflows/bot-bump-kernel-version.yml :L1-L25](../../../../OSS/sglang/.github/workflows/bot-bump-kernel-version.yml#L1-L25) | .yml | Config sections/keys: name, on, permissions, jobs |
| [.github/workflows/bot-bump-sgl-amd-mono-version.yml :L1-L25](../../../../OSS/sglang/.github/workflows/bot-bump-sgl-amd-mono-version.yml#L1-L25) | .yml | Config sections/keys: name, on, permissions, jobs |
| [.github/workflows/bot-bump-sglang-version.yml :L1-L25](../../../../OSS/sglang/.github/workflows/bot-bump-sglang-version.yml#L1-L25) | .yml | Config sections/keys: name, on, permissions, jobs |
| [.github/workflows/bot-cherry-pick.yml :L1-L25](../../../../OSS/sglang/.github/workflows/bot-cherry-pick.yml#L1-L25) | .yml | Config sections/keys: name, on, permissions, jobs |
| [.github/workflows/cancel-pr-workflows-on-close.yml :L1-L25](../../../../OSS/sglang/.github/workflows/cancel-pr-workflows-on-close.yml#L1-L25) | .yml | Config sections/keys: name, on, permissions, jobs |
| [.github/workflows/cancel-unfinished-pr-tests.yml :L1-L25](../../../../OSS/sglang/.github/workflows/cancel-unfinished-pr-tests.yml#L1-L25) | .yml | Config sections/keys: name, on, permissions, jobs |
| [.github/workflows/ci-auto-bisect.yml :L1-L25](../../../../OSS/sglang/.github/workflows/ci-auto-bisect.yml#L1-L25) | .yml | Config sections/keys: name, on, permissions, jobs |
| [.github/workflows/ci-coverage-overview.yml :L1-L25](../../../../OSS/sglang/.github/workflows/ci-coverage-overview.yml#L1-L25) | .yml | Config sections/keys: name, on, jobs |
| [.github/workflows/ci-failure-monitor-diffusion-npu.yml :L1-L25](../../../../OSS/sglang/.github/workflows/ci-failure-monitor-diffusion-npu.yml#L1-L25) | .yml | Config sections/keys: name, on, defaults, jobs |
| [.github/workflows/ci-failure-monitor.yml :L1-L25](../../../../OSS/sglang/.github/workflows/ci-failure-monitor.yml#L1-L25) | .yml | Config sections/keys: name, on, concurrency, permissions, jobs |
| [.github/workflows/ci-lark-notify.yml :L1-L25](../../../../OSS/sglang/.github/workflows/ci-lark-notify.yml#L1-L25) | .yml | Config sections/keys: name, on, permissions, env, jobs |
| [.github/workflows/ci-model-inventory.yml :L1-L25](../../../../OSS/sglang/.github/workflows/ci-model-inventory.yml#L1-L25) | .yml | Config sections/keys: name, on, jobs |
| [.github/workflows/ci-permissions-check.yml :L1-L25](../../../../OSS/sglang/.github/workflows/ci-permissions-check.yml#L1-L25) | .yml | Config sections/keys: name, on, permissions, jobs |
| [.github/workflows/ci-scripts-test.yml :L1-L25](../../../../OSS/sglang/.github/workflows/ci-scripts-test.yml#L1-L25) | .yml | Config sections/keys: name, on, permissions, jobs |
| [.github/workflows/close-inactive-issues.yml :L1-L25](../../../../OSS/sglang/.github/workflows/close-inactive-issues.yml#L1-L25) | .yml | Config sections/keys: name, on, permissions, jobs |
| [.github/workflows/close-stale-prs.yml :L1-L25](../../../../OSS/sglang/.github/workflows/close-stale-prs.yml#L1-L25) | .yml | Config sections/keys: name, on, concurrency, permissions, jobs |
| [.github/workflows/coverage-collection-npu.yml :L1-L25](../../../../OSS/sglang/.github/workflows/coverage-collection-npu.yml#L1-L25) | .yml | Config sections/keys: name, on, concurrency, jobs |
| [.github/workflows/cuda-coredump-tracker.yml :L1-L25](../../../../OSS/sglang/.github/workflows/cuda-coredump-tracker.yml#L1-L25) | .yml | Config sections/keys: name, on, permissions, jobs |
| [.github/workflows/diffusion-ci-gt-gen-npu.yml :L1-L25](../../../../OSS/sglang/.github/workflows/diffusion-ci-gt-gen-npu.yml#L1-L25) | .yml | Config sections/keys: name, on, concurrency, permissions, env, jobs |
| [.github/workflows/diffusion-ci-gt-gen.yml :L1-L25](../../../../OSS/sglang/.github/workflows/diffusion-ci-gt-gen.yml#L1-L25) | .yml | Config sections/keys: name, on, concurrency, permissions, env, jobs |
| [.github/workflows/full-test-npu.yml :L1-L25](../../../../OSS/sglang/.github/workflows/full-test-npu.yml#L1-L25) | .yml | Config sections/keys: name, on, concurrency, jobs |
| [.github/workflows/kernel-bench-nightly.yml :L1-L25](../../../../OSS/sglang/.github/workflows/kernel-bench-nightly.yml#L1-L25) | .yml | Config sections/keys: name, on, concurrency, permissions, env, jobs |
| [.github/workflows/labeler.yml :L1-L25](../../../../OSS/sglang/.github/workflows/labeler.yml#L1-L25) | .yml | Config sections/keys: name, on, permissions, jobs |
| [.github/workflows/lint.yml :L1-L25](../../../../OSS/sglang/.github/workflows/lint.yml#L1-L25) | .yml | Config sections/keys: name, on, jobs |
| [.github/workflows/list-active-pr-runs.yml :L1-L25](../../../../OSS/sglang/.github/workflows/list-active-pr-runs.yml#L1-L25) | .yml | Config sections/keys: name, on, permissions, jobs |
| [.github/workflows/mlu-ci-reliability-report.yml :L1-L25](../../../../OSS/sglang/.github/workflows/mlu-ci-reliability-report.yml#L1-L25) | .yml | Config sections/keys: name, on, permissions, concurrency, jobs |
| [.github/workflows/nightly-72-gpu-gb200.yml :L1-L25](../../../../OSS/sglang/.github/workflows/nightly-72-gpu-gb200.yml#L1-L25) | .yml | Config sections/keys: name, on, concurrency, env, jobs |
| [.github/workflows/nightly-amd-mi355x-disagg.yml :L1-L25](../../../../OSS/sglang/.github/workflows/nightly-amd-mi355x-disagg.yml#L1-L25) | .yml | Config sections/keys: name, on, concurrency, env, jobs |
| [.github/workflows/nightly-benchmark-amd.yml :L1-L25](../../../../OSS/sglang/.github/workflows/nightly-benchmark-amd.yml#L1-L25) | .yml | Config sections/keys: name, on, env, concurrency, jobs |
| [.github/workflows/nightly-link-check.yml :L1-L25](../../../../OSS/sglang/.github/workflows/nightly-link-check.yml#L1-L25) | .yml | Config sections/keys: name, on, concurrency, jobs |
| [.github/workflows/nightly-sgl-router-docker.yml :L1-L19](../../../../OSS/sglang/.github/workflows/nightly-sgl-router-docker.yml#L1-L19) | .yml | Config sections/keys: name, on, concurrency, jobs |
| [.github/workflows/nightly-test-amd-miles-rocm10-mi30x.yml :L1-L25](../../../../OSS/sglang/.github/workflows/nightly-test-amd-miles-rocm10-mi30x.yml#L1-L25) | .yml | Config sections/keys: name, on, concurrency, jobs |
| [.github/workflows/nightly-test-amd-miles-rocm10.yml :L1-L25](../../../../OSS/sglang/.github/workflows/nightly-test-amd-miles-rocm10.yml#L1-L25) | .yml | Config sections/keys: name, on, concurrency, jobs |
| [.github/workflows/nightly-test-amd.yml :L1-L25](../../../../OSS/sglang/.github/workflows/nightly-test-amd.yml#L1-L25) | .yml | Config sections/keys: name, on, env, concurrency, jobs |
| [.github/workflows/nightly-test-intel-wheel.yml :L1-L25](../../../../OSS/sglang/.github/workflows/nightly-test-intel-wheel.yml#L1-L25) | .yml | Config sections/keys: name, on, concurrency, permissions, jobs |
| [.github/workflows/nightly-test-intel.yml :L1-L25](../../../../OSS/sglang/.github/workflows/nightly-test-intel.yml#L1-L25) | .yml | Config sections/keys: name, on, concurrency, permissions, jobs |
| [.github/workflows/nightly-test-mlu.yml :L1-L25](../../../../OSS/sglang/.github/workflows/nightly-test-mlu.yml#L1-L25) | .yml | Config sections/keys: name, on, permissions, concurrency, jobs |
| [.github/workflows/nightly-test-musa.yml :L1-L25](../../../../OSS/sglang/.github/workflows/nightly-test-musa.yml#L1-L25) | .yml | Config sections/keys: name, on, concurrency, env, jobs |
| [.github/workflows/nightly-test-npu-e2e-multi-node.yml :L1-L25](../../../../OSS/sglang/.github/workflows/nightly-test-npu-e2e-multi-node.yml#L1-L25) | .yml | Config sections/keys: name, on, concurrency, jobs |
| [.github/workflows/nightly-test-npu.yml :L1-L25](../../../../OSS/sglang/.github/workflows/nightly-test-npu.yml#L1-L25) | .yml | Config sections/keys: name, on, concurrency, jobs |
| [.github/workflows/nightly-test-nvidia.yml :L1-L25](../../../../OSS/sglang/.github/workflows/nightly-test-nvidia.yml#L1-L25) | .yml | Config sections/keys: name, on, concurrency, permissions, jobs |
| [.github/workflows/nightly-test-xeon.yml :L1-L25](../../../../OSS/sglang/.github/workflows/nightly-test-xeon.yml#L1-L25) | .yml | Config sections/keys: name, on, concurrency, jobs |
| [.github/workflows/open-pr-copy-from-oss.yml :L1-L25](../../../../OSS/sglang/.github/workflows/open-pr-copy-from-oss.yml#L1-L25) | .yml | Config sections/keys: name, on, permissions, jobs |
| [.github/workflows/open-pr-copy-to-oss.yml :L1-L25](../../../../OSS/sglang/.github/workflows/open-pr-copy-to-oss.yml#L1-L25) | .yml | Config sections/keys: name, on, permissions, jobs |
| [.github/workflows/patch-docker-dev.yml :L1-L25](../../../../OSS/sglang/.github/workflows/patch-docker-dev.yml#L1-L25) | .yml | Config sections/keys: name, on, concurrency, jobs |
| [.github/workflows/pr-check-comment.yml :L1-L25](../../../../OSS/sglang/.github/workflows/pr-check-comment.yml#L1-L25) | .yml | Config sections/keys: name, on, permissions, concurrency, jobs |
| [.github/workflows/pr-gate.yml :L1-L25](../../../../OSS/sglang/.github/workflows/pr-gate.yml#L1-L25) | .yml | Config sections/keys: on, jobs |
| [.github/workflows/pr-states.yml :L1-L25](../../../../OSS/sglang/.github/workflows/pr-states.yml#L1-L25) | .yml | Config sections/keys: name, on, permissions, concurrency, jobs |
| [.github/workflows/pr-test-amd-extra.yml :L1-L25](../../../../OSS/sglang/.github/workflows/pr-test-amd-extra.yml#L1-L25) | .yml | Config sections/keys: name, on, env, concurrency, permissions, jobs |
| [.github/workflows/pr-test-amd-mori.yml :L1-L25](../../../../OSS/sglang/.github/workflows/pr-test-amd-mori.yml#L1-L25) | .yml | Config sections/keys: name, on, permissions, env, concurrency, jobs |
| [.github/workflows/pr-test-amd.yml :L1-L25](../../../../OSS/sglang/.github/workflows/pr-test-amd.yml#L1-L25) | .yml | Config sections/keys: name, run-name, on, permissions, env, concurrency, jobs |
| [.github/workflows/pr-test-arm64.yml :L1-L25](../../../../OSS/sglang/.github/workflows/pr-test-arm64.yml#L1-L25) | .yml | Config sections/keys: name, on, concurrency, jobs |
| [.github/workflows/pr-test-extra.yml :L1-L25](../../../../OSS/sglang/.github/workflows/pr-test-extra.yml#L1-L25) | .yml | Config sections/keys: name, on, concurrency, env, permissions, jobs |
| [.github/workflows/pr-test-jit-kernel.yml :L1-L25](../../../../OSS/sglang/.github/workflows/pr-test-jit-kernel.yml#L1-L25) | .yml | Config sections/keys: name, on, env, jobs |
| [.github/workflows/pr-test-megakernel.yml :L1-L25](../../../../OSS/sglang/.github/workflows/pr-test-megakernel.yml#L1-L25) | .yml | Config sections/keys: name, run-name, on, permissions, concurrency, jobs |
| [.github/workflows/pr-test-mlu.yml :L1-L25](../../../../OSS/sglang/.github/workflows/pr-test-mlu.yml#L1-L25) | .yml | Config sections/keys: name, on, permissions, concurrency, jobs |
| [.github/workflows/pr-test-mlx.yml :L1-L25](../../../../OSS/sglang/.github/workflows/pr-test-mlx.yml#L1-L25) | .yml | Config sections/keys: name, on, concurrency, jobs |
| [.github/workflows/pr-test-multimodal-gen.yml :L1-L25](../../../../OSS/sglang/.github/workflows/pr-test-multimodal-gen.yml#L1-L25) | .yml | Config sections/keys: name, on, jobs |
| [.github/workflows/pr-test-musa.yml :L1-L25](../../../../OSS/sglang/.github/workflows/pr-test-musa.yml#L1-L25) | .yml | Config sections/keys: name, on, concurrency, jobs |
| [.github/workflows/pr-test-npu.yml :L1-L25](../../../../OSS/sglang/.github/workflows/pr-test-npu.yml#L1-L25) | .yml | Config sections/keys: name, on, env, concurrency, jobs |
| [.github/workflows/pr-test-ppu.yml :L1-L25](../../../../OSS/sglang/.github/workflows/pr-test-ppu.yml#L1-L25) | .yml | Config sections/keys: name, on, concurrency, defaults, env, jobs |
| [.github/workflows/pr-test-rust-exts.yml :L1-L25](../../../../OSS/sglang/.github/workflows/pr-test-rust-exts.yml#L1-L25) | .yml | Config sections/keys: name, on, concurrency, jobs |
| [.github/workflows/pr-test-rust-workspace.yml :L1-L25](../../../../OSS/sglang/.github/workflows/pr-test-rust-workspace.yml#L1-L25) | .yml | Config sections/keys: name, on, concurrency, jobs |
| [.github/workflows/pr-test-sgl-kernel.yml :L1-L25](../../../../OSS/sglang/.github/workflows/pr-test-sgl-kernel.yml#L1-L25) | .yml | Config sections/keys: name, on, env, jobs |
| [.github/workflows/pr-test-sgl-processor.yml :L1-L25](../../../../OSS/sglang/.github/workflows/pr-test-sgl-processor.yml#L1-L25) | .yml | Config sections/keys: name, on, permissions, concurrency, jobs |
| [.github/workflows/pr-test-sgl-router.yml :L1-L25](../../../../OSS/sglang/.github/workflows/pr-test-sgl-router.yml#L1-L25) | .yml | Config sections/keys: name, on, permissions, concurrency, env, jobs |
| [.github/workflows/pr-test-xeon.yml :L1-L25](../../../../OSS/sglang/.github/workflows/pr-test-xeon.yml#L1-L25) | .yml | Config sections/keys: name, on, concurrency, jobs |
| [.github/workflows/pr-test-xpu.yml :L1-L25](../../../../OSS/sglang/.github/workflows/pr-test-xpu.yml#L1-L25) | .yml | Config sections/keys: name, on, concurrency, permissions, jobs |
| [.github/workflows/pr-test.yml :L1-L25](../../../../OSS/sglang/.github/workflows/pr-test.yml#L1-L25) | .yml | Config sections/keys: name, run-name, on, concurrency, env, permissions, jobs |
| [.github/workflows/pr-title.yml :L1-L25](../../../../OSS/sglang/.github/workflows/pr-title.yml#L1-L25) | .yml | Config sections/keys: name, on, permissions, concurrency, jobs |
| [.github/workflows/release-branch-cut.yml :L1-L25](../../../../OSS/sglang/.github/workflows/release-branch-cut.yml#L1-L25) | .yml | Config sections/keys: name, on, permissions, jobs |
| [.github/workflows/release-crate-api-types.yml :L1-L25](../../../../OSS/sglang/.github/workflows/release-crate-api-types.yml#L1-L25) | .yml | Config sections/keys: name, on, permissions, concurrency, jobs |
| [.github/workflows/release-docker-amd-gfx1151-nightly.yml :L1-L25](../../../../OSS/sglang/.github/workflows/release-docker-amd-gfx1151-nightly.yml#L1-L25) | .yml | Config sections/keys: name, on, env, concurrency, permissions, jobs |
| [.github/workflows/release-docker-amd-miles-rocm10-nightly.yml :L1-L25](../../../../OSS/sglang/.github/workflows/release-docker-amd-miles-rocm10-nightly.yml#L1-L25) | .yml | Config sections/keys: name, on, concurrency, jobs |
| [.github/workflows/release-docker-amd-rocm10.yml :L1-L25](../../../../OSS/sglang/.github/workflows/release-docker-amd-rocm10.yml#L1-L25) | .yml | Config sections/keys: name, on, env, concurrency, jobs |
| [.github/workflows/release-docker-amd-rocm720-nightly.yml :L1-L25](../../../../OSS/sglang/.github/workflows/release-docker-amd-rocm720-nightly.yml#L1-L25) | .yml | Config sections/keys: name, on, env, concurrency, jobs |
| [.github/workflows/release-docker-amd.yml :L1-L25](../../../../OSS/sglang/.github/workflows/release-docker-amd.yml#L1-L25) | .yml | Config sections/keys: name, on, jobs |
| [.github/workflows/release-docker-arm64.yml :L1-L25](../../../../OSS/sglang/.github/workflows/release-docker-arm64.yml#L1-L25) | .yml | Config sections/keys: name, on, jobs |
| [.github/workflows/release-docker-ci.yml :L1-L25](../../../../OSS/sglang/.github/workflows/release-docker-ci.yml#L1-L25) | .yml | Config sections/keys: name, on, concurrency, permissions, env, jobs |
| [.github/workflows/release-docker-cu134-nightly.yml :L1-L25](../../../../OSS/sglang/.github/workflows/release-docker-cu134-nightly.yml#L1-L25) | .yml | Config sections/keys: name, on, concurrency, jobs |
| [.github/workflows/release-docker-dev.yml :L1-L25](../../../../OSS/sglang/.github/workflows/release-docker-dev.yml#L1-L25) | .yml | Config sections/keys: name, on, concurrency, jobs |
| [.github/workflows/release-docker-intel-xpu-nightly.yml :L1-L25](../../../../OSS/sglang/.github/workflows/release-docker-intel-xpu-nightly.yml#L1-L25) | .yml | Config sections/keys: name, on, concurrency, permissions, jobs |
| [.github/workflows/release-docker-intel-xpu.yml :L1-L25](../../../../OSS/sglang/.github/workflows/release-docker-intel-xpu.yml#L1-L25) | .yml | Config sections/keys: name, on, permissions, jobs |
| [.github/workflows/release-docker-npu-nightly.yml :L1-L25](../../../../OSS/sglang/.github/workflows/release-docker-npu-nightly.yml#L1-L25) | .yml | Config sections/keys: name, on, concurrency, jobs |
| [.github/workflows/release-docker-npu.yml :L1-L25](../../../../OSS/sglang/.github/workflows/release-docker-npu.yml#L1-L25) | .yml | Config sections/keys: name, on, jobs |
| [.github/workflows/release-docker-xeon.yml :L1-L25](../../../../OSS/sglang/.github/workflows/release-docker-xeon.yml#L1-L25) | .yml | Config sections/keys: name, on, jobs |
| [.github/workflows/release-docker.yml :L1-L25](../../../../OSS/sglang/.github/workflows/release-docker.yml#L1-L25) | .yml | Config sections/keys: name, on, jobs |
| [.github/workflows/release-pypi-nightly.yml :L1-L25](../../../../OSS/sglang/.github/workflows/release-pypi-nightly.yml#L1-L25) | .yml | Config sections/keys: name, on, concurrency, jobs |
| [.github/workflows/release-pypi-pr.yml :L1-L25](../../../../OSS/sglang/.github/workflows/release-pypi-pr.yml#L1-L25) | .yml | Config sections/keys: name, on, concurrency, jobs |
| [.github/workflows/release-pypi.yml :L1-L25](../../../../OSS/sglang/.github/workflows/release-pypi.yml#L1-L25) | .yml | Config sections/keys: name, on, jobs |
| [.github/workflows/release-sgl-router.yml :L1-L25](../../../../OSS/sglang/.github/workflows/release-sgl-router.yml#L1-L25) | .yml | Config sections/keys: name, on, permissions, concurrency, jobs |
| [.github/workflows/release-tag.yml :L1-L25](../../../../OSS/sglang/.github/workflows/release-tag.yml#L1-L25) | .yml | Config sections/keys: name, on, permissions, jobs |
| [.github/workflows/release-whl-deepep-v25.yml :L1-L25](../../../../OSS/sglang/.github/workflows/release-whl-deepep-v25.yml#L1-L25) | .yml | Config sections/keys: name, on, concurrency, env, jobs |
| [.github/workflows/release-whl-deepep.yml :L1-L25](../../../../OSS/sglang/.github/workflows/release-whl-deepep.yml#L1-L25) | .yml | Config sections/keys: name, on, concurrency, env, jobs |
| [.github/workflows/release-whl-deepgemm.yml :L1-L25](../../../../OSS/sglang/.github/workflows/release-whl-deepgemm.yml#L1-L25) | .yml | Config sections/keys: name, on, concurrency, env, jobs |
| [.github/workflows/release-whl-fa3.yml :L1-L25](../../../../OSS/sglang/.github/workflows/release-whl-fa3.yml#L1-L25) | .yml | Config sections/keys: name, on, concurrency, env, jobs |
| [.github/workflows/release-whl-flashmla.yml :L1-L25](../../../../OSS/sglang/.github/workflows/release-whl-flashmla.yml#L1-L25) | .yml | Config sections/keys: name, on, concurrency, env, jobs |
| [.github/workflows/release-whl-kernel-xpu.yml :L1-L25](../../../../OSS/sglang/.github/workflows/release-whl-kernel-xpu.yml#L1-L25) | .yml | Config sections/keys: name, on, concurrency, jobs |
| [.github/workflows/release-whl-kernel.yml :L1-L25](../../../../OSS/sglang/.github/workflows/release-whl-kernel.yml#L1-L25) | .yml | Config sections/keys: name, on, concurrency, jobs |
| [.github/workflows/rerun-test.yml :L1-L25](../../../../OSS/sglang/.github/workflows/rerun-test.yml#L1-L25) | .yml | Config sections/keys: name, run-name, on, env, permissions, jobs |
| [.github/workflows/retag-docker.yml :L1-L25](../../../../OSS/sglang/.github/workflows/retag-docker.yml#L1-L25) | .yml | Config sections/keys: name, on, jobs |
| [.github/workflows/run-cpu-ci.yml :L1-L25](../../../../OSS/sglang/.github/workflows/run-cpu-ci.yml#L1-L25) | .yml | Config sections/keys: name, run-name, on, concurrency, permissions, jobs |
| [.github/workflows/runner-utilization.yml :L1-L25](../../../../OSS/sglang/.github/workflows/runner-utilization.yml#L1-L25) | .yml | Config sections/keys: name, on, concurrency, jobs |
| [.github/workflows/seed-rust-ext-cache.yml :L1-L25](../../../../OSS/sglang/.github/workflows/seed-rust-ext-cache.yml#L1-L25) | .yml | Config sections/keys: name, on, concurrency, permissions, jobs |
| [.github/workflows/seed-sgl-router-cache.yml :L1-L25](../../../../OSS/sglang/.github/workflows/seed-sgl-router-cache.yml#L1-L25) | .yml | Config sections/keys: name, on, concurrency, permissions, jobs |
| [.github/workflows/slash-command-handler.yml :L1-L25](../../../../OSS/sglang/.github/workflows/slash-command-handler.yml#L1-L25) | .yml | Config sections/keys: name, on, permissions, jobs |
| [.github/workflows/stress-test.yml :L1-L25](../../../../OSS/sglang/.github/workflows/stress-test.yml#L1-L25) | .yml | Config sections/keys: name, on, jobs |
| [.github/workflows/sync-lmsys-sglang-blogs.yml :L1-L25](../../../../OSS/sglang/.github/workflows/sync-lmsys-sglang-blogs.yml#L1-L25) | .yml | Config sections/keys: name, on, permissions, jobs |
| [.github/workflows/test-amd-mi35x-spur.yml :L1-L25](../../../../OSS/sglang/.github/workflows/test-amd-mi35x-spur.yml#L1-L25) | .yml | Config sections/keys: name, on, env, concurrency, jobs |
| [.github/workflows/trivy-scan-dev.yml :L1-L25](../../../../OSS/sglang/.github/workflows/trivy-scan-dev.yml#L1-L25) | .yml | Config sections/keys: name, on, jobs |
| [.github/workflows/weekly-test-cpu.yml :L1-L25](../../../../OSS/sglang/.github/workflows/weekly-test-cpu.yml#L1-L25) | .yml | Config sections/keys: name, on, concurrency, permissions, jobs |
| [.github/workflows/weekly-test-nvidia.yml :L1-L25](../../../../OSS/sglang/.github/workflows/weekly-test-nvidia.yml#L1-L25) | .yml | Config sections/keys: name, on, concurrency, permissions, jobs |
| [.github/workflows/weekly-update-est-time.yml :L1-L25](../../../../OSS/sglang/.github/workflows/weekly-update-est-time.yml#L1-L25) | .yml | Config sections/keys: name, on, permissions, jobs |
| [.github/workflows/xpu-ci-job-monitor.yml :L1-L25](../../../../OSS/sglang/.github/workflows/xpu-ci-job-monitor.yml#L1-L25) | .yml | Config sections/keys: name, on, concurrency, permissions, jobs |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
