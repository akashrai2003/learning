# Diffusion runtime: loader

**Scope:** python/sglang/multimodal_gen/runtime/loader · **Tracked files:** 11 · **Revision:** 0d311f2508d8

Launcher, loader, pipeline, stages and model components collaborate through runtime contracts. Follow a request from config/model selection through stages to output, including residency/offload and output materialization.

## How the files collaborate

The diffusion request selects a model/config, constructs components and stage executors, runs preprocessing/denoising/decoding stages, and materializes output. Follow component residency and device/stream transitions as well as stage contracts; check how cancellation, offload and model-specific pipelines alter the generic path.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 11 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [python/sglang/multimodal_gen/runtime/loader/fsdp_load.py :L70-L94](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/loader/fsdp_load.py#L70-L94) | .py | defines: _is_bitsandbytes_quant_config, _format_dtype_mismatch_summary, _make_param_like, _can_assign_tensor_without_copy, _make_class_name_shard_condition, _is_common_numbered_block, _reso… |
| [python/sglang/multimodal_gen/runtime/loader/gguf_weights.py :L29-L53](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/loader/gguf_weights.py#L29-L53) | .py | doc: Diffusion-specific GGUF tensor layout and iteration. defines: GGUFTensorMeta, _gguf_module, _open_reader, read_gguf_tensor_meta, remap_gguf_tensor_meta, _tensor_to_torch, gguf_weights_… |
| [python/sglang/multimodal_gen/runtime/loader/host_spill.py :L35-L59](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/loader/host_spill.py#L35-L59) | .py | doc: File-backed homes for the host copies a checkpoint mapping cannot provide. defines: checkpoint_fingerprint, HostSpill |
| [python/sglang/multimodal_gen/runtime/loader/minimax_h3_weights.py :L23-L47](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/loader/minimax_h3_weights.py#L23-L47) | .py | doc: Checkpoint inspection for MiniMax-H3 transformer overrides. defines: comfy_quant_key_filter, inspect_minimax_h3_safetensors, resolve_minimax_h3_checkpoint_quantization, validate_minima… |
| [python/sglang/multimodal_gen/runtime/loader/nomas_weights.py :L31-L55](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/loader/nomas_weights.py#L31-L55) | .py | doc: Checkpoint inspection and model configuration for Nomas INT8 DiT and FP8 VAE. defines: NomasInt8Config, QuantoInt8Linear, Fp8Linear, inspect_nomas_fp8_checkpoint, configure_nomas_fp8, … |
| [python/sglang/multimodal_gen/runtime/loader/rank_local_checkpoint.py :L43-L67](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/loader/rank_local_checkpoint.py#L43-L67) | .py | defines: SafetensorsSource, LocalFSDPShard, LocalTPShard, _TPReadPlan, get_param_for_weight_loading, _mapped_param_name, assembled_source_shape, _collect_safetensors_sources … |
| [python/sglang/multimodal_gen/runtime/loader/readonly_safetensors.py :L46-L70](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/loader/readonly_safetensors.py#L46-L70) | .py | doc: Read-only mappings of safetensors files. defines: _mapping, _header, _tensor, iter_safetensors_readonly, load_safetensors_readonly |
| [python/sglang/multimodal_gen/runtime/loader/transformer_load_utils.py :L76-L100](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/loader/transformer_load_utils.py#L76-L100) | .py | doc: Helpers and adapters for transformer quantized checkpoint loading. defines: _get_quant_config_name, _merge_modelopt_fp4_configs, TransformerQuantLoadSpec, TransformerCheckpointFiles, _… |
| [python/sglang/multimodal_gen/runtime/loader/utils.py :L51-L75](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/loader/utils.py#L51-L75) | .py | doc: Utilities for selecting and loading models. defines: set_default_torch_dtype, initialize_model, finalize_loaded_model, adopt_plain_weight_norm_state, load_model_state_dict, get_param_n… |
| [python/sglang/multimodal_gen/runtime/loader/weight_load_plan.py :L7-L31](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/loader/weight_load_plan.py#L7-L31) | .py | defines: WeightLoadPlan |
| [python/sglang/multimodal_gen/runtime/loader/weight_utils.py :L39-L63](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/loader/weight_utils.py#L39-L63) | .py | doc: Utilities for downloading, loading, initializing and verifying model weights. defines: checkpoint_weights_iterator, _disable_runai_streamer_rank_discovery_collective, get_lock, filter_… |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
