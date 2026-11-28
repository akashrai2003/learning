# Src / Transformers / Integrations

**Repository:** Transformers · **Pinned revision:** [`e5bbd1d6fe33295fa200d34dabfbc20579d249cf`](https://github.com/huggingface/transformers/tree/e5bbd1d6fe33295fa200d34dabfbc20579d249cf) · **Tracked files in this component:** 59

## Component responsibility

This package/module participates in the Transformers runtime. Read the file map from entry point to helper, record input/output types, optional dependencies and state ownership, then find its closest tests and public callers.

This page is both a component walkthrough and a file ledger. It lists every tracked file assigned to this unit exactly once. A symbol/doc heading cue is a navigation aid; read the full implementation and its callers before treating it as understood.

## File-by-file map

| Tracked file | What the file owns / where to start |
|---|---|
| [`src/transformers/integrations/__init__.py`#L1](../../../../OSS/transformers/src/transformers/integrations/__init__.py#L1) | Python implementation/support module |
| [`src/transformers/integrations/accelerate.py`#L62](../../../../OSS/transformers/src/transformers/integrations/accelerate.py#L62) | Some of the functions here are derived from the `accelerate` library, with some tweaks for better performances
and simplicity/ease of use.; key declarations: get_module_size_with_ties, check_and_set_device_map, compute_module_sizes, compute_module_total_buffer_size, get_max_memory, get_balanced_memory, _get_device_map, skip_device_map_check **Declarations:** `get_module_size_with_ties` (L62), `check_and_set_device_map` (L98), `compute_module_sizes` (L146), `compute_module_total_buffer_size` (L196), `get_max_memory` (L204), `get_balanced_memory` (L242), `_get_device_map` (L340), `skip_device_map_check` (L382), `accelerate_dispatch` (L401), `expand_device_map` (L433), `get_device` (L452), `accelerate_disk_offload` (L461) … 8 more top-level declarations. |
| [`src/transformers/integrations/aqlm.py`#L27](../../../../OSS/transformers/src/transformers/integrations/aqlm.py#L27) | AQLM (Additive Quantization of Language Model) integration file; key declarations: replace_with_aqlm_linear **Declarations:** `replace_with_aqlm_linear` (L27). |
| [`src/transformers/integrations/awq.py`#L39](../../../../OSS/transformers/src/transformers/integrations/awq.py#L39) | AWQ (Activation aware Weight Quantization) integration file; key declarations: replace_quantization_scales, replace_with_awq_linear **Declarations:** `replace_quantization_scales` (L39), `replace_with_awq_linear` (L56). |
| [`src/transformers/integrations/bitnet.py`#L18](../../../../OSS/transformers/src/transformers/integrations/bitnet.py#L18) | Packs a tensor of quantized weights into a compact format using 2 bits per value.

Parameters:
-----------
quantized_weights : torch.Tensor
    A tensor containing ternary quantized weights with values in {-1, 0, 1}. The; key declarations: pack_weights, unpack_weights, BitLinear, WeightQuant, ActQuant, AutoBitLinear, replace_with_bitnet_linear, BitNetDeserialize **Declarations:** `pack_weights` (L18), `unpack_weights` (L57), `BitLinear` (L125), `WeightQuant` (L200), `ActQuant` (L223), `AutoBitLinear` (L246), `replace_with_bitnet_linear` (L285), `BitNetDeserialize` (L343). |
| [`src/transformers/integrations/bitsandbytes.py`#L30](../../../../OSS/transformers/src/transformers/integrations/bitsandbytes.py#L30) | A helper function to replace all `torch.nn.Linear` modules by bnb modules from the `bitsandbytes` library.

Args:
    model (`torch.nn.Module`):
        The model to convert, can be any `torch.nn.Module` instance.
    mo; key declarations: Bnb4bitQuantize, Bnb4bitDeserialize, Bnb8bitQuantize, Bnb8bitDeserialize, replace_with_bnb_linear, dequantize_bnb_weight, _create_accelerate_new_hook, dequantize_and_replace **Declarations:** `Bnb4bitQuantize` (L30), `Bnb4bitDeserialize` (L64), `Bnb8bitQuantize` (L99), `Bnb8bitDeserialize` (L128), `replace_with_bnb_linear` (L162), `dequantize_bnb_weight` (L240), `_create_accelerate_new_hook` (L270), `dequantize_and_replace` (L287), `validate_bnb_backend_availability` (L332). |
| [`src/transformers/integrations/compressed_tensors.py`#L27](../../../../OSS/transformers/src/transformers/integrations/compressed_tensors.py#L27) | CompressedTensors integration file; key declarations: get_experts_scheme, get_dense_scheme, CompressedTensorsDequantize, quantize_fp8_per_row, _scaled_mm_rowwise, CompressedTensorsFP8Linear, replace_with_compressed_tensors_fp8_linear, _get_fp8_linear **Declarations:** `get_experts_scheme` (L27), `get_dense_scheme` (L45), `CompressedTensorsDequantize` (L55), `quantize_fp8_per_row` (L201), `_scaled_mm_rowwise` (L220), `CompressedTensorsFP8Linear` (L255), `replace_with_compressed_tensors_fp8_linear` (L296), `_get_fp8_linear` (L341), `ConvertFP8LinearScale` (L348), `RevertFP8LinearScale` (L377). |
| [`src/transformers/integrations/deepgemm.py`#L55](../../../../OSS/transformers/src/transformers/integrations/deepgemm.py#L55) | DeepGEMM integration: fused grouped GEMM kernels from `kernels-community/deep-gemm`.

Provides:
- `deepgemm_bf16_experts_forward`: BF16 M-grouped experts forward.
- `deepgemm_fp8_fp4_linear`: end-to-end FP8/FP4 linear (o; key declarations: DeepGEMM, _get_cuda_home, _get_nvcc_version, is_sm100, is_deepgemm_loadable, _load_deepgemm_kernel, load_deepgemm_kernel, _assert_sm100_requirements **Declarations:** `DeepGEMM` (L55), `_get_cuda_home` (L78), `_get_nvcc_version` (L97), `is_sm100` (L144), `is_deepgemm_loadable` (L155), `_load_deepgemm_kernel` (L231), `load_deepgemm_kernel` (L302), `_assert_sm100_requirements` (L310), `_ceil_to_ue8m0` (L346), `_coerce_sf_for_kernel` (L359), `_select_fp8_cast_kwargs` (L419), `_build_deepgemm_contiguous_layout` (L450) … 10 more top-level declarations. |
| [`src/transformers/integrations/deepspeed.py`#L39](../../../../OSS/transformers/src/transformers/integrations/deepspeed.py#L39) | Integration with Deepspeed; key declarations: is_deepspeed_available, HfDeepSpeedConfig, HfTrainerDeepSpeedConfig, set_hf_deepspeed_config, unset_hf_deepspeed_config, is_deepspeed_zero3_enabled, deepspeed_config, initialize_weights_zero3 **Declarations:** `is_deepspeed_available` (L39), `HfDeepSpeedConfig` (L60), `HfTrainerDeepSpeedConfig` (L85), `set_hf_deepspeed_config` (L270), `unset_hf_deepspeed_config` (L278), `is_deepspeed_zero3_enabled` (L284), `deepspeed_config` (L291), `initialize_weights_zero3` (L298), `_apply_weight_conversions_to_state_dict` (L337), `_load_state_dict_into_zero3_model` (L455), `deepspeed_optim_sched` (L559), `deepspeed_init` (L613) … 4 more top-level declarations. |
| [`src/transformers/integrations/eager_paged.py`#L5](../../../../OSS/transformers/src/transformers/integrations/eager_paged.py#L5) | This is the equivalent of torch.repeat_interleave(x, dim=1, repeats=n_rep). The hidden states go from (batch,
num_key_value_heads, seqlen, head_dim) to (batch, num_attention_heads, seqlen, head_dim); key declarations: repeat_kv, eager_paged_attention_forward **Declarations:** `repeat_kv` (L5), `eager_paged_attention_forward` (L17). |
| [`src/transformers/integrations/eetq.py`#L27](../../../../OSS/transformers/src/transformers/integrations/eetq.py#L27) | A helper function to replace all `torch.nn.Linear` modules by `EetqLinear` modules.

Parameters:
    model (`torch.nn.Module`):
        Input model or `torch.nn.Module` as the function is run recursively.
    modules_to_; key declarations: EetqQuantize, EetqLinearMMFunction, EetqLinear, replace_with_eetq_linear **Declarations:** `EetqQuantize` (L27), `EetqLinearMMFunction` (L47), `EetqLinear` (L71), `replace_with_eetq_linear` (L86). |
| [`src/transformers/integrations/executorch.py`#L33](../../../../OSS/transformers/src/transformers/integrations/executorch.py#L33) | A wrapper class for exporting Vision-Language Models (VLMs) like SmolVLM2 for ExecuTorch.

This class handles the export of three main components:
    1. Vision encoder (processes images to visual features)
    2. Connec; key declarations: TorchExportableModuleForVLM, TorchExportableModuleForDecoderOnlyLM, TorchExportableModuleWithStaticCache, TorchExportableModuleWithHybridCache, convert_and_export_with_cache, Seq2SeqLMEncoderExportableModule, Seq2SeqLMDecoderExportableModuleWithStaticCache, Seq2SeqLMExportableModule **Declarations:** `TorchExportableModuleForVLM` (L33), `TorchExportableModuleForDecoderOnlyLM` (L185), `TorchExportableModuleWithStaticCache` (L445), `TorchExportableModuleWithHybridCache` (L643), `convert_and_export_with_cache` (L757), `Seq2SeqLMEncoderExportableModule` (L804), `Seq2SeqLMDecoderExportableModuleWithStaticCache` (L818), `Seq2SeqLMExportableModule` (L880), `export_with_dynamic_cache` (L1020), `register_dynamic_cache_export_support` (L1054), `_get_dynamic_cache_layout` (L1084), `_get_cache_dict` (L1088) … 4 more top-level declarations. |
| [`src/transformers/integrations/fbgemm_fp8.py`#L44](../../../../OSS/transformers/src/transformers/integrations/fbgemm_fp8.py#L44) | A helper function to replace all `torch.nn.Linear` modules by `FbgemmFp8Linear` modules.
This will enable running your models using high performance fp8 kernel from FBGEMM library.

Parameters:
    model (`torch.nn.Modul; key declarations: FbgemmFp8Quantize, FbgemmFp8Linear, FbgemmFp8Llama4TextExperts, get_quantize_fp8_per_row, replace_with_fbgemm_fp8_linear **Declarations:** `FbgemmFp8Quantize` (L44), `FbgemmFp8Linear` (L104), `FbgemmFp8Llama4TextExperts` (L150), `get_quantize_fp8_per_row` (L261), `replace_with_fbgemm_fp8_linear` (L269). |
| [`src/transformers/integrations/finegrained_fp8.py`#L50](../../../../OSS/transformers/src/transformers/integrations/finegrained_fp8.py#L50) | Return ``torch.float8_e8m0fnu`` or raise a clear error on torch without FP8 support.

UE8M0 scales are always stored/consumed as this single dtype — the kernels (Triton
finegrained + DeepGEMM) read it natively, and suppo; key declarations: _get_ue8m0_dtype, _first_attr, FineGrainedFP8, _load_finegrained_fp8_kernel, load_finegrained_fp8_kernel, _cdiv, _alloc_expert_proj, finegrained_fp8_linear **Declarations:** `_get_ue8m0_dtype` (L50), `_first_attr` (L64), `FineGrainedFP8` (L72), `_load_finegrained_fp8_kernel` (L87), `load_finegrained_fp8_kernel` (L141), `_cdiv` (L146), `_alloc_expert_proj` (L151), `finegrained_fp8_linear` (L179), `fp8_linear` (L208), `_dequantize_fp8_weight` (L285), `FP8LinearFunction` (L306), `fp8_grouped_matmul` (L325) … 12 more top-level declarations. |
| [`src/transformers/integrations/flash_attention.py`#L12](../../../../OSS/transformers/src/transformers/integrations/flash_attention.py#L12) | If the query is in float32, return a target dtype compatible with flash attention. Return None otherwise.; key declarations: get_target_dtype, flash_attention_forward **Declarations:** `get_target_dtype` (L12), `flash_attention_forward` (L26). |
| [`src/transformers/integrations/flash_paged.py`#L9](../../../../OSS/transformers/src/transformers/integrations/flash_paged.py#L9) | Deprecated function that used to be the way to compute attention with flash attention + paged cache. Please
use flash_attention_forward instead.; key declarations: paged_attention_forward **Declarations:** `paged_attention_forward` (L9). |
| [`src/transformers/integrations/flex_attention.py`#L58](../../../../OSS/transformers/src/transformers/integrations/flex_attention.py#L58) | Partially inspired by torchtune's flex attention implementation

Citation:
@software{torchtune,
  title = {torchtune: PyTorch's finetuning library},
  author = {torchtune maintainers and contributors},
  url = {https//gi; key declarations: WrappedFlexAttention, get_flex_attention_lse_kwargs, compile_friendly_flex_attention, make_flex_block_causal_mask, repeat_kv, flex_attention_forward **Declarations:** `WrappedFlexAttention` (L58), `get_flex_attention_lse_kwargs` (L97), `compile_friendly_flex_attention` (L111), `make_flex_block_causal_mask` (L133), `repeat_kv` (L246), `flex_attention_forward` (L258). |
| [`src/transformers/integrations/fouroversix.py`#L15](../../../../OSS/transformers/src/transformers/integrations/fouroversix.py#L15) | Python implementation/support module; key declarations: FourOverSixQuantize, adapt_fouroversix_config **Declarations:** `FourOverSixQuantize` (L15), `adapt_fouroversix_config` (L60). |
| [`src/transformers/integrations/fp_quant.py`#L33](../../../../OSS/transformers/src/transformers/integrations/fp_quant.py#L33) | FP-Quant integration file; key declarations: FpQuantQuantize, FpQuantDeserialize, adapt_fp_quant_config **Declarations:** `FpQuantQuantize` (L33), `FpQuantDeserialize` (L71), `adapt_fp_quant_config` (L119). |
| [`src/transformers/integrations/fsdp.py`#L1](../../../../OSS/transformers/src/transformers/integrations/fsdp.py#L1) | Backward-compatible re-exports. Prefer ``transformers.distributed.fsdp``. |
| [`src/transformers/integrations/gemma_quant.py`#L23](../../../../OSS/transformers/src/transformers/integrations/gemma_quant.py#L23) | Quantized layers for Gemma: INT2/4/8 packed-weight Linear and Embedding,
plus SRQ (Static Range Quantization) activation rounding.; key declarations: apply_srq, _unpack_int4, _unpack_int2, QuantizedLinear, QuantizedEmbedding, replace_with_quant_layers **Declarations:** `apply_srq` (L23), `_unpack_int4` (L39), `_unpack_int2` (L53), `QuantizedLinear` (L67), `QuantizedEmbedding` (L122), `replace_with_quant_layers` (L192). |
| [`src/transformers/integrations/ggml.py`#L351](../../../../OSS/transformers/src/transformers/integrations/ggml.py#L351) | Integration with GGML / The file is copied and adapted from https://github.com/99991/pygguf
with extra methods being exposed; key declarations: _gguf_parse_value **Declarations:** `_gguf_parse_value` (L351). |
| [`src/transformers/integrations/gguf/__init__.py`#L1](../../../../OSS/transformers/src/transformers/integrations/gguf/__init__.py#L1) | Python implementation/support module |
| [`src/transformers/integrations/gguf/dequant.py`#L50](../../../../OSS/transformers/src/transformers/integrations/gguf/dequant.py#L50) | Dequantizing GGUF blocks with torch ops.

Inspired by ComfyUI-GGUF (c) City96, Apache-2.0: https://github.com/city96/ComfyUI-GGUF; key declarations: row_bytes, dequantize, _half, _k_scales, _shifted, _iq4_levels, _dequant_q8_0, _dequant_q4_k **Declarations:** `row_bytes` (L50), `dequantize` (L80), `_half` (L91), `_k_scales` (L96), `_shifted` (L104), `_iq4_levels` (L110), `_dequant_q8_0` (L117), `_dequant_q4_k` (L121), `_dequant_q5_k` (L128), `_dequant_q6_k` (L138), `_dequant_q4_0` (L149), `_dequant_q4_1` (L154) … 12 more top-level declarations. |
| [`src/transformers/integrations/gguf/gguf_config_mapping.py`#L24](../../../../OSS/transformers/src/transformers/integrations/gguf/gguf_config_mapping.py#L24) | Rebuilding a model config from a GGUF file's metadata.

A GGUF repo ships no `config.json`: the metadata is the config, under llama.cpp's key names. One
function per architecture turns those into a transformers config di; key declarations: _qwen35_config, _qwen35moe_config, _lfm2_config, get_gguf_config **Declarations:** `_qwen35_config` (L24), `_qwen35moe_config` (L74), `_lfm2_config` (L87), `get_gguf_config` (L127). |
| [`src/transformers/integrations/gguf/gguf_conversion_mapping.py`#L49](../../../../OSS/transformers/src/transformers/integrations/gguf/gguf_conversion_mapping.py#L49) | GGUF -> transformers weight conversion mappings, one entry per architecture.

`WeightRenaming`s map GGUF names into the transformers namespace and chain; `WeightConverter`s then
undo llama.cpp's value/layout transforms, ; key declarations: _qwen35, _qwen35moe, _lfm2, SubtractOne, LogNegate, Unsqueeze, PermuteRows, PermuteInputFeatures **Declarations:** `_qwen35` (L49), `_qwen35moe` (L180), `_lfm2` (L204), `SubtractOne` (L244), `LogNegate` (L261), `Unsqueeze` (L275), `PermuteRows` (L300), `PermuteInputFeatures` (L326), `TiledToGroupedRows` (L358), `TiledToGroupedInputs` (L377), `Cast` (L393), `ConcatenateRows` (L419) … 2 more top-level declarations. |
| [`src/transformers/integrations/gguf/gguf_tokenizer_mapping.py`#L78](../../../../OSS/transformers/src/transformers/integrations/gguf/gguf_tokenizer_mapping.py#L78) | Building a tokenizer from a GGUF file's metadata.

A GGUF has no `tokenizer.json`. It stores the vocabulary, the merges and the special token ids as
metadata, under llama.cpp's key names. The tokenizer it describes is al; key declarations: get_gguf_tokenizer, convert_gguf_tokenizer, sentencepiece_tokenizer, phi3_tokenizer, gemma_tokenizer, byte_level_tokenizer, unigram_tokenizer, get_merges **Declarations:** `get_gguf_tokenizer` (L78), `convert_gguf_tokenizer` (L106), `sentencepiece_tokenizer` (L114), `phi3_tokenizer` (L120), `gemma_tokenizer` (L137), `byte_level_tokenizer` (L154), `unigram_tokenizer` (L165), `get_merges` (L180), `add_gguf_special_tokens` (L192), `select_tokenizer_builder` (L223), `set_split_regex` (L281). |
| [`src/transformers/integrations/gguf/kernels.py`#L30](../../../../OSS/transformers/src/transformers/integrations/gguf/kernels.py#L30) | The MoE version of `mul_mat_vec`: each token goes through the experts that `ids` chose for it.; key declarations: mul_mat_id, mul_mat_vec, kernel_can_read, dequantize_blocks, _dequantize_chunk, GgufKernel, get_gguf_kernel, get_ggml_layer_mapping **Declarations:** `mul_mat_id` (L30), `mul_mat_vec` (L35), `kernel_can_read` (L40), `dequantize_blocks` (L49), `_dequantize_chunk` (L63), `GgufKernel` (L74), `get_gguf_kernel` (L88), `get_ggml_layer_mapping` (L108), `kernelize_ggml_layers` (L143). |
| [`src/transformers/integrations/gguf/reader.py`#L39](../../../../OSS/transformers/src/transformers/integrations/gguf/reader.py#L39) | Reading a GGUF file: architecture, tensor types, and tensors keyed by their GGUF names.; key declarations: TensorInfo, GgufHeader, read_gguf_metadata, _read_tensor_table, _read_metadata, _read_value, _mapped, _read_string **Declarations:** `TensorInfo` (L39), `GgufHeader` (L49), `read_gguf_metadata` (L98), `_read_tensor_table` (L106), `_read_metadata` (L122), `_read_value` (L143), `_mapped` (L171), `_read_string` (L176), `_byte_count` (L182), `LazyGgufTensor` (L196), `load_gguf_state_dict` (L215). |
| [`src/transformers/integrations/gguf/utils.py`#L32](../../../../OSS/transformers/src/transformers/integrations/gguf/utils.py#L32) | Whether this path handles the architecture, or the legacy loader has to.; key declarations: is_gguf_arch_supported, get_gguf_conversion_mapping, get_gguf_plan, get_unconverted_keys, add_gguf_load_ops, GgufLinear, GgufExperts, GgufEmbedding **Declarations:** `is_gguf_arch_supported` (L32), `get_gguf_conversion_mapping` (L37), `get_gguf_plan` (L44), `get_unconverted_keys` (L88), `add_gguf_load_ops` (L97), `GgufLinear` (L126), `GgufExperts` (L177), `GgufEmbedding` (L219), `replace_with_gguf_modules` (L245). |
| [`src/transformers/integrations/heterogeneity/__init__.py`#L1](../../../../OSS/transformers/src/transformers/integrations/heterogeneity/__init__.py#L1) | Python implementation/support module |
| [`src/transformers/integrations/heterogeneity/configuration_utils.py`#L35](../../../../OSS/transformers/src/transformers/integrations/heterogeneity/configuration_utils.py#L35) | Raised when a per-layer attribute is read from a heterogeneous global config.; key declarations: AmbiguousGlobalPerLayerAttributeError, _HeterogeneitySpec, _normalize_layer_overrides, _validate_layer_indices, _validate_sliding_window_and_attention_chunk_size, _get_per_layer_attributes, _modify_config_and_create_heterogeneity_spec, _apply_heterogeneous_config **Declarations:** `AmbiguousGlobalPerLayerAttributeError` (L35), `_HeterogeneitySpec` (L40), `_normalize_layer_overrides` (L46), `_validate_layer_indices` (L64), `_validate_sliding_window_and_attention_chunk_size` (L79), `_get_per_layer_attributes` (L105), `_modify_config_and_create_heterogeneity_spec` (L114), `_apply_heterogeneous_config` (L162), `_get_layer_config` (L194), `_PerLayerConfigView` (L211), `_get_explicit_per_layer_overrides` (L266), `HeterogeneousConfigMixin` (L283). |
| [`src/transformers/integrations/higgs.py`#L36](../../../../OSS/transformers/src/transformers/integrations/higgs.py#L36) | HIGGS through FLUTE (Flexible Lookup Table Engine for LUT-quantized LLMs) integration file; key declarations: pad_to_block, get_higgs_grid, quantize_with_higgs, HiggsLinear, replace_with_higgs_linear, dequantize_higgs **Declarations:** `pad_to_block` (L36), `get_higgs_grid` (L47), `quantize_with_higgs` (L439), `HiggsLinear` (L490), `replace_with_higgs_linear` (L550), `dequantize_higgs` (L593). |
| [`src/transformers/integrations/hqq.py`#L26](../../../../OSS/transformers/src/transformers/integrations/hqq.py#L26) | HQQ (Half-Quadratic Quantization) integration file; key declarations: autoname_modules, name_to_linear_tag, get_linear_tags, _prepare_for_hqq_linear, prepare_for_hqq_linear **Declarations:** `autoname_modules` (L26), `name_to_linear_tag` (L32), `get_linear_tags` (L37), `_prepare_for_hqq_linear` (L48), `prepare_for_hqq_linear` (L85). |
| [`src/transformers/integrations/hub_kernels.py`#L991](../../../../OSS/transformers/src/transformers/integrations/hub_kernels.py#L991) | Check whether `attn_implementation` matches a kernel pattern from the hub.; key declarations: is_kernel, get_attn_kernel_version, load_and_register_attn_kernel, lazy_load_kernel, kernelize, get_kernel, use_kernel_func_from_hub_with_fallback, allow_all_hub_kernels **Declarations:** `is_kernel` (L991), `get_attn_kernel_version` (L999), `load_and_register_attn_kernel` (L1004), `lazy_load_kernel` (L1083), `kernelize` (L1135), `get_kernel` (L1156), `use_kernel_func_from_hub_with_fallback` (L1173), `allow_all_hub_kernels` (L1261), `make_parent_class_for_kernel_fusion` (L1277), `register_kernel_replacements_and_fusions` (L1303). |
| [`src/transformers/integrations/integration_utils.py`#L104](../../../../OSS/transformers/src/transformers/integrations/integration_utils.py#L104) | Integrations with other Python libraries.; key declarations: is_wandb_available, is_trackio_available, is_clearml_available, is_comet_available, is_tensorboard_available, is_optuna_available, is_ray_available, is_ray_tune_available **Declarations:** `is_wandb_available` (L104), `is_trackio_available` (L115), `is_clearml_available` (L119), `is_comet_available` (L123), `is_tensorboard_available` (L149), `is_optuna_available` (L153), `is_ray_available` (L157), `is_ray_tune_available` (L161), `is_azureml_available` (L167), `is_mlflow_available` (L175), `is_dagshub_available` (L181), `is_neptune_available` (L185) … 12 more top-level declarations. |
| [`src/transformers/integrations/liger.py`#L28](../../../../OSS/transformers/src/transformers/integrations/liger.py#L28) | Liger Kernel integration for applying optimized Triton kernels to transformer models.

See https://github.com/linkedin/Liger-Kernel for details.; key declarations: apply_liger_kernel **Declarations:** `apply_liger_kernel` (L28). |
| [`src/transformers/integrations/metal_quantization.py`#L51](../../../../OSS/transformers/src/transformers/integrations/metal_quantization.py#L51) | Metal affine quantization integration for transformers.

This module provides:
  - ``MetalLinear``: a drop-in replacement for ``nn.Linear`` that stores weights
    as affine-quantized uint32 packed tensors and uses the `; key declarations: _get_metal_kernel, MetalLinear, replace_with_metal_linear, _affine_quantize_tensor, _affine_dequantize_tensor, MetalQuantize, MetalDequantize **Declarations:** `_get_metal_kernel` (L51), `MetalLinear` (L73), `replace_with_metal_linear` (L135), `_affine_quantize_tensor` (L185), `_affine_dequantize_tensor` (L218), `MetalQuantize` (L241), `MetalDequantize` (L273). |
| [`src/transformers/integrations/mistral/__init__.py`#L1](../../../../OSS/transformers/src/transformers/integrations/mistral/__init__.py#L1) | Mistral native format integration: tekken tokenizer conversion. |
| [`src/transformers/integrations/mistral/constants.py`#L25](../../../../OSS/transformers/src/transformers/integrations/mistral/constants.py#L25) | Lightweight constants for the Mistral native-format integration.; key declarations: is_tekken_vocab_filename **Declarations:** `is_tekken_vocab_filename` (L25). |
| [`src/transformers/integrations/mistral/tokenizer.py`#L42](../../../../OSS/transformers/src/transformers/integrations/mistral/tokenizer.py#L42) | Conversion between Mistral tekken tokenizers and HuggingFace tokenizer formats.; key declarations: _resolve_chat_template, _probe_file, resolve_mistral_format, _derive_tekken_specials, MistralConverter, _resolve_tekken_source, _check_tekken_vocab_unchanged, save_tekken_format **Declarations:** `_resolve_chat_template` (L42), `_probe_file` (L100), `resolve_mistral_format` (L127), `_derive_tekken_specials` (L205), `MistralConverter` (L257), `_resolve_tekken_source` (L362), `_check_tekken_vocab_unchanged` (L391), `save_tekken_format` (L456), `convert_tekken_tokenizer` (L501). |
| [`src/transformers/integrations/moe.py`#L78](../../../../OSS/transformers/src/transformers/integrations/moe.py#L78) | Batched linear layer supporting optional bias and transposed weights.

Args:
    input (`torch.Tensor`):
        Input tensor of shape (batch_size, input_dim).
    weight (`torch.Tensor`):
        Weight tensor of shape ; key declarations: _batched_linear, batched_mm_experts_forward, _grouped_mm_fallback, _grouped_mm_fallback_fake, _grouped_mm_fallback_setup_context, _grouped_mm_fallback_bwd, _grouped_mm_fallback_backward_fake, _grouped_mm_fallback_backward **Declarations:** `_batched_linear` (L78), `batched_mm_experts_forward` (L112), `_grouped_mm_fallback` (L189), `_grouped_mm_fallback_fake` (L215), `_grouped_mm_fallback_setup_context` (L230), `_grouped_mm_fallback_bwd` (L236), `_grouped_mm_fallback_backward_fake` (L259), `_grouped_mm_fallback_backward` (L269), `_can_use_grouped_mm` (L302), `_grouped_mm` (L355), `_grouped_linear` (L386), `grouped_mm_experts_forward` (L424) … 3 more top-level declarations. |
| [`src/transformers/integrations/msa_attention.py`#L32](../../../../OSS/transformers/src/transformers/integrations/msa_attention.py#L32) | Loads the MSA kernel from the hub and verifies it provides the necessary functions. This happens only once
because the kernel is then cached in a module-level global.; key declarations: load_and_register_msa_kernel, _msa_sparse_atten_op, _msa_sparse_atten_fake, _validate_msa_init, _sparse_attention, msa_attention_forward **Declarations:** `load_and_register_msa_kernel` (L32), `_msa_sparse_atten_op` (L57), `_msa_sparse_atten_fake` (L114), `_validate_msa_init` (L134), `_sparse_attention` (L163), `msa_attention_forward` (L226). |
| [`src/transformers/integrations/mxfp4.py`#L49](../../../../OSS/transformers/src/transformers/integrations/mxfp4.py#L49) | Changes the layout of the tensors depending on the hardware; key declarations: Mxfp4Quantize, Mxfp4Dequantize, Mxfp4Deserialize, Mxfp4ReverseDeserialize, quantize_to_mxfp4, swizzle_mxfp4, _convert_moe_packed_tensors, convert_moe_packed_tensors **Declarations:** `Mxfp4Quantize` (L49), `Mxfp4Dequantize` (L97), `Mxfp4Deserialize` (L133), `Mxfp4ReverseDeserialize` (L181), `quantize_to_mxfp4` (L203), `swizzle_mxfp4` (L209), `_convert_moe_packed_tensors` (L229), `convert_moe_packed_tensors` (L288), `Mxfp4GptOssExperts` (L313), `routing_from_top_k` (L391), `Mxfp4GptOssMLP` (L424), `dequantize_convertops` (L448) … 2 more top-level declarations. |
| [`src/transformers/integrations/neftune.py`#L26](../../../../OSS/transformers/src/transformers/integrations/neftune.py#L26) | NEFTune: Noisy Embeddings for Fine-Tuning.

Implementation based on https://github.com/neelsjain/NEFTune
Paper: https://huggingface.co/papers/2310.05914; key declarations: neftune_post_forward_hook, activate_neftune, deactivate_neftune **Declarations:** `neftune_post_forward_hook` (L26), `activate_neftune` (L54), `deactivate_neftune` (L89). |
| [`src/transformers/integrations/npu_flash_attention.py`#L40](../../../../OSS/transformers/src/transformers/integrations/npu_flash_attention.py#L40) | Get or create attention mask for the specified device.; key declarations: get_attn_mask_npu, is_npu_fa2_top_left_aligned_causal_mask, npu_flash_attn_func, npu_flash_attn_varlen_func, npu_flash_attn_with_kvcache **Declarations:** `get_attn_mask_npu` (L40), `is_npu_fa2_top_left_aligned_causal_mask` (L47), `npu_flash_attn_func` (L51), `npu_flash_attn_varlen_func` (L86), `npu_flash_attn_with_kvcache` (L142). |
| [`src/transformers/integrations/nvfp4.py`#L41](../../../../OSS/transformers/src/transformers/integrations/nvfp4.py#L41) | Entry points exposed by the NVFP4 Hub kernel.; key declarations: NVFP4Kernel, load_nvfp4_kernel, nvfp4_linear, NVFP4Linear, NVFP4Quantize, _is_nvfp4_compatible, replace_with_nvfp4_linear **Declarations:** `NVFP4Kernel` (L41), `load_nvfp4_kernel` (L51), `nvfp4_linear` (L81), `NVFP4Linear` (L104), `NVFP4Quantize` (L135), `_is_nvfp4_compatible` (L159), `replace_with_nvfp4_linear` (L168). |
| [`src/transformers/integrations/peft.py`#L57](../../../../OSS/transformers/src/transformers/integrations/peft.py#L57) | A class containing all functions for loading and using adapters weights that are supported in PEFT library. For
more details about adapters and injecting them on a transformer-based model, check out the documentation of ; key declarations: PeftAdapterMixin, maybe_load_adapters **Declarations:** `PeftAdapterMixin` (L57), `maybe_load_adapters` (L661). |
| [`src/transformers/integrations/quanto.py`#L27](../../../../OSS/transformers/src/transformers/integrations/quanto.py#L27) | Public method that recursively replaces the Linear layers of the given model with Quanto quantized layers.
Returns the converted model and a boolean that indicates if the conversion has been successful or not.

Args:
   ; key declarations: QuantoQuantize, replace_with_quanto_layers **Declarations:** `QuantoQuantize` (L27), `replace_with_quanto_layers` (L62). |
| [`src/transformers/integrations/sdpa_attention.py`#L19](../../../../OSS/transformers/src/transformers/integrations/sdpa_attention.py#L19) | This is the equivalent of torch.repeat_interleave(x, dim=1, repeats=n_rep). The hidden states go from (batch,
num_key_value_heads, seqlen, head_dim) to (batch, num_attention_heads, seqlen, head_dim); key declarations: repeat_kv, pack_gqa, use_gqa_in_sdpa, create_position_bias_mask, sdpa_attention_forward **Declarations:** `repeat_kv` (L19), `pack_gqa` (L31), `use_gqa_in_sdpa` (L42), `create_position_bias_mask` (L54), `sdpa_attention_forward` (L94). |
| [`src/transformers/integrations/sdpa_paged.py`#L9](../../../../OSS/transformers/src/transformers/integrations/sdpa_paged.py#L9) | Deprecated helper for the sdpa_attention_paged_forward.; key declarations: repeat_kv, sdpa_attention_paged_forward **Declarations:** `repeat_kv` (L9), `sdpa_attention_paged_forward` (L19). |
| [`src/transformers/integrations/sinq.py`#L32](../../../../OSS/transformers/src/transformers/integrations/sinq.py#L32) | Replace nn.Linear modules with empty SINQLinear modules.

Args:
    model: The model to modify
    modules_to_not_convert: List of module names to skip
    quant_config: SINQ quantization config dict (None for pre-quanti; key declarations: replace_with_sinq_linear, SinqQuantize, SinqDeserialize **Declarations:** `replace_with_sinq_linear` (L32), `SinqQuantize` (L83), `SinqDeserialize` (L118). |
| [`src/transformers/integrations/sonicmoe.py`#L46](../../../../OSS/transformers/src/transformers/integrations/sonicmoe.py#L46) | SonicMoE integration: fused MoE using CuteDSL kernels from `kernels-community/sonic-moe`.

Provides `sonicmoe_experts_forward` registered as "sonicmoe" in the ExpertsInterface.
Requirements: CUDA, `kernels`, `nvidia-cutl; key declarations: is_sonicmoe_loadable, SonicMoE, _load_sonicmoe_kernel, load_sonicmoe_kernel, sonicmoe_experts_forward **Declarations:** `is_sonicmoe_loadable` (L46), `SonicMoE` (L94), `_load_sonicmoe_kernel` (L108), `load_sonicmoe_kernel` (L157), `sonicmoe_experts_forward` (L162). |
| [`src/transformers/integrations/spqr.py`#L27](../../../../OSS/transformers/src/transformers/integrations/spqr.py#L27) | SpQR (Sparse-Quantized Representation) integration file; key declarations: replace_with_spqr_linear **Declarations:** `replace_with_spqr_linear` (L27). |
| [`src/transformers/integrations/tensor_parallel.py`#L49](../../../../OSS/transformers/src/transformers/integrations/tensor_parallel.py#L49) | Backward-compatibility shim for the tensor parallel API.

The canonical implementation lives in ``transformers.distributed.tensor_parallel`` and, for the expert-parallel
styles, ``transformers.distributed.expert_parallel; key declarations: shard_and_distribute_module **Declarations:** `shard_and_distribute_module` (L49). |
| [`src/transformers/integrations/tiktoken.py`#L8](../../../../OSS/transformers/src/transformers/integrations/tiktoken.py#L8) | Converts given `tiktoken` encoding to `PretrainedTokenizerFast` and saves the configuration of converted tokenizer
on disk.

Args:
    encoding (`str` or `tiktoken.Encoding`):
        Tokenizer from `tiktoken` library. I; key declarations: convert_tiktoken_to_fast **Declarations:** `convert_tiktoken_to_fast` (L8). |
| [`src/transformers/integrations/torchao.py`#L38](../../../../OSS/transformers/src/transformers/integrations/torchao.py#L38) | Python implementation/support module; key declarations: _linear_extra_repr, TorchAoQuantize, TorchAoDeserialize **Declarations:** `_linear_extra_repr` (L38), `TorchAoQuantize` (L48), `TorchAoDeserialize` (L167). |
| [`src/transformers/integrations/tpu.py`#L27](../../../../OSS/transformers/src/transformers/integrations/tpu.py#L27) | Wraps a model with XLA Fully Sharded Data Parallelism (FSDP).

Handles both FSDP v1 (`XlaFullyShardedDataParallel`) and v2 (`SpmdFullyShardedDataParallel`),
including auto-wrap policies, gradient checkpointing, and patch; key declarations: tpu_spmd_dataloader, wrap_model_xla_fsdp, save_tpu_checkpoint **Declarations:** `tpu_spmd_dataloader` (L27), `wrap_model_xla_fsdp` (L46), `save_tpu_checkpoint` (L165). |
| [`src/transformers/integrations/vptq.py`#L27](../../../../OSS/transformers/src/transformers/integrations/vptq.py#L27) | VPTQ (Vector Post-Training Quantization) integration file; key declarations: replace_with_vptq_linear **Declarations:** `replace_with_vptq_linear` (L27). |

## Read this component as a system

1. Start from the file that defines the public entry point or main responsibility. Follow imports and callers into the neighboring package instead of reading the list alphabetically.
2. Record the input contract, key state, return/output contract, failure path and external dependencies. For tests, state what regression the assertions would catch.
3. Identify the closest production caller, documentation promise, or CI/test selector. Search adjacent package paths when a file is only a registration, generated artifact, fixture or script.
4. For documentation/assets/configuration, identify the page builder/runtime/test that consumes each file. For generated/vendor/lockfile/binary content, follow its source/provenance rather than treating it as handwritten implementation.

## Questions for the study notebook

- Which layer owns this component’s rule, and which layer consumes its output?
- Which user-visible behavior or test changes if a declaration, config value, or generated file changes?
- What are the important type, shape, serialization, optional-dependency, error and compatibility boundaries?
- Which other component must be read before a safe contribution can be proposed?

**Coverage note:** these 59 paths are assigned to this component at `e5bbd1d6fe33295fa200d34dabfbc20579d249cf`. The ledger confirms repository-path coverage, not that every line of every file has been manually read; generated copies, model fixtures, media, vendored files and translations require the provenance/consumer method described above.
