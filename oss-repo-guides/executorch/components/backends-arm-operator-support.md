# Backends / Arm / Operator Support

**Repository:** ExecuTorch · **Pinned revision:** [`48afcd7b824eb6e1a8e82c5916699c9a0812fa28`](https://github.com/pytorch/executorch/tree/48afcd7b824eb6e1a8e82c5916699c9a0812fa28) · **Tracked files:** 28

## Component responsibility

This study unit covers `backends/arm/operator_support` and the files assigned below. Treat them as a module boundary: start with its public inputs or build entry, identify the graph/runtime/device state it owns, follow the call to the neighboring layer, then read the matching tests. The complete repository flow is in the [ExecuTorch traversal guide](../README.md).

## File-by-file map

Each tracked file is linked to a local code location when it has a readable declaration. The role/symbol cue gives you an entry point; read through callers, helpers, cleanup/error paths and the relevant test before marking a file understood.

| Tracked file | Entry symbol and role |
|---|---|
| [`backends/arm/operator_support/BUCK#L1`](../../../../OSS/executorch/backends/arm/operator_support/BUCK#L1) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. |
| [`backends/arm/operator_support/__init__.py#L1`](../../../../OSS/executorch/backends/arm/operator_support/__init__.py#L1) | Python module. Trace callers, graph/state ownership, errors, and the nearest test. |
| [`backends/arm/operator_support/as_strided_copy_support.py#L26`](../../../../OSS/executorch/backends/arm/operator_support/as_strided_copy_support.py#L26) | Declare operator support for aten.as_strided_copy in the TOSA backend. **Symbols:** `_arg_from_node` (L26), `_extract_static_args` (L36), `AsStridedCopySupported` (L72), `is_node_tosa_supported` (L77), `_stride_matches` (L97). |
| [`backends/arm/operator_support/bool_bitwise_support.py#L19`](../../../../OSS/executorch/backends/arm/operator_support/bool_bitwise_support.py#L19) | Allow boolean bitwise ops, which are lowered to logical ops. **Symbols:** `BoolBitwiseSupported` (L19), `is_node_tosa_supported` (L34). |
| [`backends/arm/operator_support/clone_dim_order_support.py#L27`](../../../../OSS/executorch/backends/arm/operator_support/clone_dim_order_support.py#L27) | Declare operator support for dim-order clone in TOSA. **Symbols:** `CloneSupported` (L27), `is_node_tosa_supported` (L32). |
| [`backends/arm/operator_support/control_flow_support.py#L24`](../../../../OSS/executorch/backends/arm/operator_support/control_flow_support.py#L24) | Check that all nested control-flow ops within this submodule are also **Symbols:** `_owning_graph_module` (L24), `_fully_partitioned` (L31), `_submodules_fully_partitioned` (L68), `_tosa_spec_supports_cf` (L105), `ControlFlowSubmoduleSupportList` (L109), `is_node_supported` (L112), `ControlFlowSubmoduleSupported` (L118), `__init__` (L125). |
| [`backends/arm/operator_support/convolution_support.py#L31`](../../../../OSS/executorch/backends/arm/operator_support/convolution_support.py#L31) | Declare operator support for ``aten.convolution`` in TOSA. **Symbols:** `ConvolutionSupported` (L31), `is_node_tosa_supported` (L39), `_get_weight_qargs` (L63), `_has_per_channel_weight` (L71), `_check_output_padding` (L78), `_get_conv_params` (L88), `_get_transposed_conv_dilation` (L101), `_check_transposed_support` (L106). |
| [`backends/arm/operator_support/dtype_support.py#L13`](../../../../OSS/executorch/backends/arm/operator_support/dtype_support.py#L13) | Provide shared dtype checks for TOSA operator support. **Symbols:** `is_indexing_dtype_supported` (L13). |
| [`backends/arm/operator_support/embedding_support.py#L24`](../../../../OSS/executorch/backends/arm/operator_support/embedding_support.py#L24) | Declare operator support for ``aten.embedding`` in TOSA. **Symbols:** `EmbeddingSupported` (L24), `is_node_tosa_supported` (L29). |
| [`backends/arm/operator_support/ethos_u55_support.py#L33`](../../../../OSS/executorch/backends/arm/operator_support/ethos_u55_support.py#L33) | Provide Ethos-U55 specific operator support checks. **Symbols:** `_try_determine_dtype` (L33), `EthosU55DtypeSupport` (L59), `__init__` (L70), `is_node_supported` (L96), `EthosU55NotSupported` (L171), `__init__` (L221), `is_node_supported` (L234), `EthosU55ResizeCheck` (L256). |
| [`backends/arm/operator_support/gather_support.py#L53`](../../../../OSS/executorch/backends/arm/operator_support/gather_support.py#L53) | Declare operator support for ``edge.aten.gather`` in TOSA. **Symbols:** `GatherSupported` (L53), `is_node_tosa_supported` (L58). |
| [`backends/arm/operator_support/index_put_support.py#L22`](../../../../OSS/executorch/backends/arm/operator_support/index_put_support.py#L22) | Declare operator support for ``aten.index_put``. **Symbols:** `IndexPutSupported` (L22), `is_node_tosa_supported` (L36). |
| [`backends/arm/operator_support/index_select_support.py#L33`](../../../../OSS/executorch/backends/arm/operator_support/index_select_support.py#L33) | Declare operator support for ``aten.index_select`` in TOSA. **Symbols:** `IndexSelectSupported` (L33), `is_node_tosa_supported` (L38). |
| [`backends/arm/operator_support/index_tensor_support.py#L30`](../../../../OSS/executorch/backends/arm/operator_support/index_tensor_support.py#L30) | Provide TOSA support checks for ``aten.index.Tensor``. **Symbols:** `_has_leading_full_slices_only` (L30), `IndexTensorSupported` (L40), `_are_shapes_supported` (L112), `is_node_tosa_supported` (L146). |
| [`backends/arm/operator_support/minmax_support.py#L22`](../../../../OSS/executorch/backends/arm/operator_support/minmax_support.py#L22) | Declare operator support for min/max along a dimension in TOSA. **Symbols:** `MinMaxSupported` (L22), `is_node_tosa_supported` (L33). |
| [`backends/arm/operator_support/pool_2d_support.py#L31`](../../../../OSS/executorch/backends/arm/operator_support/pool_2d_support.py#L31) | Provide TOSA support checks for 2D pooling. **Symbols:** `kernel_check` (L31), `stride_check` (L49), `dim_check` (L62), `dilation_check` (L80), `AvgPool2dSupported` (L118), `is_node_tosa_supported` (L130), `MaxPool2dSupported` (L212), `is_node_tosa_supported` (L229). |
| [`backends/arm/operator_support/reduce_sum_support.py#L22`](../../../../OSS/executorch/backends/arm/operator_support/reduce_sum_support.py#L22) | Declare operator support for ``aten.sum.dim_IntList`` in TOSA. **Symbols:** `SumSupported` (L22), `is_node_tosa_supported` (L27). |
| [`backends/arm/operator_support/right_shift_support.py#L27`](../../../../OSS/executorch/backends/arm/operator_support/right_shift_support.py#L27) | Declare operator support for bitwise right-shift in TOSA. **Symbols:** `RightShiftSupported` (L27), `is_node_tosa_supported` (L35). |
| [`backends/arm/operator_support/roll_support.py#L22`](../../../../OSS/executorch/backends/arm/operator_support/roll_support.py#L22) | Provide TOSA support checks for statically decomposable rolls. **Symbols:** `is_decomposable_roll_node` (L22), `RollSupported` (L50), `is_node_tosa_supported` (L55). |
| [`backends/arm/operator_support/slice_copy_support.py#L32`](../../../../OSS/executorch/backends/arm/operator_support/slice_copy_support.py#L32) | Declare operator support for ``aten.slice_copy`` in TOSA. **Symbols:** `SliceCopySupported` (L32), `_has_symbolic_bound` (L38), `_has_no_non_positive_static_output_size` (L47), `_has_valid_slice_arguments` (L53), `is_node_tosa_supported` (L67). |
| [`backends/arm/operator_support/symint_arithmetic_support.py#L18`](../../../../OSS/executorch/backends/arm/operator_support/symint_arithmetic_support.py#L18) | Allow symbolic integer arithmetic with the TOSA shape extension. **Symbols:** `SymIntArithmeticSupport` (L18), `is_node_tosa_supported` (L30). |
| [`backends/arm/operator_support/to_dim_order_copy_support.py#L37`](../../../../OSS/executorch/backends/arm/operator_support/to_dim_order_copy_support.py#L37) | Declare operator support for ``_to_dim_order_copy`` in TOSA. **Symbols:** `ToCopySupported` (L37), `_is_quantized_identity_cast` (L45), `is_node_tosa_supported` (L58). |
| [`backends/arm/operator_support/topk_support.py#L21`](../../../../OSS/executorch/backends/arm/operator_support/topk_support.py#L21) | Gate finite-score static TopK lowering and its index interfaces. **Symbols:** `TopKSupported` (L21), `is_node_tosa_supported` (L27). |
| [`backends/arm/operator_support/tosa_profile_supported_op_lists.py#L1`](../../../../OSS/executorch/backends/arm/operator_support/tosa_profile_supported_op_lists.py#L1) | Define TOSA profile support lists for INT and FP. |
| [`backends/arm/operator_support/tosa_supported_operators.py#L96`](../../../../OSS/executorch/backends/arm/operator_support/tosa_supported_operators.py#L96) | Provide operator-support checks and registries for TOSA delegation. **Symbols:** `SupportedTOSAOperatorCheck` (L96), `__init__` (L110), `is_node_supported` (L126), `is_node_tosa_supported` (L144), `register_tosa_support_check` (L166), `_is_integer_dtype` (L182), `ProductSupported` (L187), `_supported_dtypes` (L197). |
| [`backends/arm/operator_support/unfold_copy_support.py#L40`](../../../../OSS/executorch/backends/arm/operator_support/unfold_copy_support.py#L40) | Declare operator support for ``edge.aten.unfold_copy`` in TOSA. **Symbols:** `UnfoldCopySupported` (L40), `is_node_tosa_supported` (L45). |
| [`backends/arm/operator_support/upsample_support.py#L23`](../../../../OSS/executorch/backends/arm/operator_support/upsample_support.py#L23) | Provide TOSA support checks for upsample operators. **Symbols:** `_is_upsample_node_tosa_supported` (L23), `UpsampleNearest2dSupported` (L94), `is_node_tosa_supported` (L99), `UpsampleBilinear2dSupported` (L108), `is_node_tosa_supported` (L115). |
| [`backends/arm/operator_support/where_support.py#L21`](../../../../OSS/executorch/backends/arm/operator_support/where_support.py#L21) | Python module: WhereSupported, is_node_tosa_supported. Trace callers, graph/state ownership, errors, and the nearest test. **Symbols:** `WhereSupported` (L21), `is_node_tosa_supported` (L24). |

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

**Coverage ledger:** 28 Git-tracked paths at `48afcd7b824eb6e1a8e82c5916699c9a0812fa28` are assigned to this component. The ledger is not evidence that every source line or binary byte was reviewed.
