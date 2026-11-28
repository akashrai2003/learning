# Diffusion runtime: distributed/device communicators

**Scope:** python/sglang/multimodal_gen/runtime/distributed/device_communicators · **Tracked files:** 10 · **Revision:** 0d311f2508d8

Launcher, loader, pipeline, stages and model components collaborate through runtime contracts. Follow a request from config/model selection through stages to output, including residency/offload and output materialization.

## How the files collaborate

The diffusion request selects a model/config, constructs components and stage executors, runs preprocessing/denoising/decoding stages, and materializes output. Follow component residency and device/stream transitions as well as stage contracts; check how cancellation, offload and model-specific pipelines alter the generic path.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 10 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [python/sglang/multimodal_gen/runtime/distributed/device_communicators/__init__.py :L1-L1](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/distributed/device_communicators/__init__.py#L1-L1) | .py | Python implementation/support module; follow imports and callers. |
| [python/sglang/multimodal_gen/runtime/distributed/device_communicators/base_device_communicator.py :L20-L44](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/distributed/device_communicators/base_device_communicator.py#L20-L44) | .py | defines: _ipc_all_to_all_4d, DistributedAutograd, DeviceCommunicatorBase |
| [python/sglang/multimodal_gen/runtime/distributed/device_communicators/cpu_communicator.py :L14-L38](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/distributed/device_communicators/cpu_communicator.py#L14-L38) | .py | defines: CpuCommunicator |
| [python/sglang/multimodal_gen/runtime/distributed/device_communicators/cuda_communicator.py :L15-L39](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/distributed/device_communicators/cuda_communicator.py#L15-L39) | .py | defines: CudaCommunicator |
| [python/sglang/multimodal_gen/runtime/distributed/device_communicators/flashinfer_ulysses.py :L27-L51](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/distributed/device_communicators/flashinfer_ulysses.py#L27-L51) | .py | doc: Optional BF16/FP16 Ulysses layout transforms using FlashInfer's public API. defines: enabled, _Context, _eligible, _context, exchange, exchange_qkv, close_all |
| [python/sglang/multimodal_gen/runtime/distributed/device_communicators/ipc_a2a.py :L29-L53](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/distributed/device_communicators/ipc_a2a.py#L29-L53) | .py | doc: CUDA-IPC transport for 2-rank Ulysses all-to-all. defines: _Unsupported, ipc_shareable_zeros, _peer_cuda_device, IpcA2AState, ipc_a2a_ready |
| [python/sglang/multimodal_gen/runtime/distributed/device_communicators/ipc_a2a_multi.py :L84-L108](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/distributed/device_communicators/ipc_a2a_multi.py#L84-L108) | .py | doc: Copy-engine transport for N-rank Ulysses all-to-all on one host. defines: IpcPeerTimeoutError, describe_peer_timeouts, _sm_count, _PipelinePlan, _auto_pipeline_groups, _member_devices,… |
| [python/sglang/multimodal_gen/runtime/distributed/device_communicators/pynccl.py :L35-L59](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/distributed/device_communicators/pynccl.py#L35-L59) | .py | defines: _patched_set_stream, _get_current_stream, PyNcclCommunicator |
| [python/sglang/multimodal_gen/runtime/distributed/device_communicators/pynccl_wrapper.py :L49-L73](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/distributed/device_communicators/pynccl_wrapper.py#L49-L73) | .py | defines: _find_nccl_library, ncclUniqueId, ncclDataTypeEnum, ncclRedOpTypeEnum, Function, NCCLLibrary |
| [python/sglang/multimodal_gen/runtime/distributed/device_communicators/tp_peer_partial.py :L34-L58](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/distributed/device_communicators/tp_peer_partial.py#L34-L58) | .py | doc: Peer-readable staging for the partial sums of a two-rank TP group. defines: _open_peer, TpPeerPartials, staged_partials |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
