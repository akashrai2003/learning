# Backends / Cuda / Passes

**Repository:** ExecuTorch · **Pinned revision:** [`48afcd7b824eb6e1a8e82c5916699c9a0812fa28`](https://github.com/pytorch/executorch/tree/48afcd7b824eb6e1a8e82c5916699c9a0812fa28) · **Tracked files:** 13

## Component responsibility

This study unit covers `backends/cuda/passes` and the files assigned below. Treat them as a module boundary: start with its public inputs or build entry, identify the graph/runtime/device state it owns, follow the call to the neighboring layer, then read the matching tests. The complete repository flow is in the [ExecuTorch traversal guide](../README.md).

## File-by-file map

Each tracked file is linked to a local code location when it has a readable declaration. The role/symbol cue gives you an entry point; read through callers, helpers, cleanup/error paths and the relevant test before marking a file understood.

| Tracked file | Entry symbol and role |
|---|---|
| [`backends/cuda/passes/__init__.py`](../../../../OSS/executorch/backends/cuda/passes/__init__.py) | Empty marker/namespace file; its package boundary is represented by neighboring source modules. |
| [`backends/cuda/passes/lower_offgraph_kv.py#L53`](../../../../OSS/executorch/backends/cuda/passes/lower_offgraph_kv.py#L53) | Rows of seq_info: one per run of a sequence's query rows in a step. **Symbols:** `batched_sequence_max_segments` (L53), `offgraph_kv_mask_fqn` (L62), `ring_physical_capacity` (L67), `parse_offgraph_kv_manifest` (L85), `ring_attention_mask` (L150), `_write` (L181), `offgraph_step` (L188), `cell_step` (L245). |
| [`backends/cuda/passes/move_cond_predicate_to_cpu.py#L11`](../../../../OSS/executorch/backends/cuda/passes/move_cond_predicate_to_cpu.py#L11) | A pass that moves the predicate of torch.cond to CPU if the predicate is a constantbuffer. **Symbols:** `MoveCondPredicateToCpuPass` (L11), `CrossAttentionWithCache` (L20), `__init__` (L21), `compute_kv` (L32), `use_cached_kv` (L40), `forward` (L43), `__call__` (L66). |
| [`backends/cuda/passes/remove_assert_async.py#L12`](../../../../OSS/executorch/backends/cuda/passes/remove_assert_async.py#L12) | Removes tensor checks (``aten._assert_async.msg``) from the program the **Symbols:** `RemoveAssertAsyncPass` (L12), `call` (L33). |
| [`backends/cuda/passes/replace_fused_sdpa.py#L36`](../../../../OSS/executorch/backends/cuda/passes/replace_fused_sdpa.py#L36) | Graph Transformation Pass for Fused Attention Replacement. **Symbols:** `ReplaceFusedSdpaWithSdpaPass` (L36), `__call__` (L45), `_arguments` (L73), `_reason_to_keep` (L81), `_replace_with_sdpa` (L99). |
| [`backends/cuda/passes/replace_int64_floordiv.py#L39`](../../../../OSS/executorch/backends/cuda/passes/replace_int64_floordiv.py#L39) | Graph Transformation Pass for Integer Floor-Division Replacement. **Symbols:** `ReplaceInt64FloorDivWithFloatPass` (L39), `__init__` (L54), `call` (L58), `_node_dtype` (L84), `_rounding_mode` (L91), `_should_replace_node` (L99), `_replace_node` (L119). |
| [`backends/cuda/passes/replace_masked_copy_with_where.py#L38`](../../../../OSS/executorch/backends/cuda/passes/replace_masked_copy_with_where.py#L38) | Graph Transformation Pass for Masked Copies. **Symbols:** `_same_value` (L38), `ReplaceMaskedCopyWithWherePass` (L78), `call` (L91), `_mask_of_copy` (L110), `_replace` (L151), `_only_range_checked` (L179). |
| [`backends/cuda/passes/tests/__init__.py`](../../../../OSS/executorch/backends/cuda/passes/tests/__init__.py) | Empty marker/namespace file; its package boundary is represented by neighboring source modules. |
| [`backends/cuda/passes/tests/test_move_cond_predicate_to_cpu.py#L17`](../../../../OSS/executorch/backends/cuda/passes/tests/test_move_cond_predicate_to_cpu.py#L17) | Test/support file: TestMoveCondPredicateToCpuPass, test_gpu_buffer_predicate_moved_to_cpu, CondWithGpuBufferPredicate, __init__, true_branch. Read the fixture, assertion and implementation contract together. **Symbols:** `TestMoveCondPredicateToCpuPass` (L17), `test_gpu_buffer_predicate_moved_to_cpu` (L20), `CondWithGpuBufferPredicate` (L23), `__init__` (L24), `true_branch` (L31), `false_branch` (L34), `forward` (L37), `test_cpu_buffer_predicate_unchanged` (L77). |
| [`backends/cuda/passes/tests/test_replace_complex_with_real.py#L25`](../../../../OSS/executorch/backends/cuda/passes/tests/test_replace_complex_with_real.py#L25) | Test/support file: TestReplaceComplexWithRealPass, test_registered, test_rewrite, Rotate, __init__. Read the fixture, assertion and implementation contract together. **Symbols:** `TestReplaceComplexWithRealPass` (L25), `test_registered` (L26), `test_rewrite` (L35), `Rotate` (L39), `__init__` (L40), `forward` (L48), `test_tensor_with_two_placeholders` (L91), `Rotate` (L95). |
| [`backends/cuda/passes/tests/test_replace_fused_sdpa.py#L23`](../../../../OSS/executorch/backends/cuda/passes/tests/test_replace_fused_sdpa.py#L23) | Test/support file: _program_for_cuda_passes, _Fn, __init__, forward, TestReplaceFusedSdpaWithSdpaPass. Read the fixture, assertion and implementation contract together. **Symbols:** `_program_for_cuda_passes` (L23), `_Fn` (L39), `__init__` (L40), `forward` (L44), `TestReplaceFusedSdpaWithSdpaPass` (L48), `test_runs_before_triton_replacement` (L49), `test_rewrite` (L57), `cudnn` (L62). |
| [`backends/cuda/passes/tests/test_replace_int64_floordiv.py#L26`](../../../../OSS/executorch/backends/cuda/passes/tests/test_replace_int64_floordiv.py#L26) | Test/support file: _count_int_floordiv, TestReplaceInt64FloorDivWithFloatPass, test_cuda_backend_keeps_floor_div_workaround_registered, _edge_gm, test_tensor_tensor_floordiv_rewritten. Read the fixture, assertion and implementation contract together. **Symbols:** `_count_int_floordiv` (L26), `TestReplaceInt64FloorDivWithFloatPass` (L48), `test_cuda_backend_keeps_floor_div_workaround_registered` (L51), `_edge_gm` (L59), `test_tensor_tensor_floordiv_rewritten` (L63), `M` (L66), `forward` (L67), `test_scalar_divisor_floordiv_rewritten` (L82). |
| [`backends/cuda/passes/tests/test_replace_masked_copy_with_where.py#L20`](../../../../OSS/executorch/backends/cuda/passes/tests/test_replace_masked_copy_with_where.py#L20) | Test/support file: _targets, TestReplaceMaskedCopyWithWherePass, test_registered_in_cuda_backend, test_masked_copy_becomes_where, Copy. Read the fixture, assertion and implementation contract together. **Symbols:** `_targets` (L20), `TestReplaceMaskedCopyWithWherePass` (L24), `test_registered_in_cuda_backend` (L25), `test_masked_copy_becomes_where` (L31), `Copy` (L34), `forward` (L35), `test_long_equal_masks` (L65), `Copy` (L68). |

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

**Coverage ledger:** 13 Git-tracked paths at `48afcd7b824eb6e1a8e82c5916699c9a0812fa28` are assigned to this component. The ledger is not evidence that every source line or binary byte was reviewed.
