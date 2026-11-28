# Vllm / Model Executor / Layers / Quantization

**Repository:** vLLM · **Pinned revision:** [`d9c167204953cfa654e512b96453524f756e64e6`](https://github.com/vllm-project/vllm/tree/d9c167204953cfa654e512b96453524f756e64e6) · **Tracked files:** 19

## Component responsibility

This guide groups the tracked files owned by `vllm/model_executor/layers/quantization` (or this directory’s direct files) into one study unit. Read the files as a connected subsystem: locate the public or local entry point, identify the state it creates and mutates, follow calls into adjacent components, and finish at the tests/build/configuration that enforce its contract. The repository-wide process and request path is in the [vLLM traversal README](../README.md).

## File-by-file map

Each row links to a real source line when the file has a discoverable declaration; the name/docstring note helps you choose what to read first. For every implementation file, continue beyond the first symbol to its callers, helpers, error path, and nearest test.

| Tracked file | Entry symbols / file role |
|---|---|
| [`vllm/model_executor/layers/quantization/__init__.py#L65`](../../../../OSS/vllm/vllm/model_executor/layers/quantization/__init__.py#L65) | Register a customized vllm quantization config. **Symbols:** `register_quantization_config` (L65), `_wrapper` (L92), `get_quantization_config` (L116). |
| [`vllm/model_executor/layers/quantization/auto_awq.py#L81`](../../../../OSS/vllm/vllm/model_executor/layers/quantization/auto_awq.py#L81) | Convert AWQ weight and zero-point tensors to standard GPTQ-like format. **Symbols:** `_replace_or_register_parameter` (L81), `_convert_awq_to_standard_format` (L94), `_noop_loader` (L131), `AutoAWQConfig` (L176), `__init__` (L188), `__repr__` (L217), `get_name` (L227), `get_supported_act_dtypes` (L231). |
| [`vllm/model_executor/layers/quantization/auto_gptq.py#L78`](../../../../OSS/vllm/vllm/model_executor/layers/quantization/auto_gptq.py#L78) | Config class for AutoGPTQ quantization using Marlin kernels. **Symbols:** `get_moe_quant_method` (L78), `AutoGPTQConfig` (L104), `__init__` (L113), `__repr__` (L172), `get_name` (L183), `get_supported_act_dtypes` (L187), `get_min_capability` (L191), `get_config_filenames` (L195). |
| [`vllm/model_executor/layers/quantization/awq_triton.py#L12`](../../../../OSS/vllm/vllm/model_executor/layers/quantization/awq_triton.py#L12) | Python implementation module: awq_dequantize_kernel, awq_gemm_kernel, awq_dequantize_triton, awq_gemm_triton. Trace its callers, state owner, return contract, and nearest test. **Symbols:** `awq_dequantize_kernel` (L12), `awq_gemm_kernel` (L109), `awq_dequantize_triton` (L233), `awq_gemm_triton` (L287). |
| [`vllm/model_executor/layers/quantization/base_config.py#L26`](../../../../OSS/vllm/vllm/model_executor/layers/quantization/base_config.py#L26) | Base class for different quantized methods. **Symbols:** `QuantizeMethodBase` (L26), `create_weights` (L47), `apply` (L56), `embedding` (L63), `tie_weights` (L70), `process_weights_after_loading` (L83), `dequantize_weight` (L90), `method_has_implemented_embedding` (L110). |
| [`vllm/model_executor/layers/quantization/dequant_linear.py#L27`](../../../../OSS/vllm/vllm/model_executor/layers/quantization/dequant_linear.py#L27) | Linear layers that a checkpoint stores in FP8 and the model runs in BF16. **Symbols:** `DequantLinearMethod` (L27), `__init__` (L41), `wrap` (L46), `create_weights` (L63), `process_weights_after_loading` (L67), `apply` (L78), `bf16_linear` (L87), `_dequantize` (L102). |
| [`vllm/model_executor/layers/quantization/experts_int8.py#L22`](../../../../OSS/vllm/vllm/model_executor/layers/quantization/experts_int8.py#L22) | Online int8 quantization for MoE expert weights. **Symbols:** `ExpertsInt8Config` (L22), `__init__` (L30), `get_name` (L34), `get_supported_act_dtypes` (L38), `get_min_capability` (L42), `get_config_filenames` (L46), `from_config` (L50), `get_quant_method` (L53). |
| [`vllm/model_executor/layers/quantization/fbgemm_fp8.py#L45`](../../../../OSS/vllm/vllm/model_executor/layers/quantization/fbgemm_fp8.py#L45) | Config class for FBGEMM Fp8. **Symbols:** `FBGEMMFp8Config` (L45), `__init__` (L48), `get_name` (L58), `get_supported_act_dtypes` (L62), `get_min_capability` (L66), `get_config_filenames` (L70), `from_config` (L74), `get_quant_method` (L79). |
| [`vllm/model_executor/layers/quantization/fp8.py#L92`](../../../../OSS/vllm/vllm/model_executor/layers/quantization/fp8.py#L92) | Config class for FP8. **Symbols:** `Fp8Config` (L92), `__init__` (L95), `get_name` (L138), `get_supported_act_dtypes` (L142), `get_min_capability` (L146), `get_config_filenames` (L150), `apply_vllm_mapper` (L153), `from_config` (L158). |
| [`vllm/model_executor/layers/quantization/humming.py#L72`](../../../../OSS/vllm/vllm/model_executor/layers/quantization/humming.py#L72) | Python implementation module: prepare_param, prepare_moe_param, compressed_tensors_get_config, HummingConfig, __init__, get_name. Trace its callers, state owner, return contract, and nearest test. **Symbols:** `prepare_param` (L72), `prepare_moe_param` (L120), `compressed_tensors_get_config` (L135), `HummingConfig` (L157), `__init__` (L160), `get_name` (L164), `get_supported_act_dtypes` (L168), `get_min_capability` (L172). |
| [`vllm/model_executor/layers/quantization/input_hadamard.py#L28`](../../../../OSS/vllm/vllm/model_executor/layers/quantization/input_hadamard.py#L28) | Block Hadamard rotation of linear-layer inputs, independent of the weight **Symbols:** `hadamard_matrix` (L28), `block_hadamard_rotate` (L39), `InputHadamardFusable` (L48), `fuse_input_hadamard` (L52), `InputHadamardLinearMethod` (L60), `__init__` (L75), `uses_meta_device` (L83), `create_weights` (L86). |
| [`vllm/model_executor/layers/quantization/input_quant_fp8.py#L30`](../../../../OSS/vllm/vllm/model_executor/layers/quantization/input_quant_fp8.py#L30) | Quantize input tensor to FP8 (per-tensor, per-token, per-channel, or per-group). **Symbols:** `QuantFP8` (L30), `__init__` (L37), `forward_cuda` (L83), `forward_hip` (L136), `forward_xpu` (L164), `forward_native` (L184), `_quantize_group_native` (L233). |
| [`vllm/model_executor/layers/quantization/kv_cache.py#L21`](../../../../OSS/vllm/vllm/model_executor/layers/quantization/kv_cache.py#L21) | Scalar parameter for KV-cache scales. **Symbols:** `KVCacheScaleParameter` (L21), `__new__` (L32), `weight_loader` (L36), `BaseKVCacheMethod` (L45), `__init__` (L59), `create_weights` (L62), `apply` (L75), `process_weights_after_loading` (L78). |
| [`vllm/model_executor/layers/quantization/modelopt.py#L197`](../../../../OSS/vllm/vllm/model_executor/layers/quantization/modelopt.py#L197) | The linear algos a given config accepts, for its quant_algo validation. **Symbols:** `algos_owned_by` (L197), `_pack_int8_pb_wo` (L202), `ModelOptKVCacheMethod` (L210), `__init__` (L213), `ModelOptQuantConfigBase` (L217), `__init__` (L226), `is_layer_excluded` (L233), `get_quant_method` (L270). |
| [`vllm/model_executor/layers/quantization/modelopt_block_quant.py#L42`](../../../../OSS/vllm/vllm/model_executor/layers/quantization/modelopt_block_quant.py#L42) | ModelOpt safetensors block codecs with BF16 activations. **Symbols:** `_modelopt_block_embedding_chunked` (L42), `_modelopt_block_embedding_chunked_fake` (L60), `ModelOptBlockQuantMoEMethod` (L66), `__init__` (L69), `maybe_roundup_sizes` (L106), `create_weights` (L121), `weight_loader` (L166), `get_fused_moe_quant_config` (L209). |
| [`vllm/model_executor/layers/quantization/moe_wna16.py#L52`](../../../../OSS/vllm/vllm/model_executor/layers/quantization/moe_wna16.py#L52) | Config class for MOE WNA16 (W8A16/W4A16) quantization. **Symbols:** `MoeWNA16Config` (L52), `__init__` (L55), `get_name` (L104), `get_supported_act_dtypes` (L108), `get_min_capability` (L112), `get_config_filenames` (L116), `from_config` (L120), `override_quantization_method` (L147). |
| [`vllm/model_executor/layers/quantization/mxfp4.py#L56`](../../../../OSS/vllm/vllm/model_executor/layers/quantization/mxfp4.py#L56) | Canonical base config for MXFP4 quantization. **Symbols:** `Mxfp4Config` (L56), `__init__` (L63), `from_config` (L68), `get_min_capability` (L72), `get_name` (L76), `get_supported_act_dtypes` (L80), `get_config_filenames` (L84), `_make_moe_method` (L87). |
| [`vllm/model_executor/layers/quantization/torchao.py#L33`](../../../../OSS/vllm/vllm/model_executor/layers/quantization/torchao.py#L33) | Robust skipping logic: **Symbols:** `_bond_method_to_cls` (L33), `_get_weight_attrs` (L41), `_restore_weight_attrs` (L60), `torchao_version_at_least` (L66), `should_skip` (L78), `_check_torchao_fp8_activation_capability` (L103), `TorchAOConfig` (L135), `__init__` (L138). |
| [`vllm/model_executor/layers/quantization/w4afp8.py#L37`](../../../../OSS/vllm/vllm/model_executor/layers/quantization/w4afp8.py#L37) | `w4afp8` checkpoints: INT4 group-128 routed experts with FP8 activations, **Symbols:** `_repack_signed_int4_to_uint4b8` (L37), `W4AFP8Config` (L50), `__init__` (L51), `get_name` (L65), `from_config` (L69), `get_quant_method` (L78), `get_checkpoint_weight_mapper` (L89). |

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

**Coverage ledger:** 19 tracked paths at `d9c167204953cfa654e512b96453524f756e64e6` are assigned to this page. A file is understood only after you have read its full implementation or identified its generated/binary/vendor provenance and followed its producer/consumer.

<!-- OSS_CURRICULUM_BACKLINKS:v1 -->
## Curriculum connections

These readings connect the implementation in this component to its theory and practice. Use the source line in each reading to follow the same behavior back into code.

### Original readings and projects
- [Module 19 — Calibration, Error Metrics, and Evaluation](../../../originals/inference-engineering-curriculum/modules/19-calibration-error-metrics-and-evaluation.md)
- [Module 20 — INT8: Static, Dynamic, and SmoothQuant](../../../originals/inference-engineering-curriculum/modules/20-int8-static-dynamic-and-smoothquant.md)
- [Module 21 — Weight-Only INT8/INT4 and Packing](../../../originals/inference-engineering-curriculum/modules/21-weight-only-int8-int4-and-packing.md)
- [Module 22 — GPTQ and Approximate Second-Order PTQ](../../../originals/inference-engineering-curriculum/modules/22-gptq-second-order-ptq.md)
- [Module 23 — AWQ: Activation-Aware Weight Quantization](../../../originals/inference-engineering-curriculum/modules/23-awq-activation-aware-quantization.md)
- [Module 25 — FP8 Training and Inference](../../../originals/inference-engineering-curriculum/modules/25-fp8-training-and-inference.md)
- [Module 26 — Microscaling, MXFP4, and NVFP4](../../../originals/inference-engineering-curriculum/modules/26-microscaling-mxfp4-and-nvfp4.md)
- [Module 27 — KV-Cache Quantization](../../../originals/inference-engineering-curriculum/modules/27-kv-cache-quantization.md)
- [Module 28 — Quantized Kernel and System Integration](../../../originals/inference-engineering-curriculum/modules/28-quantized-kernel-and-system-integration.md)

### Combined weekly plans
- [Week 10: Quality evaluation and a stronger serving report](../../../weeks/week-10.md)
- [Week 11: INT8 quantization and calibration](../../../weeks/week-11.md)
- [Week 12: Buffer 1 — repair fundamentals and assess the first quarter](../../../weeks/week-12.md)
- [Week 13: INT4 packing and real storage cost](../../../weeks/week-13.md)
- [Week 14: TorchAO, advanced quantization and low-bit limits](../../../weeks/week-14.md)
- [Week 22: CUDA Graphs, profiling and optimization integration](../../../weeks/week-22.md)
- [Week 24: Buffer 2 — consolidate quantization, kernels and serving](../../../weeks/week-24.md)
