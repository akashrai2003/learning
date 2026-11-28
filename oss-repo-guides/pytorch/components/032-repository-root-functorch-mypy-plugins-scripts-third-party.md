# Component 032: repository root / functorch, mypy_plugins, scripts, third_party

> **Pinned snapshot:** [`ec57b6910b07`](https://github.com/pytorch/pytorch/tree/ec57b6910b07c180a33fc6ad614effe5e9772ffd) · **Assigned tracked files:** 258 · **Common types:** `.py` 126, `[no extension]` 45, `.md` 20, `.sh` 13, `.rst` 9, `.h` 9, `.ipynb` 8, `.txt` 8

## Responsibility and collaboration

This repository family supports PyTorch development, packaging or platform integration. Its role is defined by file-level hints and callers that include or execute it.

**Exact scope:** `functorch`, `functorch/_src`, `functorch/_src/aot_autograd`, `functorch/_src/eager_transforms`, `functorch/_src/make_functional`, `functorch/_src/vmap`, `functorch/benchmarks`, `functorch/compile`, `functorch/dim`, `functorch/docs`, `functorch/docs/source`, `functorch/docs/source/_static/css`, `functorch/docs/source/_templates`, `functorch/docs/source/_templates/autosummary`, `functorch/docs/source/tutorials`, `functorch/docs/source/tutorials/_src`; further path groups are listed below. Each path in the ledger is assigned to this guide exactly once.



## Subsystem flow and neighboring code

**Build and repository tooling flow:** Trace the developer or CI entry point to the script/action, then to its configuration, compiler/build invocation, outputs and failure reporting. Build flags and environment assumptions shape which C++/CUDA code is compiled, so follow them into the CMake/Bazel targets and affected test workflow. Treat vendored content, generated files and binary fixtures according to provenance instead of editing them as ordinary handwritten implementation.

**Scope-specific walk:** This group combines functorch, typing plugins, scripts and third-party metadata. Follow functorch transforms from Python API to decompositions/dispatch and tests; for tools follow CLI to outputs; for vendor files preserve license/provenance. Components 080–082 and 078–079 contain neighboring runtime/tooling code.

Use the exact-scope list and role hints below to map its owned files; confirm call edges in the source because directory co-location alone does not establish a runtime dependency. Neighboring routes: [001](../components/001-github-direct-files-issue-template-actions-auto-pr-triage-more.md), [002](../components/002-github-workflows.md), [029](../components/029-repository-root-ci-claude-ctags-d-devcontainer-more.md), [030](../components/030-repository-root-android-binaries-caffe2-cmake.md), [031](../components/031-repository-root-direct-files-agents.md), [078](../components/078-tools-direct-files-alerts-amd-build-autograd-more.md), [079](../components/079-tools-stats-test-testing-torchtlx-more.md) and the matching phase in [repo traversal Phase 0](../README.md#phase-0). These links connect the scope to the generator/runtime/test boundaries; they are not inferred ownership claims.



**Line anchors to open first:**

- [`scripts/lintrunner.py` — check_lintrunner_installed](<../../../../OSS/pytorch/scripts/lintrunner.py#L81>) · [pinned upstream](https://github.com/pytorch/pytorch/blob/ec57b6910b07c180a33fc6ad614effe5e9772ffd/scripts/lintrunner.py#L81)
- [`scripts/pr_review/test_emit_row.py` — class TestSafeModel](<../../../../OSS/pytorch/scripts/pr_review/test_emit_row.py#L34>) · [pinned upstream](https://github.com/pytorch/pytorch/blob/ec57b6910b07c180a33fc6ad614effe5e9772ffd/scripts/pr_review/test_emit_row.py#L34)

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
| [`functorch/.gitignore`](../../../../OSS/pytorch/functorch/.gitignore) | extensionless text/data; first record: build/ |
| [`functorch/COMPILE_README.md`](../../../../OSS/pytorch/functorch/COMPILE_README.md) | Documentation: AOT Autograd - Introduction to an experimental compilation feature in Functorch; This simply prints out the FX graph of the forwards and the backwards; You can do whatever you want before and aft… |
| [`functorch/README.md`](../../../../OSS/pytorch/functorch/README.md) | Documentation: functorch; Why composable function transforms?; Install; Installing functorch from source; opening: [**Why functorch?**](#why-composable-function-transforms) \\| [**Install guide**](#install) \\|… |
| [`functorch/__init__.py`](../../../../OSS/pytorch/functorch/__init__.py) | Python module; top-level: __version__ |
| [`functorch/_src/__init__.py`](../../../../OSS/pytorch/functorch/_src/__init__.py) | Python module |
| [`functorch/_src/aot_autograd/__init__.py`](../../../../OSS/pytorch/functorch/_src/aot_autograd/__init__.py) | Python module |
| [`functorch/_src/eager_transforms/__init__.py`](../../../../OSS/pytorch/functorch/_src/eager_transforms/__init__.py) | Python module |
| [`functorch/_src/make_functional/__init__.py`](../../../../OSS/pytorch/functorch/_src/make_functional/__init__.py) | Python module |
| [`functorch/_src/vmap/__init__.py`](../../../../OSS/pytorch/functorch/_src/vmap/__init__.py) | Python module |
| [`functorch/benchmarks/chrome_trace_parser.py`](../../../../OSS/pytorch/functorch/benchmarks/chrome_trace_parser.py) | Python module; top-level: log, get_model_name, get_total_length, main |
| [`functorch/benchmarks/cse.py`](../../../../OSS/pytorch/functorch/benchmarks/cse.py) | Python module; top-level: profile_it, profile_function, g_gpu, inp, f1, fsum, fconcat |
| [`functorch/benchmarks/operator_authoring.py`](../../../../OSS/pytorch/functorch/benchmarks/operator_authoring.py) | Python module; top-level: WRITE_CSV, CUDA, SIZES, NUMBER, REPEAT, nnc_add, nnc_addnorm |
| [`functorch/benchmarks/per_sample_grads.py`](../../../../OSS/pytorch/functorch/benchmarks/per_sample_grads.py) | Python module; top-level: device, batch_size, model_functorch, model_functorch, criterion, images, targets |
| [`functorch/benchmarks/pointwise_scorecard.py`](../../../../OSS/pytorch/functorch/benchmarks/pointwise_scorecard.py) | Python module; top-level: rand, scalar, small, small_2d, small_broadcast, medium, medium_sliced |
| [`functorch/benchmarks/process_scorecard.py`](../../../../OSS/pytorch/functorch/benchmarks/process_scorecard.py) | Python module; top-level: df, ops, nops, pivot_op_shape, pivot_speedups |
| [`functorch/compile/__init__.py`](../../../../OSS/pytorch/functorch/compile/__init__.py) | Python module |
| [`functorch/dim/README.md`](../../../../OSS/pytorch/functorch/dim/README.md) | Documentation: Named Tensors using First-class Dimensions in PyTorch; einsum; rearrange; batching; opening: Named Tensors using First-class Dimensions in PyTorch ================================================… |
| [`functorch/dim/__init__.py`](../../../../OSS/pytorch/functorch/dim/__init__.py) | Python module; top-level: POINTWISE_OPTIMIZE, DOT_OPTIMIZED, _n_dims_created, _relevant_op, handle_from_tensor, _create_dim, dims |
| [`functorch/dim/_dim_entry.py`](../../../../OSS/pytorch/functorch/dim/_dim_entry.py) | Python module; top-level: DimEntry, ndim_of_levels, _match_levels |
| [`functorch/dim/_enable_all_layers.py`](../../../../OSS/pytorch/functorch/dim/_enable_all_layers.py) | Python module; top-level: EnableAllLayers |
| [`functorch/dim/_getsetitem.py`](../../../../OSS/pytorch/functorch/dim/_getsetitem.py) | Python module; top-level: _safe_index, IndexingInfo, has_dims, _bind_dims_to_size, slice_to_tuple, extractIndices, getitem |
| [`functorch/dim/_order.py`](../../../../OSS/pytorch/functorch/dim/_order.py) | Python module; top-level: _wrap_dim, order |
| [`functorch/dim/_py_inst_decoder.py`](../../../../OSS/pytorch/functorch/dim/_py_inst_decoder.py) | Python module; top-level: _PyInstDecoder |
| [`functorch/dim/_tensor_info.py`](../../../../OSS/pytorch/functorch/dim/_tensor_info.py) | Python module; top-level: TensorInfo |
| [`functorch/dim/_wrap.py`](../../../../OSS/pytorch/functorch/dim/_wrap.py) | Python module; top-level: handle_from_tensor, WrappedOperator, _wrap_dim, _wrap_dims, patched_dim_method, _wrap, call_torch_function; Python implementation of function wrapping functionality for functorch.dim. |
| [`functorch/dim/magic_trace.py`](../../../../OSS/pytorch/functorch/dim/magic_trace.py) | Python module; top-level: magic_trace |
| [`functorch/dim/op_properties.py`](../../../../OSS/pytorch/functorch/dim/op_properties.py) | Python module; top-level: tensor_magic_methods, pointwise_magic_methods_with_reverse, pointwise_magic_methods, pointwise_methods, pointwise |
| [`functorch/dim/wrap_type.py`](../../../../OSS/pytorch/functorch/dim/wrap_type.py) | Python module; top-level: FUNC_TYPES, PROPERTY_TYPES, _py_wrap_method, wrap_type |
| [`functorch/docs/.gitignore`](../../../../OSS/pytorch/functorch/docs/.gitignore) | extensionless text/data; first record: node_modules/ |
| [`functorch/docs/Makefile`](../../../../OSS/pytorch/functorch/docs/Makefile) | Build/configuration source; controls build or generated targets |
| [`functorch/docs/README.md`](../../../../OSS/pytorch/functorch/docs/README.md) | Documentation: Build Locally; Deploy; opening: functorch docs build -------------------- |
| [`functorch/docs/source/_static/css/custom.css`](../../../../OSS/pytorch/functorch/docs/source/_static/css/custom.css) | Empty or comment-only .css file; retained for build, tooling, or test structure. |
| [`functorch/docs/source/_templates/autosummary/class.rst`](../../../../OSS/pytorch/functorch/docs/source/_templates/autosummary/class.rst) | Documentation; opening: .. role:: hidden :class: hidden-section .. currentmodule:: {{ module }} |
| [`functorch/docs/source/_templates/classtemplate.rst`](../../../../OSS/pytorch/functorch/docs/source/_templates/classtemplate.rst) | Documentation; opening: .. role:: hidden :class: hidden-section .. currentmodule:: {{ module }} |
| [`functorch/docs/source/aot_autograd.rst`](../../../../OSS/pytorch/functorch/docs/source/aot_autograd.rst) | Documentation: Compilation APIs (experimental); Partitioners (experimental); Compilers (experimental); opening: functorch.compile (experimental) ================================ |
| [`functorch/docs/source/batch_norm.rst`](../../../../OSS/pytorch/functorch/docs/source/batch_norm.rst) | Documentation: Patching Batch Norm; What's happening?; How to fix; opening: Patching Batch Norm =================== |
| [`functorch/docs/source/conf.py`](../../../../OSS/pytorch/functorch/docs/source/conf.py) | Python module; top-level: RELEASE, extensions, numpydoc_show_class_members, autosectionlabel_prefix_document, nb_execution_mode, katex_prerender, napoleon_use_ivar |
| [`functorch/docs/source/docutils.conf`](../../../../OSS/pytorch/functorch/docs/source/docutils.conf) | .conf text/data; first record: [html writers] |
| [`functorch/docs/source/experimental.rst`](../../../../OSS/pytorch/functorch/docs/source/experimental.rst) | Documentation: Experimental Function Transforms; opening: functorch.experimental ====================== |
| [`functorch/docs/source/functorch.rst`](../../../../OSS/pytorch/functorch/docs/source/functorch.rst) | Documentation: Function Transforms; Utilities for working with torch.nn.Modules; opening: functorch ========= |
| [`functorch/docs/source/index.rst`](../../../../OSS/pytorch/functorch/docs/source/index.rst) | Documentation: What are composable function transforms?; Why composable function transforms?; Read More; opening: :github_url: https://github.com/pytorch/functorch |
| [`functorch/docs/source/install.rst`](../../../../OSS/pytorch/functorch/docs/source/install.rst) | Documentation: Install functorch; Colab; Nightly; Previous Versions; opening: Install functorch ================= |
| [`functorch/docs/source/tutorials/_src/plot_ensembling.py`](../../../../OSS/pytorch/functorch/docs/source/tutorials/_src/plot_ensembling.py) | Python module; top-level: SimpleCNN, device, num_models, data, targets, models, minibatches; ========================== Model ensembling ========================== This example illustrates how to vectorize mode… |
| [`functorch/docs/source/tutorials/_src/plot_jacobians_and_hessians.py`](../../../../OSS/pytorch/functorch/docs/source/tutorials/_src/plot_jacobians_and_hessians.py) | Python module; top-level: predict, D, weight, bias, x, xp, unit_vectors; ============================= Jacobians, hessians, and more ============================= Computing jacobians or hessians are useful in a… |
| [`functorch/docs/source/tutorials/_src/plot_per_sample_gradients.py`](../../../../OSS/pytorch/functorch/docs/source/tutorials/_src/plot_per_sample_gradients.py) | Python module; top-level: SimpleCNN, loss_fn, device, num_models, batch_size, data, targets; ========================== Per-sample-gradients ========================== What is it? |
| [`functorch/docs/source/tutorials/aot_autograd_optimizations.ipynb`](../../../../OSS/pytorch/functorch/docs/source/tutorials/aot_autograd_optimizations.ipynb) | .ipynb text/data; first record: { |
| [`functorch/docs/source/tutorials/ensembling.ipynb`](../../../../OSS/pytorch/functorch/docs/source/tutorials/ensembling.ipynb) | .ipynb text/data; first record: { |
| [`functorch/docs/source/tutorials/jacobians_hessians.ipynb`](../../../../OSS/pytorch/functorch/docs/source/tutorials/jacobians_hessians.ipynb) | .ipynb text/data; first record: { |
| [`functorch/docs/source/tutorials/minifier.ipynb`](../../../../OSS/pytorch/functorch/docs/source/tutorials/minifier.ipynb) | .ipynb text/data; first record: { |
| [`functorch/docs/source/tutorials/neural_tangent_kernels.ipynb`](../../../../OSS/pytorch/functorch/docs/source/tutorials/neural_tangent_kernels.ipynb) | .ipynb text/data; first record: { |
| [`functorch/docs/source/tutorials/per_sample_grads.ipynb`](../../../../OSS/pytorch/functorch/docs/source/tutorials/per_sample_grads.ipynb) | .ipynb text/data; first record: { |
| [`functorch/docs/source/tutorials/whirlwind_tour.ipynb`](../../../../OSS/pytorch/functorch/docs/source/tutorials/whirlwind_tour.ipynb) | .ipynb text/data; first record: { |
| [`functorch/docs/source/ux_limitations.rst`](../../../../OSS/pytorch/functorch/docs/source/ux_limitations.rst) | Documentation: UX Limitations; General limitations; Randomness; opening: .. currentmodule:: functorch |
| [`functorch/einops/__init__.py`](../../../../OSS/pytorch/functorch/einops/__init__.py) | Python module; top-level: __all__ |
| [`functorch/einops/_parsing.py`](../../../../OSS/pytorch/functorch/einops/_parsing.py) | Python module; top-level: _ellipsis, AnonymousAxis, ParsedExpression, parse_pattern, validate_rearrange_expressions, comma_separate; Adapted from https://github.com/arogozhnikov/einops/blob/36c7bb16e57d6e57f8f3… |
| [`functorch/einops/rearrange.py`](../../../../OSS/pytorch/functorch/einops/rearrange.py) | Python module; top-level: __all__, _create_rearrange_callable, rearrange |
| [`functorch/examples/.gitignore`](../../../../OSS/pytorch/functorch/examples/.gitignore) | extensionless text/data; first record: cifar10/ |
| [`functorch/examples/compilation/README.md`](../../../../OSS/pytorch/functorch/examples/compilation/README.md) | Documentation: Compilation Examples; opening: &gt; **WARNING**: Compilation is currently very experimental and example here don't work out of the box with functorch |
| [`functorch/examples/compilation/eager_fusion.py`](../../../../OSS/pytorch/functorch/examples/compilation/eager_fusion.py) | Python module; top-level: a, b, f, fw_compiler, bw_compiler, compiled_f, iters |
| [`functorch/examples/compilation/fuse_module.py`](../../../../OSS/pytorch/functorch/examples/compilation/fuse_module.py) | Python module; top-level: nop, fw_compiler, bw_compiler, fw_compiler, bw_compiler, run, Foo |
| [`functorch/examples/compilation/linear_train.py`](../../../../OSS/pytorch/functorch/examples/compilation/linear_train.py) | Python module; top-level: bench, Foo, batch_size, features, num_layers, inp, mod |
| [`functorch/examples/compilation/simple_function.py`](../../../../OSS/pytorch/functorch/examples/compilation/simple_function.py) | Python module; top-level: f, inp, grad_pt, grad_fx, grad_nnc, bench |
| [`functorch/examples/dp_cifar10/README.md`](../../../../OSS/pytorch/functorch/examples/dp_cifar10/README.md) | Documentation: Differential Privacy with ResNet18; Differential Privacy; Opacus; Example; opening: [Original differential privacy paper](https://people.csail.mit.edu/asmith/PS/sensitivity-tcc-final.pdf) [JAX-ba… |
| [`functorch/examples/dp_cifar10/cifar10_opacus.py`](../../../../OSS/pytorch/functorch/examples/dp_cifar10/cifar10_opacus.py) | Python module; top-level: logger, save_checkpoint, accuracy, train, test, main, parse_args; Runs CIFAR10 training with differential privacy. |
| [`functorch/examples/dp_cifar10/cifar10_transforms.py`](../../../../OSS/pytorch/functorch/examples/dp_cifar10/cifar10_transforms.py) | Python module; top-level: logger, save_checkpoint, accuracy, compute_norms, clip_and_accumulate_and_add_noise, train, test; Runs CIFAR10 training with differential privacy. |
| [`functorch/examples/ensembling/parallel_train.py`](../../../../OSS/pytorch/functorch/examples/ensembling/parallel_train.py) | Python module; top-level: parser, args, DEVICE, make_spirals, MLPClassifier, loss_fn, model |
| [`functorch/examples/lennard_jones/lennard_jones.py`](../../../../OSS/pytorch/functorch/examples/lennard_jones/lennard_jones.py) | Python module; top-level: sigma, epsilon, lennard_jones, lennard_jones_force, training_size, r, drs |
| [`functorch/examples/maml_omniglot/.gitignore`](../../../../OSS/pytorch/functorch/examples/maml_omniglot/.gitignore) | extensionless text/data; first record: omniglot/ |
| [`functorch/examples/maml_omniglot/README.md`](../../../../OSS/pytorch/functorch/examples/maml_omniglot/README.md) | Documentation: Omniglot MAML examples; opening: In this directory we've provided some examples of training omniglot that reproduce the experiments from [the original MA… |
| [`functorch/examples/maml_omniglot/maml-omniglot-higher.py`](../../../../OSS/pytorch/functorch/examples/maml_omniglot/maml-omniglot-higher.py) | Python module; top-level: main, train, test, plot, Flatten; This example shows how to use higher to do Model Agnostic Meta Learning (MAML) for few-shot Omniglot classification. |
| [`functorch/examples/maml_omniglot/maml-omniglot-ptonly.py`](../../../../OSS/pytorch/functorch/examples/maml_omniglot/maml-omniglot-ptonly.py) | Python module; top-level: main, train, test, plot, Flatten; This example shows how to use higher to do Model Agnostic Meta Learning (MAML) for few-shot Omniglot classification. |
| [`functorch/examples/maml_omniglot/maml-omniglot-transforms.py`](../../../../OSS/pytorch/functorch/examples/maml_omniglot/maml-omniglot-transforms.py) | Python module; top-level: main, loss_for_task, train, test, plot; This example shows how to use higher to do Model Agnostic Meta Learning (MAML) for few-shot Omniglot classification. |
| [`functorch/examples/maml_omniglot/support/omniglot_loaders.py`](../../../../OSS/pytorch/functorch/examples/maml_omniglot/support/omniglot_loaders.py) | Python module; top-level: Omniglot, find_classes, index_classes, OmniglotNShot |
| [`functorch/examples/maml_regression/evjang.py`](../../../../OSS/pytorch/functorch/examples/maml_regression/evjang.py) | Python module; top-level: net, params, opt, alpha, K, losses, num_tasks |
| [`functorch/examples/maml_regression/evjang_transforms.py`](../../../../OSS/pytorch/functorch/examples/maml_regression/evjang_transforms.py) | Python module; top-level: net, params, mse_loss, opt, alpha, K, losses |
| [`functorch/examples/maml_regression/evjang_transforms_module.py`](../../../../OSS/pytorch/functorch/examples/maml_regression/evjang_transforms_module.py) | Python module; top-level: ThreeLayerNet, mse_loss, opt, alpha, K, losses, num_tasks |
| [`functorch/experimental/__init__.py`](../../../../OSS/pytorch/functorch/experimental/__init__.py) | Python module |
| [`functorch/experimental/control_flow.py`](../../../../OSS/pytorch/functorch/experimental/control_flow.py) | Python module |
| [`functorch/experimental/ops.py`](../../../../OSS/pytorch/functorch/experimental/ops.py) | Python module |
| [`functorch/op_analysis/annotated_ops`](../../../../OSS/pytorch/functorch/op_analysis/annotated_ops) | extensionless text/data; first record: data, misc |
| [`functorch/op_analysis/gen_data.py`](../../../../OSS/pytorch/functorch/op_analysis/gen_data.py) | Python module; top-level: get_ops_for_key, gen_data, name_check, full_name_check, remove_suffix, remove_prefix |
| [`functorch/op_analysis/public_api`](../../../../OSS/pytorch/functorch/op_analysis/public_api) | extensionless text/data; first record: __imul__ |
| [`functorch/writing_batching_rules.md`](../../../../OSS/pytorch/functorch/writing_batching_rules.md) | Documentation: How does vmap work?; Basic Batching Rule (unsqueeze); Implementing multiple batching rules with boxed fallbacks or templates; Sidestepping batching rules by decomposing operators; opening: So, yo… |
| [`mypy_plugins/check_mypy_version.py`](../../../../OSS/pytorch/mypy_plugins/check_mypy_version.py) | Python module; top-level: get_correct_mypy_version, plugin |
| [`mypy_plugins/sympy_mypy_plugin.py`](../../../../OSS/pytorch/mypy_plugins/sympy_mypy_plugin.py) | Python module; top-level: SympyPlugin, add_assumptions, plugin |
| [`scripts/README.md`](../../../../OSS/pytorch/scripts/README.md) | Documentation; opening: This directory contains the useful tools. |
| [`scripts/analysis/format_test_csv.py`](../../../../OSS/pytorch/scripts/analysis/format_test_csv.py) | Python module; top-level: parser, args, out, hash; This script takes a pytest CSV file produced by pytest --csv foo.csv and summarizes it into a more minimal CSV that is good for uploading to Google Sheets. |
| [`scripts/analysis/run_test_csv.sh`](../../../../OSS/pytorch/scripts/analysis/run_test_csv.sh) | .sh text/data; first record: set -x |
| [`scripts/auto_pr_triage/README.md`](../../../../OSS/pytorch/scripts/auto_pr_triage/README.md) | Documentation: Auto PR Triage; Goals and non-goals; Design principles; Accepted stale-result risk; opening: Auto PR Triage processes every pull request once it is ready for review. Intake decides whether a pull… |
| [`scripts/auto_pr_triage/__init__.py`](../../../../OSS/pytorch/scripts/auto_pr_triage/__init__.py) | Python module; Auto PR Triage. |
| [`scripts/auto_pr_triage/apply_actions.py`](../../../../OSS/pytorch/scripts/auto_pr_triage/apply_actions.py) | Python module; top-level: REPOSITORY_ROOT, ApplyOutcome, GitHubClient, add_labels, failure_message, execute_action, check_plan_reviewers; Apply a live Auto PR Triage plan produced by the analyze job. |
| [`scripts/auto_pr_triage/assess_intake.py`](../../../../OSS/pytorch/scripts/auto_pr_triage/assess_intake.py) | Python module; top-level: MAX_ENGAGEMENT_CANDIDATES, NON_HUMAN_LOGINS, PASSIVE_TIMELINE_EVENTS, TRIGGER_LABELS, HANDLED_LABELS, UNRENDERED_MARKDOWN_RE, PART_OF_RE; Stage 1: decide whether a pull request is admi… |
| [`scripts/auto_pr_triage/build_ownership_input.py`](../../../../OSS/pytorch/scripts/auto_pr_triage/build_ownership_input.py) | Python module; top-level: REPOSITORY_ROOT, WORKER_POLICY_PATH, MAX_PROMPT_BYTES, MAX_PULL_REQUEST_FILE_PAGES, PULL_REQUEST_FILES_PER_PAGE, fetch_pull_request_files, bounded_files; Stage 2a: build the ownership … |
| [`scripts/auto_pr_triage/codepath_owners.py`](../../../../OSS/pytorch/scripts/auto_pr_triage/codepath_owners.py) | Python module; top-level: PATTERN_PUNCTUATION, glob_regex, matches, _valid_pattern_character, parse_rule, parse_rules, resolve_rule; Resolve the codepath-owner policy and build compact LLM input. |
| [`scripts/auto_pr_triage/github_api.py`](../../../../OSS/pytorch/scripts/auto_pr_triage/github_api.py) | Python module; top-level: MAX_TIMELINE_PAGES, TIMELINE_PAGE_SIZE, SUBMITTED_REVIEW_STATES, run_command, PullRequestRef, GitHubReader, GitHubClient; Read-only GitHub access shared by the Auto PR Triage analysis … |
| [`scripts/auto_pr_triage/identifiers.py`](../../../../OSS/pytorch/scripts/auto_pr_triage/identifiers.py) | Python module; top-level: ACCOUNT_PATTERN, TEAM_SLUG_PATTERN, OWNER_HANDLE_PATTERN, TEAM_OWNER_ID_PATTERN, USER_HANDLE_RE, TEAM_OWNER_ID_RE, CODEPATH_OWNER_RE; Identifier formats and derived names shared by eve… |
| [`scripts/auto_pr_triage/log_transcript.py`](../../../../OSS/pytorch/scripts/auto_pr_triage/log_transcript.py) | Python module; top-level: transcript_messages, main; Print the worker's Claude Code transcript to the job log. |
| [`scripts/auto_pr_triage/overview.mmd`](../../../../OSS/pytorch/scripts/auto_pr_triage/overview.mmd) | .mmd text/data; first record: %% Auto PR Triage user-facing decision flow. |
| [`scripts/auto_pr_triage/overview.svg`](../../../../OSS/pytorch/scripts/auto_pr_triage/overview.svg) | .svg text/data; first record: &lt;svg id="my-svg" width="100%" xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" style="max-width: 1563.11px; background-color: transparent;" viewBox=… |
| [`scripts/auto_pr_triage/plan_actions.py`](../../../../OSS/pytorch/scripts/auto_pr_triage/plan_actions.py) | Python module; top-level: REPOSITORY_ROOT, MAX_LOGGED_OWNER_FILES, ReviewerState, sanitize_log_text, escape_log_fragment, log_json_record, TextStyle; Stage 3: plan the exact GitHub effects of one intake and own… |
| [`scripts/auto_pr_triage/reviewer_state.py`](../../../../OSS/pytorch/scripts/auto_pr_triage/reviewer_state.py) | Python module; top-level: SUBMITTED_REVIEWS_QUERY, fetch_requested_reviewer_handles, fetch_submitted_review_state; Read reviewer state for planning. |
| [`scripts/auto_pr_triage/schemas.py`](../../../../OSS/pytorch/scripts/auto_pr_triage/schemas.py) | Python module; top-level: _matches_type, _from_json, _Record, bounds, json_schema, MAX_HANDOFF_REVIEWERS, MAX_PART_OF_ISSUES; Typed records for every Auto PR Triage stage boundary. |
| [`scripts/auto_pr_triage/step_summary.py`](../../../../OSS/pytorch/scripts/auto_pr_triage/step_summary.py) | Python module; top-level: CODE_ENTITIES, summary_prose, summary_code, summary_diff, print_log_json; Render untrusted text for GitHub step summaries and job logs. |
| [`scripts/auto_pr_triage/tests/__init__.py`](../../../../OSS/pytorch/scripts/auto_pr_triage/tests/__init__.py) | Python module |
| [`scripts/auto_pr_triage/tests/plan_fixtures.py`](../../../../OSS/pytorch/scripts/auto_pr_triage/tests/plan_fixtures.py) | Python module; top-level: WORKFLOW_SHA, HEAD_SHA, REPOSITORY, ownership_config, bypass_intake_match, stage_results, run_args; Shared fixtures for the planning and live apply tests. |
| [`scripts/auto_pr_triage/tests/stage_fixtures.py`](../../../../OSS/pytorch/scripts/auto_pr_triage/tests/stage_fixtures.py) | Python module; top-level: WORKER_POLICY, REPOSITORY, HEAD_SHA, ownership_config, pr_identity, intake_facts, intake_result; Shared fixtures for the intake, ownership, and schema stage tests. |
| [`scripts/auto_pr_triage/tests/test_apply_actions.py`](../../../../OSS/pytorch/scripts/auto_pr_triage/tests/test_apply_actions.py) | Python module; top-level: REPOSITORY_ROOT, ARTIFACTS, GitHubClientTest, MissingActionableIssueTest, PlanExecutionBoundTest, ApplyMainTest |
| [`scripts/auto_pr_triage/tests/test_assess_intake.py`](../../../../OSS/pytorch/scripts/auto_pr_triage/tests/test_assess_intake.py) | Python module; top-level: REPOSITORY, FakePermissionGitHub, GateFactTest, AuthorPermissionTest, MaintainerActivityTest, HandoffReviewerTest, NATIVE_STACK_ON_MAIN |
| [`scripts/auto_pr_triage/tests/test_build_ownership_input.py`](../../../../OSS/pytorch/scripts/auto_pr_triage/tests/test_build_ownership_input.py) | Python module; top-level: PagingGitHub, ChangedFilesTest, WorkerProjectionTest, OwnershipInputMainTest |
| [`scripts/auto_pr_triage/tests/test_codepath_owners.py`](../../../../OSS/pytorch/scripts/auto_pr_triage/tests/test_codepath_owners.py) | Python module; top-level: COMMIT_SHA, PatternTest, ResolutionTest, PolicyLoadingTest, CommandLineTest |
| [`scripts/auto_pr_triage/tests/test_log_transcript.py`](../../../../OSS/pytorch/scripts/auto_pr_triage/tests/test_log_transcript.py) | Python module; top-level: record, LogTranscriptTest |
| [`scripts/auto_pr_triage/tests/test_plan_actions.py`](../../../../OSS/pytorch/scripts/auto_pr_triage/tests/test_plan_actions.py) | Python module; top-level: StageInputTest, CodeownersComparisonTest, PlanOnlyTest, ApplyTriageTest, EngagedReviewerApplyTest, BypassIntakeTest, TeamOwnerReviewersTest |
| [`scripts/auto_pr_triage/tests/test_reviewer_state.py`](../../../../OSS/pytorch/scripts/auto_pr_triage/tests/test_reviewer_state.py) | Python module; top-level: REPOSITORY, ReviewerStateTest |
| [`scripts/auto_pr_triage/tests/test_schemas.py`](../../../../OSS/pytorch/scripts/auto_pr_triage/tests/test_schemas.py) | Python module; top-level: IntakeFactsTest, PullRequestIdentityTest, LLMInputTest, LLMResultTest, owners, concerns, OwnershipResultTest |
| [`scripts/auto_pr_triage/tests/test_trusted_config.py`](../../../../OSS/pytorch/scripts/auto_pr_triage/tests/test_trusted_config.py) | Python module; top-level: REPOSITORY, COMMIT_SHA, LocalOwnershipLoadingTest |
| [`scripts/auto_pr_triage/tests/test_validate_ownership.py`](../../../../OSS/pytorch/scripts/auto_pr_triage/tests/test_validate_ownership.py) | Python module; top-level: codepath_owner_concern, validate, normalize, ownership_result_argv, OwnershipResultMainTest, ActionExecutionTest, ValidationTest |
| [`scripts/auto_pr_triage/trusted_config.py`](../../../../OSS/pytorch/scripts/auto_pr_triage/trusted_config.py) | Python module; top-level: CODEPATH_OWNERS_PATH, EXTRA_OWNERSHIP_METADATA_PATH, TEAM_MEMBERS_PATH, MAX_CODEPATH_OWNERS_BYTES, MAX_CONFIG_BYTES, _load_document, _decode_document; Load the checked-in Auto PR Triag… |
| [`scripts/auto_pr_triage/validate_ownership.py`](../../../../OSS/pytorch/scripts/auto_pr_triage/validate_ownership.py) | Python module; top-level: load_action_execution, write_json, log_analysis_record, is_excerpt_of_patch, evidence_errors, validate_result, build_ownership_result; Stage 2c: validate the LLM's owner suggestions in… |
| [`scripts/auto_pr_triage/worker.md`](../../../../OSS/pytorch/scripts/auto_pr_triage/worker.md) | Documentation: Auto PR Triage Worker; Security boundary; Trusted context; Additive analysis; opening: Suggest only additional owners beyond the immutable codepath owners. Do not decide whether a pull request is… |
| [`scripts/build_host_protoc.sh`](../../../../OSS/pytorch/scripts/build_host_protoc.sh) | .sh text/data; first record: set -e |
| [`scripts/codeowners/check_taxonomy.py`](../../../../OSS/pytorch/scripts/codeowners/check_taxonomy.py) | Python module; top-level: LINTER_CODE, HIERARCHY_MARKER, LABEL_PREFIX, OWNER_PREFIX, SECTION_MARKER, GROUP_PREFIX, FAILURE_GUIDANCE; Check that the proposed CODEOWNERS review surfaces cover every tracked path. |
| [`scripts/codeowners/generate_codeowners.py`](../../../../OSS/pytorch/scripts/codeowners/generate_codeowners.py) | Python module; top-level: SECTION_MARKER, LINTER_CODE, TOP_LEVEL_KEYS, GROUP_KEYS, GITHUB_LABELS, LABEL_RULES, LABEL_RULES_BEGIN; Generate CODEOWNERS and the label_parents rules of .github/label_to_label.yml fr… |
| [`scripts/codeowners/owners.py`](../../../../OSS/pytorch/scripts/codeowners/owners.py) | Python module; top-level: IGNORED_OWNERS, EXCLUDED_DIRECTORIES, TEST_GLOBS, header_owners, collect_test_owners, main; Map test files to header module labels, falling back to CODEOWNERS. |
| [`scripts/compile_tests/common.py`](../../../../OSS/pytorch/scripts/compile_tests/common.py) | Python module; top-level: open_test_results, get_testcases, find, skipped_test, passed_test, key, get_passed_testcases |
| [`scripts/compile_tests/download_reports.py`](../../../../OSS/pytorch/scripts/compile_tests/download_reports.py) | Python module; top-level: CONFIGS, download_reports, parse_workflow_jobs |
| [`scripts/compile_tests/failures_histogram.py`](../../../../OSS/pytorch/scripts/compile_tests/failures_histogram.py) | Python module; top-level: skip_reason, skip_reason_normalized, get_failures, repro, all_tests, failures_histogram, as_issue |
| [`scripts/compile_tests/passrate.py`](../../../../OSS/pytorch/scripts/compile_tests/passrate.py) | Python module; top-level: testcases_by_time, should_exclude, compute_pass_rate |
| [`scripts/compile_tests/update_failures.py`](../../../../OSS/pytorch/scripts/compile_tests/update_failures.py) | Python module; top-level: patch_file, get_intersection_and_outside, update |
| [`scripts/export/update_schema.py`](../../../../OSS/pytorch/scripts/export/update_schema.py) | Python module |
| [`scripts/hud/analyze_failing_jobs.py`](../../../../OSS/pytorch/scripts/hud/analyze_failing_jobs.py) | Python module; top-level: HUD_API, PER_PAGE, SKIPPED_CONCLUSIONS, SIMILARITY_THRESHOLD, is_skipped, is_failure, transpose_grid; Report stats on continuously failing PyTorch CI jobs from the HUD. |
| [`scripts/install_triton_wheel.sh`](../../../../OSS/pytorch/scripts/install_triton_wheel.sh) | .sh text/data; first record: PYTHON="python3" |
| [`scripts/issue_triage_pi/apply_plan.py`](../../../../OSS/pytorch/scripts/issue_triage_pi/apply_plan.py) | Python module; top-level: BOT_TRIAGED, TRIAGE_REVIEW, TRIAGE_BOT, LABELING_DECISIONS, CLOSING_TEMPLATES, REDACTED_LINK, DOWNLOAD_SUFFIXES; Turn a pi issue-triage plan into GitHub effects, and optionally apply t… |
| [`scripts/issue_triage_pi/labels.py`](../../../../OSS/pytorch/scripts/issue_triage_pi/labels.py) | Python module; top-level: SKILLS, TRIAGE_SKILL, DISTRIBUTED, PARALLELISMS, SUB_QUEUES, DISTRIBUTED_MODULES, FORBIDDEN_PATTERNS; Label rules for the issue-triage apply step. |
| [`scripts/issue_triage_pi/test_apply_plan.py`](../../../../OSS/pytorch/scripts/issue_triage_pi/test_apply_plan.py) | Python module; top-level: TEMPLATES, VALID, SCHEMA, effects, PublishTest, SummaryTest, PlanEffectsTest; Behavior of the trusted plan-to-effects mapping for pi issue triage. |
| [`scripts/issue_triage_pi/test_possible_duplicate.py`](../../../../OSS/pytorch/scripts/issue_triage_pi/test_possible_duplicate.py) | Python module; top-level: REPO, SOURCE, TARGET, issue, IssueAPI, PossibleDuplicateTest; Possible-duplicate suggestions through the trusted apply entry point. |
| [`scripts/issue_triage_pi/test_redaction.py`](../../../../OSS/pytorch/scripts/issue_triage_pi/test_redaction.py) | Python module; top-level: NOTICE, RedactionTest; The apply step edits download links, never model-supplied issue prose. |
| [`scripts/issue_triage_pi/test_umbrella_plan.py`](../../../../OSS/pytorch/scripts/issue_triage_pi/test_umbrella_plan.py) | Python module; top-level: REPO, SOURCE, TARGET, VALID, TEMPLATES, issue, plan; Approved umbrella policies at the model-free issue apply boundary. |
| [`scripts/issue_triage_pi/test_workflow_config.py`](../../../../OSS/pytorch/scripts/issue_triage_pi/test_workflow_config.py) | Python module; top-level: ROOT, WORKFLOW, CONFIG, IssueInputTest; Exercise the workflow's issue-input validation without calling GitHub. |
| [`scripts/issue_triage_pi/test_workflow_contract.py`](../../../../OSS/pytorch/scripts/issue_triage_pi/test_workflow_contract.py) | Python module; top-level: ROOT, load_jobs, JOBS, PLAN, ACTION, RUN_SH, PINNED; Security contract for the pi triage workflows and the pi-agent action. |
| [`scripts/jit/log_extract.py`](../../../../OSS/pytorch/scripts/jit/log_extract.py) | Python module; top-level: test_runners, run |
| [`scripts/lint_urls.sh`](../../../../OSS/pytorch/scripts/lint_urls.sh) | .sh text/data; first record: set -euo pipefail |
| [`scripts/lint_xrefs.sh`](../../../../OSS/pytorch/scripts/lint_xrefs.sh) | .sh text/data; first record: set -euo pipefail |
| [`scripts/lintrunner.py`](../../../../OSS/pytorch/scripts/lintrunner.py) | Python module; top-level: find_repo_root, compute_file_hash, read_stored_hash, HOOK_VENV_PATH, get_hook_venv_path, find_hook_venv, check_lintrunner_installed; Wrapper script to run the isolated hook version of … |
| [`scripts/onnx/install-develop.sh`](../../../../OSS/pytorch/scripts/onnx/install-develop.sh) | .sh text/data; first record: set -ex |
| [`scripts/onnx/install.sh`](../../../../OSS/pytorch/scripts/onnx/install.sh) | .sh text/data; first record: set -ex |
| [`scripts/onnx/test.sh`](../../../../OSS/pytorch/scripts/onnx/test.sh) | .sh text/data; first record: set -ex |
| [`scripts/pr_review/.gitignore`](../../../../OSS/pytorch/scripts/pr_review/.gitignore) | extensionless text/data; first record: __pycache__/ |
| [`scripts/pr_review/__init__.py`](../../../../OSS/pytorch/scripts/pr_review/__init__.py) | Python module; Hardened PR review — output sanitizer and telemetry row builder. |
| [`scripts/pr_review/_suite_manifest.py`](../../../../OSS/pytorch/scripts/pr_review/_suite_manifest.py) | Python module; top-level: HERE, EXPECTED_MODULES, modules_by_file, run_this_suite, descendant_packages, TestTheSuiteIsWhole; The suite's own completeness guard, imported by every test module. |
| [`scripts/pr_review/emit_row.py`](../../../../OSS/pytorch/scripts/pr_review/emit_row.py) | Python module; top-level: SCHEMA_VERSION, _MODEL_CHARS, _DETAIL_REJECTED, TERMINAL, env, as_int, as_float; Build the ClickHouse telemetry row for one hardened PR review attempt. |
| [`scripts/pr_review/extract_verdict.py`](../../../../OSS/pytorch/scripts/pr_review/extract_verdict.py) | Python module; top-level: VERDICTS, SEVERITIES, MAX_FINDINGS, MAX_MESSAGE, MAX_SUMMARY, MAX_PATH, MAX_DROPPED_TRACKED; Sanitize the hardened PR review's model output into a publishable verdict. |
| [`scripts/pr_review/fetch_pr_comments.py`](../../../../OSS/pytorch/scripts/pr_review/fetch_pr_comments.py) | Python module; top-level: PER_PAGE, MAX_PAGES, MAX_BODY, MAX_REVIEW_BODY, MAX_PR_BODY_BYTES, MAX_LABELS, MAX_LABEL_BYTES; Collect a pull request's title, description, labels and conversation for the review. |
| [`scripts/pr_review/interdiff.py`](../../../../OSS/pytorch/scripts/pr_review/interdiff.py) | Python module; top-level: NOTE_NO_REVIEW, NOTE_UNAVAILABLE, NOTE_NO_FILES, NOTE_SAME, NOTE_FAILED, NOTE_BASE_ONLY, NOTE_TOO_LARGE; Write the changes the author made since the latest automated review. |
| [`scripts/pr_review/post_review.py`](../../../../OSS/pytorch/scripts/pr_review/post_review.py) | Python module; top-level: MARKER, DEFAULT_AUTHOR, RETRIES, MAX_WAIT, _sleep, API, _BOT_MENTION; Post the hardened PR review's verdict as a native GitHub pull-request review. |
| [`scripts/pr_review/test_emit_row.py`](../../../../OSS/pytorch/scripts/pr_review/test_emit_row.py) | Python module; top-level: TestSafeModel, TestUsageMetricsAppliesIt, TestTokenColumnsCountSubAgents, TestSafeModelIsFullyAnchored, FINDING, TestPublishedFindings, terminal_row; Tests for the telemetry row builde… |
| [`scripts/pr_review/test_extract_verdict.py`](../../../../OSS/pytorch/scripts/pr_review/test_extract_verdict.py) | Python module; top-level: SCRIPT, DIFF, smuggled_secret, ok_payload, TestDiffParsing, TestCharset, TestEncodedBlobs; Tests for the hardened PR review's output sanitizer. |
| [`scripts/pr_review/test_fetch_pr_comments.py`](../../../../OSS/pytorch/scripts/pr_review/test_fetch_pr_comments.py) | Python module; top-level: REPO, PR, ARGV, AUTHOR_CHECK, other_checks, user, FakeApi; Tests for the maintainer-conversation fetcher run by `prepare`. |
| [`scripts/pr_review/test_interdiff.py`](../../../../OSS/pytorch/scripts/pr_review/test_interdiff.py) | Python module; top-level: Repo, TestInterdiff; Tests for interdiff.py: the author's changes since the last review, rebases left out. |
| [`scripts/pr_review/test_post_review.py`](../../../../OSS/pytorch/scripts/pr_review/test_post_review.py) | Python module; top-level: SHA, BLOB, NEW_URL, AUTHOR, WORKFLOW, fell_back, row; Tests for posting the verdict as a native GitHub review. |
| [`scripts/pr_review/test_symlink_scrub.py`](../../../../OSS/pytorch/scripts/pr_review/test_symlink_scrub.py) | Python module; top-level: WORKFLOW, STEP_NAME, scrub_script, ScrubHarness, unfenced_occurrences, _resumes, TestANewlineInAPathCannotReachTheTrustedCheckout; Run the symlink-scrub step's ACTUAL shell against hos… |
| [`scripts/pr_review/test_workflow_contract.py`](../../../../OSS/pytorch/scripts/pr_review/test_workflow_contract.py) | Python module; top-level: HERE, REPO, WORKFLOWS, STAGE1, STAGE2, SUITE_CI, HERE_MANIFEST; Structural contracts on the two hardened-PR-review workflow files. |
| [`scripts/release/README.md`](../../../../OSS/pytorch/scripts/release/README.md) | Documentation: PyTorch release scripts performing branch cut and applying release only changes; Order of Execution; XPU dependency selection; Promoting packages; opening: These are a collection of scripts that … |
| [`scripts/release/apply-release-changes.sh`](../../../../OSS/pytorch/scripts/release/apply-release-changes.sh) | .sh text/data; first record: set -eou pipefail |
| [`scripts/release/cut-release-branch.sh`](../../../../OSS/pytorch/scripts/release/cut-release-branch.sh) | .sh text/data; first record: : ' |
| [`scripts/release_notes/.gitignore`](../../../../OSS/pytorch/scripts/release_notes/.gitignore) | extensionless text/data; first record: results/* |
| [`scripts/release_notes/README.md`](../../../../OSS/pytorch/scripts/release_notes/README.md) | Documentation: Summary; Authentication:; Steps:; Part 1: getting a list of commits; opening: The release_notes Runbook and other supporting docs can be found here: [Release Notes Supporting Docs](https://drive.… |
| [`scripts/release_notes/apply_categories.py`](../../../../OSS/pytorch/scripts/release_notes/apply_categories.py) | Python module; top-level: category_csv, commitlist_csv |
| [`scripts/release_notes/categorize.py`](../../../../OSS/pytorch/scripts/release_notes/categorize.py) | Python module; top-level: Categorizer, main |
| [`scripts/release_notes/classifier.py`](../../../../OSS/pytorch/scripts/release_notes/classifier.py) | Python module; top-level: XLMR_BASE, device, HAS_IMBLEARN, MAX_LEN_FILE, UNKNOWN_TOKEN, truncate_file, build_file_set |
| [`scripts/release_notes/commitlist.py`](../../../../OSS/pytorch/scripts/release_notes/commitlist.py) | Python module; top-level: verbose, Commit, commit_fields, CommitList, create_new, update_existing, rerun_with_new_filters |
| [`scripts/release_notes/common.py`](../../../../OSS/pytorch/scripts/release_notes/common.py) | Python module; top-level: CategoryGroup, frontend_categories, pytorch_2_categories, quantization, distributed, optimizer, aotdispatcher |
| [`scripts/release_notes/explore.ipynb`](../../../../OSS/pytorch/scripts/release_notes/explore.ipynb) | .ipynb text/data; first record: { |
| [`scripts/release_notes/parse_cherry_picks.py`](../../../../OSS/pytorch/scripts/release_notes/parse_cherry_picks.py) | Python module; top-level: logger, parse_issue_url, gh_api, fetch_comments, fetch_pr_title, fetch_landed_commit, extract_trunk_prs; Parse cherry-pick comments from a PyTorch GitHub issue and extract trunk PR inf… |
| [`scripts/release_notes/remove_cherry_picks.py`](../../../../OSS/pytorch/scripts/release_notes/remove_cherry_picks.py) | Python module; top-level: logger, main; Remove cherry-picked commits from a commitlist CSV. |
| [`scripts/release_notes/requirements.txt`](../../../../OSS/pytorch/scripts/release_notes/requirements.txt) | Documentation; opening: PyGithub tqdm |
| [`scripts/release_notes/test_release_notes.py`](../../../../OSS/pytorch/scripts/release_notes/test_release_notes.py) | Python module; top-level: TestCommitList |
| [`scripts/setup_hooks.py`](../../../../OSS/pytorch/scripts/setup_hooks.py) | Python module; top-level: scripts_dir, run, which, ensure_uv, repo_root, venv_dir, hooks_dir; Bootstrap Git pre‑push hook with isolated virtual environment. |
| [`scripts/write_metallib_headers.py`](../../../../OSS/pytorch/scripts/write_metallib_headers.py) | Python module; top-level: write_metallib_headers; Used by CMake to transform *.metal into *_metallib.h. |
| [`third_party/BUCK.oss`](../../../../OSS/pytorch/third_party/BUCK.oss) | .oss text/data; first record: load("//third_party:glog.buck.bzl", "define_glog") |
| [`third_party/FP16`](../../../../OSS/pytorch/third_party/FP16) | Tracked path; file unavailable in this checkout. |
| [`third_party/FXdiv`](../../../../OSS/pytorch/third_party/FXdiv) | Tracked path; file unavailable in this checkout. |
| [`third_party/NVTX`](../../../../OSS/pytorch/third_party/NVTX) | Tracked path; file unavailable in this checkout. |
| [`third_party/README.md`](../../../../OSS/pytorch/third_party/README.md) | Documentation; opening: This folder contains vendored copies of third-party libraries that we use. |
| [`third_party/VulkanMemoryAllocator`](../../../../OSS/pytorch/third_party/VulkanMemoryAllocator) | Tracked path; file unavailable in this checkout. |
| [`third_party/XNNPACK`](../../../../OSS/pytorch/third_party/XNNPACK) | Tracked path; file unavailable in this checkout. |
| [`third_party/aiter`](../../../../OSS/pytorch/third_party/aiter) | Tracked path; file unavailable in this checkout. |
| [`third_party/benchmark`](../../../../OSS/pytorch/third_party/benchmark) | Tracked path; file unavailable in this checkout. |
| [`third_party/composable_kernel`](../../../../OSS/pytorch/third_party/composable_kernel) | Tracked path; file unavailable in this checkout. |
| [`third_party/concurrentqueue/README.md`](../../../../OSS/pytorch/third_party/concurrentqueue/README.md) | Documentation: How to update moodycamel; Why not a submodule; Original source; opening: To update the moodycamel directory with the latest files from the concurrentqueue repository, run the following command: |
| [`third_party/concurrentqueue/moodycamel/LICENSE.md`](../../../../OSS/pytorch/third_party/concurrentqueue/moodycamel/LICENSE.md) | Documentation; opening: This license file applies to everything in this repository except that which is explicitly annotated as being written by… |
| [`third_party/concurrentqueue/moodycamel/concurrentqueue.h`](../../../../OSS/pytorch/third_party/concurrentqueue/moodycamel/concurrentqueue.h) | C/C++ source/header; notable declarations: const_numeric_max, ConcurrentQueueDefaultTraits, ProducerToken, ConsumerToken, ConcurrentQueueTests, ConcurrentQueueProducerTypelessBase, nomove_if, ThreadExitNotifier |
| [`third_party/concurrentqueue/moodycamel/lightweightsemaphore.h`](../../../../OSS/pytorch/third_party/concurrentqueue/moodycamel/lightweightsemaphore.h) | C/C++ source/header; notable declarations: _SECURITY_ATTRIBUTES, Semaphore, timespec, LightweightSemaphore |
| [`third_party/concurrentqueue/update.sh`](../../../../OSS/pytorch/third_party/concurrentqueue/update.sh) | .sh text/data; first record: mkdir -p moodycamel |
| [`third_party/cpp-httplib`](../../../../OSS/pytorch/third_party/cpp-httplib) | Tracked path; file unavailable in this checkout. |
| [`third_party/cpuinfo`](../../../../OSS/pytorch/third_party/cpuinfo) | Tracked path; file unavailable in this checkout. |
| [`third_party/cudnn_frontend`](../../../../OSS/pytorch/third_party/cudnn_frontend) | Tracked path; file unavailable in this checkout. |
| [`third_party/cutlass`](../../../../OSS/pytorch/third_party/cutlass) | Tracked path; file unavailable in this checkout. |
| [`third_party/dynolog_headers/LICENSE`](../../../../OSS/pytorch/third_party/dynolog_headers/LICENSE) | extensionless text/data; first record: MIT License |
| [`third_party/dynolog_headers/dynolog/src/ipcfabric/Endpoint.h`](../../../../OSS/pytorch/third_party/dynolog_headers/dynolog/src/ipcfabric/Endpoint.h) | C/C++ source/header; notable declarations: Payload, EndPointCtxt, sockaddr_un, msghdr, EndPoint, cmsghdr |
| [`third_party/dynolog_headers/dynolog/src/ipcfabric/FabricManager.h`](../../../../OSS/pytorch/third_party/dynolog_headers/dynolog/src/ipcfabric/FabricManager.h) | C/C++ source/header; notable declarations: Metadata, Message, FabricManager |
| [`third_party/dynolog_headers/dynolog/src/ipcfabric/Utils.h`](../../../../OSS/pytorch/third_party/dynolog_headers/dynolog/src/ipcfabric/Utils.h) | C/C++ source/header; notable declarations: LibkinetoContext, LibkinetoRequest |
| [`third_party/dynolog_headers/vendor_dynolog.sh`](../../../../OSS/pytorch/third_party/dynolog_headers/vendor_dynolog.sh) | .sh text/data; first record: set -euo pipefail |
| [`third_party/dynolog_headers/version.txt`](../../../../OSS/pytorch/third_party/dynolog_headers/version.txt) | Documentation; opening: https://github.com/facebookincubator/dynolog.git d2ffe0a4e3acace628db49974246b66fc3e85fb1 |
| [`third_party/eigen_pin.txt`](../../../../OSS/pytorch/third_party/eigen_pin.txt) | Documentation; opening: 5.0.1 |
| [`third_party/fbgemm`](../../../../OSS/pytorch/third_party/fbgemm) | Tracked path; file unavailable in this checkout. |
| [`third_party/flash-attention`](../../../../OSS/pytorch/third_party/flash-attention) | Tracked path; file unavailable in this checkout. |
| [`third_party/flatbuffers`](../../../../OSS/pytorch/third_party/flatbuffers) | Tracked path; file unavailable in this checkout. |
| [`third_party/fmt`](../../../../OSS/pytorch/third_party/fmt) | Tracked path; file unavailable in this checkout. |
| [`third_party/gemmlowp/gemmlowp`](../../../../OSS/pytorch/third_party/gemmlowp/gemmlowp) | Tracked path; file unavailable in this checkout. |
| [`third_party/generate-cpuinfo-wrappers.py`](../../../../OSS/pytorch/third_party/generate-cpuinfo-wrappers.py) | Python module; top-level: CPUINFO_SOURCES |
| [`third_party/generate-xnnpack-wrappers.py`](../../../../OSS/pytorch/third_party/generate-xnnpack-wrappers.py) | Python module; top-level: BANNER, WRAPPER_SRC_NAMES, SRC_NAMES, IGNORED_SOURCES, handle_singleline_parse, update_sources, gen_wrappers |
| [`third_party/glog.buck.bzl`](../../../../OSS/pytorch/third_party/glog.buck.bzl) | Build/configuration source; key forms: define_glog |
| [`third_party/gloo`](../../../../OSS/pytorch/third_party/gloo) | Tracked path; file unavailable in this checkout. |
| [`third_party/googletest`](../../../../OSS/pytorch/third_party/googletest) | Tracked path; file unavailable in this checkout. |
| [`third_party/ideep`](../../../../OSS/pytorch/third_party/ideep) | Tracked path; file unavailable in this checkout. |
| [`third_party/ittapi`](../../../../OSS/pytorch/third_party/ittapi) | Tracked path; file unavailable in this checkout. |
| [`third_party/kleidiai`](../../../../OSS/pytorch/third_party/kleidiai) | Tracked path; file unavailable in this checkout. |
| [`third_party/llvm-openmp/LICENSE.txt`](../../../../OSS/pytorch/third_party/llvm-openmp/LICENSE.txt) | Documentation: The LLVM Project is under the Apache License v2.0 with LLVM Exceptions:; Software from third parties included in the LLVM Project:; Legacy LLVM License (https://llvm.org/docs/DeveloperPolicy.html… |
| [`third_party/mimalloc`](../../../../OSS/pytorch/third_party/mimalloc) | Tracked path; file unavailable in this checkout. |
| [`third_party/miniz-3.0.2/BUILD.bazel`](../../../../OSS/pytorch/third_party/miniz-3.0.2/BUILD.bazel) | Build/configuration source; controls build or generated targets |
| [`third_party/miniz-3.0.2/ChangeLog.md`](../../../../OSS/pytorch/third_party/miniz-3.0.2/ChangeLog.md) | Documentation: Changelog; 3.0.2; 3.0.1; 3.0.0; opening: - Fix buffer overrun in mz_utf8z_to_widechar on Windows |
| [`third_party/miniz-3.0.2/LICENSE`](../../../../OSS/pytorch/third_party/miniz-3.0.2/LICENSE) | extensionless text/data; first record: Copyright 2013-2014 RAD Game Tools and Valve Software |
| [`third_party/miniz-3.0.2/examples/example1.c`](../../../../OSS/pytorch/third_party/miniz-3.0.2/examples/example1.c) | C/C++ source/header; follow included declarations and callers |
| [`third_party/miniz-3.0.2/examples/example2.c`](../../../../OSS/pytorch/third_party/miniz-3.0.2/examples/example2.c) | C/C++ source/header; follow included declarations and callers |
| [`third_party/miniz-3.0.2/examples/example3.c`](../../../../OSS/pytorch/third_party/miniz-3.0.2/examples/example3.c) | C/C++ source/header; follow included declarations and callers |
| [`third_party/miniz-3.0.2/examples/example4.c`](../../../../OSS/pytorch/third_party/miniz-3.0.2/examples/example4.c) | C/C++ source/header; follow included declarations and callers |
| [`third_party/miniz-3.0.2/examples/example5.c`](../../../../OSS/pytorch/third_party/miniz-3.0.2/examples/example5.c) | C/C++ source/header; follow included declarations and callers |
| [`third_party/miniz-3.0.2/examples/example6.c`](../../../../OSS/pytorch/third_party/miniz-3.0.2/examples/example6.c) | C/C++ source/header; follow included declarations and callers |
| [`third_party/miniz-3.0.2/miniz.c`](../../../../OSS/pytorch/third_party/miniz-3.0.2/miniz.c) | C/C++ source/header; notable declarations: mz_zip_internal_state_tag, tm, MZ_FILE_STAT_STRUCT, utimbuf |
| [`third_party/miniz-3.0.2/miniz.h`](../../../../OSS/pytorch/third_party/miniz-3.0.2/miniz.h) | C/C++ source/header; notable declarations: mz_internal_state, tinfl_decompressor_tag, mz_zip_internal_state_tag |
| [`third_party/miniz-3.0.2/readme.md`](../../../../OSS/pytorch/third_party/miniz-3.0.2/readme.md) | Documentation: Miniz; Usage; Features; Building miniz - Using vcpkg; opening: Miniz is a lossless, high performance data compression library in a single source file that implements the zlib (RFC 195… |
| [`third_party/mslk`](../../../../OSS/pytorch/third_party/mslk) | Tracked path; file unavailable in this checkout. |
| [`third_party/nccl_ep/LICENSE.txt`](../../../../OSS/pytorch/third_party/nccl_ep/LICENSE.txt) | Documentation; opening: Apache License Version 2.0, January 2004 http://www.apache.org/licenses/ |
| [`third_party/nccl_ep/ThirdPartyNotices.txt`](../../../../OSS/pytorch/third_party/nccl_ep/ThirdPartyNotices.txt) | Documentation: Portions of this package are licensed under the MIT License (Copyright (c) 2025 DeepSeek).; NVTX is under the Apache License v2.0 with LLVM Exceptions:; opening: =================================… |
| [`third_party/nccl_ep/pin.txt`](../../../../OSS/pytorch/third_party/nccl_ep/pin.txt) | Documentation; opening: e5789801527d5d8b68ac8c068e769c13857db887 |
| [`third_party/nlohmann`](../../../../OSS/pytorch/third_party/nlohmann) | Tracked path; file unavailable in this checkout. |
| [`third_party/onnx`](../../../../OSS/pytorch/third_party/onnx) | Tracked path; file unavailable in this checkout. |
| [`third_party/perfetto/LICENSE`](../../../../OSS/pytorch/third_party/perfetto/LICENSE) | extensionless text/data; first record: Apache License |
| [`third_party/perfetto/README.md`](../../../../OSS/pytorch/third_party/perfetto/README.md) | Documentation: Perfetto C++ Tracing SDK (vendored amalgamation); Version; Updating; opening: This directory vendors the Perfetto C++ Tracing SDK *amalgamation* -- the two self-contained files `sdk/perfetto.h` a… |
| [`third_party/perfetto/sdk/perfetto.cc`](../../../../OSS/pytorch/third_party/perfetto/sdk/perfetto.cc) | C/C++ source/header; notable declarations: Utsname, SystemInfo, FnvHasher, FnvHash, StringView, std, LineWithOffset, StackString |
| [`third_party/perfetto/sdk/perfetto.h`](../../../../OSS/pytorch/third_party/perfetto/sdk/perfetto.h) | C/C++ source/header; notable declarations: PerfettoBuildFlag, LogLev, LogMessageCallbackArgs, timespec, tm, BufferExhaustedPolicy, ContiguousMemoryRange, PerfettoPbWireType |
| [`third_party/perfetto/update.sh`](../../../../OSS/pytorch/third_party/perfetto/update.sh) | .sh text/data; first record: set -euo pipefail |
| [`third_party/pocketfft`](../../../../OSS/pytorch/third_party/pocketfft) | Tracked path; file unavailable in this checkout. |
| [`third_party/protobuf`](../../../../OSS/pytorch/third_party/protobuf) | Tracked path; file unavailable in this checkout. |
| [`third_party/psimd`](../../../../OSS/pytorch/third_party/psimd) | Tracked path; file unavailable in this checkout. |
| [`third_party/pthreadpool`](../../../../OSS/pytorch/third_party/pthreadpool) | Tracked path; file unavailable in this checkout. |
| [`third_party/pybind11`](../../../../OSS/pytorch/third_party/pybind11) | Tracked path; file unavailable in this checkout. |
| [`third_party/sleef`](../../../../OSS/pytorch/third_party/sleef) | Tracked path; file unavailable in this checkout. |
| [`third_party/sleef.bzl`](../../../../OSS/pytorch/third_party/sleef.bzl) | Build/configuration source; key forms: sleef_cc_library |
| [`third_party/tensorpipe`](../../../../OSS/pytorch/third_party/tensorpipe) | Tracked path; file unavailable in this checkout. |
| [`third_party/valgrind-headers/README.md`](../../../../OSS/pytorch/third_party/valgrind-headers/README.md) | Documentation; opening: This folder contains 2 Valgrind headers, downloaded from https://sourceware.org/git/?p=valgrind.git;a=blob;f=callgrind/c… |
| [`third_party/valgrind-headers/callgrind.h`](../../../../OSS/pytorch/third_party/valgrind-headers/callgrind.h) | C/C++ source/header; follow included declarations and callers |
| [`third_party/valgrind-headers/valgrind.h`](../../../../OSS/pytorch/third_party/valgrind-headers/valgrind.h) | C/C++ source/header; follow included declarations and callers |
| [`third_party/xnnpack.buck.bzl`](../../../../OSS/pytorch/third_party/xnnpack.buck.bzl) | Build/configuration source; key forms: define_xnnpack |
| [`third_party/xnnpack_buck_shim.bzl`](../../../../OSS/pytorch/third_party/xnnpack_buck_shim.bzl) | Build/configuration source; key forms: define_xnnpack_build_src, prod_srcs_for_arch_wrapper, get_xnnpack_headers |
| [`third_party/xnnpack_src_defs.bzl`](../../../../OSS/pytorch/third_party/xnnpack_src_defs.bzl) | Build/configuration source; controls build or generated targets |
| [`third_party/xnnpack_wrapper_defs.bzl`](../../../../OSS/pytorch/third_party/xnnpack_wrapper_defs.bzl) | Build/configuration source; controls build or generated targets |
| [`third_party/xpu.txt`](../../../../OSS/pytorch/third_party/xpu.txt) | Documentation; opening: a3d19fe1787d8d33418f35c15fe07e9c69fdaaa8 |

</details>
