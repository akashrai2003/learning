# Backends / Samsung /  Passes

**Repository:** ExecuTorch · **Pinned revision:** [`48afcd7b824eb6e1a8e82c5916699c9a0812fa28`](https://github.com/pytorch/executorch/tree/48afcd7b824eb6e1a8e82c5916699c9a0812fa28) · **Tracked files:** 20

## Component responsibility

This study unit covers `backends/samsung` and the files assigned below. Treat them as a module boundary: start with its public inputs or build entry, identify the graph/runtime/device state it owns, follow the call to the neighboring layer, then read the matching tests. The complete repository flow is in the [ExecuTorch traversal guide](../README.md).

## File-by-file map

Each tracked file is linked to a local code location when it has a readable declaration. The role/symbol cue gives you an entry point; read through callers, helpers, cleanup/error paths and the relevant test before marking a file understood.

| Tracked file | Entry symbol and role |
|---|---|
| [`backends/samsung/_passes/__init__.py#L1`](../../../../OSS/executorch/backends/samsung/_passes/__init__.py#L1) | Python module. Trace callers, graph/state ownership, errors, and the nearest test. |
| [`backends/samsung/_passes/annotate_qparams.py#L20`](../../../../OSS/executorch/backends/samsung/_passes/annotate_qparams.py#L20) | This parse is to add quantize properties to node need to be quantized. **Symbols:** `AnnotateQparamsPass` (L20), `__init__` (L49), `_is_qdq` (L54), `_walk_qdq_chain_to_terminals` (L60), `_get_last_dqs` (L80), `_is_propagatable` (L89), `_propagate_into_dequant_users` (L105), `_propagate_quant_params` (L119). |
| [`backends/samsung/_passes/annotate_scalar_parameters.py#L15`](../../../../OSS/executorch/backends/samsung/_passes/annotate_scalar_parameters.py#L15) | Need to add quantization parameters for scalars for some ops **Symbols:** `AnnotateScalarParametersPass` (L15), `__init__` (L31), `annotate` (L35), `call` (L73). |
| [`backends/samsung/_passes/compose_rms_norm.py#L14`](../../../../OSS/executorch/backends/samsung/_passes/compose_rms_norm.py#L14) | Merge decomposed operators back to one super node. **Symbols:** `RecomposeRmsNorm` (L14), `__init__` (L19), `_get_eps_node` (L34), `_get_gamma_node` (L53), `_get_normalized_shape` (L59), `call` (L70). |
| [`backends/samsung/_passes/compute_const_attrs.py#L16`](../../../../OSS/executorch/backends/samsung/_passes/compute_const_attrs.py#L16) | Python module: ComputeConstAttrs, __init__, call, _collect_sym_size_int, get_propagated_attrs, replace_attrs. Trace callers, graph/state ownership, errors, and the nearest test. **Symbols:** `ComputeConstAttrs` (L16), `__init__` (L17), `call` (L20), `_collect_sym_size_int` (L28), `get_propagated_attrs` (L50), `replace_attrs` (L93), `replace_in_structure` (L101). |
| [`backends/samsung/_passes/conv1d_to_conv2d.py#L14`](../../../../OSS/executorch/backends/samsung/_passes/conv1d_to_conv2d.py#L14) | Python module: Conv1dToConv2d, __init__, update_kernel, call. Trace callers, graph/state ownership, errors, and the nearest test. **Symbols:** `Conv1dToConv2d` (L14), `__init__` (L15), `update_kernel` (L19), `call` (L50). |
| [`backends/samsung/_passes/customized_constant_prop.py#L18`](../../../../OSS/executorch/backends/samsung/_passes/customized_constant_prop.py#L18) | Official constant_prop_pass will not fold Q-DQ **Symbols:** `_constant_prop_context` (L18), `__init__` (L19), `__enter__` (L25), `__exit__` (L29), `get_nodes_in_const_subgraph` (L36), `RemoveMemoryFormat` (L45), `__init__` (L46), `remove_memory_format` (L50). |
| [`backends/samsung/_passes/decompose_einsum.py#L15`](../../../../OSS/executorch/backends/samsung/_passes/decompose_einsum.py#L15) | Decompose einsum for quantization annotation to work properly. **Symbols:** `DecomposeEinsum` (L15), `__init__` (L20), `call` (L23). |
| [`backends/samsung/_passes/decompose_glu.py#L15`](../../../../OSS/executorch/backends/samsung/_passes/decompose_glu.py#L15) | Decompose glu for quantization annotation to work properly. **Symbols:** `Glu` (L15), `__init__` (L16), `forward` (L20), `DecomposeGlu` (L24), `__init__` (L29), `call` (L32). |
| [`backends/samsung/_passes/decompose_linalg_vector_norm.py#L15`](../../../../OSS/executorch/backends/samsung/_passes/decompose_linalg_vector_norm.py#L15) | Decompose for math equivalent op. **Symbols:** `LinalgVectorNorm` (L15), `__init__` (L16), `forward` (L22), `DecomposeLinalgVectorNorm` (L40), `__init__` (L45), `call` (L49). |
| [`backends/samsung/_passes/decompose_remainder.py#L17`](../../../../OSS/executorch/backends/samsung/_passes/decompose_remainder.py#L17) | Decompose remainder.Scalar and remainder.Tensor using the identity: **Symbols:** `DecomposeRemainder` (L17), `__init__` (L23), `call` (L34). |
| [`backends/samsung/_passes/decompose_roll.py#L15`](../../../../OSS/executorch/backends/samsung/_passes/decompose_roll.py#L15) | Decompose roll into slice and cat. **Symbols:** `SliceCopy` (L15), `__init__` (L16), `forward` (L29), `DecomposeRoll` (L46), `__init__` (L51), `call` (L54). |
| [`backends/samsung/_passes/enn_pass_manager.py#L43`](../../../../OSS/executorch/backends/samsung/_passes/enn_pass_manager.py#L43) | Python module: EnnPassManager, __init__, _transform, transform_for_annotation_pass, transform_for_export_pass, transform_for_preprocess_pass. Trace callers, graph/state ownership, errors, and the nearest test. **Symbols:** `EnnPassManager` (L43), `__init__` (L44), `_transform` (L47), `transform_for_annotation_pass` (L52), `transform_for_export_pass` (L62), `transform_for_preprocess_pass` (L70). |
| [`backends/samsung/_passes/fold_qdq.py#L13`](../../../../OSS/executorch/backends/samsung/_passes/fold_qdq.py#L13) | Python module: FoldQDQPass, __init__, _fold, call. Trace callers, graph/state ownership, errors, and the nearest test. **Symbols:** `FoldQDQPass` (L13), `__init__` (L14), `_fold` (L17), `call` (L31). |
| [`backends/samsung/_passes/fuse_activation.py#L16`](../../../../OSS/executorch/backends/samsung/_passes/fuse_activation.py#L16) | Python module: map_hardtan_relux, FuseActivationPass, _fuse, get_target_src_act, call. Trace callers, graph/state ownership, errors, and the nearest test. **Symbols:** `map_hardtan_relux` (L16), `FuseActivationPass` (L27), `_fuse` (L41), `get_target_src_act` (L58), `call` (L73). |
| [`backends/samsung/_passes/insert_qdq.py#L21`](../../../../OSS/executorch/backends/samsung/_passes/insert_qdq.py#L21) | Python module: QType, InsertQDQPass, __init__, _create_qdq_node, _add_dq_after, _add_q_after. Trace callers, graph/state ownership, errors, and the nearest test. **Symbols:** `QType` (L21), `InsertQDQPass` (L26), `__init__` (L35), `_create_qdq_node` (L39), `_add_dq_after` (L87), `_add_q_after` (L98), `_add_q_before` (L113), `_add_dq_before` (L127). |
| [`backends/samsung/_passes/remove_useless_ops.py#L25`](../../../../OSS/executorch/backends/samsung/_passes/remove_useless_ops.py#L25) | Python module: can_remove, RemoveUselessOpPass, __init__, gen_pattern_as_strided_copy, _fold_as_strided_copy, _remove_useless. Trace callers, graph/state ownership, errors, and the nearest test. **Symbols:** `can_remove` (L25), `RemoveUselessOpPass` (L39), `__init__` (L40), `gen_pattern_as_strided_copy` (L43), `_fold_as_strided_copy` (L67), `_remove_useless` (L78), `call` (L90). |
| [`backends/samsung/_passes/replace_inf_values.py#L11`](../../../../OSS/executorch/backends/samsung/_passes/replace_inf_values.py#L11) | Due to limitation in QNN, change inf or -inf to arbitrary value in quantization. **Symbols:** `ReplaceInfValues` (L11), `__init__` (L16), `call` (L19). |
| [`backends/samsung/_passes/replace_scalar_ops.py#L17`](../../../../OSS/executorch/backends/samsung/_passes/replace_scalar_ops.py#L17) | Python module: ReplaceOpsWithScalar, __init__, call_operator. Trace callers, graph/state ownership, errors, and the nearest test. **Symbols:** `ReplaceOpsWithScalar` (L17), `__init__` (L28), `call_operator` (L31). |
| [`backends/samsung/_passes/utils.py#L13`](../../../../OSS/executorch/backends/samsung/_passes/utils.py#L13) | Copy meta["nn_module_stack"] from src node to target node if existing. **Symbols:** `none_quant_tensor_quant_meta` (L13), `copy_nn_module_stack` (L21), `merge_decomposed_graph` (L29), `default_output_process` (L40), `copy_meta` (L68), `create_const_node` (L77). |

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

**Coverage ledger:** 20 Git-tracked paths at `48afcd7b824eb6e1a8e82c5916699c9a0812fa28` are assigned to this component. The ledger is not evidence that every source line or binary byte was reviewed.
