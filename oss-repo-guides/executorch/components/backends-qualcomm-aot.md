# Backends / Qualcomm / Aot

**Repository:** ExecuTorch · **Pinned revision:** [`48afcd7b824eb6e1a8e82c5916699c9a0812fa28`](https://github.com/pytorch/executorch/tree/48afcd7b824eb6e1a8e82c5916699c9a0812fa28) · **Tracked files:** 17

## Component responsibility

This study unit covers `backends/qualcomm/aot` and the files assigned below. Treat them as a module boundary: start with its public inputs or build entry, identify the graph/runtime/device state it owns, follow the call to the neighboring layer, then read the matching tests. The complete repository flow is in the [ExecuTorch traversal guide](../README.md).

## File-by-file map

Each tracked file is linked to a local code location when it has a readable declaration. The role/symbol cue gives you an entry point; read through callers, helpers, cleanup/error paths and the relevant test before marking a file understood.

| Tracked file | Entry symbol and role |
|---|---|
| [`backends/qualcomm/aot/python/BUCK#L1`](../../../../OSS/executorch/backends/qualcomm/aot/python/BUCK#L1) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. |
| [`backends/qualcomm/aot/python/CMakeLists.txt#L1`](../../../../OSS/executorch/backends/qualcomm/aot/python/CMakeLists.txt#L1) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. |
| [`backends/qualcomm/aot/python/PyQnnManagerAdaptor.cpp#L1`](../../../../OSS/executorch/backends/qualcomm/aot/python/PyQnnManagerAdaptor.cpp#L1) | C/C++/CUDA implementation or interface. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. |
| [`backends/qualcomm/aot/python/PyQnnManagerAdaptor.h#L28`](../../../../OSS/executorch/backends/qualcomm/aot/python/PyQnnManagerAdaptor.h#L28) | C/C++/CUDA implementation or interface: PyQnnOpWrapper, PyQnnOpWrapper, PyQnnTensorWrapper, PyQnnTensorWrapper, EncodingData, Encoding. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. **Symbols:** `PyQnnOpWrapper` (L28), `PyQnnOpWrapper` (L28), `PyQnnTensorWrapper` (L109), `PyQnnTensorWrapper` (L109), `EncodingData` (L114), `Encoding` (L118), `PyQnnDlcHandle` (L194), `PyQnnDlcHandle` (L194). |
| [`backends/qualcomm/aot/python/targets.bzl#L10`](../../../../OSS/executorch/backends/qualcomm/aot/python/targets.bzl#L10) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. **Symbols:** `define_common_targets` (L10). |
| [`backends/qualcomm/aot/wrappers/BUCK#L1`](../../../../OSS/executorch/backends/qualcomm/aot/wrappers/BUCK#L1) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. |
| [`backends/qualcomm/aot/wrappers/CMakeLists.txt#L1`](../../../../OSS/executorch/backends/qualcomm/aot/wrappers/CMakeLists.txt#L1) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. |
| [`backends/qualcomm/aot/wrappers/OpWrapper.cpp#L1`](../../../../OSS/executorch/backends/qualcomm/aot/wrappers/OpWrapper.cpp#L1) | C/C++/CUDA implementation or interface. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. |
| [`backends/qualcomm/aot/wrappers/OpWrapper.h#L23`](../../../../OSS/executorch/backends/qualcomm/aot/wrappers/OpWrapper.h#L23) | C/C++/CUDA implementation or interface: OpWrapper, OpWrapper. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. **Symbols:** `OpWrapper` (L23), `OpWrapper` (L23). |
| [`backends/qualcomm/aot/wrappers/ParamWrapper.h#L22`](../../../../OSS/executorch/backends/qualcomm/aot/wrappers/ParamWrapper.h#L22) | C/C++/CUDA implementation or interface: ParamWrapper, ParamWrapper. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. **Symbols:** `ParamWrapper` (L22), `ParamWrapper` (L22). |
| [`backends/qualcomm/aot/wrappers/QuantizeParamsWrapper.cpp#L1`](../../../../OSS/executorch/backends/qualcomm/aot/wrappers/QuantizeParamsWrapper.cpp#L1) | C/C++/CUDA implementation or interface. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. |
| [`backends/qualcomm/aot/wrappers/QuantizeParamsWrapper.h#L18`](../../../../OSS/executorch/backends/qualcomm/aot/wrappers/QuantizeParamsWrapper.h#L18) | C/C++/CUDA implementation or interface: QuantizeParamsWrapper, QuantizeParamsWrapper, UndefinedQuantizeParamsWrapper, UndefinedQuantizeParamsWrapper, BwAxisScaleOffsetQuantizeParamsWrapper, BwAxisScaleOffsetQuantizeParamsWrapper. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. **Symbols:** `QuantizeParamsWrapper` (L18), `QuantizeParamsWrapper` (L18), `UndefinedQuantizeParamsWrapper` (L50), `UndefinedQuantizeParamsWrapper` (L50), `BwAxisScaleOffsetQuantizeParamsWrapper` (L80), `BwAxisScaleOffsetQuantizeParamsWrapper` (L80), `BwScaleOffsetQuantizeParamsWrapper` (L141), `BwScaleOffsetQuantizeParamsWrapper` (L141). |
| [`backends/qualcomm/aot/wrappers/ScalarParamWrapper.h#L16`](../../../../OSS/executorch/backends/qualcomm/aot/wrappers/ScalarParamWrapper.h#L16) | C/C++/CUDA implementation or interface: ScalarParamWrapper, ScalarParamWrapper. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. **Symbols:** `ScalarParamWrapper` (L16), `ScalarParamWrapper` (L16). |
| [`backends/qualcomm/aot/wrappers/TensorParamWrapper.h#L19`](../../../../OSS/executorch/backends/qualcomm/aot/wrappers/TensorParamWrapper.h#L19) | C/C++/CUDA implementation or interface: TensorParamWrapper, TensorParamWrapper. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. **Symbols:** `TensorParamWrapper` (L19), `TensorParamWrapper` (L19). |
| [`backends/qualcomm/aot/wrappers/TensorWrapper.cpp#L1`](../../../../OSS/executorch/backends/qualcomm/aot/wrappers/TensorWrapper.cpp#L1) | C/C++/CUDA implementation or interface. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. |
| [`backends/qualcomm/aot/wrappers/TensorWrapper.h#L28`](../../../../OSS/executorch/backends/qualcomm/aot/wrappers/TensorWrapper.h#L28) | C/C++/CUDA implementation or interface: TensorWrapper, TensorWrapper. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. **Symbols:** `TensorWrapper` (L28), `TensorWrapper` (L28). |
| [`backends/qualcomm/aot/wrappers/targets.bzl#L9`](../../../../OSS/executorch/backends/qualcomm/aot/wrappers/targets.bzl#L9) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. **Symbols:** `define_common_targets` (L9). |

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

**Coverage ledger:** 17 Git-tracked paths at `48afcd7b824eb6e1a8e82c5916699c9a0812fa28` are assigned to this component. The ledger is not evidence that every source line or binary byte was reviewed.
