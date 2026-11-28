# Backends / Vulkan / Test / Ops / Benchmark V2 / Examples

**Repository:** ExecuTorch · **Pinned revision:** [`48afcd7b824eb6e1a8e82c5916699c9a0812fa28`](https://github.com/pytorch/executorch/tree/48afcd7b824eb6e1a8e82c5916699c9a0812fa28) · **Tracked files:** 13

## Component responsibility

This study unit covers `backends/vulkan/test/ops/benchmark_v2/examples` and the files assigned below. Treat them as a module boundary: start with its public inputs or build entry, identify the graph/runtime/device state it owns, follow the call to the neighboring layer, then read the matching tests. The complete repository flow is in the [ExecuTorch traversal guide](../README.md).

## File-by-file map

Each tracked file is linked to a local code location when it has a readable declaration. The role/symbol cue gives you an entry point; read through callers, helpers, cleanup/error paths and the relevant test before marking a file understood.

| Tracked file | Entry symbol and role |
|---|---|
| [`backends/vulkan/test/ops/benchmark_v2/examples/buffer_shader.json#L1`](../../../../OSS/executorch/backends/vulkan/test/ops/benchmark_v2/examples/buffer_shader.json#L1) | Test/support file: fixtures or test setup. Read the fixture, assertion and implementation contract together. |
| [`backends/vulkan/test/ops/benchmark_v2/examples/conv2d.json#L1`](../../../../OSS/executorch/backends/vulkan/test/ops/benchmark_v2/examples/conv2d.json#L1) | Test/support file: fixtures or test setup. Read the fixture, assertion and implementation contract together. |
| [`backends/vulkan/test/ops/benchmark_v2/examples/conv2d_gemm_sustained.json#L1`](../../../../OSS/executorch/backends/vulkan/test/ops/benchmark_v2/examples/conv2d_gemm_sustained.json#L1) | Test/support file: fixtures or test setup. Read the fixture, assertion and implementation contract together. |
| [`backends/vulkan/test/ops/benchmark_v2/examples/conv2d_routes.json#L1`](../../../../OSS/executorch/backends/vulkan/test/ops/benchmark_v2/examples/conv2d_routes.json#L1) | Test/support file: fixtures or test setup. Read the fixture, assertion and implementation contract together. |
| [`backends/vulkan/test/ops/benchmark_v2/examples/linear.json#L1`](../../../../OSS/executorch/backends/vulkan/test/ops/benchmark_v2/examples/linear.json#L1) | Test/support file: fixtures or test setup. Read the fixture, assertion and implementation contract together. |
| [`backends/vulkan/test/ops/benchmark_v2/examples/q4gsw_linear.json#L1`](../../../../OSS/executorch/backends/vulkan/test/ops/benchmark_v2/examples/q4gsw_linear.json#L1) | Test/support file: fixtures or test setup. Read the fixture, assertion and implementation contract together. |
| [`backends/vulkan/test/ops/benchmark_v2/examples/q8ta_conv2d.json#L1`](../../../../OSS/executorch/backends/vulkan/test/ops/benchmark_v2/examples/q8ta_conv2d.json#L1) | Test/support file: fixtures or test setup. Read the fixture, assertion and implementation contract together. |
| [`backends/vulkan/test/ops/benchmark_v2/examples/q8ta_conv2d_routes.json#L1`](../../../../OSS/executorch/backends/vulkan/test/ops/benchmark_v2/examples/q8ta_conv2d_routes.json#L1) | Test/support file: fixtures or test setup. Read the fixture, assertion and implementation contract together. |
| [`backends/vulkan/test/ops/benchmark_v2/examples/shader_workgroup_sweep.json#L1`](../../../../OSS/executorch/backends/vulkan/test/ops/benchmark_v2/examples/shader_workgroup_sweep.json#L1) | Test/support file: fixtures or test setup. Read the fixture, assertion and implementation contract together. |
| [`backends/vulkan/test/ops/benchmark_v2/examples/shaders.json#L1`](../../../../OSS/executorch/backends/vulkan/test/ops/benchmark_v2/examples/shaders.json#L1) | Test/support file: fixtures or test setup. Read the fixture, assertion and implementation contract together. |
| [`backends/vulkan/test/ops/benchmark_v2/examples/texture_shader.json#L1`](../../../../OSS/executorch/backends/vulkan/test/ops/benchmark_v2/examples/texture_shader.json#L1) | Test/support file: fixtures or test setup. Read the fixture, assertion and implementation contract together. |
| [`backends/vulkan/test/ops/benchmark_v2/examples/texture_shader_lwg_range.json#L1`](../../../../OSS/executorch/backends/vulkan/test/ops/benchmark_v2/examples/texture_shader_lwg_range.json#L1) | Test/support file: fixtures or test setup. Read the fixture, assertion and implementation contract together. |
| [`backends/vulkan/test/ops/benchmark_v2/examples/texture_shader_lwg_sweep.json#L1`](../../../../OSS/executorch/backends/vulkan/test/ops/benchmark_v2/examples/texture_shader_lwg_sweep.json#L1) | Test/support file: fixtures or test setup. Read the fixture, assertion and implementation contract together. |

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

**Coverage ledger:** 13 Git-tracked paths at `48afcd7b824eb6e1a8e82c5916699c9a0812fa28` are assigned to this component. The ledger is not evidence that every source line or binary byte was reviewed.
