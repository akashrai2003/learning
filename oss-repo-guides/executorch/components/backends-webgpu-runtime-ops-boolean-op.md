# Backends / Webgpu / Runtime / Ops / Boolean Op

**Repository:** ExecuTorch · **Pinned revision:** [`48afcd7b824eb6e1a8e82c5916699c9a0812fa28`](https://github.com/pytorch/executorch/tree/48afcd7b824eb6e1a8e82c5916699c9a0812fa28) · **Tracked files:** 10

## Component responsibility

This study unit covers `backends/webgpu/runtime/ops/boolean_op` and the files assigned below. Treat them as a module boundary: start with its public inputs or build entry, identify the graph/runtime/device state it owns, follow the call to the neighboring layer, then read the matching tests. The complete repository flow is in the [ExecuTorch traversal guide](../README.md).

## File-by-file map

Each tracked file is linked to a local code location when it has a readable declaration. The role/symbol cue gives you an entry point; read through callers, helpers, cleanup/error paths and the relevant test before marking a file understood.

| Tracked file | Entry symbol and role |
|---|---|
| [`backends/webgpu/runtime/ops/boolean_op/BooleanOp.cpp#L33`](../../../../OSS/executorch/backends/webgpu/runtime/ops/boolean_op/BooleanOp.cpp#L33) | C/C++/CUDA implementation or interface: BoolOpParams. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. **Symbols:** `BoolOpParams` (L33). |
| [`backends/webgpu/runtime/ops/boolean_op/boolean_op.wgsl#L1`](../../../../OSS/executorch/backends/webgpu/runtime/ops/boolean_op/boolean_op.wgsl#L1) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. |
| [`backends/webgpu/runtime/ops/boolean_op/boolean_op.yaml#L1`](../../../../OSS/executorch/backends/webgpu/runtime/ops/boolean_op/boolean_op.yaml#L1) | Build, backend, test or model configuration; identify the code that reads it and the precedence/default rules. |
| [`backends/webgpu/runtime/ops/boolean_op/compare_eq_wgsl.h#L21`](../../../../OSS/executorch/backends/webgpu/runtime/ops/boolean_op/compare_eq_wgsl.h#L21) | C/C++/CUDA implementation or interface: Params. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. **Symbols:** `Params` (L21). |
| [`backends/webgpu/runtime/ops/boolean_op/compare_ge_wgsl.h#L21`](../../../../OSS/executorch/backends/webgpu/runtime/ops/boolean_op/compare_ge_wgsl.h#L21) | C/C++/CUDA implementation or interface: Params. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. **Symbols:** `Params` (L21). |
| [`backends/webgpu/runtime/ops/boolean_op/compare_gt_wgsl.h#L21`](../../../../OSS/executorch/backends/webgpu/runtime/ops/boolean_op/compare_gt_wgsl.h#L21) | C/C++/CUDA implementation or interface: Params. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. **Symbols:** `Params` (L21). |
| [`backends/webgpu/runtime/ops/boolean_op/compare_le_wgsl.h#L21`](../../../../OSS/executorch/backends/webgpu/runtime/ops/boolean_op/compare_le_wgsl.h#L21) | C/C++/CUDA implementation or interface: Params. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. **Symbols:** `Params` (L21). |
| [`backends/webgpu/runtime/ops/boolean_op/compare_lt_wgsl.h#L21`](../../../../OSS/executorch/backends/webgpu/runtime/ops/boolean_op/compare_lt_wgsl.h#L21) | C/C++/CUDA implementation or interface: Params. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. **Symbols:** `Params` (L21). |
| [`backends/webgpu/runtime/ops/boolean_op/compare_ne_wgsl.h#L21`](../../../../OSS/executorch/backends/webgpu/runtime/ops/boolean_op/compare_ne_wgsl.h#L21) | C/C++/CUDA implementation or interface: Params. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. **Symbols:** `Params` (L21). |
| [`backends/webgpu/runtime/ops/boolean_op/logical_not_wgsl.h#L21`](../../../../OSS/executorch/backends/webgpu/runtime/ops/boolean_op/logical_not_wgsl.h#L21) | C/C++/CUDA implementation or interface: Params. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. **Symbols:** `Params` (L21). |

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

**Coverage ledger:** 10 Git-tracked paths at `48afcd7b824eb6e1a8e82c5916699c9a0812fa28` are assigned to this component. The ledger is not evidence that every source line or binary byte was reviewed.
