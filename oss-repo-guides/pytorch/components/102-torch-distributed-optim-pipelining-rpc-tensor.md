# Component 102: torch/distributed / optim, pipelining, rpc, tensor

> **Pinned snapshot:** [`ec57b6910b07`](https://github.com/pytorch/pytorch/tree/ec57b6910b07c180a33fc6ad614effe5e9772ffd) · **Assigned tracked files:** 103 · **Common types:** `.py` 99, `.md` 2, `.pyi` 1, `.js` 1

## Responsibility and collaboration

The torch tree contains Python APIs, compiler/export/distributed systems and C++ bindings. Public behavior typically crosses into ATen/c10; matching tests and docs define compatibility expectations.

**Exact scope:** `torch/distributed/optim`, `torch/distributed/pipelining`, `torch/distributed/rpc`, `torch/distributed/rpc/_testing`, `torch/distributed/tensor`, `torch/distributed/tensor/_ops`, `torch/distributed/tensor/debug`, `torch/distributed/tensor/examples`, `torch/distributed/tensor/experimental`, `torch/distributed/tensor/experimental/_context_parallel`, `torch/distributed/tensor/parallel`. Each path in the ledger is assigned to this guide exactly once.



## Subsystem flow and neighboring code

**Distributed Python API flow:** Trace the public API through composable wrappers and state managers into ProcessGroup or DTensor placements/collectives. Record rank ownership, mesh/placement metadata, parameter/gradient state and communication ordering; follow hooks and optimizer/pipeline wrappers to their native backend calls. Validate with multi-process tests, then compare the corresponding native c10d and RPC components.

**Scope-specific walk:** This shard includes distributed optimizers, pipelining, RPC and DTensor APIs. Trace state and ownership through optimizer hooks, pipeline stage scheduling or mesh placements into collective/RPC calls; verify ordering, serialization and teardown in multiprocess tests, then follow the native layer in 096–097.

Use the exact-scope list and role hints below to map its owned files; confirm call edges in the source because directory co-location alone does not establish a runtime dependency. Neighboring routes: [046](../components/046-test-distributed-direct-files-composable-pycute-shard-more.md), [047](../components/047-test-distributed-tensor.md), [096](../components/096-torch-csrc-distributed-direct-files-autograd-c10d-fsdp.md), [097](../components/097-torch-csrc-distributed-rpc.md), [101](../components/101-torch-distributed-direct-files-backends-composable-hooks-more.md), [037](../components/037-test-direct-files-ao-autograd-backends-more.md) and the matching phase in [repo traversal Phase 9](../README.md#phase-9). These links connect the scope to the generator/runtime/test boundaries; they are not inferred ownership claims.



**Line anchors to open first:**

- [`torch/distributed/rpc/api.py` — _require_initialized](<../../../../OSS/pytorch/torch/distributed/rpc/api.py#L91>) · [pinned upstream](https://github.com/pytorch/pytorch/blob/ec57b6910b07c180a33fc6ad614effe5e9772ffd/torch/distributed/rpc/api.py#L91)

## Traversal method

1. Start with this scope's public headers, entry points, schemas, configuration and README files, identified by their path and role hints below.
2. For each source file, record inputs, owned state, side effects, errors and outward dependencies. For each test, identify setup, oracle, assertion and cleanup. For each fixture, find its consumer.
3. Follow each dependency into its owner component guide. Read the entire file when studying; do not infer full behavior from a filename or a symbol list.
4. Mark a file *deep-read* only after reviewing it in full and following its relevant callers/tests. Hints below are generated from full-file AST/declaration/heading/config scans; they are indexes, not claims that every line has been semantically reviewed.

## File-level coverage ledger

<details>
<summary>Expand the complete file list for this component</summary>

| Tracked file | Role hint from full-file scan |
|---|---|
| [`torch/distributed/optim/__init__.py`](../../../../OSS/pytorch/torch/distributed/optim/__init__.py) | Python module; top-level: __all__; :mod:`torch.distributed.optim` exposes DistributedOptimizer, which takes a list of remote parameters (:class:`~torch.distributed.rpc.RRef`) and runs the optimizer locally on t… |
| [`torch/distributed/optim/_deprecation_warning.py`](../../../../OSS/pytorch/torch/distributed/optim/_deprecation_warning.py) | Python module; top-level: _scripted_functional_optimizer_deprecation_warning |
| [`torch/distributed/optim/apply_optimizer_in_backward.py`](../../../../OSS/pytorch/torch/distributed/optim/apply_optimizer_in_backward.py) | Python module; top-level: __all__, param_to_optim_hook_handle_map, param_to_acc_grad_map, _apply_optimizer_in_backward, _get_in_backward_optimizers |
| [`torch/distributed/optim/functional_adadelta.py`](../../../../OSS/pytorch/torch/distributed/optim/functional_adadelta.py) | Python module; top-level: __all__, _FunctionalAdadelta |
| [`torch/distributed/optim/functional_adagrad.py`](../../../../OSS/pytorch/torch/distributed/optim/functional_adagrad.py) | Python module; top-level: __all__, _FunctionalAdagrad |
| [`torch/distributed/optim/functional_adam.py`](../../../../OSS/pytorch/torch/distributed/optim/functional_adam.py) | Python module; top-level: __all__, _FunctionalAdam |
| [`torch/distributed/optim/functional_adamax.py`](../../../../OSS/pytorch/torch/distributed/optim/functional_adamax.py) | Python module; top-level: __all__, _FunctionalAdamax |
| [`torch/distributed/optim/functional_adamw.py`](../../../../OSS/pytorch/torch/distributed/optim/functional_adamw.py) | Python module; top-level: __all__, _FunctionalAdamW |
| [`torch/distributed/optim/functional_rmsprop.py`](../../../../OSS/pytorch/torch/distributed/optim/functional_rmsprop.py) | Python module; top-level: __all__, _FunctionalRMSprop |
| [`torch/distributed/optim/functional_rprop.py`](../../../../OSS/pytorch/torch/distributed/optim/functional_rprop.py) | Python module; top-level: __all__, _FunctionalRprop |
| [`torch/distributed/optim/functional_sgd.py`](../../../../OSS/pytorch/torch/distributed/optim/functional_sgd.py) | Python module; top-level: __all__, _FunctionalSGD |
| [`torch/distributed/optim/named_optimizer.py`](../../../../OSS/pytorch/torch/distributed/optim/named_optimizer.py) | Python module; top-level: __all__, logger, _NamedOptimizer, _gen_param_group_key |
| [`torch/distributed/optim/optimizer.py`](../../../../OSS/pytorch/torch/distributed/optim/optimizer.py) | Python module; top-level: __all__, logger, _FunctionalLocalOptimizer, _LocalOptimizer, _new_local_optimizer, _local_optimizer_step, _new_functional_local_optimizer |
| [`torch/distributed/optim/post_localSGD_optimizer.py`](../../../../OSS/pytorch/torch/distributed/optim/post_localSGD_optimizer.py) | Python module; top-level: PostLocalSGDOptimizer |
| [`torch/distributed/optim/utils.py`](../../../../OSS/pytorch/torch/distributed/optim/utils.py) | Python module; top-level: functional_optim_map, register_functional_optim, as_functional_optim, _create_functional_optim |
| [`torch/distributed/optim/zero_redundancy_optimizer.py`](../../../../OSS/pytorch/torch/distributed/optim/zero_redundancy_optimizer.py) | Python module; top-level: __all__, logger, _recursive_copy_to_device, _is_trainable, _broadcast_object, _ZeROJoinHook, _DDPBucketAssignment; Zero Redundancy Optimizer. |
| [`torch/distributed/optim/zero_redundancy_optimizer.pyi`](../../../../OSS/pytorch/torch/distributed/optim/zero_redundancy_optimizer.pyi) | .pyi text/data; first record: import enum |
| [`torch/distributed/pipelining/README.md`](../../../../OSS/pytorch/torch/distributed/pipelining/README.md) | Documentation: Pipeline Parallelism for PyTorch; opening: `torch.distributed.pipelining` is a package for implementing pipeline parallelism on your model. |
| [`torch/distributed/pipelining/_IR.py`](../../../../OSS/pytorch/torch/distributed/pipelining/_IR.py) | Python module; top-level: logger, PP_SUBMOD_PREFIX, get_submod_name, _find_loss_from_output_and_spec, _find_loss_output, _insert_stage_symbolic_backward, _move_placeholders_to_front |
| [`torch/distributed/pipelining/__init__.py`](../../../../OSS/pytorch/torch/distributed/pipelining/__init__.py) | Python module; top-level: __all__ |
| [`torch/distributed/pipelining/_backward.py`](../../../../OSS/pytorch/torch/distributed/pipelining/_backward.py) | Python module; top-level: logger, _get_grad_fn_or_grad_acc, reverse_closure, construct_reverse_graph, get_param_groups, _autograd_grad_for_inputs, stage_backward_input |
| [`torch/distributed/pipelining/_debug.py`](../../../../OSS/pytorch/torch/distributed/pipelining/_debug.py) | Python module; top-level: friendly_debug_info, map_debug_info |
| [`torch/distributed/pipelining/_p2p.py`](../../../../OSS/pytorch/torch/distributed/pipelining/_p2p.py) | Python module; top-level: logger, _StageRankAssignment, _PhysicalRankEdge, _PhysicalEdgeMatching, _DirectedRankEdge, _P2PSplitRound, _DirectedP2PGroupMap |
| [`torch/distributed/pipelining/_recv_buffers.py`](../../../../OSS/pytorch/torch/distributed/pipelining/_recv_buffers.py) | Python module; top-level: _INCOMPLETE_RECV_BUFFER_ERROR, _RecvInfo, _ensure_recv_infos_drained, _clear_unlaunched_recv_infos, _assign_recv_info_buffers |
| [`torch/distributed/pipelining/_schedule_visualizer.py`](../../../../OSS/pytorch/torch/distributed/pipelining/_schedule_visualizer.py) | Python module; top-level: OpKey, get_schedule_ops, _ComputationTypeVisual, action_type_to_color_mapping, add_schedule_op_spacing, visualize_schedule; This visualizer requires matplotlib to be installed. |
| [`torch/distributed/pipelining/_unflatten.py`](../../../../OSS/pytorch/torch/distributed/pipelining/_unflatten.py) | Python module; top-level: _outline_submodules |
| [`torch/distributed/pipelining/_utils.py`](../../../../OSS/pytorch/torch/distributed/pipelining/_utils.py) | Python module; top-level: logger, GetMeshCallback, MeshCacheKey, PipeliningMetadataError, _TensorMeta, _DTensorMeta, TensorMeta |
| [`torch/distributed/pipelining/microbatch.py`](../../../../OSS/pytorch/torch/distributed/pipelining/microbatch.py) | Python module; top-level: __all__, logger, _debug_mask_minibatches, _CustomReducer, _LossReducer, sum_reducer, DEFAULT_CHUNK_DIM |
| [`torch/distributed/pipelining/schedules.py`](../../../../OSS/pytorch/torch/distributed/pipelining/schedules.py) | Python module; top-level: __all__, logger, _ComputationType, FORWARD, BACKWARD_INPUT, BACKWARD_WEIGHT, UNSHARD |
| [`torch/distributed/pipelining/stage.py`](../../../../OSS/pytorch/torch/distributed/pipelining/stage.py) | Python module; top-level: __all__, logger, PipelineStageInfo, _ForwardContextFactory, _normalize_model_output_as_tuple, _ForwardChunkState, _PipelineStageBase |
| [`torch/distributed/rpc/__init__.py`](../../../../OSS/pytorch/torch/distributed/rpc/__init__.py) | Python module; top-level: __all__, logger, _init_counter, _init_counter_lock, _deprecation_warned, is_available |
| [`torch/distributed/rpc/_testing/__init__.py`](../../../../OSS/pytorch/torch/distributed/rpc/_testing/__init__.py) | Python module; top-level: is_available |
| [`torch/distributed/rpc/_testing/faulty_agent_backend_registry.py`](../../../../OSS/pytorch/torch/distributed/rpc/_testing/faulty_agent_backend_registry.py) | Python module; top-level: _faulty_tensorpipe_construct_rpc_backend_options_handler, _faulty_tensorpipe_init_backend_handler |
| [`torch/distributed/rpc/_utils.py`](../../../../OSS/pytorch/torch/distributed/rpc/_utils.py) | Python module; top-level: logger, _group_membership_management, _update_group_membership |
| [`torch/distributed/rpc/api.py`](../../../../OSS/pytorch/torch/distributed/rpc/api.py) | Python module; top-level: _P, _R, __all__, logger, _ignore_rref_leak, _default_pickler, _use_rpc_pickler |
| [`torch/distributed/rpc/backend_registry.py`](../../../../OSS/pytorch/torch/distributed/rpc/backend_registry.py) | Python module; top-level: __all__, BackendValue, _backend_type_repr, _backend_type_doc, BackendType, backend_registered, register_backend |
| [`torch/distributed/rpc/constants.py`](../../../../OSS/pytorch/torch/distributed/rpc/constants.py) | Python module; top-level: DEFAULT_RPC_TIMEOUT_SEC, DEFAULT_INIT_METHOD, DEFAULT_SHUTDOWN_TIMEOUT, DEFAULT_NUM_WORKER_THREADS, DEFAULT_PROCESS_GROUP_TIMEOUT, UNSET_RPC_TIMEOUT, __all__ |
| [`torch/distributed/rpc/functions.py`](../../../../OSS/pytorch/torch/distributed/rpc/functions.py) | Python module; top-level: async_execution |
| [`torch/distributed/rpc/internal.py`](../../../../OSS/pytorch/torch/distributed/rpc/internal.py) | Python module; top-level: __all__, _thread_local_tensor_tables, _pickler, _unpickler, RPCExecMode, _InternalRPCPickler, _internal_rpc_pickler |
| [`torch/distributed/rpc/options.py`](../../../../OSS/pytorch/torch/distributed/rpc/options.py) | Python module; top-level: DeviceType, __all__, _to_device, _to_device_map, _to_device_list, TensorPipeRpcBackendOptions |
| [`torch/distributed/rpc/rref_proxy.py`](../../../../OSS/pytorch/torch/distributed/rpc/rref_proxy.py) | Python module; top-level: _local_invoke, _local_invoke_async_execution, _invoke_rpc, RRefProxy |
| [`torch/distributed/rpc/server_process_global_profiler.py`](../../../../OSS/pytorch/torch/distributed/rpc/server_process_global_profiler.py) | Python module; top-level: __all__, _server_process_global_profile |
| [`torch/distributed/tensor/README.md`](../../../../OSS/pytorch/torch/distributed/tensor/README.md) | Documentation: PyTorch DTensor (Prototype Release); Introduction; to run this file (i.e. dtensor_example.py):; torchrun --standalone --nnodes=1 --nproc-per-node=4 dtensor_example.py; opening: This folder contai… |
| [`torch/distributed/tensor/__init__.py`](../../../../OSS/pytorch/torch/distributed/tensor/__init__.py) | Python module; top-level: __all__ |
| [`torch/distributed/tensor/_api.py`](../../../../OSS/pytorch/torch/distributed/tensor/_api.py) | Python module; top-level: __all__, aten, _normalize_placements_for_grad, _ToTorchTensor, _FromTorchTensor, DTensor, distribute_tensor |
| [`torch/distributed/tensor/_collective_utils.py`](../../../../OSS/pytorch/torch/distributed/tensor/_collective_utils.py) | Python module; top-level: logger, _dtensor_lib, _mesh_get_process_group_impl, _mesh_get_process_group_fake, _shard_dim_alltoall_meta, _shard_dim_alltoall_backward, _shard_dim_alltoall_setup_context |
| [`torch/distributed/tensor/_decompositions.py`](../../../../OSS/pytorch/torch/distributed/tensor/_decompositions.py) | Python module; top-level: _infer_schema_info_from_op, _extract_input_specs, PlacementTrackingMode, DecompShardingStrategy; Decomposition-based sharding propagation for DTensor. |
| [`torch/distributed/tensor/_dispatch.py`](../../../../OSS/pytorch/torch/distributed/tensor/_dispatch.py) | Python module; top-level: aten, logger, _orig_setLevel, _setLevel_and_reinit, _ignore_fresh_unbacked_symbols_for_dtensor_tracing, _as_strided_permutation, as_strided_handler |
| [`torch/distributed/tensor/_dtensor_spec.py`](../../../../OSS/pytorch/torch/distributed/tensor/_dtensor_spec.py) | Python module; top-level: _StridedShardNotDecodableError, ShardOrderEntry, ShardOrder, TensorMeta, DTensorSpec |
| [`torch/distributed/tensor/_nonlinear_redux.py`](../../../../OSS/pytorch/torch/distributed/tensor/_nonlinear_redux.py) | Python module; top-level: _ARGMINMAX_REDUCTION_OPS, _BOOL_REDUCTION_OPS, _get_output_sharding, _prep_arguments, _get_expected_shape, _collect_shard_mesh_dims, _convert_to_global_idxs |
| [`torch/distributed/tensor/_op_schema.py`](../../../../OSS/pytorch/torch/distributed/tensor/_op_schema.py) | Python module; top-level: ArgsType, KwargsType, PlacementList, OutputSpecType, _rebuild_tensor_from_dtensor_meta, _pretty_print_spec, OpSpec; DTensor operator schema definitions and utilities. |
| [`torch/distributed/tensor/_ops/__init__.py`](../../../../OSS/pytorch/torch/distributed/tensor/_ops/__init__.py) | Python module |
| [`torch/distributed/tensor/_ops/_common_rules.py`](../../../../OSS/pytorch/torch/distributed/tensor/_ops/_common_rules.py) | Python module; top-level: _replace_char_in_str, _gen_reshard_suggestions, einop_rule, pointwise_rule |
| [`torch/distributed/tensor/_ops/_conv_ops.py`](../../../../OSS/pytorch/torch/distributed/tensor/_ops/_conv_ops.py) | Python module; top-level: aten, convolution_rules, convolution_backward_rules, _supports_last_dim_sharding, _convolution_full_mesh_strategy_filter, convolution_single_dim_strategy, convolution_backward_single_d… |
| [`torch/distributed/tensor/_ops/_einsum_strategy.py`](../../../../OSS/pytorch/torch/distributed/tensor/_ops/_einsum_strategy.py) | Python module; top-level: EinsumDims, gen_einsum_strategies |
| [`torch/distributed/tensor/_ops/_embedding_ops.py`](../../../../OSS/pytorch/torch/distributed/tensor/_ops/_embedding_ops.py) | Python module; top-level: aten, embedding_strategy, embedding_dense_backward_strategy |
| [`torch/distributed/tensor/_ops/_mask_buffer.py`](../../../../OSS/pytorch/torch/distributed/tensor/_ops/_mask_buffer.py) | Python module; top-level: MaskBuffer |
| [`torch/distributed/tensor/_ops/_math_ops.py`](../../../../OSS/pytorch/torch/distributed/tensor/_ops/_math_ops.py) | Python module; top-level: aten, prims, Reduction, NormReduction, ReductionOpType, _NormPartial, _infer_reduction_dims |
| [`torch/distributed/tensor/_ops/_matrix_ops.py`](../../../../OSS/pytorch/torch/distributed/tensor/_ops/_matrix_ops.py) | Python module; top-level: aten, transpose_single_dim_strategy, _scaled_mm_scale_placement, gen_single_dim_einsum_strategies, dot_single_dim_strategy, mm_single_dim_strategy, addmm_single_dim_strategy |
| [`torch/distributed/tensor/_ops/_pointwise_ops.py`](../../../../OSS/pytorch/torch/distributed/tensor/_ops/_pointwise_ops.py) | Python module; top-level: aten, prims, unary_linear_ops, _common_pointwise_single_dim_strategy, _is_list_op, _FUSED_OP_SCALAR_IDX, _specially_registered_ops |
| [`torch/distributed/tensor/_ops/_random_ops.py`](../../../../OSS/pytorch/torch/distributed/tensor/_ops/_random_ops.py) | Python module; top-level: aten, _random_inplace_single_dim_strategy, _inplace_random_ops, multinomial_single_dim_strategy |
| [`torch/distributed/tensor/_ops/_tensor_ops.py`](../../../../OSS/pytorch/torch/distributed/tensor/_ops/_tensor_ops.py) | Python module; top-level: aten, prims, _PARTIAL_PASS_THROUGH_REDUCE_OPS, propagate_single_input_single_dim_strategy, _partial_needs_reduce_for_dtype_cast, _to_copy_single_dim_strategy, equal_single_dim_strategy |
| [`torch/distributed/tensor/_ops/_view_ops.py`](../../../../OSS/pytorch/torch/distributed/tensor/_ops/_view_ops.py) | Python module; top-level: aten, Shape, _explicit_unbacked_hint, _split_factor_hint, _split_factor_matches, ClaimedDim, DimSpec |
| [`torch/distributed/tensor/_ops/autogen.py`](../../../../OSS/pytorch/torch/distributed/tensor/_ops/autogen.py) | Python module; top-level: _tensor_schema_count, _schema_tensor_output_count, _is_write_arg, _is_foreach_like_op_name, _schema_args_are_same, _is_explicit_out_arg, _schema_non_alias_tensor_output_indices; Schema… |
| [`torch/distributed/tensor/_ops/single_dim_strategy.py`](../../../../OSS/pytorch/torch/distributed/tensor/_ops/single_dim_strategy.py) | Python module; top-level: logger, _is_sharding, _ShardingPlaceholder, _StrategyTypeT, _PlacementT, _ShardingPlaceholderT, _SingleDimStrategyFunc |
| [`torch/distributed/tensor/_ops/strategy_validation.py`](../../../../OSS/pytorch/torch/distributed/tensor/_ops/strategy_validation.py) | Python module; top-level: ComboKey, PARTIAL_REDUCE_OPS, SKIP_OPS, PlacementCombination, Discrepancy, ComparisonStats, _FalsePositiveMitigations; Strategy validation for DTensor sharding rules. |
| [`torch/distributed/tensor/_ops/utils.py`](../../../../OSS/pytorch/torch/distributed/tensor/_ops/utils.py) | Python module; top-level: _get_registration_wrapper, register_prop_rule, _OpSchemaT, _StrategyTypeT, _ShardingStrategyFunc, register_op_strategy, replicate_op_strategy |
| [`torch/distributed/tensor/_random.py`](../../../../OSS/pytorch/torch/distributed/tensor/_random.py) | Python module; top-level: logger, __all__, _rng_tracker, is_rng_supported_mesh, manual_seed, _PhiloxState, _RNGStateTracker |
| [`torch/distributed/tensor/_redistribute.py`](../../../../OSS/pytorch/torch/distributed/tensor/_redistribute.py) | Python module; top-level: logger, _FORCE_MIN_COST_REDISTRIBUTION_PLAN, _DISABLE_REDISTRIBUTE_TRANSFORM_OPTIMIZATION, _redistribute_cost_sort_key, use_min_cost_redistribution_plan, disable_redistribute_transform… |
| [`torch/distributed/tensor/_sharding_prop.py`](../../../../OSS/pytorch/torch/distributed/tensor/_sharding_prop.py) | Python module; top-level: aten, log, _propagate_use_strided_shard_flag, _length, _get_expected_num_tensor_outputs, _validate_tensor_meta_count, LocalLRUCache |
| [`torch/distributed/tensor/_shards_wrapper.py`](../../../../OSS/pytorch/torch/distributed/tensor/_shards_wrapper.py) | Python module; top-level: aten, LocalShardsWrapper |
| [`torch/distributed/tensor/_tp_conv.py`](../../../../OSS/pytorch/torch/distributed/tensor/_tp_conv.py) | Python module; top-level: aten, _requires_data_exchange, _is_supported, _ring_send_recv_construct, _ring_send_recv_aggregate, tp_convolution, tp_convolution_backward |
| [`torch/distributed/tensor/_utils.py`](../../../../OSS/pytorch/torch/distributed/tensor/_utils.py) | Python module; top-level: logger, _format_implicit_redistribution_msg, ExplicitRedistributionContext, compute_local_shape_and_global_offset, _get_shard_size_and_offsets, _get_first_offset, _compute_local_shape_… |
| [`torch/distributed/tensor/debug/__init__.py`](../../../../OSS/pytorch/torch/distributed/tensor/debug/__init__.py) | Python module; top-level: __all__, _get_python_sharding_prop_cache_info, _get_fast_path_sharding_prop_cache_stats, _clear_python_sharding_prop_cache, _clear_fast_path_sharding_prop_cache, _clear_sharding_prop_c… |
| [`torch/distributed/tensor/debug/_comm_mode.py`](../../../../OSS/pytorch/torch/distributed/tensor/debug/_comm_mode.py) | Python module; top-level: __all__, funcol_native, funcol_py, funcol_autograd, c10d_ops, NATIVE_TO_PY_MAPPING, c10d_collective_ops |
| [`torch/distributed/tensor/debug/_op_coverage.py`](../../../../OSS/pytorch/torch/distributed/tensor/debug/_op_coverage.py) | Python module; top-level: inductor_decomps, graphs, fwd_bwd_compiler, get_inductor_decomp_graphs, print_op_coverage_summary |
| [`torch/distributed/tensor/debug/_visualize_sharding.py`](../../../../OSS/pytorch/torch/distributed/tensor/debug/_visualize_sharding.py) | Python module; top-level: __all__, Color, _create_table, make_color_iter, _canonicalize_color, _get_text_color, _create_rich_table |
| [`torch/distributed/tensor/debug/comm_mode_broswer_visual.js`](../../../../OSS/pytorch/torch/distributed/tensor/debug/comm_mode_broswer_visual.js) | .js text/data; first record: document.addEventListener('DOMContentLoaded', function() { |
| [`torch/distributed/tensor/device_mesh.py`](../../../../OSS/pytorch/torch/distributed/tensor/device_mesh.py) | Python module; top-level: __all__ |
| [`torch/distributed/tensor/examples/comm_mode_features_example.py`](../../../../OSS/pytorch/torch/distributed/tensor/examples/comm_mode_features_example.py) | Python module; top-level: get_device_type, c10d_functional, aten, supported_ops, CommDebugModeExample, run_example; To run the example, use the following command: torchrun --standalone --nnodes=1 --nproc-per-no… |
| [`torch/distributed/tensor/examples/convnext_example.py`](../../../../OSS/pytorch/torch/distributed/tensor/examples/convnext_example.py) | Python module; top-level: WORLD_SIZE, ITER_TIME, LayerNorm, Block, DownSampling, init_weights, ConvNeXt; The following example demonstrates how to train a ConvNeXt model with intermediate activations sharded ac… |
| [`torch/distributed/tensor/examples/flex_attention_cp.py`](../../../../OSS/pytorch/torch/distributed/tensor/examples/flex_attention_cp.py) | Python module; top-level: get_device_type, create_block_mask_cached, flex_attn_example; To run the example, use the following command: torchrun --standalone --nnodes=1 --nproc-per-node=4 flex_attention_cp.py |
| [`torch/distributed/tensor/examples/torchrec_sharding_example.py`](../../../../OSS/pytorch/torch/distributed/tensor/examples/torchrec_sharding_example.py) | Python module; top-level: get_device_type, aten, supported_ops, LocalShardsWrapper, run_torchrec_row_wise_even_sharding_example, run_torchrec_row_wise_uneven_sharding_example, run_torchrec_table_wise_sharding_e… |
| [`torch/distributed/tensor/examples/visualize_sharding_example.py`](../../../../OSS/pytorch/torch/distributed/tensor/examples/visualize_sharding_example.py) | Python module; top-level: rank, device_type, section, visualize, m, t, m; To run the example, use the following command: TERM=xterm-256color torchrun --nproc-per-node=4 visualize_sharding_example.py |
| [`torch/distributed/tensor/experimental/__init__.py`](../../../../OSS/pytorch/torch/distributed/tensor/experimental/__init__.py) | Python module; top-level: __all__, implicit_replication |
| [`torch/distributed/tensor/experimental/_attention.py`](../../../../OSS/pytorch/torch/distributed/tensor/experimental/_attention.py) | Python module; top-level: __all__ |
| [`torch/distributed/tensor/experimental/_context_parallel/__init__.py`](../../../../OSS/pytorch/torch/distributed/tensor/experimental/_context_parallel/__init__.py) | Python module; top-level: __all__ |
| [`torch/distributed/tensor/experimental/_context_parallel/_attention.py`](../../../../OSS/pytorch/torch/distributed/tensor/experimental/_context_parallel/_attention.py) | Python module; top-level: __all__, _CausalBehavior, _RotateMethod, aten, logger, _DispatchMode, _dispatch_mode |
| [`torch/distributed/tensor/experimental/_context_parallel/_cp_custom_ops.py`](../../../../OSS/pytorch/torch/distributed/tensor/experimental/_context_parallel/_cp_custom_ops.py) | Python module; top-level: flex_cp_allgather, _, flex_cp_allgather_backward, _, _flex_cp_allgather_backward, _flex_cp_setup_context |
| [`torch/distributed/tensor/experimental/_context_parallel/_load_balancer.py`](../../../../OSS/pytorch/torch/distributed/tensor/experimental/_context_parallel/_load_balancer.py) | Python module; top-level: _LoadBalancer, _HeadTailLoadBalancer, _PerDocumentHeadTailLoadBalancer, _PTRRLoadBalancer, _create_default_load_balancer |
| [`torch/distributed/tensor/experimental/_context_parallel/_sharding_rules.py`](../../../../OSS/pytorch/torch/distributed/tensor/experimental/_context_parallel/_sharding_rules.py) | Python module; top-level: aten, SEQ_DIM, SingleDimPlacementList, _single_dim_strategy_context, _cp_sharding, _scaled_dot_product_flash_attention_cp_single_dim_strategy, _scaled_dot_product_flash_attention_backw… |
| [`torch/distributed/tensor/experimental/_func_map.py`](../../../../OSS/pytorch/torch/distributed/tensor/experimental/_func_map.py) | Python module; top-level: __all__, PlacementType, InputPlacements, OutputPlacements, _placements_to_spmd_type, _annotate_spmd_types, _valid_grad_placements |
| [`torch/distributed/tensor/experimental/_register_sharding.py`](../../../../OSS/pytorch/torch/distributed/tensor/experimental/_register_sharding.py) | Python module; top-level: __all__, register_sharding |
| [`torch/distributed/tensor/experimental/_tp_transform.py`](../../../../OSS/pytorch/torch/distributed/tensor/experimental/_tp_transform.py) | Python module; top-level: __all__, aten, tensor_parallel_transformation, _TensorParallelTransformPass, _generate_parameter_and_buffer_placements, _mark_tensor_parallel_shardings, _get_input_node_fqn |
| [`torch/distributed/tensor/parallel/__init__.py`](../../../../OSS/pytorch/torch/distributed/tensor/parallel/__init__.py) | Python module; top-level: __all__ |
| [`torch/distributed/tensor/parallel/_data_parallel_utils.py`](../../../../OSS/pytorch/torch/distributed/tensor/parallel/_data_parallel_utils.py) | Python module; top-level: sync_grad_hook, _flatten_tensor, _unflatten_tensor |
| [`torch/distributed/tensor/parallel/api.py`](../../../../OSS/pytorch/torch/distributed/tensor/parallel/api.py) | Python module; top-level: __all__, parallelize_module |
| [`torch/distributed/tensor/parallel/ddp.py`](../../../../OSS/pytorch/torch/distributed/tensor/parallel/ddp.py) | Python module; top-level: __all__, _get_submodule_n_params, _update_module_param, _reconstruct_dtensor, _localize_dtensor, _pre_dp_module_transform |
| [`torch/distributed/tensor/parallel/fsdp.py`](../../../../OSS/pytorch/torch/distributed/tensor/parallel/fsdp.py) | Python module; top-level: __all__, _get_box, _get_box_for, _get_local_box, _create_shard_md_from_dt, _create_sharded_tensor_md_from_dt, _get_dt_pg |
| [`torch/distributed/tensor/parallel/input_reshard.py`](../../../../OSS/pytorch/torch/distributed/tensor/parallel/input_reshard.py) | Python module; top-level: __all__, input_reshard, _pack_hook_tp, _unpack_hook_tp |
| [`torch/distributed/tensor/parallel/loss.py`](../../../../OSS/pytorch/torch/distributed/tensor/parallel/loss.py) | Python module; top-level: aten, __all__, loss_parallel, _find_all_reduce_mesh_dim, _cast_to_dtensor, _propagate_tensor_meta, _log_softmax |
| [`torch/distributed/tensor/parallel/style.py`](../../../../OSS/pytorch/torch/distributed/tensor/parallel/style.py) | Python module; top-level: __all__, ParallelStyle, ColwiseParallel, RowwiseParallel, SequenceParallel, PrepareModuleInput, PrepareModuleOutput |
| [`torch/distributed/tensor/placement_types.py`](../../../../OSS/pytorch/torch/distributed/tensor/placement_types.py) | Python module; top-level: __all__, _RankTypeT, _STRIDED_SHARD_BASE_SPLIT_FACTOR, _raise_error, _StridedShardOffsetMode, _explicit_or_backed_hint, _guarded_hint_int |

</details>

<!-- OSS_CURRICULUM_BACKLINKS:v1 -->
## Curriculum connections

These readings connect the implementation in this component to its theory and practice. Use the source line in each reading to follow the same behavior back into code.

### Original readings and projects
- [Module 46 — DeviceMesh and DTensor](../../../originals/pytorch-systems-and-deployment-curriculum/modules/46-devicemesh-and-dtensor.md)
- [Module 47 — Tensor, Pipeline, Context, and Expert Parallelism](../../../originals/pytorch-systems-and-deployment-curriculum/modules/47-tensor-pipeline-context-and-expert-parallelism.md)

### Combined weekly plans
- [Week 26: Distributed fundamentals on available hardware](../../../weeks/week-26.md)
- [Week 27: DDP, sharding and failure recovery](../../../weeks/week-27.md)
