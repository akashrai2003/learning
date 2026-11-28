# Component 091: torch/csrc / autograd, cpu, cuda, dynamo, more

> **Pinned snapshot:** [`ec57b6910b07`](https://github.com/pytorch/pytorch/tree/ec57b6910b07c180a33fc6ad614effe5e9772ffd) · **Assigned tracked files:** 281 · **Common types:** `.h` 175, `.cpp` 101, `.c` 3, `.md` 1, `.mm` 1

## Responsibility and collaboration

The torch tree contains Python APIs, compiler/export/distributed systems and C++ bindings. Public behavior typically crosses into ATen/c10; matching tests and docs define compatibility expectations.

**Exact scope:** `torch/csrc/autograd`, `torch/csrc/autograd/functions`, `torch/csrc/autograd/utils`, `torch/csrc/cpu`, `torch/csrc/cuda`, `torch/csrc/cuda/shared`, `torch/csrc/dynamo`, `torch/csrc/export`, `torch/csrc/functionalization`, `torch/csrc/functorch`, `torch/csrc/fx`, `torch/csrc/inductor`, `torch/csrc/inductor/aoti_eager`, `torch/csrc/inductor/aoti_include`, `torch/csrc/inductor/aoti_package`, `torch/csrc/inductor/aoti_runner`; further path groups are listed below. Each path in the ledger is assigned to this guide exactly once.



## Subsystem flow and neighboring code

**Native binding and C++ runtime flow:** Trace the Python/native boundary from module or pybind registration through argument conversion, GIL/error handling and native state to ATen/c10 operations. Ownership, refcount/lifetime, exception translation, stream/device state and registration order are observable API behavior. For autograd, follow generated/manual nodes into the engine and gradient accumulation; for compiler/export paths, keep graph capture/serialization boundaries distinct from eager execution. Pair native code with Python-facing tests.

**Scope-specific walk:** This native shard covers autograd plus CPU/CUDA and compiler bridge components. For backward, follow generated/manual autograd nodes into `GraphTask`/ready queues and gradient accumulation; for compiler bridges distinguish capture/functionalization from eager operator execution. Cross-reference component 092 module bindings and Python autograd/compiler tests 037–039.

Use the exact-scope list and role hints below to map its owned files; confirm call edges in the source because directory co-location alone does not establish a runtime dependency. Neighboring routes: [083](../components/083-torch-direct-files-c-c-flatbuffer-awaits-more.md), [092](../components/092-torch-csrc-direct-files-acc-api.md), [093](../components/093-torch-csrc-lazy-monitor-mps-mtia-more.md), [094](../components/094-torch-csrc-profiler-stable-tensor.md), [095](../components/095-torch-csrc-utils-xpu.md), [036](../components/036-test-cpython-custom-backend-custom-operator-distributions.md), [037](../components/037-test-direct-files-ao-autograd-backends-more.md), [034](../components/034-test-cpp.md) and the matching phase in [repo traversal Phase 5](../README.md#phase-5). These links connect the scope to the generator/runtime/test boundaries; they are not inferred ownership claims.



**Line anchors to open first:**

- [`torch/csrc/fx/node.h` — NodeBase_init()](<../../../../OSS/pytorch/torch/csrc/fx/node.h#L5>) · [pinned upstream](https://github.com/pytorch/pytorch/blob/ec57b6910b07c180a33fc6ad614effe5e9772ffd/torch/csrc/fx/node.h#L5)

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
| [`torch/csrc/autograd/FunctionsManual.cpp`](../../../../OSS/pytorch/torch/csrc/autograd/FunctionsManual.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/autograd/FunctionsManual.h`](../../../../OSS/pytorch/torch/csrc/autograd/FunctionsManual.h) | C/C++ source/header; notable declarations: TORCH_API |
| [`torch/csrc/autograd/InferenceMode.h`](../../../../OSS/pytorch/torch/csrc/autograd/InferenceMode.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/autograd/README.md`](../../../../OSS/pytorch/torch/csrc/autograd/README.md) | Documentation: Autograd; opening: Autograd is a hotspot for PyTorch performance, so most of the heavy lifting is implemented in C++. This implies that we … |
| [`torch/csrc/autograd/TraceTypeManual.cpp`](../../../../OSS/pytorch/torch/csrc/autograd/TraceTypeManual.cpp) | C/C++ source/header; notable declarations: aten, _ |
| [`torch/csrc/autograd/VariableTypeManual.cpp`](../../../../OSS/pytorch/torch/csrc/autograd/VariableTypeManual.cpp) | C/C++ source/header; notable declarations: aten |
| [`torch/csrc/autograd/VariableTypeUtils.h`](../../../../OSS/pytorch/torch/csrc/autograd/VariableTypeUtils.h) | C/C++ source/header; notable declarations: can_mutate_inplace_result, Flatten, WrapperFunctor |
| [`torch/csrc/autograd/anomaly_mode.cpp`](../../../../OSS/pytorch/torch/csrc/autograd/anomaly_mode.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/autograd/anomaly_mode.h`](../../../../OSS/pytorch/torch/csrc/autograd/anomaly_mode.h) | C/C++ source/header; notable declarations: Node, TORCH_API |
| [`torch/csrc/autograd/autograd.cpp`](../../../../OSS/pytorch/torch/csrc/autograd/autograd.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/autograd/autograd.h`](../../../../OSS/pytorch/torch/csrc/autograd/autograd.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/autograd/autograd_meta.cpp`](../../../../OSS/pytorch/torch/csrc/autograd/autograd_meta.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/autograd/autograd_not_implemented_fallback.cpp`](../../../../OSS/pytorch/torch/csrc/autograd/autograd_not_implemented_fallback.cpp) | C/C++ source/header; notable declarations: WarnNotImplemented, GenericViewFunc |
| [`torch/csrc/autograd/autograd_not_implemented_fallback.h`](../../../../OSS/pytorch/torch/csrc/autograd/autograd_not_implemented_fallback.h) | C/C++ source/header; notable declarations: AutogradFallbackMode |
| [`torch/csrc/autograd/cpp_hook.cpp`](../../../../OSS/pytorch/torch/csrc/autograd/cpp_hook.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/autograd/cpp_hook.h`](../../../../OSS/pytorch/torch/csrc/autograd/cpp_hook.h) | C/C++ source/header; notable declarations: CppFunctionTensorPreHook, CppFunctionSingleTensorPreHook |
| [`torch/csrc/autograd/custom_function.cpp`](../../../../OSS/pytorch/torch/csrc/autograd/custom_function.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/autograd/custom_function.h`](../../../../OSS/pytorch/torch/csrc/autograd/custom_function.h) | C/C++ source/header; notable declarations: TORCH_API, CppNode, ExtractVariables |
| [`torch/csrc/autograd/edge.h`](../../../../OSS/pytorch/torch/csrc/autograd/edge.h) | C/C++ source/header; notable declarations: Node, Edge, hash |
| [`torch/csrc/autograd/engine.cpp`](../../../../OSS/pytorch/torch/csrc/autograd/engine.cpp) | C/C++ source/header; notable declarations: CompiledAutogradThreadingDebugCheck, Frame |
| [`torch/csrc/autograd/engine.h`](../../../../OSS/pytorch/torch/csrc/autograd/engine.h) | C/C++ source/header; notable declarations: ReadyQueue, NodeTask, CheckpointValidGuard, CompareNodeTaskTime, TORCH_API, ThreadPoolShared |
| [`torch/csrc/autograd/forward_grad.cpp`](../../../../OSS/pytorch/torch/csrc/autograd/forward_grad.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/autograd/forward_grad.h`](../../../../OSS/pytorch/torch/csrc/autograd/forward_grad.h) | C/C++ source/header; notable declarations: ForwardGrad, TORCH_API |
| [`torch/csrc/autograd/function.cpp`](../../../../OSS/pytorch/torch/csrc/autograd/function.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/autograd/function.h`](../../../../OSS/pytorch/torch/csrc/autograd/function.h) | C/C++ source/header; notable declarations: MakeNextFunctionList, TypeAndSize |
| [`torch/csrc/autograd/function_hook.h`](../../../../OSS/pytorch/torch/csrc/autograd/function_hook.h) | C/C++ source/header; notable declarations: CompiledNodeArgs, SwapSavedVariables, PackedArgs, TORCH_API |
| [`torch/csrc/autograd/functions/accumulate_grad.cpp`](../../../../OSS/pytorch/torch/csrc/autograd/functions/accumulate_grad.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/autograd/functions/accumulate_grad.h`](../../../../OSS/pytorch/torch/csrc/autograd/functions/accumulate_grad.h) | C/C++ source/header; notable declarations: TORCH_API |
| [`torch/csrc/autograd/functions/basic_ops.cpp`](../../../../OSS/pytorch/torch/csrc/autograd/functions/basic_ops.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/autograd/functions/basic_ops.h`](../../../../OSS/pytorch/torch/csrc/autograd/functions/basic_ops.h) | C/C++ source/header; notable declarations: TORCH_API |
| [`torch/csrc/autograd/functions/comm.cpp`](../../../../OSS/pytorch/torch/csrc/autograd/functions/comm.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/autograd/functions/comm.h`](../../../../OSS/pytorch/torch/csrc/autograd/functions/comm.h) | C/C++ source/header; notable declarations: TORCH_CUDA_CU_API |
| [`torch/csrc/autograd/functions/init.cpp`](../../../../OSS/pytorch/torch/csrc/autograd/functions/init.cpp) | C/C++ source/header; notable declarations: DelayedErrorCtor, UndefinedGradCtor, NoCtor |
| [`torch/csrc/autograd/functions/pybind.h`](../../../../OSS/pytorch/torch/csrc/autograd/functions/pybind.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/autograd/functions/tensor.cpp`](../../../../OSS/pytorch/torch/csrc/autograd/functions/tensor.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/autograd/functions/tensor.h`](../../../../OSS/pytorch/torch/csrc/autograd/functions/tensor.h) | C/C++ source/header; notable declarations: TORCH_API |
| [`torch/csrc/autograd/functions/utils.cpp`](../../../../OSS/pytorch/torch/csrc/autograd/functions/utils.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/autograd/functions/utils.h`](../../../../OSS/pytorch/torch/csrc/autograd/functions/utils.h) | C/C++ source/header; notable declarations: ComputeRequiresGrad |
| [`torch/csrc/autograd/grad_mode.h`](../../../../OSS/pytorch/torch/csrc/autograd/grad_mode.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/autograd/graph_task.h`](../../../../OSS/pytorch/torch/csrc/autograd/graph_task.h) | C/C++ source/header; notable declarations: ReadyQueue, GraphTask, ExecInfo, Capture, GradCaptureHook, GraphTaskGuard |
| [`torch/csrc/autograd/init.cpp`](../../../../OSS/pytorch/torch/csrc/autograd/init.cpp) | C/C++ source/header; notable declarations: DisableFuncTorch, DisableAutocast, EnableTorchFunction, EnablePythonDispatcher, EnablePreDispatch |
| [`torch/csrc/autograd/input_buffer.cpp`](../../../../OSS/pytorch/torch/csrc/autograd/input_buffer.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/autograd/input_buffer.h`](../../../../OSS/pytorch/torch/csrc/autograd/input_buffer.h) | C/C++ source/header; notable declarations: InputBuffer |
| [`torch/csrc/autograd/input_metadata.cpp`](../../../../OSS/pytorch/torch/csrc/autograd/input_metadata.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/autograd/input_metadata.h`](../../../../OSS/pytorch/torch/csrc/autograd/input_metadata.h) | C/C++ source/header; notable declarations: TORCH_API |
| [`torch/csrc/autograd/jit_decomp_interface.cpp`](../../../../OSS/pytorch/torch/csrc/autograd/jit_decomp_interface.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/autograd/jit_decomp_interface.h`](../../../../OSS/pytorch/torch/csrc/autograd/jit_decomp_interface.h) | C/C++ source/header; notable declarations: TORCH_API |
| [`torch/csrc/autograd/node.h`](../../../../OSS/pytorch/torch/csrc/autograd/node.h) | C/C++ source/header; notable declarations: Edge, FunctionPostHook, FunctionPreHook, Node, SavedVariable, NodeGuard, TORCH_API, undefined_input |
| [`torch/csrc/autograd/node_creation_hook.h`](../../../../OSS/pytorch/torch/csrc/autograd/node_creation_hook.h) | C/C++ source/header; notable declarations: Node, TORCH_API |
| [`torch/csrc/autograd/profiler.h`](../../../../OSS/pytorch/torch/csrc/autograd/profiler.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/autograd/profiler_kineto.cpp`](../../../../OSS/pytorch/torch/csrc/autograd/profiler_kineto.cpp) | C/C++ source/header; notable declarations: KinetoThreadLocalState, GlobalCallbackSession, ProfilerStateInfo |
| [`torch/csrc/autograd/profiler_kineto.h`](../../../../OSS/pytorch/torch/csrc/autograd/profiler_kineto.h) | C/C++ source/header; notable declarations: ITraceActivity, Result, ActivityTraceWrapper, TORCH_API |
| [`torch/csrc/autograd/profiler_legacy.cpp`](../../../../OSS/pytorch/torch/csrc/autograd/profiler_legacy.cpp) | C/C++ source/header; notable declarations: ProfilerLegacyThreadLocalState, EventIValueIdx, PairHash |
| [`torch/csrc/autograd/profiler_legacy.h`](../../../../OSS/pytorch/torch/csrc/autograd/profiler_legacy.h) | C/C++ source/header; notable declarations: C10_API_ENUM, TORCH_API, RangeEventList |
| [`torch/csrc/autograd/profiler_python.cpp`](../../../../OSS/pytorch/torch/csrc/autograd/profiler_python.cpp) | C/C++ source/header; notable declarations: CallType, CodeLocation, std, CallTypeHelper, Config, ExtendedPyCallConfig, ClsAndParameters, Cache |
| [`torch/csrc/autograd/profiler_python.h`](../../../../OSS/pytorch/torch/csrc/autograd/profiler_python.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/autograd/python_anomaly_mode.cpp`](../../../../OSS/pytorch/torch/csrc/autograd/python_anomaly_mode.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/autograd/python_anomaly_mode.h`](../../../../OSS/pytorch/torch/csrc/autograd/python_anomaly_mode.h) | C/C++ source/header; notable declarations: PyAnomalyMetadata |
| [`torch/csrc/autograd/python_autograd.h`](../../../../OSS/pytorch/torch/csrc/autograd/python_autograd.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/autograd/python_cpp_function.cpp`](../../../../OSS/pytorch/torch/csrc/autograd/python_cpp_function.cpp) | C/C++ source/header; notable declarations: DefaultFunctionType |
| [`torch/csrc/autograd/python_cpp_function.h`](../../../../OSS/pytorch/torch/csrc/autograd/python_cpp_function.h) | C/C++ source/header; notable declarations: THPCppFunction |
| [`torch/csrc/autograd/python_engine.cpp`](../../../../OSS/pytorch/torch/csrc/autograd/python_engine.cpp) | C/C++ source/header; notable declarations: THPEngine |
| [`torch/csrc/autograd/python_engine.h`](../../../../OSS/pytorch/torch/csrc/autograd/python_engine.h) | C/C++ source/header; notable declarations: PythonEngine |
| [`torch/csrc/autograd/python_enum_tag.h`](../../../../OSS/pytorch/torch/csrc/autograd/python_enum_tag.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/autograd/python_fft_functions.h`](../../../../OSS/pytorch/torch/csrc/autograd/python_fft_functions.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/autograd/python_function.cpp`](../../../../OSS/pytorch/torch/csrc/autograd/python_function.cpp) | C/C++ source/header; notable declarations: UnpackedInput, InputFlags |
| [`torch/csrc/autograd/python_function.h`](../../../../OSS/pytorch/torch/csrc/autograd/python_function.h) | C/C++ source/header; notable declarations: Graph, PyNode, THPFunction |
| [`torch/csrc/autograd/python_hook.cpp`](../../../../OSS/pytorch/torch/csrc/autograd/python_hook.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/autograd/python_hook.h`](../../../../OSS/pytorch/torch/csrc/autograd/python_hook.h) | C/C++ source/header; notable declarations: SwapSavedVariables, PyFunctionTensorPreHook, PyFunctionPreHook, PyFunctionPostHook, PyFunctionTensorPostAccGradHooks |
| [`torch/csrc/autograd/python_legacy_variable.cpp`](../../../../OSS/pytorch/torch/csrc/autograd/python_legacy_variable.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/autograd/python_legacy_variable.h`](../../../../OSS/pytorch/torch/csrc/autograd/python_legacy_variable.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/autograd/python_linalg_functions.h`](../../../../OSS/pytorch/torch/csrc/autograd/python_linalg_functions.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/autograd/python_nested_functions.h`](../../../../OSS/pytorch/torch/csrc/autograd/python_nested_functions.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/autograd/python_nested_functions_manual.cpp`](../../../../OSS/pytorch/torch/csrc/autograd/python_nested_functions_manual.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/autograd/python_nn_functions.h`](../../../../OSS/pytorch/torch/csrc/autograd/python_nn_functions.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/autograd/python_node_creation_hook.cpp`](../../../../OSS/pytorch/torch/csrc/autograd/python_node_creation_hook.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/autograd/python_node_creation_hook.h`](../../../../OSS/pytorch/torch/csrc/autograd/python_node_creation_hook.h) | C/C++ source/header; notable declarations: PyNodeCreationHook, PyDefaultNodeCreationHooks |
| [`torch/csrc/autograd/python_saved_variable_hooks.cpp`](../../../../OSS/pytorch/torch/csrc/autograd/python_saved_variable_hooks.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/autograd/python_saved_variable_hooks.h`](../../../../OSS/pytorch/torch/csrc/autograd/python_saved_variable_hooks.h) | C/C++ source/header; notable declarations: PySavedVariableHooks, PyDefaultSavedVariableHooks |
| [`torch/csrc/autograd/python_sparse_functions.h`](../../../../OSS/pytorch/torch/csrc/autograd/python_sparse_functions.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/autograd/python_special_functions.h`](../../../../OSS/pytorch/torch/csrc/autograd/python_special_functions.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/autograd/python_torch_functions.h`](../../../../OSS/pytorch/torch/csrc/autograd/python_torch_functions.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/autograd/python_torch_functions_manual.cpp`](../../../../OSS/pytorch/torch/csrc/autograd/python_torch_functions_manual.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/autograd/python_variable.cpp`](../../../../OSS/pytorch/torch/csrc/autograd/python_variable.cpp) | C/C++ source/header; notable declarations: OperatorArgsKwargsView, kwargs_iterator, DTensorInternedStrings, IValueOrDTensorSpec, NativeOpSchema, hash, NativeShardingPropagatorCache, NativeRuntimeSchemaInfo |
| [`torch/csrc/autograd/python_variable.h`](../../../../OSS/pytorch/torch/csrc/autograd/python_variable.h) | C/C++ source/header; notable declarations: THPVariable |
| [`torch/csrc/autograd/python_variable_indexing.cpp`](../../../../OSS/pytorch/torch/csrc/autograd/python_variable_indexing.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/autograd/python_variable_indexing.h`](../../../../OSS/pytorch/torch/csrc/autograd/python_variable_indexing.h) | C/C++ source/header; notable declarations: UnpackedSlice |
| [`torch/csrc/autograd/record_function_ops.cpp`](../../../../OSS/pytorch/torch/csrc/autograd/record_function_ops.cpp) | C/C++ source/header; notable declarations: profiler |
| [`torch/csrc/autograd/record_function_ops.h`](../../../../OSS/pytorch/torch/csrc/autograd/record_function_ops.h) | C/C++ source/header; notable declarations: PythonRecordFunction |
| [`torch/csrc/autograd/saved_variable.cpp`](../../../../OSS/pytorch/torch/csrc/autograd/saved_variable.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/autograd/saved_variable.h`](../../../../OSS/pytorch/torch/csrc/autograd/saved_variable.h) | C/C++ source/header; notable declarations: TORCH_API |
| [`torch/csrc/autograd/saved_variable_hooks.h`](../../../../OSS/pytorch/torch/csrc/autograd/saved_variable_hooks.h) | C/C++ source/header; notable declarations: TORCH_API |
| [`torch/csrc/autograd/symbolic.h`](../../../../OSS/pytorch/torch/csrc/autograd/symbolic.h) | C/C++ source/header; notable declarations: SymbolicContext, symbolic_unconvertible |
| [`torch/csrc/autograd/utils/error_messages.h`](../../../../OSS/pytorch/torch/csrc/autograd/utils/error_messages.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/autograd/utils/grad_layout_contract.h`](../../../../OSS/pytorch/torch/csrc/autograd/utils/grad_layout_contract.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/autograd/utils/lambda_post_hook.h`](../../../../OSS/pytorch/torch/csrc/autograd/utils/lambda_post_hook.h) | C/C++ source/header; notable declarations: LambdaPostHook |
| [`torch/csrc/autograd/utils/python_arg_parsing.h`](../../../../OSS/pytorch/torch/csrc/autograd/utils/python_arg_parsing.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/autograd/utils/warnings.cpp`](../../../../OSS/pytorch/torch/csrc/autograd/utils/warnings.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/autograd/utils/warnings.h`](../../../../OSS/pytorch/torch/csrc/autograd/utils/warnings.h) | C/C++ source/header; notable declarations: DelayWarningHandler |
| [`torch/csrc/autograd/utils/wrap_outputs.h`](../../../../OSS/pytorch/torch/csrc/autograd/utils/wrap_outputs.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/autograd/variable.cpp`](../../../../OSS/pytorch/torch/csrc/autograd/variable.cpp) | C/C++ source/header; notable declarations: ConcreteAutogradMetaFactory, MultiOutputViewMarkerRegisterer |
| [`torch/csrc/autograd/variable.h`](../../../../OSS/pytorch/torch/csrc/autograd/variable.h) | C/C++ source/header; notable declarations: AutogradMeta, DifferentiableViewMeta, TORCH_API, ChainedViewFunc, ErroringViewFunc, CreationMeta, VariableHooks |
| [`torch/csrc/autograd/variable_info.cpp`](../../../../OSS/pytorch/torch/csrc/autograd/variable_info.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/autograd/variable_info.h`](../../../../OSS/pytorch/torch/csrc/autograd/variable_info.h) | C/C++ source/header; notable declarations: TORCH_API |
| [`torch/csrc/cpu/Module.cpp`](../../../../OSS/pytorch/torch/csrc/cpu/Module.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/cpu/Module.h`](../../../../OSS/pytorch/torch/csrc/cpu/Module.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/cuda/CUDAPluggableAllocator.cpp`](../../../../OSS/pytorch/torch/csrc/cuda/CUDAPluggableAllocator.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/cuda/CUDAPluggableAllocator.h`](../../../../OSS/pytorch/torch/csrc/cuda/CUDAPluggableAllocator.h) | C/C++ source/header; notable declarations: _AllocationMetadata, TORCH_CUDA_CPP_API |
| [`torch/csrc/cuda/Event.cpp`](../../../../OSS/pytorch/torch/csrc/cuda/Event.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/cuda/Event.h`](../../../../OSS/pytorch/torch/csrc/cuda/Event.h) | C/C++ source/header; notable declarations: THCPEvent |
| [`torch/csrc/cuda/GdsFile.cpp`](../../../../OSS/pytorch/torch/csrc/cuda/GdsFile.cpp) | C/C++ source/header; notable declarations: T |
| [`torch/csrc/cuda/GdsFile.h`](../../../../OSS/pytorch/torch/csrc/cuda/GdsFile.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/cuda/Graph.cpp`](../../../../OSS/pytorch/torch/csrc/cuda/Graph.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/cuda/MemPool.cpp`](../../../../OSS/pytorch/torch/csrc/cuda/MemPool.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/cuda/Module.cpp`](../../../../OSS/pytorch/torch/csrc/cuda/Module.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/cuda/Module.h`](../../../../OSS/pytorch/torch/csrc/cuda/Module.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/cuda/Stream.cpp`](../../../../OSS/pytorch/torch/csrc/cuda/Stream.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/cuda/Stream.h`](../../../../OSS/pytorch/torch/csrc/cuda/Stream.h) | C/C++ source/header; notable declarations: THCPStream |
| [`torch/csrc/cuda/THCP.h`](../../../../OSS/pytorch/torch/csrc/cuda/THCP.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/cuda/comm.cpp`](../../../../OSS/pytorch/torch/csrc/cuda/comm.cpp) | C/C++ source/header; notable declarations: unique_type_checker |
| [`torch/csrc/cuda/comm.h`](../../../../OSS/pytorch/torch/csrc/cuda/comm.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/cuda/device_set.h`](../../../../OSS/pytorch/torch/csrc/cuda/device_set.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/cuda/memory_snapshot.cpp`](../../../../OSS/pytorch/torch/csrc/cuda/memory_snapshot.cpp) | C/C++ source/header; notable declarations: CallbackManager |
| [`torch/csrc/cuda/memory_snapshot.h`](../../../../OSS/pytorch/torch/csrc/cuda/memory_snapshot.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/cuda/nccl.cpp`](../../../../OSS/pytorch/torch/csrc/cuda/nccl.cpp) | C/C++ source/header; notable declarations: NcclCommList, GetSecondArgType |
| [`torch/csrc/cuda/nccl.h`](../../../../OSS/pytorch/torch/csrc/cuda/nccl.h) | C/C++ source/header; notable declarations: ncclResult, ncclRedOp, ncclDataType, TORCH_CUDA_CPP_API |
| [`torch/csrc/cuda/python_comm.cpp`](../../../../OSS/pytorch/torch/csrc/cuda/python_comm.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/cuda/python_comm.h`](../../../../OSS/pytorch/torch/csrc/cuda/python_comm.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/cuda/python_nccl.cpp`](../../../../OSS/pytorch/torch/csrc/cuda/python_nccl.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/cuda/python_nccl.h`](../../../../OSS/pytorch/torch/csrc/cuda/python_nccl.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/cuda/shared/cudart.cpp`](../../../../OSS/pytorch/torch/csrc/cuda/shared/cudart.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/cuda/shared/cudnn.cpp`](../../../../OSS/pytorch/torch/csrc/cuda/shared/cudnn.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/cuda/shared/cusparselt.cpp`](../../../../OSS/pytorch/torch/csrc/cuda/shared/cusparselt.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/cuda/shared/nvtx.cpp`](../../../../OSS/pytorch/torch/csrc/cuda/shared/nvtx.cpp) | C/C++ source/header; notable declarations: RangeHandle |
| [`torch/csrc/cuda/shim_common.cpp`](../../../../OSS/pytorch/torch/csrc/cuda/shim_common.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/cuda/utils.cpp`](../../../../OSS/pytorch/torch/csrc/cuda/utils.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/cuda/utils.h`](../../../../OSS/pytorch/torch/csrc/cuda/utils.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/dynamo/cache_entry.cpp`](../../../../OSS/pytorch/torch/csrc/dynamo/cache_entry.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/dynamo/cache_entry.h`](../../../../OSS/pytorch/torch/csrc/dynamo/cache_entry.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/dynamo/compiled_autograd.cpp`](../../../../OSS/pytorch/torch/csrc/dynamo/compiled_autograd.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/dynamo/compiled_autograd.h`](../../../../OSS/pytorch/torch/csrc/dynamo/compiled_autograd.h) | C/C++ source/header; notable declarations: TORCH_API, SizeInput, DynType, CacheKeyBuffer, CacheKey, NodeCall, NodeCalls, TensorArg |
| [`torch/csrc/dynamo/cpp_shim.cpp`](../../../../OSS/pytorch/torch/csrc/dynamo/cpp_shim.cpp) | C/C++ source/header; notable declarations: _PytorchRecordFunctionState |
| [`torch/csrc/dynamo/cpp_shim.h`](../../../../OSS/pytorch/torch/csrc/dynamo/cpp_shim.h) | C/C++ source/header; notable declarations: _PytorchRecordFunctionState |
| [`torch/csrc/dynamo/cpython_defs.c`](../../../../OSS/pytorch/torch/csrc/dynamo/cpython_defs.c) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/dynamo/cpython_defs.h`](../../../../OSS/pytorch/torch/csrc/dynamo/cpython_defs.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/dynamo/cpython_includes.h`](../../../../OSS/pytorch/torch/csrc/dynamo/cpython_includes.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/dynamo/debug_macros.h`](../../../../OSS/pytorch/torch/csrc/dynamo/debug_macros.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/dynamo/disable.h`](../../../../OSS/pytorch/torch/csrc/dynamo/disable.h) | C/C++ source/header; notable declarations: TORCH_PYTHON_API |
| [`torch/csrc/dynamo/eval_frame.c`](../../../../OSS/pytorch/torch/csrc/dynamo/eval_frame.c) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/dynamo/eval_frame.h`](../../../../OSS/pytorch/torch/csrc/dynamo/eval_frame.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/dynamo/eval_frame_cpp.cpp`](../../../../OSS/pytorch/torch/csrc/dynamo/eval_frame_cpp.cpp) | C/C++ source/header; notable declarations: DebugContextGuard, PreserveGlobalState, CRecursionLimitRAII |
| [`torch/csrc/dynamo/eval_frame_cpp.h`](../../../../OSS/pytorch/torch/csrc/dynamo/eval_frame_cpp.h) | C/C++ source/header; notable declarations: NullStackValue |
| [`torch/csrc/dynamo/extra_state.cpp`](../../../../OSS/pytorch/torch/csrc/dynamo/extra_state.cpp) | C/C++ source/header; notable declarations: CodeLock |
| [`torch/csrc/dynamo/extra_state.h`](../../../../OSS/pytorch/torch/csrc/dynamo/extra_state.h) | C/C++ source/header; notable declarations: FrameAction, CacheCandidate, PrecompileCandidate, CacheSnapshot, CacheLookupResult, CompileInputs |
| [`torch/csrc/dynamo/framelocals_mapping.cpp`](../../../../OSS/pytorch/torch/csrc/dynamo/framelocals_mapping.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/dynamo/framelocals_mapping.h`](../../../../OSS/pytorch/torch/csrc/dynamo/framelocals_mapping.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/dynamo/guards.cpp`](../../../../OSS/pytorch/torch/csrc/dynamo/guards.cpp) | C/C++ source/header; notable declarations: CurrentDeviceIndexCacheScope, AutocastState, GlobalStateGuard, DictVersionState, StaticMeta, DynamicMeta, StorageOverlapChecker, GuardDebugInfo |
| [`torch/csrc/dynamo/guards.h`](../../../../OSS/pytorch/torch/csrc/dynamo/guards.h) | C/C++ source/header; notable declarations: LocalState, TensorCheck |
| [`torch/csrc/dynamo/init.cpp`](../../../../OSS/pytorch/torch/csrc/dynamo/init.cpp) | C/C++ source/header; notable declarations: StripFunctionCall, IsValidVarName, PySequenceSlotBit, PyMappingSlotBit, PyNumberSlotBit, PyTypeSlotBit |
| [`torch/csrc/dynamo/init.h`](../../../../OSS/pytorch/torch/csrc/dynamo/init.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/dynamo/python_compiled_autograd.cpp`](../../../../OSS/pytorch/torch/csrc/dynamo/python_compiled_autograd.cpp) | C/C++ source/header; notable declarations: RuntimeState, RuntimeStateGuard, PyCompilerInterfaceImpl, PythonLogger, Level, VerboseLogger, CacheNode, InputBuffers |
| [`torch/csrc/dynamo/python_compiled_autograd.h`](../../../../OSS/pytorch/torch/csrc/dynamo/python_compiled_autograd.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/dynamo/stackref_bridge.c`](../../../../OSS/pytorch/torch/csrc/dynamo/stackref_bridge.c) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/dynamo/stackref_bridge.h`](../../../../OSS/pytorch/torch/csrc/dynamo/stackref_bridge.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/dynamo/utils.cpp`](../../../../OSS/pytorch/torch/csrc/dynamo/utils.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/dynamo/utils.h`](../../../../OSS/pytorch/torch/csrc/dynamo/utils.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/export/example_upgraders.cpp`](../../../../OSS/pytorch/torch/csrc/export/example_upgraders.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/export/example_upgraders.h`](../../../../OSS/pytorch/torch/csrc/export/example_upgraders.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/export/pt2_archive_constants.h`](../../../../OSS/pytorch/torch/csrc/export/pt2_archive_constants.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/export/pybind.cpp`](../../../../OSS/pytorch/torch/csrc/export/pybind.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/export/pybind.h`](../../../../OSS/pytorch/torch/csrc/export/pybind.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/export/upgrader.cpp`](../../../../OSS/pytorch/torch/csrc/export/upgrader.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/export/upgrader.h`](../../../../OSS/pytorch/torch/csrc/export/upgrader.h) | C/C++ source/header; notable declarations: Upgrader |
| [`torch/csrc/functionalization/Module.cpp`](../../../../OSS/pytorch/torch/csrc/functionalization/Module.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/functionalization/Module.h`](../../../../OSS/pytorch/torch/csrc/functionalization/Module.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/functorch/init.cpp`](../../../../OSS/pytorch/torch/csrc/functorch/init.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/functorch/init.h`](../../../../OSS/pytorch/torch/csrc/functorch/init.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/fx/node.cpp`](../../../../OSS/pytorch/torch/csrc/fx/node.cpp) | C/C++ source/header; notable declarations: NodeBase, PythonError, NodeIter |
| [`torch/csrc/fx/node.h`](../../../../OSS/pytorch/torch/csrc/fx/node.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/inductor/aoti_eager/kernel_holder.cpp`](../../../../OSS/pytorch/torch/csrc/inductor/aoti_eager/kernel_holder.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/inductor/aoti_eager/kernel_holder.h`](../../../../OSS/pytorch/torch/csrc/inductor/aoti_eager/kernel_holder.h) | C/C++ source/header; notable declarations: AOTIKernelMetadata, AOTIPythonKernelHolder |
| [`torch/csrc/inductor/aoti_eager/kernel_meta_info.cpp`](../../../../OSS/pytorch/torch/csrc/inductor/aoti_eager/kernel_meta_info.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/inductor/aoti_eager/kernel_meta_info.h`](../../../../OSS/pytorch/torch/csrc/inductor/aoti_eager/kernel_meta_info.h) | C/C++ source/header; notable declarations: TensorMetadata, ParameterTag, ParameterMetadata |
| [`torch/csrc/inductor/aoti_include/array_ref.h`](../../../../OSS/pytorch/torch/csrc/inductor/aoti_include/array_ref.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/inductor/aoti_include/common.h`](../../../../OSS/pytorch/torch/csrc/inductor/aoti_include/common.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/inductor/aoti_include/cpu.h`](../../../../OSS/pytorch/torch/csrc/inductor/aoti_include/cpu.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/inductor/aoti_include/cuda.h`](../../../../OSS/pytorch/torch/csrc/inductor/aoti_include/cuda.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/inductor/aoti_include/kernel_compile_result.h`](../../../../OSS/pytorch/torch/csrc/inductor/aoti_include/kernel_compile_result.h) | C/C++ source/header; notable declarations: LazyTmaDescriptorMetadata, LazyKernelCompileResult |
| [`torch/csrc/inductor/aoti_include/mps.h`](../../../../OSS/pytorch/torch/csrc/inductor/aoti_include/mps.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/inductor/aoti_include/mtia.h`](../../../../OSS/pytorch/torch/csrc/inductor/aoti_include/mtia.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/inductor/aoti_include/privateuse1.h`](../../../../OSS/pytorch/torch/csrc/inductor/aoti_include/privateuse1.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/inductor/aoti_include/xpu.h`](../../../../OSS/pytorch/torch/csrc/inductor/aoti_include/xpu.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/inductor/aoti_package/model_package_loader.cpp`](../../../../OSS/pytorch/torch/csrc/inductor/aoti_package/model_package_loader.cpp) | C/C++ source/header; notable declarations: RAIIMinizArchive |
| [`torch/csrc/inductor/aoti_package/model_package_loader.h`](../../../../OSS/pytorch/torch/csrc/inductor/aoti_package/model_package_loader.h) | C/C++ source/header; notable declarations: TORCH_API |
| [`torch/csrc/inductor/aoti_package/pybind.cpp`](../../../../OSS/pytorch/torch/csrc/inductor/aoti_package/pybind.cpp) | C/C++ source/header; notable declarations: AOTIModelPackageLoaderPybind |
| [`torch/csrc/inductor/aoti_package/pybind.h`](../../../../OSS/pytorch/torch/csrc/inductor/aoti_package/pybind.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/inductor/aoti_runner/model_container_observer.h`](../../../../OSS/pytorch/torch/csrc/inductor/aoti_runner/model_container_observer.h) | C/C++ source/header; notable declarations: AOTIContainerEvent, AOTIObserverContext, AOTIModelContainerObserver |
| [`torch/csrc/inductor/aoti_runner/model_container_runner.cpp`](../../../../OSS/pytorch/torch/csrc/inductor/aoti_runner/model_container_runner.cpp) | C/C++ source/header; notable declarations: ScopedObserverEvent |
| [`torch/csrc/inductor/aoti_runner/model_container_runner.h`](../../../../OSS/pytorch/torch/csrc/inductor/aoti_runner/model_container_runner.h) | C/C++ source/header; notable declarations: DynamicLibrary, TORCH_API |
| [`torch/csrc/inductor/aoti_runner/model_container_runner_cpu.cpp`](../../../../OSS/pytorch/torch/csrc/inductor/aoti_runner/model_container_runner_cpu.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/inductor/aoti_runner/model_container_runner_cpu.h`](../../../../OSS/pytorch/torch/csrc/inductor/aoti_runner/model_container_runner_cpu.h) | C/C++ source/header; notable declarations: TORCH_API |
| [`torch/csrc/inductor/aoti_runner/model_container_runner_cuda.cpp`](../../../../OSS/pytorch/torch/csrc/inductor/aoti_runner/model_container_runner_cuda.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/inductor/aoti_runner/model_container_runner_cuda.h`](../../../../OSS/pytorch/torch/csrc/inductor/aoti_runner/model_container_runner_cuda.h) | C/C++ source/header; notable declarations: TORCH_CUDA_CPP_API |
| [`torch/csrc/inductor/aoti_runner/model_container_runner_mps.cpp`](../../../../OSS/pytorch/torch/csrc/inductor/aoti_runner/model_container_runner_mps.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/inductor/aoti_runner/model_container_runner_mps.h`](../../../../OSS/pytorch/torch/csrc/inductor/aoti_runner/model_container_runner_mps.h) | C/C++ source/header; notable declarations: TORCH_API |
| [`torch/csrc/inductor/aoti_runner/model_container_runner_xpu.cpp`](../../../../OSS/pytorch/torch/csrc/inductor/aoti_runner/model_container_runner_xpu.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/inductor/aoti_runner/model_container_runner_xpu.h`](../../../../OSS/pytorch/torch/csrc/inductor/aoti_runner/model_container_runner_xpu.h) | C/C++ source/header; notable declarations: C10_EXPORT |
| [`torch/csrc/inductor/aoti_runner/pybind.cpp`](../../../../OSS/pytorch/torch/csrc/inductor/aoti_runner/pybind.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/inductor/aoti_runner/pybind.h`](../../../../OSS/pytorch/torch/csrc/inductor/aoti_runner/pybind.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/inductor/aoti_runtime/arrayref_tensor.h`](../../../../OSS/pytorch/torch/csrc/inductor/aoti_runtime/arrayref_tensor.h) | C/C++ source/header; notable declarations: ArrayRefTensor, is_arrayref_tensor_type |
| [`torch/csrc/inductor/aoti_runtime/arrayref_tensor_conversion.h`](../../../../OSS/pytorch/torch/csrc/inductor/aoti_runtime/arrayref_tensor_conversion.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/inductor/aoti_runtime/constant_type.h`](../../../../OSS/pytorch/torch/csrc/inductor/aoti_runtime/constant_type.h) | C/C++ source/header; notable declarations: ConstantType |
| [`torch/csrc/inductor/aoti_runtime/cpu_triton_runtime_wrappers.h`](../../../../OSS/pytorch/torch/csrc/inductor/aoti_runtime/cpu_triton_runtime_wrappers.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/inductor/aoti_runtime/cudagraph_manager.h`](../../../../OSS/pytorch/torch/csrc/inductor/aoti_runtime/cudagraph_manager.h) | C/C++ source/header; notable declarations: CudaGraphOptions, CudaGraphManager, Storage, CopyGroup, TensorLayout, Graph, OnExit, Warmup |
| [`torch/csrc/inductor/aoti_runtime/device_utils.h`](../../../../OSS/pytorch/torch/csrc/inductor/aoti_runtime/device_utils.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/inductor/aoti_runtime/interface.h`](../../../../OSS/pytorch/torch/csrc/inductor/aoti_runtime/interface.h) | C/C++ source/header; notable declarations: AOTInductorModelOpaque, AOTInductorModelContainerOpaque, AOTInductorStreamOpaque, AOTInductorConstantMap, AOTInductorConstantMapEntry, AOTInductorArrayRefTensor |
| [`torch/csrc/inductor/aoti_runtime/kernel_context_tls.h`](../../../../OSS/pytorch/torch/csrc/inductor/aoti_runtime/kernel_context_tls.h) | C/C++ source/header; notable declarations: KernelContext, KernelContextGuard |
| [`torch/csrc/inductor/aoti_runtime/mini_array_ref.h`](../../../../OSS/pytorch/torch/csrc/inductor/aoti_runtime/mini_array_ref.h) | C/C++ source/header; notable declarations: MiniArrayRef |
| [`torch/csrc/inductor/aoti_runtime/model.h`](../../../../OSS/pytorch/torch/csrc/inductor/aoti_runtime/model.h) | C/C++ source/header; notable declarations: AOTInductorArrayRefTensor, AOTInductorModel |
| [`torch/csrc/inductor/aoti_runtime/model_base.h`](../../../../OSS/pytorch/torch/csrc/inductor/aoti_runtime/model_base.h) | C/C++ source/header; notable declarations: Dl_info, StageCopyTask, ParallelStageCopyPool, PinnedStagingPool, AOTICudaMemcpyThrottleConfig, AOTInductorModelBase, ParamInfo, ConstInfo |
| [`torch/csrc/inductor/aoti_runtime/model_container.h`](../../../../OSS/pytorch/torch/csrc/inductor/aoti_runtime/model_container.h) | C/C++ source/header; notable declarations: ConstantState, ConstantBufferSet, WritePrioritySharedMutex, AOTInductorModelContainer, MaxGraphsEnv |
| [`torch/csrc/inductor/aoti_runtime/model_pool.h`](../../../../OSS/pytorch/torch/csrc/inductor/aoti_runtime/model_pool.h) | C/C++ source/header; notable declarations: ModelPool, StreamLock, ModelLease |
| [`torch/csrc/inductor/aoti_runtime/scalar_to_tensor.h`](../../../../OSS/pytorch/torch/csrc/inductor/aoti_runtime/scalar_to_tensor.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/inductor/aoti_runtime/sycl_runtime_wrappers.h`](../../../../OSS/pytorch/torch/csrc/inductor/aoti_runtime/sycl_runtime_wrappers.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/inductor/aoti_runtime/thread_local.h`](../../../../OSS/pytorch/torch/csrc/inductor/aoti_runtime/thread_local.h) | C/C++ source/header; notable declarations: ThreadLocalCachedOutputTensor, ThreadLocalCachedOutputArray |
| [`torch/csrc/inductor/aoti_runtime/utils.h`](../../../../OSS/pytorch/torch/csrc/inductor/aoti_runtime/utils.h) | C/C++ source/header; notable declarations: RAIIAtenRecordFunctionHandle, RAIIAtenTensorHandle, RAIIC10IValueHandle, ConstantHandle |
| [`torch/csrc/inductor/aoti_runtime/utils_cuda.h`](../../../../OSS/pytorch/torch/csrc/inductor/aoti_runtime/utils_cuda.h) | C/C++ source/header; notable declarations: AOTICudaGuard, AOTICudaStreamGuard, AOTICudaTunableOpDynamicDimsGuard, AOTICudaStreamNonBlocking, AOTICudaEventDisableTiming, AOTICudaMemPool, AOTICudaGraph |
| [`torch/csrc/inductor/aoti_runtime/utils_mtia.h`](../../../../OSS/pytorch/torch/csrc/inductor/aoti_runtime/utils_mtia.h) | C/C++ source/header; notable declarations: MTIAInductorStreamGuard |
| [`torch/csrc/inductor/aoti_runtime/utils_xpu.h`](../../../../OSS/pytorch/torch/csrc/inductor/aoti_runtime/utils_xpu.h) | C/C++ source/header; notable declarations: AOTIXpuGuard, AOTIXpuStreamGuard |
| [`torch/csrc/inductor/aoti_torch/c/macros.h`](../../../../OSS/pytorch/torch/csrc/inductor/aoti_torch/c/macros.h) | C/C++ source/header; notable declarations: AtenTensorOpaque, AtenGeneratorOpaque, AOTIProxyExecutorOpaque, C10IValueOpaque |
| [`torch/csrc/inductor/aoti_torch/c/shim.h`](../../../../OSS/pytorch/torch/csrc/inductor/aoti_torch/c/shim.h) | C/C++ source/header; notable declarations: AtenRecordFunctionOpaque, IValueMapOpaque, TorchLibraryOpaque, DeviceGuardOpaque, StreamOpaque, CUDAGuardOpaque, CUDAStreamGuardOpaque, CUDATunableOpDynamicDimsGuardOp… |
| [`torch/csrc/inductor/aoti_torch/c/shim_cpu.h`](../../../../OSS/pytorch/torch/csrc/inductor/aoti_torch/c/shim_cpu.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/inductor/aoti_torch/c/shim_deprecated.h`](../../../../OSS/pytorch/torch/csrc/inductor/aoti_torch/c/shim_deprecated.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/inductor/aoti_torch/c/shim_mps.h`](../../../../OSS/pytorch/torch/csrc/inductor/aoti_torch/c/shim_mps.h) | C/C++ source/header; notable declarations: AOTIMetalKernelFunctionOpaque, AOTIMetalShaderLibraryOpaque |
| [`torch/csrc/inductor/aoti_torch/c/shim_xpu.h`](../../../../OSS/pytorch/torch/csrc/inductor/aoti_torch/c/shim_xpu.h) | C/C++ source/header; notable declarations: XPUGuardOpaque, XPUStreamGuardOpaque |
| [`torch/csrc/inductor/aoti_torch/generated/c_shim_aten.h`](../../../../OSS/pytorch/torch/csrc/inductor/aoti_torch/generated/c_shim_aten.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/inductor/aoti_torch/generated/c_shim_cpu.h`](../../../../OSS/pytorch/torch/csrc/inductor/aoti_torch/generated/c_shim_cpu.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/inductor/aoti_torch/generated/c_shim_cuda.h`](../../../../OSS/pytorch/torch/csrc/inductor/aoti_torch/generated/c_shim_cuda.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/inductor/aoti_torch/generated/c_shim_mps.h`](../../../../OSS/pytorch/torch/csrc/inductor/aoti_torch/generated/c_shim_mps.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/inductor/aoti_torch/generated/c_shim_xpu.h`](../../../../OSS/pytorch/torch/csrc/inductor/aoti_torch/generated/c_shim_xpu.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/inductor/aoti_torch/generated_enum_converters.h`](../../../../OSS/pytorch/torch/csrc/inductor/aoti_torch/generated_enum_converters.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/inductor/aoti_torch/mkldnn_tensor.cpp`](../../../../OSS/pytorch/torch/csrc/inductor/aoti_torch/mkldnn_tensor.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/inductor/aoti_torch/mkldnn_tensor.h`](../../../../OSS/pytorch/torch/csrc/inductor/aoti_torch/mkldnn_tensor.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/inductor/aoti_torch/oss_proxy_executor.cpp`](../../../../OSS/pytorch/torch/csrc/inductor/aoti_torch/oss_proxy_executor.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/inductor/aoti_torch/oss_proxy_executor.h`](../../../../OSS/pytorch/torch/csrc/inductor/aoti_torch/oss_proxy_executor.h) | C/C++ source/header; notable declarations: OSSDynamicArg, OSSTorchBindArg, OSSOpKernel, OSSOpKernelOperator, OSSCallTorchBindKernel, OSSProxyExecutor |
| [`torch/csrc/inductor/aoti_torch/proxy_executor.h`](../../../../OSS/pytorch/torch/csrc/inductor/aoti_torch/proxy_executor.h) | C/C++ source/header; notable declarations: DynamicArgType, ProxyExecutor |
| [`torch/csrc/inductor/aoti_torch/shim_common.cpp`](../../../../OSS/pytorch/torch/csrc/inductor/aoti_torch/shim_common.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/inductor/aoti_torch/shim_cpu.cpp`](../../../../OSS/pytorch/torch/csrc/inductor/aoti_torch/shim_cpu.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/inductor/aoti_torch/shim_cuda.cpp`](../../../../OSS/pytorch/torch/csrc/inductor/aoti_torch/shim_cuda.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/inductor/aoti_torch/shim_mps.cpp`](../../../../OSS/pytorch/torch/csrc/inductor/aoti_torch/shim_mps.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/inductor/aoti_torch/shim_mps.mm`](../../../../OSS/pytorch/torch/csrc/inductor/aoti_torch/shim_mps.mm) | Objective-C++/Metal source/header; follow included declarations and callers |
| [`torch/csrc/inductor/aoti_torch/shim_xpu.cpp`](../../../../OSS/pytorch/torch/csrc/inductor/aoti_torch/shim_xpu.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/inductor/aoti_torch/tensor_converter.cpp`](../../../../OSS/pytorch/torch/csrc/inductor/aoti_torch/tensor_converter.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/inductor/aoti_torch/tensor_converter.h`](../../../../OSS/pytorch/torch/csrc/inductor/aoti_torch/tensor_converter.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/inductor/aoti_torch/utils.h`](../../../../OSS/pytorch/torch/csrc/inductor/aoti_torch/utils.h) | C/C++ source/header; notable declarations: is_optional, T, U, BorrowedOptionalArrayRef, OwnedOptionalArrayRef |
| [`torch/csrc/inductor/array_ref_impl.h`](../../../../OSS/pytorch/torch/csrc/inductor/array_ref_impl.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/inductor/cpp_prefix.h`](../../../../OSS/pytorch/torch/csrc/inductor/cpp_prefix.h) | C/C++ source/header; notable declarations: Welford, IsVecType, IsVecMaskType, GetScalarType, CascadeSumHelper, WelfordHelper, IndexValue, IndexValueVec |
| [`torch/csrc/inductor/cpp_wrapper/array_ref.h`](../../../../OSS/pytorch/torch/csrc/inductor/cpp_wrapper/array_ref.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/inductor/cpp_wrapper/common.h`](../../../../OSS/pytorch/torch/csrc/inductor/cpp_wrapper/common.h) | C/C++ source/header; notable declarations: RAIIPyObject, TensorBase |
| [`torch/csrc/inductor/cpp_wrapper/cpu.h`](../../../../OSS/pytorch/torch/csrc/inductor/cpp_wrapper/cpu.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/inductor/cpp_wrapper/cuda.h`](../../../../OSS/pytorch/torch/csrc/inductor/cpp_wrapper/cuda.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/inductor/cpp_wrapper/device_internal/cpu.h`](../../../../OSS/pytorch/torch/csrc/inductor/cpp_wrapper/device_internal/cpu.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/inductor/cpp_wrapper/device_internal/cuda.h`](../../../../OSS/pytorch/torch/csrc/inductor/cpp_wrapper/device_internal/cuda.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/inductor/cpp_wrapper/device_internal/mps.h`](../../../../OSS/pytorch/torch/csrc/inductor/cpp_wrapper/device_internal/mps.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/inductor/cpp_wrapper/device_internal/xpu.h`](../../../../OSS/pytorch/torch/csrc/inductor/cpp_wrapper/device_internal/xpu.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/inductor/cpp_wrapper/lazy_triton_compile.h`](../../../../OSS/pytorch/torch/csrc/inductor/cpp_wrapper/lazy_triton_compile.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/inductor/cpp_wrapper/mps.h`](../../../../OSS/pytorch/torch/csrc/inductor/cpp_wrapper/mps.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/inductor/cpp_wrapper/mtia.h`](../../../../OSS/pytorch/torch/csrc/inductor/cpp_wrapper/mtia.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/inductor/cpp_wrapper/privateuse1.h`](../../../../OSS/pytorch/torch/csrc/inductor/cpp_wrapper/privateuse1.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/inductor/cpp_wrapper/xpu.h`](../../../../OSS/pytorch/torch/csrc/inductor/cpp_wrapper/xpu.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/inductor/inductor_ops.cpp`](../../../../OSS/pytorch/torch/csrc/inductor/inductor_ops.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/inductor/inductor_ops.h`](../../../../OSS/pytorch/torch/csrc/inductor/inductor_ops.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/inductor/inductor_ops_gpu.cpp`](../../../../OSS/pytorch/torch/csrc/inductor/inductor_ops_gpu.cpp) | C/C++ source/header; notable declarations: inductor_prims |
| [`torch/csrc/inductor/resize_storage_bytes.cpp`](../../../../OSS/pytorch/torch/csrc/inductor/resize_storage_bytes.cpp) | C/C++ source/header; notable declarations: inductor |
| [`torch/csrc/inductor/static_launcher/common.h`](../../../../OSS/pytorch/torch/csrc/inductor/static_launcher/common.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/inductor/static_launcher/cuda.cpp`](../../../../OSS/pytorch/torch/csrc/inductor/static_launcher/cuda.cpp) | C/C++ source/header; notable declarations: FastCudaLauncherObject |
| [`torch/csrc/inductor/static_launcher/cuda.h`](../../../../OSS/pytorch/torch/csrc/inductor/static_launcher/cuda.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/inductor/static_launcher/xpu.cpp`](../../../../OSS/pytorch/torch/csrc/inductor/static_launcher/xpu.cpp) | C/C++ source/header; notable declarations: LoadedKernel, ZeModuleDeleter, ZeKernelDeleter, FastXpuLauncherObject |
| [`torch/csrc/inductor/static_launcher/xpu.h`](../../../../OSS/pytorch/torch/csrc/inductor/static_launcher/xpu.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/instruction_counter/Module.cpp`](../../../../OSS/pytorch/torch/csrc/instruction_counter/Module.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/instruction_counter/Module.h`](../../../../OSS/pytorch/torch/csrc/instruction_counter/Module.h) | C/C++ source/header; follow included declarations and callers |

</details>

<!-- OSS_CURRICULUM_BACKLINKS:v1 -->
## Curriculum connections

These readings connect the implementation in this component to its theory and practice. Use the source line in each reading to follow the same behavior back into code.

### Original readings and projects
- [Module 10 — Autograd Engine and Gradient Modes](../../../originals/pytorch-systems-and-deployment-curriculum/modules/10-autograd-engine-and-gradient-modes.md)

### Combined weekly plans
- [Week 04: Autograd, RAII and the first case study](../../../weeks/week-04.md)
- [Week 12: Buffer 1 — repair fundamentals and assess the first quarter](../../../weeks/week-12.md)
- [Week 16: Guards, functionalization and compiler debugging](../../../weeks/week-16.md)
- [Week 39: Final assessment and the next specialization](../../../weeks/week-39.md)
