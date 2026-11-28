# Examples / Portable

**Repository:** ExecuTorch · **Pinned revision:** [`48afcd7b824eb6e1a8e82c5916699c9a0812fa28`](https://github.com/pytorch/executorch/tree/48afcd7b824eb6e1a8e82c5916699c9a0812fa28) · **Tracked files:** 19

## Component responsibility

This study unit covers `examples/portable` and the files assigned below. Treat them as a module boundary: start with its public inputs or build entry, identify the graph/runtime/device state it owns, follow the call to the neighboring layer, then read the matching tests. The complete repository flow is in the [ExecuTorch traversal guide](../README.md).

## File-by-file map

Each tracked file is linked to a local code location when it has a readable declaration. The role/symbol cue gives you an entry point; read through callers, helpers, cleanup/error paths and the relevant test before marking a file understood.

| Tracked file | Entry symbol and role |
|---|---|
| [`examples/portable/README.md#L1`](../../../../OSS/executorch/examples/portable/README.md#L1) | Documentation contract or workflow; connect its guidance to the implementation, example and test. |
| [`examples/portable/custom_ops/BUCK#L1`](../../../../OSS/executorch/examples/portable/custom_ops/BUCK#L1) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. |
| [`examples/portable/custom_ops/CMakeLists.txt#L1`](../../../../OSS/executorch/examples/portable/custom_ops/CMakeLists.txt#L1) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. |
| [`examples/portable/custom_ops/README.md#L1`](../../../../OSS/executorch/examples/portable/custom_ops/README.md#L1) | This folder contains examples to register custom operators into PyTorch as well as register its kernels into ExecuTorch runtime. |
| [`examples/portable/custom_ops/custom_ops.yaml#L1`](../../../../OSS/executorch/examples/portable/custom_ops/custom_ops.yaml#L1) | Build, backend, test or model configuration; identify the code that reads it and the precedence/default rules. |
| [`examples/portable/custom_ops/custom_ops_1.py#L21`](../../../../OSS/executorch/examples/portable/custom_ops/custom_ops_1.py#L21) | Example of showcasing registering custom operator through torch library API. **Symbols:** `mul3_impl` (L21), `mul3_out_impl` (L32), `Model` (L39), `forward` (L40), `main` (L44). |
| [`examples/portable/custom_ops/custom_ops_1_out.cpp#L1`](../../../../OSS/executorch/examples/portable/custom_ops/custom_ops_1_out.cpp#L1) | C/C++/CUDA implementation or interface. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. |
| [`examples/portable/custom_ops/custom_ops_2.cpp#L1`](../../../../OSS/executorch/examples/portable/custom_ops/custom_ops_2.cpp#L1) | C/C++/CUDA implementation or interface. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. |
| [`examples/portable/custom_ops/custom_ops_2.py#L19`](../../../../OSS/executorch/examples/portable/custom_ops/custom_ops_2.py#L19) | Example of showcasing registering custom operator through loading a shared **Symbols:** `Model` (L19), `forward` (L20), `main` (L24). |
| [`examples/portable/custom_ops/custom_ops_2_out.cpp#L1`](../../../../OSS/executorch/examples/portable/custom_ops/custom_ops_2_out.cpp#L1) | C/C++/CUDA implementation or interface. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. |
| [`examples/portable/custom_ops/targets.bzl#L4`](../../../../OSS/executorch/examples/portable/custom_ops/targets.bzl#L4) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. **Symbols:** `define_common_targets` (L4). |
| [`examples/portable/custom_ops/test_custom_ops.sh#L1`](../../../../OSS/executorch/examples/portable/custom_ops/test_custom_ops.sh#L1) | Test/support file: fixtures or test setup. Read the fixture, assertion and implementation contract together. |
| [`examples/portable/executor_runner/BUCK#L1`](../../../../OSS/executorch/examples/portable/executor_runner/BUCK#L1) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. |
| [`examples/portable/executor_runner/executor_runner.cpp#L153`](../../../../OSS/executorch/examples/portable/executor_runner/executor_runner.cpp#L153) | C/C++/CUDA implementation or interface: PrintOutputMode, EventTraceManager, EventTraceManager. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. **Symbols:** `PrintOutputMode` (L153), `EventTraceManager` (L240), `EventTraceManager` (L240). |
| [`examples/portable/executor_runner/targets.bzl#L4`](../../../../OSS/executorch/examples/portable/executor_runner/targets.bzl#L4) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. **Symbols:** `define_common_targets` (L4). |
| [`examples/portable/scripts/BUCK#L1`](../../../../OSS/executorch/examples/portable/scripts/BUCK#L1) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. |
| [`examples/portable/scripts/export.py#L31`](../../../../OSS/executorch/examples/portable/scripts/export.py#L31) | Python module: main. Trace callers, graph/state ownership, errors, and the nearest test. **Symbols:** `main` (L31). |
| [`examples/portable/scripts/export_and_delegate.py#L39`](../../../../OSS/executorch/examples/portable/scripts/export_and_delegate.py#L39) | AddMulModule: **Symbols:** `export_composite_module_with_lower_graph` (L39), `CompositeModule` (L75), `__init__` (L76), `forward` (L80), `export_and_lower_partitioned_graph` (L105), `Model` (L119), `__init__` (L120), `forward` (L123). |
| [`examples/portable/scripts/test_demo_backend_delegation.sh#L1`](../../../../OSS/executorch/examples/portable/scripts/test_demo_backend_delegation.sh#L1) | Test/support file: fixtures or test setup. Read the fixture, assertion and implementation contract together. |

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

**Coverage ledger:** 19 Git-tracked paths at `48afcd7b824eb6e1a8e82c5916699c9a0812fa28` are assigned to this component. The ledger is not evidence that every source line or binary byte was reviewed.
