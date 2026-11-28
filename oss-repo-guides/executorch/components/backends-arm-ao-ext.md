# Backends / Arm / Ao Ext

**Repository:** ExecuTorch · **Pinned revision:** [`48afcd7b824eb6e1a8e82c5916699c9a0812fa28`](https://github.com/pytorch/executorch/tree/48afcd7b824eb6e1a8e82c5916699c9a0812fa28) · **Tracked files:** 7

## Component responsibility

This study unit covers `backends/arm/ao_ext` and the files assigned below. Treat them as a module boundary: start with its public inputs or build entry, identify the graph/runtime/device state it owns, follow the call to the neighboring layer, then read the matching tests. The complete repository flow is in the [ExecuTorch traversal guide](../README.md).

## File-by-file map

Each tracked file is linked to a local code location when it has a readable declaration. The role/symbol cue gives you an entry point; read through callers, helpers, cleanup/error paths and the relevant test before marking a file understood.

| Tracked file | Entry symbol and role |
|---|---|
| [`backends/arm/ao_ext/__init__.py#L1`](../../../../OSS/executorch/backends/arm/ao_ext/__init__.py#L1) | Python module. Trace callers, graph/state ownership, errors, and the nearest test. |
| [`backends/arm/ao_ext/mxfp.py#L54`](../../../../OSS/executorch/backends/arm/ao_ext/mxfp.py#L54) | Default filter function that matches supported modules. **Symbols:** `mxfp_dtype_to_str` (L54), `mxfp_str_to_dtype` (L64), `_match_supported_modules` (L74), `_choose_tosa_scale` (L90), `_quantize_tosa_reference` (L129), `_cast_to_block_scaled_cpu_ref` (L162), `MXFPOpConfig` (L185), `block_size` (L193). |
| [`backends/arm/ao_ext/mxfp_tosa_lib.py#L1`](../../../../OSS/executorch/backends/arm/ao_ext/mxfp_tosa_lib.py#L1) | Python module. Trace callers, graph/state ownership, errors, and the nearest test. |
| [`backends/arm/ao_ext/mxfp_transform.py#L15`](../../../../OSS/executorch/backends/arm/ao_ext/mxfp_transform.py#L15) | Transforms a given module to use MXFP operations based on the provided **Symbols:** `_transform_to_mxfp` (L15). |
| [`backends/arm/ao_ext/ops/__init__.py#L1`](../../../../OSS/executorch/backends/arm/ao_ext/ops/__init__.py#L1) | Python module. Trace callers, graph/state ownership, errors, and the nearest test. |
| [`backends/arm/ao_ext/ops/mxfp_conv2d_op.py#L44`](../../../../OSS/executorch/backends/arm/ao_ext/ops/mxfp_conv2d_op.py#L44) | MXFP Conv2d transform for the Arm backend. **Symbols:** `_get_mx_elem_dtype` (L44), `_get_num_input_channels` (L55), `_conv2d_output_shape` (L65), `_mxfp_conv2d_fake` (L91), `_mxfp_conv2d_cpu` (L154), `MXFPConv2dOp` (L206), `__init__` (L209), `forward` (L246). |
| [`backends/arm/ao_ext/ops/mxfp_linear_op.py#L45`](../../../../OSS/executorch/backends/arm/ao_ext/ops/mxfp_linear_op.py#L45) | MXFP Linear transform for the Arm backend. **Symbols:** `_get_mx_elem_dtype` (L45), `_get_num_input_features` (L56), `_mxfp_linear_fake` (L69), `_mxfp_linear_cpu` (L106), `MXFPLinearOp` (L141), `__init__` (L144), `forward` (L172), `extra_repr` (L185). |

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
