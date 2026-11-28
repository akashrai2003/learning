# Backends / Arm / Common

**Repository:** ExecuTorch · **Pinned revision:** [`48afcd7b824eb6e1a8e82c5916699c9a0812fa28`](https://github.com/pytorch/executorch/tree/48afcd7b824eb6e1a8e82c5916699c9a0812fa28) · **Tracked files:** 7

## Component responsibility

This study unit covers `backends/arm/common` and the files assigned below. Treat them as a module boundary: start with its public inputs or build entry, identify the graph/runtime/device state it owns, follow the call to the neighboring layer, then read the matching tests. The complete repository flow is in the [ExecuTorch traversal guide](../README.md).

## File-by-file map

Each tracked file is linked to a local code location when it has a readable declaration. The role/symbol cue gives you an entry point; read through callers, helpers, cleanup/error paths and the relevant test before marking a file understood.

| Tracked file | Entry symbol and role |
|---|---|
| [`backends/arm/common/__init__.py#L1`](../../../../OSS/executorch/backends/arm/common/__init__.py#L1) | Python module. Trace callers, graph/state ownership, errors, and the nearest test. |
| [`backends/arm/common/annotation_meta.py#L13`](../../../../OSS/executorch/backends/arm/common/annotation_meta.py#L13) | Dataclass wrapper that behaves like a dict so serialization can treat it **Symbols:** `ArmAnnotationInfo` (L13), `__init__` (L22). |
| [`backends/arm/common/arm_compile_spec.py#L28`](../../../../OSS/executorch/backends/arm/common/arm_compile_spec.py#L28) | Base compile specification for Arm backend targets. **Symbols:** `ArmCompileSpec` (L28), `DebugMode` (L31), `_set_compile_specs` (L53), `_from_list` (L74), `_from_list_hook` (L163), `_validate` (L168), `_to_list` (L171), `_set_preserve_io_quantization` (L242). |
| [`backends/arm/common/as_strided_utils.py#L20`](../../../../OSS/executorch/backends/arm/common/as_strided_utils.py#L20) | Utility helpers shared across as_strided_copy handling. **Symbols:** `to_int` (L20), `maybe_static_sequence` (L27), `to_int_tuple` (L47), `contiguous_strides` (L64). |
| [`backends/arm/common/debug.py#L18`](../../../../OSS/executorch/backends/arm/common/debug.py#L18) | Python module: debug_node, get_node_debug_info, debug_tosa_dump, debug_fail. Trace callers, graph/state ownership, errors, and the nearest test. **Symbols:** `debug_node` (L18), `get_node_debug_info` (L23), `debug_tosa_dump` (L55), `debug_fail` (L69). |
| [`backends/arm/common/pipeline_config.py#L12`](../../../../OSS/executorch/backends/arm/common/pipeline_config.py#L12) | Options for decomposing softmax before lowering. **Symbols:** `SoftmaxDecompositionConfig` (L12), `LeakyReLULoweringConfig` (L19), `SDPASafeSoftmaxGuardPolicy` (L26), `QuantizeInfConfig` (L42), `ArmPassPipelineConfig` (L59), `is_default` (L97), `to_dict` (L107), `from_dict` (L123). |
| [`backends/arm/common/type.py#L12`](../../../../OSS/executorch/backends/arm/common/type.py#L12) | Type checking utilities. **Symbols:** `ensure_type` (L12). |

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

**Coverage ledger:** 7 Git-tracked paths at `48afcd7b824eb6e1a8e82c5916699c9a0812fa28` are assigned to this component. The ledger is not evidence that every source line or binary byte was reviewed.
