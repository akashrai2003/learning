# Vllm / Model Executor / Layers / Quantization / Online

**Repository:** vLLM · **Pinned revision:** [`d9c167204953cfa654e512b96453524f756e64e6`](https://github.com/vllm-project/vllm/tree/d9c167204953cfa654e512b96453524f756e64e6) · **Tracked files:** 15

## Component responsibility

This guide groups the tracked files owned by `vllm/model_executor/layers/quantization/online` (or this directory’s direct files) into one study unit. Read the files as a connected subsystem: locate the public or local entry point, identify the state it creates and mutates, follow calls into adjacent components, and finish at the tests/build/configuration that enforce its contract. The repository-wide process and request path is in the [vLLM traversal README](../README.md).

## File-by-file map

Each row links to a real source line when the file has a discoverable declaration; the name/docstring note helps you choose what to read first. For every implementation file, continue beyond the first symbol to its callers, helpers, error path, and nearest test.

| Tracked file | Entry symbols / file role |
|---|---|
| [`vllm/model_executor/layers/quantization/online/__init__.py#L1`](../../../../OSS/vllm/vllm/model_executor/layers/quantization/online/__init__.py#L1) | Python implementation module. Trace its callers, state owner, return contract, and nearest test. |
| [`vllm/model_executor/layers/quantization/online/base.py#L102`](../../../../OSS/vllm/vllm/model_executor/layers/quantization/online/base.py#L102) | Supported online quantization configuration sources. **Symbols:** `OnlineQuantizationSource` (L102), `_resolved_target` (L154), `_find_matching_targets` (L185), `OnlineQuantizationConfig` (L218), `__init__` (L222), `quantized_layer_summaries` (L239), `get_name` (L268), `get_supported_act_dtypes` (L272). |
| [`vllm/model_executor/layers/quantization/online/fp8.py#L83`](../../../../OSS/vllm/vllm/model_executor/layers/quantization/online/fp8.py#L83) | Whether the weight is sharded along a dim its `amax` reduces over. **Symbols:** `_fp8_max` (L83), `_fp8_scale` (L89), `_fp8_channel_scale` (L94), `_fp8_quant_per_channel` (L104), `_is_tp_sharded` (L117), `OnlineLinearBase` (L131), `__init__` (L138), `tie_weights` (L143). |
| [`vllm/model_executor/layers/quantization/online/fp8_requant.py#L41`](../../../../OSS/vllm/vllm/model_executor/layers/quantization/online/fp8_requant.py#L41) | Block-FP8 routed experts re-quantized to MXFP4 at load (ROCm). **Symbols:** `Fp8BlockExpertsAsMxfp4FusedMoE` (L41), `__init__` (L57), `get_fused_moe_quant_config` (L85), `create_weights` (L106), `_requant` (L143), `process_weights_after_loading` (L162). |
| [`vllm/model_executor/layers/quantization/online/int4.py#L29`](../../../../OSS/vllm/vllm/model_executor/layers/quantization/online/int4.py#L29) | Online int4 weight-only quantization. **Symbols:** `quantize_int4_per_group_asym` (L29), `quantize_int4_to_mp_layout` (L59), `Int4PerGroup32AsymLMHeadMethod` (L90), `quantize` (L103). |
| [`vllm/model_executor/layers/quantization/online/int8.py#L34`](../../../../OSS/vllm/vllm/model_executor/layers/quantization/online/int8.py#L34) | Online per-channel INT8 MoE quantization. **Symbols:** `Int8OnlineMoEMethod` (L34), `__init__` (L39), `process_weights_after_loading` (L51), `_quantize_weights` (L62), `_setup_kernel` (L110), `get_fused_moe_quant_config` (L133). |
| [`vllm/model_executor/layers/quantization/online/lm_head.py#L45`](../../../../OSS/vllm/vllm/model_executor/layers/quantization/online/lm_head.py#L45) | Online lm_head quantization: weight-only methods for the model's own **Symbols:** `OnlineLMHeadMethodBase` (L45), `resolve_activation_quant_key` (L68), `quantize` (L80), `create_weights` (L91), `tie_weights` (L142), `process_weights_after_loading` (L151), `apply` (L209), `lm_head_quant_method` (L222). |
| [`vllm/model_executor/layers/quantization/online/loading.py#L19`](../../../../OSS/vllm/vllm/model_executor/layers/quantization/online/loading.py#L19) | Load `(values, *scales)` as a checkpoint of that layout is loaded. **Symbols:** `_rename` (L19), `_load_quantized` (L23), `load_quantized` (L28), `quantize_on_load` (L44), `loader` (L50), `_quantize_fp8_per_channel` (L57), `_nvfp4_on_load` (L62), `loader` (L66). |
| [`vllm/model_executor/layers/quantization/online/lut_b.py#L41`](../../../../OSS/vllm/vllm/model_executor/layers/quantization/online/lut_b.py#L41) | Online LUT-B quantization of routed MoE experts (MXFP8 activations). **Symbols:** `LutBOnlineMoEMethod` (L41), `__init__` (L49), `get_fused_moe_quant_config` (L81), `process_weights_after_loading` (L86). |
| [`vllm/model_executor/layers/quantization/online/moe_base.py#L26`](../../../../OSS/vllm/vllm/model_executor/layers/quantization/online/moe_base.py#L26) | Base for MoE methods that load full-precision weights on meta device **Symbols:** `OnlineMoEMethodBase` (L26), `__init__` (L33), `create_weights` (L36), `get_weights_for_quantization` (L127), `iter_weights_for_quantization` (L136), `quantize_weights` (L177), `_pad_requantized_weights` (L206), `pad_moe_weights` (L246). |
| [`vllm/model_executor/layers/quantization/online/mxfp4.py#L52`](../../../../OSS/vllm/vllm/model_executor/layers/quantization/online/mxfp4.py#L52) | Online MXFP4 (microscaling FP4, block-32) quantization methods. **Symbols:** `_quantize_mxfp4_moe_weight` (L52), `Mxfp4OnlineLinearMethod` (L82), `__init__` (L91), `create_weights` (L100), `process_weights_after_loading` (L127), `apply` (L143), `fuse_input_hadamard` (L151), `Mxfp4OnlineMoEMethod` (L155). |
| [`vllm/model_executor/layers/quantization/online/mxfp8.py#L42`](../../../../OSS/vllm/vllm/model_executor/layers/quantization/online/mxfp8.py#L42) | Online MXFP8 (microscaling FP8, block-32) quantization methods. **Symbols:** `Mxfp8OnlineLinearMethod` (L42), `supports_pre_processed_weights` (L51), `create_weights` (L59), `process_weights_after_loading` (L88), `apply` (L113), `Mxfp8OnlineMoEMethod` (L122), `resolve_activation_quant_key` (L130), `__init__` (L141). |
| [`vllm/model_executor/layers/quantization/online/nvfp4.py#L54`](../../../../OSS/vllm/vllm/model_executor/layers/quantization/online/nvfp4.py#L54) | NVFP4-quantize the rows of `weight`, with the native quant kernel where **Symbols:** `_quantize_nvfp4` (L54), `Nvfp4WeightOnlyOnlineLinearMethod` (L95), `create_weights` (L106), `process_weights_after_loading` (L135), `apply` (L154), `_quantize_moe_weight_to_nvfp4` (L163), `Nvfp4OnlineMoEMethod` (L220), `__init__` (L230). |
| [`vllm/model_executor/layers/quantization/online/requantization.py#L23`](../../../../OSS/vllm/vllm/model_executor/layers/quantization/online/requantization.py#L23) | Skip backend selection for checkpoint quantization methods in this scope. **Symbols:** `skip_checkpoint_backend_selection` (L23), `is_requantization_source` (L37), `OnlineRequantizationMixin` (L41), `resolve_activation_quant_key` (L49), `__init__` (L69), `set_requantization_source` (L74), `create_requantization_source_weights` (L78), `release_requantization_source_weights` (L109). |
| [`vllm/model_executor/layers/quantization/online/shared_expert.py#L31`](../../../../OSS/vllm/vllm/model_executor/layers/quantization/online/shared_expert.py#L31) | Loads the fused shared experts (FSE) of a `RoutedExperts` layer with online **Symbols:** `_param_stem` (L31), `OnlineSharedExpertLoader` (L35), `__init__` (L48), `_get_shared_target_key` (L110), `create_staging` (L120), `register` (L162), `dequantize_staging` (L186), `release_staging` (L202). |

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
