# Backends / Xnnpack / Utils

**Repository:** ExecuTorch · **Pinned revision:** [`48afcd7b824eb6e1a8e82c5916699c9a0812fa28`](https://github.com/pytorch/executorch/tree/48afcd7b824eb6e1a8e82c5916699c9a0812fa28) · **Tracked files:** 6

## Component responsibility

This study unit covers `backends/xnnpack/utils` and the files assigned below. Treat them as a module boundary: start with its public inputs or build entry, identify the graph/runtime/device state it owns, follow the call to the neighboring layer, then read the matching tests. The complete repository flow is in the [ExecuTorch traversal guide](../README.md).

## File-by-file map

Each tracked file is linked to a local code location when it has a readable declaration. The role/symbol cue gives you an entry point; read through callers, helpers, cleanup/error paths and the relevant test before marking a file understood.

| Tracked file | Entry symbol and role |
|---|---|
| [`backends/xnnpack/utils/BUCK#L1`](../../../../OSS/executorch/backends/xnnpack/utils/BUCK#L1) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. |
| [`backends/xnnpack/utils/configs.py#L19`](../../../../OSS/executorch/backends/xnnpack/utils/configs.py#L19) | Python module: get_xnnpack_edge_compile_config, get_transform_passes, get_xnnpack_executorch_backend_config. Trace callers, graph/state ownership, errors, and the nearest test. **Symbols:** `get_xnnpack_edge_compile_config` (L19), `get_transform_passes` (L27), `get_xnnpack_executorch_backend_config` (L34). |
| [`backends/xnnpack/utils/gen_xnnpack_constants.sh#L1`](../../../../OSS/executorch/backends/xnnpack/utils/gen_xnnpack_constants.sh#L1) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. |
| [`backends/xnnpack/utils/quant_utils.py#L52`](../../../../OSS/executorch/backends/xnnpack/utils/quant_utils.py#L52) | Python module: tag_as_implicit_q_dq, is_tagged_as_implicit_q_dq, is_dynamic_qdq, is_qparam, is_quant, is_dequant. Trace callers, graph/state ownership, errors, and the nearest test. **Symbols:** `tag_as_implicit_q_dq` (L52), `is_tagged_as_implicit_q_dq` (L56), `is_dynamic_qdq` (L60), `is_qparam` (L87), `is_quant` (L95), `is_dequant` (L103), `is_per_channel` (L111), `is_per_tensor` (L121). |
| [`backends/xnnpack/utils/utils.py#L37`](../../../../OSS/executorch/backends/xnnpack/utils/utils.py#L37) | Raises runtime error if condition is false, with the given error message **Symbols:** `check_or_raise` (L37), `is_node` (L49), `is_getitem` (L56), `get_input_node` (L63), `is_dtype_cast` (L67), `normalize_mean_dims` (L79), `is_global_avg_pool_mean` (L96), `normalize_pool2d_args` (L113). |
| [`backends/xnnpack/utils/xnnpack_constants.py#L1`](../../../../OSS/executorch/backends/xnnpack/utils/xnnpack_constants.py#L1) | Python module. Trace callers, graph/state ownership, errors, and the nearest test. |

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

**Coverage ledger:** 6 Git-tracked paths at `48afcd7b824eb6e1a8e82c5916699c9a0812fa28` are assigned to this component. The ledger is not evidence that every source line or binary byte was reviewed.
