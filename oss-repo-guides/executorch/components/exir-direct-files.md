# Exir Direct Files

**Repository:** ExecuTorch · **Pinned revision:** [`48afcd7b824eb6e1a8e82c5916699c9a0812fa28`](https://github.com/pytorch/executorch/tree/48afcd7b824eb6e1a8e82c5916699c9a0812fa28) · **Tracked files:** 31

## Component responsibility

This study unit covers `exir` and the files assigned below. Treat them as a module boundary: start with its public inputs or build entry, identify the graph/runtime/device state it owns, follow the call to the neighboring layer, then read the matching tests. The complete repository flow is in the [ExecuTorch traversal guide](../README.md).

## File-by-file map

Each tracked file is linked to a local code location when it has a readable declaration. The role/symbol cue gives you an entry point; read through callers, helpers, cleanup/error paths and the relevant test before marking a file understood.

| Tracked file | Entry symbol and role |
|---|---|
| [`exir/BUCK#L1`](../../../../OSS/executorch/exir/BUCK#L1) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. |
| [`exir/__init__.py#L1`](../../../../OSS/executorch/exir/__init__.py#L1) | Python module. Trace callers, graph/state ownership, errors, and the nearest test. |
| [`exir/_program_utils.py#L18`](../../../../OSS/executorch/exir/_program_utils.py#L18) | Update the graph signature's user_input/user_outputs. **Symbols:** `_get_updated_range_constraints` (L18), `get_shape_env` (L19), `_get_updated_graph_signature` (L54). |
| [`exir/_warnings.py#L18`](../../../../OSS/executorch/exir/_warnings.py#L18) | Decorators used to warn about non-stable APIs. **Symbols:** `ExperimentalWarning` (L18), `__init__` (L25), `experimental` (L29), `__init__` (L36). |
| [`exir/banked_memory_planning.py#L53`](../../../../OSS/executorch/exir/banked_memory_planning.py#L53) | Capacity-aware memory planning across a target's memory hierarchy. **Symbols:** `Bank` (L53), `TargetMemoryMap` (L69), `__init__` (L82), `mem_ids` (L108), `manages` (L112), `bank` (L115), `mem_id` (L120), `describe` (L126). |
| [`exir/common.py#L18`](../../../../OSS/executorch/exir/common.py#L18) | Accept a list of operator names fetched from the Graph Module (these are of **Symbols:** `no_dispatch` (L18), `get_schema_for_operators` (L26), `extract_out_arguments` (L64), `format_schema_name` (L88), `override_logger` (L95), `setting_python_recursive_limit` (L129). |
| [`exir/control_flow.py#L34`](../../../../OSS/executorch/exir/control_flow.py#L34) | This module contains tools for rewriting a dynamic PyTorch program such **Symbols:** `branch_true` (L34), `branch_false` (L39), `shape` (L71), `_make_submodule` (L95), `while_loop` (L129), `tracing_context` (L177), `decorator` (L187), `wrapper` (L190). |
| [`exir/debug_handle_utils.py#L15`](../../../../OSS/executorch/exir/debug_handle_utils.py#L15) | Get the identifier of the greatest ancestor node of the given node. **Symbols:** `get_greatest_ancestor_node_identifier` (L15). |
| [`exir/delegate.py#L45`](../../../../OSS/executorch/exir/delegate.py#L45) | Python module: trace_call_delegate, _unwrap_proxy, call_delegate_cpu, call_delegate_autograd, fake_requires_grad, call_delegate_proxy_torch_dispatch_mode. Trace callers, graph/state ownership, errors, and the nearest test. **Symbols:** `trace_call_delegate` (L45), `_unwrap_proxy` (L47), `call_delegate_cpu` (L79), `call_delegate_autograd` (L95), `fake_requires_grad` (L113), `call_delegate_proxy_torch_dispatch_mode` (L126), `call_delegate_fake_tensor_mode` (L132), `call_delegate_functionalize` (L138). |
| [`exir/delegate.pyi#L16`](../../../../OSS/executorch/exir/delegate.pyi#L16) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. **Symbols:** `is_lowered_module` (L16), `get_lowered_module_name` (L17). |
| [`exir/dim_order_utils.py#L16`](../../../../OSS/executorch/exir/dim_order_utils.py#L16) | Given a dim_order try to map it to torch.memory_format **Symbols:** `_get_contiguous_dim_order` (L16), `_get_channels_last_dim_order` (L25), `get_memory_format` (L34), `get_dim_order` (L52), `is_channel_last_dim_order` (L70), `is_contiguous_dim_order` (L81). |
| [`exir/dynamic_shape.py#L10`](../../../../OSS/executorch/exir/dynamic_shape.py#L10) | Python module: DynamicMemoryPlanningMode. Trace callers, graph/state ownership, errors, and the nearest test. **Symbols:** `DynamicMemoryPlanningMode` (L10). |
| [`exir/error.py#L13`](../../../../OSS/executorch/exir/error.py#L13) | This is exir's custom assert method. It internally just throws InternalError. **Symbols:** `ExportErrorType` (L13), `internal_assert` (L26), `InternalError` (L44), `__init__` (L51), `ExportError` (L55), `__init__` (L62). |
| [`exir/graph.py#L17`](../../../../OSS/executorch/exir/graph.py#L17) | ExportGraph serves as a layer between EXIR and FX Graph API. **Symbols:** `ExportGraph` (L17), `__init__` (L26), `nodes` (L31), `erase_node` (L37), `inserting_before` (L44), `get_attr` (L51), `_maybe_get_attr_value` (L59). |
| [`exir/graph_module.py#L39`](../../../../OSS/executorch/exir/graph_module.py#L39) | Returns a list of submodules used for control flow operations **Symbols:** `_get_submodule` (L39), `_get_control_flow_submodules` (L51), `get_control_flow_submodules` (L76), `get_cond_while_submodules` (L96), `get_scan_submodules` (L115), `bfs_trace_with_node_process` (L136), `contains_any_call_fn_target_op` (L156). |
| [`exir/inplace_aliasing.py#L24`](../../../../OSS/executorch/exir/inplace_aliasing.py#L24) | Alias an in-place op's result TensorSpec(s) onto the corresponding **Symbols:** `is_inplace_node` (L24), `alias_inplace_result_specs` (L36), `_resolve_mutated_input` (L139), `verify_inplace_result_aliases` (L164). |
| [`exir/lowered_backend_module.py#L60`](../../../../OSS/executorch/exir/lowered_backend_module.py#L60) | A subclass of nn.Module that is generated for modules containing **Symbols:** `LoweredBackendModule` (L60), `__init__` (L81), `__deepcopy__` (L102), `backend_id` (L134), `processed_bytes` (L141), `compile_specs` (L148), `original_module` (L155), `named_data_store_output` (L162). |
| [`exir/memory.py#L27`](../../../../OSS/executorch/exir/memory.py#L27) | A scratch buffer a delegate declared, and the spec the planner places. **Symbols:** `alloc` (L27), `PlannedScratch` (L42), `delegate_scratch` (L55), `delegate_scratch_specs` (L72), `free` (L77), `view` (L85). |
| [`exir/memory_planning.py#L50`](../../../../OSS/executorch/exir/memory_planning.py#L50) | Verify if the outcome of a memory planning algorithm makes sense. **Symbols:** `Verifier` (L50), `__init__` (L57), `mem_obj_id_match` (L72), `_storage_root_chain` (L90), `has_overlap` (L106), `lifetime_overlap` (L120), `storage_overlap` (L136), `_debug_message_from_specs` (L159). |
| [`exir/pass_base.py#L79`](../../../../OSS/executorch/exir/pass_base.py#L79) | Realign ``output_specs`` with the graph's output node. **Symbols:** `_unstack_pytree` (L79), `_SymbolicTensorSnapshot` (L104), `_symbolic_scalar_snapshot` (L108), `_leaf_symbolic_snapshot` (L120), `_extract_symbolic_snapshot` (L143), `NodeMetadata` (L151), `__init__` (L152), `__getitem__` (L155). |
| [`exir/pass_manager.py#L37`](../../../../OSS/executorch/exir/pass_manager.py#L37) | Returns a human-readable name for a pass. **Symbols:** `_get_pass_name` (L37), `_can_eliminate_common_getitems` (L44), `PassManager` (L67), `__init__` (L77), `check` (L100), `ExportedProgramPassManager` (L123), `__init__` (L133), `check` (L162). |
| [`exir/print_program.py#L46`](../../../../OSS/executorch/exir/print_program.py#L46) | Dump the instruction list of a program in a more human readable fashion. **Symbols:** `_scalar_type_str` (L46), `_is_dynamic_shape_tensor` (L75), `_format_evalue` (L79), `print_program` (L149), `_format_arg` (L191), `_get_io_index` (L192), `pretty_print` (L257), `pretty_print_stacktraces` (L314). |
| [`exir/scalar_type.py#L12`](../../../../OSS/executorch/exir/scalar_type.py#L12) | Python module: ScalarType. Trace callers, graph/state ownership, errors, and the nearest test. **Symbols:** `ScalarType` (L12). |
| [`exir/schema.py#L19`](../../../../OSS/executorch/exir/schema.py#L19) | Check program.fbs for explanations of this enum. **Symbols:** `AllocationDetails` (L19), `memory_offset` (L27), `OptionalTensorList` (L32), `TensorShapeDynamism` (L36), `TensorDataLocation` (L46), `DeviceType` (L51), `ExtraTensorInfo` (L57), `Tensor` (L70). |
| [`exir/sym_util.py#L19`](../../../../OSS/executorch/exir/sym_util.py#L19) | Evaluate a symint to int. Returns None if symint's symoblic expr **Symbols:** `eval_expr` (L19), `EnumerationBudget` (L48), `__init__` (L58), `admits` (L62), `charge` (L65), `_max_over_points` (L72), `_enumeration_ranges` (L112), `_enumerated_upper_bound` (L150). |
| [`exir/tensor.py#L23`](../../../../OSS/executorch/exir/tensor.py#L23) | Assume the tensor is a contiguous one. **Symbols:** `AddressSpaceOverflowException` (L23), `num_bytes_from_shape_and_dtype` (L27), `contiguous_stride_from_shape` (L35), `dim_order_from_stride` (L51), `K` (L83), `__lt__` (L86), `without_zero_strides` (L120), `placeholder_constant` (L139). |
| [`exir/tensor_layout.py#L21`](../../../../OSS/executorch/exir/tensor_layout.py#L21) | Python module: TensorLayout, from_tensor. Trace callers, graph/state ownership, errors, and the nearest test. **Symbols:** `TensorLayout` (L21), `from_tensor` (L27). |
| [`exir/tracer.py#L71`](../../../../OSS/executorch/exir/tracer.py#L71) | Get the current stacktrace (between trace() and __torch_dispatch__()) **Symbols:** `get_stacktrace` (L71), `unwrap_functional` (L177), `unwrap_proxy` (L182), `single_return` (L189), `tree_return` (L200), `wrap` (L208), `DummyProxy` (L217), `__init__` (L218). |
| [`exir/types.py#L1`](../../../../OSS/executorch/exir/types.py#L1) | Python module. Trace callers, graph/state ownership, errors, and the nearest test. |
| [`exir/version.py#L1`](../../../../OSS/executorch/exir/version.py#L1) | Python module. Trace callers, graph/state ownership, errors, and the nearest test. |
| [`exir/wrap.py#L26`](../../../../OSS/executorch/exir/wrap.py#L26) | Helper functions for constructing a "leaf function" in FX graph. A "leaf **Symbols:** `update_with_proxy` (L26). |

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

**Coverage ledger:** 31 Git-tracked paths at `48afcd7b824eb6e1a8e82c5916699c9a0812fa28` are assigned to this component. The ledger is not evidence that every source line or binary byte was reviewed.
