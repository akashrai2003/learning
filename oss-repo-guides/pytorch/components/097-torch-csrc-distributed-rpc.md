# Component 097: torch/csrc/distributed / rpc

> **Pinned snapshot:** [`ec57b6910b07`](https://github.com/pytorch/pytorch/tree/ec57b6910b07c180a33fc6ad614effe5e9772ffd) · **Assigned tracked files:** 64 · **Common types:** `.cpp` 32, `.h` 32

## Responsibility and collaboration

The torch tree contains Python APIs, compiler/export/distributed systems and C++ bindings. Public behavior typically crosses into ATen/c10; matching tests and docs define compatibility expectations.

**Exact scope:** `torch/csrc/distributed/rpc`, `torch/csrc/distributed/rpc/metrics`, `torch/csrc/distributed/rpc/profiler`, `torch/csrc/distributed/rpc/testing`. Each path in the ledger is assigned to this guide exactly once.



## Subsystem flow and neighboring code

**Distributed native runtime flow:** The Python distributed API delegates to native bindings and c10d/RPC objects. Follow construction and backend registration → process-group/store/worker state → collective/RPC operation → completion/error/timeout and teardown. Tensor/autograd integrations add synchronization and lifetime constraints. Cross-reference the Python distributed API and test harness; preserve ordering, shutdown and device-stream semantics.

**Scope-specific walk:** RPC native code serializes messages, routes them through agents, records metrics/profiling and reports completion/failure. Trace message construction/serialization → agent transport/worker dispatch → response/error and shutdown; compare Python API behavior in component 102 and multi-process tests in 046.

Use the exact-scope list and role hints below to map its owned files; confirm call edges in the source because directory co-location alone does not establish a runtime dependency. Neighboring routes: [046](../components/046-test-distributed-direct-files-composable-pycute-shard-more.md), [047](../components/047-test-distributed-tensor.md), [096](../components/096-torch-csrc-distributed-direct-files-autograd-c10d-fsdp.md), [101](../components/101-torch-distributed-direct-files-backends-composable-hooks-more.md), [102](../components/102-torch-distributed-optim-pipelining-rpc-tensor.md), [034](../components/034-test-cpp.md) and the matching phase in [repo traversal Phase 9](../README.md#phase-9). These links connect the scope to the generator/runtime/test boundaries; they are not inferred ownership claims.



**Line anchors to open first:**

- [`torch/csrc/distributed/rpc/rpc.h` — python_functions()](<../../../../OSS/pytorch/torch/csrc/distributed/rpc/rpc.h#L7>) · [pinned upstream](https://github.com/pytorch/pytorch/blob/ec57b6910b07c180a33fc6ad614effe5e9772ffd/torch/csrc/distributed/rpc/rpc.h#L7)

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
| [`torch/csrc/distributed/rpc/agent_utils.cpp`](../../../../OSS/pytorch/torch/csrc/distributed/rpc/agent_utils.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/distributed/rpc/agent_utils.h`](../../../../OSS/pytorch/torch/csrc/distributed/rpc/agent_utils.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/distributed/rpc/init.cpp`](../../../../OSS/pytorch/torch/csrc/distributed/rpc/init.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/distributed/rpc/message.cpp`](../../../../OSS/pytorch/torch/csrc/distributed/rpc/message.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/distributed/rpc/message.h`](../../../../OSS/pytorch/torch/csrc/distributed/rpc/message.h) | C/C++ source/header; notable declarations: RPCErrorType, MessageTypeFlags, MessageType, TORCH_API |
| [`torch/csrc/distributed/rpc/metrics/RpcMetricsHandler.h`](../../../../OSS/pytorch/torch/csrc/distributed/rpc/metrics/RpcMetricsHandler.h) | C/C++ source/header; notable declarations: RpcMetricsHandler, RpcMetricsConfig |
| [`torch/csrc/distributed/rpc/metrics/registry.cpp`](../../../../OSS/pytorch/torch/csrc/distributed/rpc/metrics/registry.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/distributed/rpc/profiler/remote_profiler_manager.cpp`](../../../../OSS/pytorch/torch/csrc/distributed/rpc/profiler/remote_profiler_manager.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/distributed/rpc/profiler/remote_profiler_manager.h`](../../../../OSS/pytorch/torch/csrc/distributed/rpc/profiler/remote_profiler_manager.h) | C/C++ source/header; notable declarations: TORCH_API |
| [`torch/csrc/distributed/rpc/profiler/server_process_global_profiler.cpp`](../../../../OSS/pytorch/torch/csrc/distributed/rpc/profiler/server_process_global_profiler.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/distributed/rpc/profiler/server_process_global_profiler.h`](../../../../OSS/pytorch/torch/csrc/distributed/rpc/profiler/server_process_global_profiler.h) | C/C++ source/header; notable declarations: State, StateStackEntry |
| [`torch/csrc/distributed/rpc/py_rref.cpp`](../../../../OSS/pytorch/torch/csrc/distributed/rpc/py_rref.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/distributed/rpc/py_rref.h`](../../../../OSS/pytorch/torch/csrc/distributed/rpc/py_rref.h) | C/C++ source/header; notable declarations: RRefProxyType, PYBIND11_EXPORT |
| [`torch/csrc/distributed/rpc/python_call.cpp`](../../../../OSS/pytorch/torch/csrc/distributed/rpc/python_call.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/distributed/rpc/python_call.h`](../../../../OSS/pytorch/torch/csrc/distributed/rpc/python_call.h) | C/C++ source/header; notable declarations: TORCH_API |
| [`torch/csrc/distributed/rpc/python_functions.cpp`](../../../../OSS/pytorch/torch/csrc/distributed/rpc/python_functions.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/distributed/rpc/python_functions.h`](../../../../OSS/pytorch/torch/csrc/distributed/rpc/python_functions.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/distributed/rpc/python_remote_call.cpp`](../../../../OSS/pytorch/torch/csrc/distributed/rpc/python_remote_call.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/distributed/rpc/python_remote_call.h`](../../../../OSS/pytorch/torch/csrc/distributed/rpc/python_remote_call.h) | C/C++ source/header; notable declarations: TORCH_API |
| [`torch/csrc/distributed/rpc/python_resp.cpp`](../../../../OSS/pytorch/torch/csrc/distributed/rpc/python_resp.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/distributed/rpc/python_resp.h`](../../../../OSS/pytorch/torch/csrc/distributed/rpc/python_resp.h) | C/C++ source/header; notable declarations: TORCH_API |
| [`torch/csrc/distributed/rpc/python_rpc_handler.cpp`](../../../../OSS/pytorch/torch/csrc/distributed/rpc/python_rpc_handler.cpp) | C/C++ source/header; notable declarations: PythonTypeResolver |
| [`torch/csrc/distributed/rpc/python_rpc_handler.h`](../../../../OSS/pytorch/torch/csrc/distributed/rpc/python_rpc_handler.h) | C/C++ source/header; notable declarations: PYBIND11_EXPORT, RRefProxyFunctions, RRefTypeFunctions |
| [`torch/csrc/distributed/rpc/request_callback.cpp`](../../../../OSS/pytorch/torch/csrc/distributed/rpc/request_callback.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/distributed/rpc/request_callback.h`](../../../../OSS/pytorch/torch/csrc/distributed/rpc/request_callback.h) | C/C++ source/header; notable declarations: TORCH_API |
| [`torch/csrc/distributed/rpc/request_callback_impl.cpp`](../../../../OSS/pytorch/torch/csrc/distributed/rpc/request_callback_impl.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/distributed/rpc/request_callback_impl.h`](../../../../OSS/pytorch/torch/csrc/distributed/rpc/request_callback_impl.h) | C/C++ source/header; notable declarations: TORCH_API |
| [`torch/csrc/distributed/rpc/request_callback_no_python.cpp`](../../../../OSS/pytorch/torch/csrc/distributed/rpc/request_callback_no_python.cpp) | C/C++ source/header; notable declarations: DistAutogradContextGuard |
| [`torch/csrc/distributed/rpc/request_callback_no_python.h`](../../../../OSS/pytorch/torch/csrc/distributed/rpc/request_callback_no_python.h) | C/C++ source/header; notable declarations: TORCH_API |
| [`torch/csrc/distributed/rpc/rpc.h`](../../../../OSS/pytorch/torch/csrc/distributed/rpc/rpc.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/distributed/rpc/rpc_agent.cpp`](../../../../OSS/pytorch/torch/csrc/distributed/rpc/rpc_agent.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/distributed/rpc/rpc_agent.h`](../../../../OSS/pytorch/torch/csrc/distributed/rpc/rpc_agent.h) | C/C++ source/header; notable declarations: TORCH_API, hash |
| [`torch/csrc/distributed/rpc/rpc_command_base.h`](../../../../OSS/pytorch/torch/csrc/distributed/rpc/rpc_command_base.h) | C/C++ source/header; notable declarations: RpcCommandBase |
| [`torch/csrc/distributed/rpc/rref_context.cpp`](../../../../OSS/pytorch/torch/csrc/distributed/rpc/rref_context.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/distributed/rpc/rref_context.h`](../../../../OSS/pytorch/torch/csrc/distributed/rpc/rref_context.h) | C/C++ source/header; notable declarations: TORCH_API, PendingUserState |
| [`torch/csrc/distributed/rpc/rref_impl.cpp`](../../../../OSS/pytorch/torch/csrc/distributed/rpc/rref_impl.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/distributed/rpc/rref_impl.h`](../../../../OSS/pytorch/torch/csrc/distributed/rpc/rref_impl.h) | C/C++ source/header; notable declarations: RRef, RRefContext, UserRRef, TORCH_API |
| [`torch/csrc/distributed/rpc/rref_proto.cpp`](../../../../OSS/pytorch/torch/csrc/distributed/rpc/rref_proto.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/distributed/rpc/rref_proto.h`](../../../../OSS/pytorch/torch/csrc/distributed/rpc/rref_proto.h) | C/C++ source/header; notable declarations: TORCH_API |
| [`torch/csrc/distributed/rpc/script_call.cpp`](../../../../OSS/pytorch/torch/csrc/distributed/rpc/script_call.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/distributed/rpc/script_call.h`](../../../../OSS/pytorch/torch/csrc/distributed/rpc/script_call.h) | C/C++ source/header; notable declarations: TORCH_API |
| [`torch/csrc/distributed/rpc/script_remote_call.cpp`](../../../../OSS/pytorch/torch/csrc/distributed/rpc/script_remote_call.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/distributed/rpc/script_remote_call.h`](../../../../OSS/pytorch/torch/csrc/distributed/rpc/script_remote_call.h) | C/C++ source/header; notable declarations: TORCH_API |
| [`torch/csrc/distributed/rpc/script_resp.cpp`](../../../../OSS/pytorch/torch/csrc/distributed/rpc/script_resp.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/distributed/rpc/script_resp.h`](../../../../OSS/pytorch/torch/csrc/distributed/rpc/script_resp.h) | C/C++ source/header; notable declarations: TORCH_API |
| [`torch/csrc/distributed/rpc/tensorpipe_agent.cpp`](../../../../OSS/pytorch/torch/csrc/distributed/rpc/tensorpipe_agent.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/distributed/rpc/tensorpipe_agent.h`](../../../../OSS/pytorch/torch/csrc/distributed/rpc/tensorpipe_agent.h) | C/C++ source/header; notable declarations: Context, Error, Listener, Message, Pipe, TORCH_API, AtomicJitFuture, ClientPipe |
| [`torch/csrc/distributed/rpc/tensorpipe_cuda.cpp`](../../../../OSS/pytorch/torch/csrc/distributed/rpc/tensorpipe_cuda.cpp) | C/C++ source/header; notable declarations: TensorpipeCudaConverter |
| [`torch/csrc/distributed/rpc/tensorpipe_utils.cpp`](../../../../OSS/pytorch/torch/csrc/distributed/rpc/tensorpipe_utils.cpp) | C/C++ source/header; notable declarations: TensorpipeCpuConverter |
| [`torch/csrc/distributed/rpc/tensorpipe_utils.h`](../../../../OSS/pytorch/torch/csrc/distributed/rpc/tensorpipe_utils.h) | C/C++ source/header; notable declarations: Message, Allocation, Descriptor, TensorpipeDeviceTypeConverter, TORCH_API, TensorpipeWriteBuffers, TensorpipeReadBuffers |
| [`torch/csrc/distributed/rpc/testing/faulty_tensorpipe_agent.cpp`](../../../../OSS/pytorch/torch/csrc/distributed/rpc/testing/faulty_tensorpipe_agent.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/distributed/rpc/testing/faulty_tensorpipe_agent.h`](../../../../OSS/pytorch/torch/csrc/distributed/rpc/testing/faulty_tensorpipe_agent.h) | C/C++ source/header; notable declarations: TORCH_API |
| [`torch/csrc/distributed/rpc/testing/init.cpp`](../../../../OSS/pytorch/torch/csrc/distributed/rpc/testing/init.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/distributed/rpc/testing/testing.h`](../../../../OSS/pytorch/torch/csrc/distributed/rpc/testing/testing.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/distributed/rpc/torchscript_functions.cpp`](../../../../OSS/pytorch/torch/csrc/distributed/rpc/torchscript_functions.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/distributed/rpc/torchscript_functions.h`](../../../../OSS/pytorch/torch/csrc/distributed/rpc/torchscript_functions.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/distributed/rpc/types.cpp`](../../../../OSS/pytorch/torch/csrc/distributed/rpc/types.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/distributed/rpc/types.h`](../../../../OSS/pytorch/torch/csrc/distributed/rpc/types.h) | C/C++ source/header; notable declarations: TORCH_API, Hash |
| [`torch/csrc/distributed/rpc/unpickled_python_call.cpp`](../../../../OSS/pytorch/torch/csrc/distributed/rpc/unpickled_python_call.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/distributed/rpc/unpickled_python_call.h`](../../../../OSS/pytorch/torch/csrc/distributed/rpc/unpickled_python_call.h) | C/C++ source/header; notable declarations: TORCH_API |
| [`torch/csrc/distributed/rpc/unpickled_python_remote_call.cpp`](../../../../OSS/pytorch/torch/csrc/distributed/rpc/unpickled_python_remote_call.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/distributed/rpc/unpickled_python_remote_call.h`](../../../../OSS/pytorch/torch/csrc/distributed/rpc/unpickled_python_remote_call.h) | C/C++ source/header; notable declarations: TORCH_API |
| [`torch/csrc/distributed/rpc/utils.cpp`](../../../../OSS/pytorch/torch/csrc/distributed/rpc/utils.cpp) | C/C++ source/header; notable declarations: Ent |
| [`torch/csrc/distributed/rpc/utils.h`](../../../../OSS/pytorch/torch/csrc/distributed/rpc/utils.h) | C/C++ source/header; follow included declarations and callers |

</details>
