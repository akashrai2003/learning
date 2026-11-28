# Extension / Flat Tensor

**Repository:** ExecuTorch · **Pinned revision:** [`48afcd7b824eb6e1a8e82c5916699c9a0812fa28`](https://github.com/pytorch/executorch/tree/48afcd7b824eb6e1a8e82c5916699c9a0812fa28) · **Tracked files:** 26

## Component responsibility

This study unit covers `extension/flat_tensor` and the files assigned below. Treat them as a module boundary: start with its public inputs or build entry, identify the graph/runtime/device state it owns, follow the call to the neighboring layer, then read the matching tests. The complete repository flow is in the [ExecuTorch traversal guide](../README.md).

## File-by-file map

Each tracked file is linked to a local code location when it has a readable declaration. The role/symbol cue gives you an entry point; read through callers, helpers, cleanup/error paths and the relevant test before marking a file understood.

| Tracked file | Entry symbol and role |
|---|---|
| [`extension/flat_tensor/BUCK#L1`](../../../../OSS/executorch/extension/flat_tensor/BUCK#L1) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. |
| [`extension/flat_tensor/CMakeLists.txt#L1`](../../../../OSS/executorch/extension/flat_tensor/CMakeLists.txt#L1) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. |
| [`extension/flat_tensor/README.md#L1`](../../../../OSS/executorch/extension/flat_tensor/README.md#L1) | See [executorch/schema/README.md](https://github.com/pytorch/executorch/blob/main/schema/README.md). |
| [`extension/flat_tensor/__init__.py`](../../../../OSS/executorch/extension/flat_tensor/__init__.py) | Empty marker/namespace file; its package boundary is represented by neighboring source modules. |
| [`extension/flat_tensor/flat_tensor_data_map.cpp#L1`](../../../../OSS/executorch/extension/flat_tensor/flat_tensor_data_map.cpp#L1) | C/C++/CUDA implementation or interface. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. |
| [`extension/flat_tensor/flat_tensor_data_map.h#L26`](../../../../OSS/executorch/extension/flat_tensor/flat_tensor_data_map.h#L26) | C/C++/CUDA implementation or interface: FlatTensor, FlatTensorDataMap, FlatTensorDataMap. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. **Symbols:** `FlatTensor` (L26), `FlatTensorDataMap` (L35), `FlatTensorDataMap` (L35). |
| [`extension/flat_tensor/serialize/BUCK#L1`](../../../../OSS/executorch/extension/flat_tensor/serialize/BUCK#L1) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. |
| [`extension/flat_tensor/serialize/CMakeLists.txt#L1`](../../../../OSS/executorch/extension/flat_tensor/serialize/CMakeLists.txt#L1) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. |
| [`extension/flat_tensor/serialize/__init__.py`](../../../../OSS/executorch/extension/flat_tensor/serialize/__init__.py) | Empty marker/namespace file; its package boundary is represented by neighboring source modules. |
| [`extension/flat_tensor/serialize/flat_tensor.fbs#L1`](../../../../OSS/executorch/extension/flat_tensor/serialize/flat_tensor.fbs#L1) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. |
| [`extension/flat_tensor/serialize/flat_tensor_header.cpp#L1`](../../../../OSS/executorch/extension/flat_tensor/serialize/flat_tensor_header.cpp#L1) | C/C++/CUDA implementation or interface. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. |
| [`extension/flat_tensor/serialize/flat_tensor_header.h#L19`](../../../../OSS/executorch/extension/flat_tensor/serialize/flat_tensor_header.h#L19) | C/C++/CUDA implementation or interface: FlatTensorHeader. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. **Symbols:** `FlatTensorHeader` (L19). |
| [`extension/flat_tensor/serialize/flat_tensor_schema.py#L18`](../../../../OSS/executorch/extension/flat_tensor/serialize/flat_tensor_schema.py#L18) | Python module: DataSegment, NamedData, FlatTensor. Trace callers, graph/state ownership, errors, and the nearest test. **Symbols:** `DataSegment` (L18), `NamedData` (L24), `FlatTensor` (L31). |
| [`extension/flat_tensor/serialize/scalar_type.fbs#L1`](../../../../OSS/executorch/extension/flat_tensor/serialize/scalar_type.fbs#L1) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. |
| [`extension/flat_tensor/serialize/serialize.cpp#L1`](../../../../OSS/executorch/extension/flat_tensor/serialize/serialize.cpp#L1) | C/C++/CUDA implementation or interface. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. |
| [`extension/flat_tensor/serialize/serialize.h#L1`](../../../../OSS/executorch/extension/flat_tensor/serialize/serialize.h#L1) | C/C++/CUDA implementation or interface. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. |
| [`extension/flat_tensor/serialize/serialize.py#L54`](../../../../OSS/executorch/extension/flat_tensor/serialize/serialize.py#L54) | Serializes a FlatTensor to a flatbuffer and returns the serialized data. **Symbols:** `_serialize_to_flatbuffer` (L54), `_deserialize_to_flat_tensor` (L78), `FlatTensorConfig` (L105), `FlatTensorHeader` (L110), `from_bytes` (L150), `is_valid` (L180), `to_bytes` (L187), `_get_extended_header` (L217). |
| [`extension/flat_tensor/serialize/targets.bzl#L3`](../../../../OSS/executorch/extension/flat_tensor/serialize/targets.bzl#L3) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. **Symbols:** `define_common_targets` (L3). |
| [`extension/flat_tensor/targets.bzl#L3`](../../../../OSS/executorch/extension/flat_tensor/targets.bzl#L3) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. **Symbols:** `define_common_targets` (L3). |
| [`extension/flat_tensor/test/BUCK#L1`](../../../../OSS/executorch/extension/flat_tensor/test/BUCK#L1) | Test/support file: fixtures or test setup. Read the fixture, assertion and implementation contract together. |
| [`extension/flat_tensor/test/CMakeLists.txt#L1`](../../../../OSS/executorch/extension/flat_tensor/test/CMakeLists.txt#L1) | Test/support file: fixtures or test setup. Read the fixture, assertion and implementation contract together. |
| [`extension/flat_tensor/test/flat_tensor_data_map_test.cpp#L27`](../../../../OSS/executorch/extension/flat_tensor/test/flat_tensor_data_map_test.cpp#L27) | Test/support file: FlatTensorDataMapTest, FlatTensorDataMapTest, SegmentSpec, WideOffsetDataLoader, WideOffsetDataLoader. Read the fixture, assertion and implementation contract together. **Symbols:** `FlatTensorDataMapTest` (L27), `FlatTensorDataMapTest` (L27), `SegmentSpec` (L200), `WideOffsetDataLoader` (L278), `WideOffsetDataLoader` (L278). |
| [`extension/flat_tensor/test/flat_tensor_header_test.cpp#L21`](../../../../OSS/executorch/extension/flat_tensor/test/flat_tensor_header_test.cpp#L21) | Test/support file: FlatTensorHeaderTest, FlatTensorHeaderTest. Read the fixture, assertion and implementation contract together. **Symbols:** `FlatTensorHeaderTest` (L21), `FlatTensorHeaderTest` (L21). |
| [`extension/flat_tensor/test/targets.bzl#L3`](../../../../OSS/executorch/extension/flat_tensor/test/targets.bzl#L3) | Test/support file: define_common_targets. Read the fixture, assertion and implementation contract together. **Symbols:** `define_common_targets` (L3). |
| [`extension/flat_tensor/test/test_serialize.cpp#L26`](../../../../OSS/executorch/extension/flat_tensor/test/test_serialize.cpp#L26) | Test/support file: FlatTensorSerializeTest, FlatTensorSerializeTest. Read the fixture, assertion and implementation contract together. **Symbols:** `FlatTensorSerializeTest` (L26), `FlatTensorSerializeTest` (L26). |
| [`extension/flat_tensor/test/test_serialize.py#L90`](../../../../OSS/executorch/extension/flat_tensor/test/test_serialize.py#L90) | Test/support file: TestSerialize, check_tensor_layout, _check_named_data_entries, _serialize_with_alignment, test_serialize_default_alignment. Read the fixture, assertion and implementation contract together. **Symbols:** `TestSerialize` (L90), `check_tensor_layout` (L92), `_check_named_data_entries` (L101), `_serialize_with_alignment` (L117), `test_serialize_default_alignment` (L252), `test_serialize_align_4096` (L256), `test_serialize_align_1024` (L260), `test_serialize_aliases_combine_alignment` (L264). |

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

**Coverage ledger:** 26 Git-tracked paths at `48afcd7b824eb6e1a8e82c5916699c9a0812fa28` are assigned to this component. The ledger is not evidence that every source line or binary byte was reviewed.
