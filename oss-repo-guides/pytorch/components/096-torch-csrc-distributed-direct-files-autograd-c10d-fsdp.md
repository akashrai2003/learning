# Component 096: torch/csrc/distributed / direct files, autograd, c10d, fsdp

> **Pinned snapshot:** [`ec57b6910b07`](https://github.com/pytorch/pytorch/tree/ec57b6910b07c180a33fc6ad614effe5e9772ffd) · **Assigned tracked files:** 260 · **Common types:** `.cpp` 111, `.hpp` 94, `.h` 34, `.cu` 16, `.cuh` 4, `.hip` 1

## Responsibility and collaboration

The torch tree contains Python APIs, compiler/export/distributed systems and C++ bindings. Public behavior typically crosses into ATen/c10; matching tests and docs define compatibility expectations.

**Exact scope:** `torch/csrc/distributed`, `torch/csrc/distributed/autograd`, `torch/csrc/distributed/autograd/context`, `torch/csrc/distributed/autograd/engine`, `torch/csrc/distributed/autograd/functions`, `torch/csrc/distributed/autograd/rpc_messages`, `torch/csrc/distributed/c10d`, `torch/csrc/distributed/c10d/control_plane`, `torch/csrc/distributed/c10d/cuda`, `torch/csrc/distributed/c10d/cuda/cutlass/gemm/kernel`, `torch/csrc/distributed/c10d/gloo`, `torch/csrc/distributed/c10d/hip`, `torch/csrc/distributed/c10d/hooks`, `torch/csrc/distributed/c10d/lazy`, `torch/csrc/distributed/c10d/nccl`, `torch/csrc/distributed/c10d/nccl2`; further path groups are listed below. Each path in the ledger is assigned to this guide exactly once.



## Subsystem flow and neighboring code

**Distributed native runtime flow:** The Python distributed API delegates to native bindings and c10d/RPC objects. Follow construction and backend registration → process-group/store/worker state → collective/RPC operation → completion/error/timeout and teardown. Tensor/autograd integrations add synchronization and lifetime constraints. Cross-reference the Python distributed API and test harness; preserve ordering, shutdown and device-stream semantics.

**Scope-specific walk:** Native distributed components include distributed autograd, c10d and FSDP support. Follow Python binding/registration into ProcessGroup or reducer state, collective scheduling and completion/error paths; distributed autograd adds graph/task ownership and FSDP adds sharding/communication state. Compare tests in 046–047 and Python frontends 101–102.

Use the exact-scope list and role hints below to map its owned files; confirm call edges in the source because directory co-location alone does not establish a runtime dependency. Neighboring routes: [046](../components/046-test-distributed-direct-files-composable-pycute-shard-more.md), [047](../components/047-test-distributed-tensor.md), [097](../components/097-torch-csrc-distributed-rpc.md), [101](../components/101-torch-distributed-direct-files-backends-composable-hooks-more.md), [102](../components/102-torch-distributed-optim-pipelining-rpc-tensor.md), [034](../components/034-test-cpp.md) and the matching phase in [repo traversal Phase 9](../README.md#phase-9). These links connect the scope to the generator/runtime/test boundaries; they are not inferred ownership claims.



**Line anchors to open first:**

- [`torch/csrc/distributed/Placement.h` — class/struct Placement](<../../../../OSS/pytorch/torch/csrc/distributed/Placement.h#L14>) · [pinned upstream](https://github.com/pytorch/pytorch/blob/ec57b6910b07c180a33fc6ad614effe5e9772ffd/torch/csrc/distributed/Placement.h#L14)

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
| [`torch/csrc/distributed/Placement.h`](../../../../OSS/pytorch/torch/csrc/distributed/Placement.h) | C/C++ source/header; notable declarations: Placement, Shard, StridedShard, Replicate, Partial |
| [`torch/csrc/distributed/autograd/autograd.cpp`](../../../../OSS/pytorch/torch/csrc/distributed/autograd/autograd.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/distributed/autograd/autograd.h`](../../../../OSS/pytorch/torch/csrc/distributed/autograd/autograd.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/distributed/autograd/context/container.cpp`](../../../../OSS/pytorch/torch/csrc/distributed/autograd/context/container.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/distributed/autograd/context/container.h`](../../../../OSS/pytorch/torch/csrc/distributed/autograd/context/container.h) | C/C++ source/header; notable declarations: TORCH_API, alignas |
| [`torch/csrc/distributed/autograd/context/context.cpp`](../../../../OSS/pytorch/torch/csrc/distributed/autograd/context/context.cpp) | C/C++ source/header; notable declarations: State |
| [`torch/csrc/distributed/autograd/context/context.h`](../../../../OSS/pytorch/torch/csrc/distributed/autograd/context/context.h) | C/C++ source/header; notable declarations: RecvRpcBackward, TORCH_API |
| [`torch/csrc/distributed/autograd/engine/dist_engine.cpp`](../../../../OSS/pytorch/torch/csrc/distributed/autograd/engine/dist_engine.cpp) | C/C++ source/header; notable declarations: DistAccumulateGradCaptureHook |
| [`torch/csrc/distributed/autograd/engine/dist_engine.h`](../../../../OSS/pytorch/torch/csrc/distributed/autograd/engine/dist_engine.h) | C/C++ source/header; notable declarations: BackwardPassCleanupGuard, TORCH_API |
| [`torch/csrc/distributed/autograd/functions/recvrpc_backward.cpp`](../../../../OSS/pytorch/torch/csrc/distributed/autograd/functions/recvrpc_backward.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/distributed/autograd/functions/recvrpc_backward.h`](../../../../OSS/pytorch/torch/csrc/distributed/autograd/functions/recvrpc_backward.h) | C/C++ source/header; notable declarations: DistAutogradContext, TORCH_API |
| [`torch/csrc/distributed/autograd/functions/sendrpc_backward.cpp`](../../../../OSS/pytorch/torch/csrc/distributed/autograd/functions/sendrpc_backward.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/distributed/autograd/functions/sendrpc_backward.h`](../../../../OSS/pytorch/torch/csrc/distributed/autograd/functions/sendrpc_backward.h) | C/C++ source/header; notable declarations: TORCH_API |
| [`torch/csrc/distributed/autograd/init.cpp`](../../../../OSS/pytorch/torch/csrc/distributed/autograd/init.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/distributed/autograd/python_autograd.h`](../../../../OSS/pytorch/torch/csrc/distributed/autograd/python_autograd.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/distributed/autograd/rpc_messages/autograd_metadata.cpp`](../../../../OSS/pytorch/torch/csrc/distributed/autograd/rpc_messages/autograd_metadata.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/distributed/autograd/rpc_messages/autograd_metadata.h`](../../../../OSS/pytorch/torch/csrc/distributed/autograd/rpc_messages/autograd_metadata.h) | C/C++ source/header; notable declarations: TORCH_API |
| [`torch/csrc/distributed/autograd/rpc_messages/cleanup_autograd_context_req.cpp`](../../../../OSS/pytorch/torch/csrc/distributed/autograd/rpc_messages/cleanup_autograd_context_req.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/distributed/autograd/rpc_messages/cleanup_autograd_context_req.h`](../../../../OSS/pytorch/torch/csrc/distributed/autograd/rpc_messages/cleanup_autograd_context_req.h) | C/C++ source/header; notable declarations: TORCH_API |
| [`torch/csrc/distributed/autograd/rpc_messages/cleanup_autograd_context_resp.cpp`](../../../../OSS/pytorch/torch/csrc/distributed/autograd/rpc_messages/cleanup_autograd_context_resp.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/distributed/autograd/rpc_messages/cleanup_autograd_context_resp.h`](../../../../OSS/pytorch/torch/csrc/distributed/autograd/rpc_messages/cleanup_autograd_context_resp.h) | C/C++ source/header; notable declarations: TORCH_API |
| [`torch/csrc/distributed/autograd/rpc_messages/propagate_gradients_req.cpp`](../../../../OSS/pytorch/torch/csrc/distributed/autograd/rpc_messages/propagate_gradients_req.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/distributed/autograd/rpc_messages/propagate_gradients_req.h`](../../../../OSS/pytorch/torch/csrc/distributed/autograd/rpc_messages/propagate_gradients_req.h) | C/C++ source/header; notable declarations: TORCH_API |
| [`torch/csrc/distributed/autograd/rpc_messages/propagate_gradients_resp.cpp`](../../../../OSS/pytorch/torch/csrc/distributed/autograd/rpc_messages/propagate_gradients_resp.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/distributed/autograd/rpc_messages/propagate_gradients_resp.h`](../../../../OSS/pytorch/torch/csrc/distributed/autograd/rpc_messages/propagate_gradients_resp.h) | C/C++ source/header; notable declarations: TORCH_API |
| [`torch/csrc/distributed/autograd/rpc_messages/rpc_with_autograd.cpp`](../../../../OSS/pytorch/torch/csrc/distributed/autograd/rpc_messages/rpc_with_autograd.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/distributed/autograd/rpc_messages/rpc_with_autograd.h`](../../../../OSS/pytorch/torch/csrc/distributed/autograd/rpc_messages/rpc_with_autograd.h) | C/C++ source/header; notable declarations: TORCH_API |
| [`torch/csrc/distributed/autograd/rpc_messages/rpc_with_profiling_req.cpp`](../../../../OSS/pytorch/torch/csrc/distributed/autograd/rpc_messages/rpc_with_profiling_req.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/distributed/autograd/rpc_messages/rpc_with_profiling_req.h`](../../../../OSS/pytorch/torch/csrc/distributed/autograd/rpc_messages/rpc_with_profiling_req.h) | C/C++ source/header; notable declarations: TORCH_API |
| [`torch/csrc/distributed/autograd/rpc_messages/rpc_with_profiling_resp.cpp`](../../../../OSS/pytorch/torch/csrc/distributed/autograd/rpc_messages/rpc_with_profiling_resp.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/distributed/autograd/rpc_messages/rpc_with_profiling_resp.h`](../../../../OSS/pytorch/torch/csrc/distributed/autograd/rpc_messages/rpc_with_profiling_resp.h) | C/C++ source/header; notable declarations: TORCH_API |
| [`torch/csrc/distributed/autograd/rpc_messages/rref_backward_req.cpp`](../../../../OSS/pytorch/torch/csrc/distributed/autograd/rpc_messages/rref_backward_req.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/distributed/autograd/rpc_messages/rref_backward_req.h`](../../../../OSS/pytorch/torch/csrc/distributed/autograd/rpc_messages/rref_backward_req.h) | C/C++ source/header; notable declarations: TORCH_API |
| [`torch/csrc/distributed/autograd/rpc_messages/rref_backward_resp.cpp`](../../../../OSS/pytorch/torch/csrc/distributed/autograd/rpc_messages/rref_backward_resp.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/distributed/autograd/rpc_messages/rref_backward_resp.h`](../../../../OSS/pytorch/torch/csrc/distributed/autograd/rpc_messages/rref_backward_resp.h) | C/C++ source/header; notable declarations: TORCH_API |
| [`torch/csrc/distributed/autograd/utils.cpp`](../../../../OSS/pytorch/torch/csrc/distributed/autograd/utils.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/distributed/autograd/utils.h`](../../../../OSS/pytorch/torch/csrc/distributed/autograd/utils.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/distributed/c10d/Backend.cpp`](../../../../OSS/pytorch/torch/csrc/distributed/c10d/Backend.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/distributed/c10d/Backend.hpp`](../../../../OSS/pytorch/torch/csrc/distributed/c10d/Backend.hpp) | C/C++ source/header; notable declarations: ErrorType, ForwardingGuard, TORCH_API, CopyResetPyObjectSlot, TargetTraits |
| [`torch/csrc/distributed/c10d/Backoff.cpp`](../../../../OSS/pytorch/torch/csrc/distributed/c10d/Backoff.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/distributed/c10d/Backoff.hpp`](../../../../OSS/pytorch/torch/csrc/distributed/c10d/Backoff.hpp) | C/C++ source/header; notable declarations: TORCH_API |
| [`torch/csrc/distributed/c10d/FakeProcessGroup.hpp`](../../../../OSS/pytorch/torch/csrc/distributed/c10d/FakeProcessGroup.hpp) | C/C++ source/header; notable declarations: FakeWork |
| [`torch/csrc/distributed/c10d/FakeStore.hpp`](../../../../OSS/pytorch/torch/csrc/distributed/c10d/FakeStore.hpp) | C/C++ source/header; notable declarations: FakeStore |
| [`torch/csrc/distributed/c10d/FileStore.cpp`](../../../../OSS/pytorch/torch/csrc/distributed/c10d/FileStore.cpp) | C/C++ source/header; notable declarations: Lock, File |
| [`torch/csrc/distributed/c10d/FileStore.hpp`](../../../../OSS/pytorch/torch/csrc/distributed/c10d/FileStore.hpp) | C/C++ source/header; notable declarations: TORCH_API |
| [`torch/csrc/distributed/c10d/FlightRecorder.cpp`](../../../../OSS/pytorch/torch/csrc/distributed/c10d/FlightRecorder.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/distributed/c10d/FlightRecorder.hpp`](../../../../OSS/pytorch/torch/csrc/distributed/c10d/FlightRecorder.hpp) | C/C++ source/header; notable declarations: TORCH_API, FlightRecorder, Entry, TraceIdentifier |
| [`torch/csrc/distributed/c10d/FlightRecorderCuda.cpp`](../../../../OSS/pytorch/torch/csrc/distributed/c10d/FlightRecorderCuda.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/distributed/c10d/FlightRecorderDetail.hpp`](../../../../OSS/pytorch/torch/csrc/distributed/c10d/FlightRecorderDetail.hpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/distributed/c10d/Functional.cpp`](../../../../OSS/pytorch/torch/csrc/distributed/c10d/Functional.cpp) | C/C++ source/header; notable declarations: BatchP2P, Isend, Irecv, _c10d_functional, _c10d_functional_autograd, _dtensor |
| [`torch/csrc/distributed/c10d/Functional.hpp`](../../../../OSS/pytorch/torch/csrc/distributed/c10d/Functional.hpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/distributed/c10d/GroupRegistry.cpp`](../../../../OSS/pytorch/torch/csrc/distributed/c10d/GroupRegistry.cpp) | C/C++ source/header; notable declarations: GroupRegistry |
| [`torch/csrc/distributed/c10d/GroupRegistry.hpp`](../../../../OSS/pytorch/torch/csrc/distributed/c10d/GroupRegistry.hpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/distributed/c10d/HashStore.cpp`](../../../../OSS/pytorch/torch/csrc/distributed/c10d/HashStore.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/distributed/c10d/HashStore.hpp`](../../../../OSS/pytorch/torch/csrc/distributed/c10d/HashStore.hpp) | C/C++ source/header; notable declarations: TORCH_API |
| [`torch/csrc/distributed/c10d/Hooks.hpp`](../../../../OSS/pytorch/torch/csrc/distributed/c10d/Hooks.hpp) | C/C++ source/header; notable declarations: ProcessGroup, HookOpName, PreHookArgs, PostHookArgs |
| [`torch/csrc/distributed/c10d/NCCLCommRegistrationHook.cpp`](../../../../OSS/pytorch/torch/csrc/distributed/c10d/NCCLCommRegistrationHook.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/distributed/c10d/NCCLCommRegistrationHook.hpp`](../../../../OSS/pytorch/torch/csrc/distributed/c10d/NCCLCommRegistrationHook.hpp) | C/C++ source/header; notable declarations: NCCLCommRegistrationHooks |
| [`torch/csrc/distributed/c10d/NCCLCommon.cpp`](../../../../OSS/pytorch/torch/csrc/distributed/c10d/NCCLCommon.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/distributed/c10d/NCCLCommon.hpp`](../../../../OSS/pytorch/torch/csrc/distributed/c10d/NCCLCommon.hpp) | C/C++ source/header; notable declarations: ErrorHandlingMode, TensorShelf, TORCH_API |
| [`torch/csrc/distributed/c10d/NCCLUtils.cpp`](../../../../OSS/pytorch/torch/csrc/distributed/c10d/NCCLUtils.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/distributed/c10d/NCCLUtils.hpp`](../../../../OSS/pytorch/torch/csrc/distributed/c10d/NCCLUtils.hpp) | C/C++ source/header; notable declarations: NCCLComm, ncclRedOpRAII |
| [`torch/csrc/distributed/c10d/NanCheck.cpp`](../../../../OSS/pytorch/torch/csrc/distributed/c10d/NanCheck.cpp) | C/C++ source/header; notable declarations: c10d |
| [`torch/csrc/distributed/c10d/NanCheck.cu`](../../../../OSS/pytorch/torch/csrc/distributed/c10d/NanCheck.cu) | CUDA source/header; notable declarations: CheckBytePack, HasNanFP8x8, c10d |
| [`torch/csrc/distributed/c10d/NanCheck.hpp`](../../../../OSS/pytorch/torch/csrc/distributed/c10d/NanCheck.hpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/distributed/c10d/Ops.cpp`](../../../../OSS/pytorch/torch/csrc/distributed/c10d/Ops.cpp) | C/C++ source/header; notable declarations: c10d |
| [`torch/csrc/distributed/c10d/ParamCommsUtils.cpp`](../../../../OSS/pytorch/torch/csrc/distributed/c10d/ParamCommsUtils.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/distributed/c10d/ParamCommsUtils.hpp`](../../../../OSS/pytorch/torch/csrc/distributed/c10d/ParamCommsUtils.hpp) | C/C++ source/header; notable declarations: TORCH_API |
| [`torch/csrc/distributed/c10d/PrefixStore.cpp`](../../../../OSS/pytorch/torch/csrc/distributed/c10d/PrefixStore.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/distributed/c10d/PrefixStore.hpp`](../../../../OSS/pytorch/torch/csrc/distributed/c10d/PrefixStore.hpp) | C/C++ source/header; notable declarations: TORCH_API |
| [`torch/csrc/distributed/c10d/ProcessGroup.cpp`](../../../../OSS/pytorch/torch/csrc/distributed/c10d/ProcessGroup.cpp) | C/C++ source/header; notable declarations: WorkRegistry |
| [`torch/csrc/distributed/c10d/ProcessGroup.hpp`](../../../../OSS/pytorch/torch/csrc/distributed/c10d/ProcessGroup.hpp) | C/C++ source/header; notable declarations: TORCH_API, BackendType |
| [`torch/csrc/distributed/c10d/ProcessGroupGloo.cpp`](../../../../OSS/pytorch/torch/csrc/distributed/c10d/ProcessGroupGloo.cpp) | C/C++ source/header; notable declarations: addrinfo, AsyncBroadcastWork, AsyncBroadcastCUDAWork, AsyncReduceWork, AsyncReduceCUDAWork, AsyncAllgatherWork, AsyncAllgatherCUDAWork, LambdaWork |
| [`torch/csrc/distributed/c10d/ProcessGroupGloo.hpp`](../../../../OSS/pytorch/torch/csrc/distributed/c10d/ProcessGroupGloo.hpp) | C/C++ source/header; notable declarations: TORCH_API |
| [`torch/csrc/distributed/c10d/ProcessGroupMPI.cpp`](../../../../OSS/pytorch/torch/csrc/distributed/c10d/ProcessGroupMPI.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/distributed/c10d/ProcessGroupMPI.hpp`](../../../../OSS/pytorch/torch/csrc/distributed/c10d/ProcessGroupMPI.hpp) | C/C++ source/header; notable declarations: WorkEntry, TORCH_API, WorkMPI, AsyncWork |
| [`torch/csrc/distributed/c10d/ProcessGroupUCC.cpp`](../../../../OSS/pytorch/torch/csrc/distributed/c10d/ProcessGroupUCC.cpp) | C/C++ source/header; notable declarations: torch_ucc_config_t, HealthCheckData |
| [`torch/csrc/distributed/c10d/ProcessGroupUCC.hpp`](../../../../OSS/pytorch/torch/csrc/distributed/c10d/ProcessGroupUCC.hpp) | C/C++ source/header; notable declarations: event_pool_t, Comm, TORCH_API, WorkData, AlltoallWorkData, AllgathervWorkData, ScattervWorkData, ProgressEntry |
| [`torch/csrc/distributed/c10d/ProcessGroupWrapper.cpp`](../../../../OSS/pytorch/torch/csrc/distributed/c10d/ProcessGroupWrapper.cpp) | C/C++ source/header; notable declarations: CollectiveFingerPrint |
| [`torch/csrc/distributed/c10d/ProcessGroupWrapper.hpp`](../../../../OSS/pytorch/torch/csrc/distributed/c10d/ProcessGroupWrapper.hpp) | C/C++ source/header; notable declarations: TORCH_API |
| [`torch/csrc/distributed/c10d/RankLocal.hpp`](../../../../OSS/pytorch/torch/csrc/distributed/c10d/RankLocal.hpp) | C/C++ source/header; notable declarations: RankLocal |
| [`torch/csrc/distributed/c10d/Store.cpp`](../../../../OSS/pytorch/torch/csrc/distributed/c10d/Store.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/distributed/c10d/Store.hpp`](../../../../OSS/pytorch/torch/csrc/distributed/c10d/Store.hpp) | C/C++ source/header; notable declarations: TORCH_API, StoreTimeoutGuard |
| [`torch/csrc/distributed/c10d/TCPStore.cpp`](../../../../OSS/pytorch/torch/csrc/distributed/c10d/TCPStore.cpp) | C/C++ source/header; notable declarations: TCPServer, TCPClient, timeval, SendBuffer |
| [`torch/csrc/distributed/c10d/TCPStore.hpp`](../../../../OSS/pytorch/torch/csrc/distributed/c10d/TCPStore.hpp) | C/C++ source/header; notable declarations: TCPServer, TCPClient, SocketAddress, TCPStoreOptions, TORCH_API |
| [`torch/csrc/distributed/c10d/TraceUtils.h`](../../../../OSS/pytorch/torch/csrc/distributed/c10d/TraceUtils.h) | C/C++ source/header; notable declarations: TraceDebugEvent |
| [`torch/csrc/distributed/c10d/Types.cpp`](../../../../OSS/pytorch/torch/csrc/distributed/c10d/Types.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/distributed/c10d/Types.hpp`](../../../../OSS/pytorch/torch/csrc/distributed/c10d/Types.hpp) | C/C++ source/header; notable declarations: Backend, ProcessGroup, TORCH_API, PreMulSumSupplement, RedOpType, BroadcastOptions, AllreduceOptions, AllreduceCoalescedOptions |
| [`torch/csrc/distributed/c10d/Utils.cpp`](../../../../OSS/pytorch/torch/csrc/distributed/c10d/Utils.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/distributed/c10d/Utils.hpp`](../../../../OSS/pytorch/torch/csrc/distributed/c10d/Utils.hpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/distributed/c10d/Window.hpp`](../../../../OSS/pytorch/torch/csrc/distributed/c10d/Window.hpp) | C/C++ source/header; notable declarations: WindowAccessType, WindowAttr, TORCH_API |
| [`torch/csrc/distributed/c10d/Work.cpp`](../../../../OSS/pytorch/torch/csrc/distributed/c10d/Work.cpp) | C/C++ source/header; notable declarations: FutureWrappingWork |
| [`torch/csrc/distributed/c10d/Work.hpp`](../../../../OSS/pytorch/torch/csrc/distributed/c10d/Work.hpp) | C/C++ source/header; notable declarations: OpType, WorkResult, TORCH_API |
| [`torch/csrc/distributed/c10d/c10d.h`](../../../../OSS/pytorch/torch/csrc/distributed/c10d/c10d.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/distributed/c10d/comm.cpp`](../../../../OSS/pytorch/torch/csrc/distributed/c10d/comm.cpp) | C/C++ source/header; notable declarations: BroadcastWork |
| [`torch/csrc/distributed/c10d/comm.hpp`](../../../../OSS/pytorch/torch/csrc/distributed/c10d/comm.hpp) | C/C++ source/header; notable declarations: TORCH_API, CppCommHookInterface |
| [`torch/csrc/distributed/c10d/control_plane/Handlers.cpp`](../../../../OSS/pytorch/torch/csrc/distributed/c10d/control_plane/Handlers.cpp) | C/C++ source/header; notable declarations: HandlerRegistry |
| [`torch/csrc/distributed/c10d/control_plane/Handlers.hpp`](../../../../OSS/pytorch/torch/csrc/distributed/c10d/control_plane/Handlers.hpp) | C/C++ source/header; notable declarations: TORCH_API |
| [`torch/csrc/distributed/c10d/control_plane/PythonHandlers.cpp`](../../../../OSS/pytorch/torch/csrc/distributed/c10d/control_plane/PythonHandlers.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/distributed/c10d/control_plane/WaitCounterHandler.cpp`](../../../../OSS/pytorch/torch/csrc/distributed/c10d/control_plane/WaitCounterHandler.cpp) | C/C++ source/header; notable declarations: CounterData, CounterDataMapHolder, TrackingBackend, TrackingBackendFactory |
| [`torch/csrc/distributed/c10d/control_plane/WaitCounterHandler.hpp`](../../../../OSS/pytorch/torch/csrc/distributed/c10d/control_plane/WaitCounterHandler.hpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/distributed/c10d/control_plane/WorkerServer.cpp`](../../../../OSS/pytorch/torch/csrc/distributed/c10d/control_plane/WorkerServer.cpp) | C/C++ source/header; notable declarations: RequestImpl, ResponseImpl |
| [`torch/csrc/distributed/c10d/control_plane/WorkerServer.hpp`](../../../../OSS/pytorch/torch/csrc/distributed/c10d/control_plane/WorkerServer.hpp) | C/C++ source/header; notable declarations: TORCH_API |
| [`torch/csrc/distributed/c10d/cuda/AsyncMM.cu`](../../../../OSS/pytorch/torch/csrc/distributed/c10d/cuda/AsyncMM.cu) | CUDA source/header; follow included declarations and callers |
| [`torch/csrc/distributed/c10d/cuda/AsyncMM.cuh`](../../../../OSS/pytorch/torch/csrc/distributed/c10d/cuda/AsyncMM.cuh) | CUDA source/header; follow included declarations and callers |
| [`torch/csrc/distributed/c10d/cuda/CUDAEventCache.cpp`](../../../../OSS/pytorch/torch/csrc/distributed/c10d/cuda/CUDAEventCache.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/distributed/c10d/cuda/CUDAEventCache.hpp`](../../../../OSS/pytorch/torch/csrc/distributed/c10d/cuda/CUDAEventCache.hpp) | C/C++ source/header; notable declarations: TORCH_API |
| [`torch/csrc/distributed/c10d/cuda/StreamBlock.cpp`](../../../../OSS/pytorch/torch/csrc/distributed/c10d/cuda/StreamBlock.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/distributed/c10d/cuda/StreamBlock.cu`](../../../../OSS/pytorch/torch/csrc/distributed/c10d/cuda/StreamBlock.cu) | CUDA source/header; follow included declarations and callers |
| [`torch/csrc/distributed/c10d/cuda/StreamBlock.cuh`](../../../../OSS/pytorch/torch/csrc/distributed/c10d/cuda/StreamBlock.cuh) | CUDA source/header; notable declarations: StreamBlock |
| [`torch/csrc/distributed/c10d/cuda/StreamBlock.hpp`](../../../../OSS/pytorch/torch/csrc/distributed/c10d/cuda/StreamBlock.hpp) | C/C++ source/header; notable declarations: StreamBlockStatus, TORCH_API |
| [`torch/csrc/distributed/c10d/cuda/cutlass/gemm/kernel/persistent_async_input_scheduler.cuh`](../../../../OSS/pytorch/torch/csrc/distributed/c10d/cuda/cutlass/gemm/kernel/persistent_async_input_scheduler.cuh) | CUDA source/header; notable declarations: KernelSchedule, PersistentAsyncInputScheduler, PersistentTileSchedulerSm90AsyncInputParams, PersistentTileSchedulerSm90AsyncInput, WorkTileInfo, CLCResponse, SharedStor… |
| [`torch/csrc/distributed/c10d/cuda/utils.cpp`](../../../../OSS/pytorch/torch/csrc/distributed/c10d/cuda/utils.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/distributed/c10d/cuda/utils.hpp`](../../../../OSS/pytorch/torch/csrc/distributed/c10d/cuda/utils.hpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/distributed/c10d/debug.cpp`](../../../../OSS/pytorch/torch/csrc/distributed/c10d/debug.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/distributed/c10d/debug.h`](../../../../OSS/pytorch/torch/csrc/distributed/c10d/debug.h) | C/C++ source/header; notable declarations: DebugLevel |
| [`torch/csrc/distributed/c10d/default_comm_hooks.cpp`](../../../../OSS/pytorch/torch/csrc/distributed/c10d/default_comm_hooks.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/distributed/c10d/default_comm_hooks.hpp`](../../../../OSS/pytorch/torch/csrc/distributed/c10d/default_comm_hooks.hpp) | C/C++ source/header; notable declarations: BuiltinCommHookType, AllReduceCommHook, FP16CompressCommHook, _AllReduceBySumCommHook |
| [`torch/csrc/distributed/c10d/error.h`](../../../../OSS/pytorch/torch/csrc/distributed/c10d/error.h) | C/C++ source/header; notable declarations: formatter |
| [`torch/csrc/distributed/c10d/exception.h`](../../../../OSS/pytorch/torch/csrc/distributed/c10d/exception.h) | C/C++ source/header; notable declarations: TORCH_API |
| [`torch/csrc/distributed/c10d/gloo/GlooDeviceFactory.cpp`](../../../../OSS/pytorch/torch/csrc/distributed/c10d/gloo/GlooDeviceFactory.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/distributed/c10d/gloo/GlooDeviceFactory.hpp`](../../../../OSS/pytorch/torch/csrc/distributed/c10d/gloo/GlooDeviceFactory.hpp) | C/C++ source/header; notable declarations: TORCH_API |
| [`torch/csrc/distributed/c10d/gloo/ProcessGroupGlooCuda.cpp`](../../../../OSS/pytorch/torch/csrc/distributed/c10d/gloo/ProcessGroupGlooCuda.cpp) | C/C++ source/header; notable declarations: AsyncAllreduceCUDADeviceWork, AsyncAllreduceCUDAHostWork, AsyncSparseAllreduceCUDAWork |
| [`torch/csrc/distributed/c10d/gloo/ProcessGroupGlooDetail.hpp`](../../../../OSS/pytorch/torch/csrc/distributed/c10d/gloo/ProcessGroupGlooDetail.hpp) | C/C++ source/header; notable declarations: AsyncAllreduceWork, AsyncAllreduceCoalescedWork, AsyncSparseAllreduceWork, SparseTensorMetadata |
| [`torch/csrc/distributed/c10d/gloo/ProcessGroupGlooReconfigure.cpp`](../../../../OSS/pytorch/torch/csrc/distributed/c10d/gloo/ProcessGroupGlooReconfigure.cpp) | C/C++ source/header; notable declarations: GlooReconfigureHandle |
| [`torch/csrc/distributed/c10d/hip/AsyncMM.hip`](../../../../OSS/pytorch/torch/csrc/distributed/c10d/hip/AsyncMM.hip) | C/C++ source/header; notable declarations: AsyncGemmConfig, AsyncInputMMKernel |
| [`torch/csrc/distributed/c10d/hooks/FlightRecorderHook.cpp`](../../../../OSS/pytorch/torch/csrc/distributed/c10d/hooks/FlightRecorderHook.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/distributed/c10d/hooks/FlightRecorderHook.hpp`](../../../../OSS/pytorch/torch/csrc/distributed/c10d/hooks/FlightRecorderHook.hpp) | C/C++ source/header; notable declarations: TORCH_API, BackendTarget, InflightOp |
| [`torch/csrc/distributed/c10d/hooks/HealthCheck.cpp`](../../../../OSS/pytorch/torch/csrc/distributed/c10d/hooks/HealthCheck.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/distributed/c10d/hooks/HealthCheck.hpp`](../../../../OSS/pytorch/torch/csrc/distributed/c10d/hooks/HealthCheck.hpp) | C/C++ source/header; notable declarations: TORCH_API |
| [`torch/csrc/distributed/c10d/hooks/HealthCheckHook.cpp`](../../../../OSS/pytorch/torch/csrc/distributed/c10d/hooks/HealthCheckHook.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/distributed/c10d/hooks/HealthCheckHook.hpp`](../../../../OSS/pytorch/torch/csrc/distributed/c10d/hooks/HealthCheckHook.hpp) | C/C++ source/header; notable declarations: ProcessGroup, TORCH_API |
| [`torch/csrc/distributed/c10d/hooks/NanCheckHook.cpp`](../../../../OSS/pytorch/torch/csrc/distributed/c10d/hooks/NanCheckHook.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/distributed/c10d/hooks/NanCheckHook.hpp`](../../../../OSS/pytorch/torch/csrc/distributed/c10d/hooks/NanCheckHook.hpp) | C/C++ source/header; notable declarations: TORCH_API |
| [`torch/csrc/distributed/c10d/init.cpp`](../../../../OSS/pytorch/torch/csrc/distributed/c10d/init.cpp) | C/C++ source/header; notable declarations: PythonStore, PythonRequest, PythonResponse |
| [`torch/csrc/distributed/c10d/lazy/LazyBackend.hpp`](../../../../OSS/pytorch/torch/csrc/distributed/c10d/lazy/LazyBackend.hpp) | C/C++ source/header; notable declarations: LazyBackend |
| [`torch/csrc/distributed/c10d/logger.cpp`](../../../../OSS/pytorch/torch/csrc/distributed/c10d/logger.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/distributed/c10d/logger.hpp`](../../../../OSS/pytorch/torch/csrc/distributed/c10d/logger.hpp) | C/C++ source/header; notable declarations: ProcessGroupStatus, TORCH_API, C10dLoggingData |
| [`torch/csrc/distributed/c10d/logging.cpp`](../../../../OSS/pytorch/torch/csrc/distributed/c10d/logging.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/distributed/c10d/logging.h`](../../../../OSS/pytorch/torch/csrc/distributed/c10d/logging.h) | C/C++ source/header; notable declarations: LogLevel |
| [`torch/csrc/distributed/c10d/nccl/NCCLXStub.hpp`](../../../../OSS/pytorch/torch/csrc/distributed/c10d/nccl/NCCLXStub.hpp) | C/C++ source/header; notable declarations: NCCLXStub |
| [`torch/csrc/distributed/c10d/nccl2/Batch.hpp`](../../../../OSS/pytorch/torch/csrc/distributed/c10d/nccl2/Batch.hpp) | C/C++ source/header; notable declarations: BatchSendRecv, P2POp, OpType |
| [`torch/csrc/distributed/c10d/nccl2/Logging.hpp`](../../../../OSS/pytorch/torch/csrc/distributed/c10d/nccl2/Logging.hpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/distributed/c10d/nccl2/NCCLBootstrap.cpp`](../../../../OSS/pytorch/torch/csrc/distributed/c10d/nccl2/NCCLBootstrap.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/distributed/c10d/nccl2/NCCLBootstrap.hpp`](../../../../OSS/pytorch/torch/csrc/distributed/c10d/nccl2/NCCLBootstrap.hpp) | C/C++ source/header; notable declarations: NCCLBootstrap |
| [`torch/csrc/distributed/c10d/nccl2/NCCLCachingAllocatorHook.cpp`](../../../../OSS/pytorch/torch/csrc/distributed/c10d/nccl2/NCCLCachingAllocatorHook.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/distributed/c10d/nccl2/NCCLCachingAllocatorHook.hpp`](../../../../OSS/pytorch/torch/csrc/distributed/c10d/nccl2/NCCLCachingAllocatorHook.hpp) | C/C++ source/header; notable declarations: ProcessGroupNCCL, NCCLCachingAllocatorHook, MemInfo |
| [`torch/csrc/distributed/c10d/nccl2/NcclApi.cpp`](../../../../OSS/pytorch/torch/csrc/distributed/c10d/nccl2/NcclApi.cpp) | C/C++ source/header; notable declarations: NativeCollConfig |
| [`torch/csrc/distributed/c10d/nccl2/NcclApi.hpp`](../../../../OSS/pytorch/torch/csrc/distributed/c10d/nccl2/NcclApi.hpp) | C/C++ source/header; notable declarations: MaterializedCollectiveConfig, NcclApi, DefaultNcclApi |
| [`torch/csrc/distributed/c10d/nccl2/ProcessGroupNCCL.cpp`](../../../../OSS/pytorch/torch/csrc/distributed/c10d/nccl2/ProcessGroupNCCL.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/distributed/c10d/nccl2/ProcessGroupNCCL.hpp`](../../../../OSS/pytorch/torch/csrc/distributed/c10d/nccl2/ProcessGroupNCCL.hpp) | C/C++ source/header; notable declarations: CoalescedBatchResult, NCCLException, TORCH_API, CommState, RedOpRAII, InitializationState, RegistrationHandle, GraphCleanupData |
| [`torch/csrc/distributed/c10d/nccl2/ProcessGroupNCCLBackend.cpp`](../../../../OSS/pytorch/torch/csrc/distributed/c10d/nccl2/ProcessGroupNCCLBackend.cpp) | C/C++ source/header; notable declarations: NcclAllocatorSegmentRegistry, CoalescedBatchResult, CompletedWork |
| [`torch/csrc/distributed/c10d/nccl2/ProcessGroupNCCLLazy.cpp`](../../../../OSS/pytorch/torch/csrc/distributed/c10d/nccl2/ProcessGroupNCCLLazy.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/distributed/c10d/nccl2/ProcessGroupNCCLLazy.hpp`](../../../../OSS/pytorch/torch/csrc/distributed/c10d/nccl2/ProcessGroupNCCLLazy.hpp) | C/C++ source/header; notable declarations: TORCH_API |
| [`torch/csrc/distributed/c10d/nccl2/ProcessGroupNCCLUtils.cpp`](../../../../OSS/pytorch/torch/csrc/distributed/c10d/nccl2/ProcessGroupNCCLUtils.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/distributed/c10d/nccl2/ReconfigureNCCL.cpp`](../../../../OSS/pytorch/torch/csrc/distributed/c10d/nccl2/ReconfigureNCCL.cpp) | C/C++ source/header; notable declarations: NCCLReconfigureHandle, ReconfigureQuorum |
| [`torch/csrc/distributed/c10d/nccl2/ShrinkNCCL.cpp`](../../../../OSS/pytorch/torch/csrc/distributed/c10d/nccl2/ShrinkNCCL.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/distributed/c10d/nccl2/TracingGuard.cpp`](../../../../OSS/pytorch/torch/csrc/distributed/c10d/nccl2/TracingGuard.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/distributed/c10d/nccl2/TracingGuard.hpp`](../../../../OSS/pytorch/torch/csrc/distributed/c10d/nccl2/TracingGuard.hpp) | C/C++ source/header; notable declarations: TracingGuardInfo, TracingGuard |
| [`torch/csrc/distributed/c10d/nccl2/Utils.cpp`](../../../../OSS/pytorch/torch/csrc/distributed/c10d/nccl2/Utils.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/distributed/c10d/nccl2/Utils.hpp`](../../../../OSS/pytorch/torch/csrc/distributed/c10d/nccl2/Utils.hpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/distributed/c10d/nccl2/WindowNCCL.cpp`](../../../../OSS/pytorch/torch/csrc/distributed/c10d/nccl2/WindowNCCL.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/distributed/c10d/nccl2/WindowNCCL.hpp`](../../../../OSS/pytorch/torch/csrc/distributed/c10d/nccl2/WindowNCCL.hpp) | C/C++ source/header; notable declarations: ProcessGroupNCCL, WindowNCCL |
| [`torch/csrc/distributed/c10d/nccl2/WorkNCCL.cpp`](../../../../OSS/pytorch/torch/csrc/distributed/c10d/nccl2/WorkNCCL.cpp) | C/C++ source/header; notable declarations: WorkNCCL |
| [`torch/csrc/distributed/c10d/nccl2/WorkNCCL.hpp`](../../../../OSS/pytorch/torch/csrc/distributed/c10d/nccl2/WorkNCCL.hpp) | C/C++ source/header; notable declarations: ProcessGroupNCCL, NCCLEventPool, WorkNCCL, WorkStatus, Events, InputTensorShelf, State, TrackedWork |
| [`torch/csrc/distributed/c10d/nccl2/WorkNCCLQueue.cpp`](../../../../OSS/pytorch/torch/csrc/distributed/c10d/nccl2/WorkNCCLQueue.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/distributed/c10d/py/IntrusivePtrNoGilDestructor.hpp`](../../../../OSS/pytorch/torch/csrc/distributed/c10d/py/IntrusivePtrNoGilDestructor.hpp) | C/C++ source/header; notable declarations: IntrusivePtrNoGilDestructor |
| [`torch/csrc/distributed/c10d/py/PyBackend.hpp`](../../../../OSS/pytorch/torch/csrc/distributed/c10d/py/PyBackend.hpp) | C/C++ source/header; notable declarations: PyBackendOptions, PyBackend |
| [`torch/csrc/distributed/c10d/py/PyProcessGroup.hpp`](../../../../OSS/pytorch/torch/csrc/distributed/c10d/py/PyProcessGroup.hpp) | C/C++ source/header; notable declarations: PyProcessGroup, TORCH_PYTHON_API, PyWorkHolder, ActiveCall |
| [`torch/csrc/distributed/c10d/python_callback_work.cpp`](../../../../OSS/pytorch/torch/csrc/distributed/c10d/python_callback_work.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/distributed/c10d/python_callback_work.hpp`](../../../../OSS/pytorch/torch/csrc/distributed/c10d/python_callback_work.hpp) | C/C++ source/header; notable declarations: PythonCallbackWork |
| [`torch/csrc/distributed/c10d/python_comm_hook.cpp`](../../../../OSS/pytorch/torch/csrc/distributed/c10d/python_comm_hook.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/distributed/c10d/python_comm_hook.h`](../../../../OSS/pytorch/torch/csrc/distributed/c10d/python_comm_hook.h) | C/C++ source/header; notable declarations: TORCH_PYTHON_API |
| [`torch/csrc/distributed/c10d/quantization/quantization.cpp`](../../../../OSS/pytorch/torch/csrc/distributed/c10d/quantization/quantization.cpp) | C/C++ source/header; notable declarations: quantization |
| [`torch/csrc/distributed/c10d/quantization/quantization.h`](../../../../OSS/pytorch/torch/csrc/distributed/c10d/quantization/quantization.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/distributed/c10d/quantization/quantization_gpu.cu`](../../../../OSS/pytorch/torch/csrc/distributed/c10d/quantization/quantization_gpu.cu) | CUDA source/header; notable declarations: quantization |
| [`torch/csrc/distributed/c10d/quantization/quantization_gpu.h`](../../../../OSS/pytorch/torch/csrc/distributed/c10d/quantization/quantization_gpu.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/distributed/c10d/quantization/quantization_utils.h`](../../../../OSS/pytorch/torch/csrc/distributed/c10d/quantization/quantization_utils.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/distributed/c10d/reducer.cpp`](../../../../OSS/pytorch/torch/csrc/distributed/c10d/reducer.cpp) | C/C++ source/header; notable declarations: CpuTimer, BucketKey |
| [`torch/csrc/distributed/c10d/reducer.hpp`](../../../../OSS/pytorch/torch/csrc/distributed/c10d/reducer.hpp) | C/C++ source/header; notable declarations: Logger, BucketAccumulator, TORCH_API, Bucket, VariableLocator, RpcContext, ForwardPassAllreduceWork |
| [`torch/csrc/distributed/c10d/reducer_cuda.cpp`](../../../../OSS/pytorch/torch/csrc/distributed/c10d/reducer_cuda.cpp) | C/C++ source/header; notable declarations: CudaTimer |
| [`torch/csrc/distributed/c10d/reducer_timer.hpp`](../../../../OSS/pytorch/torch/csrc/distributed/c10d/reducer_timer.hpp) | C/C++ source/header; notable declarations: TORCH_API, Event |
| [`torch/csrc/distributed/c10d/sequence_num.cpp`](../../../../OSS/pytorch/torch/csrc/distributed/c10d/sequence_num.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/distributed/c10d/sequence_num.hpp`](../../../../OSS/pytorch/torch/csrc/distributed/c10d/sequence_num.hpp) | C/C++ source/header; notable declarations: TORCH_API |
| [`torch/csrc/distributed/c10d/socket.cpp`](../../../../OSS/pytorch/torch/csrc/distributed/c10d/socket.cpp) | C/C++ source/header; notable declarations: SocketListenOp, SocketConnectOp, SocketImpl, formatter, addrinfo_delete, SocketListenFromFdOp, ConnectResult |
| [`torch/csrc/distributed/c10d/socket.h`](../../../../OSS/pytorch/torch/csrc/distributed/c10d/socket.h) | C/C++ source/header; notable declarations: SocketOptions, SocketImpl, Socket |
| [`torch/csrc/distributed/c10d/socket_fmt.h`](../../../../OSS/pytorch/torch/csrc/distributed/c10d/socket_fmt.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/distributed/c10d/store/TCPStoreBackend.cpp`](../../../../OSS/pytorch/torch/csrc/distributed/c10d/store/TCPStoreBackend.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/distributed/c10d/store/TCPStoreBackend.hpp`](../../../../OSS/pytorch/torch/csrc/distributed/c10d/store/TCPStoreBackend.hpp) | C/C++ source/header; notable declarations: QueryType, CheckResponseType, WaitResponseType, BackgroundThread |
| [`torch/csrc/distributed/c10d/store/TCPStoreLibUvBackend.cpp`](../../../../OSS/pytorch/torch/csrc/distributed/c10d/store/TCPStoreLibUvBackend.cpp) | C/C++ source/header; notable declarations: UvHandle, UvTcpSocket, UvTcpServer, sockaddr_storage, WriterPayload, StreamWriter, ChunkedStream, LibUVStoreDaemon |
| [`torch/csrc/distributed/c10d/store/TCPStoreOpenSSL.hpp`](../../../../OSS/pytorch/torch/csrc/distributed/c10d/store/TCPStoreOpenSSL.hpp) | C/C++ source/header; notable declarations: OpenSSL |
| [`torch/csrc/distributed/c10d/store/TCPStoreTLS.cpp`](../../../../OSS/pytorch/torch/csrc/distributed/c10d/store/TCPStoreTLS.cpp) | C/C++ source/header; notable declarations: stat |
| [`torch/csrc/distributed/c10d/store/TCPStoreTLS.hpp`](../../../../OSS/pytorch/torch/csrc/distributed/c10d/store/TCPStoreTLS.hpp) | C/C++ source/header; notable declarations: TLSConfig, TLSContext, TLSSession, SocketIO |
| [`torch/csrc/distributed/c10d/symm_mem/CUDASymmetricMemory-inl.cuh`](../../../../OSS/pytorch/torch/csrc/distributed/c10d/symm_mem/CUDASymmetricMemory-inl.cuh) | CUDA source/header; notable declarations: MultimemLdReduce |
| [`torch/csrc/distributed/c10d/symm_mem/CUDASymmetricMemory.cu`](../../../../OSS/pytorch/torch/csrc/distributed/c10d/symm_mem/CUDASymmetricMemory.cu) | CUDA source/header; notable declarations: FabricHandleType, RendezvousRequest, MulticastSetup, RegisterCUDASymmetricMemoryAllocator |
| [`torch/csrc/distributed/c10d/symm_mem/CUDASymmetricMemory.hpp`](../../../../OSS/pytorch/torch/csrc/distributed/c10d/symm_mem/CUDASymmetricMemory.hpp) | C/C++ source/header; notable declarations: AllocationRef, CUDAPeerAllocInfo, CUDASymmetricMemory, DevicePointerTables, Block, CUDASymmetricMemoryAllocator |
| [`torch/csrc/distributed/c10d/symm_mem/CUDASymmetricMemoryOps.cu`](../../../../OSS/pytorch/torch/csrc/distributed/c10d/symm_mem/CUDASymmetricMemoryOps.cu) | CUDA source/header; notable declarations: symm_mem |
| [`torch/csrc/distributed/c10d/symm_mem/CUDASymmetricMemoryTypes.hpp`](../../../../OSS/pytorch/torch/csrc/distributed/c10d/symm_mem/CUDASymmetricMemoryTypes.hpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/distributed/c10d/symm_mem/CUDASymmetricMemoryUtils.cpp`](../../../../OSS/pytorch/torch/csrc/distributed/c10d/symm_mem/CUDASymmetricMemoryUtils.cpp) | C/C++ source/header; notable declarations: sockaddr_un, iovec, msghdr |
| [`torch/csrc/distributed/c10d/symm_mem/CUDASymmetricMemoryUtils.hpp`](../../../../OSS/pytorch/torch/csrc/distributed/c10d/symm_mem/CUDASymmetricMemoryUtils.hpp) | C/C++ source/header; notable declarations: IpcChannel, StoreExchange, Entry |
| [`torch/csrc/distributed/c10d/symm_mem/CudaDMAConnectivity.cpp`](../../../../OSS/pytorch/torch/csrc/distributed/c10d/symm_mem/CudaDMAConnectivity.cpp) | C/C++ source/header; notable declarations: C10_EXPORT, RegisterDetector |
| [`torch/csrc/distributed/c10d/symm_mem/DMAConnectivity.cpp`](../../../../OSS/pytorch/torch/csrc/distributed/c10d/symm_mem/DMAConnectivity.cpp) | C/C++ source/header; notable declarations: DetectorMap |
| [`torch/csrc/distributed/c10d/symm_mem/DMAConnectivity.hpp`](../../../../OSS/pytorch/torch/csrc/distributed/c10d/symm_mem/DMAConnectivity.hpp) | C/C++ source/header; notable declarations: TORCH_API, DMAConnectivityDetector |
| [`torch/csrc/distributed/c10d/symm_mem/GroupStreamGuard.cpp`](../../../../OSS/pytorch/torch/csrc/distributed/c10d/symm_mem/GroupStreamGuard.cpp) | C/C++ source/header; notable declarations: GroupStreamGuard |
| [`torch/csrc/distributed/c10d/symm_mem/GroupStreamGuard.hpp`](../../../../OSS/pytorch/torch/csrc/distributed/c10d/symm_mem/GroupStreamGuard.hpp) | C/C++ source/header; notable declarations: ProcessGroup, TORCH_API, State, LastOp |
| [`torch/csrc/distributed/c10d/symm_mem/NCCLSymmetricMemory.cu`](../../../../OSS/pytorch/torch/csrc/distributed/c10d/symm_mem/NCCLSymmetricMemory.cu) | CUDA source/header; notable declarations: NCCLAllocation, NCCLPeerAllocInfo, NCCLSymmetricMemoryAllocator, RegisterNCCLSymmetricMemoryAllocator |
| [`torch/csrc/distributed/c10d/symm_mem/NCCLSymmetricMemory.hpp`](../../../../OSS/pytorch/torch/csrc/distributed/c10d/symm_mem/NCCLSymmetricMemory.hpp) | C/C++ source/header; notable declarations: NCCLPeerAllocInfo, NCCLCftHandle, TORCH_API |
| [`torch/csrc/distributed/c10d/symm_mem/NVSHMEMSymmetricMemory.cpp`](../../../../OSS/pytorch/torch/csrc/distributed/c10d/symm_mem/NVSHMEMSymmetricMemory.cpp) | C/C++ source/header; notable declarations: NVSHMEMAllocation, NVSHMEMPeerAllocInfo, NVSHMEMSymmetricMemory, NVSHMEMSymmetricMemoryAllocator, RegisterNVSHMEMSymmetricMemoryAllocator |
| [`torch/csrc/distributed/c10d/symm_mem/NVSHMEMSymmetricMemoryKernels.cu`](../../../../OSS/pytorch/torch/csrc/distributed/c10d/symm_mem/NVSHMEMSymmetricMemoryKernels.cu) | CUDA source/header; follow included declarations and callers |
| [`torch/csrc/distributed/c10d/symm_mem/NVSHMEMSymmetricMemoryKernels.hpp`](../../../../OSS/pytorch/torch/csrc/distributed/c10d/symm_mem/NVSHMEMSymmetricMemoryKernels.hpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/distributed/c10d/symm_mem/SymmetricMemory.cpp`](../../../../OSS/pytorch/torch/csrc/distributed/c10d/symm_mem/SymmetricMemory.cpp) | C/C++ source/header; notable declarations: AllocatorMap, MemPoolAllocatorMap, symm_mem |
| [`torch/csrc/distributed/c10d/symm_mem/SymmetricMemory.hpp`](../../../../OSS/pytorch/torch/csrc/distributed/c10d/symm_mem/SymmetricMemory.hpp) | C/C++ source/header; notable declarations: TORCH_API, SymmetricMemoryAllocator, GroupInfo |
| [`torch/csrc/distributed/c10d/symm_mem/cuda_mem_pool.cpp`](../../../../OSS/pytorch/torch/csrc/distributed/c10d/symm_mem/cuda_mem_pool.cpp) | C/C++ source/header; notable declarations: RegisterCUDAMemPoolAllocator |
| [`torch/csrc/distributed/c10d/symm_mem/env.hpp`](../../../../OSS/pytorch/torch/csrc/distributed/c10d/symm_mem/env.hpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/distributed/c10d/symm_mem/intra_node_comm.cpp`](../../../../OSS/pytorch/torch/csrc/distributed/c10d/symm_mem/intra_node_comm.cpp) | C/C++ source/header; notable declarations: AmdsmiApi, DevInfo |
| [`torch/csrc/distributed/c10d/symm_mem/intra_node_comm.cu`](../../../../OSS/pytorch/torch/csrc/distributed/c10d/symm_mem/intra_node_comm.cu) | CUDA source/header; follow included declarations and callers |
| [`torch/csrc/distributed/c10d/symm_mem/intra_node_comm.hpp`](../../../../OSS/pytorch/torch/csrc/distributed/c10d/symm_mem/intra_node_comm.hpp) | C/C++ source/header; notable declarations: Topology, AllReduceAlgo, TORCH_API, IntraNodeCommWork |
| [`torch/csrc/distributed/c10d/symm_mem/macros.hpp`](../../../../OSS/pytorch/torch/csrc/distributed/c10d/symm_mem/macros.hpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/distributed/c10d/symm_mem/nccl_dev_cap.hpp`](../../../../OSS/pytorch/torch/csrc/distributed/c10d/symm_mem/nccl_dev_cap.hpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/distributed/c10d/symm_mem/nccl_devcomm_bridge.cpp`](../../../../OSS/pytorch/torch/csrc/distributed/c10d/symm_mem/nccl_devcomm_bridge.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/distributed/c10d/symm_mem/nccl_devcomm_manager.cpp`](../../../../OSS/pytorch/torch/csrc/distributed/c10d/symm_mem/nccl_devcomm_manager.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/distributed/c10d/symm_mem/nccl_devcomm_manager.hpp`](../../../../OSS/pytorch/torch/csrc/distributed/c10d/symm_mem/nccl_devcomm_manager.hpp) | C/C++ source/header; notable declarations: TORCH_API |
| [`torch/csrc/distributed/c10d/symm_mem/nccl_ep.cu`](../../../../OSS/pytorch/torch/csrc/distributed/c10d/symm_mem/nccl_ep.cu) | CUDA source/header; notable declarations: EpTensor |
| [`torch/csrc/distributed/c10d/symm_mem/nccl_ep.hpp`](../../../../OSS/pytorch/torch/csrc/distributed/c10d/symm_mem/nccl_ep.hpp) | C/C++ source/header; notable declarations: NcclEpLayout, NcclEpGroup, NcclEpHandle |
| [`torch/csrc/distributed/c10d/symm_mem/nccl_ep_pybind.cpp`](../../../../OSS/pytorch/torch/csrc/distributed/c10d/symm_mem/nccl_ep_pybind.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/distributed/c10d/symm_mem/nccl_extension.cu`](../../../../OSS/pytorch/torch/csrc/distributed/c10d/symm_mem/nccl_extension.cu) | CUDA source/header; notable declarations: symm_mem |
| [`torch/csrc/distributed/c10d/symm_mem/nccl_extension.hpp`](../../../../OSS/pytorch/torch/csrc/distributed/c10d/symm_mem/nccl_extension.hpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/distributed/c10d/symm_mem/nvshmem_extension.cu`](../../../../OSS/pytorch/torch/csrc/distributed/c10d/symm_mem/nvshmem_extension.cu) | CUDA source/header; notable declarations: symm_mem |
| [`torch/csrc/distributed/c10d/symm_mem/nvshmem_extension.hpp`](../../../../OSS/pytorch/torch/csrc/distributed/c10d/symm_mem/nvshmem_extension.hpp) | C/C++ source/header; notable declarations: ShmemSignalOp, ShmemCompareOp, ShmemOps |
| [`torch/csrc/distributed/c10d/symm_mem/nvshmem_team_manager.hpp`](../../../../OSS/pytorch/torch/csrc/distributed/c10d/symm_mem/nvshmem_team_manager.hpp) | C/C++ source/header; notable declarations: TeamManager, MembershipState, LiveGroupState, State |
| [`torch/csrc/distributed/c10d/symm_mem/ops/nccl_all_to_all_nd.cu`](../../../../OSS/pytorch/torch/csrc/distributed/c10d/symm_mem/ops/nccl_all_to_all_nd.cu) | CUDA source/header; follow included declarations and callers |
| [`torch/csrc/distributed/c10d/symm_mem/ops/nccl_reduce_scatter_offset.cu`](../../../../OSS/pytorch/torch/csrc/distributed/c10d/symm_mem/ops/nccl_reduce_scatter_offset.cu) | CUDA source/header; notable declarations: ReduceScatterOffsetsInfo |
| [`torch/csrc/distributed/c10d/symm_mem/rocshmem_extension.cu`](../../../../OSS/pytorch/torch/csrc/distributed/c10d/symm_mem/rocshmem_extension.cu) | CUDA source/header; notable declarations: symm_mem |
| [`torch/csrc/distributed/c10d/ucc/UCCTracing.cpp`](../../../../OSS/pytorch/torch/csrc/distributed/c10d/ucc/UCCTracing.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/distributed/c10d/ucc/UCCTracing.hpp`](../../../../OSS/pytorch/torch/csrc/distributed/c10d/ucc/UCCTracing.hpp) | C/C++ source/header; notable declarations: TORCH_API |
| [`torch/csrc/distributed/c10d/ucc/UCCUtils.cpp`](../../../../OSS/pytorch/torch/csrc/distributed/c10d/ucc/UCCUtils.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/distributed/c10d/ucc/UCCUtils.hpp`](../../../../OSS/pytorch/torch/csrc/distributed/c10d/ucc/UCCUtils.hpp) | C/C++ source/header; notable declarations: torch_ucc_phase_t, CommTraceLogger, TORCH_API, torch_ucc_oob_coll_info_t, CommBase, CommUCC |
| [`torch/csrc/distributed/c10d/xccl2/Batch.hpp`](../../../../OSS/pytorch/torch/csrc/distributed/c10d/xccl2/Batch.hpp) | C/C++ source/header; notable declarations: BatchSendRecv, P2POp, OpType |
| [`torch/csrc/distributed/c10d/xccl2/Logging.hpp`](../../../../OSS/pytorch/torch/csrc/distributed/c10d/xccl2/Logging.hpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/distributed/c10d/xccl2/ProcessGroupXCCL.cpp`](../../../../OSS/pytorch/torch/csrc/distributed/c10d/xccl2/ProcessGroupXCCL.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/distributed/c10d/xccl2/ProcessGroupXCCL.hpp`](../../../../OSS/pytorch/torch/csrc/distributed/c10d/xccl2/ProcessGroupXCCL.hpp) | C/C++ source/header; notable declarations: XCCLException, TORCH_API, CommState, RedOpRAII, InitializationState, RegistrationHandle |
| [`torch/csrc/distributed/c10d/xccl2/ProcessGroupXCCLUtils.cpp`](../../../../OSS/pytorch/torch/csrc/distributed/c10d/xccl2/ProcessGroupXCCLUtils.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/distributed/c10d/xccl2/TracingGuard.cpp`](../../../../OSS/pytorch/torch/csrc/distributed/c10d/xccl2/TracingGuard.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/distributed/c10d/xccl2/TracingGuard.hpp`](../../../../OSS/pytorch/torch/csrc/distributed/c10d/xccl2/TracingGuard.hpp) | C/C++ source/header; notable declarations: TracingGuardInfo, TracingGuard |
| [`torch/csrc/distributed/c10d/xccl2/WorkXCCL.cpp`](../../../../OSS/pytorch/torch/csrc/distributed/c10d/xccl2/WorkXCCL.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/distributed/c10d/xccl2/WorkXCCL.hpp`](../../../../OSS/pytorch/torch/csrc/distributed/c10d/xccl2/WorkXCCL.hpp) | C/C++ source/header; notable declarations: ProcessGroupXCCL, XcclEventPool, XcclCommInfo, WorkXCCL, WorkStatus, InputTensorShelf, State, TrackedWork |
| [`torch/csrc/distributed/c10d/xccl2/WorkXCCLQueue.cpp`](../../../../OSS/pytorch/torch/csrc/distributed/c10d/xccl2/WorkXCCLQueue.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/distributed/c10d/xccl2/XCCLBootstrap.cpp`](../../../../OSS/pytorch/torch/csrc/distributed/c10d/xccl2/XCCLBootstrap.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/distributed/c10d/xccl2/XCCLBootstrap.hpp`](../../../../OSS/pytorch/torch/csrc/distributed/c10d/xccl2/XCCLBootstrap.hpp) | C/C++ source/header; notable declarations: XCCLBootstrap |
| [`torch/csrc/distributed/c10d/xccl2/XCCLCachingAllocatorHook.cpp`](../../../../OSS/pytorch/torch/csrc/distributed/c10d/xccl2/XCCLCachingAllocatorHook.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/distributed/c10d/xccl2/XCCLCachingAllocatorHook.hpp`](../../../../OSS/pytorch/torch/csrc/distributed/c10d/xccl2/XCCLCachingAllocatorHook.hpp) | C/C++ source/header; notable declarations: ProcessGroupXCCL, XCCLCachingAllocatorHook, MemInfo |
| [`torch/csrc/distributed/c10d/xccl2/XcclApi.cpp`](../../../../OSS/pytorch/torch/csrc/distributed/c10d/xccl2/XcclApi.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/distributed/c10d/xccl2/XcclApi.hpp`](../../../../OSS/pytorch/torch/csrc/distributed/c10d/xccl2/XcclApi.hpp) | C/C++ source/header; notable declarations: XcclApi, VersionInfo, DefaultXcclApi |
| [`torch/csrc/distributed/fsdp/ChunkCat.cpp`](../../../../OSS/pytorch/torch/csrc/distributed/fsdp/ChunkCat.cpp) | C/C++ source/header; notable declarations: fsdp |
| [`torch/csrc/distributed/fsdp/ChunkCat.cu`](../../../../OSS/pytorch/torch/csrc/distributed/fsdp/ChunkCat.cu) | CUDA source/header; notable declarations: fsdp |
| [`torch/csrc/distributed/fsdp/ChunkCat.h`](../../../../OSS/pytorch/torch/csrc/distributed/fsdp/ChunkCat.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/distributed/fsdp/CollectiveCopy.cpp`](../../../../OSS/pytorch/torch/csrc/distributed/fsdp/CollectiveCopy.cpp) | C/C++ source/header; notable declarations: fsdp |
| [`torch/csrc/distributed/fsdp/CollectiveCopy.h`](../../../../OSS/pytorch/torch/csrc/distributed/fsdp/CollectiveCopy.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/distributed/python_placement.cpp`](../../../../OSS/pytorch/torch/csrc/distributed/python_placement.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/distributed/python_placement.h`](../../../../OSS/pytorch/torch/csrc/distributed/python_placement.h) | C/C++ source/header; follow included declarations and callers |

</details>

<!-- OSS_CURRICULUM_BACKLINKS:v1 -->
## Curriculum connections

These readings connect the implementation in this component to its theory and practice. Use the source line in each reading to follow the same behavior back into code.

### Original readings and projects
- [Module 49 — NCCL, Topology, Profiling, and Communication Performance](../../../originals/pytorch-systems-and-deployment-curriculum/modules/49-nccl-topology-profiling-and-communication-performance.md)

### Combined weekly plans
- [Week 26: Distributed fundamentals on available hardware](../../../weeks/week-26.md)
- [Week 27: DDP, sharding and failure recovery](../../../weeks/week-27.md)
