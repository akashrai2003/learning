# Backends / Arm Direct Files

**Repository:** ExecuTorch · **Pinned revision:** [`48afcd7b824eb6e1a8e82c5916699c9a0812fa28`](https://github.com/pytorch/executorch/tree/48afcd7b824eb6e1a8e82c5916699c9a0812fa28) · **Tracked files:** 16

## Component responsibility

This study unit covers `backends/arm` and the files assigned below. Treat them as a module boundary: start with its public inputs or build entry, identify the graph/runtime/device state it owns, follow the call to the neighboring layer, then read the matching tests. The complete repository flow is in the [ExecuTorch traversal guide](../README.md).

## File-by-file map

Each tracked file is linked to a local code location when it has a readable declaration. The role/symbol cue gives you an entry point; read through callers, helpers, cleanup/error paths and the relevant test before marking a file understood.

| Tracked file | Entry symbol and role |
|---|---|
| [`backends/arm/BUCK#L1`](../../../../OSS/executorch/backends/arm/BUCK#L1) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. |
| [`backends/arm/CMakeLists.txt#L1`](../../../../OSS/executorch/backends/arm/CMakeLists.txt#L1) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. |
| [`backends/arm/MODELS.md#L1`](../../../../OSS/executorch/backends/arm/MODELS.md#L1) | # Note: Deep AutoEncoder requires manual Linear+BatchNorm1d fusion as the quantizer does not yet support this pattern. |
| [`backends/arm/README.md#L1`](../../../../OSS/executorch/backends/arm/README.md#L1) | Documentation contract or workflow; connect its guidance to the implementation, example and test. |
| [`backends/arm/SYMINT_ET_LOWERING.md#L20`](../../../../OSS/executorch/backends/arm/SYMINT_ET_LOWERING.md#L20) | sym_size = torch.ops.aten.sym_size.int(x, 0) **Symbols:** `GraphModule` (L20), `forward` (L21), `GraphModule` (L31), `forward` (L32), `GraphModule` (L127), `forward` (L128). |
| [`backends/arm/__init__.py#L57`](../../../../OSS/executorch/backends/arm/__init__.py#L57) | Public entry points for the Arm backend. **Symbols:** `__getattr__` (L57), `__dir__` (L67). |
| [`backends/arm/arm_vela.py#L46`](../../../../OSS/executorch/backends/arm/arm_vela.py#L46) | Size in bytes of the persistent region (base address 5). **Symbols:** `_persistent_region_size` (L46), `_persistent_init_image` (L76), `VelaExternalBlock` (L121), `VelaIO` (L131), `VelaIOLayout` (L140), `VelaCompileResult` (L149), `_as_int32` (L158), `vela_bin_pack_io` (L172). |
| [`backends/arm/constants.py#L1`](../../../../OSS/executorch/backends/arm/constants.py#L1) | Python module. Trace callers, graph/state ownership, errors, and the nearest test. |
| [`backends/arm/process_node.py#L32`](../../../../OSS/executorch/backends/arm/process_node.py#L32) | Normalize constant storage to the expected TOSA serializer dtype. **Symbols:** `_tensor_to_numpy` (L32), `_prepare_const_values_for_tosa_dtype` (L59), `_get_const_shape` (L82), `_is_packed_fp4_const` (L89), `_add_const` (L104), `process_call_function` (L142), `process_inputs` (L190), `process_inputs_to_parameters` (L215). |
| [`backends/arm/requirements-arm-ethos-u.txt#L1`](../../../../OSS/executorch/backends/arm/requirements-arm-ethos-u.txt#L1) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. |
| [`backends/arm/requirements-arm-model-explorer.txt#L1`](../../../../OSS/executorch/backends/arm/requirements-arm-model-explorer.txt#L1) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. |
| [`backends/arm/requirements-arm-models-test.txt#L1`](../../../../OSS/executorch/backends/arm/requirements-arm-models-test.txt#L1) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. |
| [`backends/arm/requirements-arm-ootb-test.txt#L1`](../../../../OSS/executorch/backends/arm/requirements-arm-ootb-test.txt#L1) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. |
| [`backends/arm/requirements-arm-tosa.txt#L1`](../../../../OSS/executorch/backends/arm/requirements-arm-tosa.txt#L1) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. |
| [`backends/arm/requirements-arm-vgf-runtime.txt#L1`](../../../../OSS/executorch/backends/arm/requirements-arm-vgf-runtime.txt#L1) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. |
| [`backends/arm/requirements-arm-vgf.txt#L1`](../../../../OSS/executorch/backends/arm/requirements-arm-vgf.txt#L1) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. |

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

**Coverage ledger:** 16 Git-tracked paths at `48afcd7b824eb6e1a8e82c5916699c9a0812fa28` are assigned to this component. The ledger is not evidence that every source line or binary byte was reviewed.
