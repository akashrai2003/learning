# Backends / Vulkan /  Passes

**Repository:** ExecuTorch · **Pinned revision:** [`48afcd7b824eb6e1a8e82c5916699c9a0812fa28`](https://github.com/pytorch/executorch/tree/48afcd7b824eb6e1a8e82c5916699c9a0812fa28) · **Tracked files:** 14

## Component responsibility

This study unit covers `backends/vulkan` and the files assigned below. Treat them as a module boundary: start with its public inputs or build entry, identify the graph/runtime/device state it owns, follow the call to the neighboring layer, then read the matching tests. The complete repository flow is in the [ExecuTorch traversal guide](../README.md).

## File-by-file map

Each tracked file is linked to a local code location when it has a readable declaration. The role/symbol cue gives you an entry point; read through callers, helpers, cleanup/error paths and the relevant test before marking a file understood.

| Tracked file | Entry symbol and role |
|---|---|
| [`backends/vulkan/_passes/BUCK#L1`](../../../../OSS/executorch/backends/vulkan/_passes/BUCK#L1) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. |
| [`backends/vulkan/_passes/__init__.py#L1`](../../../../OSS/executorch/backends/vulkan/_passes/__init__.py#L1) | Python module. Trace callers, graph/state ownership, errors, and the nearest test. |
| [`backends/vulkan/_passes/conv1d_as_conv2d.py#L31`](../../../../OSS/executorch/backends/vulkan/_passes/conv1d_as_conv2d.py#L31) | Rewrite eligible 1-D convolutions into a 2-D convolution over a singleton **Symbols:** `_reshape_fake` (L31), `Conv1dAsConv2dPass` (L39), `__init__` (L59), `_eligible` (L63), `_rewrite` (L107), `pad` (L135), `call` (L157). |
| [`backends/vulkan/_passes/fold_qdq.py#L14`](../../../../OSS/executorch/backends/vulkan/_passes/fold_qdq.py#L14) | Erase Q/DQ chain introduced by PT2E quantization workflow. It is assumed that all **Symbols:** `FoldQDQPass` (L14), `__init__` (L20), `call` (L23). |
| [`backends/vulkan/_passes/fuse_patterns.py#L17`](../../../../OSS/executorch/backends/vulkan/_passes/fuse_patterns.py#L17) | Python module: FusePatternsPass, __init__, call. Trace callers, graph/state ownership, errors, and the nearest test. **Symbols:** `FusePatternsPass` (L17), `__init__` (L18), `call` (L23). |
| [`backends/vulkan/_passes/fuse_quantized_ops.py#L27`](../../../../OSS/executorch/backends/vulkan/_passes/fuse_quantized_ops.py#L27) | Checks if the nodes surrounding a linear node matches the pattern for weight only **Symbols:** `matches_linear_qcnw_pattern` (L27), `pack_4bit_weight_tensor` (L100), `fuse_into_linear_qcnw_node` (L138), `FuseQuantizedOpsTransform` (L213), `__init__` (L214), `call` (L218). |
| [`backends/vulkan/_passes/insert_dtype_promotion.py#L36`](../../../../OSS/executorch/backends/vulkan/_passes/insert_dtype_promotion.py#L36) | Promote to common dtype following PyTorch type promotion rules. **Symbols:** `_promote_dtype` (L36), `InsertDtypePromotionPass` (L44), `call` (L50). |
| [`backends/vulkan/_passes/insert_prepack_nodes.py#L19`](../../../../OSS/executorch/backends/vulkan/_passes/insert_prepack_nodes.py#L19) | Insert `et_vk.prepack` nodes for constant tensors in the graph. The prepack operator **Symbols:** `insert_prepack_nodes` (L19). |
| [`backends/vulkan/_passes/remove_asserts.py#L22`](../../../../OSS/executorch/backends/vulkan/_passes/remove_asserts.py#L22) | Remove operators which perform assertions. These are not possible to execute in **Symbols:** `RemoveAssertsTransform` (L22), `call` (L34), `remove_asserts` (L44). |
| [`backends/vulkan/_passes/remove_redundant_ops.py#L21`](../../../../OSS/executorch/backends/vulkan/_passes/remove_redundant_ops.py#L21) | Trim certain operators to reduce unnecessary overhead. **Symbols:** `RemoveRedundantOpsTransform` (L21), `__init__` (L53), `_should_remove` (L56), `_remove` (L76), `call` (L86), `FoldForceFp16CastsPass` (L93), `call` (L112). |
| [`backends/vulkan/_passes/replace_instance_norm.py#L24`](../../../../OSS/executorch/backends/vulkan/_passes/replace_instance_norm.py#L24) | Replace ``aten._native_batch_norm_legit.no_stats`` with **Symbols:** `ReplaceInstanceNormPass` (L24), `__init__` (L41), `call` (L45). |
| [`backends/vulkan/_passes/squeeze_unsqueeze_inputs.py#L23`](../../../../OSS/executorch/backends/vulkan/_passes/squeeze_unsqueeze_inputs.py#L23) | Python module: SqueezeUnsqueezeInputs, should_squeeze, call_operator, _squeezable. Trace callers, graph/state ownership, errors, and the nearest test. **Symbols:** `SqueezeUnsqueezeInputs` (L23), `should_squeeze` (L29), `call_operator` (L48), `_squeezable` (L64). |
| [`backends/vulkan/_passes/tag_memory_meta_pass.py#L28`](../../../../OSS/executorch/backends/vulkan/_passes/tag_memory_meta_pass.py#L28) | Insert a clone node to transition the tensor associated with `arg` to a tensor with **Symbols:** `insert_transition_node` (L28), `set_arg_node_repr_or_transition` (L55), `single_node_impl` (L74), `TagMemoryMetaPass` (L134), `__init__` (L147), `is_valid_op_node` (L165), `is_non_constant_tensor_node` (L181), `get_node_cached_repsets` (L207). |
| [`backends/vulkan/_passes/targets.bzl#L4`](../../../../OSS/executorch/backends/vulkan/_passes/targets.bzl#L4) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. **Symbols:** `define_common_targets` (L4). |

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

**Coverage ledger:** 14 Git-tracked paths at `48afcd7b824eb6e1a8e82c5916699c9a0812fa28` are assigned to this component. The ledger is not evidence that every source line or binary byte was reviewed.
