# Component 085: torch / masked, monitor, mps, mtia, more

> **Pinned snapshot:** [`ec57b6910b07`](https://github.com/pytorch/pytorch/tree/ec57b6910b07c180a33fc6ad614effe5e9772ffd) · **Assigned tracked files:** 281 · **Common types:** `.py` 175, `.h` 52, `.cpp` 50, `.md` 2, `.in` 1, `.pyi` 1

## Responsibility and collaboration

This repository family supports PyTorch development, packaging or platform integration. Its role is defined by file-level hints and callers that include or execute it.

**Exact scope:** `torch/masked`, `torch/masked/maskedtensor`, `torch/monitor`, `torch/mps`, `torch/mtia`, `torch/multiprocessing`, `torch/nativert`, `torch/nativert/backends`, `torch/nativert/common`, `torch/nativert/detail`, `torch/nativert/executor`, `torch/nativert/executor/memory`, `torch/nativert/executor/triton`, `torch/nativert/graph`, `torch/nativert/graph/passes`, `torch/nativert/graph/passes/pass_manager`; further path groups are listed below. Each path in the ledger is assigned to this guide exactly once.



## Subsystem flow and neighboring code

**Python frontend and subsystem flow:** Begin with the exported Python API or package initializer, then follow imports into the subsystem implementation and down to ATen/c10 or `torch._C` only where the behavior crosses native boundaries. Track state ownership, validation/errors, serialization and compatibility separately from compute. Read subsystem tests and public docs alongside implementation; module-local helpers are not automatically public API.

**Scope-specific walk:** This group combines masks, monitoring and backend/device utilities. Trace mask semantics into operator dispatch and ensure masked values, broadcasting and reductions preserve their documented behavior; for MPS/MTIA/multiprocessing follow device/process state and lifecycle through cleanup. Use backend-specific tests rather than infer from common CPU coverage.

Use the exact-scope list and role hints below to map its owned files; confirm call edges in the source because directory co-location alone does not establish a runtime dependency. Neighboring routes: [080](../components/080-torch-export-functorch-higher-order-ops-lazy-more.md), [081](../components/081-torch-numpy-prims-prims-common-refs-more.md), [082](../components/082-torch-ao-autograd-backends-compiler-more.md), [083](../components/083-torch-direct-files-c-c-flatbuffer-awaits-more.md), [084](../components/084-torch-distributions-export-fft-foreach-more.md), [086](../components/086-torch-onnx-optim-package-profiler-more.md), [087](../components/087-torch-testing-utils.md), [088](../components/088-torch-xpu.md), [091](../components/091-torch-csrc-autograd-cpu-cuda-dynamo-more.md), [092](../components/092-torch-csrc-direct-files-acc-api.md), [034](../components/034-test-cpp.md), [037](../components/037-test-direct-files-ao-autograd-backends-more.md) and the matching phase in [repo traversal Phase 6](../README.md#phase-6). These links connect the scope to the generator/runtime/test boundaries; they are not inferred ownership claims.



**Line anchors to open first:**

- [`torch/nn/cpp.py` — class OrderedDictWrapper](<../../../../OSS/pytorch/torch/nn/cpp.py#L7>) · [pinned upstream](https://github.com/pytorch/pytorch/blob/ec57b6910b07c180a33fc6ad614effe5e9772ffd/torch/nn/cpp.py#L7)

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
| [`torch/masked/__init__.py`](../../../../OSS/pytorch/torch/masked/__init__.py) | Python module; top-level: __all__ |
| [`torch/masked/_docs.py`](../../../../OSS/pytorch/torch/masked/_docs.py) | Python module; top-level: amax_docstring, amin_docstring, argmax_docstring, argmin_docstring, cumprod_docstring, cumsum_docstring, log_softmax_docstring |
| [`torch/masked/_ops.py`](../../../../OSS/pytorch/torch/masked/_ops.py) | Python module; top-level: __all__, _T, _P, _apply_docstring_templates, _generate_docstring, _reduction_identity, _canonical_dim |
| [`torch/masked/maskedtensor/__init__.py`](../../../../OSS/pytorch/torch/masked/maskedtensor/__init__.py) | Python module |
| [`torch/masked/maskedtensor/_ops_refs.py`](../../../../OSS/pytorch/torch/masked/maskedtensor/_ops_refs.py) | Python module; top-level: __all__, _check_args_kwargs_length, _MaskedContiguous, _MaskedToDense, _MaskedToSparse, _MaskedToSparseCsr, _MaskedWhere |
| [`torch/masked/maskedtensor/binary.py`](../../../../OSS/pytorch/torch/masked/maskedtensor/binary.py) | Python module; top-level: __all__, BINARY_NAMES, INPLACE_BINARY_NAMES, _get_at_least_one_mask, _binary_helper, _torch_binary, _torch_inplace_binary |
| [`torch/masked/maskedtensor/core.py`](../../../../OSS/pytorch/torch/masked/maskedtensor/core.py) | Python module; top-level: __all__, is_masked_tensor, _tensors_match, _masks_match, _map_mt_args_kwargs, _wrap_result, _masked_tensor_str |
| [`torch/masked/maskedtensor/creation.py`](../../../../OSS/pytorch/torch/masked/maskedtensor/creation.py) | Python module; top-level: __all__, masked_tensor, as_masked_tensor |
| [`torch/masked/maskedtensor/passthrough.py`](../../../../OSS/pytorch/torch/masked/maskedtensor/passthrough.py) | Python module; top-level: __all__, PASSTHROUGH_FNS, _is_pass_through_fn, _apply_pass_through_fn; These are functions that should simply be applied to both mask and data. |
| [`torch/masked/maskedtensor/reductions.py`](../../../../OSS/pytorch/torch/masked/maskedtensor/reductions.py) | Python module; top-level: __all__, _masked_all_all, _masked_all_dim, _masked_all, _multidim_any, _get_masked_fn, _torch_reduce_all |
| [`torch/masked/maskedtensor/unary.py`](../../../../OSS/pytorch/torch/masked/maskedtensor/unary.py) | Python module; top-level: __all__, UNARY_NAMES, INPLACE_UNARY_NAMES, UNARY_NAMES_UNSUPPORTED, _unary_helper, _torch_unary, _torch_inplace_unary |
| [`torch/monitor/__init__.py`](../../../../OSS/pytorch/torch/monitor/__init__.py) | Python module; top-level: STAT_EVENT, TensorboardEventHandler |
| [`torch/mps/__init__.py`](../../../../OSS/pytorch/torch/mps/__init__.py) | Python module; top-level: _is_in_bad_fork, _default_mps_generator, _get_default_mps_generator, device_count, synchronize, get_rng_state, set_rng_state; This package enables an interface for accessing MPS (Metal… |
| [`torch/mps/event.py`](../../../../OSS/pytorch/torch/mps/event.py) | Python module; top-level: __all__, Event |
| [`torch/mps/profiler.py`](../../../../OSS/pytorch/torch/mps/profiler.py) | Python module; top-level: __all__, ProfilerMode, start, stop, profile, is_metal_capture_enabled, is_capturing_metal |
| [`torch/mps/streams.py`](../../../../OSS/pytorch/torch/mps/streams.py) | Python module; top-level: __all__, Stream, stream, current_stream, default_stream, set_stream |
| [`torch/mtia/__init__.py`](../../../../OSS/pytorch/torch/mtia/__init__.py) | Python module; top-level: Event, Stream, default_generators, _initialized, _queued_calls, _tls, _initialization_lock; This package enables an interface for accessing MTIA backend in python |
| [`torch/mtia/_utils.py`](../../../../OSS/pytorch/torch/mtia/_utils.py) | Python module; top-level: _get_device_index |
| [`torch/mtia/memory.py`](../../../../OSS/pytorch/torch/mtia/memory.py) | Python module; top-level: memory_stats, max_memory_allocated, memory_allocated, reset_peak_memory_stats, __all__; This package adds support for device memory management implemented in MTIA. |
| [`torch/mtia/mtia_graph.py`](../../../../OSS/pytorch/torch/mtia/mtia_graph.py) | Python module; top-level: _POOL_HANDLE, is_current_stream_capturing, graph_pool_handle, MTIAGraph, graph, __all__ |
| [`torch/multiprocessing/__init__.py`](../../../../OSS/pytorch/torch/multiprocessing/__init__.py) | Python module; top-level: __all__, set_sharing_strategy, get_sharing_strategy, get_all_sharing_strategies, _set_thread_name, _get_thread_name; torch.multiprocessing is a wrapper around the native :mod:`multipro… |
| [`torch/multiprocessing/_atfork.py`](../../../../OSS/pytorch/torch/multiprocessing/_atfork.py) | Python module; top-level: __all__, register_after_fork |
| [`torch/multiprocessing/cuda_multiprocessing.md`](../../../../OSS/pytorch/torch/multiprocessing/cuda_multiprocessing.md) | Documentation: CUDA IPC Refcounting implementation explained; Producer; Consumer; opening: Since shared CUDA memory belongs to the producer process, we need to take special precautions to make sure that it stay… |
| [`torch/multiprocessing/pool.py`](../../../../OSS/pytorch/torch/multiprocessing/pool.py) | Python module; top-level: clean_worker, Pool |
| [`torch/multiprocessing/queue.py`](../../../../OSS/pytorch/torch/multiprocessing/queue.py) | Python module; top-level: ConnectionWrapper, Queue, SimpleQueue |
| [`torch/multiprocessing/reductions.py`](../../../../OSS/pytorch/torch/multiprocessing/reductions.py) | Python module; top-level: StorageWeakRef, SharedCache, shared_cache, rebuild_event, _rebuild_event, _reduce_event, rebuild_tensor |
| [`torch/multiprocessing/spawn.py`](../../../../OSS/pytorch/torch/multiprocessing/spawn.py) | Python module; top-level: ENV_VAR_PARALLEL_START, log, __all__, ProcessException, ProcessRaisedException, ProcessExitedException, _wrap |
| [`torch/nativert/ModelRunner.cpp`](../../../../OSS/pytorch/torch/nativert/ModelRunner.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/nativert/ModelRunner.h`](../../../../OSS/pytorch/torch/nativert/ModelRunner.h) | C/C++ source/header; notable declarations: TORCH_API |
| [`torch/nativert/OVERVIEW.md`](../../../../OSS/pytorch/torch/nativert/OVERVIEW.md) | Documentation: NativeRT Technical Overview; Table of Contents; Getting Started; Components; opening: NativeRT is a flexible C++ inference engine for torch-exported models. For high-performance CPU inference on … |
| [`torch/nativert/__init__.py`](../../../../OSS/pytorch/torch/nativert/__init__.py) | Python module |
| [`torch/nativert/backends/__init__.py`](../../../../OSS/pytorch/torch/nativert/backends/__init__.py) | Python module |
| [`torch/nativert/backends/_lower_utils.py`](../../../../OSS/pytorch/torch/nativert/backends/_lower_utils.py) | Python module; top-level: get_new_ep_with_flat_inputs_outputs, lower_exported_program, package_nativert_with_aoti_delegate |
| [`torch/nativert/backends/_lowered_aoti_module.py`](../../../../OSS/pytorch/torch/nativert/backends/_lowered_aoti_module.py) | Python module; top-level: LoweredBackendModule |
| [`torch/nativert/common/FileUtil.cpp`](../../../../OSS/pytorch/torch/nativert/common/FileUtil.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/nativert/common/FileUtil.h`](../../../../OSS/pytorch/torch/nativert/common/FileUtil.h) | C/C++ source/header; notable declarations: File, stat |
| [`torch/nativert/detail/ITree.cpp`](../../../../OSS/pytorch/torch/nativert/detail/ITree.cpp) | C/C++ source/header; notable declarations: PytreeNodeRegistry |
| [`torch/nativert/detail/ITree.h`](../../../../OSS/pytorch/torch/nativert/detail/ITree.h) | C/C++ source/header; notable declarations: ITreeSpec, NodeDef |
| [`torch/nativert/detail/MPMCQueue.h`](../../../../OSS/pytorch/torch/nativert/detail/MPMCQueue.h) | C/C++ source/header; notable declarations: MPMCQueue |
| [`torch/nativert/executor/AOTInductorDelegateExecutor.cpp`](../../../../OSS/pytorch/torch/nativert/executor/AOTInductorDelegateExecutor.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/nativert/executor/AOTInductorDelegateExecutor.h`](../../../../OSS/pytorch/torch/nativert/executor/AOTInductorDelegateExecutor.h) | C/C++ source/header; notable declarations: AOTIDelegateExecutor |
| [`torch/nativert/executor/AOTInductorModelContainerCudaShim.cpp`](../../../../OSS/pytorch/torch/nativert/executor/AOTInductorModelContainerCudaShim.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/nativert/executor/ConstantFolder.cpp`](../../../../OSS/pytorch/torch/nativert/executor/ConstantFolder.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/nativert/executor/ConstantFolder.h`](../../../../OSS/pytorch/torch/nativert/executor/ConstantFolder.h) | C/C++ source/header; notable declarations: Foldable, ConstantFolder |
| [`torch/nativert/executor/DelegateExecutor.cpp`](../../../../OSS/pytorch/torch/nativert/executor/DelegateExecutor.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/nativert/executor/DelegateExecutor.h`](../../../../OSS/pytorch/torch/nativert/executor/DelegateExecutor.h) | C/C++ source/header; notable declarations: DelegateExecutor |
| [`torch/nativert/executor/ETDelegateExecutor.h`](../../../../OSS/pytorch/torch/nativert/executor/ETDelegateExecutor.h) | C/C++ source/header; notable declarations: ETDelegateExecutor |
| [`torch/nativert/executor/ExecutionFrame.cpp`](../../../../OSS/pytorch/torch/nativert/executor/ExecutionFrame.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/nativert/executor/ExecutionFrame.h`](../../../../OSS/pytorch/torch/nativert/executor/ExecutionFrame.h) | C/C++ source/header; notable declarations: ExecutionFrame |
| [`torch/nativert/executor/ExecutionPlanner.cpp`](../../../../OSS/pytorch/torch/nativert/executor/ExecutionPlanner.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/nativert/executor/ExecutionPlanner.h`](../../../../OSS/pytorch/torch/nativert/executor/ExecutionPlanner.h) | C/C++ source/header; notable declarations: ExecutionPlan, ExecutionPlanner |
| [`torch/nativert/executor/Executor.cpp`](../../../../OSS/pytorch/torch/nativert/executor/Executor.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/nativert/executor/Executor.h`](../../../../OSS/pytorch/torch/nativert/executor/Executor.h) | C/C++ source/header; notable declarations: DistributedRunConfig, Executor, ExecutorFrameDeleter, ExecutorFramePtr |
| [`torch/nativert/executor/ExecutorConfig.h`](../../../../OSS/pytorch/torch/nativert/executor/ExecutorConfig.h) | C/C++ source/header; notable declarations: ExecutorConfig |
| [`torch/nativert/executor/GraphExecutorBase.cpp`](../../../../OSS/pytorch/torch/nativert/executor/GraphExecutorBase.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/nativert/executor/GraphExecutorBase.h`](../../../../OSS/pytorch/torch/nativert/executor/GraphExecutorBase.h) | C/C++ source/header; notable declarations: ProfileMetrics, GraphExecutorBase |
| [`torch/nativert/executor/OpKernel.cpp`](../../../../OSS/pytorch/torch/nativert/executor/OpKernel.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/nativert/executor/OpKernel.h`](../../../../OSS/pytorch/torch/nativert/executor/OpKernel.h) | C/C++ source/header; notable declarations: Arguments, OpKernel |
| [`torch/nativert/executor/OpKernelKind.h`](../../../../OSS/pytorch/torch/nativert/executor/OpKernelKind.h) | C/C++ source/header; notable declarations: OpKernelKind |
| [`torch/nativert/executor/ParallelGraphExecutor.cpp`](../../../../OSS/pytorch/torch/nativert/executor/ParallelGraphExecutor.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/nativert/executor/ParallelGraphExecutor.h`](../../../../OSS/pytorch/torch/nativert/executor/ParallelGraphExecutor.h) | C/C++ source/header; notable declarations: ProducerToken, ConsumerToken, ConcurrentQueueDefaultTraits, ConcurrentQueue, ThreadPoolExecutor, WorkUnit, ParallelGraphExecutor |
| [`torch/nativert/executor/Placement.cpp`](../../../../OSS/pytorch/torch/nativert/executor/Placement.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/nativert/executor/Placement.h`](../../../../OSS/pytorch/torch/nativert/executor/Placement.h) | C/C++ source/header; notable declarations: TORCH_API |
| [`torch/nativert/executor/PlacementUtils.cpp`](../../../../OSS/pytorch/torch/nativert/executor/PlacementUtils.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/nativert/executor/SerialGraphExecutor.cpp`](../../../../OSS/pytorch/torch/nativert/executor/SerialGraphExecutor.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/nativert/executor/SerialGraphExecutor.h`](../../../../OSS/pytorch/torch/nativert/executor/SerialGraphExecutor.h) | C/C++ source/header; notable declarations: SerialGraphExecutor |
| [`torch/nativert/executor/SessionState.h`](../../../../OSS/pytorch/torch/nativert/executor/SessionState.h) | C/C++ source/header; notable declarations: copyable_atomic, SessionState |
| [`torch/nativert/executor/Weights.cpp`](../../../../OSS/pytorch/torch/nativert/executor/Weights.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/nativert/executor/Weights.h`](../../../../OSS/pytorch/torch/nativert/executor/Weights.h) | C/C++ source/header; notable declarations: Weights |
| [`torch/nativert/executor/memory/AliasAnalyzer.cpp`](../../../../OSS/pytorch/torch/nativert/executor/memory/AliasAnalyzer.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/nativert/executor/memory/AliasAnalyzer.h`](../../../../OSS/pytorch/torch/nativert/executor/memory/AliasAnalyzer.h) | C/C++ source/header; notable declarations: AliasAnalyzer |
| [`torch/nativert/executor/memory/Bump.cpp`](../../../../OSS/pytorch/torch/nativert/executor/memory/Bump.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/nativert/executor/memory/Bump.h`](../../../../OSS/pytorch/torch/nativert/executor/memory/Bump.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/nativert/executor/memory/DisjointStorageGroups.cpp`](../../../../OSS/pytorch/torch/nativert/executor/memory/DisjointStorageGroups.cpp) | C/C++ source/header; notable declarations: StorageGroup, CompareAllocationSpecsBySize |
| [`torch/nativert/executor/memory/DisjointStorageGroups.h`](../../../../OSS/pytorch/torch/nativert/executor/memory/DisjointStorageGroups.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/nativert/executor/memory/FunctionSchema.cpp`](../../../../OSS/pytorch/torch/nativert/executor/memory/FunctionSchema.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/nativert/executor/memory/FunctionSchema.h`](../../../../OSS/pytorch/torch/nativert/executor/memory/FunctionSchema.h) | C/C++ source/header; notable declarations: InputOutputIdxPair, FunctionSchema |
| [`torch/nativert/executor/memory/GreedyBySize.cpp`](../../../../OSS/pytorch/torch/nativert/executor/memory/GreedyBySize.cpp) | C/C++ source/header; notable declarations: GreedyAllocation, AllocationSpecWithIndex |
| [`torch/nativert/executor/memory/GreedyBySize.h`](../../../../OSS/pytorch/torch/nativert/executor/memory/GreedyBySize.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/nativert/executor/memory/LayoutManager.cpp`](../../../../OSS/pytorch/torch/nativert/executor/memory/LayoutManager.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/nativert/executor/memory/LayoutManager.h`](../../../../OSS/pytorch/torch/nativert/executor/memory/LayoutManager.h) | C/C++ source/header; notable declarations: ExecutionFrame, ContiguousLayoutBuffer, ContiguousStorageImplBuffer, LayoutManagerState, LayoutManager, LayoutManagerGuard |
| [`torch/nativert/executor/memory/LayoutPlanner.cpp`](../../../../OSS/pytorch/torch/nativert/executor/memory/LayoutPlanner.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/nativert/executor/memory/LayoutPlanner.h`](../../../../OSS/pytorch/torch/nativert/executor/memory/LayoutPlanner.h) | C/C++ source/header; notable declarations: LayoutPlanner |
| [`torch/nativert/executor/memory/LayoutPlannerAlgorithm.h`](../../../../OSS/pytorch/torch/nativert/executor/memory/LayoutPlannerAlgorithm.h) | C/C++ source/header; notable declarations: AllocationLifetime, AllocationSpec, Allocation, LayoutPlan |
| [`torch/nativert/executor/memory/LayoutPlannerSettings.h`](../../../../OSS/pytorch/torch/nativert/executor/memory/LayoutPlannerSettings.h) | C/C++ source/header; notable declarations: LayoutPlannerAlgorithmType, LayoutManagerSettings, LayoutPlannerSettings |
| [`torch/nativert/executor/triton/CpuTritonKernelManager.cpp`](../../../../OSS/pytorch/torch/nativert/executor/triton/CpuTritonKernelManager.cpp) | C/C++ source/header; notable declarations: CpuLaunchParams, DlcloseDeleter, CpuTritonKernelManager |
| [`torch/nativert/executor/triton/CudaTritonKernelManager.cpp`](../../../../OSS/pytorch/torch/nativert/executor/triton/CudaTritonKernelManager.cpp) | C/C++ source/header; notable declarations: CudaLaunchParams, CudaKernelInputs, CudaTritonKernelManager |
| [`torch/nativert/executor/triton/TritonKernelManager.cpp`](../../../../OSS/pytorch/torch/nativert/executor/triton/TritonKernelManager.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/nativert/executor/triton/TritonKernelManager.h`](../../../../OSS/pytorch/torch/nativert/executor/triton/TritonKernelManager.h) | C/C++ source/header; notable declarations: GridDims, KernelInputParams, LaunchParams, KernelInputs, TritonKernelManager |
| [`torch/nativert/graph/Graph.cpp`](../../../../OSS/pytorch/torch/nativert/graph/Graph.cpp) | C/C++ source/header; notable declarations: Parser |
| [`torch/nativert/graph/Graph.h`](../../../../OSS/pytorch/torch/nativert/graph/Graph.h) | C/C++ source/header; notable declarations: Value, Type, Kind, CustomObjData, None, Graph, Node, NamedArgument |
| [`torch/nativert/graph/GraphPasses.cpp`](../../../../OSS/pytorch/torch/nativert/graph/GraphPasses.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/nativert/graph/GraphPasses.h`](../../../../OSS/pytorch/torch/nativert/graph/GraphPasses.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/nativert/graph/GraphSignature.cpp`](../../../../OSS/pytorch/torch/nativert/graph/GraphSignature.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/nativert/graph/GraphSignature.h`](../../../../OSS/pytorch/torch/nativert/graph/GraphSignature.h) | C/C++ source/header; notable declarations: GraphSignature |
| [`torch/nativert/graph/GraphUtils.cpp`](../../../../OSS/pytorch/torch/nativert/graph/GraphUtils.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/nativert/graph/GraphUtils.h`](../../../../OSS/pytorch/torch/nativert/graph/GraphUtils.h) | C/C++ source/header; notable declarations: Node |
| [`torch/nativert/graph/Serialization.cpp`](../../../../OSS/pytorch/torch/nativert/graph/Serialization.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/nativert/graph/Serialization.h`](../../../../OSS/pytorch/torch/nativert/graph/Serialization.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/nativert/graph/TensorMeta.cpp`](../../../../OSS/pytorch/torch/nativert/graph/TensorMeta.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/nativert/graph/TensorMeta.h`](../../../../OSS/pytorch/torch/nativert/graph/TensorMeta.h) | C/C++ source/header; notable declarations: TensorMeta |
| [`torch/nativert/graph/passes/SubgraphRewriter.cpp`](../../../../OSS/pytorch/torch/nativert/graph/passes/SubgraphRewriter.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/nativert/graph/passes/SubgraphRewriter.h`](../../../../OSS/pytorch/torch/nativert/graph/passes/SubgraphRewriter.h) | C/C++ source/header; notable declarations: Match, SubgraphMatcher, RewriteRule, SubgraphRewriter |
| [`torch/nativert/graph/passes/pass_manager/GraphPassRegistry.h`](../../../../OSS/pytorch/torch/nativert/graph/passes/pass_manager/GraphPassRegistry.h) | C/C++ source/header; notable declarations: GraphPass, GraphPassRegistry |
| [`torch/nativert/graph/passes/pass_manager/GraphPasses.cpp`](../../../../OSS/pytorch/torch/nativert/graph/passes/pass_manager/GraphPasses.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/nativert/graph/passes/pass_manager/GraphPasses.h`](../../../../OSS/pytorch/torch/nativert/graph/passes/pass_manager/GraphPasses.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/nativert/graph/passes/pass_manager/PassManager.cpp`](../../../../OSS/pytorch/torch/nativert/graph/passes/pass_manager/PassManager.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/nativert/graph/passes/pass_manager/PassManager.h`](../../../../OSS/pytorch/torch/nativert/graph/passes/pass_manager/PassManager.h) | C/C++ source/header; notable declarations: PassManagerOptions, GraphPassManager |
| [`torch/nativert/graph/passes/pass_manager/PassPipeline.h`](../../../../OSS/pytorch/torch/nativert/graph/passes/pass_manager/PassPipeline.h) | C/C++ source/header; notable declarations: GraphPassPipeline |
| [`torch/nativert/kernels/AutoFunctionalizeKernel.cpp`](../../../../OSS/pytorch/torch/nativert/kernels/AutoFunctionalizeKernel.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/nativert/kernels/AutoFunctionalizeKernel.h`](../../../../OSS/pytorch/torch/nativert/kernels/AutoFunctionalizeKernel.h) | C/C++ source/header; notable declarations: UnsafeAutoFunctionalizeKernel |
| [`torch/nativert/kernels/C10Kernel.cpp`](../../../../OSS/pytorch/torch/nativert/kernels/C10Kernel.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/nativert/kernels/C10Kernel.h`](../../../../OSS/pytorch/torch/nativert/kernels/C10Kernel.h) | C/C++ source/header; notable declarations: C10Kernel, SymIntOpKernel, SymBoolOpKernel, SymFloatOpKernel, ScalarBinaryOpKernel |
| [`torch/nativert/kernels/CallTorchBindKernel.cpp`](../../../../OSS/pytorch/torch/nativert/kernels/CallTorchBindKernel.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/nativert/kernels/CallTorchBindKernel.h`](../../../../OSS/pytorch/torch/nativert/kernels/CallTorchBindKernel.h) | C/C++ source/header; notable declarations: CallTorchBindKernel |
| [`torch/nativert/kernels/ETCallDelegateKernel.cpp`](../../../../OSS/pytorch/torch/nativert/kernels/ETCallDelegateKernel.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/nativert/kernels/ETCallDelegateKernel.h`](../../../../OSS/pytorch/torch/nativert/kernels/ETCallDelegateKernel.h) | C/C++ source/header; notable declarations: ETDelegateExecutor, ETCallDelegateKernel |
| [`torch/nativert/kernels/GeneratedNativeStaticDispatchKernels.cpp`](../../../../OSS/pytorch/torch/nativert/kernels/GeneratedNativeStaticDispatchKernels.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/nativert/kernels/GeneratedStaticDispatchKernels.cpp`](../../../../OSS/pytorch/torch/nativert/kernels/GeneratedStaticDispatchKernels.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/nativert/kernels/HigherOrderKernel.cpp`](../../../../OSS/pytorch/torch/nativert/kernels/HigherOrderKernel.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/nativert/kernels/HigherOrderKernel.h`](../../../../OSS/pytorch/torch/nativert/kernels/HigherOrderKernel.h) | C/C++ source/header; notable declarations: HigherOrderKernel, OpType |
| [`torch/nativert/kernels/KernelFactory.cpp`](../../../../OSS/pytorch/torch/nativert/kernels/KernelFactory.cpp) | C/C++ source/header; notable declarations: KernelFactoryRegistry |
| [`torch/nativert/kernels/KernelFactory.h`](../../../../OSS/pytorch/torch/nativert/kernels/KernelFactory.h) | C/C++ source/header; notable declarations: ConstFoldingExecution, ExecutionKernels, KernelFactoryHandler, KernelFactory |
| [`torch/nativert/kernels/KernelHandlerRegistry.cpp`](../../../../OSS/pytorch/torch/nativert/kernels/KernelHandlerRegistry.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/nativert/kernels/KernelHandlerRegistry.h`](../../../../OSS/pytorch/torch/nativert/kernels/KernelHandlerRegistry.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/nativert/kernels/KernelRegistry.cpp`](../../../../OSS/pytorch/torch/nativert/kernels/KernelRegistry.cpp) | C/C++ source/header; notable declarations: OpKernel_aten__to_copy |
| [`torch/nativert/kernels/KernelRegistry.h`](../../../../OSS/pytorch/torch/nativert/kernels/KernelRegistry.h) | C/C++ source/header; notable declarations: OpKernel_ |
| [`torch/nativert/kernels/NativeKernels.cpp`](../../../../OSS/pytorch/torch/nativert/kernels/NativeKernels.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/nativert/kernels/PrimKernelRegistry.cpp`](../../../../OSS/pytorch/torch/nativert/kernels/PrimKernelRegistry.cpp) | C/C++ source/header; notable declarations: OpKernel_prim_listpack, OpKernel_variadic_concat, OpKernel_variadic_stack |
| [`torch/nativert/kernels/PrimKernelRegistry.h`](../../../../OSS/pytorch/torch/nativert/kernels/PrimKernelRegistry.h) | C/C++ source/header; notable declarations: OpKernel_ |
| [`torch/nativert/kernels/TritonKernel.cpp`](../../../../OSS/pytorch/torch/nativert/kernels/TritonKernel.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/nativert/kernels/TritonKernel.h`](../../../../OSS/pytorch/torch/nativert/kernels/TritonKernel.h) | C/C++ source/header; notable declarations: TritonKernel |
| [`torch/nativert/python/Bindings.cpp`](../../../../OSS/pytorch/torch/nativert/python/Bindings.cpp) | C/C++ source/header; notable declarations: StubModelRunner |
| [`torch/nativert/python/Bindings.h`](../../../../OSS/pytorch/torch/nativert/python/Bindings.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/nested/__init__.py`](../../../../OSS/pytorch/torch/nested/__init__.py) | Python module; top-level: __all__, as_nested_tensor, to_padded_tensor, nested_tensor, narrow, nested_tensor_from_jagged, masked_select |
| [`torch/nested/_internal/__init__.py`](../../../../OSS/pytorch/torch/nested/_internal/__init__.py) | Python module |
| [`torch/nested/_internal/nested_int.py`](../../../../OSS/pytorch/torch/nested/_internal/nested_int.py) | Python module; top-level: __all__, _eq, _ge, NestedIntNode |
| [`torch/nested/_internal/nested_tensor.py`](../../../../OSS/pytorch/torch/nested/_internal/nested_tensor.py) | Python module; top-level: _tensor_id_counter, _tensor_symint_registry, get_tensor_symint, _get_sdpa_extreme_seqlen, _store_val_in_tensor, _load_val_from_tensor, _jagged_numel |
| [`torch/nested/_internal/ops.py`](../../../../OSS/pytorch/torch/nested/_internal/ops.py) | Python module; top-level: __all__, JAGGED_OPS_TABLE, _get_padding_value, _outer_to_inner_dim, _wrap_jagged_dim, _wrap_jagged_dims, check_schema |
| [`torch/nested/_internal/sdpa.py`](../../../../OSS/pytorch/torch/nested/_internal/sdpa.py) | Python module; top-level: log, _validate_sdpa_input, _check_batch_size_nested, _check_head_dim_size_flash_nested, _check_head_dim_size_cudnn_nested, _check_for_seq_len_0_and_consistent_head_dim_nested_helper, _… |
| [`torch/nn/__init__.py`](../../../../OSS/pytorch/torch/nn/__init__.py) | Python module; top-level: factory_kwargs |
| [`torch/nn/_reduction.py`](../../../../OSS/pytorch/torch/nn/_reduction.py) | Python module; top-level: get_enum, legacy_get_string, legacy_get_enum |
| [`torch/nn/attention/__init__.py`](../../../../OSS/pytorch/torch/nn/attention/__init__.py) | Python module; top-level: __all__, WARN_FOR_UNFUSED_KERNELS, _raise_kernel_warnings, _backend_names, _sdpa_kernel_uses_priority, _is_sdp_priority_order_active, _backend_from_string; This module contains functio… |
| [`torch/nn/attention/_cudnn.py`](../../../../OSS/pytorch/torch/nn/attention/_cudnn.py) | Python module; top-level: _CUDNN_MODULE_PATH, _INSTALL_FN, _MIN_FRONTEND_VERSION, _OverridesHandle, _FrontendVersionError, _ACTIVE_HANDLE, is_available; cuDNN SDPA served by the cuDNN frontend Python API. |
| [`torch/nn/attention/_fa3.py`](../../../../OSS/pytorch/torch/nn/attention/_fa3.py) | Python source: _FA3Handle, remove, _get_device_major, register_flash_attention_fa3, _fa3_import_module, _fa3_register_kernels, _fa3_common_support_error, _fa3_forward_support_error |
| [`torch/nn/attention/_fa4.py`](../../../../OSS/pytorch/torch/nn/attention/_fa4.py) | Python source: _FA4Handle, remove, _get_device_major, register_flash_attention_fa4, _fa4_import_module, _fa4_register_kernels, _fa4_common_support_error, _fa4_forward_support_error |
| [`torch/nn/attention/_registry.py`](../../../../OSS/pytorch/torch/nn/attention/_registry.py) | Python module; top-level: logger, FlashAttentionHandle, _RegisterFn, _FlashAttentionImpl, _FLASH_ATTENTION_IMPLS, _FLASH_ATTENTION_ACTIVE, register_flash_attention_impl; Registry for flash attention implementat… |
| [`torch/nn/attention/_utils.py`](../../../../OSS/pytorch/torch/nn/attention/_utils.py) | Python module; top-level: __all__, _empty_with_matching_layout, _input_requires_grad, _postprocess_flash_output, _calculate_scale, _validate_sdpa_input; Defines utilities for interacting with scaled_dot_product… |
| [`torch/nn/attention/bias.py`](../../../../OSS/pytorch/torch/nn/attention/bias.py) | Python module; top-level: __all__, CausalVariant, CausalBias, causal_upper_left, causal_lower_right; Defines bias subclasses that work with scaled_dot_product_attention |
| [`torch/nn/attention/experimental/__init__.py`](../../../../OSS/pytorch/torch/nn/attention/experimental/__init__.py) | Python module |
| [`torch/nn/attention/experimental/_paged_attention.py`](../../../../OSS/pytorch/torch/nn/attention/experimental/_paged_attention.py) | Python module; top-level: __all__, _cdiv, PagedAttention; This module implements Paged Attention on top of flex_attention. |
| [`torch/nn/attention/experimental/_scaled_dot_product_attention_quantized.py`](../../../../OSS/pytorch/torch/nn/attention/experimental/_scaled_dot_product_attention_quantized.py) | Python module; top-level: DescaleType, _validate_descale, _scaled_dot_product_attention_quantized; This operator implements FP8 scaled dot product attention using Flash Attention 3. |
| [`torch/nn/attention/flex_attention.py`](../../../../OSS/pytorch/torch/nn/attention/flex_attention.py) | Python module; top-level: _FLEX_ATTENTION_DISABLE_COMPILE_DEBUG, _BLOCK_MASK_TOO_SMALL_ERROR, _BLOCK_MASK_TOO_LARGE_ERROR, _WARNINGS_SHOWN, _warn_once, _validate_block_mask_shape, __all__; This module implement… |
| [`torch/nn/attention/varlen.py`](../../../../OSS/pytorch/torch/nn/attention/varlen.py) | Python module; top-level: log, __all__, _FLASH_ATTENTION_BACKEND, _CUDNN_ATTENTION_BACKEND, _CUDNN_SM100_FORWARD_LARGE_HEAD_DIMS, _CUDNN_SM100_BACKWARD_LARGE_HEAD_DIMS, _normalize_window_size; Variable-length a… |
| [`torch/nn/backends/__init__.py`](../../../../OSS/pytorch/torch/nn/backends/__init__.py) | Python module |
| [`torch/nn/backends/thnn.py`](../../../../OSS/pytorch/torch/nn/backends/thnn.py) | Python module; top-level: _get_thnn_function_backend |
| [`torch/nn/common_types.py`](../../../../OSS/pytorch/torch/nn/common_types.py) | Python module; top-level: T, _scalar_or_tuple_any_t, _scalar_or_tuple_1_t, _scalar_or_tuple_2_t, _scalar_or_tuple_3_t, _scalar_or_tuple_4_t, _scalar_or_tuple_5_t |
| [`torch/nn/cpp.py`](../../../../OSS/pytorch/torch/nn/cpp.py) | Python module; top-level: OrderedDictWrapper, ModuleWrapper; Functionality for Python &lt;-&gt; C++ frontend inter-op. |
| [`torch/nn/functional.py`](../../../../OSS/pytorch/torch/nn/functional.py) | Python module; top-level: ScalingAlgorithm, conv1d, conv2d, conv3d, conv_transpose1d, conv_transpose2d, conv_transpose3d; Functional interface. |
| [`torch/nn/functional.pyi.in`](../../../../OSS/pytorch/torch/nn/functional.pyi.in) | .in text/data; first record: from collections.abc import Callable, Sequence |
| [`torch/nn/grad.py`](../../../../OSS/pytorch/torch/nn/grad.py) | Python module; top-level: conv1d_input, conv1d_weight, conv2d_input, conv2d_weight, conv3d_input, conv3d_weight; Gradient interface. |
| [`torch/nn/init.py`](../../../../OSS/pytorch/torch/nn/init.py) | Python module; top-level: __all__, _R, _P, _NonlinearityType, _FanMode, _no_grad_uniform_, _no_grad_normal_; This file contains utilities for initializing neural network parameters. |
| [`torch/nn/intrinsic/__init__.py`](../../../../OSS/pytorch/torch/nn/intrinsic/__init__.py) | Python module; top-level: __all__ |
| [`torch/nn/intrinsic/modules/__init__.py`](../../../../OSS/pytorch/torch/nn/intrinsic/modules/__init__.py) | Python module; top-level: __all__ |
| [`torch/nn/intrinsic/modules/fused.py`](../../../../OSS/pytorch/torch/nn/intrinsic/modules/fused.py) | Python module; top-level: __all__ |
| [`torch/nn/intrinsic/qat/__init__.py`](../../../../OSS/pytorch/torch/nn/intrinsic/qat/__init__.py) | Python module |
| [`torch/nn/intrinsic/qat/modules/__init__.py`](../../../../OSS/pytorch/torch/nn/intrinsic/qat/modules/__init__.py) | Python module; top-level: __all__ |
| [`torch/nn/intrinsic/qat/modules/conv_fused.py`](../../../../OSS/pytorch/torch/nn/intrinsic/qat/modules/conv_fused.py) | Python module; top-level: __all__; Intrinsic QAT Modules. |
| [`torch/nn/intrinsic/qat/modules/linear_fused.py`](../../../../OSS/pytorch/torch/nn/intrinsic/qat/modules/linear_fused.py) | Python module; top-level: __all__; Intrinsic QAT Modules. |
| [`torch/nn/intrinsic/qat/modules/linear_relu.py`](../../../../OSS/pytorch/torch/nn/intrinsic/qat/modules/linear_relu.py) | Python module; top-level: __all__; Intrinsic QAT Modules. |
| [`torch/nn/intrinsic/quantized/__init__.py`](../../../../OSS/pytorch/torch/nn/intrinsic/quantized/__init__.py) | Python module; top-level: __all__ |
| [`torch/nn/intrinsic/quantized/dynamic/__init__.py`](../../../../OSS/pytorch/torch/nn/intrinsic/quantized/dynamic/__init__.py) | Python module |
| [`torch/nn/intrinsic/quantized/dynamic/modules/__init__.py`](../../../../OSS/pytorch/torch/nn/intrinsic/quantized/dynamic/modules/__init__.py) | Python module; top-level: __all__ |
| [`torch/nn/intrinsic/quantized/dynamic/modules/linear_relu.py`](../../../../OSS/pytorch/torch/nn/intrinsic/quantized/dynamic/modules/linear_relu.py) | Python module; top-level: __all__ |
| [`torch/nn/intrinsic/quantized/modules/__init__.py`](../../../../OSS/pytorch/torch/nn/intrinsic/quantized/modules/__init__.py) | Python module; top-level: __all__ |
| [`torch/nn/intrinsic/quantized/modules/bn_relu.py`](../../../../OSS/pytorch/torch/nn/intrinsic/quantized/modules/bn_relu.py) | Python module; top-level: __all__ |
| [`torch/nn/intrinsic/quantized/modules/conv_relu.py`](../../../../OSS/pytorch/torch/nn/intrinsic/quantized/modules/conv_relu.py) | Python module; top-level: __all__ |
| [`torch/nn/intrinsic/quantized/modules/linear_relu.py`](../../../../OSS/pytorch/torch/nn/intrinsic/quantized/modules/linear_relu.py) | Python module; top-level: __all__ |
| [`torch/nn/modules/__init__.py`](../../../../OSS/pytorch/torch/nn/modules/__init__.py) | Python module; top-level: __all__ |
| [`torch/nn/modules/_functions.py`](../../../../OSS/pytorch/torch/nn/modules/_functions.py) | Python module; top-level: SyncBatchNorm, CrossMapLRN2d, BackwardHookFunction |
| [`torch/nn/modules/activation.py`](../../../../OSS/pytorch/torch/nn/modules/activation.py) | Python module; top-level: __all__, Threshold, ReLU, RReLU, Hardtanh, ReLU6, Sigmoid |
| [`torch/nn/modules/adaptive.py`](../../../../OSS/pytorch/torch/nn/modules/adaptive.py) | Python module; top-level: __all__, _ASMoutput, AdaptiveLogSoftmaxWithLoss |
| [`torch/nn/modules/batchnorm.py`](../../../../OSS/pytorch/torch/nn/modules/batchnorm.py) | Python module; top-level: __all__, _NormBase, _BatchNorm, _LazyNormBase, BatchNorm1d, LazyBatchNorm1d, BatchNorm2d |
| [`torch/nn/modules/channelshuffle.py`](../../../../OSS/pytorch/torch/nn/modules/channelshuffle.py) | Python module; top-level: __all__, ChannelShuffle |
| [`torch/nn/modules/container.py`](../../../../OSS/pytorch/torch/nn/modules/container.py) | Python module; top-level: __all__, T, _V, _addindent, Container, Sequential, ModuleList |
| [`torch/nn/modules/conv.py`](../../../../OSS/pytorch/torch/nn/modules/conv.py) | Python module; top-level: __all__, convolution_notes, _ConvNd, Conv1d, Conv2d, Conv3d, _ConvTransposeNd |
| [`torch/nn/modules/distance.py`](../../../../OSS/pytorch/torch/nn/modules/distance.py) | Python module; top-level: __all__, PairwiseDistance, CosineSimilarity |
| [`torch/nn/modules/dropout.py`](../../../../OSS/pytorch/torch/nn/modules/dropout.py) | Python module; top-level: __all__, _DropoutNd, Dropout, Dropout1d, Dropout2d, Dropout3d, AlphaDropout |
| [`torch/nn/modules/flatten.py`](../../../../OSS/pytorch/torch/nn/modules/flatten.py) | Python module; top-level: __all__, Flatten, Unflatten |
| [`torch/nn/modules/fold.py`](../../../../OSS/pytorch/torch/nn/modules/fold.py) | Python module; top-level: __all__, Fold, Unfold |
| [`torch/nn/modules/instancenorm.py`](../../../../OSS/pytorch/torch/nn/modules/instancenorm.py) | Python module; top-level: __all__, _InstanceNorm, InstanceNorm1d, LazyInstanceNorm1d, InstanceNorm2d, LazyInstanceNorm2d, InstanceNorm3d |
| [`torch/nn/modules/lazy.py`](../../../../OSS/pytorch/torch/nn/modules/lazy.py) | Python module; top-level: __all__, _LazyProtocol, LazyModuleMixin |
| [`torch/nn/modules/linear.py`](../../../../OSS/pytorch/torch/nn/modules/linear.py) | Python module; top-level: __all__, Identity, Linear, NonDynamicallyQuantizableLinear, Bilinear, LazyLinear |
| [`torch/nn/modules/linear_cross_entropy.py`](../../../../OSS/pytorch/torch/nn/modules/linear_cross_entropy.py) | Python module; top-level: __all__, _make_empty, _make_zeros, _corrected_target, _neg_weight_target, _linear_cross_entropy_batch_chunked_setup_context, _ChunkViews |
| [`torch/nn/modules/linear_cross_entropy_options.py`](../../../../OSS/pytorch/torch/nn/modules/linear_cross_entropy_options.py) | Python module; top-level: __all__, _VALID_ACC_POLICIES, _auto_acc_policy, LinearCrossEntropyOptions |
| [`torch/nn/modules/loss.py`](../../../../OSS/pytorch/torch/nn/modules/loss.py) | Python module; top-level: __all__, _Loss, _WeightedLoss, L1Loss, NLLLoss, NLLLoss2d, PoissonNLLLoss |
| [`torch/nn/modules/module.py`](../../../../OSS/pytorch/torch/nn/modules/module.py) | Python module; top-level: __all__, _grad_t, T, _IncompatibleKeys, _addindent, _global_buffer_registration_hooks, _global_module_registration_hooks |
| [`torch/nn/modules/normalization.py`](../../../../OSS/pytorch/torch/nn/modules/normalization.py) | Python module; top-level: __all__, LocalResponseNorm, CrossMapLRN2d, _shape_t, LayerNorm, GroupNorm, RMSNorm |
| [`torch/nn/modules/padding.py`](../../../../OSS/pytorch/torch/nn/modules/padding.py) | Python module; top-level: __all__, _CircularPadNd, CircularPad1d, CircularPad2d, CircularPad3d, _ConstantPadNd, ConstantPad1d |
| [`torch/nn/modules/pixelshuffle.py`](../../../../OSS/pytorch/torch/nn/modules/pixelshuffle.py) | Python module; top-level: __all__, PixelShuffle, PixelUnshuffle |
| [`torch/nn/modules/pooling.py`](../../../../OSS/pytorch/torch/nn/modules/pooling.py) | Python module; top-level: __all__, _MaxPoolNd, MaxPool1d, MaxPool2d, MaxPool3d, _MaxUnpoolNd, MaxUnpool1d |
| [`torch/nn/modules/rnn.py`](../../../../OSS/pytorch/torch/nn/modules/rnn.py) | Python module; top-level: __all__, _rnn_impls, _apply_permutation, apply_permutation, RNNBase, RNN, LSTM |
| [`torch/nn/modules/sparse.py`](../../../../OSS/pytorch/torch/nn/modules/sparse.py) | Python module; top-level: __all__, Embedding, EmbeddingBag |
| [`torch/nn/modules/transformer.py`](../../../../OSS/pytorch/torch/nn/modules/transformer.py) | Python module; top-level: __all__, _generate_square_subsequent_mask, _get_seq_len, Transformer, TransformerEncoder, TransformerDecoder, TransformerEncoderLayer |
| [`torch/nn/modules/upsampling.py`](../../../../OSS/pytorch/torch/nn/modules/upsampling.py) | Python module; top-level: __all__, Upsample, UpsamplingNearest2d, UpsamplingBilinear2d |
| [`torch/nn/modules/utils.py`](../../../../OSS/pytorch/torch/nn/modules/utils.py) | Python module; top-level: __all__, _ntuple, _single, _pair, _triple, _quadruple, _reverse_repeat_tuple |
| [`torch/nn/parallel/__init__.py`](../../../../OSS/pytorch/torch/nn/parallel/__init__.py) | Python module; top-level: __all__, DistributedDataParallelCPU |
| [`torch/nn/parallel/_functions.py`](../../../../OSS/pytorch/torch/nn/parallel/_functions.py) | Python module; top-level: Broadcast, ReduceAddCoalesced, Gather, Scatter, _streams, _get_stream |
| [`torch/nn/parallel/comm.py`](../../../../OSS/pytorch/torch/nn/parallel/comm.py) | Python module; top-level: broadcast, broadcast_coalesced, reduce_add, reduce_add_coalesced, scatter, gather |
| [`torch/nn/parallel/data_parallel.py`](../../../../OSS/pytorch/torch/nn/parallel/data_parallel.py) | Python module; top-level: __all__, _check_balance, T, DataParallel, data_parallel |
| [`torch/nn/parallel/distributed.py`](../../../../OSS/pytorch/torch/nn/parallel/distributed.py) | Python module; top-level: RPC_AVAILABLE, _DEFAULT_BUCKET_CAP_MB, _MB_TO_BYTES, _BucketCapacityConfig, __all__, logger, _MixedPrecision |
| [`torch/nn/parallel/parallel_apply.py`](../../../../OSS/pytorch/torch/nn/parallel/parallel_apply.py) | Python module; top-level: __all__, get_a_var, parallel_apply |
| [`torch/nn/parallel/replicate.py`](../../../../OSS/pytorch/torch/nn/parallel/replicate.py) | Python module; top-level: __all__, _is_script_module, _is_script_method, _init_script_module, _is_jit_enabled, _replicatable_module, _broadcast_coalesced_reshape |
| [`torch/nn/parallel/scatter_gather.py`](../../../../OSS/pytorch/torch/nn/parallel/scatter_gather.py) | Python module; top-level: __all__, is_namedtuple, _is_namedtuple, T, scatter, scatter, scatter |
| [`torch/nn/parameter.py`](../../../../OSS/pytorch/torch/nn/parameter.py) | Python module; top-level: __all__, _ParameterMeta, Parameter, UninitializedTensorMixin, is_lazy, UninitializedParameter, _BufferMeta |
| [`torch/nn/parameter.pyi`](../../../../OSS/pytorch/torch/nn/parameter.pyi) | .pyi text/data; first record: from typing_extensions import TypeIs |
| [`torch/nn/qat/__init__.py`](../../../../OSS/pytorch/torch/nn/qat/__init__.py) | Python module; top-level: __all__; QAT Dynamic Modules. |
| [`torch/nn/qat/dynamic/__init__.py`](../../../../OSS/pytorch/torch/nn/qat/dynamic/__init__.py) | Python module; QAT Dynamic Modules. |
| [`torch/nn/qat/dynamic/modules/__init__.py`](../../../../OSS/pytorch/torch/nn/qat/dynamic/modules/__init__.py) | Python module; top-level: __all__ |
| [`torch/nn/qat/dynamic/modules/linear.py`](../../../../OSS/pytorch/torch/nn/qat/dynamic/modules/linear.py) | Python module; QAT Modules. |
| [`torch/nn/qat/modules/__init__.py`](../../../../OSS/pytorch/torch/nn/qat/modules/__init__.py) | Python module; top-level: __all__; QAT Modules. |
| [`torch/nn/qat/modules/conv.py`](../../../../OSS/pytorch/torch/nn/qat/modules/conv.py) | Python module; QAT Modules. |
| [`torch/nn/qat/modules/embedding_ops.py`](../../../../OSS/pytorch/torch/nn/qat/modules/embedding_ops.py) | Python module; top-level: __all__; QAT Modules. |
| [`torch/nn/qat/modules/linear.py`](../../../../OSS/pytorch/torch/nn/qat/modules/linear.py) | Python module; QAT Modules. |
| [`torch/nn/quantizable/__init__.py`](../../../../OSS/pytorch/torch/nn/quantizable/__init__.py) | Python module |
| [`torch/nn/quantizable/modules/__init__.py`](../../../../OSS/pytorch/torch/nn/quantizable/modules/__init__.py) | Python module; top-level: __all__ |
| [`torch/nn/quantizable/modules/activation.py`](../../../../OSS/pytorch/torch/nn/quantizable/modules/activation.py) | Python module; Quantizable Modules. |
| [`torch/nn/quantizable/modules/rnn.py`](../../../../OSS/pytorch/torch/nn/quantizable/modules/rnn.py) | Python module; Quantizable Modules. |
| [`torch/nn/quantized/__init__.py`](../../../../OSS/pytorch/torch/nn/quantized/__init__.py) | Python module; top-level: __all__ |
| [`torch/nn/quantized/_reference/__init__.py`](../../../../OSS/pytorch/torch/nn/quantized/_reference/__init__.py) | Python module |
| [`torch/nn/quantized/_reference/modules/__init__.py`](../../../../OSS/pytorch/torch/nn/quantized/_reference/modules/__init__.py) | Python module; top-level: __all__; Quantized Reference Modules. |
| [`torch/nn/quantized/_reference/modules/conv.py`](../../../../OSS/pytorch/torch/nn/quantized/_reference/modules/conv.py) | Python module; Quantized Reference Modules. |
| [`torch/nn/quantized/_reference/modules/linear.py`](../../../../OSS/pytorch/torch/nn/quantized/_reference/modules/linear.py) | Python module; Quantized Reference Modules. |
| [`torch/nn/quantized/_reference/modules/rnn.py`](../../../../OSS/pytorch/torch/nn/quantized/_reference/modules/rnn.py) | Python module; Quantized Reference Modules. |
| [`torch/nn/quantized/_reference/modules/sparse.py`](../../../../OSS/pytorch/torch/nn/quantized/_reference/modules/sparse.py) | Python module; Quantized Reference Modules. |
| [`torch/nn/quantized/_reference/modules/utils.py`](../../../../OSS/pytorch/torch/nn/quantized/_reference/modules/utils.py) | Python module; Quantized Reference Modules. |
| [`torch/nn/quantized/dynamic/__init__.py`](../../../../OSS/pytorch/torch/nn/quantized/dynamic/__init__.py) | Python module |
| [`torch/nn/quantized/dynamic/modules/__init__.py`](../../../../OSS/pytorch/torch/nn/quantized/dynamic/modules/__init__.py) | Python module; top-level: __all__; Quantized Dynamic Modules. |
| [`torch/nn/quantized/dynamic/modules/conv.py`](../../../../OSS/pytorch/torch/nn/quantized/dynamic/modules/conv.py) | Python module; top-level: __all__; Quantized Dynamic Modules. |
| [`torch/nn/quantized/dynamic/modules/linear.py`](../../../../OSS/pytorch/torch/nn/quantized/dynamic/modules/linear.py) | Python module; Quantized Dynamic Modules. |
| [`torch/nn/quantized/dynamic/modules/rnn.py`](../../../../OSS/pytorch/torch/nn/quantized/dynamic/modules/rnn.py) | Python module; top-level: __all__; Quantized Dynamic Modules. |
| [`torch/nn/quantized/functional.py`](../../../../OSS/pytorch/torch/nn/quantized/functional.py) | Python module; nn.quantized.functional. |
| [`torch/nn/quantized/modules/__init__.py`](../../../../OSS/pytorch/torch/nn/quantized/modules/__init__.py) | Python module; top-level: __all__; Quantized Modules. |
| [`torch/nn/quantized/modules/activation.py`](../../../../OSS/pytorch/torch/nn/quantized/modules/activation.py) | Python module; Quantized Modules. |
| [`torch/nn/quantized/modules/batchnorm.py`](../../../../OSS/pytorch/torch/nn/quantized/modules/batchnorm.py) | Python module; Quantized Modules. |
| [`torch/nn/quantized/modules/conv.py`](../../../../OSS/pytorch/torch/nn/quantized/modules/conv.py) | Python module; top-level: __all__; Quantized Modules. |
| [`torch/nn/quantized/modules/dropout.py`](../../../../OSS/pytorch/torch/nn/quantized/modules/dropout.py) | Python module; top-level: __all__; Quantized Modules. |
| [`torch/nn/quantized/modules/embedding_ops.py`](../../../../OSS/pytorch/torch/nn/quantized/modules/embedding_ops.py) | Python module; top-level: __all__; Quantized Modules. |
| [`torch/nn/quantized/modules/functional_modules.py`](../../../../OSS/pytorch/torch/nn/quantized/modules/functional_modules.py) | Python module; top-level: __all__; Quantized Modules. |
| [`torch/nn/quantized/modules/linear.py`](../../../../OSS/pytorch/torch/nn/quantized/modules/linear.py) | Python module; top-level: __all__; Quantized Modules. |
| [`torch/nn/quantized/modules/normalization.py`](../../../../OSS/pytorch/torch/nn/quantized/modules/normalization.py) | Python module; top-level: __all__; Quantized Modules. |
| [`torch/nn/quantized/modules/rnn.py`](../../../../OSS/pytorch/torch/nn/quantized/modules/rnn.py) | Python module; Quantized Modules. |
| [`torch/nn/quantized/modules/utils.py`](../../../../OSS/pytorch/torch/nn/quantized/modules/utils.py) | Python module; Quantized Modules. |
| [`torch/nn/utils/__init__.py`](../../../../OSS/pytorch/torch/nn/utils/__init__.py) | Python module; top-level: __all__ |
| [`torch/nn/utils/_deprecation_utils.py`](../../../../OSS/pytorch/torch/nn/utils/_deprecation_utils.py) | Python module; top-level: _MESSAGE_TEMPLATE, lazy_deprecated_import |
| [`torch/nn/utils/_expanded_weights/__init__.py`](../../../../OSS/pytorch/torch/nn/utils/_expanded_weights/__init__.py) | Python module; top-level: __all__ |
| [`torch/nn/utils/_expanded_weights/conv_expanded_weights.py`](../../../../OSS/pytorch/torch/nn/utils/_expanded_weights/conv_expanded_weights.py) | Python module; top-level: _P, _R, ConvPerSampleGrad |
| [`torch/nn/utils/_expanded_weights/conv_utils.py`](../../../../OSS/pytorch/torch/nn/utils/_expanded_weights/conv_utils.py) | Python module; top-level: THRESHOLD, conv_picker, conv_args_and_kwargs, conv_normalizer, conv_input_for_string_padding, int_padding_for_string_padding, conv_padding_for_same |
| [`torch/nn/utils/_expanded_weights/embedding_expanded_weights.py`](../../../../OSS/pytorch/torch/nn/utils/_expanded_weights/embedding_expanded_weights.py) | Python module; top-level: EmbeddingPerSampleGrad |
| [`torch/nn/utils/_expanded_weights/expanded_weights_impl.py`](../../../../OSS/pytorch/torch/nn/utils/_expanded_weights/expanded_weights_impl.py) | Python module; top-level: HANDLED_FUNCTIONS, aten, expanded_weights_rnn_decomps, batch_second, allow_smaller_batches, setup_rnn, implements_per_sample_grads |
| [`torch/nn/utils/_expanded_weights/expanded_weights_utils.py`](../../../../OSS/pytorch/torch/nn/utils/_expanded_weights/expanded_weights_utils.py) | Python module; top-level: is_batch_first, standard_kwargs, forward_helper, _check_and_unexpand_args, maybe_scale_by_batch_size, set_grad_sample_if_exists, unpack_expanded_weight_or_tensor |
| [`torch/nn/utils/_expanded_weights/group_norm_expanded_weights.py`](../../../../OSS/pytorch/torch/nn/utils/_expanded_weights/group_norm_expanded_weights.py) | Python module; top-level: GroupNormPerSampleGrad |
| [`torch/nn/utils/_expanded_weights/instance_norm_expanded_weights.py`](../../../../OSS/pytorch/torch/nn/utils/_expanded_weights/instance_norm_expanded_weights.py) | Python module; top-level: InstanceNormPerSampleGrad |
| [`torch/nn/utils/_expanded_weights/layer_norm_expanded_weights.py`](../../../../OSS/pytorch/torch/nn/utils/_expanded_weights/layer_norm_expanded_weights.py) | Python module; top-level: LayerNormPerSampleGrad |
| [`torch/nn/utils/_expanded_weights/linear_expanded_weights.py`](../../../../OSS/pytorch/torch/nn/utils/_expanded_weights/linear_expanded_weights.py) | Python module; top-level: LinearPerSampleGrad |
| [`torch/nn/utils/_named_member_accessor.py`](../../../../OSS/pytorch/torch/nn/utils/_named_member_accessor.py) | Python module; top-level: _MISSING, set_tensor, swap_tensor, swap_submodule, NamedMemberAccessor |
| [`torch/nn/utils/_per_sample_grad.py`](../../../../OSS/pytorch/torch/nn/utils/_per_sample_grad.py) | Python module; top-level: call_for_per_sample_grads |
| [`torch/nn/utils/clip_grad.py`](../../../../OSS/pytorch/torch/nn/utils/clip_grad.py) | Python module; top-level: __all__, _tensor_or_tensors, _P, _R, _no_grad, _get_total_norm, _clip_grads_with_norm_ |
| [`torch/nn/utils/convert_parameters.py`](../../../../OSS/pytorch/torch/nn/utils/convert_parameters.py) | Python module; top-level: parameters_to_vector, vector_to_parameters, _check_param_device |
| [`torch/nn/utils/fusion.py`](../../../../OSS/pytorch/torch/nn/utils/fusion.py) | Python module; top-level: __all__, ConvT, LinearT, fuse_conv_bn_eval, fuse_conv_bn_weights, fuse_linear_bn_eval, fuse_linear_bn_weights |
| [`torch/nn/utils/init.py`](../../../../OSS/pytorch/torch/nn/utils/init.py) | Python module; top-level: skip_init |
| [`torch/nn/utils/memory_format.py`](../../../../OSS/pytorch/torch/nn/utils/memory_format.py) | Python module; top-level: _M, convert_conv2d_weight_memory_format, convert_conv3d_weight_memory_format, __all__ |
| [`torch/nn/utils/parametrizations.py`](../../../../OSS/pytorch/torch/nn/utils/parametrizations.py) | Python module; top-level: __all__, _is_orthogonal, _make_orthogonal, _OrthMaps, _Orthogonal, orthogonal, _WeightNorm |
| [`torch/nn/utils/parametrize.py`](../../../../OSS/pytorch/torch/nn/utils/parametrize.py) | Python module; top-level: __all__, _cache_enabled, _cache, cached, _register_parameter_or_buffer, _maybe_set, ParametrizationList |
| [`torch/nn/utils/prune.py`](../../../../OSS/pytorch/torch/nn/utils/prune.py) | Python module; top-level: BasePruningMethod, PruningContainer, Identity, RandomUnstructured, L1Unstructured, RandomStructured, LnStructured; Pruning methods. |
| [`torch/nn/utils/rnn.py`](../../../../OSS/pytorch/torch/nn/utils/rnn.py) | Python module; top-level: __all__, _T, _R, PackedSequence_, bind, PackedSequence, _packed_sequence_init_args |
| [`torch/nn/utils/spectral_norm.py`](../../../../OSS/pytorch/torch/nn/utils/spectral_norm.py) | Python module; top-level: __all__, SpectralNorm, SpectralNormLoadStateDictPreHook, SpectralNormStateDictHook, T_module, spectral_norm, remove_spectral_norm; Spectral Normalization from https://arxiv.org/abs/180… |
| [`torch/nn/utils/stateless.py`](../../../../OSS/pytorch/torch/nn/utils/stateless.py) | Python module; top-level: __all__, _untie_named_tensors_map, _reparametrize_module, functional_call, _functional_call |
| [`torch/nn/utils/weight_norm.py`](../../../../OSS/pytorch/torch/nn/utils/weight_norm.py) | Python module; top-level: __all__, WeightNorm, T_module, weight_norm, remove_weight_norm; Weight Normalization from https://arxiv.org/abs/1602.07868. |
| [`torch/numa/__init__.py`](../../../../OSS/pytorch/torch/numa/__init__.py) | Python module |
| [`torch/numa/binding.py`](../../../../OSS/pytorch/torch/numa/binding.py) | Python module; top-level: __all__, logger, AffinityMode, NumaOptions, _maybe_wrap_command_args_with_numa_binding, _TParams, _TReturn; In NUMA (Non-Uniform Memory Access) systems, accessing memory on remote NUMA… |

</details>

<!-- OSS_CURRICULUM_BACKLINKS:v1 -->
## Curriculum connections

These readings connect the implementation in this component to its theory and practice. Use the source line in each reading to follow the same behavior back into code.

### Original readings and projects
- [Week 07: Python transformer mathematics and reference operations](../../../originals/edge-inference-roadmap/weeks/week-07.md)
- [Module 11 — Modules, Parameters, Buffers, Hooks, and State](../../../originals/pytorch-systems-and-deployment-curriculum/modules/11-modules-parameters-buffers-hooks-and-state.md)
- [Module 20 — Transformer in PyTorch](../../../originals/pytorch-systems-and-deployment-curriculum/modules/20-transformer-in-pytorch.md)
- [Module 21 — Attention, KV Cache, and the PyTorch Bridge](../../../originals/pytorch-systems-and-deployment-curriculum/modules/21-attention-kv-cache-and-pytorch-bridge.md)
- [Module 23 — Torchtune Recipes and Fine-Tuning](../../../originals/pytorch-systems-and-deployment-curriculum/modules/23-torchtune-recipes-and-finetuning.md)
- [Module 25 — Torchvision and Vision Model Engineering](../../../originals/pytorch-systems-and-deployment-curriculum/modules/25-torchvision-and-vision-model-engineering.md)
- [Module 26 — TorchAudio, TorchCodec, and Streaming Audio](../../../originals/pytorch-systems-and-deployment-curriculum/modules/26-torchaudio-and-streaming-audio.md)
- [Module 44 — DistributedDataParallel](../../../originals/pytorch-systems-and-deployment-curriculum/modules/44-distributed-data-parallel.md)
- [Module 61 — PyTorch Contribution Engineering](../../../originals/pytorch-systems-and-deployment-curriculum/modules/61-pytorch-contribution-engineering.md)
- [Project 02 — PyTorch Transformer Engine](../../../originals/pytorch-systems-and-deployment-curriculum/projects/02-pytorch-transformer-engine.md)
- [Project 04 — Distributed Systems Dossier](../../../originals/pytorch-systems-and-deployment-curriculum/projects/04-distributed-systems-dossier.md)

### Combined weekly plans
- [Week 04: Autograd, RAII and the first case study](../../../weeks/week-04.md)
- [Week 05: Checkpoints, CMake and model-state discipline](../../../weeks/week-05.md)
- [Week 07: One reference Transformer](../../../weeks/week-07.md)
- [Week 08: Positions, GQA and cached decoding](../../../weeks/week-08.md)
- [Week 09: Checkpoint parity and a small C++ forward path](../../../weeks/week-09.md)
- [Week 21: Online softmax and efficient attention](../../../weeks/week-21.md)
- [Week 27: DDP, sharding and failure recovery](../../../weeks/week-27.md)
- [Week 32: Architecture breadth and one focused model port](../../../weeks/week-32.md)
- [Week 35: One upstream-quality contribution](../../../weeks/week-35.md)
- [Week 36: Buffer 3 — deployment and contribution repairs](../../../weeks/week-36.md)
- [Week 38: Portfolio, interviews and systems explanations](../../../weeks/week-38.md)
- [Week 39: Final assessment and the next specialization](../../../weeks/week-39.md)
