# Component 093: torch/csrc / lazy, monitor, mps, mtia, more

> **Pinned snapshot:** [`ec57b6910b07`](https://github.com/pytorch/pytorch/tree/ec57b6910b07c180a33fc6ad614effe5e9772ffd) · **Assigned tracked files:** 109 · **Common types:** `.h` 57, `.cpp` 48, `.md` 3, `.py` 1

## Responsibility and collaboration

The torch tree contains Python APIs, compiler/export/distributed systems and C++ bindings. Public behavior typically crosses into ATen/c10; matching tests and docs define compatibility expectations.

**Exact scope:** `torch/csrc/lazy`, `torch/csrc/lazy/backend`, `torch/csrc/lazy/core`, `torch/csrc/lazy/core/internal_ops`, `torch/csrc/lazy/core/ops`, `torch/csrc/lazy/generated`, `torch/csrc/lazy/python`, `torch/csrc/lazy/ts_backend`, `torch/csrc/lazy/ts_backend/ops`, `torch/csrc/monitor`, `torch/csrc/mps`, `torch/csrc/mtia`, `torch/csrc/mtia/profiler`, `torch/csrc/multiprocessing`, `torch/csrc/onnx`. Each path in the ledger is assigned to this guide exactly once.



## Subsystem flow and neighboring code

**Native binding and C++ runtime flow:** Trace the Python/native boundary from module or pybind registration through argument conversion, GIL/error handling and native state to ATen/c10 operations. Ownership, refcount/lifetime, exception translation, stream/device state and registration order are observable API behavior. For autograd, follow generated/manual nodes into the engine and gradient accumulation; for compiler/export paths, keep graph capture/serialization boundaries distinct from eager execution. Pair native code with Python-facing tests.

**Scope-specific walk:** Lazy backend code represents operations and device/data state before backend execution. Trace backend interfaces and device/shape metadata into IR/op construction, lowering and execution; compare eager semantics and backend tests. Do not confuse lazy graph construction with an eagerly launched ATen kernel.

Use the exact-scope list and role hints below to map its owned files; confirm call edges in the source because directory co-location alone does not establish a runtime dependency. Neighboring routes: [083](../components/083-torch-direct-files-c-c-flatbuffer-awaits-more.md), [091](../components/091-torch-csrc-autograd-cpu-cuda-dynamo-more.md), [092](../components/092-torch-csrc-direct-files-acc-api.md), [094](../components/094-torch-csrc-profiler-stable-tensor.md), [095](../components/095-torch-csrc-utils-xpu.md), [036](../components/036-test-cpython-custom-backend-custom-operator-distributions.md), [037](../components/037-test-direct-files-ao-autograd-backends-more.md), [034](../components/034-test-cpp.md) and the matching phase in [repo traversal Phase 7](../README.md#phase-7). These links connect the scope to the generator/runtime/test boundaries; they are not inferred ownership claims.



**Line anchors to open first:**

- [`torch/csrc/onnx/init.h` — initONNXBindings()](<../../../../OSS/pytorch/torch/csrc/onnx/init.h#L7>) · [pinned upstream](https://github.com/pytorch/pytorch/blob/ec57b6910b07c180a33fc6ad614effe5e9772ffd/torch/csrc/onnx/init.h#L7)
- [`torch/csrc/lazy/test_mnist.py` — class Net](<../../../../OSS/pytorch/torch/csrc/lazy/test_mnist.py#L20>) · [pinned upstream](https://github.com/pytorch/pytorch/blob/ec57b6910b07c180a33fc6ad614effe5e9772ffd/torch/csrc/lazy/test_mnist.py#L20)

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
| [`torch/csrc/lazy/backend/backend_data.h`](../../../../OSS/pytorch/torch/csrc/lazy/backend/backend_data.h) | C/C++ source/header; notable declarations: TORCH_API, Info |
| [`torch/csrc/lazy/backend/backend_device.cpp`](../../../../OSS/pytorch/torch/csrc/lazy/backend/backend_device.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/lazy/backend/backend_device.h`](../../../../OSS/pytorch/torch/csrc/lazy/backend/backend_device.h) | C/C++ source/header; notable declarations: Device, TORCH_API |
| [`torch/csrc/lazy/backend/backend_interface.cpp`](../../../../OSS/pytorch/torch/csrc/lazy/backend/backend_interface.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/lazy/backend/backend_interface.h`](../../../../OSS/pytorch/torch/csrc/lazy/backend/backend_interface.h) | C/C++ source/header; notable declarations: IrBuilder, TORCH_API |
| [`torch/csrc/lazy/backend/lowering_context.cpp`](../../../../OSS/pytorch/torch/csrc/lazy/backend/lowering_context.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/lazy/backend/lowering_context.h`](../../../../OSS/pytorch/torch/csrc/lazy/backend/lowering_context.h) | C/C++ source/header; notable declarations: TORCH_API |
| [`torch/csrc/lazy/core/cache.h`](../../../../OSS/pytorch/torch/csrc/lazy/core/cache.h) | C/C++ source/header; notable declarations: Cache, Hasher, Equaler |
| [`torch/csrc/lazy/core/config.cpp`](../../../../OSS/pytorch/torch/csrc/lazy/core/config.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/lazy/core/config.h`](../../../../OSS/pytorch/torch/csrc/lazy/core/config.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/lazy/core/debug_util.cpp`](../../../../OSS/pytorch/torch/csrc/lazy/core/debug_util.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/lazy/core/debug_util.h`](../../../../OSS/pytorch/torch/csrc/lazy/core/debug_util.h) | C/C++ source/header; notable declarations: TORCH_API, GraphFormat |
| [`torch/csrc/lazy/core/dynamic_ir.h`](../../../../OSS/pytorch/torch/csrc/lazy/core/dynamic_ir.h) | C/C++ source/header; notable declarations: TORCH_API |
| [`torch/csrc/lazy/core/hash.cpp`](../../../../OSS/pytorch/torch/csrc/lazy/core/hash.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/lazy/core/hash.h`](../../../../OSS/pytorch/torch/csrc/lazy/core/hash.h) | C/C++ source/header; notable declarations: TORCH_API, HashReducer |
| [`torch/csrc/lazy/core/helpers.cpp`](../../../../OSS/pytorch/torch/csrc/lazy/core/helpers.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/lazy/core/helpers.h`](../../../../OSS/pytorch/torch/csrc/lazy/core/helpers.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/lazy/core/internal_ops/ltc_ops.h`](../../../../OSS/pytorch/torch/csrc/lazy/core/internal_ops/ltc_ops.h) | C/C++ source/header; notable declarations: TORCH_API |
| [`torch/csrc/lazy/core/ir.cpp`](../../../../OSS/pytorch/torch/csrc/lazy/core/ir.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/lazy/core/ir.h`](../../../../OSS/pytorch/torch/csrc/lazy/core/ir.h) | C/C++ source/header; notable declarations: Node, Output, Value, TORCH_API, Hasher |
| [`torch/csrc/lazy/core/ir_builder.h`](../../../../OSS/pytorch/torch/csrc/lazy/core/ir_builder.h) | C/C++ source/header; notable declarations: IrBuilder |
| [`torch/csrc/lazy/core/ir_dump_util.cpp`](../../../../OSS/pytorch/torch/csrc/lazy/core/ir_dump_util.cpp) | C/C++ source/header; notable declarations: AttrTag |
| [`torch/csrc/lazy/core/ir_dump_util.h`](../../../../OSS/pytorch/torch/csrc/lazy/core/ir_dump_util.h) | C/C++ source/header; notable declarations: BackendDevice, TORCH_API |
| [`torch/csrc/lazy/core/ir_metadata.cpp`](../../../../OSS/pytorch/torch/csrc/lazy/core/ir_metadata.cpp) | C/C++ source/header; notable declarations: ScopeEntry, ScopeContext |
| [`torch/csrc/lazy/core/ir_metadata.h`](../../../../OSS/pytorch/torch/csrc/lazy/core/ir_metadata.h) | C/C++ source/header; notable declarations: SourceLocation, TORCH_API |
| [`torch/csrc/lazy/core/ir_util.cpp`](../../../../OSS/pytorch/torch/csrc/lazy/core/ir_util.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/lazy/core/ir_util.h`](../../../../OSS/pytorch/torch/csrc/lazy/core/ir_util.h) | C/C++ source/header; notable declarations: TORCH_API, EmitStatus |
| [`torch/csrc/lazy/core/lazy_graph_executor.cpp`](../../../../OSS/pytorch/torch/csrc/lazy/core/lazy_graph_executor.cpp) | C/C++ source/header; notable declarations: TlsData |
| [`torch/csrc/lazy/core/lazy_graph_executor.h`](../../../../OSS/pytorch/torch/csrc/lazy/core/lazy_graph_executor.h) | C/C++ source/header; notable declarations: TORCH_API, DeviceDataInfo, CachedComputation, SyncTensorsConfig, SyncTensorCollection, PostOrderData, DeviceLocker, DeviceLockerArena |
| [`torch/csrc/lazy/core/metrics.cpp`](../../../../OSS/pytorch/torch/csrc/lazy/core/metrics.cpp) | C/C++ source/header; notable declarations: TimePart |
| [`torch/csrc/lazy/core/metrics.h`](../../../../OSS/pytorch/torch/csrc/lazy/core/metrics.h) | C/C++ source/header; notable declarations: TORCH_API |
| [`torch/csrc/lazy/core/multi_wait.cpp`](../../../../OSS/pytorch/torch/csrc/lazy/core/multi_wait.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/lazy/core/multi_wait.h`](../../../../OSS/pytorch/torch/csrc/lazy/core/multi_wait.h) | C/C++ source/header; notable declarations: TORCH_API |
| [`torch/csrc/lazy/core/ops/arithmetic_ir_ops.cpp`](../../../../OSS/pytorch/torch/csrc/lazy/core/ops/arithmetic_ir_ops.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/lazy/core/ops/arithmetic_ir_ops.h`](../../../../OSS/pytorch/torch/csrc/lazy/core/ops/arithmetic_ir_ops.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/lazy/core/ops/utils.cpp`](../../../../OSS/pytorch/torch/csrc/lazy/core/ops/utils.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/lazy/core/ops/utils.h`](../../../../OSS/pytorch/torch/csrc/lazy/core/ops/utils.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/lazy/core/permutation_util.cpp`](../../../../OSS/pytorch/torch/csrc/lazy/core/permutation_util.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/lazy/core/permutation_util.h`](../../../../OSS/pytorch/torch/csrc/lazy/core/permutation_util.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/lazy/core/shape.cpp`](../../../../OSS/pytorch/torch/csrc/lazy/core/shape.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/lazy/core/shape.h`](../../../../OSS/pytorch/torch/csrc/lazy/core/shape.h) | C/C++ source/header; notable declarations: TORCH_API |
| [`torch/csrc/lazy/core/shape_inference.cpp`](../../../../OSS/pytorch/torch/csrc/lazy/core/shape_inference.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/lazy/core/shape_inference.h`](../../../../OSS/pytorch/torch/csrc/lazy/core/shape_inference.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/lazy/core/tensor.cpp`](../../../../OSS/pytorch/torch/csrc/lazy/core/tensor.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/lazy/core/tensor.h`](../../../../OSS/pytorch/torch/csrc/lazy/core/tensor.h) | C/C++ source/header; notable declarations: TORCH_API, LazyTensor, Data |
| [`torch/csrc/lazy/core/tensor_impl.cpp`](../../../../OSS/pytorch/torch/csrc/lazy/core/tensor_impl.cpp) | C/C++ source/header; notable declarations: LTCGuardImpl |
| [`torch/csrc/lazy/core/tensor_impl.h`](../../../../OSS/pytorch/torch/csrc/lazy/core/tensor_impl.h) | C/C++ source/header; notable declarations: TORCH_API |
| [`torch/csrc/lazy/core/tensor_util.cpp`](../../../../OSS/pytorch/torch/csrc/lazy/core/tensor_util.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/lazy/core/tensor_util.h`](../../../../OSS/pytorch/torch/csrc/lazy/core/tensor_util.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/lazy/core/thread_pool.cpp`](../../../../OSS/pytorch/torch/csrc/lazy/core/thread_pool.cpp) | C/C++ source/header; notable declarations: ThreadPool, Completion |
| [`torch/csrc/lazy/core/thread_pool.h`](../../../../OSS/pytorch/torch/csrc/lazy/core/thread_pool.h) | C/C++ source/header; notable declarations: TORCH_API, Data |
| [`torch/csrc/lazy/core/trie.cpp`](../../../../OSS/pytorch/torch/csrc/lazy/core/trie.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/lazy/core/trie.h`](../../../../OSS/pytorch/torch/csrc/lazy/core/trie.h) | C/C++ source/header; notable declarations: TORCH_API |
| [`torch/csrc/lazy/core/unique.h`](../../../../OSS/pytorch/torch/csrc/lazy/core/unique.h) | C/C++ source/header; notable declarations: Unique |
| [`torch/csrc/lazy/core/util.h`](../../../../OSS/pytorch/torch/csrc/lazy/core/util.h) | C/C++ source/header; notable declarations: Cleanup, MaybeRef |
| [`torch/csrc/lazy/generated/README.md`](../../../../OSS/pytorch/torch/csrc/lazy/generated/README.md) | Documentation; opening: This folder contains generated sources for the lazy torchscript backend. |
| [`torch/csrc/lazy/python/README.md`](../../../../OSS/pytorch/torch/csrc/lazy/python/README.md) | Documentation: Lazy Tensor Python Code; opening: Lazy Tensor Core is part of libtorch, which can not depend on python. |
| [`torch/csrc/lazy/python/init.cpp`](../../../../OSS/pytorch/torch/csrc/lazy/python/init.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/lazy/python/init.h`](../../../../OSS/pytorch/torch/csrc/lazy/python/init.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/lazy/python/python_util.cpp`](../../../../OSS/pytorch/torch/csrc/lazy/python/python_util.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/lazy/python/python_util.h`](../../../../OSS/pytorch/torch/csrc/lazy/python/python_util.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/lazy/test_mnist.py`](../../../../OSS/pytorch/torch/csrc/lazy/test_mnist.py) | Python module; top-level: Net, train |
| [`torch/csrc/lazy/ts_backend/config.cpp`](../../../../OSS/pytorch/torch/csrc/lazy/ts_backend/config.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/lazy/ts_backend/config.h`](../../../../OSS/pytorch/torch/csrc/lazy/ts_backend/config.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/lazy/ts_backend/dynamic_ir.cpp`](../../../../OSS/pytorch/torch/csrc/lazy/ts_backend/dynamic_ir.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/lazy/ts_backend/dynamic_ir.h`](../../../../OSS/pytorch/torch/csrc/lazy/ts_backend/dynamic_ir.h) | C/C++ source/header; notable declarations: TORCH_API |
| [`torch/csrc/lazy/ts_backend/ir_builder.h`](../../../../OSS/pytorch/torch/csrc/lazy/ts_backend/ir_builder.h) | C/C++ source/header; notable declarations: TorchScriptIrBuilder |
| [`torch/csrc/lazy/ts_backend/ops/device_data.cpp`](../../../../OSS/pytorch/torch/csrc/lazy/ts_backend/ops/device_data.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/lazy/ts_backend/ops/device_data.h`](../../../../OSS/pytorch/torch/csrc/lazy/ts_backend/ops/device_data.h) | C/C++ source/header; notable declarations: TORCH_API |
| [`torch/csrc/lazy/ts_backend/ops/generic.cpp`](../../../../OSS/pytorch/torch/csrc/lazy/ts_backend/ops/generic.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/lazy/ts_backend/ops/generic.h`](../../../../OSS/pytorch/torch/csrc/lazy/ts_backend/ops/generic.h) | C/C++ source/header; notable declarations: TORCH_API |
| [`torch/csrc/lazy/ts_backend/ops/to_copy.h`](../../../../OSS/pytorch/torch/csrc/lazy/ts_backend/ops/to_copy.h) | C/C++ source/header; notable declarations: ToCopy |
| [`torch/csrc/lazy/ts_backend/tensor_aten_ops.cpp`](../../../../OSS/pytorch/torch/csrc/lazy/ts_backend/tensor_aten_ops.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/lazy/ts_backend/tensor_aten_ops.h`](../../../../OSS/pytorch/torch/csrc/lazy/ts_backend/tensor_aten_ops.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/lazy/ts_backend/ts_autograd_functions.cpp`](../../../../OSS/pytorch/torch/csrc/lazy/ts_backend/ts_autograd_functions.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/lazy/ts_backend/ts_autograd_functions.h`](../../../../OSS/pytorch/torch/csrc/lazy/ts_backend/ts_autograd_functions.h) | C/C++ source/header; notable declarations: MaxPool3dAutogradFunctionTS |
| [`torch/csrc/lazy/ts_backend/ts_backend_impl.cpp`](../../../../OSS/pytorch/torch/csrc/lazy/ts_backend/ts_backend_impl.cpp) | C/C++ source/header; notable declarations: TSBackendDeviceType, TSBackendImpl |
| [`torch/csrc/lazy/ts_backend/ts_backend_impl.h`](../../../../OSS/pytorch/torch/csrc/lazy/ts_backend/ts_backend_impl.h) | C/C++ source/header; notable declarations: TORCH_API |
| [`torch/csrc/lazy/ts_backend/ts_eager_fallback.cpp`](../../../../OSS/pytorch/torch/csrc/lazy/ts_backend/ts_eager_fallback.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/lazy/ts_backend/ts_eager_fallback.h`](../../../../OSS/pytorch/torch/csrc/lazy/ts_backend/ts_eager_fallback.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/lazy/ts_backend/ts_lowering_context.cpp`](../../../../OSS/pytorch/torch/csrc/lazy/ts_backend/ts_lowering_context.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/lazy/ts_backend/ts_lowering_context.h`](../../../../OSS/pytorch/torch/csrc/lazy/ts_backend/ts_lowering_context.h) | C/C++ source/header; notable declarations: TORCH_API, Parameter |
| [`torch/csrc/lazy/ts_backend/ts_native_functions.cpp`](../../../../OSS/pytorch/torch/csrc/lazy/ts_backend/ts_native_functions.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/lazy/ts_backend/ts_node.cpp`](../../../../OSS/pytorch/torch/csrc/lazy/ts_backend/ts_node.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/lazy/ts_backend/ts_node.h`](../../../../OSS/pytorch/torch/csrc/lazy/ts_backend/ts_node.h) | C/C++ source/header; notable declarations: TORCH_API |
| [`torch/csrc/lazy/ts_backend/ts_node_lowering.cpp`](../../../../OSS/pytorch/torch/csrc/lazy/ts_backend/ts_node_lowering.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/lazy/ts_backend/ts_node_lowering.h`](../../../../OSS/pytorch/torch/csrc/lazy/ts_backend/ts_node_lowering.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/lazy/tutorial.md`](../../../../OSS/pytorch/torch/csrc/lazy/tutorial.md) | Documentation: Lazy Tensor Tutorial; Introduction; let's check that the results match with eager; graph(%t : Tensor,; opening: Lazy Tensor is a brand-new tracing system in PyTorch. It includes a safety guarante… |
| [`torch/csrc/monitor/counters.cpp`](../../../../OSS/pytorch/torch/csrc/monitor/counters.cpp) | C/C++ source/header; notable declarations: Stats |
| [`torch/csrc/monitor/counters.h`](../../../../OSS/pytorch/torch/csrc/monitor/counters.h) | C/C++ source/header; notable declarations: C10_API_ENUM, TORCH_API, Stat, Values |
| [`torch/csrc/monitor/events.cpp`](../../../../OSS/pytorch/torch/csrc/monitor/events.cpp) | C/C++ source/header; notable declarations: EventHandlers |
| [`torch/csrc/monitor/events.h`](../../../../OSS/pytorch/torch/csrc/monitor/events.h) | C/C++ source/header; notable declarations: TORCH_API |
| [`torch/csrc/monitor/python_init.cpp`](../../../../OSS/pytorch/torch/csrc/monitor/python_init.cpp) | C/C++ source/header; notable declarations: type_caster, PythonEventHandler, WaitCounterTracker |
| [`torch/csrc/monitor/python_init.h`](../../../../OSS/pytorch/torch/csrc/monitor/python_init.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/mps/Module.cpp`](../../../../OSS/pytorch/torch/csrc/mps/Module.cpp) | C/C++ source/header; notable declarations: OptionalArgCaster |
| [`torch/csrc/mps/Module.h`](../../../../OSS/pytorch/torch/csrc/mps/Module.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/mps/Stream.cpp`](../../../../OSS/pytorch/torch/csrc/mps/Stream.cpp) | C/C++ source/header; notable declarations: Context |
| [`torch/csrc/mps/Stream.h`](../../../../OSS/pytorch/torch/csrc/mps/Stream.h) | C/C++ source/header; notable declarations: MPSStream, THPMPSStream |
| [`torch/csrc/mps/shim_common.cpp`](../../../../OSS/pytorch/torch/csrc/mps/shim_common.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/mtia/Module.cpp`](../../../../OSS/pytorch/torch/csrc/mtia/Module.cpp) | C/C++ source/header; notable declarations: _MTIAGraph |
| [`torch/csrc/mtia/Module.h`](../../../../OSS/pytorch/torch/csrc/mtia/Module.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/mtia/profiler/MTIAMemoryProfiler.cpp`](../../../../OSS/pytorch/torch/csrc/mtia/profiler/MTIAMemoryProfiler.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/mtia/profiler/MTIAMemoryProfiler.h`](../../../../OSS/pytorch/torch/csrc/mtia/profiler/MTIAMemoryProfiler.h) | C/C++ source/header; notable declarations: MTIAMemoryProfiler |
| [`torch/csrc/multiprocessing/init.cpp`](../../../../OSS/pytorch/torch/csrc/multiprocessing/init.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/multiprocessing/init.h`](../../../../OSS/pytorch/torch/csrc/multiprocessing/init.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/onnx/back_compat.h`](../../../../OSS/pytorch/torch/csrc/onnx/back_compat.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/onnx/init.cpp`](../../../../OSS/pytorch/torch/csrc/onnx/init.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/onnx/init.h`](../../../../OSS/pytorch/torch/csrc/onnx/init.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/onnx/onnx.h`](../../../../OSS/pytorch/torch/csrc/onnx/onnx.h) | C/C++ source/header; notable declarations: OperatorExportTypes, TrainingMode |

</details>
