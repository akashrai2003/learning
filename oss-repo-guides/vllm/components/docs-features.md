# Docs / Features

**Repository:** vLLM · **Pinned revision:** [`d9c167204953cfa654e512b96453524f756e64e6`](https://github.com/vllm-project/vllm/tree/d9c167204953cfa654e512b96453524f756e64e6) · **Tracked files:** 66

## Component responsibility

This guide groups the tracked files owned by `docs/features` (or this directory’s direct files) into one study unit. Read the files as a connected subsystem: locate the public or local entry point, identify the state it creates and mutates, follow calls into adjacent components, and finish at the tests/build/configuration that enforce its contract. The repository-wide process and request path is in the [vLLM traversal README](../README.md).

## File-by-file map

Each row links to a real source line when the file has a discoverable declaration; the name/docstring note helps you choose what to read first. For every implementation file, continue beyond the first symbol to its callers, helpers, error path, and nearest test.

| Tracked file | Entry symbols / file role |
|---|---|
| [`docs/features/README.md#L1`](../../../../OSS/vllm/docs/features/README.md#L1) | Documentation contract or contributor workflow; connect its promises to the implementation and tests. |
| [`docs/features/automatic_prefix_caching.md#L1`](../../../../OSS/vllm/docs/features/automatic_prefix_caching.md#L1) | Documentation contract or contributor workflow; connect its promises to the implementation and tests. |
| [`docs/features/batch_invariance.md#L1`](../../../../OSS/vllm/docs/features/batch_invariance.md#L1) | # regardless of batch size or order |
| [`docs/features/context_extension.md#L1`](../../../../OSS/vllm/docs/features/context_extension.md#L1) | Documentation contract or contributor workflow; connect its promises to the implementation and tests. |
| [`docs/features/cross_encoder_cache.md#L1`](../../../../OSS/vllm/docs/features/cross_encoder_cache.md#L1) | Documentation contract or contributor workflow; connect its promises to the implementation and tests. |
| [`docs/features/custom_arguments.md#L1`](../../../../OSS/vllm/docs/features/custom_arguments.md#L1) | Documentation contract or contributor workflow; connect its promises to the implementation and tests. |
| [`docs/features/custom_logitsprocs.md#L61`](../../../../OSS/vllm/docs/features/custom_logitsprocs.md#L61) | Documentation contract or contributor workflow; connect its promises to the implementation and tests. **Symbols:** `TargetTokenLogitsProcessor` (L61), `__init__` (L65), `add_request` (L75), `apply_staged_writes` (L80), `apply` (L83), `TargetTokenLogitsProcessor` (L183). |
| [`docs/features/disagg_encoder.md#L1`](../../../../OSS/vllm/docs/features/disagg_encoder.md#L1) | Documentation contract or contributor workflow; connect its promises to the implementation and tests. |
| [`docs/features/disagg_prefill.md#L1`](../../../../OSS/vllm/docs/features/disagg_prefill.md#L1) | Documentation contract or contributor workflow; connect its promises to the implementation and tests. |
| [`docs/features/ec_cpu_connector.md#L1`](../../../../OSS/vllm/docs/features/ec_cpu_connector.md#L1) | Documentation contract or contributor workflow; connect its promises to the implementation and tests. |
| [`docs/features/engram.md#L1`](../../../../OSS/vllm/docs/features/engram.md#L1) | --engram-config.cpu_offload false \ |
| [`docs/features/index_cache.md#L1`](../../../../OSS/vllm/docs/features/index_cache.md#L1) | vllm serve deepseek-ai/DeepSeek-V3.2 \ |
| [`docs/features/initialized_snapshots.md#L1`](../../../../OSS/vllm/docs/features/initialized_snapshots.md#L1) | Documentation contract or contributor workflow; connect its promises to the implementation and tests. |
| [`docs/features/interleaved_thinking.md#L48`](../../../../OSS/vllm/docs/features/interleaved_thinking.md#L48) | Documentation contract or contributor workflow; connect its promises to the implementation and tests. **Symbols:** `get_current_weather` (L48). |
| [`docs/features/kv_offloading_usage.md#L1`](../../../../OSS/vllm/docs/features/kv_offloading_usage.md#L1) | kv_transfer_params = {"remote_decoder": {"kv_request_id": "<unique-transfer-id>"}} |
| [`docs/features/lora.md#L182`](../../../../OSS/vllm/docs/features/lora.md#L182) | vllm serve model --enable-lora --max-lora-rank 64 **Symbols:** `S3LoRAResolver` (L182), `__init__` (L183), `resolve_lora` (L188), `get_prompt` (L372). |
| [`docs/features/mooncake_connector_usage.md#L1`](../../../../OSS/vllm/docs/features/mooncake_connector_usage.md#L1) | Documentation contract or contributor workflow; connect its promises to the implementation and tests. |
| [`docs/features/mooncake_ec_connector_usage.md#L1`](../../../../OSS/vllm/docs/features/mooncake_ec_connector_usage.md#L1) | uv pip install mooncake-transfer-engine-cuda13 |
| [`docs/features/mooncake_store_connector_usage.md#L1`](../../../../OSS/vllm/docs/features/mooncake_store_connector_usage.md#L1) | Documentation contract or contributor workflow; connect its promises to the implementation and tests. |
| [`docs/features/moriio_connector_usage.md#L1`](../../../../OSS/vllm/docs/features/moriio_connector_usage.md#L1) | export VLLM_ROCM_USE_AITER=1 |
| [`docs/features/multimodal_inputs.md#L257`](../../../../OSS/vllm/docs/features/multimodal_inputs.md#L257) | audio, sr = load_audio("long_audio.wav", sr=16000) **Symbols:** `make_query_prompt` (L257), `make_caption_prompt` (L264), `encode_base64_content_from_url` (L1199). |
| [`docs/features/nixl_connector_compatibility.md#L1`](../../../../OSS/vllm/docs/features/nixl_connector_compatibility.md#L1) | Documentation contract or contributor workflow; connect its promises to the implementation and tests. |
| [`docs/features/nixl_connector_usage.md#L1`](../../../../OSS/vllm/docs/features/nixl_connector_usage.md#L1) | export UCX_TLS=all  # or specify specific transports like "rc,ud,sm,^cuda_ipc" ..etc |
| [`docs/features/per_request_metrics.md#L1`](../../../../OSS/vllm/docs/features/per_request_metrics.md#L1) | Documentation contract or contributor workflow; connect its promises to the implementation and tests. |
| [`docs/features/preload.md#L1`](../../../../OSS/vllm/docs/features/preload.md#L1) | vllm preload --model /path/to/model --tensor-parallel-size 4 \ |
| [`docs/features/prompt_embeds.md#L1`](../../../../OSS/vllm/docs/features/prompt_embeds.md#L1) | Documentation contract or contributor workflow; connect its promises to the implementation and tests. |
| [`docs/features/quantization/README.md#L136`](../../../../OSS/vllm/docs/features/quantization/README.md#L136) | import my_quant_plugin **Symbols:** `MyQuantConfig` (L136), `get_name` (L139), `get_supported_act_dtypes` (L142), `get_min_capability` (L146), `get_config_filenames` (L151), `from_config` (L156), `get_quant_method` (L160), `MyQuantLinearMethod` (L192). |
| [`docs/features/quantization/auto_awq.md#L1`](../../../../OSS/vllm/docs/features/quantization/auto_awq.md#L1) | Documentation contract or contributor workflow; connect its promises to the implementation and tests. |
| [`docs/features/quantization/b12x.md#L1`](../../../../OSS/vllm/docs/features/quantization/b12x.md#L1) | Documentation contract or contributor workflow; connect its promises to the implementation and tests. |
| [`docs/features/quantization/bnb.md#L1`](../../../../OSS/vllm/docs/features/quantization/bnb.md#L1) | model_id = "unsloth/tinyllama-bnb-4bit" |
| [`docs/features/quantization/formats.md#L1`](../../../../OSS/vllm/docs/features/quantization/formats.md#L1) | Documentation contract or contributor workflow; connect its promises to the implementation and tests. |
| [`docs/features/quantization/fp8_vit_attn.md#L1`](../../../../OSS/vllm/docs/features/quantization/fp8_vit_attn.md#L1) | vllm serve $MODEL \ |
| [`docs/features/quantization/gguf.md#L1`](../../../../OSS/vllm/docs/features/quantization/gguf.md#L1) | vllm serve unsloth/Qwen3-0.6B-GGUF:Q4_K_M --tokenizer Qwen/Qwen3-0.6B |
| [`docs/features/quantization/gptqmodel.md#L1`](../../../../OSS/vllm/docs/features/quantization/gptqmodel.md#L1) | Documentation contract or contributor workflow; connect its promises to the implementation and tests. |
| [`docs/features/quantization/inc.md#L1`](../../../../OSS/vllm/docs/features/quantization/inc.md#L1) | # autoround = AutoRound(model, tokenizer, nsamples=512, iters=1000, low_gpu_mem_usage=True, bits=bits, group_size=group_size, sym=sym) |
| [`docs/features/quantization/kernels.md#L1`](../../../../OSS/vllm/docs/features/quantization/kernels.md#L1) | Documentation contract or contributor workflow; connect its promises to the implementation and tests. |
| [`docs/features/quantization/llm_compressor/README.md#L1`](../../../../OSS/vllm/docs/features/quantization/llm_compressor/README.md#L1) | Documentation contract or contributor workflow; connect its promises to the implementation and tests. |
| [`docs/features/quantization/llm_compressor/fp8.md#L1`](../../../../OSS/vllm/docs/features/quantization/llm_compressor/fp8.md#L1) | recipe = QuantizationModifier( |
| [`docs/features/quantization/llm_compressor/int4.md#L67`](../../../../OSS/vllm/docs/features/quantization/llm_compressor/int4.md#L67) | ds = load_dataset("HuggingFaceH4/ultrachat_200k", split="train_sft") **Symbols:** `preprocess` (L67), `tokenize` (L71). |
| [`docs/features/quantization/llm_compressor/int8_w4a8.md#L62`](../../../../OSS/vllm/docs/features/quantization/llm_compressor/int8_w4a8.md#L62) | ds = load_dataset("HuggingFaceH4/ultrachat_200k", split="train_sft") **Symbols:** `preprocess` (L62), `tokenize` (L66). |
| [`docs/features/quantization/llm_compressor/int8_w8a8.md#L72`](../../../../OSS/vllm/docs/features/quantization/llm_compressor/int8_w8a8.md#L72) | ds = load_dataset("HuggingFaceH4/ultrachat_200k", split="train_sft") **Symbols:** `preprocess` (L72), `tokenize` (L76). |
| [`docs/features/quantization/modelopt.md#L108`](../../../../OSS/vllm/docs/features/quantization/modelopt.md#L108) | Documentation contract or contributor workflow; connect its promises to the implementation and tests. **Symbols:** `forward_loop` (L108), `main` (L136). |
| [`docs/features/quantization/online.md#L1`](../../../../OSS/vllm/docs/features/quantization/online.md#L1) | llm = LLM("meta-llama/Llama-3.1-8B", quantization="fp8_per_tensor") |
| [`docs/features/quantization/quantized_kvcache.md#L132`](../../../../OSS/vllm/docs/features/quantization/quantized_kvcache.md#L132) | vllm serve <model> \ **Symbols:** `process_and_tokenize` (L132), `build_recipe` (L143), `main` (L158). |
| [`docs/features/quantization/quark.md#L1`](../../../../OSS/vllm/docs/features/quantization/quark.md#L1) | vllm serve fxmarty/qwen1.5_moe_a2.7b_chat_w_fp4_a_fp6_e2m3 --tensor-parallel-size 1 |
| [`docs/features/quantization/torchao.md#L1`](../../../../OSS/vllm/docs/features/quantization/torchao.md#L1) | # Choose the CUDA version that matches your system (cu126, cu128, etc.) |
| [`docs/features/reasoning_outputs.md#L486`](../../../../OSS/vllm/docs/features/reasoning_outputs.md#L486) | response = client.chat.completions.create( **Symbols:** `ExampleParser` (L486), `__init__` (L487), `extract_reasoning_streaming` (L490), `extract_reasoning` (L507), `DeepSeekReasoner` (L543), `from_tokenizer` (L554), `is_reasoning_end` (L560), `is_reasoning_end_streaming` (L563). |
| [`docs/features/sleep_mode.md#L1`](../../../../OSS/vllm/docs/features/sleep_mode.md#L1) | # Put the engine to sleep (level=1: offload weights to CPU RAM, discard KV cache) |
| [`docs/features/speculative_decoding/README.md#L105`](../../../../OSS/vllm/docs/features/speculative_decoding/README.md#L105) | from vllm.v1.worker.gpu.spec_decode.eagle.config import Eagle3SpeculatorConfig **Symbols:** `MySpeculatorConfig` (L105), `apply_options` (L111), `register` (L118). |
| [`docs/features/speculative_decoding/acceptance_metrics.md#L1`](../../../../OSS/vllm/docs/features/speculative_decoding/acceptance_metrics.md#L1) | Documentation contract or contributor workflow; connect its promises to the implementation and tests. |
| [`docs/features/speculative_decoding/adaptive_verification.md#L1`](../../../../OSS/vllm/docs/features/speculative_decoding/adaptive_verification.md#L1) | Documentation contract or contributor workflow; connect its promises to the implementation and tests. |
| [`docs/features/speculative_decoding/dfly.md#L1`](../../../../OSS/vllm/docs/features/speculative_decoding/dfly.md#L1) | Documentation contract or contributor workflow; connect its promises to the implementation and tests. |
| [`docs/features/speculative_decoding/draft_model.md#L1`](../../../../OSS/vllm/docs/features/speculative_decoding/draft_model.md#L1) | Documentation contract or contributor workflow; connect its promises to the implementation and tests. |
| [`docs/features/speculative_decoding/dynamic_speculative_decoding.md#L1`](../../../../OSS/vllm/docs/features/speculative_decoding/dynamic_speculative_decoding.md#L1) | Documentation contract or contributor workflow; connect its promises to the implementation and tests. |
| [`docs/features/speculative_decoding/eagle.md#L1`](../../../../OSS/vllm/docs/features/speculative_decoding/eagle.md#L1) | Documentation contract or contributor workflow; connect its promises to the implementation and tests. |
| [`docs/features/speculative_decoding/extract_hidden_states.md#L1`](../../../../OSS/vllm/docs/features/speculative_decoding/extract_hidden_states.md#L1) | Documentation contract or contributor workflow; connect its promises to the implementation and tests. |
| [`docs/features/speculative_decoding/fly.md#L1`](../../../../OSS/vllm/docs/features/speculative_decoding/fly.md#L1) | Documentation contract or contributor workflow; connect its promises to the implementation and tests. |
| [`docs/features/speculative_decoding/lilicorr.md#L1`](../../../../OSS/vllm/docs/features/speculative_decoding/lilicorr.md#L1) | Documentation contract or contributor workflow; connect its promises to the implementation and tests. |
| [`docs/features/speculative_decoding/mtp.md#L1`](../../../../OSS/vllm/docs/features/speculative_decoding/mtp.md#L1) | Documentation contract or contributor workflow; connect its promises to the implementation and tests. |
| [`docs/features/speculative_decoding/n_gram.md#L1`](../../../../OSS/vllm/docs/features/speculative_decoding/n_gram.md#L1) | Documentation contract or contributor workflow; connect its promises to the implementation and tests. |
| [`docs/features/speculative_decoding/speculators.md#L1`](../../../../OSS/vllm/docs/features/speculative_decoding/speculators.md#L1) | Documentation contract or contributor workflow; connect its promises to the implementation and tests. |
| [`docs/features/speculative_decoding/suffix.md#L1`](../../../../OSS/vllm/docs/features/speculative_decoding/suffix.md#L1) | Documentation contract or contributor workflow; connect its promises to the implementation and tests. |
| [`docs/features/structured_outputs.md#L106`](../../../../OSS/vllm/docs/features/structured_outputs.md#L106) | Documentation contract or contributor workflow; connect its promises to the implementation and tests. **Symbols:** `CarType` (L106), `CarDescription` (L112), `People` (L202), `Info` (L299), `Step` (L336), `MathResponse` (L340). |
| [`docs/features/tool_calling.md#L26`](../../../../OSS/vllm/docs/features/tool_calling.md#L26) | Documentation contract or contributor workflow; connect its promises to the implementation and tests. **Symbols:** `get_weather` (L26), `ExampleToolParser` (L690), `__init__` (L691), `adjust_request` (L696), `extract_tool_calls_streaming` (L700), `extract_tool_calls` (L713). |
| [`docs/features/umbp_store_connector_usage.md#L1`](../../../../OSS/vllm/docs/features/umbp_store_connector_usage.md#L1) | Documentation contract or contributor workflow; connect its promises to the implementation and tests. |
| [`docs/features/watermarking.md#L1`](../../../../OSS/vllm/docs/features/watermarking.md#L1) | Documentation contract or contributor workflow; connect its promises to the implementation and tests. |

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

**Coverage ledger:** 66 tracked paths at `d9c167204953cfa654e512b96453524f756e64e6` are assigned to this page. A file is understood only after you have read its full implementation or identified its generated/binary/vendor provenance and followed its producer/consumer.
