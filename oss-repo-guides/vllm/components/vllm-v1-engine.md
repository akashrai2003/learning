# Vllm / V1 / Engine

**Repository:** vLLM · **Pinned revision:** [`d9c167204953cfa654e512b96453524f756e64e6`](https://github.com/vllm-project/vllm/tree/d9c167204953cfa654e512b96453524f756e64e6) · **Tracked files:** 15

## Component responsibility

This guide groups the tracked files owned by `vllm/v1/engine` (or this directory’s direct files) into one study unit. Read the files as a connected subsystem: locate the public or local entry point, identify the state it creates and mutates, follow calls into adjacent components, and finish at the tests/build/configuration that enforce its contract. The repository-wide process and request path is in the [vLLM traversal README](../README.md).

### Request normalization, engine transport, and response ownership

This directory is the client-side and process-facing lifecycle around inference. The [`InputProcessor`](../../../../OSS/vllm/vllm/v1/engine/input_processor.py#L54-L95) converts public prompts and options into normalized engine input. It handles prompt variants, multimodal payloads, tokenizer access, validation and trace metadata before scheduling. It should not own queue policy or GPU tensors; those belong to the scheduler and runner.

[`AsyncLLM`](../../../../OSS/vllm/vllm/v1/engine/async_llm.py#L104-L145) owns the caller-facing asynchronous API. `add_request` sends prepared work into the engine client, while `generate` yields request output deltas as they arrive. Cancellation is a lifecycle operation: an abandoned async generator must abort the request, and request cleanup must happen even if the engine process fails while a consumer is suspended. Read `shutdown`, background output handling, health checks, and finalization beside the normal generation path.

[`EngineCoreClient`](../../../../OSS/vllm/vllm/v1/engine/core_client.py#L97-L160) hides the local versus multiprocessing transport. A local client may look like direct calls; an MP client uses queues/ZMQ/process management and must serialize request/output messages. Treat the process boundary as a protocol: request identity and cancellation must survive transport; shutdown needs readiness and health signaling; tensors may need shared-memory/IPC handling rather than ordinary Python pickling. `tensor_ipc.py` covers a separate tensor transfer helper, not all engine messages.

[`EngineCore`](../../../../OSS/vllm/vllm/v1/engine/core.py#L132-L180) owns the core iteration and calls the scheduler/worker. Its `step` is the central state transition: gather pending inputs, update requests, schedule work, invoke the executor, then reconcile outputs. Keep this separate from the async API and from the scheduler: the engine coordinates execution order, while the scheduler decides which tokens/requests fit in one iteration.

The return path is not just a token list. [`OutputProcessor`](../../../../OSS/vllm/vllm/v1/engine/output_processor.py#L587-L640) tracks per-request sampling state, logprobs, finish status and output deltas; [`IncrementalDetokenizer`](../../../../OSS/vllm/vllm/v1/engine/detokenizer.py#L76-L122) must preserve text across token boundaries and stop-string checks. Stream chunking and `RequestOutputCollector` define when a caller observes partial output versus the final object. API protocol adapters above this package then convert those objects to OpenAI/gRPC/etc. wire shapes.

#### Follow normal, cancellation, and failure paths

1. Start at `InputProcessor.process_inputs` and record what is normalized, tokenized, validated, or left as modality payload.
2. Trace request ID and sampling inputs through `AsyncLLM.add_request` into the client; compare local and multiprocessing clients.
3. Follow engine-core admission and step into the [scheduler component](vllm-v1-core.md), then into the [worker component](vllm-v1-worker.md). Label every process/rank boundary and serialized DTO.
4. Follow output deltas through `OutputProcessor`, logprobs and detokenization back into the `AsyncLLM.generate` yield.
5. Repeat with cancellation while waiting for output, an input validation error, and a dead/unhealthy core. For each, state who cleans up queue entries, request state, workers, and resources.

The most relevant neighboring suites are [`test_async_llm.py`](../../../../OSS/vllm/tests/v1/engine/test_async_llm.py#L1-L80), [`test_engine_core_client.py`](../../../../OSS/vllm/tests/v1/engine/test_engine_core_client.py#L1-L80), [`test_inputs_during_step.py`](../../../../OSS/vllm/tests/v1/engine/test_inputs_during_step.py#L74-L145), and [`test_output_processor.py`](../../../../OSS/vllm/tests/v1/engine/test_output_processor.py#L63-L150). They cover different contracts: API lifecycle, transport, concurrently arriving inputs, and output construction. A helper-level test alone does not establish HTTP/SSE behavior.

## File-by-file map

Each row links to a real source line when the file has a discoverable declaration; the name/docstring note helps you choose what to read first. For every implementation file, continue beyond the first symbol to its callers, helpers, error path, and nearest test.

| Tracked file | Entry symbols / file role |
|---|---|
| [`vllm/v1/engine/__init__.py#L44`](../../../../OSS/vllm/vllm/v1/engine/__init__.py#L44) | Process checkpoint lifecycle of an engine. It serves only while **Symbols:** `CheckpointState` (L44), `is_restored` (L58), `EEPNotificationType` (L64), `EngineHealthState` (L69), `FinishReason` (L77), `__str__` (L97), `PrefixHashConfig` (L102), `EngineCoreReadyResponse` (L118). |
| [`vllm/v1/engine/admission_control.py#L7`](../../../../OSS/vllm/vllm/v1/engine/admission_control.py#L7) | Lock-free admission stats shared by API server processes. **Symbols:** `AdmissionCounterBuffer` (L7), `__getitem__` (L8), `__setitem__` (L10), `SharedAdmissionStats` (L13), `__init__` (L28), `num_counters` (L42), `set_num_requests` (L45), `get_num_requests` (L48). |
| [`vllm/v1/engine/async_llm.py#L92`](../../../../OSS/vllm/vllm/v1/engine/async_llm.py#L92) | Wrapper for errors from the input stream generator. **Symbols:** `InputStreamError` (L92), `__init__` (L99), `AsyncLLM` (L104), `__init__` (L107), `from_vllm_config` (L264), `from_engine_args` (L293), `__del__` (L316), `shutdown` (L319). |
| [`vllm/v1/engine/coordinator.py#L23`](../../../../OSS/vllm/vllm/v1/engine/coordinator.py#L23) | Coordinator process used for data-parallel deployments (DP>1). **Symbols:** `DPCoordinator` (L23), `_wait_for_zmq_addrs` (L56), `__init__` (L76), `get_stats_publish_address` (L129), `get_engine_socket_addresses` (L132), `shutdown` (L136), `EngineState` (L142), `__init__` (L143). |
| [`vllm/v1/engine/core.py#L132`](../../../../OSS/vllm/vllm/v1/engine/core.py#L132) | Inner loop of vLLM's Engine. **Symbols:** `EngineCore` (L132), `__init__` (L135), `_initialize_kv_caches` (L297), `_initialize_effective_attention_block_size` (L458), `get_supported_tasks` (L473), `_log_pooler_config` (L478), `log_field` (L509), `get_kv_cache_group_metadata` (L532). |
| [`vllm/v1/engine/core_client.py#L87`](../../../../OSS/vllm/vllm/v1/engine/core_client.py#L87) | Copy of request with its prompt token ids as an int32 ndarray, which is **Symbols:** `_with_packed_prompt` (L87), `EngineCoreClient` (L97), `get_kv_event_sources` (L107), `make_client` (L112), `make_async_mp_client` (L154), `shutdown` (L190), `get_output` (L192), `get_supported_tasks` (L195). |
| [`vllm/v1/engine/detokenizer.py#L36`](../../../../OSS/vllm/vllm/v1/engine/detokenizer.py#L36) | Return a prompt tail that primes a `DecodeStream` like the full prompt. **Symbols:** `get_decode_stream_seed` (L36), `uses_fast_detokenizer` (L71), `IncrementalDetokenizer` (L76), `__init__` (L77), `output_token_ids` (L82), `num_output_tokens` (L85), `update` (L88), `get_next_output_text` (L92). |
| [`vllm/v1/engine/exceptions.py#L8`](../../../../OSS/vllm/vllm/v1/engine/exceptions.py#L8) | Raised when a AsyncLLM.generate() fails. Recoverable. **Symbols:** `EngineGenerateError` (L8), `EngineDeadError` (L14), `__init__` (L26), `EngineUnhealthyError` (L33), `__init__` (L43), `EngineSleepingError` (L49), `__init__` (L52). |
| [`vllm/v1/engine/input_processor.py#L41`](../../../../OSS/vllm/vllm/v1/engine/input_processor.py#L41) | Whether a raw prompt (or either side of an encoder-decoder prompt) **Symbols:** `_has_multimodal_data` (L41), `InputProcessor` (L54), `__init__` (L55), `process_inputs_async` (L99), `tokenizer` (L114), `get_tokenizer` (L117), `_build_logits_processors_params_validator` (L120), `resolve_watermarking` (L135). |
| [`vllm/v1/engine/llm_engine.py#L54`](../../../../OSS/vllm/vllm/v1/engine/llm_engine.py#L54) | Legacy LLMEngine for backwards compatibility. **Symbols:** `LLMEngine` (L54), `__init__` (L57), `from_vllm_config` (L161), `from_engine_args` (L178), `get_num_unfinished_requests` (L204), `has_unfinished_requests` (L207), `has_unfinished_requests_dp` (L213), `get_supported_tasks` (L221). |
| [`vllm/v1/engine/logprobs.py#L31`](../../../../OSS/vllm/vllm/v1/engine/logprobs.py#L31) | Python implementation module: LogprobsProcessor, from_new_request, _update_sample_logprobs, _update_prompt_logprobs, _append_rows, _decode_rows. Trace its callers, state owner, return contract, and nearest test. **Symbols:** `LogprobsProcessor` (L31), `from_new_request` (L48), `_update_sample_logprobs` (L77), `_update_prompt_logprobs` (L104), `_append_rows` (L129), `_decode_rows` (L162), `pop_prompt_logprobs` (L190), `pop_prompt_token_id_logprobs` (L210). |
| [`vllm/v1/engine/output_processor.py#L55`](../../../../OSS/vllm/vllm/v1/engine/output_processor.py#L55) | Collects streamed RequestOutputs per individual request, **Symbols:** `RequestOutputCollector` (L55), `__init__` (L63), `put` (L71), `get` (L87), `get_nowait` (L97), `close` (L107), `__del__` (L112), `_is_chunk_boundary` (L118). |
| [`vllm/v1/engine/parallel_sampling.py#L13`](../../../../OSS/vllm/vllm/v1/engine/parallel_sampling.py#L13) | Info, state & processing for parallel sampling request. **Symbols:** `ParentRequest` (L13), `__init__` (L42), `_get_child_sampling_params` (L60), `get_child_info` (L92), `n` (L107), `get_outputs` (L110), `observe_prefill` (L138), `observe_num_generation_tokens` (L145). |
| [`vllm/v1/engine/tensor_ipc.py#L31`](../../../../OSS/vllm/vllm/v1/engine/tensor_ipc.py#L31) | Tensor IPC transport via torch.multiprocessing.Queue. **Symbols:** `TensorIpcData` (L31), `TensorIpcSender` (L44), `__init__` (L51), `new_message` (L57), `__call__` (L61), `_Sender` (L101), `TensorIpcReceiver` (L106), `__init__` (L112). |
| [`vllm/v1/engine/utils.py#L47`](../../../../OSS/vllm/vllm/v1/engine/utils.py#L47) | Return the EngineCore process-manager shutdown timeout. **Symbols:** `get_engine_process_shutdown_timeout` (L47), `CoreEngineState` (L76), `CoreEngine` (L82), `__init__` (L85), `EngineZmqBindAddresses` (L93), `EngineZmqAddresses` (L101), `EngineZmqListeners` (L119), `addresses` (L124). |

## Read the component as a system

1. Start from the file that accepts the component’s input: route/CLI, engine request, model/config loader, operator wrapper, or build target. Write down the exact input type and which validation belongs here.
2. Follow the main implementation symbol into the next owner. Record state before and after, allocations/ownership, synchronization, errors, and observable output.
3. Pair each behavior with the closest test. For CUDA/native code, also trace Python/custom-op registration, CMake source selection, architecture guards, and fallback behavior.
4. Return to the [repository traversal](../README.md) to connect this local module to the full request lifecycle. Read repository `AGENTS.md` before changing a domain; this guide performs no build or tests.

## Questions to answer while reading

- Which invariant does this component own, and which neighboring layer assumes it?
- What happens for unsupported dtype/shape/device, missing dependency, cancellation, and partial failure?
- Which values are borrowed, copied, persisted, sent over IPC, or freed here?
- Which test fails if its public or cross-process contract changes?

**Coverage ledger:** 15 tracked paths at `d9c167204953cfa654e512b96453524f756e64e6` are assigned to this page. A file is understood only after you have read its full implementation or identified its generated/binary/vendor provenance and followed its producer/consumer.

<!-- OSS_CURRICULUM_BACKLINKS:v1 -->
## Curriculum connections

These readings connect the implementation in this component to its theory and practice. Use the source line in each reading to follow the same behavior back into code.

### Original readings and projects
- [Module 01 — The Inference System Map](../../../originals/inference-engineering-curriculum/modules/01-inference-system-map.md)
- [Module 55 — TensorRT-LLM and Runtime Integration](../../../originals/pytorch-systems-and-deployment-curriculum/modules/55-tensorrt-llm-and-runtime-integration.md)

### Combined weekly plans
- [Week 01: Reproducible lab and a useful serving baseline](../../../weeks/week-01.md)
- [Week 33: Runtime alternatives and deployment choices](../../../weeks/week-33.md)
