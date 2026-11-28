# Backends / Samsung / Aot

**Repository:** ExecuTorch · **Pinned revision:** [`48afcd7b824eb6e1a8e82c5916699c9a0812fa28`](https://github.com/pytorch/executorch/tree/48afcd7b824eb6e1a8e82c5916699c9a0812fa28) · **Tracked files:** 9

## Component responsibility

This study unit covers `backends/samsung/aot` and the files assigned below. Treat them as a module boundary: start with its public inputs or build entry, identify the graph/runtime/device state it owns, follow the call to the neighboring layer, then read the matching tests. The complete repository flow is in the [ExecuTorch traversal guide](../README.md).

## File-by-file map

Each tracked file is linked to a local code location when it has a readable declaration. The role/symbol cue gives you an entry point; read through callers, helpers, cleanup/error paths and the relevant test before marking a file understood.

| Tracked file | Entry symbol and role |
|---|---|
| [`backends/samsung/aot/CMakeLists.txt#L1`](../../../../OSS/executorch/backends/samsung/aot/CMakeLists.txt#L1) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. |
| [`backends/samsung/aot/PyEnnWrapperAdaptor.cpp#L1`](../../../../OSS/executorch/backends/samsung/aot/PyEnnWrapperAdaptor.cpp#L1) | C/C++/CUDA implementation or interface. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. |
| [`backends/samsung/aot/PyEnnWrapperAdaptor.h#L29`](../../../../OSS/executorch/backends/samsung/aot/PyEnnWrapperAdaptor.h#L29) | C/C++/CUDA implementation or interface: PyEnnWrapper, PyEnnWrapper. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. **Symbols:** `PyEnnWrapper` (L29), `PyEnnWrapper` (L29). |
| [`backends/samsung/aot/PyGraphWrapperAdaptor.cpp#L1`](../../../../OSS/executorch/backends/samsung/aot/PyGraphWrapperAdaptor.cpp#L1) | C/C++/CUDA implementation or interface. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. |
| [`backends/samsung/aot/PyGraphWrapperAdaptor.h#L29`](../../../../OSS/executorch/backends/samsung/aot/PyGraphWrapperAdaptor.h#L29) | C/C++/CUDA implementation or interface: PyEnnGraphWrapper, PyEnnGraphWrapper. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. **Symbols:** `PyEnnGraphWrapper` (L29), `PyEnnGraphWrapper` (L29). |
| [`backends/samsung/aot/wrappers/op_param_wrapper.h#L25`](../../../../OSS/executorch/backends/samsung/aot/wrappers/op_param_wrapper.h#L25) | C/C++/CUDA implementation or interface: ScalarTypeCast, ScalarTypeCast, ScalarTypeCast, ScalarTypeCast, ScalarTypeCast, ScalarTypeCast. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. **Symbols:** `ScalarTypeCast` (L25), `ScalarTypeCast` (L30), `ScalarTypeCast` (L35), `ScalarTypeCast` (L40), `ScalarTypeCast` (L45), `ScalarTypeCast` (L50), `ScalarTypeCast` (L55), `ScalarTypeCast` (L60). |
| [`backends/samsung/aot/wrappers/op_wrapper.h#L21`](../../../../OSS/executorch/backends/samsung/aot/wrappers/op_wrapper.h#L21) | C/C++/CUDA implementation or interface: EnnOpWrapper, EnnOpWrapper. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. **Symbols:** `EnnOpWrapper` (L21), `EnnOpWrapper` (L21). |
| [`backends/samsung/aot/wrappers/quantize_param_wrapper.h#L21`](../../../../OSS/executorch/backends/samsung/aot/wrappers/quantize_param_wrapper.h#L21) | C/C++/CUDA implementation or interface: EnnQuantizeParamWrapper, EnnQuantizeParamWrapper. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. **Symbols:** `EnnQuantizeParamWrapper` (L21), `EnnQuantizeParamWrapper` (L21). |
| [`backends/samsung/aot/wrappers/tensor_wrapper.h#L22`](../../../../OSS/executorch/backends/samsung/aot/wrappers/tensor_wrapper.h#L22) | C/C++/CUDA implementation or interface: EnnTensorWrapper, EnnTensorWrapper. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. **Symbols:** `EnnTensorWrapper` (L22), `EnnTensorWrapper` (L22). |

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
