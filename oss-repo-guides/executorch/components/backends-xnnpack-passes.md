# Backends / Xnnpack /  Passes

**Repository:** ExecuTorch · **Pinned revision:** [`48afcd7b824eb6e1a8e82c5916699c9a0812fa28`](https://github.com/pytorch/executorch/tree/48afcd7b824eb6e1a8e82c5916699c9a0812fa28) · **Tracked files:** 22

## Component responsibility

This study unit covers `backends/xnnpack` and the files assigned below. Treat them as a module boundary: start with its public inputs or build entry, identify the graph/runtime/device state it owns, follow the call to the neighboring layer, then read the matching tests. The complete repository flow is in the [ExecuTorch traversal guide](../README.md).

## File-by-file map

Each tracked file is linked to a local code location when it has a readable declaration. The role/symbol cue gives you an entry point; read through callers, helpers, cleanup/error paths and the relevant test before marking a file understood.

| Tracked file | Entry symbol and role |
|---|---|
| [`backends/xnnpack/_passes/BUCK#L1`](../../../../OSS/executorch/backends/xnnpack/_passes/BUCK#L1) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. |
| [`backends/xnnpack/_passes/__init__.py#L65`](../../../../OSS/executorch/backends/xnnpack/_passes/__init__.py#L65) | Python module: XNNPACKRemoveCloneOpsTransform, __init__, XNNPACKPassManager, __init__, exported_program, transform. Trace callers, graph/state ownership, errors, and the nearest test. **Symbols:** `XNNPACKRemoveCloneOpsTransform` (L65), `__init__` (L66), `XNNPACKPassManager` (L70), `__init__` (L71), `exported_program` (L114), `transform` (L117). |
| [`backends/xnnpack/_passes/channels_last_tagged_reshape_pass.py#L40`](../../../../OSS/executorch/backends/xnnpack/_passes/channels_last_tagged_reshape_pass.py#L40) | This pass is Internal to XNNPACK only! It is meant to give a new representation **Symbols:** `InputDimOrder` (L40), `ChannelsLastTaggedReshapePass` (L46), `mark_as_nhwc_node` (L129), `mark_as_nchw_node` (L133), `tag_node` (L136), `is_nhwc_node` (L143), `is_nchw_node` (L155), `is_nhwc_tensor` (L159). |
| [`backends/xnnpack/_passes/conv1d_unsqueeze_pass.py#L23`](../../../../OSS/executorch/backends/xnnpack/_passes/conv1d_unsqueeze_pass.py#L23) | This pass is used to change conv1d ops into conv2d since xnnpack only **Symbols:** `Conv1dUnsqueezePass` (L23), `create_node` (L33), `insert_q_dq_pair` (L47), `unsqueeze_kernel_weights` (L80), `call` (L125). |
| [`backends/xnnpack/_passes/convert_to_linear.py#L30`](../../../../OSS/executorch/backends/xnnpack/_passes/convert_to_linear.py#L30) | Python module: ConvertToLinearPass, find, get_arg, find_bias_for_mm, create_linear, call. Trace callers, graph/state ownership, errors, and the nearest test. **Symbols:** `ConvertToLinearPass` (L30), `find` (L43), `get_arg` (L65), `find_bias_for_mm` (L77), `create_linear` (L96), `call` (L153). |
| [`backends/xnnpack/_passes/convert_to_sdpa.py#L24`](../../../../OSS/executorch/backends/xnnpack/_passes/convert_to_sdpa.py#L24) | Python module: ConvertToSDPAPass, get_scale, assert_2d_mask, create_sdpa, call. Trace callers, graph/state ownership, errors, and the nearest test. **Symbols:** `ConvertToSDPAPass` (L24), `get_scale` (L25), `assert_2d_mask` (L54), `create_sdpa` (L63), `call` (L98). |
| [`backends/xnnpack/_passes/convert_to_upsample_bilinear2d.py#L18`](../../../../OSS/executorch/backends/xnnpack/_passes/convert_to_upsample_bilinear2d.py#L18) | Python module: ConvertToUpsampleBilinear2d, create_upsample_bilinear_2d, call. Trace callers, graph/state ownership, errors, and the nearest test. **Symbols:** `ConvertToUpsampleBilinear2d` (L18), `create_upsample_bilinear_2d` (L21), `call` (L54). |
| [`backends/xnnpack/_passes/decompose_batch_norm.py#L27`](../../../../OSS/executorch/backends/xnnpack/_passes/decompose_batch_norm.py#L27) | Decompose batchnorm operators into 1x1 depthwise convolution. **Symbols:** `DecomposeBatchNorm` (L27), `can_decompose_batch_norm` (L38), `compute_w_and_b` (L120), `replace_bn_node_with_conv` (L151), `decompose_node` (L234), `call` (L282). |
| [`backends/xnnpack/_passes/decompose_cat.py#L23`](../../../../OSS/executorch/backends/xnnpack/_passes/decompose_cat.py#L23) | XNNPACK's Concatenate operation only supports concatenation for <= 5 tensors **Symbols:** `DecomposeConcatenate` (L23), `call` (L38). |
| [`backends/xnnpack/_passes/decompose_conv_transpose.py#L26`](../../../../OSS/executorch/backends/xnnpack/_passes/decompose_conv_transpose.py#L26) | Lower a dense (groups == 1) 1-D or 2-D transposed conv whose kernel is a **Symbols:** `DecomposeConvTransposePass` (L26), `call` (L52), `_plan` (L74), `_decompose` (L118), `emit` (L159), `_constant_like` (L214). |
| [`backends/xnnpack/_passes/decompose_depthwise_conv_transpose.py#L27`](../../../../OSS/executorch/backends/xnnpack/_passes/decompose_depthwise_conv_transpose.py#L27) | Lower a depthwise transposed conv (groups == in_channels == out_channels) **Symbols:** `DecomposeDepthwiseConvTransposePass` (L27), `call` (L51), `_axis_phases` (L76), `_plan` (L93), `_decompose` (L136). |
| [`backends/xnnpack/_passes/fold_computed_params.py#L19`](../../../../OSS/executorch/backends/xnnpack/_passes/fold_computed_params.py#L19) | Folds the nodes that the partitioner tagged with COMPUTED_PARAM_TAG, which **Symbols:** `FoldComputedParamsPass` (L19), `call` (L25). |
| [`backends/xnnpack/_passes/fuse_activation_pass.py#L18`](../../../../OSS/executorch/backends/xnnpack/_passes/fuse_activation_pass.py#L18) | Some activations like ReLU and hardtanh can be fused with certain operators preceding it. **Symbols:** `FuseActivationPass` (L18), `get_fused_activation` (L40), `get_output_min_max_from_activation` (L45), `compose_output_min_max` (L63), `clip` (L71), `call` (L78). |
| [`backends/xnnpack/_passes/fuse_batch_norm.py#L28`](../../../../OSS/executorch/backends/xnnpack/_passes/fuse_batch_norm.py#L28) | BatchNorm can be implemented using 1x1 Depthwise Convolution. However, doing so will increase **Symbols:** `FuseBatchNormPass` (L28), `call` (L36), `can_fuse` (L82), `_fuse_ops` (L159). |
| [`backends/xnnpack/_passes/fuse_pad_into_conv_pass.py#L16`](../../../../OSS/executorch/backends/xnnpack/_passes/fuse_pad_into_conv_pass.py#L16) | Folds a zero-valued constant_pad_nd on the two spatial dims into the **Symbols:** `FusePadIntoConvPass` (L16), `get_fused_padding` (L39), `is_folded_pad` (L43), `_foldable` (L46), `call` (L67). |
| [`backends/xnnpack/_passes/insert_pad_qdq.py#L20`](../../../../OSS/executorch/backends/xnnpack/_passes/insert_pad_qdq.py#L20) | Inserts implicit quantize/dequantize pairs after constant_pad_nd nodes **Symbols:** `InsertPadQDQPass` (L20), `call` (L33). |
| [`backends/xnnpack/_passes/prelu_reshape_pass.py#L18`](../../../../OSS/executorch/backends/xnnpack/_passes/prelu_reshape_pass.py#L18) | This pass is used to modify the args of a PReLU node to make it compatible **Symbols:** `PReLUReshapePass` (L18), `call` (L27). |
| [`backends/xnnpack/_passes/propagate_custom_meta_pass.py#L13`](../../../../OSS/executorch/backends/xnnpack/_passes/propagate_custom_meta_pass.py#L13) | Pass to propagate node.meta['custom'] from parent nodes to their q/dq child nodes. **Symbols:** `PropagateCustomMetaPass` (L13), `call` (L20). |
| [`backends/xnnpack/_passes/remove_noop_expand_copy_pass.py#L13`](../../../../OSS/executorch/backends/xnnpack/_passes/remove_noop_expand_copy_pass.py#L13) | Remove ``expand_copy`` nodes that do not change tensor shape or dtype. **Symbols:** `RemoveNoopExpandCopyPass` (L13), `_is_noop_expand_copy` (L24), `call` (L44). |
| [`backends/xnnpack/_passes/remove_redundant_copy_pass.py#L18`](../../../../OSS/executorch/backends/xnnpack/_passes/remove_redundant_copy_pass.py#L18) | Python module: RemoveRedundantCopyPass, _safe_remove_node, _try_remove_regular_redundant_to_copy, _try_remove_quantized_redundant_to_copy, call. Trace callers, graph/state ownership, errors, and the nearest test. **Symbols:** `RemoveRedundantCopyPass` (L18), `_safe_remove_node` (L19), `_try_remove_regular_redundant_to_copy` (L23), `_try_remove_quantized_redundant_to_copy` (L70), `call` (L146). |
| [`backends/xnnpack/_passes/rewrite_fp16_silu.py#L12`](../../../../OSS/executorch/backends/xnnpack/_passes/rewrite_fp16_silu.py#L12) | Rewrite preserved FP16 SiLU into FP16 sigmoid and multiply. **Symbols:** `RewriteFp16SiluPass` (L12), `call` (L15). |
| [`backends/xnnpack/_passes/xnnpack_pass.py#L11`](../../../../OSS/executorch/backends/xnnpack/_passes/xnnpack_pass.py#L11) | An abstract interface for XNNPACK backend passes. **Symbols:** `XNNPACKPass` (L11), `__init__` (L16), `exported_program` (L21). |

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

**Coverage ledger:** 22 Git-tracked paths at `48afcd7b824eb6e1a8e82c5916699c9a0812fa28` are assigned to this component. The ledger is not evidence that every source line or binary byte was reviewed.
