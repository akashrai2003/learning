# Tests / Models / Quantization

**Repository:** vLLM · **Pinned revision:** [`d9c167204953cfa654e512b96453524f756e64e6`](https://github.com/vllm-project/vllm/tree/d9c167204953cfa654e512b96453524f756e64e6) · **Tracked files:** 14

## Component responsibility

This guide groups the tracked files owned by `tests/models/quantization` (or this directory’s direct files) into one study unit. Read the files as a connected subsystem: locate the public or local entry point, identify the state it creates and mutates, follow calls into adjacent components, and finish at the tests/build/configuration that enforce its contract. The repository-wide process and request path is in the [vLLM traversal README](../README.md).

## File-by-file map

Each row links to a real source line when the file has a discoverable declaration; the name/docstring note helps you choose what to read first. For every implementation file, continue beyond the first symbol to its callers, helpers, error path, and nearest test.

| Tracked file | Entry symbols / file role |
|---|---|
| [`tests/models/quantization/__init__.py`](../../../../OSS/vllm/tests/models/quantization/__init__.py) | Regression/integration test surface. Read each assertion with the fixture and the production behavior it protects. |
| [`tests/models/quantization/conftest.py#L17`](../../../../OSS/vllm/tests/models/quantization/conftest.py#L17) | Regression/integration test surface: quant_baseline_logprobs, baseline. Read each assertion with the fixture and the production behavior it protects. **Symbols:** `quant_baseline_logprobs` (L17), `baseline` (L21). |
| [`tests/models/quantization/test_awq.py#L30`](../../../../OSS/vllm/tests/models/quantization/test_awq.py#L30) | Regression/integration test surface: run_awq_test, test_awq_load, test_awq_models. Read each assertion with the fixture and the production behavior it protects. **Symbols:** `run_awq_test` (L30), `test_awq_load` (L120), `test_awq_models` (L147). |
| [`tests/models/quantization/test_fp8.py#L54`](../../../../OSS/vllm/tests/models/quantization/test_fp8.py#L54) | Regression/integration test surface: test_models, test_flashinfer_bf16_query_with_checkpoint_q_scale, test_cpu_models. Read each assertion with the fixture and the production behavior it protects. **Symbols:** `test_models` (L54), `test_flashinfer_bf16_query_with_checkpoint_q_scale` (L123), `test_cpu_models` (L167). |
| [`tests/models/quantization/test_fp8_per_channel.py#L44`](../../../../OSS/vllm/tests/models/quantization/test_fp8_per_channel.py#L44) | Regression/integration test surface: test_fp8_per_channel_logprobs. Read each assertion with the fixture and the production behavior it protects. **Symbols:** `test_fp8_per_channel_logprobs` (L44). |
| [`tests/models/quantization/test_gpt_oss.py#L49`](../../../../OSS/vllm/tests/models/quantization/test_gpt_oss.py#L49) | Regression/integration test surface: on_gfx950, on_gfx1250, has_huggingface_access, ModelCase, EvaluationConfig. Read each assertion with the fixture and the production behavior it protects. **Symbols:** `on_gfx950` (L49), `on_gfx1250` (L52), `has_huggingface_access` (L70), `ModelCase` (L84), `EvaluationConfig` (L90), `get_model_args` (L93), `test_gpt_oss_attention_quantization` (L114), `_random_mxfp4_moe_layer` (L153). |
| [`tests/models/quantization/test_gptq_marlin.py#L43`](../../../../OSS/vllm/tests/models/quantization/test_gptq_marlin.py#L43) | Regression/integration test surface: test_models. Read each assertion with the fixture and the production behavior it protects. **Symbols:** `test_models` (L43). |
| [`tests/models/quantization/test_mimo_v2_qkv_shard.py#L50`](../../../../OSS/vllm/tests/models/quantization/test_mimo_v2_qkv_shard.py#L50) | Regression/integration test surface: single_threaded_cpu_ops, _chunk_rows, _quantize_chunks, _owned_index, _owned_rows. Read each assertion with the fixture and the production behavior it protects. **Symbols:** `single_threaded_cpu_ops` (L50), `_chunk_rows` (L56), `_quantize_chunks` (L64), `_owned_index` (L85), `_owned_rows` (L120), `_dequantize` (L130), `_relative_l2` (L136), `test_fused_qkv_proj_sharding` (L142). |
| [`tests/models/quantization/test_mimo_v2_w4a16_routing.py#L41`](../../../../OSS/vllm/tests/models/quantization/test_mimo_v2_w4a16_routing.py#L41) | Regression/integration test surface: mimo_routing_method, mimo_moe_config, test_ungrouped_sigmoid_router_is_deepseekv3, test_aiter_w4a16_supports_mimo_routing, test_aiter_w4a16_supports_mimo_config. Read each assertion with the fixture and the production behavior it protects. **Symbols:** `mimo_routing_method` (L41), `mimo_moe_config` (L52), `test_ungrouped_sigmoid_router_is_deepseekv3` (L69), `test_aiter_w4a16_supports_mimo_routing` (L74), `test_aiter_w4a16_supports_mimo_config` (L89), `test_flat_sigmoid_routing_matches_mimo_reference` (L110), `routed` (L134), `align` (L164). |
| [`tests/models/quantization/test_modelopt.py#L50`](../../../../OSS/vllm/tests/models/quantization/test_modelopt.py#L50) | Regression/integration test surface: test_models. Read each assertion with the fixture and the production behavior it protects. **Symbols:** `test_models` (L50). |
| [`tests/models/quantization/test_mxfp4.py#L29`](../../../../OSS/vllm/tests/models/quantization/test_mxfp4.py#L29) | Regression/integration test surface: test_models. Read each assertion with the fixture and the production behavior it protects. **Symbols:** `test_models` (L29). |
| [`tests/models/quantization/test_mxfp8.py#L49`](../../../../OSS/vllm/tests/models/quantization/test_mxfp8.py#L49) | Regression/integration test surface: test_mxfp8_logprobs, test_mxfp8_aiter_accepts_silu_activation, test_mxfp8_aiter_requires_swigluoai_params, test_mxfp8_aiter_accepts_swigluoai_params, test_mxfp8_generation. Read each assertion with the fixture and the production behavior it protects. **Symbols:** `test_mxfp8_logprobs` (L49), `test_mxfp8_aiter_accepts_silu_activation` (L101), `test_mxfp8_aiter_requires_swigluoai_params` (L153), `test_mxfp8_aiter_accepts_swigluoai_params` (L201), `test_mxfp8_generation` (L255), `test_quark_mxfp8_weight_only_checkpoint` (L275), `check_kernels` (L331). |
| [`tests/models/quantization/test_nvfp4.py#L67`](../../../../OSS/vllm/tests/models/quantization/test_nvfp4.py#L67) | Regression/integration test surface: test_models, test_nvfp4, test_nvfp4_moe, test_quip_nvfp4_runs_checkpoint_activation_through_humming, check_model. Read each assertion with the fixture and the production behavior it protects. **Symbols:** `test_models` (L67), `test_nvfp4` (L129), `test_nvfp4_moe` (L160), `test_quip_nvfp4_runs_checkpoint_activation_through_humming` (L175), `check_model` (L186), `_transform_tuple` (L201), `test_hadamard_fp4_routing` (L218). |
| [`tests/models/quantization/test_per_token_kv_cache.py#L51`](../../../../OSS/vllm/tests/models/quantization/test_per_token_kv_cache.py#L51) | Regression/integration test surface: test_per_token_head_kv_cache_accuracy. Read each assertion with the fixture and the production behavior it protects. **Symbols:** `test_per_token_head_kv_cache_accuracy` (L51). |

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

**Coverage ledger:** 14 tracked paths at `d9c167204953cfa654e512b96453524f756e64e6` are assigned to this page. A file is understood only after you have read its full implementation or identified its generated/binary/vendor provenance and followed its producer/consumer.
