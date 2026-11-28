# Kernels / Portable / Cpu / Pattern

**Repository:** ExecuTorch · **Pinned revision:** [`48afcd7b824eb6e1a8e82c5916699c9a0812fa28`](https://github.com/pytorch/executorch/tree/48afcd7b824eb6e1a8e82c5916699c9a0812fa28) · **Tracked files:** 9

## Component responsibility

This study unit covers `kernels/portable/cpu/pattern` and the files assigned below. Treat them as a module boundary: start with its public inputs or build entry, identify the graph/runtime/device state it owns, follow the call to the neighboring layer, then read the matching tests. The complete repository flow is in the [ExecuTorch traversal guide](../README.md).

## File-by-file map

Each tracked file is linked to a local code location when it has a readable declaration. The role/symbol cue gives you an entry point; read through callers, helpers, cleanup/error paths and the relevant test before marking a file understood.

| Tracked file | Entry symbol and role |
|---|---|
| [`kernels/portable/cpu/pattern/BUCK#L1`](../../../../OSS/executorch/kernels/portable/cpu/pattern/BUCK#L1) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. |
| [`kernels/portable/cpu/pattern/bitwise_op.h#L32`](../../../../OSS/executorch/kernels/portable/cpu/pattern/bitwise_op.h#L32) | C/C++/CUDA implementation or interface: bit_lshift, bit_rshift, BitwiseFnForOp. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. **Symbols:** `bit_lshift` (L32), `bit_rshift` (L39), `BitwiseFnForOp` (L64). |
| [`kernels/portable/cpu/pattern/comparison_op.h#L1`](../../../../OSS/executorch/kernels/portable/cpu/pattern/comparison_op.h#L1) | C/C++/CUDA implementation or interface. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. |
| [`kernels/portable/cpu/pattern/logical_op.h#L1`](../../../../OSS/executorch/kernels/portable/cpu/pattern/logical_op.h#L1) | C/C++/CUDA implementation or interface. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. |
| [`kernels/portable/cpu/pattern/pattern.h#L1`](../../../../OSS/executorch/kernels/portable/cpu/pattern/pattern.h#L1) | C/C++/CUDA implementation or interface. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. |
| [`kernels/portable/cpu/pattern/targets.bzl#L4`](../../../../OSS/executorch/kernels/portable/cpu/pattern/targets.bzl#L4) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. **Symbols:** `define_common_targets` (L4). |
| [`kernels/portable/cpu/pattern/unary_ufunc_realhbbf16_to_bool.cpp#L1`](../../../../OSS/executorch/kernels/portable/cpu/pattern/unary_ufunc_realhbbf16_to_bool.cpp#L1) | C/C++/CUDA implementation or interface. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. |
| [`kernels/portable/cpu/pattern/unary_ufunc_realhbbf16_to_floathbf16.cpp#L1`](../../../../OSS/executorch/kernels/portable/cpu/pattern/unary_ufunc_realhbbf16_to_floathbf16.cpp#L1) | C/C++/CUDA implementation or interface. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. |
| [`kernels/portable/cpu/pattern/unary_ufunc_realhbf16.cpp#L1`](../../../../OSS/executorch/kernels/portable/cpu/pattern/unary_ufunc_realhbf16.cpp#L1) | C/C++/CUDA implementation or interface. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. |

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

**Coverage ledger:** 9 Git-tracked paths at `48afcd7b824eb6e1a8e82c5916699c9a0812fa28` are assigned to this component. The ledger is not evidence that every source line or binary byte was reviewed.
