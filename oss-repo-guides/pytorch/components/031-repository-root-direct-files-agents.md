# Component 031: repository root / direct files, .agents

> **Pinned snapshot:** [`ec57b6910b07`](https://github.com/pytorch/pytorch/tree/ec57b6910b07c180a33fc6ad614effe5e9772ffd) · **Assigned tracked files:** 85 · **Common types:** `.md` 37, `[no extension]` 18, `.bzl` 8, `.txt` 4, `.json` 3, `.toml` 3, `.ini` 3, `.sh` 2

## Responsibility and collaboration

This repository family supports PyTorch development, packaging or platform integration. Its role is defined by file-level hints and callers that include or execute it.

**Exact scope:** `.`, `.agents/skills/add-op-overload`, `.agents/skills/add-uint-support`, `.agents/skills/aoti-debug`, `.agents/skills/at-dispatch-v2`, `.agents/skills/ci-metrics`, `.agents/skills/cuda-index-width`, `.agents/skills/cuda-streams`, `.agents/skills/deprecate-feature`, `.agents/skills/docstring`, `.agents/skills/document-public-apis`, `.agents/skills/fix-issue`, `.agents/skills/ghstack-ci`, `.agents/skills/metal-kernel`, `.agents/skills/pr-review`, `.agents/skills/pt2-bug-basher`; further path groups are listed below. Each path in the ledger is assigned to this guide exactly once.



## Subsystem flow and neighboring code

**Build and repository tooling flow:** Trace the developer or CI entry point to the script/action, then to its configuration, compiler/build invocation, outputs and failure reporting. Build flags and environment assumptions shape which C++/CUDA code is compiled, so follow them into the CMake/Bazel targets and affected test workflow. Treat vendored content, generated files and binary fixtures according to provenance instead of editing them as ordinary handwritten implementation.

**Scope-specific walk:** The `.agents` files are repository-local task/skill guidance. Treat their workflows as contributor navigation, then verify every proposed action against `AGENTS.md`, `AI_POLICY.md` and the relevant source/build/test owner; they are not runtime code or a substitute for code review.

Use the exact-scope list and role hints below to map its owned files; confirm call edges in the source because directory co-location alone does not establish a runtime dependency. Neighboring routes: [001](../components/001-github-direct-files-issue-template-actions-auto-pr-triage-more.md), [002](../components/002-github-workflows.md), [029](../components/029-repository-root-ci-claude-ctags-d-devcontainer-more.md), [030](../components/030-repository-root-android-binaries-caffe2-cmake.md), [032](../components/032-repository-root-functorch-mypy-plugins-scripts-third-party.md), [078](../components/078-tools-direct-files-alerts-amd-build-autograd-more.md), [079](../components/079-tools-stats-test-testing-torchtlx-more.md) and the matching phase in [repo traversal Phase 0](../README.md#phase-0). These links connect the scope to the generator/runtime/test boundaries; they are not inferred ownership claims.



**Line anchors to open first:**

- [`setup.py` — main](<../../../../OSS/pytorch/setup.py#L50>) · [pinned upstream](https://github.com/pytorch/pytorch/blob/ec57b6910b07c180a33fc6ad614effe5e9772ffd/setup.py#L50)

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
| [`.agents/skills/add-op-overload/SKILL.md`](../../../../OSS/pytorch/.agents/skills/add-op-overload/SKILL.md) | Documentation: Adding an overload to an existing ATen op; Part 1: C++ and codegen (needs a rebuild); Part 2: Python (no rebuild needed); Part 3: Validation checklist for the new overload; opening: --- name: add… |
| [`.agents/skills/add-uint-support/SKILL.md`](../../../../OSS/pytorch/.agents/skills/add-uint-support/SKILL.md) | Documentation: Add Unsigned Integer (uint) Support to Operators; When to use this skill; Quick reference; Type group reference; opening: --- name: add-uint-support description: Add unsigned integer (uint) type … |
| [`.agents/skills/aoti-debug/SKILL.md`](../../../../OSS/pytorch/.agents/skills/aoti-debug/SKILL.md) | Documentation: AOTI Debugging Guide; Error Pattern Routing; Triton Index Out of Bounds; All Other Errors; opening: --- name: aoti-debug description: Debug AOTInductor (AOTI) errors and crashes. Use when encount… |
| [`.agents/skills/aoti-debug/triton-index-out-of-bounds.md`](../../../../OSS/pytorch/.agents/skills/aoti-debug/triton-index-out-of-bounds.md) | Documentation: AOTI Triton Index Out of Bounds Debug Guide; Error Pattern; Key Information from Error; Understanding the Assertion; opening: This guide helps debug AOTI Triton kernel assertion errors with the `… |
| [`.agents/skills/at-dispatch-v2/SKILL.md`](../../../../OSS/pytorch/.agents/skills/at-dispatch-v2/SKILL.md) | Documentation: AT_DISPATCH to AT_DISPATCH_V2 Converter; When to use this skill; Quick reference; Key transformations; opening: --- name: at-dispatch-v2 description: Convert PyTorch AT_DISPATCH macros to AT_DISP… |
| [`.agents/skills/ci-metrics/SKILL.md`](../../../../OSS/pytorch/.agents/skills/ci-metrics/SKILL.md) | Documentation: Requirements; Datasources; CI and Tests; Example Queries; opening: --- name: ci-metrics description: Query PyTorch CI, GitHub Actions, HUD, Grafana, and infrastructure metrics. Use when u… |
| [`.agents/skills/ci-metrics/gcx-wrapper.sh`](../../../../OSS/pytorch/.agents/skills/ci-metrics/gcx-wrapper.sh) | .sh text/data; first record: set -euo pipefail |
| [`.agents/skills/cuda-index-width/SKILL.md`](../../../../OSS/pytorch/.agents/skills/cuda-index-width/SKILL.md) | Documentation: CUDA Index Width in PyTorch; Start with the overflow site; Canonical utilities; Fix patterns; opening: --- name: cuda-index-width description: Choose 32-bit vs 64-bit index math in PyTorch CUDA k… |
| [`.agents/skills/cuda-streams/SKILL.md`](../../../../OSS/pytorch/.agents/skills/cuda-streams/SKILL.md) | Documentation: CUDA Streams and record_stream; opening: --- name: cuda-streams description: Manage tensor lifetimes across CUDA streams and decide whether record_stream is avoi… |
| [`.agents/skills/deprecate-feature/SKILL.md`](../../../../OSS/pytorch/.agents/skills/deprecate-feature/SKILL.md) | Documentation: Deprecations; Deprecate or freeze; Track; Remove or audit; opening: --- name: deprecate-feature description: Deprecate, freeze, or remove PyTorch APIs; choose a removal version, handle won… |
| [`.agents/skills/docstring/SKILL.md`](../../../../OSS/pytorch/.agents/skills/docstring/SKILL.md) | Documentation: PyTorch Docstring Writing Guide; General Principles; Docstring Structure; 1. Function Signature (First Line); opening: --- name: docstring description: Write docstrings for PyTorch functions and … |
| [`.agents/skills/document-public-apis/SKILL.md`](../../../../OSS/pytorch/.agents/skills/document-public-apis/SKILL.md) | Documentation: Document Public APIs; Overview; Instructions; Step 1: Select module groups to document; opening: --- name: document-public-apis description: Document undocumented public APIs in PyTorch by removi… |
| [`.agents/skills/fix-issue/SKILL.md`](../../../../OSS/pytorch/.agents/skills/fix-issue/SKILL.md) | Documentation: Fix PyTorch GitHub Issue; Inputs; Preconditions (run before doing anything else); Fetch the issue; opening: --- name: fix-issue description: Fix bugs reported in PyTorch GitHub issues by reproduc… |
| [`.agents/skills/fix-issue/torch_compile_manual.md`](../../../../OSS/pytorch/.agents/skills/fix-issue/torch_compile_manual.md) | Documentation: torch.compile, the missing manual; Setting expectations; The three regimes of enablement; What you should expect to be compilable; opening: You are here because you want to use [torch.compile](ht… |
| [`.agents/skills/ghstack-ci/SKILL.md`](../../../../OSS/pytorch/.agents/skills/ghstack-ci/SKILL.md) | Documentation: CI for ghstack stacks; Choosing where to run CI; Submitting or updating a stack; Enabling CI and advancing the stack; opening: --- name: ghstack-ci description: Manage CI for PyTorch ghstack stac… |
| [`.agents/skills/metal-kernel/SKILL.md`](../../../../OSS/pytorch/.agents/skills/metal-kernel/SKILL.md) | Documentation: Metal Kernel Writing Guide; Overview; Step 1: Update native_functions.yaml; For New Operators; opening: --- name: metal-kernel description: Write Metal/MPS kernels for PyTorch operators. Use when… |
| [`.agents/skills/pr-review/SKILL.md`](../../../../OSS/pytorch/.agents/skills/pr-review/SKILL.md) | Documentation: PyTorch PR Review Skill; Usage Modes; No Argument; Local CLI Mode; opening: --- name: pr-review description: Review PyTorch pull requests for code quality, security, and backward compatibility. U… |
| [`.agents/skills/pr-review/bc-guidelines.md`](../../../../OSS/pytorch/.agents/skills/pr-review/bc-guidelines.md) | Documentation: Backward Compatibility Guidelines; What Constitutes a BC-Breaking Change; API Changes; Behavioral Changes; opening: This document covers backward compatibility (BC) considerations for PyTorch PR … |
| [`.agents/skills/pr-review/ci-dependencies.md`](../../../../OSS/pytorch/.agents/skills/pr-review/ci-dependencies.md) | Documentation: CI Dependency Guidelines; Why; What to flag; Exempt; opening: This document covers package installs that run inside Linux CI jobs. Apply it whenever a PR changes code that runs in a … |
| [`.agents/skills/pr-review/ci-runner-naming.md`](../../../../OSS/pytorch/.agents/skills/pr-review/ci-runner-naming.md) | Documentation: CI Runner Naming Guidelines; Which Labels This Covers; The Naming Standard; Grammar; opening: This document covers the naming standard for self-hosted CI runner labels in PyTorch PR reviews. Appl… |
| [`.agents/skills/pr-review/review-checklist.md`](../../../../OSS/pytorch/.agents/skills/pr-review/review-checklist.md) | Documentation: PR Review Checklist; Code Quality; Abstractions and Design; API Design; opening: This checklist covers areas that CI cannot check. Skip items related to linting, formatting, type checking, and im… |
| [`.agents/skills/pt2-bug-basher/SKILL.md`](../../../../OSS/pytorch/.agents/skills/pt2-bug-basher/SKILL.md) | Documentation: PT2 Bug Basher; Workflow Summary; Investigation Strategy; Prefer direct tools over meta_codesearch; opening: --- name: pt2-bug-basher disable-model-invocation: true description: Debug PyTorch 2 c… |
| [`.agents/skills/pyrefly-type-coverage/SKILL.md`](../../../../OSS/pytorch/.agents/skills/pyrefly-type-coverage/SKILL.md) | Documentation: Pyrefly Type Coverage Skill; Prerequisites; Step 1: Remove file-level type-check suppressions; pyre-ignore-all-errors; opening: --- name: pyrefly-type-coverage description: Migrate a file to use … |
| [`.agents/skills/scrub-issue/SKILL.md`](../../../../OSS/pytorch/.agents/skills/scrub-issue/SKILL.md) | Documentation: Minimize Issue Reproduction; Tools; Preserving notification subscription state; Security review checklist; opening: --- name: scrub-issue disable-model-invocation: true description: Fetch, analyz… |
| [`.agents/skills/skill-writer/SKILL.md`](../../../../OSS/pytorch/.agents/skills/skill-writer/SKILL.md) | Documentation: Skill Writer; When to use this Skill; Instructions; Step 1: Determine Skill scope; opening: --- name: skill-writer description: Guide users through creating Agent Skills for Claude Code. Use when… |
| [`.agents/skills/triaging-issues/README.md`](../../../../OSS/pytorch/.agents/skills/triaging-issues/README.md) | Documentation: Summary; opening: This is a skill for auto-triaging issues. This is the human side of things :) The pieces of this skill: |
| [`.agents/skills/triaging-issues/SKILL.md`](../../../../OSS/pytorch/.agents/skills/triaging-issues/SKILL.md) | Documentation: PyTorch Issue Triage Skill; Contents; Tools and Output; Labels You Must NEVER Add; opening: --- name: triaging-issues description: Triages GitHub issues by routing to oncall teams, applying label… |
| [`.agents/skills/triaging-issues/distributed-triage-rubric.md`](../../../../OSS/pytorch/.agents/skills/triaging-issues/distributed-triage-rubric.md) | Documentation: Distributed Triage Rubric; 1. Sub-Oncall Routing Rules; `oncall: distributed parallelisms` (default); `oncall: distributed infra`; opening: Detailed guidance for routing distributed issues to a s… |
| [`.agents/skills/triaging-issues/labels.json`](../../../../OSS/pytorch/.agents/skills/triaging-issues/labels.json) | JSON data/config; inspect entries as data/config |
| [`.agents/skills/triaging-issues/pt2-triage-rubric.md`](../../../../OSS/pytorch/.agents/skills/triaging-issues/pt2-triage-rubric.md) | Documentation: PT2 Triage Rubric; 1. Component Isolation - Be Precise, Don't Over-Tag; Dynamo vs Dynamic Shapes; 2. Backend Isolation for Correctness Issues; opening: This rubric guides labeling decisions for P… |
| [`.agents/skills/triaging-issues/templates.json`](../../../../OSS/pytorch/.agents/skills/triaging-issues/templates.json) | JSON data/config; inspect entries as data/config |
| [`.agents/skills/triaging-issues/umbrellas.json`](../../../../OSS/pytorch/.agents/skills/triaging-issues/umbrellas.json) | JSON data/config; inspect entries as data/config |
| [`.bc-linter.yml`](../../../../OSS/pytorch/.bc-linter.yml) | YML data/config; leading keys: version, paths, include, exclude |
| [`.clang-format`](../../../../OSS/pytorch/.clang-format) | extensionless text/data; first record: --- |
| [`.clang-tidy`](../../../../OSS/pytorch/.clang-tidy) | extensionless text/data; first record: --- |
| [`.cmakelintrc`](../../../../OSS/pytorch/.cmakelintrc) | extensionless text/data; first record: filter=-convention/filename,-linelength,-package/consistency,-readability/logic,-readability/mixedcase,-readability/wonkycase,-syntax,-whitespace/eol,+whitespace/extra,-wh… |
| [`.coveragerc`](../../../../OSS/pytorch/.coveragerc) | extensionless text/data; first record: [run] |
| [`.dockerignore`](../../../../OSS/pytorch/.dockerignore) | extensionless text/data; first record: .dmypy.json |
| [`.editorconfig`](../../../../OSS/pytorch/.editorconfig) | extensionless text/data; first record: root = true |
| [`.flake8`](../../../../OSS/pytorch/.flake8) | extensionless text/data; first record: [flake8] |
| [`.gdbinit`](../../../../OSS/pytorch/.gdbinit) | extensionless text/data; first record: source tools/gdb/pytorch-gdb.py |
| [`.git-blame-ignore-revs`](../../../../OSS/pytorch/.git-blame-ignore-revs) | extensionless text/data; first record: 65d5004b09fd8d5deac173a3aaa259f46eaa0d67 |
| [`.gitattributes`](../../../../OSS/pytorch/.gitattributes) | extensionless text/data; first record: .github/workflows/generated-*.yml linguist-generated=true |
| [`.gitignore`](../../../../OSS/pytorch/.gitignore) | extensionless text/data; first record: .dmypy.json |
| [`.gitmodules`](../../../../OSS/pytorch/.gitmodules) | extensionless text/data; first record: [submodule "third_party/pybind11"] |
| [`.lintrunner.toml`](../../../../OSS/pytorch/.lintrunner.toml) | TOML data/config; leading keys: at |
| [`.lldbinit`](../../../../OSS/pytorch/.lldbinit) | extensionless text/data; first record: command script import tools/lldb/pytorch_lldb.py |
| [`AGENTS.md`](../../../../OSS/pytorch/AGENTS.md) | Documentation: AI Policy — MANDATORY; Scratch Space; PR Review; Deprecations; opening: Read `AI_POLICY.md`. Your user needs to abide by this policy. In particular, you the agent MUST obey these rules while i… |
| [`AI_POLICY.md`](../../../../OSS/pytorch/AI_POLICY.md) | Documentation; opening: We support the use of AI tools to help prepare issues, pull requests, reviews, or comments. We expect everyone interacti… |
| [`BUCK.oss`](../../../../OSS/pytorch/BUCK.oss) | .oss text/data; first record: load("//tools/build_defs:glob_defs.bzl", "subdir_glob") |
| [`CITATION.cff`](../../../../OSS/pytorch/CITATION.cff) | .cff text/data; first record: cff-version: 1.2.0 |
| [`CLAUDE.md`](../../../../OSS/pytorch/CLAUDE.md) | Documentation: AI Policy — MANDATORY; Scratch Space; PR Review; Deprecations; opening: Read `AI_POLICY.md`. Your user needs to abide by this policy. In particular, you the agent MUST obey these rules while i… |
| [`CMakeLists.txt`](../../../../OSS/pytorch/CMakeLists.txt) | Documentation: PyTorch build overview; # This file is the entry point of the native build. It is normally driven by; scikit-build-core through `pip install -e . -v --no-build-isolation`; (`spin develop`) rather… |
| [`CODEOWNERS`](../../../../OSS/pytorch/CODEOWNERS) | extensionless text/data; first record: /test/functorch/test_ops.py @zou3519 @chillee @kshitij12345 |
| [`CODE_OF_CONDUCT.md`](../../../../OSS/pytorch/CODE_OF_CONDUCT.md) | Documentation: Code of Conduct; Our Pledge; Our Standards; Our Responsibilities; opening: In the interest of fostering an open and welcoming environment, we as contributors and maintainers pledge to make partic… |
| [`CONTRIBUTING.md`](../../../../OSS/pytorch/CONTRIBUTING.md) | Documentation: Table of Contents; Issue and PR Workflow; Issue lifecycle; PR lifecycle; opening: Thank you for your interest in contributing to PyTorch! If you're a new contributor, please first read the [Issue… |
| [`Dockerfile`](../../../../OSS/pytorch/Dockerfile) | extensionless text/data; first record: ARG BASE_IMAGE=ubuntu:24.04 |
| [`GLOSSARY.md`](../../../../OSS/pytorch/GLOSSARY.md) | Documentation: PyTorch Glossary; Operation and Kernel; ATen; Operation; opening: - [Operation and Kernel](#operation-and-kernel) - [ATen](#aten) - [Operation](#operation) - [Native Operation](#native-o… |
| [`LICENSE`](../../../../OSS/pytorch/LICENSE) | extensionless text/data; first record: From PyTorch: |
| [`Makefile`](../../../../OSS/pytorch/Makefile) | Build/configuration source; key forms: up-env, up-env-cuda, up-env-rocm, up-lint, up_env, up_env_cuda, up_env_rocm, up_lint |
| [`NOTICE`](../../../../OSS/pytorch/NOTICE) | extensionless text/data; first record: ======================================================================= |
| [`OWNERSHIP.yaml`](../../../../OSS/pytorch/OWNERSHIP.yaml) | YAML data/config; leading keys: planned_labels, label_parents, sections, section_notes, protected_codeownership, ownership, name, labels |
| [`README.md`](../../../../OSS/pytorch/README.md) | Documentation: More About PyTorch; A GPU-Ready Tensor Library; Dynamic Neural Networks: Tape-Based Autograd; Python First; opening: ------------------------------------------------------------------------------… |
| [`RELEASE.md`](../../../../OSS/pytorch/RELEASE.md) | Documentation: Releasing PyTorch; Release Compatibility Matrix; PyTorch CUDA Support Matrix; Release Cadence; opening: - [Release Compatibility Matrix](#release-compatibility-matrix) - [PyTorch CUDA Support Mat… |
| [`SECURITY.md`](../../../../OSS/pytorch/SECURITY.md) | Documentation: Security Policy; Reporting Security Issues; Issues That Are Not Security Vulnerabilities; Using PyTorch Securely; opening: - [**Reporting a Vulnerability**](#reporting-a-vulnerability) - [**Issue… |
| [`buckbuild.bzl`](../../../../OSS/pytorch/buckbuild.bzl) | Build/configuration source; key forms: read_bool, _select_if_build_mode_dev, _get_enable_lightweight_dispatch, _get_enable_record_kernel_dtype, get_enable_mobile_dispatch_keys_trimming, get_disable_per_op_profi… |
| [`build.bzl`](../../../../OSS/pytorch/build.bzl) | Build/configuration source; key forms: define_targets, initions |
| [`build_variables.bzl`](../../../../OSS/pytorch/build_variables.bzl) | Build/configuration source; key forms: libtorch_generated_sources, libtorch_sources, glob_libtorch_python_sources |
| [`codex_setup.sh`](../../../../OSS/pytorch/codex_setup.sh) | .sh text/data; first record: set -ex |
| [`defs.bzl`](../../../../OSS/pytorch/defs.bzl) | Build/configuration source; key forms: get_blas_gomp_arch_deps, ault_compiler_flags, get_cpu_parallel_backend_flags, s, s.append, is_cpu_static_dispatch_build |
| [`docker.Makefile`](../../../../OSS/pytorch/docker.Makefile) | .makefile text/data; first record: DOCKER_REGISTRY ?= docker.io |
| [`mkldnn.bzl`](../../../../OSS/pytorch/mkldnn.bzl) | Build/configuration source; key forms: select_mkldnn |
| [`mypy-strict.ini`](../../../../OSS/pytorch/mypy-strict.ini) | .ini text/data; first record: [mypy] |
| [`mypy.ini`](../../../../OSS/pytorch/mypy.ini) | .ini text/data; first record: [mypy] |
| [`pt_ops.bzl`](../../../../OSS/pytorch/pt_ops.bzl) | Build/configuration source; key forms: pt_operator_library, ally_model_yamls, ally_root_ops, ally_training_root_ops, ally_model_versions, ally_model_assets, ally_model_traced_backends, ally_include_all_operator… |
| [`pt_template_srcs.bzl`](../../../../OSS/pytorch/pt_template_srcs.bzl) | Build/configuration source; key forms: aten_ufunc_generated_all_cpu_sources, get_template_source_dict, get_gen_oplist_outs, get_generate_code_bin_outs, get_template_registration_files_outs, get_template_registr… |
| [`pyproject.toml`](../../../../OSS/pytorch/pyproject.toml) | TOML data/config; inspect entries as data/config |
| [`pyrefly.toml`](../../../../OSS/pytorch/pyrefly.toml) | TOML data/config; inspect entries as data/config |
| [`pytest.ini`](../../../../OSS/pytorch/pytest.ini) | .ini text/data; first record: [pytest] |
| [`requirements-build.txt`](../../../../OSS/pytorch/requirements-build.txt) | Documentation: Build System requirements; 1.1.1 is the lower bound; see pyproject.toml for the rationale. |
| [`requirements.txt`](../../../../OSS/pytorch/requirements.txt) | Documentation: Python dependencies required for development; Build System requirements; Install / Development extra requirements |
| [`setup.py`](../../../../OSS/pytorch/setup.py) | Python module; top-level: PIP_INSTALL, FORWARDS, DEPRECATION_NOTICE, main |
| [`ubsan.supp`](../../../../OSS/pytorch/ubsan.supp) | .supp text/data; first record: vptr:pybind11::detail::translate_exception |
| [`ufunc_defs.bzl`](../../../../OSS/pytorch/ufunc_defs.bzl) | Build/configuration source; key forms: aten_ufunc_generated_cpu_sources, aten_ufunc_generated_cpu_kernel_sources, aten_ufunc_generated_cuda_sources |
| [`version.txt`](../../../../OSS/pytorch/version.txt) | Documentation; opening: 2.16.0a0 |

</details>

<!-- OSS_CURRICULUM_BACKLINKS:v1 -->
## Curriculum connections

These readings connect the implementation in this component to its theory and practice. Use the source line in each reading to follow the same behavior back into code.

### Original readings and projects
- [Module 02 — Reproducible Python, CUDA, and Packaging](../../../originals/pytorch-systems-and-deployment-curriculum/modules/02-reproducible-python-cuda-and-packaging.md)

### Combined weekly plans
- [Week 01: Reproducible lab and a useful serving baseline](../../../weeks/week-01.md)
- [Week 37: Regression suite and reproducible release](../../../weeks/week-37.md)
