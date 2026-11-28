# Backends / Arm / Test / Assets

**Repository:** ExecuTorch · **Pinned revision:** [`48afcd7b824eb6e1a8e82c5916699c9a0812fa28`](https://github.com/pytorch/executorch/tree/48afcd7b824eb6e1a8e82c5916699c9a0812fa28) · **Tracked files:** 11

## Component responsibility

This study unit covers `backends/arm/test/assets` and the files assigned below. Treat them as a module boundary: start with its public inputs or build entry, identify the graph/runtime/device state it owns, follow the call to the neighboring layer, then read the matching tests. The complete repository flow is in the [ExecuTorch traversal guide](../README.md).

## File-by-file map

Each tracked file is linked to a local code location when it has a readable declaration. The role/symbol cue gives you an entry point; read through callers, helpers, cleanup/error paths and the relevant test before marking a file understood.

| Tracked file | Entry symbol and role |
|---|---|
| [`backends/arm/test/assets/export_ethosu_scratch_test_model.py#L42`](../../../../OSS/executorch/backends/arm/test/assets/export_ethosu_scratch_test_model.py#L42) | Test/support file: _build_quantized_program, _assert_ethosu_scratch_plan, export_pte, main. Read the fixture, assertion and implementation contract together. **Symbols:** `_build_quantized_program` (L42), `_assert_ethosu_scratch_plan` (L73), `export_pte` (L99), `main` (L174). |
| [`backends/arm/test/assets/export_memory_planning_mem_id_3.py#L21`](../../../../OSS/executorch/backends/arm/test/assets/export_memory_planning_mem_id_3.py#L21) | Test/support file: CustomPoolMemoryPlanningPass, call, run, MultiplePoolsToyModel, forward. Read the fixture, assertion and implementation contract together. **Symbols:** `CustomPoolMemoryPlanningPass` (L21), `call` (L22), `run` (L41), `MultiplePoolsToyModel` (L49), `forward` (L50), `export_pte` (L58), `main` (L77). |
| [`backends/arm/test/assets/test_add_buffer.glsl#L1`](../../../../OSS/executorch/backends/arm/test/assets/test_add_buffer.glsl#L1) | Test/support file: fixtures or test setup. Read the fixture, assertion and implementation contract together. |
| [`backends/arm/test/assets/test_grid_read_tensor_debug.glsl#L1`](../../../../OSS/executorch/backends/arm/test/assets/test_grid_read_tensor_debug.glsl#L1) | Test/support file: fixtures or test setup. Read the fixture, assertion and implementation contract together. |
| [`backends/arm/test/assets/test_grid_sample_buffer_nchw_debug.glsl#L1`](../../../../OSS/executorch/backends/arm/test/assets/test_grid_sample_buffer_nchw_debug.glsl#L1) | Test/support file: fixtures or test setup. Read the fixture, assertion and implementation contract together. |
| [`backends/arm/test/assets/test_grid_sample_sampler.glsl#L1`](../../../../OSS/executorch/backends/arm/test/assets/test_grid_sample_sampler.glsl#L1) | Test/support file: fixtures or test setup. Read the fixture, assertion and implementation contract together. |
| [`backends/arm/test/assets/test_grid_sample_sampler_buffer_debug.glsl#L1`](../../../../OSS/executorch/backends/arm/test/assets/test_grid_sample_sampler_buffer_debug.glsl#L1) | Test/support file: fixtures or test setup. Read the fixture, assertion and implementation contract together. |
| [`backends/arm/test/assets/test_identity_buffer.glsl#L1`](../../../../OSS/executorch/backends/arm/test/assets/test_identity_buffer.glsl#L1) | Test/support file: fixtures or test setup. Read the fixture, assertion and implementation contract together. |
| [`backends/arm/test/assets/test_identity_image_packed_buffer.glsl#L1`](../../../../OSS/executorch/backends/arm/test/assets/test_identity_image_packed_buffer.glsl#L1) | Test/support file: fixtures or test setup. Read the fixture, assertion and implementation contract together. |
| [`backends/arm/test/assets/test_threes_buffer.glsl#L1`](../../../../OSS/executorch/backends/arm/test/assets/test_threes_buffer.glsl#L1) | Test/support file: fixtures or test setup. Read the fixture, assertion and implementation contract together. |
| [`backends/arm/test/assets/test_threes_image_packed_buffer.glsl#L1`](../../../../OSS/executorch/backends/arm/test/assets/test_threes_image_packed_buffer.glsl#L1) | Test/support file: fixtures or test setup. Read the fixture, assertion and implementation contract together. |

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

**Coverage ledger:** 11 Git-tracked paths at `48afcd7b824eb6e1a8e82c5916699c9a0812fa28` are assigned to this component. The ledger is not evidence that every source line or binary byte was reviewed.
