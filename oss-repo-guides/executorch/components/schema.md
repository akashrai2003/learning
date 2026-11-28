# Schema

**Repository:** ExecuTorch · **Pinned revision:** [`48afcd7b824eb6e1a8e82c5916699c9a0812fa28`](https://github.com/pytorch/executorch/tree/48afcd7b824eb6e1a8e82c5916699c9a0812fa28) · **Tracked files:** 12

## Component responsibility

This study unit covers `schema` and the files assigned below. Treat them as a module boundary: start with its public inputs or build entry, identify the graph/runtime/device state it owns, follow the call to the neighboring layer, then read the matching tests. The complete repository flow is in the [ExecuTorch traversal guide](../README.md).

## File-by-file map

Each tracked file is linked to a local code location when it has a readable declaration. The role/symbol cue gives you an entry point; read through callers, helpers, cleanup/error paths and the relevant test before marking a file understood.

| Tracked file | Entry symbol and role |
|---|---|
| [`schema/BUCK#L1`](../../../../OSS/executorch/schema/BUCK#L1) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. |
| [`schema/CMakeLists.txt#L1`](../../../../OSS/executorch/schema/CMakeLists.txt#L1) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. |
| [`schema/README.md#L1`](../../../../OSS/executorch/schema/README.md#L1) | Documentation contract or workflow; connect its guidance to the implementation, example and test. |
| [`schema/extended_header.cpp#L1`](../../../../OSS/executorch/schema/extended_header.cpp#L1) | C/C++/CUDA implementation or interface. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. |
| [`schema/extended_header.h#L22`](../../../../OSS/executorch/schema/extended_header.h#L22) | C/C++/CUDA implementation or interface: ExtendedHeader. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. **Symbols:** `ExtendedHeader` (L22). |
| [`schema/program.fbs#L1`](../../../../OSS/executorch/schema/program.fbs#L1) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. |
| [`schema/scalar_type.fbs#L1`](../../../../OSS/executorch/schema/scalar_type.fbs#L1) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. |
| [`schema/targets.bzl#L17`](../../../../OSS/executorch/schema/targets.bzl#L17) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. **Symbols:** `_generate_schema_header` (L17), `define_common_targets` (L43). |
| [`schema/test/BUCK#L1`](../../../../OSS/executorch/schema/test/BUCK#L1) | Test/support file: fixtures or test setup. Read the fixture, assertion and implementation contract together. |
| [`schema/test/extended_header_test.cpp#L21`](../../../../OSS/executorch/schema/test/extended_header_test.cpp#L21) | Test/support file: ExtendedHeaderTest, ExtendedHeaderTest. Read the fixture, assertion and implementation contract together. **Symbols:** `ExtendedHeaderTest` (L21), `ExtendedHeaderTest` (L21). |
| [`schema/test/targets.bzl#L3`](../../../../OSS/executorch/schema/test/targets.bzl#L3) | Test/support file: define_common_targets. Read the fixture, assertion and implementation contract together. **Symbols:** `define_common_targets` (L3). |
| [`schema/test/test_schema.py#L15`](../../../../OSS/executorch/schema/test/test_schema.py#L15) | Test/support file: TestSchema, test_schema_sync, test_schema_version_constants_in_sync, read_constant. Read the fixture, assertion and implementation contract together. **Symbols:** `TestSchema` (L15), `test_schema_sync` (L16), `test_schema_version_constants_in_sync` (L51), `read_constant` (L78). |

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

**Coverage ledger:** 12 Git-tracked paths at `48afcd7b824eb6e1a8e82c5916699c9a0812fa28` are assigned to this component. The ledger is not evidence that every source line or binary byte was reviewed.
