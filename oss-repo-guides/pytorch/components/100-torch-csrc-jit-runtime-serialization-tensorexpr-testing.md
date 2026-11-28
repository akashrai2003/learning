# Component 100: torch/csrc/jit / runtime, serialization, tensorexpr, testing

> **Pinned snapshot:** [`ec57b6910b07`](https://github.com/pytorch/pytorch/tree/ec57b6910b07c180a33fc6ad614effe5e9772ffd) · **Assigned tracked files:** 232 · **Common types:** `.h` 120, `.cpp` 104, `.md` 3, `.py` 2, `[no extension]` 1, `.fbs` 1, `.hpp` 1

## Responsibility and collaboration

The torch tree contains Python APIs, compiler/export/distributed systems and C++ bindings. Public behavior typically crosses into ATen/c10; matching tests and docs define compatibility expectations.

**Exact scope:** `torch/csrc/jit/runtime`, `torch/csrc/jit/runtime/interpreter`, `torch/csrc/jit/runtime/static`, `torch/csrc/jit/serialization`, `torch/csrc/jit/tensorexpr`, `torch/csrc/jit/tensorexpr/operators`, `torch/csrc/jit/tensorexpr/scripts`, `torch/csrc/jit/testing`. Each path in the ledger is assigned to this guide exactly once.



## Subsystem flow and neighboring code

**Native binding and C++ runtime flow:** Trace the Python/native boundary from module or pybind registration through argument conversion, GIL/error handling and native state to ATen/c10 operations. Ownership, refcount/lifetime, exception translation, stream/device state and registration order are observable API behavior. For autograd, follow generated/manual nodes into the engine and gradient accumulation; for compiler/export paths, keep graph capture/serialization boundaries distinct from eager execution. Pair native code with Python-facing tests.

**Scope-specific walk:** JIT runtime, serialization, TensorExpr and tests consume compiled graphs. Trace graph representation through interpreter/argument specialization and execution, then serialization/deserialization invariants; TensorExpr lowering has its own codegen/runtime boundary. Keep TorchScript behavior separate from Dynamo/Inductor.

Use the exact-scope list and role hints below to map its owned files; confirm call edges in the source because directory co-location alone does not establish a runtime dependency. Neighboring routes: [083](../components/083-torch-direct-files-c-c-flatbuffer-awaits-more.md), [091](../components/091-torch-csrc-autograd-cpu-cuda-dynamo-more.md), [092](../components/092-torch-csrc-direct-files-acc-api.md), [093](../components/093-torch-csrc-lazy-monitor-mps-mtia-more.md), [094](../components/094-torch-csrc-profiler-stable-tensor.md), [095](../components/095-torch-csrc-utils-xpu.md), [036](../components/036-test-cpython-custom-backend-custom-operator-distributions.md), [037](../components/037-test-direct-files-ao-autograd-backends-more.md), [034](../components/034-test-cpp.md) and the matching phase in [repo traversal Phase 11](../README.md#phase-11). These links connect the scope to the generator/runtime/test boundaries; they are not inferred ownership claims.



**Line anchors to open first:**

- [`torch/csrc/jit/tensorexpr/ir.h` — getPrecedence()](<../../../../OSS/pytorch/torch/csrc/jit/tensorexpr/ir.h#L31>) · [pinned upstream](https://github.com/pytorch/pytorch/blob/ec57b6910b07c180a33fc6ad614effe5e9772ffd/torch/csrc/jit/tensorexpr/ir.h#L31)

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
| [`torch/csrc/jit/runtime/argument_spec.cpp`](../../../../OSS/pytorch/torch/csrc/jit/runtime/argument_spec.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/runtime/argument_spec.h`](../../../../OSS/pytorch/torch/csrc/jit/runtime/argument_spec.h) | C/C++ source/header; notable declarations: ArgumentInfo, ArgumentSpec, TORCH_API, Inst, CompleteArgumentInfoPOD, CompleteArgumentInfo, CompleteArgumentSpec, hash |
| [`torch/csrc/jit/runtime/autodiff.cpp`](../../../../OSS/pytorch/torch/csrc/jit/runtime/autodiff.cpp) | C/C++ source/header; notable declarations: GradientHelper, ReverseDetails |
| [`torch/csrc/jit/runtime/autodiff.h`](../../../../OSS/pytorch/torch/csrc/jit/runtime/autodiff.h) | C/C++ source/header; notable declarations: Gradient |
| [`torch/csrc/jit/runtime/calculate_necessary_args.h`](../../../../OSS/pytorch/torch/csrc/jit/runtime/calculate_necessary_args.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/runtime/custom_operator.h`](../../../../OSS/pytorch/torch/csrc/jit/runtime/custom_operator.h) | C/C++ source/header; notable declarations: TORCH_API |
| [`torch/csrc/jit/runtime/decomposition_registry.cpp`](../../../../OSS/pytorch/torch/csrc/jit/runtime/decomposition_registry.cpp) | C/C++ source/header; notable declarations: JitDecomp |
| [`torch/csrc/jit/runtime/decomposition_registry.h`](../../../../OSS/pytorch/torch/csrc/jit/runtime/decomposition_registry.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/runtime/decomposition_registry_util.cpp`](../../../../OSS/pytorch/torch/csrc/jit/runtime/decomposition_registry_util.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/runtime/decomposition_registry_util.h`](../../../../OSS/pytorch/torch/csrc/jit/runtime/decomposition_registry_util.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/runtime/exception_message.h`](../../../../OSS/pytorch/torch/csrc/jit/runtime/exception_message.h) | C/C++ source/header; notable declarations: ExceptionMessage |
| [`torch/csrc/jit/runtime/graph_executor.cpp`](../../../../OSS/pytorch/torch/csrc/jit/runtime/graph_executor.cpp) | C/C++ source/header; notable declarations: CaptureList, Capture, UnpackInstructions, Inst, DifferentiableGraphBackward, DifferentiableGraphOp, Frame, GraphExecutorImpl |
| [`torch/csrc/jit/runtime/graph_executor.h`](../../../../OSS/pytorch/torch/csrc/jit/runtime/graph_executor.h) | C/C++ source/header; notable declarations: GraphExecutorState, Code, ExecutorExecutionMode, ExecutionPlan, TORCH_API, GraphExecutorImplBase |
| [`torch/csrc/jit/runtime/graph_executor_impl.h`](../../../../OSS/pytorch/torch/csrc/jit/runtime/graph_executor_impl.h) | C/C++ source/header; notable declarations: GraphExecutorImplBase |
| [`torch/csrc/jit/runtime/graph_iterator.h`](../../../../OSS/pytorch/torch/csrc/jit/runtime/graph_iterator.h) | C/C++ source/header; notable declarations: DepthFirstGraphNodeIterator |
| [`torch/csrc/jit/runtime/instruction.cpp`](../../../../OSS/pytorch/torch/csrc/jit/runtime/instruction.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/runtime/instruction.h`](../../../../OSS/pytorch/torch/csrc/jit/runtime/instruction.h) | C/C++ source/header; notable declarations: OpCode, Instruction |
| [`torch/csrc/jit/runtime/interpreter.cpp`](../../../../OSS/pytorch/torch/csrc/jit/runtime/interpreter.cpp) | C/C++ source/header; notable declarations: TLSCurrentInterpreterGuard, InterpreterStateImpl, WarnedNodes, StackSizeDidntChangeGuard, Callback |
| [`torch/csrc/jit/runtime/interpreter.h`](../../../../OSS/pytorch/torch/csrc/jit/runtime/interpreter.h) | C/C++ source/header; notable declarations: Tensor, IValue, OperatorName, CodeImpl, Node, GraphExecutor, InterpreterStateImpl, Graph |
| [`torch/csrc/jit/runtime/interpreter/can_emit_inline.h`](../../../../OSS/pytorch/torch/csrc/jit/runtime/interpreter/can_emit_inline.h) | C/C++ source/header; notable declarations: CanEmitInline |
| [`torch/csrc/jit/runtime/interpreter/code_impl.h`](../../../../OSS/pytorch/torch/csrc/jit/runtime/interpreter/code_impl.h) | C/C++ source/header; notable declarations: BailoutBlock, WithCurrentNode, NodeSourceInfo, CodeImpl, MobileCodeImpl |
| [`torch/csrc/jit/runtime/interpreter/frame.cpp`](../../../../OSS/pytorch/torch/csrc/jit/runtime/interpreter/frame.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/runtime/interpreter/frame.h`](../../../../OSS/pytorch/torch/csrc/jit/runtime/interpreter/frame.h) | C/C++ source/header; notable declarations: Frame |
| [`torch/csrc/jit/runtime/interpreter/preprocess_graph.cpp`](../../../../OSS/pytorch/torch/csrc/jit/runtime/interpreter/preprocess_graph.cpp) | C/C++ source/header; notable declarations: InsertLastUses |
| [`torch/csrc/jit/runtime/interpreter/preprocess_graph.h`](../../../../OSS/pytorch/torch/csrc/jit/runtime/interpreter/preprocess_graph.h) | C/C++ source/header; notable declarations: PreprocessGraph |
| [`torch/csrc/jit/runtime/jit_exception.cpp`](../../../../OSS/pytorch/torch/csrc/jit/runtime/jit_exception.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/runtime/jit_exception.h`](../../../../OSS/pytorch/torch/csrc/jit/runtime/jit_exception.h) | C/C++ source/header; notable declarations: TORCH_API |
| [`torch/csrc/jit/runtime/jit_trace.cpp`](../../../../OSS/pytorch/torch/csrc/jit/runtime/jit_trace.cpp) | C/C++ source/header; notable declarations: TracingData |
| [`torch/csrc/jit/runtime/jit_trace.h`](../../../../OSS/pytorch/torch/csrc/jit/runtime/jit_trace.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/runtime/logging.cpp`](../../../../OSS/pytorch/torch/csrc/jit/runtime/logging.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/runtime/logging.h`](../../../../OSS/pytorch/torch/csrc/jit/runtime/logging.h) | C/C++ source/header; notable declarations: LoggerBase, NoopLogger, TORCH_API, AggregationType, RawCounter, JITTimePoint |
| [`torch/csrc/jit/runtime/operator.cpp`](../../../../OSS/pytorch/torch/csrc/jit/runtime/operator.cpp) | C/C++ source/header; notable declarations: OperatorRegistry |
| [`torch/csrc/jit/runtime/operator.h`](../../../../OSS/pytorch/torch/csrc/jit/runtime/operator.h) | C/C++ source/header; notable declarations: Node, TORCH_API, C10Operator, UnparsedFunctionSchema, JitOnlyOperator |
| [`torch/csrc/jit/runtime/operator_options.h`](../../../../OSS/pytorch/torch/csrc/jit/runtime/operator_options.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/runtime/print_handler.cpp`](../../../../OSS/pytorch/torch/csrc/jit/runtime/print_handler.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/runtime/print_handler.h`](../../../../OSS/pytorch/torch/csrc/jit/runtime/print_handler.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/runtime/profiling_graph_executor_impl.cpp`](../../../../OSS/pytorch/torch/csrc/jit/runtime/profiling_graph_executor_impl.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/runtime/profiling_graph_executor_impl.h`](../../../../OSS/pytorch/torch/csrc/jit/runtime/profiling_graph_executor_impl.h) | C/C++ source/header; notable declarations: TORCH_API |
| [`torch/csrc/jit/runtime/profiling_record.cpp`](../../../../OSS/pytorch/torch/csrc/jit/runtime/profiling_record.cpp) | C/C++ source/header; notable declarations: ProfileRegistry |
| [`torch/csrc/jit/runtime/profiling_record.h`](../../../../OSS/pytorch/torch/csrc/jit/runtime/profiling_record.h) | C/C++ source/header; notable declarations: ProfilingRecord, SetPartitioningHelper, ShapeSymbolTable |
| [`torch/csrc/jit/runtime/register_c10_ops.cpp`](../../../../OSS/pytorch/torch/csrc/jit/runtime/register_c10_ops.cpp) | C/C++ source/header; notable declarations: RegistrationListener, Registerer |
| [`torch/csrc/jit/runtime/register_cuda_ops.cpp`](../../../../OSS/pytorch/torch/csrc/jit/runtime/register_cuda_ops.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/runtime/register_distributed_ops.cpp`](../../../../OSS/pytorch/torch/csrc/jit/runtime/register_distributed_ops.cpp) | C/C++ source/header; notable declarations: aten |
| [`torch/csrc/jit/runtime/register_ops_utils.cpp`](../../../../OSS/pytorch/torch/csrc/jit/runtime/register_ops_utils.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/runtime/register_ops_utils.h`](../../../../OSS/pytorch/torch/csrc/jit/runtime/register_ops_utils.h) | C/C++ source/header; notable declarations: OperatorGeneratorArgs |
| [`torch/csrc/jit/runtime/register_prim_ops.cpp`](../../../../OSS/pytorch/torch/csrc/jit/runtime/register_prim_ops.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/runtime/register_prim_ops_fulljit.cpp`](../../../../OSS/pytorch/torch/csrc/jit/runtime/register_prim_ops_fulljit.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/runtime/register_special_ops.cpp`](../../../../OSS/pytorch/torch/csrc/jit/runtime/register_special_ops.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/runtime/script_profile.cpp`](../../../../OSS/pytorch/torch/csrc/jit/runtime/script_profile.cpp) | C/C++ source/header; notable declarations: ProfilesRegistry |
| [`torch/csrc/jit/runtime/script_profile.h`](../../../../OSS/pytorch/torch/csrc/jit/runtime/script_profile.h) | C/C++ source/header; notable declarations: Datapoint, TORCH_API |
| [`torch/csrc/jit/runtime/serialized_shape_function_registry.cpp`](../../../../OSS/pytorch/torch/csrc/jit/runtime/serialized_shape_function_registry.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/runtime/serialized_shape_function_registry.h`](../../../../OSS/pytorch/torch/csrc/jit/runtime/serialized_shape_function_registry.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/runtime/shape_function_registry.h`](../../../../OSS/pytorch/torch/csrc/jit/runtime/shape_function_registry.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/runtime/simple_graph_executor_impl.cpp`](../../../../OSS/pytorch/torch/csrc/jit/runtime/simple_graph_executor_impl.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/runtime/simple_graph_executor_impl.h`](../../../../OSS/pytorch/torch/csrc/jit/runtime/simple_graph_executor_impl.h) | C/C++ source/header; notable declarations: TORCH_API |
| [`torch/csrc/jit/runtime/slice_indices_adjust.cpp`](../../../../OSS/pytorch/torch/csrc/jit/runtime/slice_indices_adjust.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/runtime/slice_indices_adjust.h`](../../../../OSS/pytorch/torch/csrc/jit/runtime/slice_indices_adjust.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/runtime/static/.clang-tidy`](../../../../OSS/pytorch/torch/csrc/jit/runtime/static/.clang-tidy) | extensionless text/data; first record: --- |
| [`torch/csrc/jit/runtime/static/ProcessedNodeInputs.cpp`](../../../../OSS/pytorch/torch/csrc/jit/runtime/static/ProcessedNodeInputs.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/runtime/static/ProcessedNodeInputs.h`](../../../../OSS/pytorch/torch/csrc/jit/runtime/static/ProcessedNodeInputs.h) | C/C++ source/header; notable declarations: ProcessedNodeInputs, HeapArrayPtr, InlineRepr |
| [`torch/csrc/jit/runtime/static/README.md`](../../../../OSS/pytorch/torch/csrc/jit/runtime/static/README.md) | Documentation: Static Runtime; Assumptions; Threading model; Memory Planning; opening: &gt; :warning: **This is an experimental feature** |
| [`torch/csrc/jit/runtime/static/fusion.cpp`](../../../../OSS/pytorch/torch/csrc/jit/runtime/static/fusion.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/runtime/static/fusion.h`](../../../../OSS/pytorch/torch/csrc/jit/runtime/static/fusion.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/runtime/static/generated_ops.cpp`](../../../../OSS/pytorch/torch/csrc/jit/runtime/static/generated_ops.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/runtime/static/impl.cpp`](../../../../OSS/pytorch/torch/csrc/jit/runtime/static/impl.cpp) | C/C++ source/header; notable declarations: SequentialNodeExecutorFunctor |
| [`torch/csrc/jit/runtime/static/impl.h`](../../../../OSS/pytorch/torch/csrc/jit/runtime/static/impl.h) | C/C++ source/header; notable declarations: ValueGroup, TORCH_API, Lifetime, MemoryPlanner, ProcessedNode, StaticRuntime, BlockRunner, Kind |
| [`torch/csrc/jit/runtime/static/init.cpp`](../../../../OSS/pytorch/torch/csrc/jit/runtime/static/init.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/runtime/static/init.h`](../../../../OSS/pytorch/torch/csrc/jit/runtime/static/init.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/runtime/static/memory_planner.cpp`](../../../../OSS/pytorch/torch/csrc/jit/runtime/static/memory_planner.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/runtime/static/memory_planner.h`](../../../../OSS/pytorch/torch/csrc/jit/runtime/static/memory_planner.h) | C/C++ source/header; notable declarations: StorageGroup, ManagedStorages, MemoryPlanner, StandardMemoryPlanner |
| [`torch/csrc/jit/runtime/static/native_ops.cpp`](../../../../OSS/pytorch/torch/csrc/jit/runtime/static/native_ops.cpp) | C/C++ source/header; notable declarations: BlockRunPlan, ForkedSubgraphSRLauncher |
| [`torch/csrc/jit/runtime/static/ops.cpp`](../../../../OSS/pytorch/torch/csrc/jit/runtime/static/ops.cpp) | C/C++ source/header; notable declarations: ToArgs, CheckToWillAlias |
| [`torch/csrc/jit/runtime/static/ops.h`](../../../../OSS/pytorch/torch/csrc/jit/runtime/static/ops.h) | C/C++ source/header; notable declarations: SROperatorFunctor, SROperatorFunctor_, SRNativeOperatorFunctor_ |
| [`torch/csrc/jit/runtime/static/passes.cpp`](../../../../OSS/pytorch/torch/csrc/jit/runtime/static/passes.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/runtime/static/passes.h`](../../../../OSS/pytorch/torch/csrc/jit/runtime/static/passes.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/runtime/static/processed_node_wrapper.h`](../../../../OSS/pytorch/torch/csrc/jit/runtime/static/processed_node_wrapper.h) | C/C++ source/header; notable declarations: ProcessedNodeWrapperBase, ProcessedNodeWrapperBaseIter, ProcessedNodeInputWrapper, ProcessedNodeOutputWrapper |
| [`torch/csrc/jit/runtime/static/static_method.h`](../../../../OSS/pytorch/torch/csrc/jit/runtime/static/static_method.h) | C/C++ source/header; notable declarations: StaticMethod |
| [`torch/csrc/jit/runtime/static/te_wrapper.cpp`](../../../../OSS/pytorch/torch/csrc/jit/runtime/static/te_wrapper.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/runtime/static/te_wrapper.h`](../../../../OSS/pytorch/torch/csrc/jit/runtime/static/te_wrapper.h) | C/C++ source/header; notable declarations: TEWrapper |
| [`torch/csrc/jit/runtime/symbolic_script.cpp`](../../../../OSS/pytorch/torch/csrc/jit/runtime/symbolic_script.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/runtime/symbolic_script.h`](../../../../OSS/pytorch/torch/csrc/jit/runtime/symbolic_script.h) | C/C++ source/header; notable declarations: GradientPair |
| [`torch/csrc/jit/runtime/symbolic_shape_registry.cpp`](../../../../OSS/pytorch/torch/csrc/jit/runtime/symbolic_shape_registry.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/runtime/symbolic_shape_registry.h`](../../../../OSS/pytorch/torch/csrc/jit/runtime/symbolic_shape_registry.h) | C/C++ source/header; notable declarations: BoundedShapeGraphs |
| [`torch/csrc/jit/runtime/symbolic_shape_registry_util.cpp`](../../../../OSS/pytorch/torch/csrc/jit/runtime/symbolic_shape_registry_util.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/runtime/symbolic_shape_registry_util.h`](../../../../OSS/pytorch/torch/csrc/jit/runtime/symbolic_shape_registry_util.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/runtime/vararg_functions.cpp`](../../../../OSS/pytorch/torch/csrc/jit/runtime/vararg_functions.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/runtime/vararg_functions.h`](../../../../OSS/pytorch/torch/csrc/jit/runtime/vararg_functions.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/runtime/variable_tensor_list.h`](../../../../OSS/pytorch/torch/csrc/jit/runtime/variable_tensor_list.h) | C/C++ source/header; notable declarations: variable_tensor_list |
| [`torch/csrc/jit/serialization/callstack_debug_info_serialization.cpp`](../../../../OSS/pytorch/torch/csrc/jit/serialization/callstack_debug_info_serialization.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/serialization/callstack_debug_info_serialization.h`](../../../../OSS/pytorch/torch/csrc/jit/serialization/callstack_debug_info_serialization.h) | C/C++ source/header; notable declarations: IValue, Pickler, InlinedCallStackSerializer, TORCH_API, InlinedCallStackDeserializer |
| [`torch/csrc/jit/serialization/export.cpp`](../../../../OSS/pytorch/torch/csrc/jit/serialization/export.cpp) | C/C++ source/header; notable declarations: GraphEncoder |
| [`torch/csrc/jit/serialization/export.h`](../../../../OSS/pytorch/torch/csrc/jit/serialization/export.h) | C/C++ source/header; notable declarations: ModelProto, TORCH_API |
| [`torch/csrc/jit/serialization/export_bytecode.cpp`](../../../../OSS/pytorch/torch/csrc/jit/serialization/export_bytecode.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/serialization/export_bytecode.h`](../../../../OSS/pytorch/torch/csrc/jit/serialization/export_bytecode.h) | C/C++ source/header; notable declarations: TORCH_API |
| [`torch/csrc/jit/serialization/export_module.cpp`](../../../../OSS/pytorch/torch/csrc/jit/serialization/export_module.cpp) | C/C++ source/header; notable declarations: ModuleMethod |
| [`torch/csrc/jit/serialization/flatbuffer_serializer.cpp`](../../../../OSS/pytorch/torch/csrc/jit/serialization/flatbuffer_serializer.cpp) | C/C++ source/header; notable declarations: FlatbufferSerializer, IValueHash, IValueEqual, DetachedBufferFriend |
| [`torch/csrc/jit/serialization/flatbuffer_serializer.h`](../../../../OSS/pytorch/torch/csrc/jit/serialization/flatbuffer_serializer.h) | C/C++ source/header; notable declarations: TORCH_API |
| [`torch/csrc/jit/serialization/flatbuffer_serializer_jit.cpp`](../../../../OSS/pytorch/torch/csrc/jit/serialization/flatbuffer_serializer_jit.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/serialization/flatbuffer_serializer_jit.h`](../../../../OSS/pytorch/torch/csrc/jit/serialization/flatbuffer_serializer_jit.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/serialization/import.cpp`](../../../../OSS/pytorch/torch/csrc/jit/serialization/import.cpp) | C/C++ source/header; notable declarations: ScriptModuleDeserializer |
| [`torch/csrc/jit/serialization/import.h`](../../../../OSS/pytorch/torch/csrc/jit/serialization/import.h) | C/C++ source/header; notable declarations: ReadAdapterInterface, DeserializationStorageContext |
| [`torch/csrc/jit/serialization/import_export_constants.h`](../../../../OSS/pytorch/torch/csrc/jit/serialization/import_export_constants.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/serialization/import_export_functions.h`](../../../../OSS/pytorch/torch/csrc/jit/serialization/import_export_functions.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/serialization/import_export_helpers.cpp`](../../../../OSS/pytorch/torch/csrc/jit/serialization/import_export_helpers.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/serialization/import_export_helpers.h`](../../../../OSS/pytorch/torch/csrc/jit/serialization/import_export_helpers.h) | C/C++ source/header; notable declarations: PyTorchStreamReader, Source |
| [`torch/csrc/jit/serialization/import_read.cpp`](../../../../OSS/pytorch/torch/csrc/jit/serialization/import_read.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/serialization/import_read.h`](../../../../OSS/pytorch/torch/csrc/jit/serialization/import_read.h) | C/C++ source/header; notable declarations: PyTorchStreamReader |
| [`torch/csrc/jit/serialization/import_source.cpp`](../../../../OSS/pytorch/torch/csrc/jit/serialization/import_source.cpp) | C/C++ source/header; notable declarations: OpsValue, TORCH_API, ConstantTableValue, AttrTypeReplacementDescr |
| [`torch/csrc/jit/serialization/import_source.h`](../../../../OSS/pytorch/torch/csrc/jit/serialization/import_source.h) | C/C++ source/header; notable declarations: SourceImporterImpl, TORCH_API |
| [`torch/csrc/jit/serialization/mobile_bytecode.fbs`](../../../../OSS/pytorch/torch/csrc/jit/serialization/mobile_bytecode.fbs) | .fbs text/data; first record: file_identifier "PTMF"; |
| [`torch/csrc/jit/serialization/mobile_bytecode_generated.h`](../../../../OSS/pytorch/torch/csrc/jit/serialization/mobile_bytecode_generated.h) | C/C++ source/header; notable declarations: Int, Bool, Double, PerTensorAffineSchema, QuantizedSchema, QuantizedSchemaBuilder, TensorMetadata, TensorMetadataBuilder |
| [`torch/csrc/jit/serialization/onnx.cpp`](../../../../OSS/pytorch/torch/csrc/jit/serialization/onnx.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/serialization/onnx.h`](../../../../OSS/pytorch/torch/csrc/jit/serialization/onnx.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/serialization/pickle.cpp`](../../../../OSS/pytorch/torch/csrc/jit/serialization/pickle.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/serialization/pickle.h`](../../../../OSS/pytorch/torch/csrc/jit/serialization/pickle.h) | C/C++ source/header; notable declarations: VectorReader, StringViewReader |
| [`torch/csrc/jit/serialization/pickler.cpp`](../../../../OSS/pytorch/torch/csrc/jit/serialization/pickler.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/serialization/pickler.h`](../../../../OSS/pytorch/torch/csrc/jit/serialization/pickler.h) | C/C++ source/header; notable declarations: TORCH_API |
| [`torch/csrc/jit/serialization/pickler_helper.cpp`](../../../../OSS/pytorch/torch/csrc/jit/serialization/pickler_helper.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/serialization/pickler_helper.h`](../../../../OSS/pytorch/torch/csrc/jit/serialization/pickler_helper.h) | C/C++ source/header; notable declarations: PyTorchStreamWriter, PickleOpCode, WriteableTensorData |
| [`torch/csrc/jit/serialization/python_print.cpp`](../../../../OSS/pytorch/torch/csrc/jit/serialization/python_print.cpp) | C/C++ source/header; notable declarations: PythonPrintImpl, WithSourceRange, TaggedStringStream |
| [`torch/csrc/jit/serialization/python_print.h`](../../../../OSS/pytorch/torch/csrc/jit/serialization/python_print.h) | C/C++ source/header; notable declarations: Method, Module, PythonPrintImpl, PrintDepsTable, TORCH_API |
| [`torch/csrc/jit/serialization/source_range_serialization.cpp`](../../../../OSS/pytorch/torch/csrc/jit/serialization/source_range_serialization.cpp) | C/C++ source/header; notable declarations: SourceRangeSerializer |
| [`torch/csrc/jit/serialization/source_range_serialization.h`](../../../../OSS/pytorch/torch/csrc/jit/serialization/source_range_serialization.h) | C/C++ source/header; notable declarations: IValue, Pickler, SourceRangeSerializer, SourceRangePickler, SourceRangeDeserializer, SourceRangeUnpickler |
| [`torch/csrc/jit/serialization/source_range_serialization_impl.h`](../../../../OSS/pytorch/torch/csrc/jit/serialization/source_range_serialization_impl.h) | C/C++ source/header; notable declarations: ConcreteSourceRangeUnpickler |
| [`torch/csrc/jit/serialization/storage_context.h`](../../../../OSS/pytorch/torch/csrc/jit/serialization/storage_context.h) | C/C++ source/header; notable declarations: TORCH_API, StorageSerializationHash, StorageSerializationEqual |
| [`torch/csrc/jit/serialization/type_name_uniquer.cpp`](../../../../OSS/pytorch/torch/csrc/jit/serialization/type_name_uniquer.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/serialization/type_name_uniquer.h`](../../../../OSS/pytorch/torch/csrc/jit/serialization/type_name_uniquer.h) | C/C++ source/header; notable declarations: TORCH_API |
| [`torch/csrc/jit/serialization/unpickler.cpp`](../../../../OSS/pytorch/torch/csrc/jit/serialization/unpickler.cpp) | C/C++ source/header; notable declarations: Work |
| [`torch/csrc/jit/serialization/unpickler.h`](../../../../OSS/pytorch/torch/csrc/jit/serialization/unpickler.h) | C/C++ source/header; notable declarations: DeserializationStorageContext, TORCH_API |
| [`torch/csrc/jit/tensorexpr/ConditionalsInTE.md`](../../../../OSS/pytorch/torch/csrc/jit/tensorexpr/ConditionalsInTE.md) | Documentation: Conditionals in Tensor IR; Fused vs Unfused Comparisons; Expression Conditionals vs Statement Conditionals; Lazy vs Eager Conditionals; opening: One of the big distinctions between the various co… |
| [`torch/csrc/jit/tensorexpr/IRSpecification.md`](../../../../OSS/pytorch/torch/csrc/jit/tensorexpr/IRSpecification.md) | Documentation: IR Specification (Updated 10/14/21); opening: Expr = Var() \\| Buf(base_handle_ = Var, dims = [Expr], qscale_ = Expr, qzero_ = Expr) \\| Term(variables_ = [Expr], scala… |
| [`torch/csrc/jit/tensorexpr/analysis.h`](../../../../OSS/pytorch/torch/csrc/jit/tensorexpr/analysis.h) | C/C++ source/header; notable declarations: HasRand, NodeFinder, VarFinder, BufFinder, WritesToBuf, StmtsReadingBuf, ExternalAllocBufFinder, ModifiesVarChecker |
| [`torch/csrc/jit/tensorexpr/block_codegen.cpp`](../../../../OSS/pytorch/torch/csrc/jit/tensorexpr/block_codegen.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/tensorexpr/block_codegen.h`](../../../../OSS/pytorch/torch/csrc/jit/tensorexpr/block_codegen.h) | C/C++ source/header; notable declarations: BlockAnalysis, BlockPrinter, TORCH_API |
| [`torch/csrc/jit/tensorexpr/bounds_inference.cpp`](../../../../OSS/pytorch/torch/csrc/jit/tensorexpr/bounds_inference.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/tensorexpr/bounds_inference.h`](../../../../OSS/pytorch/torch/csrc/jit/tensorexpr/bounds_inference.h) | C/C++ source/header; notable declarations: Expr, Buf, Stmt, C10_API_ENUM, TORCH_API, HazardKind |
| [`torch/csrc/jit/tensorexpr/bounds_overlap.cpp`](../../../../OSS/pytorch/torch/csrc/jit/tensorexpr/bounds_overlap.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/tensorexpr/bounds_overlap.h`](../../../../OSS/pytorch/torch/csrc/jit/tensorexpr/bounds_overlap.h) | C/C++ source/header; notable declarations: TORCH_API, BoundHash, OverlapKind, CmpEvalResult |
| [`torch/csrc/jit/tensorexpr/codegen.cpp`](../../../../OSS/pytorch/torch/csrc/jit/tensorexpr/codegen.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/tensorexpr/codegen.h`](../../../../OSS/pytorch/torch/csrc/jit/tensorexpr/codegen.h) | C/C++ source/header; notable declarations: PaddedBuffer, TORCH_API, BufferArg, CallArg, CodeGen, RegisterCodeGenList, RegisterCodeGen |
| [`torch/csrc/jit/tensorexpr/codegen_external.py`](../../../../OSS/pytorch/torch/csrc/jit/tensorexpr/codegen_external.py) | Python module; top-level: num_leading_spaces, deindent, gen_external, main |
| [`torch/csrc/jit/tensorexpr/cpp_codegen.cpp`](../../../../OSS/pytorch/torch/csrc/jit/tensorexpr/cpp_codegen.cpp) | C/C++ source/header; notable declarations: CppVarNameRewriter |
| [`torch/csrc/jit/tensorexpr/cpp_codegen.h`](../../../../OSS/pytorch/torch/csrc/jit/tensorexpr/cpp_codegen.h) | C/C++ source/header; notable declarations: CppVarNameRewriter, TORCH_API |
| [`torch/csrc/jit/tensorexpr/cpp_intrinsics.h`](../../../../OSS/pytorch/torch/csrc/jit/tensorexpr/cpp_intrinsics.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/tensorexpr/cuda_codegen.cpp`](../../../../OSS/pytorch/torch/csrc/jit/tensorexpr/cuda_codegen.cpp) | C/C++ source/header; notable declarations: ScopedVarName, AtomicAddFuser, MetaVarExtent, PrioritizeLoad |
| [`torch/csrc/jit/tensorexpr/cuda_codegen.h`](../../../../OSS/pytorch/torch/csrc/jit/tensorexpr/cuda_codegen.h) | C/C++ source/header; notable declarations: CudaAnalysis, GPUMetaVarRewriter, Segment, CudaPrinter, TORCH_CUDA_CU_API |
| [`torch/csrc/jit/tensorexpr/cuda_random.h`](../../../../OSS/pytorch/torch/csrc/jit/tensorexpr/cuda_random.h) | C/C++ source/header; notable declarations: Philox |
| [`torch/csrc/jit/tensorexpr/eval.cpp`](../../../../OSS/pytorch/torch/csrc/jit/tensorexpr/eval.cpp) | C/C++ source/header; notable declarations: SimpleIREvaluatorImpl |
| [`torch/csrc/jit/tensorexpr/eval.h`](../../../../OSS/pytorch/torch/csrc/jit/tensorexpr/eval.h) | C/C++ source/header; notable declarations: InterpValue, SimpleIREvaluatorImpl, TORCH_API, ExprEval |
| [`torch/csrc/jit/tensorexpr/exceptions.h`](../../../../OSS/pytorch/torch/csrc/jit/tensorexpr/exceptions.h) | C/C++ source/header; notable declarations: Expr, Stmt, unsupported_dtype, out_of_range_index, unimplemented_lowering, malformed_input, malformed_ir |
| [`torch/csrc/jit/tensorexpr/expr.cpp`](../../../../OSS/pytorch/torch/csrc/jit/tensorexpr/expr.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/tensorexpr/expr.h`](../../../../OSS/pytorch/torch/csrc/jit/tensorexpr/expr.h) | C/C++ source/header; notable declarations: IRNodeType, TORCH_API, ExprNode |
| [`torch/csrc/jit/tensorexpr/external_functions.cpp`](../../../../OSS/pytorch/torch/csrc/jit/tensorexpr/external_functions.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/tensorexpr/external_functions.h`](../../../../OSS/pytorch/torch/csrc/jit/tensorexpr/external_functions.h) | C/C++ source/header; notable declarations: QIData |
| [`torch/csrc/jit/tensorexpr/external_functions_codegen.cpp`](../../../../OSS/pytorch/torch/csrc/jit/tensorexpr/external_functions_codegen.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/tensorexpr/external_functions_core.cpp`](../../../../OSS/pytorch/torch/csrc/jit/tensorexpr/external_functions_core.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/tensorexpr/external_functions_core.h`](../../../../OSS/pytorch/torch/csrc/jit/tensorexpr/external_functions_core.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/tensorexpr/external_functions_registry.cpp`](../../../../OSS/pytorch/torch/csrc/jit/tensorexpr/external_functions_registry.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/tensorexpr/external_functions_registry.h`](../../../../OSS/pytorch/torch/csrc/jit/tensorexpr/external_functions_registry.h) | C/C++ source/header; notable declarations: RegisterNNCExternalFunction |
| [`torch/csrc/jit/tensorexpr/fwd_decls.h`](../../../../OSS/pytorch/torch/csrc/jit/tensorexpr/fwd_decls.h) | C/C++ source/header; notable declarations: Buf, Expr, Stmt, Var, ExprHandle, VarHandle, BufHandle, Add |
| [`torch/csrc/jit/tensorexpr/graph_opt.cpp`](../../../../OSS/pytorch/torch/csrc/jit/tensorexpr/graph_opt.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/tensorexpr/graph_opt.h`](../../../../OSS/pytorch/torch/csrc/jit/tensorexpr/graph_opt.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/tensorexpr/half_support.h`](../../../../OSS/pytorch/torch/csrc/jit/tensorexpr/half_support.h) | C/C++ source/header; notable declarations: HalfChecker, HalfRewriter |
| [`torch/csrc/jit/tensorexpr/hash_provider.cpp`](../../../../OSS/pytorch/torch/csrc/jit/tensorexpr/hash_provider.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/tensorexpr/hash_provider.h`](../../../../OSS/pytorch/torch/csrc/jit/tensorexpr/hash_provider.h) | C/C++ source/header; notable declarations: TORCH_API, hash, Term, Polynomial |
| [`torch/csrc/jit/tensorexpr/intrinsic_symbols.cpp`](../../../../OSS/pytorch/torch/csrc/jit/tensorexpr/intrinsic_symbols.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/tensorexpr/intrinsic_symbols.h`](../../../../OSS/pytorch/torch/csrc/jit/tensorexpr/intrinsic_symbols.h) | C/C++ source/header; notable declarations: SymbolAddress |
| [`torch/csrc/jit/tensorexpr/ir.cpp`](../../../../OSS/pytorch/torch/csrc/jit/tensorexpr/ir.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/tensorexpr/ir.h`](../../../../OSS/pytorch/torch/csrc/jit/tensorexpr/ir.h) | C/C++ source/header; notable declarations: CompareSelectOperation, CompareSelectBias, TORCH_API, BinaryOpNode, BitwiseOpNode, Max, Min, IntrinsicsOp |
| [`torch/csrc/jit/tensorexpr/ir_cloner.cpp`](../../../../OSS/pytorch/torch/csrc/jit/tensorexpr/ir_cloner.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/tensorexpr/ir_cloner.h`](../../../../OSS/pytorch/torch/csrc/jit/tensorexpr/ir_cloner.h) | C/C++ source/header; notable declarations: TORCH_API |
| [`torch/csrc/jit/tensorexpr/ir_mutator.cpp`](../../../../OSS/pytorch/torch/csrc/jit/tensorexpr/ir_mutator.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/tensorexpr/ir_mutator.h`](../../../../OSS/pytorch/torch/csrc/jit/tensorexpr/ir_mutator.h) | C/C++ source/header; notable declarations: TORCH_API |
| [`torch/csrc/jit/tensorexpr/ir_printer.cpp`](../../../../OSS/pytorch/torch/csrc/jit/tensorexpr/ir_printer.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/tensorexpr/ir_printer.h`](../../../../OSS/pytorch/torch/csrc/jit/tensorexpr/ir_printer.h) | C/C++ source/header; notable declarations: Tensor, TORCH_API, PrinterStream |
| [`torch/csrc/jit/tensorexpr/ir_simplifier.cpp`](../../../../OSS/pytorch/torch/csrc/jit/tensorexpr/ir_simplifier.cpp) | C/C++ source/header; notable declarations: ModRound |
| [`torch/csrc/jit/tensorexpr/ir_simplifier.h`](../../../../OSS/pytorch/torch/csrc/jit/tensorexpr/ir_simplifier.h) | C/C++ source/header; notable declarations: Term, Polynomial, RoundOff, MaxTerm, MinTerm, TORCH_API |
| [`torch/csrc/jit/tensorexpr/ir_verifier.cpp`](../../../../OSS/pytorch/torch/csrc/jit/tensorexpr/ir_verifier.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/tensorexpr/ir_verifier.h`](../../../../OSS/pytorch/torch/csrc/jit/tensorexpr/ir_verifier.h) | C/C++ source/header; notable declarations: Expr, ExprHandle, Mod, And, Or, Xor, Lshift, Rshift |
| [`torch/csrc/jit/tensorexpr/ir_visitor.cpp`](../../../../OSS/pytorch/torch/csrc/jit/tensorexpr/ir_visitor.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/tensorexpr/ir_visitor.h`](../../../../OSS/pytorch/torch/csrc/jit/tensorexpr/ir_visitor.h) | C/C++ source/header; notable declarations: TORCH_API |
| [`torch/csrc/jit/tensorexpr/kernel.cpp`](../../../../OSS/pytorch/torch/csrc/jit/tensorexpr/kernel.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/tensorexpr/kernel.h`](../../../../OSS/pytorch/torch/csrc/jit/tensorexpr/kernel.h) | C/C++ source/header; notable declarations: SmallSizeTPairHash, TORCH_API, ConstantDescr, BackendType, MemoryLayoutPolicy, UnpackedTensorOptions |
| [`torch/csrc/jit/tensorexpr/llvm_codegen.cpp`](../../../../OSS/pytorch/torch/csrc/jit/tensorexpr/llvm_codegen.cpp) | C/C++ source/header; notable declarations: TypedPointer, FunctionCallee, LLVMCodeGenCallee, LLVMCodeGenImpl, Arity, LLVMIntrinsicsExpander |
| [`torch/csrc/jit/tensorexpr/llvm_codegen.h`](../../../../OSS/pytorch/torch/csrc/jit/tensorexpr/llvm_codegen.h) | C/C++ source/header; notable declarations: LLVMCodeGenImpl, LLVMCodeGenCallee, TORCH_API |
| [`torch/csrc/jit/tensorexpr/llvm_jit.cpp`](../../../../OSS/pytorch/torch/csrc/jit/tensorexpr/llvm_jit.cpp) | C/C++ source/header; notable declarations: TORCH_API |
| [`torch/csrc/jit/tensorexpr/llvm_jit.h`](../../../../OSS/pytorch/torch/csrc/jit/tensorexpr/llvm_jit.h) | C/C++ source/header; notable declarations: PytorchLLVMJITImpl, TORCH_API |
| [`torch/csrc/jit/tensorexpr/loopnest.cpp`](../../../../OSS/pytorch/torch/csrc/jit/tensorexpr/loopnest.cpp) | C/C++ source/header; notable declarations: IndexFlattener, VarNameSanitizer, Vectorizer, FunctionInliner, LoadOrStoreUseFinder, ContainedStmtsFinder, StmtDeleter, IfThenElseReplacer |
| [`torch/csrc/jit/tensorexpr/loopnest.h`](../../../../OSS/pytorch/torch/csrc/jit/tensorexpr/loopnest.h) | C/C++ source/header; notable declarations: Expr, Var, Buf, Tensor, Function, Stmt, For, Block |
| [`torch/csrc/jit/tensorexpr/loopnest_randomization.cpp`](../../../../OSS/pytorch/torch/csrc/jit/tensorexpr/loopnest_randomization.cpp) | C/C++ source/header; notable declarations: TransformKind |
| [`torch/csrc/jit/tensorexpr/loopnest_randomization.h`](../../../../OSS/pytorch/torch/csrc/jit/tensorexpr/loopnest_randomization.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/tensorexpr/lowerings.cpp`](../../../../OSS/pytorch/torch/csrc/jit/tensorexpr/lowerings.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/tensorexpr/lowerings.h`](../../../../OSS/pytorch/torch/csrc/jit/tensorexpr/lowerings.h) | C/C++ source/header; notable declarations: RegisterNNCLoweringsFunction |
| [`torch/csrc/jit/tensorexpr/mem_dependency_checker.cpp`](../../../../OSS/pytorch/torch/csrc/jit/tensorexpr/mem_dependency_checker.cpp) | C/C++ source/header; notable declarations: VarBoundBinder |
| [`torch/csrc/jit/tensorexpr/mem_dependency_checker.h`](../../../../OSS/pytorch/torch/csrc/jit/tensorexpr/mem_dependency_checker.h) | C/C++ source/header; notable declarations: AccessType, AccessInfo, TORCH_API, Scope |
| [`torch/csrc/jit/tensorexpr/operators/conv2d.cpp`](../../../../OSS/pytorch/torch/csrc/jit/tensorexpr/operators/conv2d.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/tensorexpr/operators/conv2d.h`](../../../../OSS/pytorch/torch/csrc/jit/tensorexpr/operators/conv2d.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/tensorexpr/operators/matmul.cpp`](../../../../OSS/pytorch/torch/csrc/jit/tensorexpr/operators/matmul.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/tensorexpr/operators/matmul.h`](../../../../OSS/pytorch/torch/csrc/jit/tensorexpr/operators/matmul.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/tensorexpr/operators/misc.cpp`](../../../../OSS/pytorch/torch/csrc/jit/tensorexpr/operators/misc.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/tensorexpr/operators/misc.h`](../../../../OSS/pytorch/torch/csrc/jit/tensorexpr/operators/misc.h) | C/C++ source/header; notable declarations: TensorInfo |
| [`torch/csrc/jit/tensorexpr/operators/norm.cpp`](../../../../OSS/pytorch/torch/csrc/jit/tensorexpr/operators/norm.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/tensorexpr/operators/norm.h`](../../../../OSS/pytorch/torch/csrc/jit/tensorexpr/operators/norm.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/tensorexpr/operators/operators.h`](../../../../OSS/pytorch/torch/csrc/jit/tensorexpr/operators/operators.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/tensorexpr/operators/pointwise.cpp`](../../../../OSS/pytorch/torch/csrc/jit/tensorexpr/operators/pointwise.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/tensorexpr/operators/pointwise.h`](../../../../OSS/pytorch/torch/csrc/jit/tensorexpr/operators/pointwise.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/tensorexpr/operators/quantization.cpp`](../../../../OSS/pytorch/torch/csrc/jit/tensorexpr/operators/quantization.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/tensorexpr/operators/quantization.h`](../../../../OSS/pytorch/torch/csrc/jit/tensorexpr/operators/quantization.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/tensorexpr/operators/reduction.cpp`](../../../../OSS/pytorch/torch/csrc/jit/tensorexpr/operators/reduction.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/tensorexpr/operators/reduction.h`](../../../../OSS/pytorch/torch/csrc/jit/tensorexpr/operators/reduction.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/tensorexpr/operators/softmax.cpp`](../../../../OSS/pytorch/torch/csrc/jit/tensorexpr/operators/softmax.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/tensorexpr/operators/softmax.h`](../../../../OSS/pytorch/torch/csrc/jit/tensorexpr/operators/softmax.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/tensorexpr/reduction.cpp`](../../../../OSS/pytorch/torch/csrc/jit/tensorexpr/reduction.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/tensorexpr/reduction.h`](../../../../OSS/pytorch/torch/csrc/jit/tensorexpr/reduction.h) | C/C++ source/header; notable declarations: TORCH_API, Sum, Maximum, Minimum, ReductionExpander |
| [`torch/csrc/jit/tensorexpr/registerizer.cpp`](../../../../OSS/pytorch/torch/csrc/jit/tensorexpr/registerizer.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/tensorexpr/registerizer.h`](../../../../OSS/pytorch/torch/csrc/jit/tensorexpr/registerizer.h) | C/C++ source/header; notable declarations: Scope, AccessInfo, ScalarReplacement, TORCH_API, ReplacerScope |
| [`torch/csrc/jit/tensorexpr/scripts/bisect.py`](../../../../OSS/pytorch/torch/csrc/jit/tensorexpr/scripts/bisect.py) | Python module; top-level: test, bisect |
| [`torch/csrc/jit/tensorexpr/stmt.h`](../../../../OSS/pytorch/torch/csrc/jit/tensorexpr/stmt.h) | C/C++ source/header; notable declarations: TORCH_API, StmtNode |
| [`torch/csrc/jit/tensorexpr/tensor.cpp`](../../../../OSS/pytorch/torch/csrc/jit/tensorexpr/tensor.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/tensorexpr/tensor.h`](../../../../OSS/pytorch/torch/csrc/jit/tensorexpr/tensor.h) | C/C++ source/header; notable declarations: TORCH_API |
| [`torch/csrc/jit/tensorexpr/tensorexpr_init.cpp`](../../../../OSS/pytorch/torch/csrc/jit/tensorexpr/tensorexpr_init.cpp) | C/C++ source/header; notable declarations: pybind11 |
| [`torch/csrc/jit/tensorexpr/tensorexpr_init.h`](../../../../OSS/pytorch/torch/csrc/jit/tensorexpr/tensorexpr_init.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/tensorexpr/types.cpp`](../../../../OSS/pytorch/torch/csrc/jit/tensorexpr/types.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/tensorexpr/types.h`](../../../../OSS/pytorch/torch/csrc/jit/tensorexpr/types.h) | C/C++ source/header; notable declarations: Dtype, ElementType, TORCH_API |
| [`torch/csrc/jit/tensorexpr/unique_name_manager.cpp`](../../../../OSS/pytorch/torch/csrc/jit/tensorexpr/unique_name_manager.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/tensorexpr/unique_name_manager.h`](../../../../OSS/pytorch/torch/csrc/jit/tensorexpr/unique_name_manager.h) | C/C++ source/header; notable declarations: VarHandle, Var, TORCH_API |
| [`torch/csrc/jit/tensorexpr/var_substitutor.h`](../../../../OSS/pytorch/torch/csrc/jit/tensorexpr/var_substitutor.h) | C/C++ source/header; notable declarations: VarSubMutator |
| [`torch/csrc/jit/testing/catch_utils.hpp`](../../../../OSS/pytorch/torch/csrc/jit/testing/catch_utils.hpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/testing/file_check.cpp`](../../../../OSS/pytorch/torch/csrc/jit/testing/file_check.cpp) | C/C++ source/header; notable declarations: CheckType, Check, FileCheckImpl |
| [`torch/csrc/jit/testing/file_check.h`](../../../../OSS/pytorch/torch/csrc/jit/testing/file_check.h) | C/C++ source/header; notable declarations: Graph, FileCheckImpl, FileCheck |
| [`torch/csrc/jit/testing/hooks_for_testing.cpp`](../../../../OSS/pytorch/torch/csrc/jit/testing/hooks_for_testing.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/testing/hooks_for_testing.h`](../../../../OSS/pytorch/torch/csrc/jit/testing/hooks_for_testing.h) | C/C++ source/header; notable declarations: Module |

</details>
