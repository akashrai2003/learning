# Component 092: torch/csrc / direct files, acc, api

> **Pinned snapshot:** [`ec57b6910b07`](https://github.com/pytorch/pytorch/tree/ec57b6910b07c180a33fc6ad614effe5e9772ffd) · **Assigned tracked files:** 296 · **Common types:** `.h` 197, `.cpp` 96, `.c` 2, `.md` 1

## Responsibility and collaboration

The torch tree contains Python APIs, compiler/export/distributed systems and C++ bindings. Public behavior typically crosses into ATen/c10; matching tests and docs define compatibility expectations.

**Exact scope:** `torch/csrc`, `torch/csrc/acc`, `torch/csrc/api/include/torch`, `torch/csrc/api/include/torch/data`, `torch/csrc/api/include/torch/data/dataloader`, `torch/csrc/api/include/torch/data/datasets`, `torch/csrc/api/include/torch/data/detail`, `torch/csrc/api/include/torch/data/samplers`, `torch/csrc/api/include/torch/data/transforms`, `torch/csrc/api/include/torch/detail`, `torch/csrc/api/include/torch/nativert`, `torch/csrc/api/include/torch/nn`, `torch/csrc/api/include/torch/nn/functional`, `torch/csrc/api/include/torch/nn/modules`, `torch/csrc/api/include/torch/nn/modules/container`, `torch/csrc/api/include/torch/nn/options`; further path groups are listed below. Each path in the ledger is assigned to this guide exactly once.



## Subsystem flow and neighboring code

**Native binding and C++ runtime flow:** Trace the Python/native boundary from module or pybind registration through argument conversion, GIL/error handling and native state to ATen/c10 operations. Ownership, refcount/lifetime, exception translation, stream/device state and registration order are observable API behavior. For autograd, follow generated/manual nodes into the engine and gradient accumulation; for compiler/export paths, keep graph capture/serialization boundaries distinct from eager execution. Pair native code with Python-facing tests.

**Scope-specific walk:** This shard includes core `torch/csrc` binding code and the C++ frontend API. Follow module initialization and pybind registration into Tensor/Module/DataLoader C++ APIs, then through GIL/error/refcount rules to ATen; compile/run tests in components 034–036 verify header/link/runtime contracts.

Use the exact-scope list and role hints below to map its owned files; confirm call edges in the source because directory co-location alone does not establish a runtime dependency. Neighboring routes: [083](../components/083-torch-direct-files-c-c-flatbuffer-awaits-more.md), [091](../components/091-torch-csrc-autograd-cpu-cuda-dynamo-more.md), [093](../components/093-torch-csrc-lazy-monitor-mps-mtia-more.md), [094](../components/094-torch-csrc-profiler-stable-tensor.md), [095](../components/095-torch-csrc-utils-xpu.md), [036](../components/036-test-cpython-custom-backend-custom-operator-distributions.md), [037](../components/037-test-direct-files-ao-autograd-backends-more.md), [034](../components/034-test-cpp.md) and the matching phase in [repo traversal Phase 1](../README.md#phase-1). These links connect the scope to the generator/runtime/test boundaries; they are not inferred ownership claims.



**Line anchors to open first:**

- [`torch/csrc/itt.h` — initIttBindings()](<../../../../OSS/pytorch/torch/csrc/itt.h#L6>) · [pinned upstream](https://github.com/pytorch/pytorch/blob/ec57b6910b07c180a33fc6ad614effe5e9772ffd/torch/csrc/itt.h#L6)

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
| [`torch/csrc/CudaIPCTypes.cpp`](../../../../OSS/pytorch/torch/csrc/CudaIPCTypes.cpp) | C/C++ source/header; notable declarations: CudaIPCGlobalEntities |
| [`torch/csrc/CudaIPCTypes.h`](../../../../OSS/pytorch/torch/csrc/CudaIPCTypes.h) | C/C++ source/header; notable declarations: CudaIPCReceivedData, CudaIPCSentData, CudaIPCSentDataLimbo, CudaIPCRefCountersFile, CudaIPCCollectCallback |
| [`torch/csrc/DataLoader.cpp`](../../../../OSS/pytorch/torch/csrc/DataLoader.cpp) | C/C++ source/header; notable declarations: sigaction |
| [`torch/csrc/DataLoader.h`](../../../../OSS/pytorch/torch/csrc/DataLoader.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/Device.cpp`](../../../../OSS/pytorch/torch/csrc/Device.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/Device.h`](../../../../OSS/pytorch/torch/csrc/Device.h) | C/C++ source/header; notable declarations: TORCH_PYTHON_API |
| [`torch/csrc/DeviceAccelerator.cpp`](../../../../OSS/pytorch/torch/csrc/DeviceAccelerator.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/DeviceAccelerator.h`](../../../../OSS/pytorch/torch/csrc/DeviceAccelerator.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/Dtype.cpp`](../../../../OSS/pytorch/torch/csrc/Dtype.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/Dtype.h`](../../../../OSS/pytorch/torch/csrc/Dtype.h) | C/C++ source/header; notable declarations: TORCH_PYTHON_API |
| [`torch/csrc/DynamicTypes.cpp`](../../../../OSS/pytorch/torch/csrc/DynamicTypes.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/DynamicTypes.h`](../../../../OSS/pytorch/torch/csrc/DynamicTypes.h) | C/C++ source/header; notable declarations: THPDtype, THPLayout, Storage |
| [`torch/csrc/Event.cpp`](../../../../OSS/pytorch/torch/csrc/Event.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/Event.h`](../../../../OSS/pytorch/torch/csrc/Event.h) | C/C++ source/header; notable declarations: TORCH_PYTHON_API |
| [`torch/csrc/Exceptions.cpp`](../../../../OSS/pytorch/torch/csrc/Exceptions.cpp) | C/C++ source/header; notable declarations: Visitor |
| [`torch/csrc/Exceptions.h`](../../../../OSS/pytorch/torch/csrc/Exceptions.h) | C/C++ source/header; notable declarations: python_error, PyTorchError, TypeError, AttributeError, PyWarningHandler, InternalHandler, noop_gil_scoped_release |
| [`torch/csrc/Export.h`](../../../../OSS/pytorch/torch/csrc/Export.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/FakeFallbackKernel.cpp`](../../../../OSS/pytorch/torch/csrc/FakeFallbackKernel.cpp) | C/C++ source/header; notable declarations: UnsetFakeTensorModeGuard, FakeTensorConversion, _ |
| [`torch/csrc/FakeTensorMode.cpp`](../../../../OSS/pytorch/torch/csrc/FakeTensorMode.cpp) | C/C++ source/header; notable declarations: PyCppFakeTensorMode |
| [`torch/csrc/FakeTensorMode.h`](../../../../OSS/pytorch/torch/csrc/FakeTensorMode.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/Generator.cpp`](../../../../OSS/pytorch/torch/csrc/Generator.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/Generator.h`](../../../../OSS/pytorch/torch/csrc/Generator.h) | C/C++ source/header; notable declarations: THPGenerator |
| [`torch/csrc/Layout.cpp`](../../../../OSS/pytorch/torch/csrc/Layout.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/Layout.h`](../../../../OSS/pytorch/torch/csrc/Layout.h) | C/C++ source/header; notable declarations: THPLayout |
| [`torch/csrc/MemoryFormat.cpp`](../../../../OSS/pytorch/torch/csrc/MemoryFormat.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/MemoryFormat.h`](../../../../OSS/pytorch/torch/csrc/MemoryFormat.h) | C/C++ source/header; notable declarations: THPMemoryFormat |
| [`torch/csrc/Module.cpp`](../../../../OSS/pytorch/torch/csrc/Module.cpp) | C/C++ source/header; notable declarations: Foo, Baz, TorchDLPackExchangeAPI, TorchConstDLPackExchangeAPI, TorchModuleState, WeakTensorRef, call_duplicate_guard |
| [`torch/csrc/Module.h`](../../../../OSS/pytorch/torch/csrc/Module.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/PyInterpreter.cpp`](../../../../OSS/pytorch/torch/csrc/PyInterpreter.cpp) | C/C++ source/header; notable declarations: ConcretePyInterpreterVTable, PyInterpreterHolder |
| [`torch/csrc/PyInterpreter.h`](../../../../OSS/pytorch/torch/csrc/PyInterpreter.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/PyInterpreterHooks.cpp`](../../../../OSS/pytorch/torch/csrc/PyInterpreterHooks.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/PyInterpreterHooks.h`](../../../../OSS/pytorch/torch/csrc/PyInterpreterHooks.h) | C/C++ source/header; notable declarations: PyInterpreterHooks |
| [`torch/csrc/PyObjectConversion.cpp`](../../../../OSS/pytorch/torch/csrc/PyObjectConversion.cpp) | C/C++ source/header; notable declarations: NoopPyObjectConversion |
| [`torch/csrc/PyObjectConversion.h`](../../../../OSS/pytorch/torch/csrc/PyObjectConversion.h) | C/C++ source/header; notable declarations: TORCH_API |
| [`torch/csrc/PyObjectConversionPythonImpl.cpp`](../../../../OSS/pytorch/torch/csrc/PyObjectConversionPythonImpl.cpp) | C/C++ source/header; notable declarations: ConcretePyObjectConversion, RegisterPyObjectConversion |
| [`torch/csrc/QScheme.cpp`](../../../../OSS/pytorch/torch/csrc/QScheme.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/QScheme.h`](../../../../OSS/pytorch/torch/csrc/QScheme.h) | C/C++ source/header; notable declarations: THPQScheme |
| [`torch/csrc/README.md`](../../../../OSS/pytorch/torch/csrc/README.md) | Documentation: csrc; Notes; Note [Storage is not nullptr]; Files; opening: The csrc directory contains all of the code concerned with integration with Python. This is in contrast to lib, which co… |
| [`torch/csrc/Size.cpp`](../../../../OSS/pytorch/torch/csrc/Size.cpp) | C/C++ source/header; notable declarations: THPSize |
| [`torch/csrc/Size.h`](../../../../OSS/pytorch/torch/csrc/Size.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/Storage.cpp`](../../../../OSS/pytorch/torch/csrc/Storage.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/Storage.h`](../../../../OSS/pytorch/torch/csrc/Storage.h) | C/C++ source/header; notable declarations: THPStorage |
| [`torch/csrc/StorageMethods.cpp`](../../../../OSS/pytorch/torch/csrc/StorageMethods.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/StorageMethods.h`](../../../../OSS/pytorch/torch/csrc/StorageMethods.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/StorageSharing.cpp`](../../../../OSS/pytorch/torch/csrc/StorageSharing.cpp) | C/C++ source/header; notable declarations: IpcDeleterContext |
| [`torch/csrc/StorageSharing.h`](../../../../OSS/pytorch/torch/csrc/StorageSharing.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/Stream.cpp`](../../../../OSS/pytorch/torch/csrc/Stream.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/Stream.h`](../../../../OSS/pytorch/torch/csrc/Stream.h) | C/C++ source/header; notable declarations: TORCH_PYTHON_API |
| [`torch/csrc/THConcat.h`](../../../../OSS/pytorch/torch/csrc/THConcat.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/THP.h`](../../../../OSS/pytorch/torch/csrc/THP.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/TensorIterator.cpp`](../../../../OSS/pytorch/torch/csrc/TensorIterator.cpp) | C/C++ source/header; notable declarations: PySpec |
| [`torch/csrc/TensorIterator.h`](../../../../OSS/pytorch/torch/csrc/TensorIterator.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/TypeInfo.cpp`](../../../../OSS/pytorch/torch/csrc/TypeInfo.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/TypeInfo.h`](../../../../OSS/pytorch/torch/csrc/TypeInfo.h) | C/C++ source/header; notable declarations: THPDTypeInfo, THPFInfo, THPIInfo |
| [`torch/csrc/Types.h`](../../../../OSS/pytorch/torch/csrc/Types.h) | C/C++ source/header; notable declarations: THPTypeInfo |
| [`torch/csrc/acc/Module.cpp`](../../../../OSS/pytorch/torch/csrc/acc/Module.cpp) | C/C++ source/header; notable declarations: PythonHooks, PythonDeviceGuard |
| [`torch/csrc/acc/Module.h`](../../../../OSS/pytorch/torch/csrc/acc/Module.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/api/include/torch/all.h`](../../../../OSS/pytorch/torch/csrc/api/include/torch/all.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/api/include/torch/arg.h`](../../../../OSS/pytorch/torch/csrc/api/include/torch/arg.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/api/include/torch/autograd.h`](../../../../OSS/pytorch/torch/csrc/api/include/torch/autograd.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/api/include/torch/cuda.h`](../../../../OSS/pytorch/torch/csrc/api/include/torch/cuda.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/api/include/torch/data.h`](../../../../OSS/pytorch/torch/csrc/api/include/torch/data.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/api/include/torch/data/dataloader.h`](../../../../OSS/pytorch/torch/csrc/api/include/torch/data/dataloader.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/api/include/torch/data/dataloader/base.h`](../../../../OSS/pytorch/torch/csrc/api/include/torch/data/dataloader/base.h) | C/C++ source/header; notable declarations: DataLoaderBase, Sequenced, QuitWorker, Job, Result |
| [`torch/csrc/api/include/torch/data/dataloader/stateful.h`](../../../../OSS/pytorch/torch/csrc/api/include/torch/data/dataloader/stateful.h) | C/C++ source/header; notable declarations: StatefulDataLoader |
| [`torch/csrc/api/include/torch/data/dataloader/stateless.h`](../../../../OSS/pytorch/torch/csrc/api/include/torch/data/dataloader/stateless.h) | C/C++ source/header; notable declarations: StatelessDataLoader |
| [`torch/csrc/api/include/torch/data/dataloader_options.h`](../../../../OSS/pytorch/torch/csrc/api/include/torch/data/dataloader_options.h) | C/C++ source/header; notable declarations: DataLoaderOptions, FullDataLoaderOptions |
| [`torch/csrc/api/include/torch/data/datasets.h`](../../../../OSS/pytorch/torch/csrc/api/include/torch/data/datasets.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/api/include/torch/data/datasets/base.h`](../../../../OSS/pytorch/torch/csrc/api/include/torch/data/datasets/base.h) | C/C++ source/header; notable declarations: MapDataset, is_optional, BatchDataset, Dataset |
| [`torch/csrc/api/include/torch/data/datasets/chunk.h`](../../../../OSS/pytorch/torch/csrc/api/include/torch/data/datasets/chunk.h) | C/C++ source/header; notable declarations: ChunkDataReader, BatchDataBuffer, UnwrappedBatchData, ChunkDatasetOptions, ChunkDataset |
| [`torch/csrc/api/include/torch/data/datasets/map.h`](../../../../OSS/pytorch/torch/csrc/api/include/torch/data/datasets/map.h) | C/C++ source/header; notable declarations: MapDataset |
| [`torch/csrc/api/include/torch/data/datasets/mnist.h`](../../../../OSS/pytorch/torch/csrc/api/include/torch/data/datasets/mnist.h) | C/C++ source/header; notable declarations: TORCH_API, Mode |
| [`torch/csrc/api/include/torch/data/datasets/shared.h`](../../../../OSS/pytorch/torch/csrc/api/include/torch/data/datasets/shared.h) | C/C++ source/header; notable declarations: SharedBatchDataset |
| [`torch/csrc/api/include/torch/data/datasets/stateful.h`](../../../../OSS/pytorch/torch/csrc/api/include/torch/data/datasets/stateful.h) | C/C++ source/header; notable declarations: OutputArchive, InputArchive, StatefulDataset |
| [`torch/csrc/api/include/torch/data/datasets/tensor.h`](../../../../OSS/pytorch/torch/csrc/api/include/torch/data/datasets/tensor.h) | C/C++ source/header; notable declarations: TensorDataset |
| [`torch/csrc/api/include/torch/data/detail/data_shuttle.h`](../../../../OSS/pytorch/torch/csrc/api/include/torch/data/detail/data_shuttle.h) | C/C++ source/header; notable declarations: DataShuttle |
| [`torch/csrc/api/include/torch/data/detail/queue.h`](../../../../OSS/pytorch/torch/csrc/api/include/torch/data/detail/queue.h) | C/C++ source/header; notable declarations: Queue |
| [`torch/csrc/api/include/torch/data/detail/sequencers.h`](../../../../OSS/pytorch/torch/csrc/api/include/torch/data/detail/sequencers.h) | C/C++ source/header; notable declarations: Sequencer, NoSequencer, OrderedSequencer |
| [`torch/csrc/api/include/torch/data/example.h`](../../../../OSS/pytorch/torch/csrc/api/include/torch/data/example.h) | C/C++ source/header; notable declarations: Example |
| [`torch/csrc/api/include/torch/data/iterator.h`](../../../../OSS/pytorch/torch/csrc/api/include/torch/data/iterator.h) | C/C++ source/header; notable declarations: ValidIterator, SentinelIterator, IteratorImpl, Iterator |
| [`torch/csrc/api/include/torch/data/samplers.h`](../../../../OSS/pytorch/torch/csrc/api/include/torch/data/samplers.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/api/include/torch/data/samplers/base.h`](../../../../OSS/pytorch/torch/csrc/api/include/torch/data/samplers/base.h) | C/C++ source/header; notable declarations: OutputArchive, InputArchive, Sampler |
| [`torch/csrc/api/include/torch/data/samplers/custom_batch_request.h`](../../../../OSS/pytorch/torch/csrc/api/include/torch/data/samplers/custom_batch_request.h) | C/C++ source/header; notable declarations: TORCH_API |
| [`torch/csrc/api/include/torch/data/samplers/distributed.h`](../../../../OSS/pytorch/torch/csrc/api/include/torch/data/samplers/distributed.h) | C/C++ source/header; notable declarations: OutputArchive, InputArchive, DistributedSampler, TORCH_API |
| [`torch/csrc/api/include/torch/data/samplers/random.h`](../../../../OSS/pytorch/torch/csrc/api/include/torch/data/samplers/random.h) | C/C++ source/header; notable declarations: OutputArchive, InputArchive, TORCH_API |
| [`torch/csrc/api/include/torch/data/samplers/sequential.h`](../../../../OSS/pytorch/torch/csrc/api/include/torch/data/samplers/sequential.h) | C/C++ source/header; notable declarations: OutputArchive, InputArchive, TORCH_API |
| [`torch/csrc/api/include/torch/data/samplers/serialize.h`](../../../../OSS/pytorch/torch/csrc/api/include/torch/data/samplers/serialize.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/api/include/torch/data/samplers/stream.h`](../../../../OSS/pytorch/torch/csrc/api/include/torch/data/samplers/stream.h) | C/C++ source/header; notable declarations: InputArchive, OutputArchive, TORCH_API |
| [`torch/csrc/api/include/torch/data/transforms.h`](../../../../OSS/pytorch/torch/csrc/api/include/torch/data/transforms.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/api/include/torch/data/transforms/base.h`](../../../../OSS/pytorch/torch/csrc/api/include/torch/data/transforms/base.h) | C/C++ source/header; notable declarations: BatchTransform, Transform |
| [`torch/csrc/api/include/torch/data/transforms/collate.h`](../../../../OSS/pytorch/torch/csrc/api/include/torch/data/transforms/collate.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/api/include/torch/data/transforms/lambda.h`](../../../../OSS/pytorch/torch/csrc/api/include/torch/data/transforms/lambda.h) | C/C++ source/header; notable declarations: BatchLambda, Lambda |
| [`torch/csrc/api/include/torch/data/transforms/stack.h`](../../../../OSS/pytorch/torch/csrc/api/include/torch/data/transforms/stack.h) | C/C++ source/header; notable declarations: Stack |
| [`torch/csrc/api/include/torch/data/transforms/tensor.h`](../../../../OSS/pytorch/torch/csrc/api/include/torch/data/transforms/tensor.h) | C/C++ source/header; notable declarations: TensorTransform, TensorLambda, Normalize |
| [`torch/csrc/api/include/torch/data/worker_exception.h`](../../../../OSS/pytorch/torch/csrc/api/include/torch/data/worker_exception.h) | C/C++ source/header; notable declarations: WorkerException |
| [`torch/csrc/api/include/torch/detail/TensorDataContainer.h`](../../../../OSS/pytorch/torch/csrc/api/include/torch/detail/TensorDataContainer.h) | C/C++ source/header; notable declarations: TensorDataContainerType, TensorDataContainer |
| [`torch/csrc/api/include/torch/detail/static.h`](../../../../OSS/pytorch/torch/csrc/api/include/torch/detail/static.h) | C/C++ source/header; notable declarations: Module, has_forward |
| [`torch/csrc/api/include/torch/enum.h`](../../../../OSS/pytorch/torch/csrc/api/include/torch/enum.h) | C/C++ source/header; notable declarations: k, _compute_enum_name |
| [`torch/csrc/api/include/torch/expanding_array.h`](../../../../OSS/pytorch/torch/csrc/api/include/torch/expanding_array.h) | C/C++ source/header; notable declarations: ExpandingArray, ExpandingArrayWithOptionalElem |
| [`torch/csrc/api/include/torch/fft.h`](../../../../OSS/pytorch/torch/csrc/api/include/torch/fft.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/api/include/torch/imethod.h`](../../../../OSS/pytorch/torch/csrc/api/include/torch/imethod.h) | C/C++ source/header; notable declarations: TORCH_API |
| [`torch/csrc/api/include/torch/jit.h`](../../../../OSS/pytorch/torch/csrc/api/include/torch/jit.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/api/include/torch/mps.h`](../../../../OSS/pytorch/torch/csrc/api/include/torch/mps.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/api/include/torch/nativert/ModelRunnerHandle.h`](../../../../OSS/pytorch/torch/csrc/api/include/torch/nativert/ModelRunnerHandle.h) | C/C++ source/header; notable declarations: ModelRunner, TORCH_API |
| [`torch/csrc/api/include/torch/nested.h`](../../../../OSS/pytorch/torch/csrc/api/include/torch/nested.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/api/include/torch/nn.h`](../../../../OSS/pytorch/torch/csrc/api/include/torch/nn.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/api/include/torch/nn/cloneable.h`](../../../../OSS/pytorch/torch/csrc/api/include/torch/nn/cloneable.h) | C/C++ source/header; notable declarations: Cloneable |
| [`torch/csrc/api/include/torch/nn/functional.h`](../../../../OSS/pytorch/torch/csrc/api/include/torch/nn/functional.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/api/include/torch/nn/functional/activation.h`](../../../../OSS/pytorch/torch/csrc/api/include/torch/nn/functional/activation.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/api/include/torch/nn/functional/batchnorm.h`](../../../../OSS/pytorch/torch/csrc/api/include/torch/nn/functional/batchnorm.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/api/include/torch/nn/functional/conv.h`](../../../../OSS/pytorch/torch/csrc/api/include/torch/nn/functional/conv.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/api/include/torch/nn/functional/distance.h`](../../../../OSS/pytorch/torch/csrc/api/include/torch/nn/functional/distance.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/api/include/torch/nn/functional/dropout.h`](../../../../OSS/pytorch/torch/csrc/api/include/torch/nn/functional/dropout.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/api/include/torch/nn/functional/embedding.h`](../../../../OSS/pytorch/torch/csrc/api/include/torch/nn/functional/embedding.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/api/include/torch/nn/functional/fold.h`](../../../../OSS/pytorch/torch/csrc/api/include/torch/nn/functional/fold.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/api/include/torch/nn/functional/instancenorm.h`](../../../../OSS/pytorch/torch/csrc/api/include/torch/nn/functional/instancenorm.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/api/include/torch/nn/functional/linear.h`](../../../../OSS/pytorch/torch/csrc/api/include/torch/nn/functional/linear.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/api/include/torch/nn/functional/loss.h`](../../../../OSS/pytorch/torch/csrc/api/include/torch/nn/functional/loss.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/api/include/torch/nn/functional/normalization.h`](../../../../OSS/pytorch/torch/csrc/api/include/torch/nn/functional/normalization.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/api/include/torch/nn/functional/padding.h`](../../../../OSS/pytorch/torch/csrc/api/include/torch/nn/functional/padding.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/api/include/torch/nn/functional/pixelshuffle.h`](../../../../OSS/pytorch/torch/csrc/api/include/torch/nn/functional/pixelshuffle.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/api/include/torch/nn/functional/pooling.h`](../../../../OSS/pytorch/torch/csrc/api/include/torch/nn/functional/pooling.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/api/include/torch/nn/functional/upsampling.h`](../../../../OSS/pytorch/torch/csrc/api/include/torch/nn/functional/upsampling.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/api/include/torch/nn/functional/vision.h`](../../../../OSS/pytorch/torch/csrc/api/include/torch/nn/functional/vision.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/api/include/torch/nn/init.h`](../../../../OSS/pytorch/torch/csrc/api/include/torch/nn/init.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/api/include/torch/nn/module.h`](../../../../OSS/pytorch/torch/csrc/api/include/torch/nn/module.h) | C/C++ source/header; notable declarations: TORCH_API |
| [`torch/csrc/api/include/torch/nn/modules.h`](../../../../OSS/pytorch/torch/csrc/api/include/torch/nn/modules.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/api/include/torch/nn/modules/_functions.h`](../../../../OSS/pytorch/torch/csrc/api/include/torch/nn/modules/_functions.h) | C/C++ source/header; notable declarations: CrossMapLRN2d |
| [`torch/csrc/api/include/torch/nn/modules/activation.h`](../../../../OSS/pytorch/torch/csrc/api/include/torch/nn/modules/activation.h) | C/C++ source/header; notable declarations: TORCH_API |
| [`torch/csrc/api/include/torch/nn/modules/adaptive.h`](../../../../OSS/pytorch/torch/csrc/api/include/torch/nn/modules/adaptive.h) | C/C++ source/header; notable declarations: TORCH_API |
| [`torch/csrc/api/include/torch/nn/modules/batchnorm.h`](../../../../OSS/pytorch/torch/csrc/api/include/torch/nn/modules/batchnorm.h) | C/C++ source/header; notable declarations: NormImplBase, BatchNormImplBase, TORCH_API |
| [`torch/csrc/api/include/torch/nn/modules/common.h`](../../../../OSS/pytorch/torch/csrc/api/include/torch/nn/modules/common.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/api/include/torch/nn/modules/container/any.h`](../../../../OSS/pytorch/torch/csrc/api/include/torch/nn/modules/container/any.h) | C/C++ source/header; notable declarations: AnyModule |
| [`torch/csrc/api/include/torch/nn/modules/container/any_module_holder.h`](../../../../OSS/pytorch/torch/csrc/api/include/torch/nn/modules/container/any_module_holder.h) | C/C++ source/header; notable declarations: Module, AnyModulePlaceholder, AnyModuleHolder, CheckedGetter, InvokeForward |
| [`torch/csrc/api/include/torch/nn/modules/container/any_value.h`](../../../../OSS/pytorch/torch/csrc/api/include/torch/nn/modules/container/any_value.h) | C/C++ source/header; notable declarations: AnyValue, Placeholder, Holder |
| [`torch/csrc/api/include/torch/nn/modules/container/functional.h`](../../../../OSS/pytorch/torch/csrc/api/include/torch/nn/modules/container/functional.h) | C/C++ source/header; notable declarations: TORCH_API |
| [`torch/csrc/api/include/torch/nn/modules/container/moduledict.h`](../../../../OSS/pytorch/torch/csrc/api/include/torch/nn/modules/container/moduledict.h) | C/C++ source/header; notable declarations: ModuleDictImpl |
| [`torch/csrc/api/include/torch/nn/modules/container/modulelist.h`](../../../../OSS/pytorch/torch/csrc/api/include/torch/nn/modules/container/modulelist.h) | C/C++ source/header; notable declarations: ModuleListImpl |
| [`torch/csrc/api/include/torch/nn/modules/container/named_any.h`](../../../../OSS/pytorch/torch/csrc/api/include/torch/nn/modules/container/named_any.h) | C/C++ source/header; notable declarations: NamedAnyModule |
| [`torch/csrc/api/include/torch/nn/modules/container/parameterdict.h`](../../../../OSS/pytorch/torch/csrc/api/include/torch/nn/modules/container/parameterdict.h) | C/C++ source/header; notable declarations: ParameterDictImpl |
| [`torch/csrc/api/include/torch/nn/modules/container/parameterlist.h`](../../../../OSS/pytorch/torch/csrc/api/include/torch/nn/modules/container/parameterlist.h) | C/C++ source/header; notable declarations: ParameterListImpl |
| [`torch/csrc/api/include/torch/nn/modules/container/sequential.h`](../../../../OSS/pytorch/torch/csrc/api/include/torch/nn/modules/container/sequential.h) | C/C++ source/header; notable declarations: SequentialImpl, Sequential |
| [`torch/csrc/api/include/torch/nn/modules/conv.h`](../../../../OSS/pytorch/torch/csrc/api/include/torch/nn/modules/conv.h) | C/C++ source/header; notable declarations: ConvNdImpl, TORCH_API, ConvTransposeNdImpl |
| [`torch/csrc/api/include/torch/nn/modules/distance.h`](../../../../OSS/pytorch/torch/csrc/api/include/torch/nn/modules/distance.h) | C/C++ source/header; notable declarations: TORCH_API |
| [`torch/csrc/api/include/torch/nn/modules/dropout.h`](../../../../OSS/pytorch/torch/csrc/api/include/torch/nn/modules/dropout.h) | C/C++ source/header; notable declarations: _DropoutNd, TORCH_API |
| [`torch/csrc/api/include/torch/nn/modules/embedding.h`](../../../../OSS/pytorch/torch/csrc/api/include/torch/nn/modules/embedding.h) | C/C++ source/header; notable declarations: TORCH_API, Embedding, EmbeddingBag |
| [`torch/csrc/api/include/torch/nn/modules/fold.h`](../../../../OSS/pytorch/torch/csrc/api/include/torch/nn/modules/fold.h) | C/C++ source/header; notable declarations: TORCH_API |
| [`torch/csrc/api/include/torch/nn/modules/instancenorm.h`](../../../../OSS/pytorch/torch/csrc/api/include/torch/nn/modules/instancenorm.h) | C/C++ source/header; notable declarations: InstanceNormImpl, TORCH_API |
| [`torch/csrc/api/include/torch/nn/modules/linear.h`](../../../../OSS/pytorch/torch/csrc/api/include/torch/nn/modules/linear.h) | C/C++ source/header; notable declarations: TORCH_API |
| [`torch/csrc/api/include/torch/nn/modules/loss.h`](../../../../OSS/pytorch/torch/csrc/api/include/torch/nn/modules/loss.h) | C/C++ source/header; notable declarations: TORCH_API |
| [`torch/csrc/api/include/torch/nn/modules/normalization.h`](../../../../OSS/pytorch/torch/csrc/api/include/torch/nn/modules/normalization.h) | C/C++ source/header; notable declarations: TORCH_API |
| [`torch/csrc/api/include/torch/nn/modules/padding.h`](../../../../OSS/pytorch/torch/csrc/api/include/torch/nn/modules/padding.h) | C/C++ source/header; notable declarations: TORCH_API |
| [`torch/csrc/api/include/torch/nn/modules/pixelshuffle.h`](../../../../OSS/pytorch/torch/csrc/api/include/torch/nn/modules/pixelshuffle.h) | C/C++ source/header; notable declarations: TORCH_API |
| [`torch/csrc/api/include/torch/nn/modules/pooling.h`](../../../../OSS/pytorch/torch/csrc/api/include/torch/nn/modules/pooling.h) | C/C++ source/header; notable declarations: TORCH_API |
| [`torch/csrc/api/include/torch/nn/modules/rnn.h`](../../../../OSS/pytorch/torch/csrc/api/include/torch/nn/modules/rnn.h) | C/C++ source/header; notable declarations: TORCH_API |
| [`torch/csrc/api/include/torch/nn/modules/transformer.h`](../../../../OSS/pytorch/torch/csrc/api/include/torch/nn/modules/transformer.h) | C/C++ source/header; notable declarations: TORCH_API |
| [`torch/csrc/api/include/torch/nn/modules/transformercoder.h`](../../../../OSS/pytorch/torch/csrc/api/include/torch/nn/modules/transformercoder.h) | C/C++ source/header; notable declarations: TORCH_API |
| [`torch/csrc/api/include/torch/nn/modules/transformerlayer.h`](../../../../OSS/pytorch/torch/csrc/api/include/torch/nn/modules/transformerlayer.h) | C/C++ source/header; notable declarations: TORCH_API |
| [`torch/csrc/api/include/torch/nn/modules/upsampling.h`](../../../../OSS/pytorch/torch/csrc/api/include/torch/nn/modules/upsampling.h) | C/C++ source/header; notable declarations: TORCH_API |
| [`torch/csrc/api/include/torch/nn/modules/utils.h`](../../../../OSS/pytorch/torch/csrc/api/include/torch/nn/modules/utils.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/api/include/torch/nn/options.h`](../../../../OSS/pytorch/torch/csrc/api/include/torch/nn/options.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/api/include/torch/nn/options/activation.h`](../../../../OSS/pytorch/torch/csrc/api/include/torch/nn/options/activation.h) | C/C++ source/header; notable declarations: TORCH_API |
| [`torch/csrc/api/include/torch/nn/options/adaptive.h`](../../../../OSS/pytorch/torch/csrc/api/include/torch/nn/options/adaptive.h) | C/C++ source/header; notable declarations: TORCH_API |
| [`torch/csrc/api/include/torch/nn/options/batchnorm.h`](../../../../OSS/pytorch/torch/csrc/api/include/torch/nn/options/batchnorm.h) | C/C++ source/header; notable declarations: TORCH_API |
| [`torch/csrc/api/include/torch/nn/options/conv.h`](../../../../OSS/pytorch/torch/csrc/api/include/torch/nn/options/conv.h) | C/C++ source/header; notable declarations: ConvNdOptions, ConvOptions, ConvFuncOptions, ConvTransposeOptions, ConvTransposeFuncOptions |
| [`torch/csrc/api/include/torch/nn/options/distance.h`](../../../../OSS/pytorch/torch/csrc/api/include/torch/nn/options/distance.h) | C/C++ source/header; notable declarations: TORCH_API |
| [`torch/csrc/api/include/torch/nn/options/dropout.h`](../../../../OSS/pytorch/torch/csrc/api/include/torch/nn/options/dropout.h) | C/C++ source/header; notable declarations: TORCH_API |
| [`torch/csrc/api/include/torch/nn/options/embedding.h`](../../../../OSS/pytorch/torch/csrc/api/include/torch/nn/options/embedding.h) | C/C++ source/header; notable declarations: TORCH_API |
| [`torch/csrc/api/include/torch/nn/options/fold.h`](../../../../OSS/pytorch/torch/csrc/api/include/torch/nn/options/fold.h) | C/C++ source/header; notable declarations: TORCH_API |
| [`torch/csrc/api/include/torch/nn/options/instancenorm.h`](../../../../OSS/pytorch/torch/csrc/api/include/torch/nn/options/instancenorm.h) | C/C++ source/header; notable declarations: TORCH_API |
| [`torch/csrc/api/include/torch/nn/options/linear.h`](../../../../OSS/pytorch/torch/csrc/api/include/torch/nn/options/linear.h) | C/C++ source/header; notable declarations: TORCH_API |
| [`torch/csrc/api/include/torch/nn/options/loss.h`](../../../../OSS/pytorch/torch/csrc/api/include/torch/nn/options/loss.h) | C/C++ source/header; notable declarations: TORCH_API |
| [`torch/csrc/api/include/torch/nn/options/normalization.h`](../../../../OSS/pytorch/torch/csrc/api/include/torch/nn/options/normalization.h) | C/C++ source/header; notable declarations: TORCH_API |
| [`torch/csrc/api/include/torch/nn/options/padding.h`](../../../../OSS/pytorch/torch/csrc/api/include/torch/nn/options/padding.h) | C/C++ source/header; notable declarations: TORCH_API |
| [`torch/csrc/api/include/torch/nn/options/pixelshuffle.h`](../../../../OSS/pytorch/torch/csrc/api/include/torch/nn/options/pixelshuffle.h) | C/C++ source/header; notable declarations: TORCH_API |
| [`torch/csrc/api/include/torch/nn/options/pooling.h`](../../../../OSS/pytorch/torch/csrc/api/include/torch/nn/options/pooling.h) | C/C++ source/header; notable declarations: AvgPoolOptions, MaxPoolOptions, AdaptiveMaxPoolOptions, AdaptiveAvgPoolOptions, MaxUnpoolOptions, MaxUnpoolFuncOptions, FractionalMaxPoolOptions, LPPoolOptions |
| [`torch/csrc/api/include/torch/nn/options/rnn.h`](../../../../OSS/pytorch/torch/csrc/api/include/torch/nn/options/rnn.h) | C/C++ source/header; notable declarations: TORCH_API |
| [`torch/csrc/api/include/torch/nn/options/transformer.h`](../../../../OSS/pytorch/torch/csrc/api/include/torch/nn/options/transformer.h) | C/C++ source/header; notable declarations: TORCH_API |
| [`torch/csrc/api/include/torch/nn/options/transformercoder.h`](../../../../OSS/pytorch/torch/csrc/api/include/torch/nn/options/transformercoder.h) | C/C++ source/header; notable declarations: TORCH_API |
| [`torch/csrc/api/include/torch/nn/options/transformerlayer.h`](../../../../OSS/pytorch/torch/csrc/api/include/torch/nn/options/transformerlayer.h) | C/C++ source/header; notable declarations: TORCH_API |
| [`torch/csrc/api/include/torch/nn/options/upsampling.h`](../../../../OSS/pytorch/torch/csrc/api/include/torch/nn/options/upsampling.h) | C/C++ source/header; notable declarations: TORCH_API |
| [`torch/csrc/api/include/torch/nn/options/vision.h`](../../../../OSS/pytorch/torch/csrc/api/include/torch/nn/options/vision.h) | C/C++ source/header; notable declarations: TORCH_API |
| [`torch/csrc/api/include/torch/nn/parallel/data_parallel.h`](../../../../OSS/pytorch/torch/csrc/api/include/torch/nn/parallel/data_parallel.h) | C/C++ source/header; notable declarations: ReduceAdd |
| [`torch/csrc/api/include/torch/nn/pimpl-inl.h`](../../../../OSS/pytorch/torch/csrc/api/include/torch/nn/pimpl-inl.h) | C/C++ source/header; notable declarations: ModuleHolderIndicator, is_module_holder_of_impl, is_module_holder_of, return_type_of_forward_impl |
| [`torch/csrc/api/include/torch/nn/pimpl.h`](../../../../OSS/pytorch/torch/csrc/api/include/torch/nn/pimpl.h) | C/C++ source/header; notable declarations: ModuleHolder, Name |
| [`torch/csrc/api/include/torch/nn/utils.h`](../../../../OSS/pytorch/torch/csrc/api/include/torch/nn/utils.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/api/include/torch/nn/utils/clip_grad.h`](../../../../OSS/pytorch/torch/csrc/api/include/torch/nn/utils/clip_grad.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/api/include/torch/nn/utils/convert_parameters.h`](../../../../OSS/pytorch/torch/csrc/api/include/torch/nn/utils/convert_parameters.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/api/include/torch/nn/utils/rnn.h`](../../../../OSS/pytorch/torch/csrc/api/include/torch/nn/utils/rnn.h) | C/C++ source/header; notable declarations: PackedSequence |
| [`torch/csrc/api/include/torch/optim.h`](../../../../OSS/pytorch/torch/csrc/api/include/torch/optim.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/api/include/torch/optim/adagrad.h`](../../../../OSS/pytorch/torch/csrc/api/include/torch/optim/adagrad.h) | C/C++ source/header; notable declarations: OutputArchive, InputArchive, TORCH_API |
| [`torch/csrc/api/include/torch/optim/adam.h`](../../../../OSS/pytorch/torch/csrc/api/include/torch/optim/adam.h) | C/C++ source/header; notable declarations: OutputArchive, InputArchive, TORCH_API |
| [`torch/csrc/api/include/torch/optim/adamw.h`](../../../../OSS/pytorch/torch/csrc/api/include/torch/optim/adamw.h) | C/C++ source/header; notable declarations: OutputArchive, InputArchive, TORCH_API |
| [`torch/csrc/api/include/torch/optim/lbfgs.h`](../../../../OSS/pytorch/torch/csrc/api/include/torch/optim/lbfgs.h) | C/C++ source/header; notable declarations: TORCH_API |
| [`torch/csrc/api/include/torch/optim/optimizer.h`](../../../../OSS/pytorch/torch/csrc/api/include/torch/optim/optimizer.h) | C/C++ source/header; notable declarations: Tensor, OutputArchive, InputArchive, TORCH_API, OptimizerCloneableParamState, SGDOptions, AdamOptions, AdamWOptions |
| [`torch/csrc/api/include/torch/optim/rmsprop.h`](../../../../OSS/pytorch/torch/csrc/api/include/torch/optim/rmsprop.h) | C/C++ source/header; notable declarations: OutputArchive, InputArchive, TORCH_API |
| [`torch/csrc/api/include/torch/optim/schedulers/lr_scheduler.h`](../../../../OSS/pytorch/torch/csrc/api/include/torch/optim/schedulers/lr_scheduler.h) | C/C++ source/header; notable declarations: TORCH_API |
| [`torch/csrc/api/include/torch/optim/schedulers/reduce_on_plateau_scheduler.h`](../../../../OSS/pytorch/torch/csrc/api/include/torch/optim/schedulers/reduce_on_plateau_scheduler.h) | C/C++ source/header; notable declarations: TORCH_API, SchedulerMode, ThresholdMode |
| [`torch/csrc/api/include/torch/optim/schedulers/step_lr.h`](../../../../OSS/pytorch/torch/csrc/api/include/torch/optim/schedulers/step_lr.h) | C/C++ source/header; notable declarations: TORCH_API |
| [`torch/csrc/api/include/torch/optim/serialize.h`](../../../../OSS/pytorch/torch/csrc/api/include/torch/optim/serialize.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/api/include/torch/optim/sgd.h`](../../../../OSS/pytorch/torch/csrc/api/include/torch/optim/sgd.h) | C/C++ source/header; notable declarations: OutputArchive, InputArchive, TORCH_API |
| [`torch/csrc/api/include/torch/ordered_dict.h`](../../../../OSS/pytorch/torch/csrc/api/include/torch/ordered_dict.h) | C/C++ source/header; notable declarations: OrderedDict, Item |
| [`torch/csrc/api/include/torch/print.h`](../../../../OSS/pytorch/torch/csrc/api/include/torch/print.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/api/include/torch/python.h`](../../../../OSS/pytorch/torch/csrc/api/include/torch/python.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/api/include/torch/python/init.h`](../../../../OSS/pytorch/torch/csrc/api/include/torch/python/init.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/api/include/torch/serialize.h`](../../../../OSS/pytorch/torch/csrc/api/include/torch/serialize.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/api/include/torch/serialize/archive.h`](../../../../OSS/pytorch/torch/csrc/api/include/torch/serialize/archive.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/api/include/torch/serialize/input-archive.h`](../../../../OSS/pytorch/torch/csrc/api/include/torch/serialize/input-archive.h) | C/C++ source/header; notable declarations: Tensor, Module, TORCH_API |
| [`torch/csrc/api/include/torch/serialize/output-archive.h`](../../../../OSS/pytorch/torch/csrc/api/include/torch/serialize/output-archive.h) | C/C++ source/header; notable declarations: Tensor, Module, TORCH_API |
| [`torch/csrc/api/include/torch/serialize/tensor.h`](../../../../OSS/pytorch/torch/csrc/api/include/torch/serialize/tensor.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/api/include/torch/sparse.h`](../../../../OSS/pytorch/torch/csrc/api/include/torch/sparse.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/api/include/torch/special.h`](../../../../OSS/pytorch/torch/csrc/api/include/torch/special.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/api/include/torch/torch.h`](../../../../OSS/pytorch/torch/csrc/api/include/torch/torch.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/api/include/torch/types.h`](../../../../OSS/pytorch/torch/csrc/api/include/torch/types.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/api/include/torch/utils.h`](../../../../OSS/pytorch/torch/csrc/api/include/torch/utils.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/api/include/torch/version.h`](../../../../OSS/pytorch/torch/csrc/api/include/torch/version.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/api/include/torch/xpu.h`](../../../../OSS/pytorch/torch/csrc/api/include/torch/xpu.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/api/src/cuda.cpp`](../../../../OSS/pytorch/torch/csrc/api/src/cuda.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/api/src/data/datasets/mnist.cpp`](../../../../OSS/pytorch/torch/csrc/api/src/data/datasets/mnist.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/api/src/data/samplers/distributed.cpp`](../../../../OSS/pytorch/torch/csrc/api/src/data/samplers/distributed.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/api/src/data/samplers/random.cpp`](../../../../OSS/pytorch/torch/csrc/api/src/data/samplers/random.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/api/src/data/samplers/sequential.cpp`](../../../../OSS/pytorch/torch/csrc/api/src/data/samplers/sequential.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/api/src/data/samplers/stream.cpp`](../../../../OSS/pytorch/torch/csrc/api/src/data/samplers/stream.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/api/src/enum.cpp`](../../../../OSS/pytorch/torch/csrc/api/src/enum.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/api/src/imethod.cpp`](../../../../OSS/pytorch/torch/csrc/api/src/imethod.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/api/src/jit.cpp`](../../../../OSS/pytorch/torch/csrc/api/src/jit.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/api/src/mps.cpp`](../../../../OSS/pytorch/torch/csrc/api/src/mps.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/api/src/nn/init.cpp`](../../../../OSS/pytorch/torch/csrc/api/src/nn/init.cpp) | C/C++ source/header; notable declarations: Fan |
| [`torch/csrc/api/src/nn/module.cpp`](../../../../OSS/pytorch/torch/csrc/api/src/nn/module.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/api/src/nn/modules/_functions.cpp`](../../../../OSS/pytorch/torch/csrc/api/src/nn/modules/_functions.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/api/src/nn/modules/activation.cpp`](../../../../OSS/pytorch/torch/csrc/api/src/nn/modules/activation.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/api/src/nn/modules/adaptive.cpp`](../../../../OSS/pytorch/torch/csrc/api/src/nn/modules/adaptive.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/api/src/nn/modules/batchnorm.cpp`](../../../../OSS/pytorch/torch/csrc/api/src/nn/modules/batchnorm.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/api/src/nn/modules/container/functional.cpp`](../../../../OSS/pytorch/torch/csrc/api/src/nn/modules/container/functional.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/api/src/nn/modules/conv.cpp`](../../../../OSS/pytorch/torch/csrc/api/src/nn/modules/conv.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/api/src/nn/modules/distance.cpp`](../../../../OSS/pytorch/torch/csrc/api/src/nn/modules/distance.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/api/src/nn/modules/dropout.cpp`](../../../../OSS/pytorch/torch/csrc/api/src/nn/modules/dropout.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/api/src/nn/modules/embedding.cpp`](../../../../OSS/pytorch/torch/csrc/api/src/nn/modules/embedding.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/api/src/nn/modules/fold.cpp`](../../../../OSS/pytorch/torch/csrc/api/src/nn/modules/fold.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/api/src/nn/modules/instancenorm.cpp`](../../../../OSS/pytorch/torch/csrc/api/src/nn/modules/instancenorm.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/api/src/nn/modules/linear.cpp`](../../../../OSS/pytorch/torch/csrc/api/src/nn/modules/linear.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/api/src/nn/modules/loss.cpp`](../../../../OSS/pytorch/torch/csrc/api/src/nn/modules/loss.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/api/src/nn/modules/normalization.cpp`](../../../../OSS/pytorch/torch/csrc/api/src/nn/modules/normalization.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/api/src/nn/modules/padding.cpp`](../../../../OSS/pytorch/torch/csrc/api/src/nn/modules/padding.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/api/src/nn/modules/pixelshuffle.cpp`](../../../../OSS/pytorch/torch/csrc/api/src/nn/modules/pixelshuffle.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/api/src/nn/modules/pooling.cpp`](../../../../OSS/pytorch/torch/csrc/api/src/nn/modules/pooling.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/api/src/nn/modules/rnn.cpp`](../../../../OSS/pytorch/torch/csrc/api/src/nn/modules/rnn.cpp) | C/C++ source/header; notable declarations: CuDNNMode |
| [`torch/csrc/api/src/nn/modules/transformer.cpp`](../../../../OSS/pytorch/torch/csrc/api/src/nn/modules/transformer.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/api/src/nn/modules/upsampling.cpp`](../../../../OSS/pytorch/torch/csrc/api/src/nn/modules/upsampling.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/api/src/nn/options/activation.cpp`](../../../../OSS/pytorch/torch/csrc/api/src/nn/options/activation.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/api/src/nn/options/adaptive.cpp`](../../../../OSS/pytorch/torch/csrc/api/src/nn/options/adaptive.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/api/src/nn/options/batchnorm.cpp`](../../../../OSS/pytorch/torch/csrc/api/src/nn/options/batchnorm.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/api/src/nn/options/conv.cpp`](../../../../OSS/pytorch/torch/csrc/api/src/nn/options/conv.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/api/src/nn/options/dropout.cpp`](../../../../OSS/pytorch/torch/csrc/api/src/nn/options/dropout.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/api/src/nn/options/embedding.cpp`](../../../../OSS/pytorch/torch/csrc/api/src/nn/options/embedding.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/api/src/nn/options/instancenorm.cpp`](../../../../OSS/pytorch/torch/csrc/api/src/nn/options/instancenorm.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/api/src/nn/options/linear.cpp`](../../../../OSS/pytorch/torch/csrc/api/src/nn/options/linear.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/api/src/nn/options/normalization.cpp`](../../../../OSS/pytorch/torch/csrc/api/src/nn/options/normalization.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/api/src/nn/options/padding.cpp`](../../../../OSS/pytorch/torch/csrc/api/src/nn/options/padding.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/api/src/nn/options/pooling.cpp`](../../../../OSS/pytorch/torch/csrc/api/src/nn/options/pooling.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/api/src/nn/options/rnn.cpp`](../../../../OSS/pytorch/torch/csrc/api/src/nn/options/rnn.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/api/src/nn/options/transformer.cpp`](../../../../OSS/pytorch/torch/csrc/api/src/nn/options/transformer.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/api/src/nn/options/vision.cpp`](../../../../OSS/pytorch/torch/csrc/api/src/nn/options/vision.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/api/src/optim/adagrad.cpp`](../../../../OSS/pytorch/torch/csrc/api/src/optim/adagrad.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/api/src/optim/adam.cpp`](../../../../OSS/pytorch/torch/csrc/api/src/optim/adam.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/api/src/optim/adamw.cpp`](../../../../OSS/pytorch/torch/csrc/api/src/optim/adamw.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/api/src/optim/lbfgs.cpp`](../../../../OSS/pytorch/torch/csrc/api/src/optim/lbfgs.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/api/src/optim/optimizer.cpp`](../../../../OSS/pytorch/torch/csrc/api/src/optim/optimizer.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/api/src/optim/rmsprop.cpp`](../../../../OSS/pytorch/torch/csrc/api/src/optim/rmsprop.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/api/src/optim/schedulers/lr_scheduler.cpp`](../../../../OSS/pytorch/torch/csrc/api/src/optim/schedulers/lr_scheduler.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/api/src/optim/schedulers/reduce_on_plateau_scheduler.cpp`](../../../../OSS/pytorch/torch/csrc/api/src/optim/schedulers/reduce_on_plateau_scheduler.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/api/src/optim/schedulers/step_lr.cpp`](../../../../OSS/pytorch/torch/csrc/api/src/optim/schedulers/step_lr.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/api/src/optim/serialize.cpp`](../../../../OSS/pytorch/torch/csrc/api/src/optim/serialize.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/api/src/optim/sgd.cpp`](../../../../OSS/pytorch/torch/csrc/api/src/optim/sgd.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/api/src/print.cpp`](../../../../OSS/pytorch/torch/csrc/api/src/print.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/api/src/python/init.cpp`](../../../../OSS/pytorch/torch/csrc/api/src/python/init.cpp) | C/C++ source/header; notable declarations: type_caster |
| [`torch/csrc/api/src/serialize.cpp`](../../../../OSS/pytorch/torch/csrc/api/src/serialize.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/api/src/serialize/input-archive.cpp`](../../../../OSS/pytorch/torch/csrc/api/src/serialize/input-archive.cpp) | C/C++ source/header; notable declarations: OurAdapter |
| [`torch/csrc/api/src/serialize/output-archive.cpp`](../../../../OSS/pytorch/torch/csrc/api/src/serialize/output-archive.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/api/src/xpu.cpp`](../../../../OSS/pytorch/torch/csrc/api/src/xpu.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/copy_utils.h`](../../../../OSS/pytorch/torch/csrc/copy_utils.h) | C/C++ source/header; notable declarations: THPCopyInfo |
| [`torch/csrc/empty.c`](../../../../OSS/pytorch/torch/csrc/empty.c) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/itt.cpp`](../../../../OSS/pytorch/torch/csrc/itt.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/itt.h`](../../../../OSS/pytorch/torch/csrc/itt.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/itt_wrapper.cpp`](../../../../OSS/pytorch/torch/csrc/itt_wrapper.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/itt_wrapper.h`](../../../../OSS/pytorch/torch/csrc/itt_wrapper.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/python_headers.h`](../../../../OSS/pytorch/torch/csrc/python_headers.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/serialization.cpp`](../../../../OSS/pytorch/torch/csrc/serialization.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/serialization.h`](../../../../OSS/pytorch/torch/csrc/serialization.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/shim_common.cpp`](../../../../OSS/pytorch/torch/csrc/shim_common.cpp) | C/C++ source/header; notable declarations: StableIValueBoxedKernel, SchemaAdapterRegistry |
| [`torch/csrc/shim_conversion_utils.h`](../../../../OSS/pytorch/torch/csrc/shim_conversion_utils.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/shim_exception_state.cpp`](../../../../OSS/pytorch/torch/csrc/shim_exception_state.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/shim_exception_state.h`](../../../../OSS/pytorch/torch/csrc/shim_exception_state.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/stub.c`](../../../../OSS/pytorch/torch/csrc/stub.c) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/utils.cpp`](../../../../OSS/pytorch/torch/csrc/utils.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/utils.h`](../../../../OSS/pytorch/torch/csrc/utils.h) | C/C++ source/header; notable declarations: mod_traits |

</details>

<!-- OSS_CURRICULUM_BACKLINKS:v1 -->
## Curriculum connections

These readings connect the implementation in this component to its theory and practice. Use the source line in each reading to follow the same behavior back into code.

### Original readings and projects
- [Module 39 — LibTorch and the C++ Frontend](../../../originals/pytorch-systems-and-deployment-curriculum/modules/39-libtorch-and-cpp-frontend.md)

### Combined weekly plans
- [Week 06: Data pipelines, minimal training and Python/native boundaries](../../../weeks/week-06.md)
- [Week 30: Android NDK, JNI and native execution](../../../weeks/week-30.md)
