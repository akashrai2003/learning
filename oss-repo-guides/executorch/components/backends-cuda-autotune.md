# Backends / Cuda / Autotune

**Repository:** ExecuTorch · **Pinned revision:** [`48afcd7b824eb6e1a8e82c5916699c9a0812fa28`](https://github.com/pytorch/executorch/tree/48afcd7b824eb6e1a8e82c5916699c9a0812fa28) · **Tracked files:** 4

## Component responsibility

This study unit covers `backends/cuda/autotune` and the files assigned below. Treat them as a module boundary: start with its public inputs or build entry, identify the graph/runtime/device state it owns, follow the call to the neighboring layer, then read the matching tests. The complete repository flow is in the [ExecuTorch traversal guide](../README.md).

## File-by-file map

Each tracked file is linked to a local code location when it has a readable declaration. The role/symbol cue gives you an entry point; read through callers, helpers, cleanup/error paths and the relevant test before marking a file understood.

| Tracked file | Entry symbol and role |
|---|---|
| [`backends/cuda/autotune/__init__.py#L1`](../../../../OSS/executorch/backends/cuda/autotune/__init__.py#L1) | How the CUDA backend picks the best config of each autotuned Triton kernel |
| [`backends/cuda/autotune/cuda_graph_timing.py#L70`](../../../../OSS/executorch/backends/cuda/autotune/cuda_graph_timing.py#L70) | CUDA-graph timing for AOTInductor's compile-time autotuning. **Symbols:** `CudaGraphTimingStats` (L70), `_State` (L77), `__init__` (L78), `graph_timing_active` (L86), `time_with_cuda_graph_us_counted` (L96), `_default_cuda_bench` (L111), `_l2_flush_buffer` (L126), `time_with_cuda_graph_us` (L136). |
| [`backends/cuda/autotune/inputs.py#L21`](../../../../OSS/executorch/backends/cuda/autotune/inputs.py#L21) | Representative values for the data-dependent arguments of autotuned kernels. **Symbols:** `kernel` (L21), `_Declaration` (L52), `__init__` (L55), `_python_function` (L63), `autotune_inputs` (L70), `register` (L80), `_scenario_tensor` (L100), `scenario_arguments` (L118). |
| [`backends/cuda/autotune/launch_params.py#L16`](../../../../OSS/executorch/backends/cuda/autotune/launch_params.py#L16) | Launch-time parameters picked by timing every candidate during AOTI compile. **Symbols:** `_launch` (L16), `InvalidLaunchParam` (L83), `LaunchParamPick` (L88), `LaunchParamStats` (L97), `_State` (L108), `__init__` (L109), `autotune_launch_params` (L125), `clear_launch_param_cache` (L142). |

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

**Coverage ledger:** 4 Git-tracked paths at `48afcd7b824eb6e1a8e82c5916699c9a0812fa28` are assigned to this component. The ledger is not evidence that every source line or binary byte was reviewed.
