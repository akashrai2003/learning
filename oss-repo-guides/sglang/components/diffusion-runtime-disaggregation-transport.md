# Diffusion runtime: disaggregation/transport

**Scope:** python/sglang/multimodal_gen/runtime/disaggregation/transport · **Tracked files:** 8 · **Revision:** 0d311f2508d8

Launcher, loader, pipeline, stages and model components collaborate through runtime contracts. Follow a request from config/model selection through stages to output, including residency/offload and output materialization.

## How the files collaborate

The diffusion request selects a model/config, constructs components and stage executors, runs preprocessing/denoising/decoding stages, and materializes output. Follow component residency and device/stream transitions as well as stage contracts; check how cancellation, offload and model-specific pipelines alter the generic path.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 8 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [python/sglang/multimodal_gen/runtime/disaggregation/transport/__init__.py :L1-L2](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/disaggregation/transport/__init__.py#L1-L2) | .py | doc: Transport layer for disaggregated diffusion pipelines. |
| [python/sglang/multimodal_gen/runtime/disaggregation/transport/allocator.py :L15-L39](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/disaggregation/transport/allocator.py#L15-L39) | .py | doc: Buddy-system memory allocator for TransferTensorBuffer. defines: Block, BuddyAllocator |
| [python/sglang/multimodal_gen/runtime/disaggregation/transport/buffer.py :L22-L46](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/disaggregation/transport/buffer.py#L22-L46) | .py | doc: TransferTensorBuffer: memory staging area for disaggregated tensor transfer. defines: SlotHandle, TransferTensorBuffer |
| [python/sglang/multimodal_gen/runtime/disaggregation/transport/codec.py :L35-L59](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/disaggregation/transport/codec.py#L35-L59) | .py | doc: Zero-copy tensor codec for ZMQ multipart messages. defines: dtype_to_str, str_to_dtype, TensorWrapper, TensorDescriptor, pack_tensors, send_tensors, unpack_tensors |
| [python/sglang/multimodal_gen/runtime/disaggregation/transport/engine.py :L12-L36](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/disaggregation/transport/engine.py#L12-L36) | .py | doc: Transfer engine abstraction for tensor transfer between role instances. defines: _check_mooncake, BaseTransferEngine, MooncakeDiffusionEngine, create_transfer_engine |
| [python/sglang/multimodal_gen/runtime/disaggregation/transport/manager.py :L23-L47](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/disaggregation/transport/manager.py#L23-L47) | .py | doc: Per-instance transfer manager for disaggregated diffusion roles. defines: StagedTransfer, PendingReceive, DiffusionTransferManager |
| [python/sglang/multimodal_gen/runtime/disaggregation/transport/protocol.py :L15-L39](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/disaggregation/transport/protocol.py#L15-L39) | .py | doc: Transfer protocol messages for disaggregated diffusion. defines: TransferMsgType, TransferStagedMsg, TransferAllocMsg, TransferAllocatedMsg, TransferPushMsg, TransferPushedMsg, Transfe… |
| [python/sglang/multimodal_gen/runtime/disaggregation/transport/request.py :L36-L60](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/disaggregation/transport/request.py#L36-L60) | .py | doc: Restricted pickle decoding for the HTTP frontend -> diffusion head hop. defines: request_pickle_globals, RequestUnpickler |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
