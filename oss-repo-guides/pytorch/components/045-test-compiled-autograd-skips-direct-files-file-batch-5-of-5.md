# Component 045: test/compiled_autograd_skips / direct files (file batch 5 of 5)

> **Pinned snapshot:** [`ec57b6910b07`](https://github.com/pytorch/pytorch/tree/ec57b6910b07c180a33fc6ad614effe5e9772ffd) · **Assigned tracked files:** 13 · **Common types:** `.test_select_cpu` 1, `.test_sigmoid_cpu` 1, `.test_slice_cpu` 1, `.test_stack_cpu` 1, `.test_sub_cpu` 1, `.test_threshold_cpu` 1, `.test_trace_cpu` 1, `.test_unrelated_output_cpu` 1

## Responsibility and collaboration

This is executable contract or test support. Pair each implementation test with the matching `torch/`, `aten/`, `c10/` or `torch/csrc/` owner. Fixtures and skip/expected-failure records describe coverage constraints; they are not kernels.

**Exact scope:** `test/compiled_autograd_skips`. This is file batch 5 of 5 from a larger flat family. Each path in the ledger is assigned to this guide exactly once.



## Subsystem flow and neighboring code

**Compiler test expectation registry flow:** These entries are test-selection metadata rather than implementation. A marker filename encodes the owning test class and method; `torch/testing/_internal/dynamo_test_failures.py` reads the directories and builds expected-failure/skip sets, and `common_utils.py` applies the corresponding decorator. To understand a marker, find the named test body and implementation path it exercises; when behavior changes, fix or update the test before changing its marker, then check for overlap between categories.

**Scope-specific walk:** This shard contains compiled-autograd skip markers: each empty filename identifies a test class and method. The loader enumerates these names, and `common_utils` conditionally wraps the test so compiled autograd is disabled while the test still runs. Resolve the test name in its owning suite and use the focused compiled-autograd suite; do not interpret a marker as a passing result.

This page is an inventory shard of a larger marker corpus, not a separate runtime subsystem; the numbered batch split is for navigation and exact path ownership only. Neighboring routes: [038](../components/038-test-dynamo-error-messages-expect-export-more.md), [041](../components/041-test-compiled-autograd-skips-direct-files-file-batch-1-of-5.md), [048](../components/048-test-dynamo-expected-failures-direct-files-file-batch-1-of-12.md), [060](../components/060-test-dynamo-skips-direct-files-file-batch-1-of-14.md), [074](../components/074-test-inductor-direct-files-cpp-extension-backends.md), [076](../components/076-test-inductor-expected-failures-direct-files-file-batch-1-of-2.md), [087](../components/087-torch-testing-utils.md) and the matching phase in [repo traversal Phase 10](../README.md#phase-10). These links connect the scope to the generator/runtime/test boundaries; they are not inferred ownership claims.


**Line anchors to open first:**

- [`torch/testing/_internal/dynamo_test_failures.py` — directory loading and marker sets](<../../../../OSS/pytorch/torch/testing/_internal/dynamo_test_failures.py#L95>) · [pinned upstream](https://github.com/pytorch/pytorch/blob/ec57b6910b07c180a33fc6ad614effe5e9772ffd/torch/testing/_internal/dynamo_test_failures.py#L95)
- [`torch/testing/_internal/common_utils.py` — test wrapper application](<../../../../OSS/pytorch/torch/testing/_internal/common_utils.py#L4505>) · [pinned upstream](https://github.com/pytorch/pytorch/blob/ec57b6910b07c180a33fc6ad614effe5e9772ffd/torch/testing/_internal/common_utils.py#L4505)
- [`test/inductor/test_compiled_autograd.py` — compiled-autograd focused suite](<../../../../OSS/pytorch/test/inductor/test_compiled_autograd.py#L1>) · [pinned upstream](https://github.com/pytorch/pytorch/blob/ec57b6910b07c180a33fc6ad614effe5e9772ffd/test/inductor/test_compiled_autograd.py#L1)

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
| [`test/compiled_autograd_skips/TestVmapBatchedGradientLegacyDeviceCPU.test_select_cpu`](../../../../OSS/pytorch/test/compiled_autograd_skips/TestVmapBatchedGradientLegacyDeviceCPU.test_select_cpu) | Empty or comment-only .test_select_cpu file; retained for build, tooling, or test structure. |
| [`test/compiled_autograd_skips/TestVmapBatchedGradientLegacyDeviceCPU.test_sigmoid_cpu`](../../../../OSS/pytorch/test/compiled_autograd_skips/TestVmapBatchedGradientLegacyDeviceCPU.test_sigmoid_cpu) | Empty or comment-only .test_sigmoid_cpu file; retained for build, tooling, or test structure. |
| [`test/compiled_autograd_skips/TestVmapBatchedGradientLegacyDeviceCPU.test_slice_cpu`](../../../../OSS/pytorch/test/compiled_autograd_skips/TestVmapBatchedGradientLegacyDeviceCPU.test_slice_cpu) | Empty or comment-only .test_slice_cpu file; retained for build, tooling, or test structure. |
| [`test/compiled_autograd_skips/TestVmapBatchedGradientLegacyDeviceCPU.test_stack_cpu`](../../../../OSS/pytorch/test/compiled_autograd_skips/TestVmapBatchedGradientLegacyDeviceCPU.test_stack_cpu) | Empty or comment-only .test_stack_cpu file; retained for build, tooling, or test structure. |
| [`test/compiled_autograd_skips/TestVmapBatchedGradientLegacyDeviceCPU.test_sub_cpu`](../../../../OSS/pytorch/test/compiled_autograd_skips/TestVmapBatchedGradientLegacyDeviceCPU.test_sub_cpu) | Empty or comment-only .test_sub_cpu file; retained for build, tooling, or test structure. |
| [`test/compiled_autograd_skips/TestVmapBatchedGradientLegacyDeviceCPU.test_threshold_cpu`](../../../../OSS/pytorch/test/compiled_autograd_skips/TestVmapBatchedGradientLegacyDeviceCPU.test_threshold_cpu) | Empty or comment-only .test_threshold_cpu file; retained for build, tooling, or test structure. |
| [`test/compiled_autograd_skips/TestVmapBatchedGradientLegacyDeviceCPU.test_trace_cpu`](../../../../OSS/pytorch/test/compiled_autograd_skips/TestVmapBatchedGradientLegacyDeviceCPU.test_trace_cpu) | Empty or comment-only .test_trace_cpu file; retained for build, tooling, or test structure. |
| [`test/compiled_autograd_skips/TestVmapBatchedGradientLegacyDeviceCPU.test_unrelated_output_cpu`](../../../../OSS/pytorch/test/compiled_autograd_skips/TestVmapBatchedGradientLegacyDeviceCPU.test_unrelated_output_cpu) | Empty or comment-only .test_unrelated_output_cpu file; retained for build, tooling, or test structure. |
| [`test/compiled_autograd_skips/TestVmapBatchedGradientLegacyDeviceCPU.test_unrelated_output_multiple_grad_cpu`](../../../../OSS/pytorch/test/compiled_autograd_skips/TestVmapBatchedGradientLegacyDeviceCPU.test_unrelated_output_multiple_grad_cpu) | Empty or comment-only .test_unrelated_output_multiple_grad_cpu file; retained for build, tooling, or test structure. |
| [`test/compiled_autograd_skips/TestWithEffects.test_effectful_custom_op_with_subclasses`](../../../../OSS/pytorch/test/compiled_autograd_skips/TestWithEffects.test_effectful_custom_op_with_subclasses) | Empty or comment-only .test_effectful_custom_op_with_subclasses file; retained for build, tooling, or test structure. |
| [`test/compiled_autograd_skips/TestWithEffects.test_effects_and_aliased_outputs`](../../../../OSS/pytorch/test/compiled_autograd_skips/TestWithEffects.test_effects_and_aliased_outputs) | Empty or comment-only .test_effects_and_aliased_outputs file; retained for build, tooling, or test structure. |
| [`test/compiled_autograd_skips/TestWithEffects.test_regular_effectful_op_in_forward_and_backward`](../../../../OSS/pytorch/test/compiled_autograd_skips/TestWithEffects.test_regular_effectful_op_in_forward_and_backward) | Empty or comment-only .test_regular_effectful_op_in_forward_and_backward file; retained for build, tooling, or test structure. |
| [`test/compiled_autograd_skips/TestWithEffects.test_regular_effectful_op_only_in_backward`](../../../../OSS/pytorch/test/compiled_autograd_skips/TestWithEffects.test_regular_effectful_op_only_in_backward) | Empty or comment-only .test_regular_effectful_op_only_in_backward file; retained for build, tooling, or test structure. |

</details>
