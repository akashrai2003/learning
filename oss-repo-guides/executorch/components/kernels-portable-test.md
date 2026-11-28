# Kernels / Portable / Test

**Repository:** ExecuTorch · **Pinned revision:** [`48afcd7b824eb6e1a8e82c5916699c9a0812fa28`](https://github.com/pytorch/executorch/tree/48afcd7b824eb6e1a8e82c5916699c9a0812fa28) · **Tracked files:** 14

## Component responsibility

This study unit covers `kernels/portable/test` and the files assigned below. Treat them as a module boundary: start with its public inputs or build entry, identify the graph/runtime/device state it owns, follow the call to the neighboring layer, then read the matching tests. The complete repository flow is in the [ExecuTorch traversal guide](../README.md).

## File-by-file map

Each tracked file is linked to a local code location when it has a readable declaration. The role/symbol cue gives you an entry point; read through callers, helpers, cleanup/error paths and the relevant test before marking a file understood.

| Tracked file | Entry symbol and role |
|---|---|
| [`kernels/portable/test/BUCK#L1`](../../../../OSS/executorch/kernels/portable/test/BUCK#L1) | Test/support file: fixtures or test setup. Read the fixture, assertion and implementation contract together. |
| [`kernels/portable/test/dtype_selective_build_test.cpp#L1`](../../../../OSS/executorch/kernels/portable/test/dtype_selective_build_test.cpp#L1) | Test/support file: fixtures or test setup. Read the fixture, assertion and implementation contract together. |
| [`kernels/portable/test/op_allclose_test.cpp#L28`](../../../../OSS/executorch/kernels/portable/test/op_allclose_test.cpp#L28) | Test/support file: OpAllCloseTest, OpAllCloseTest. Read the fixture, assertion and implementation contract together. **Symbols:** `OpAllCloseTest` (L28), `OpAllCloseTest` (L28). |
| [`kernels/portable/test/op_div_test.cpp#L29`](../../../../OSS/executorch/kernels/portable/test/op_div_test.cpp#L29) | Test/support file: OpDivScalarOutKernelTest, OpDivScalarOutKernelTest, OpDivScalarModeOutKernelTest, OpDivScalarModeOutKernelTest. Read the fixture, assertion and implementation contract together. **Symbols:** `OpDivScalarOutKernelTest` (L29), `OpDivScalarOutKernelTest` (L29), `OpDivScalarModeOutKernelTest` (L55), `OpDivScalarModeOutKernelTest` (L55). |
| [`kernels/portable/test/op_gelu_test.cpp#L1`](../../../../OSS/executorch/kernels/portable/test/op_gelu_test.cpp#L1) | Test/support file: fixtures or test setup. Read the fixture, assertion and implementation contract together. |
| [`kernels/portable/test/op_grid_sampler_2d_test.py#L15`](../../../../OSS/executorch/kernels/portable/test/op_grid_sampler_2d_test.py#L15) | Test/support file: GridSampler2dTest, run_grid_sampler_test, test_grid_sampler_2d_all_modes_f32, test_grid_sampler_2d_bilinear_specific_cases, test_grid_sampler_2d_nearest_specific_cases. Read the fixture, assertion and implementation contract together. **Symbols:** `GridSampler2dTest` (L15), `run_grid_sampler_test` (L16), `test_grid_sampler_2d_all_modes_f32` (L58), `test_grid_sampler_2d_bilinear_specific_cases` (L100), `test_grid_sampler_2d_nearest_specific_cases` (L117), `test_grid_sampler_2d_padding_modes` (L138), `test_grid_sampler_2d_bicubic_smoothness` (L163), `test_grid_sampler_2d_align_corners_comparison` (L183). |
| [`kernels/portable/test/op_mul_test.cpp#L28`](../../../../OSS/executorch/kernels/portable/test/op_mul_test.cpp#L28) | Test/support file: OpMulOutKernelTest, OpMulOutKernelTest. Read the fixture, assertion and implementation contract together. **Symbols:** `OpMulOutKernelTest` (L28), `OpMulOutKernelTest` (L28). |
| [`kernels/portable/test/op_upsample_bilinear2d_aa_test.py#L21`](../../../../OSS/executorch/kernels/portable/test/op_upsample_bilinear2d_aa_test.py#L21) | Test/support file: UpsampleBilinear2dAATest, setUp, tearDown, run_upsample_aa_test, test_upsample_bilinear2d_aa_basic_functionality. Read the fixture, assertion and implementation contract together. **Symbols:** `UpsampleBilinear2dAATest` (L21), `setUp` (L22), `tearDown` (L33), `run_upsample_aa_test` (L36), `test_upsample_bilinear2d_aa_basic_functionality` (L94), `test_upsample_bilinear2d_aa_aten_parity_f32` (L129), `test_upsample_bilinear2d_aa_aten_parity_u8` (L135), `test_upsample_bilinear2d_aa_downsampling` (L149). |
| [`kernels/portable/test/op_upsample_bilinear2d_test.py#L17`](../../../../OSS/executorch/kernels/portable/test/op_upsample_bilinear2d_test.py#L17) | Test/support file: UpsampleBilinear2dTest, run_upsample_test, test_upsample_bilinear2d_aten_parity_f32, test_upsample_bilinear2d_aten_parity_u8. Read the fixture, assertion and implementation contract together. **Symbols:** `UpsampleBilinear2dTest` (L17), `run_upsample_test` (L18), `test_upsample_bilinear2d_aten_parity_f32` (L46), `test_upsample_bilinear2d_aten_parity_u8` (L66). |
| [`kernels/portable/test/op_upsample_nearest2d_test.py#L17`](../../../../OSS/executorch/kernels/portable/test/op_upsample_nearest2d_test.py#L17) | Test/support file: UpsampleNearest2dTest, run_upsample_test, test_upsample_nearest2d_aten_parity_f32, test_upsample_nearest2d_aten_parity_u8. Read the fixture, assertion and implementation contract together. **Symbols:** `UpsampleNearest2dTest` (L17), `run_upsample_test` (L18), `test_upsample_nearest2d_aten_parity_f32` (L43), `test_upsample_nearest2d_aten_parity_u8` (L56). |
| [`kernels/portable/test/register_ops_aot_for_test.cpp#L1`](../../../../OSS/executorch/kernels/portable/test/register_ops_aot_for_test.cpp#L1) | Test/support file: fixtures or test setup. Read the fixture, assertion and implementation contract together. |
| [`kernels/portable/test/supported_features_def.yaml#L1`](../../../../OSS/executorch/kernels/portable/test/supported_features_def.yaml#L1) | Test/support file: fixtures or test setup. Read the fixture, assertion and implementation contract together. |
| [`kernels/portable/test/targets.bzl#L6`](../../../../OSS/executorch/kernels/portable/test/targets.bzl#L6) | Test/support file: define_common_targets. Read the fixture, assertion and implementation contract together. **Symbols:** `define_common_targets` (L6). |
| [`kernels/portable/test/test_grid_sampler_2d_executorch.py#L23`](../../../../OSS/executorch/kernels/portable/test/test_grid_sampler_2d_executorch.py#L23) | Test/support file: GridSampleModule, __init__, forward, GridSampler2DExecutorchTest, run_executorch_test. Read the fixture, assertion and implementation contract together. **Symbols:** `GridSampleModule` (L23), `__init__` (L26), `forward` (L37), `GridSampler2DExecutorchTest` (L47), `run_executorch_test` (L50), `test_all_mode_combinations` (L119), `test_batch_sizes` (L164), `test_input_sizes` (L183). |

## How to learn this module

1. Identify the input contract: model graph, exported program, serialized buffer, runtime value, delegate request, build option, or test fixture.
2. Follow one representative operation through this module. Record data layout, dtype, device, memory ownership, error propagation, and whether control returns to Python, the portable runtime, or a delegated backend.
3. Pair implementation with its closest test and docs. For generated files, locate the generator; for binary/model artifacts, identify the producer and consumer.
4. Compare the local path with the repository-wide diagram in the [traversal guide](../README.md), then write one invariant and one smallest contribution-sized exercise. No build or test is run as part of this guide.

## Questions to answer

- Which layer owns this decision and which layer only executes it?
- What representation crosses the boundary, and who owns/frees each buffer?
- What fallback or error is selected when an operator/backend/target is unsupported?
- Which test demonstrates the behavior on the actual public or runtime path?

**Coverage ledger:** 14 Git-tracked paths at `48afcd7b824eb6e1a8e82c5916699c9a0812fa28` are assigned to this component. The ledger is not evidence that every source line or binary byte was reviewed.
