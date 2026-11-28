# Component 099: torch/csrc/jit / passes, python

> **Pinned snapshot:** [`ec57b6910b07`](https://github.com/pytorch/pytorch/tree/ec57b6910b07c180a33fc6ad614effe5e9772ffd) · **Assigned tracked files:** 269 · **Common types:** `.h` 136, `.cpp` 132, `.md` 1

## Responsibility and collaboration

The torch tree contains Python APIs, compiler/export/distributed systems and C++ bindings. Public behavior typically crosses into ATen/c10; matching tests and docs define compatibility expectations.

**Exact scope:** `torch/csrc/jit/passes`, `torch/csrc/jit/passes/dbr_quantization`, `torch/csrc/jit/passes/onnx`, `torch/csrc/jit/passes/onnx/pattern_conversion`, `torch/csrc/jit/passes/quantization`, `torch/csrc/jit/passes/utils`, `torch/csrc/jit/python`. Each path in the ledger is assigned to this guide exactly once.



## Subsystem flow and neighboring code

**Native binding and C++ runtime flow:** Trace the Python/native boundary from module or pybind registration through argument conversion, GIL/error handling and native state to ATen/c10 operations. Ownership, refcount/lifetime, exception translation, stream/device state and registration order are observable API behavior. For autograd, follow generated/manual nodes into the engine and gradient accumulation; for compiler/export paths, keep graph capture/serialization boundaries distinct from eager execution. Pair native code with Python-facing tests.

**Scope-specific walk:** JIT passes transform graphs and Python bridges expose pass/optimization behavior. For a pass, inspect IR preconditions, mutation and graph invariants, then test before/after graph and runtime equivalence; follow callers from JIT API (098) and verify execution/serialization (100).

Use the exact-scope list and role hints below to map its owned files; confirm call edges in the source because directory co-location alone does not establish a runtime dependency. Neighboring routes: [083](../components/083-torch-direct-files-c-c-flatbuffer-awaits-more.md), [091](../components/091-torch-csrc-autograd-cpu-cuda-dynamo-more.md), [092](../components/092-torch-csrc-direct-files-acc-api.md), [093](../components/093-torch-csrc-lazy-monitor-mps-mtia-more.md), [094](../components/094-torch-csrc-profiler-stable-tensor.md), [095](../components/095-torch-csrc-utils-xpu.md), [036](../components/036-test-cpython-custom-backend-custom-operator-distributions.md), [037](../components/037-test-direct-files-ao-autograd-backends-more.md), [034](../components/034-test-cpp.md) and the matching phase in [repo traversal Phase 11](../README.md#phase-11). These links connect the scope to the generator/runtime/test boundaries; they are not inferred ownership claims.



**Line anchors to open first:**

- [`torch/csrc/jit/passes/onnx.h` — ToONNX()](<../../../../OSS/pytorch/torch/csrc/jit/passes/onnx.h#L9>) · [pinned upstream](https://github.com/pytorch/pytorch/blob/ec57b6910b07c180a33fc6ad614effe5e9772ffd/torch/csrc/jit/passes/onnx.h#L9)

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
| [`torch/csrc/jit/passes/add_if_then_else.cpp`](../../../../OSS/pytorch/torch/csrc/jit/passes/add_if_then_else.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/passes/add_if_then_else.h`](../../../../OSS/pytorch/torch/csrc/jit/passes/add_if_then_else.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/passes/annotate_warns.cpp`](../../../../OSS/pytorch/torch/csrc/jit/passes/annotate_warns.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/passes/annotate_warns.h`](../../../../OSS/pytorch/torch/csrc/jit/passes/annotate_warns.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/passes/autocast.cpp`](../../../../OSS/pytorch/torch/csrc/jit/passes/autocast.cpp) | C/C++ source/header; notable declarations: AutocastContext, AutocastScope |
| [`torch/csrc/jit/passes/autocast.h`](../../../../OSS/pytorch/torch/csrc/jit/passes/autocast.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/passes/bailout_graph.cpp`](../../../../OSS/pytorch/torch/csrc/jit/passes/bailout_graph.cpp) | C/C++ source/header; notable declarations: BailOutGraphBuilderForNode, BailOutInserter |
| [`torch/csrc/jit/passes/bailout_graph.h`](../../../../OSS/pytorch/torch/csrc/jit/passes/bailout_graph.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/passes/batch_mm.cpp`](../../../../OSS/pytorch/torch/csrc/jit/passes/batch_mm.cpp) | C/C++ source/header; notable declarations: TreeToken, Side |
| [`torch/csrc/jit/passes/batch_mm.h`](../../../../OSS/pytorch/torch/csrc/jit/passes/batch_mm.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/passes/canonicalize.cpp`](../../../../OSS/pytorch/torch/csrc/jit/passes/canonicalize.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/passes/canonicalize.h`](../../../../OSS/pytorch/torch/csrc/jit/passes/canonicalize.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/passes/canonicalize_graph_fuser_ops.cpp`](../../../../OSS/pytorch/torch/csrc/jit/passes/canonicalize_graph_fuser_ops.cpp) | C/C++ source/header; notable declarations: ChunkOutput |
| [`torch/csrc/jit/passes/canonicalize_graph_fuser_ops.h`](../../../../OSS/pytorch/torch/csrc/jit/passes/canonicalize_graph_fuser_ops.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/passes/check_strict_fusion.cpp`](../../../../OSS/pytorch/torch/csrc/jit/passes/check_strict_fusion.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/passes/check_strict_fusion.h`](../../../../OSS/pytorch/torch/csrc/jit/passes/check_strict_fusion.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/passes/clear_profiling.cpp`](../../../../OSS/pytorch/torch/csrc/jit/passes/clear_profiling.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/passes/clear_profiling.h`](../../../../OSS/pytorch/torch/csrc/jit/passes/clear_profiling.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/passes/clear_undefinedness.cpp`](../../../../OSS/pytorch/torch/csrc/jit/passes/clear_undefinedness.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/passes/clear_undefinedness.h`](../../../../OSS/pytorch/torch/csrc/jit/passes/clear_undefinedness.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/passes/common_subexpression_elimination.cpp`](../../../../OSS/pytorch/torch/csrc/jit/passes/common_subexpression_elimination.cpp) | C/C++ source/header; notable declarations: CommonSubexpressionEliminator |
| [`torch/csrc/jit/passes/common_subexpression_elimination.h`](../../../../OSS/pytorch/torch/csrc/jit/passes/common_subexpression_elimination.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/passes/concat_opt.cpp`](../../../../OSS/pytorch/torch/csrc/jit/passes/concat_opt.cpp) | C/C++ source/header; notable declarations: ConcatCommonInputsEliminator, ConcatExpander, ConcatCombiner, CombinableConcat |
| [`torch/csrc/jit/passes/concat_opt.h`](../../../../OSS/pytorch/torch/csrc/jit/passes/concat_opt.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/passes/constant_pooling.cpp`](../../../../OSS/pytorch/torch/csrc/jit/passes/constant_pooling.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/passes/constant_pooling.h`](../../../../OSS/pytorch/torch/csrc/jit/passes/constant_pooling.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/passes/constant_propagation.cpp`](../../../../OSS/pytorch/torch/csrc/jit/passes/constant_propagation.cpp) | C/C++ source/header; notable declarations: ConstantPropagator |
| [`torch/csrc/jit/passes/constant_propagation.h`](../../../../OSS/pytorch/torch/csrc/jit/passes/constant_propagation.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/passes/create_autodiff_subgraphs.cpp`](../../../../OSS/pytorch/torch/csrc/jit/passes/create_autodiff_subgraphs.cpp) | C/C++ source/header; notable declarations: WorkBlock, SubgraphSlicer, ContextMapping |
| [`torch/csrc/jit/passes/create_autodiff_subgraphs.h`](../../../../OSS/pytorch/torch/csrc/jit/passes/create_autodiff_subgraphs.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/passes/create_functional_graphs.cpp`](../../../../OSS/pytorch/torch/csrc/jit/passes/create_functional_graphs.cpp) | C/C++ source/header; notable declarations: FunctionalGraphSlicer |
| [`torch/csrc/jit/passes/create_functional_graphs.h`](../../../../OSS/pytorch/torch/csrc/jit/passes/create_functional_graphs.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/passes/dbr_quantization/remove_redundant_aliases.cpp`](../../../../OSS/pytorch/torch/csrc/jit/passes/dbr_quantization/remove_redundant_aliases.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/passes/dbr_quantization/remove_redundant_aliases.h`](../../../../OSS/pytorch/torch/csrc/jit/passes/dbr_quantization/remove_redundant_aliases.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/passes/dead_code_elimination.cpp`](../../../../OSS/pytorch/torch/csrc/jit/passes/dead_code_elimination.cpp) | C/C++ source/header; notable declarations: DeadCodeEliminator |
| [`torch/csrc/jit/passes/dead_code_elimination.h`](../../../../OSS/pytorch/torch/csrc/jit/passes/dead_code_elimination.h) | C/C++ source/header; notable declarations: DCESideEffectPolicy |
| [`torch/csrc/jit/passes/decompose_ops.cpp`](../../../../OSS/pytorch/torch/csrc/jit/passes/decompose_ops.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/passes/decompose_ops.h`](../../../../OSS/pytorch/torch/csrc/jit/passes/decompose_ops.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/passes/device_type_analysis.cpp`](../../../../OSS/pytorch/torch/csrc/jit/passes/device_type_analysis.cpp) | C/C++ source/header; notable declarations: DeviceTypePropagationPass |
| [`torch/csrc/jit/passes/device_type_analysis.h`](../../../../OSS/pytorch/torch/csrc/jit/passes/device_type_analysis.h) | C/C++ source/header; notable declarations: Graph |
| [`torch/csrc/jit/passes/dtype_analysis.cpp`](../../../../OSS/pytorch/torch/csrc/jit/passes/dtype_analysis.cpp) | C/C++ source/header; notable declarations: DtypePropagationPass |
| [`torch/csrc/jit/passes/dtype_analysis.h`](../../../../OSS/pytorch/torch/csrc/jit/passes/dtype_analysis.h) | C/C++ source/header; notable declarations: Graph |
| [`torch/csrc/jit/passes/eliminate_no_ops.cpp`](../../../../OSS/pytorch/torch/csrc/jit/passes/eliminate_no_ops.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/passes/eliminate_no_ops.h`](../../../../OSS/pytorch/torch/csrc/jit/passes/eliminate_no_ops.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/passes/erase_number_types.cpp`](../../../../OSS/pytorch/torch/csrc/jit/passes/erase_number_types.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/passes/erase_number_types.h`](../../../../OSS/pytorch/torch/csrc/jit/passes/erase_number_types.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/passes/fixup_trace_scope_blocks.cpp`](../../../../OSS/pytorch/torch/csrc/jit/passes/fixup_trace_scope_blocks.cpp) | C/C++ source/header; notable declarations: ConvertTracedAttrReferences, MakeDefsDominateUses |
| [`torch/csrc/jit/passes/fixup_trace_scope_blocks.h`](../../../../OSS/pytorch/torch/csrc/jit/passes/fixup_trace_scope_blocks.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/passes/fold_conv_bn.cpp`](../../../../OSS/pytorch/torch/csrc/jit/passes/fold_conv_bn.cpp) | C/C++ source/header; notable declarations: FoldConvBatchNormHelper |
| [`torch/csrc/jit/passes/fold_conv_bn.h`](../../../../OSS/pytorch/torch/csrc/jit/passes/fold_conv_bn.h) | C/C++ source/header; notable declarations: TORCH_API |
| [`torch/csrc/jit/passes/fold_linear_bn.cpp`](../../../../OSS/pytorch/torch/csrc/jit/passes/fold_linear_bn.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/passes/fold_linear_bn.h`](../../../../OSS/pytorch/torch/csrc/jit/passes/fold_linear_bn.h) | C/C++ source/header; notable declarations: TORCH_API |
| [`torch/csrc/jit/passes/freeze_module.cpp`](../../../../OSS/pytorch/torch/csrc/jit/passes/freeze_module.cpp) | C/C++ source/header; notable declarations: AttributePropagator |
| [`torch/csrc/jit/passes/freeze_module.h`](../../../../OSS/pytorch/torch/csrc/jit/passes/freeze_module.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/passes/frozen_concat_linear.cpp`](../../../../OSS/pytorch/torch/csrc/jit/passes/frozen_concat_linear.cpp) | C/C++ source/header; notable declarations: ConcatLinearLayers |
| [`torch/csrc/jit/passes/frozen_concat_linear.h`](../../../../OSS/pytorch/torch/csrc/jit/passes/frozen_concat_linear.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/passes/frozen_conv_add_relu_fusion.cpp`](../../../../OSS/pytorch/torch/csrc/jit/passes/frozen_conv_add_relu_fusion.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/passes/frozen_conv_add_relu_fusion.h`](../../../../OSS/pytorch/torch/csrc/jit/passes/frozen_conv_add_relu_fusion.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/passes/frozen_conv_add_relu_fusion_cuda.cpp`](../../../../OSS/pytorch/torch/csrc/jit/passes/frozen_conv_add_relu_fusion_cuda.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/passes/frozen_conv_folding.cpp`](../../../../OSS/pytorch/torch/csrc/jit/passes/frozen_conv_folding.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/passes/frozen_conv_folding.h`](../../../../OSS/pytorch/torch/csrc/jit/passes/frozen_conv_folding.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/passes/frozen_graph_optimizations.cpp`](../../../../OSS/pytorch/torch/csrc/jit/passes/frozen_graph_optimizations.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/passes/frozen_graph_optimizations.h`](../../../../OSS/pytorch/torch/csrc/jit/passes/frozen_graph_optimizations.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/passes/frozen_linear_folding.cpp`](../../../../OSS/pytorch/torch/csrc/jit/passes/frozen_linear_folding.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/passes/frozen_linear_folding.h`](../../../../OSS/pytorch/torch/csrc/jit/passes/frozen_linear_folding.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/passes/frozen_linear_transpose.cpp`](../../../../OSS/pytorch/torch/csrc/jit/passes/frozen_linear_transpose.cpp) | C/C++ source/header; notable declarations: TransposeFrozenLinear |
| [`torch/csrc/jit/passes/frozen_linear_transpose.h`](../../../../OSS/pytorch/torch/csrc/jit/passes/frozen_linear_transpose.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/passes/frozen_ops_to_mkldnn.cpp`](../../../../OSS/pytorch/torch/csrc/jit/passes/frozen_ops_to_mkldnn.cpp) | C/C++ source/header; notable declarations: MKLDNNSubgraphSlicer |
| [`torch/csrc/jit/passes/frozen_ops_to_mkldnn.h`](../../../../OSS/pytorch/torch/csrc/jit/passes/frozen_ops_to_mkldnn.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/passes/fuse_linear.cpp`](../../../../OSS/pytorch/torch/csrc/jit/passes/fuse_linear.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/passes/fuse_linear.h`](../../../../OSS/pytorch/torch/csrc/jit/passes/fuse_linear.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/passes/fuse_relu.cpp`](../../../../OSS/pytorch/torch/csrc/jit/passes/fuse_relu.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/passes/fuse_relu.h`](../../../../OSS/pytorch/torch/csrc/jit/passes/fuse_relu.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/passes/graph_fuser.cpp`](../../../../OSS/pytorch/torch/csrc/jit/passes/graph_fuser.cpp) | C/C++ source/header; notable declarations: GraphFuser |
| [`torch/csrc/jit/passes/graph_fuser.h`](../../../../OSS/pytorch/torch/csrc/jit/passes/graph_fuser.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/passes/graph_rewrite_helper.cpp`](../../../../OSS/pytorch/torch/csrc/jit/passes/graph_rewrite_helper.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/passes/graph_rewrite_helper.h`](../../../../OSS/pytorch/torch/csrc/jit/passes/graph_rewrite_helper.h) | C/C++ source/header; notable declarations: PatternInfo |
| [`torch/csrc/jit/passes/guard_elimination.cpp`](../../../../OSS/pytorch/torch/csrc/jit/passes/guard_elimination.cpp) | C/C++ source/header; notable declarations: GuardElimination |
| [`torch/csrc/jit/passes/guard_elimination.h`](../../../../OSS/pytorch/torch/csrc/jit/passes/guard_elimination.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/passes/hoist_conv_packed_params.cpp`](../../../../OSS/pytorch/torch/csrc/jit/passes/hoist_conv_packed_params.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/passes/hoist_conv_packed_params.h`](../../../../OSS/pytorch/torch/csrc/jit/passes/hoist_conv_packed_params.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/passes/inline_autodiff_subgraphs.cpp`](../../../../OSS/pytorch/torch/csrc/jit/passes/inline_autodiff_subgraphs.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/passes/inline_autodiff_subgraphs.h`](../../../../OSS/pytorch/torch/csrc/jit/passes/inline_autodiff_subgraphs.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/passes/inline_fork_wait.cpp`](../../../../OSS/pytorch/torch/csrc/jit/passes/inline_fork_wait.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/passes/inline_fork_wait.h`](../../../../OSS/pytorch/torch/csrc/jit/passes/inline_fork_wait.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/passes/inline_forked_closures.cpp`](../../../../OSS/pytorch/torch/csrc/jit/passes/inline_forked_closures.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/passes/inline_forked_closures.h`](../../../../OSS/pytorch/torch/csrc/jit/passes/inline_forked_closures.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/passes/inliner.cpp`](../../../../OSS/pytorch/torch/csrc/jit/passes/inliner.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/passes/inliner.h`](../../../../OSS/pytorch/torch/csrc/jit/passes/inliner.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/passes/inplace_check.cpp`](../../../../OSS/pytorch/torch/csrc/jit/passes/inplace_check.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/passes/inplace_check.h`](../../../../OSS/pytorch/torch/csrc/jit/passes/inplace_check.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/passes/insert_guards.cpp`](../../../../OSS/pytorch/torch/csrc/jit/passes/insert_guards.cpp) | C/C++ source/header; notable declarations: GuardInserter |
| [`torch/csrc/jit/passes/insert_guards.h`](../../../../OSS/pytorch/torch/csrc/jit/passes/insert_guards.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/passes/integer_value_refinement.cpp`](../../../../OSS/pytorch/torch/csrc/jit/passes/integer_value_refinement.cpp) | C/C++ source/header; notable declarations: IntegerValueRefiner |
| [`torch/csrc/jit/passes/integer_value_refinement.h`](../../../../OSS/pytorch/torch/csrc/jit/passes/integer_value_refinement.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/passes/lift_closures.cpp`](../../../../OSS/pytorch/torch/csrc/jit/passes/lift_closures.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/passes/lift_closures.h`](../../../../OSS/pytorch/torch/csrc/jit/passes/lift_closures.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/passes/liveness.cpp`](../../../../OSS/pytorch/torch/csrc/jit/passes/liveness.cpp) | C/C++ source/header; notable declarations: LivenessAnalyzer |
| [`torch/csrc/jit/passes/liveness.h`](../../../../OSS/pytorch/torch/csrc/jit/passes/liveness.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/passes/loop_unrolling.cpp`](../../../../OSS/pytorch/torch/csrc/jit/passes/loop_unrolling.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/passes/loop_unrolling.h`](../../../../OSS/pytorch/torch/csrc/jit/passes/loop_unrolling.h) | C/C++ source/header; notable declarations: TORCH_API |
| [`torch/csrc/jit/passes/lower_grad_of.cpp`](../../../../OSS/pytorch/torch/csrc/jit/passes/lower_grad_of.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/passes/lower_grad_of.h`](../../../../OSS/pytorch/torch/csrc/jit/passes/lower_grad_of.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/passes/lower_graph.cpp`](../../../../OSS/pytorch/torch/csrc/jit/passes/lower_graph.cpp) | C/C++ source/header; notable declarations: Slot, SlotHash, ToScan |
| [`torch/csrc/jit/passes/lower_graph.h`](../../../../OSS/pytorch/torch/csrc/jit/passes/lower_graph.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/passes/lower_tuples.cpp`](../../../../OSS/pytorch/torch/csrc/jit/passes/lower_tuples.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/passes/lower_tuples.h`](../../../../OSS/pytorch/torch/csrc/jit/passes/lower_tuples.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/passes/metal_rewrite.cpp`](../../../../OSS/pytorch/torch/csrc/jit/passes/metal_rewrite.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/passes/metal_rewrite.h`](../../../../OSS/pytorch/torch/csrc/jit/passes/metal_rewrite.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/passes/mkldnn_rewrite.cpp`](../../../../OSS/pytorch/torch/csrc/jit/passes/mkldnn_rewrite.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/passes/mkldnn_rewrite.h`](../../../../OSS/pytorch/torch/csrc/jit/passes/mkldnn_rewrite.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/passes/mobile_optimizer_type.h`](../../../../OSS/pytorch/torch/csrc/jit/passes/mobile_optimizer_type.h) | C/C++ source/header; notable declarations: MobileOptimizerType |
| [`torch/csrc/jit/passes/normalize_ops.cpp`](../../../../OSS/pytorch/torch/csrc/jit/passes/normalize_ops.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/passes/normalize_ops.h`](../../../../OSS/pytorch/torch/csrc/jit/passes/normalize_ops.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/passes/onednn_graph_fuser.h`](../../../../OSS/pytorch/torch/csrc/jit/passes/onednn_graph_fuser.h) | C/C++ source/header; notable declarations: C10_EXPORT |
| [`torch/csrc/jit/passes/onnx.cpp`](../../../../OSS/pytorch/torch/csrc/jit/passes/onnx.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/passes/onnx.h`](../../../../OSS/pytorch/torch/csrc/jit/passes/onnx.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/passes/onnx/README.md`](../../../../OSS/pytorch/torch/csrc/jit/passes/onnx/README.md) | Documentation; opening: The optimization passes in this directory work exclusively on ONNX-style IRs, e.g., IRs that have had ToONNX applied to … |
| [`torch/csrc/jit/passes/onnx/cast_all_constant_to_floating.cpp`](../../../../OSS/pytorch/torch/csrc/jit/passes/onnx/cast_all_constant_to_floating.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/passes/onnx/cast_all_constant_to_floating.h`](../../../../OSS/pytorch/torch/csrc/jit/passes/onnx/cast_all_constant_to_floating.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/passes/onnx/constant_fold.cpp`](../../../../OSS/pytorch/torch/csrc/jit/passes/onnx/constant_fold.cpp) | C/C++ source/header; notable declarations: OnnxType |
| [`torch/csrc/jit/passes/onnx/constant_fold.h`](../../../../OSS/pytorch/torch/csrc/jit/passes/onnx/constant_fold.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/passes/onnx/constant_map.cpp`](../../../../OSS/pytorch/torch/csrc/jit/passes/onnx/constant_map.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/passes/onnx/constant_map.h`](../../../../OSS/pytorch/torch/csrc/jit/passes/onnx/constant_map.h) | C/C++ source/header; notable declarations: ConstantValueMap |
| [`torch/csrc/jit/passes/onnx/deduplicate_initializers.cpp`](../../../../OSS/pytorch/torch/csrc/jit/passes/onnx/deduplicate_initializers.cpp) | C/C++ source/header; notable declarations: HashValue, CompareValue |
| [`torch/csrc/jit/passes/onnx/deduplicate_initializers.h`](../../../../OSS/pytorch/torch/csrc/jit/passes/onnx/deduplicate_initializers.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/passes/onnx/eliminate_unused_items.cpp`](../../../../OSS/pytorch/torch/csrc/jit/passes/onnx/eliminate_unused_items.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/passes/onnx/eliminate_unused_items.h`](../../../../OSS/pytorch/torch/csrc/jit/passes/onnx/eliminate_unused_items.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/passes/onnx/eval_peephole.cpp`](../../../../OSS/pytorch/torch/csrc/jit/passes/onnx/eval_peephole.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/passes/onnx/eval_peephole.h`](../../../../OSS/pytorch/torch/csrc/jit/passes/onnx/eval_peephole.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/passes/onnx/fixup_onnx_controlflow.cpp`](../../../../OSS/pytorch/torch/csrc/jit/passes/onnx/fixup_onnx_controlflow.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/passes/onnx/fixup_onnx_controlflow.h`](../../../../OSS/pytorch/torch/csrc/jit/passes/onnx/fixup_onnx_controlflow.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/passes/onnx/function_extraction.cpp`](../../../../OSS/pytorch/torch/csrc/jit/passes/onnx/function_extraction.cpp) | C/C++ source/header; notable declarations: FunctionExtractor, ScopeContext, FunctionContext |
| [`torch/csrc/jit/passes/onnx/function_extraction.h`](../../../../OSS/pytorch/torch/csrc/jit/passes/onnx/function_extraction.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/passes/onnx/function_substitution.cpp`](../../../../OSS/pytorch/torch/csrc/jit/passes/onnx/function_substitution.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/passes/onnx/function_substitution.h`](../../../../OSS/pytorch/torch/csrc/jit/passes/onnx/function_substitution.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/passes/onnx/helper.cpp`](../../../../OSS/pytorch/torch/csrc/jit/passes/onnx/helper.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/passes/onnx/helper.h`](../../../../OSS/pytorch/torch/csrc/jit/passes/onnx/helper.h) | C/C++ source/header; notable declarations: ScalarTypeHashFunction |
| [`torch/csrc/jit/passes/onnx/list_model_parameters.cpp`](../../../../OSS/pytorch/torch/csrc/jit/passes/onnx/list_model_parameters.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/passes/onnx/list_model_parameters.h`](../../../../OSS/pytorch/torch/csrc/jit/passes/onnx/list_model_parameters.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/passes/onnx/naming.cpp`](../../../../OSS/pytorch/torch/csrc/jit/passes/onnx/naming.cpp) | C/C++ source/header; notable declarations: NodeNameGenerator, ScopedNodeNameGenerator |
| [`torch/csrc/jit/passes/onnx/naming.h`](../../../../OSS/pytorch/torch/csrc/jit/passes/onnx/naming.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/passes/onnx/onnx_log.cpp`](../../../../OSS/pytorch/torch/csrc/jit/passes/onnx/onnx_log.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/passes/onnx/onnx_log.h`](../../../../OSS/pytorch/torch/csrc/jit/passes/onnx/onnx_log.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/passes/onnx/pattern_conversion/autograd_function_process.cpp`](../../../../OSS/pytorch/torch/csrc/jit/passes/onnx/pattern_conversion/autograd_function_process.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/passes/onnx/pattern_conversion/autograd_function_process.h`](../../../../OSS/pytorch/torch/csrc/jit/passes/onnx/pattern_conversion/autograd_function_process.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/passes/onnx/pattern_conversion/common.cpp`](../../../../OSS/pytorch/torch/csrc/jit/passes/onnx/pattern_conversion/common.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/passes/onnx/pattern_conversion/common.h`](../../../../OSS/pytorch/torch/csrc/jit/passes/onnx/pattern_conversion/common.h) | C/C++ source/header; notable declarations: IndexingPatternFinder |
| [`torch/csrc/jit/passes/onnx/pattern_conversion/pattern_conversion.cpp`](../../../../OSS/pytorch/torch/csrc/jit/passes/onnx/pattern_conversion/pattern_conversion.cpp) | C/C++ source/header; notable declarations: ConvertedIndex |
| [`torch/csrc/jit/passes/onnx/pattern_conversion/pattern_conversion.h`](../../../../OSS/pytorch/torch/csrc/jit/passes/onnx/pattern_conversion/pattern_conversion.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/passes/onnx/pattern_conversion/pattern_encapsulation.cpp`](../../../../OSS/pytorch/torch/csrc/jit/passes/onnx/pattern_conversion/pattern_encapsulation.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/passes/onnx/pattern_conversion/pattern_encapsulation.h`](../../../../OSS/pytorch/torch/csrc/jit/passes/onnx/pattern_conversion/pattern_encapsulation.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/passes/onnx/peephole.cpp`](../../../../OSS/pytorch/torch/csrc/jit/passes/onnx/peephole.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/passes/onnx/peephole.h`](../../../../OSS/pytorch/torch/csrc/jit/passes/onnx/peephole.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/passes/onnx/prepare_division_for_onnx.cpp`](../../../../OSS/pytorch/torch/csrc/jit/passes/onnx/prepare_division_for_onnx.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/passes/onnx/prepare_division_for_onnx.h`](../../../../OSS/pytorch/torch/csrc/jit/passes/onnx/prepare_division_for_onnx.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/passes/onnx/preprocess_for_onnx.cpp`](../../../../OSS/pytorch/torch/csrc/jit/passes/onnx/preprocess_for_onnx.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/passes/onnx/preprocess_for_onnx.h`](../../../../OSS/pytorch/torch/csrc/jit/passes/onnx/preprocess_for_onnx.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/passes/onnx/remove_inplace_ops_for_onnx.cpp`](../../../../OSS/pytorch/torch/csrc/jit/passes/onnx/remove_inplace_ops_for_onnx.cpp) | C/C++ source/header; notable declarations: InplaceConverter, ValueTracker, aliasComp |
| [`torch/csrc/jit/passes/onnx/remove_inplace_ops_for_onnx.h`](../../../../OSS/pytorch/torch/csrc/jit/passes/onnx/remove_inplace_ops_for_onnx.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/passes/onnx/scalar_type_analysis.cpp`](../../../../OSS/pytorch/torch/csrc/jit/passes/onnx/scalar_type_analysis.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/passes/onnx/scalar_type_analysis.h`](../../../../OSS/pytorch/torch/csrc/jit/passes/onnx/scalar_type_analysis.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/passes/onnx/shape_type_inference.cpp`](../../../../OSS/pytorch/torch/csrc/jit/passes/onnx/shape_type_inference.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/passes/onnx/shape_type_inference.h`](../../../../OSS/pytorch/torch/csrc/jit/passes/onnx/shape_type_inference.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/passes/onnx/unpack_quantized_weights.cpp`](../../../../OSS/pytorch/torch/csrc/jit/passes/onnx/unpack_quantized_weights.cpp) | C/C++ source/header; notable declarations: QuantizedParamsType |
| [`torch/csrc/jit/passes/onnx/unpack_quantized_weights.h`](../../../../OSS/pytorch/torch/csrc/jit/passes/onnx/unpack_quantized_weights.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/passes/pass_manager.cpp`](../../../../OSS/pytorch/torch/csrc/jit/passes/pass_manager.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/passes/pass_manager.h`](../../../../OSS/pytorch/torch/csrc/jit/passes/pass_manager.h) | C/C++ source/header; notable declarations: TORCH_API, C10_EXPORT |
| [`torch/csrc/jit/passes/peephole.cpp`](../../../../OSS/pytorch/torch/csrc/jit/passes/peephole.cpp) | C/C++ source/header; notable declarations: PeepholeOptimizeImpl |
| [`torch/csrc/jit/passes/peephole.h`](../../../../OSS/pytorch/torch/csrc/jit/passes/peephole.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/passes/peephole_alias_sensitive.cpp`](../../../../OSS/pytorch/torch/csrc/jit/passes/peephole_alias_sensitive.cpp) | C/C++ source/header; notable declarations: PeepholeOptimizeAliasSensitiveImpl |
| [`torch/csrc/jit/passes/peephole_alias_sensitive.h`](../../../../OSS/pytorch/torch/csrc/jit/passes/peephole_alias_sensitive.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/passes/peephole_dict_idioms.cpp`](../../../../OSS/pytorch/torch/csrc/jit/passes/peephole_dict_idioms.cpp) | C/C++ source/header; notable declarations: DictNodeImplBase, DictNodeImpl, DictNode, PeepholeOptimizeDictIdiomsImpl |
| [`torch/csrc/jit/passes/peephole_dict_idioms.h`](../../../../OSS/pytorch/torch/csrc/jit/passes/peephole_dict_idioms.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/passes/peephole_list_idioms.cpp`](../../../../OSS/pytorch/torch/csrc/jit/passes/peephole_list_idioms.cpp) | C/C++ source/header; notable declarations: ListLenRefiner, PeepholeOptimizeListIdiomsImpl |
| [`torch/csrc/jit/passes/peephole_list_idioms.h`](../../../../OSS/pytorch/torch/csrc/jit/passes/peephole_list_idioms.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/passes/peephole_non_tensor.cpp`](../../../../OSS/pytorch/torch/csrc/jit/passes/peephole_non_tensor.cpp) | C/C++ source/header; notable declarations: PeepholeOptimizeNonTensorImpl |
| [`torch/csrc/jit/passes/peephole_non_tensor.h`](../../../../OSS/pytorch/torch/csrc/jit/passes/peephole_non_tensor.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/passes/prepack_folding.cpp`](../../../../OSS/pytorch/torch/csrc/jit/passes/prepack_folding.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/passes/prepack_folding.h`](../../../../OSS/pytorch/torch/csrc/jit/passes/prepack_folding.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/passes/quantization/helper.cpp`](../../../../OSS/pytorch/torch/csrc/jit/passes/quantization/helper.cpp) | C/C++ source/header; notable declarations: FuncArg |
| [`torch/csrc/jit/passes/quantization/helper.h`](../../../../OSS/pytorch/torch/csrc/jit/passes/quantization/helper.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/passes/quantization/quantization_type.cpp`](../../../../OSS/pytorch/torch/csrc/jit/passes/quantization/quantization_type.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/passes/quantization/quantization_type.h`](../../../../OSS/pytorch/torch/csrc/jit/passes/quantization/quantization_type.h) | C/C++ source/header; notable declarations: QuantType |
| [`torch/csrc/jit/passes/refine_tuple_types.cpp`](../../../../OSS/pytorch/torch/csrc/jit/passes/refine_tuple_types.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/passes/refine_tuple_types.h`](../../../../OSS/pytorch/torch/csrc/jit/passes/refine_tuple_types.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/passes/remove_dropout.cpp`](../../../../OSS/pytorch/torch/csrc/jit/passes/remove_dropout.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/passes/remove_dropout.h`](../../../../OSS/pytorch/torch/csrc/jit/passes/remove_dropout.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/passes/remove_exceptions.cpp`](../../../../OSS/pytorch/torch/csrc/jit/passes/remove_exceptions.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/passes/remove_exceptions.h`](../../../../OSS/pytorch/torch/csrc/jit/passes/remove_exceptions.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/passes/remove_expands.cpp`](../../../../OSS/pytorch/torch/csrc/jit/passes/remove_expands.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/passes/remove_expands.h`](../../../../OSS/pytorch/torch/csrc/jit/passes/remove_expands.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/passes/remove_inplace_ops.cpp`](../../../../OSS/pytorch/torch/csrc/jit/passes/remove_inplace_ops.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/passes/remove_inplace_ops.h`](../../../../OSS/pytorch/torch/csrc/jit/passes/remove_inplace_ops.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/passes/remove_mutation.cpp`](../../../../OSS/pytorch/torch/csrc/jit/passes/remove_mutation.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/passes/remove_mutation.h`](../../../../OSS/pytorch/torch/csrc/jit/passes/remove_mutation.h) | C/C++ source/header; notable declarations: TORCH_API |
| [`torch/csrc/jit/passes/remove_redundant_profiles.cpp`](../../../../OSS/pytorch/torch/csrc/jit/passes/remove_redundant_profiles.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/passes/remove_redundant_profiles.h`](../../../../OSS/pytorch/torch/csrc/jit/passes/remove_redundant_profiles.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/passes/replacement_of_old_operators.cpp`](../../../../OSS/pytorch/torch/csrc/jit/passes/replacement_of_old_operators.cpp) | C/C++ source/header; notable declarations: OldOpsReplacerWithUpgraders |
| [`torch/csrc/jit/passes/replacement_of_old_operators.h`](../../../../OSS/pytorch/torch/csrc/jit/passes/replacement_of_old_operators.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/passes/requires_grad_analysis.cpp`](../../../../OSS/pytorch/torch/csrc/jit/passes/requires_grad_analysis.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/passes/requires_grad_analysis.h`](../../../../OSS/pytorch/torch/csrc/jit/passes/requires_grad_analysis.h) | C/C++ source/header; notable declarations: Graph, ArgumentSpec |
| [`torch/csrc/jit/passes/restore_mutation.cpp`](../../../../OSS/pytorch/torch/csrc/jit/passes/restore_mutation.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/passes/restore_mutation.h`](../../../../OSS/pytorch/torch/csrc/jit/passes/restore_mutation.h) | C/C++ source/header; notable declarations: FunctionalToInplaceRewriter |
| [`torch/csrc/jit/passes/shape_analysis.cpp`](../../../../OSS/pytorch/torch/csrc/jit/passes/shape_analysis.cpp) | C/C++ source/header; notable declarations: ShapePropagator, register_formula_for |
| [`torch/csrc/jit/passes/shape_analysis.h`](../../../../OSS/pytorch/torch/csrc/jit/passes/shape_analysis.h) | C/C++ source/header; notable declarations: Graph, propagation_error, PropertyPropBase |
| [`torch/csrc/jit/passes/specialize_autogradzero.cpp`](../../../../OSS/pytorch/torch/csrc/jit/passes/specialize_autogradzero.cpp) | C/C++ source/header; notable declarations: AutogradZeroSpecializer, State |
| [`torch/csrc/jit/passes/specialize_autogradzero.h`](../../../../OSS/pytorch/torch/csrc/jit/passes/specialize_autogradzero.h) | C/C++ source/header; notable declarations: ProfilingRecord |
| [`torch/csrc/jit/passes/subgraph_rewrite.cpp`](../../../../OSS/pytorch/torch/csrc/jit/passes/subgraph_rewrite.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/passes/subgraph_rewrite.h`](../../../../OSS/pytorch/torch/csrc/jit/passes/subgraph_rewrite.h) | C/C++ source/header; notable declarations: RewritePatternDescr, Match, TORCH_API |
| [`torch/csrc/jit/passes/symbolic_shape_analysis.cpp`](../../../../OSS/pytorch/torch/csrc/jit/passes/symbolic_shape_analysis.cpp) | C/C++ source/header; notable declarations: ShapeArg, ShapeArguments, SymbolicShapeOpAnalyzer, SymbolicShapeGraphAnalyzer |
| [`torch/csrc/jit/passes/symbolic_shape_analysis.h`](../../../../OSS/pytorch/torch/csrc/jit/passes/symbolic_shape_analysis.h) | C/C++ source/header; notable declarations: ShapeComputeGraphMapping |
| [`torch/csrc/jit/passes/symbolic_shape_cache.cpp`](../../../../OSS/pytorch/torch/csrc/jit/passes/symbolic_shape_cache.cpp) | C/C++ source/header; notable declarations: ArgumentsHasher |
| [`torch/csrc/jit/passes/symbolic_shape_cache.h`](../../../../OSS/pytorch/torch/csrc/jit/passes/symbolic_shape_cache.h) | C/C++ source/header; notable declarations: TORCH_API |
| [`torch/csrc/jit/passes/symbolic_shape_runtime_fusion.cpp`](../../../../OSS/pytorch/torch/csrc/jit/passes/symbolic_shape_runtime_fusion.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/passes/symbolic_shape_runtime_fusion.h`](../../../../OSS/pytorch/torch/csrc/jit/passes/symbolic_shape_runtime_fusion.h) | C/C++ source/header; notable declarations: StrideInput |
| [`torch/csrc/jit/passes/tensorexpr_fuser.cpp`](../../../../OSS/pytorch/torch/csrc/jit/passes/tensorexpr_fuser.cpp) | C/C++ source/header; notable declarations: TensorExprFuser |
| [`torch/csrc/jit/passes/tensorexpr_fuser.h`](../../../../OSS/pytorch/torch/csrc/jit/passes/tensorexpr_fuser.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/passes/update_differentiable_graph_requires_grad.cpp`](../../../../OSS/pytorch/torch/csrc/jit/passes/update_differentiable_graph_requires_grad.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/passes/update_differentiable_graph_requires_grad.h`](../../../../OSS/pytorch/torch/csrc/jit/passes/update_differentiable_graph_requires_grad.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/passes/utils/check_alias_annotation.cpp`](../../../../OSS/pytorch/torch/csrc/jit/passes/utils/check_alias_annotation.cpp) | C/C++ source/header; notable declarations: AliasAndIValue |
| [`torch/csrc/jit/passes/utils/check_alias_annotation.h`](../../../../OSS/pytorch/torch/csrc/jit/passes/utils/check_alias_annotation.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/passes/utils/memory_dag.cpp`](../../../../OSS/pytorch/torch/csrc/jit/passes/utils/memory_dag.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/passes/utils/memory_dag.h`](../../../../OSS/pytorch/torch/csrc/jit/passes/utils/memory_dag.h) | C/C++ source/header; notable declarations: Value, Element, TORCH_API |
| [`torch/csrc/jit/passes/utils/op_registry.cpp`](../../../../OSS/pytorch/torch/csrc/jit/passes/utils/op_registry.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/passes/utils/op_registry.h`](../../../../OSS/pytorch/torch/csrc/jit/passes/utils/op_registry.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/passes/utils/optimization_utils.cpp`](../../../../OSS/pytorch/torch/csrc/jit/passes/utils/optimization_utils.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/passes/utils/optimization_utils.h`](../../../../OSS/pytorch/torch/csrc/jit/passes/utils/optimization_utils.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/passes/utils/subgraph_utils.cpp`](../../../../OSS/pytorch/torch/csrc/jit/passes/utils/subgraph_utils.cpp) | C/C++ source/header; notable declarations: ValueMapper, topo_cmp_value, topo_cmp_node |
| [`torch/csrc/jit/passes/utils/subgraph_utils.h`](../../../../OSS/pytorch/torch/csrc/jit/passes/utils/subgraph_utils.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/passes/value_refinement_utils.cpp`](../../../../OSS/pytorch/torch/csrc/jit/passes/value_refinement_utils.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/passes/value_refinement_utils.h`](../../../../OSS/pytorch/torch/csrc/jit/passes/value_refinement_utils.h) | C/C++ source/header; notable declarations: BooleanRefinementMapping |
| [`torch/csrc/jit/passes/variadic_ops.cpp`](../../../../OSS/pytorch/torch/csrc/jit/passes/variadic_ops.cpp) | C/C++ source/header; notable declarations: VariadicUpdater |
| [`torch/csrc/jit/passes/variadic_ops.h`](../../../../OSS/pytorch/torch/csrc/jit/passes/variadic_ops.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/passes/vulkan_rewrite.cpp`](../../../../OSS/pytorch/torch/csrc/jit/passes/vulkan_rewrite.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/passes/vulkan_rewrite.h`](../../../../OSS/pytorch/torch/csrc/jit/passes/vulkan_rewrite.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/passes/xnnpack_rewrite.cpp`](../../../../OSS/pytorch/torch/csrc/jit/passes/xnnpack_rewrite.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/passes/xnnpack_rewrite.h`](../../../../OSS/pytorch/torch/csrc/jit/passes/xnnpack_rewrite.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/python/init.cpp`](../../../../OSS/pytorch/torch/csrc/jit/python/init.cpp) | C/C++ source/header; notable declarations: BufferAdapter |
| [`torch/csrc/jit/python/init.h`](../../../../OSS/pytorch/torch/csrc/jit/python/init.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/python/module_python.h`](../../../../OSS/pytorch/torch/csrc/jit/python/module_python.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/python/opaque_obj.h`](../../../../OSS/pytorch/torch/csrc/jit/python/opaque_obj.h) | C/C++ source/header; notable declarations: OpaqueObject |
| [`torch/csrc/jit/python/pybind.h`](../../../../OSS/pytorch/torch/csrc/jit/python/pybind.h) | C/C++ source/header; notable declarations: unwrapping_shared_ptr, type_caster |
| [`torch/csrc/jit/python/pybind_utils.cpp`](../../../../OSS/pytorch/torch/csrc/jit/python/pybind_utils.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/python/pybind_utils.h`](../../../../OSS/pytorch/torch/csrc/jit/python/pybind_utils.h) | C/C++ source/header; notable declarations: TORCH_PYTHON_API, VISIBILITY_HIDDEN, TypedIValue, schema_match_error |
| [`torch/csrc/jit/python/python_arg_flatten.cpp`](../../../../OSS/pytorch/torch/csrc/jit/python/python_arg_flatten.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/python/python_arg_flatten.h`](../../../../OSS/pytorch/torch/csrc/jit/python/python_arg_flatten.h) | C/C++ source/header; notable declarations: IODescriptor, VariableMetadata, ParsedArgs |
| [`torch/csrc/jit/python/python_custom_class.cpp`](../../../../OSS/pytorch/torch/csrc/jit/python/python_custom_class.cpp) | C/C++ source/header; notable declarations: CustomMethodProxy, CustomObjectProxy, ScriptClassFunctionPtr |
| [`torch/csrc/jit/python/python_custom_class.h`](../../../../OSS/pytorch/torch/csrc/jit/python/python_custom_class.h) | C/C++ source/header; notable declarations: ScriptClass |
| [`torch/csrc/jit/python/python_dict.cpp`](../../../../OSS/pytorch/torch/csrc/jit/python/python_dict.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/python/python_dict.h`](../../../../OSS/pytorch/torch/csrc/jit/python/python_dict.h) | C/C++ source/header; notable declarations: ScriptDictKeyIterator, ScriptDictIterator, ScriptDict |
| [`torch/csrc/jit/python/python_interpreter.cpp`](../../../../OSS/pytorch/torch/csrc/jit/python/python_interpreter.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/python/python_ir.cpp`](../../../../OSS/pytorch/torch/csrc/jit/python/python_ir.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/python/python_ir.h`](../../../../OSS/pytorch/torch/csrc/jit/python/python_ir.h) | C/C++ source/header; notable declarations: ConcretePythonOp |
| [`torch/csrc/jit/python/python_ivalue.h`](../../../../OSS/pytorch/torch/csrc/jit/python/python_ivalue.h) | C/C++ source/header; notable declarations: C10_EXPORT |
| [`torch/csrc/jit/python/python_list.cpp`](../../../../OSS/pytorch/torch/csrc/jit/python/python_list.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/python/python_list.h`](../../../../OSS/pytorch/torch/csrc/jit/python/python_list.h) | C/C++ source/header; notable declarations: ScriptListIterator, ScriptList |
| [`torch/csrc/jit/python/python_sugared_value.cpp`](../../../../OSS/pytorch/torch/csrc/jit/python/python_sugared_value.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/python/python_sugared_value.h`](../../../../OSS/pytorch/torch/csrc/jit/python/python_sugared_value.h) | C/C++ source/header; notable declarations: VISIBILITY_HIDDEN, SugaredDict |
| [`torch/csrc/jit/python/python_tracer.cpp`](../../../../OSS/pytorch/torch/csrc/jit/python/python_tracer.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/python/python_tracer.h`](../../../../OSS/pytorch/torch/csrc/jit/python/python_tracer.h) | C/C++ source/header; notable declarations: Module |
| [`torch/csrc/jit/python/python_tree_views.cpp`](../../../../OSS/pytorch/torch/csrc/jit/python/python_tree_views.cpp) | C/C++ source/header; notable declarations: SourceRangeFactory |
| [`torch/csrc/jit/python/python_tree_views.h`](../../../../OSS/pytorch/torch/csrc/jit/python/python_tree_views.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/python/script_init.cpp`](../../../../OSS/pytorch/torch/csrc/jit/python/script_init.cpp) | C/C++ source/header; notable declarations: PythonResolver, VISIBILITY_HIDDEN, Work, slot_dict_impl, DeepCopyMemoTable |
| [`torch/csrc/jit/python/script_init.h`](../../../../OSS/pytorch/torch/csrc/jit/python/script_init.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/python/update_graph_executor_opt.cpp`](../../../../OSS/pytorch/torch/csrc/jit/python/update_graph_executor_opt.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/python/update_graph_executor_opt.h`](../../../../OSS/pytorch/torch/csrc/jit/python/update_graph_executor_opt.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/python/utf8_decoding_ignore.cpp`](../../../../OSS/pytorch/torch/csrc/jit/python/utf8_decoding_ignore.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/python/utf8_decoding_ignore.h`](../../../../OSS/pytorch/torch/csrc/jit/python/utf8_decoding_ignore.h) | C/C++ source/header; follow included declarations and callers |

</details>
