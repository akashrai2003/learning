# SRT model loader

**Scope:** python/sglang/srt/model_loader · **Tracked files:** 23 · **Revision:** 0d311f2508d8

Checkpoint/configuration paths resolve architecture, weights, quantization and optional adapters before execution.

## How the files collaborate

Use the path and declaration cues below to locate this group’s entrypoint, contract, implementation, configuration/build inputs and nearest tests. Read these linked files in that order, then use repository-wide search to find call sites and consumers; preserve the state and error boundary described above.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 23 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [python/sglang/srt/model_loader/__init__.py :L23-L42](../../../../OSS/sglang/python/sglang/srt/model_loader/__init__.py#L23-L42) | .py | defines: get_model |
| [python/sglang/srt/model_loader/auto_loader.py :L62-L86](../../../../OSS/sglang/python/sglang/srt/model_loader/auto_loader.py#L62-L86) | .py | doc: Centralized weight loading utilities for native SGLang models. defines: StackedParamsDispatch, filter_pp_weights, register_weight_remap, get_weight_remap, _llama_remap |
| [python/sglang/srt/model_loader/checkpoint_quantization.py :L29-L53](../../../../OSS/sglang/python/sglang/srt/model_loader/checkpoint_quantization.py#L29-L53) | .py | doc: Read quantization metadata declared by Hugging Face configurations. defines: CheckpointQuantSpec, _as_config_mapping, _select_hf_quant_metadata, resolve_checkpoint_quant_spec |
| [python/sglang/srt/model_loader/ci_weight_validation.py :L26-L50](../../../../OSS/sglang/python/sglang/srt/model_loader/ci_weight_validation.py#L26-L50) | .py | doc: CI-only weight validation and cache cleanup. defines: _get_per_run_marker_dir, _get_per_run_marker_path, _read_per_run_marker, _write_per_run_marker, validate_cache_lightweight, _valid… |
| [python/sglang/srt/model_loader/deepseek4_gguf.py :L22-L46](../../../../OSS/sglang/python/sglang/srt/model_loader/deepseek4_gguf.py#L22-L46) | .py | doc: Exact GGUF tensor-name mapping for DeepSeek-V4 checkpoints. defines: routed_expert_tensor, _split_suffix, _v4_checkpoint_name, _candidate_score, build_deepseek4_checkpoint_name_map |
| [python/sglang/srt/model_loader/expert_pack/__init__.py :L1-L1](../../../../OSS/sglang/python/sglang/srt/model_loader/expert_pack/__init__.py#L1-L1) | .py | doc: Expert-pack build, inspection, and validation utilities. |
| [python/sglang/srt/model_loader/expert_pack/build.py :L55-L79](../../../../OSS/sglang/python/sglang/srt/model_loader/expert_pack/build.py#L55-L79) | .py | defines: now, write_json_atomic, hash_range, copy_range, load_inventory, create_inventory, validate_inventory_against_reader, generation … |
| [python/sglang/srt/model_loader/expert_pack/format.py :L30-L54](../../../../OSS/sglang/python/sglang/srt/model_loader/expert_pack/format.py#L30-L54) | .py | defines: align_up, sha256_file, parse_sha256, encode_fixed, decode_fixed, PackHeader, IndexEntry, read_header … |
| [python/sglang/srt/model_loader/expert_pack/kimi_ggml.py :L35-L59](../../../../OSS/sglang/python/sglang/srt/model_loader/expert_pack/kimi_ggml.py#L35-L59) | .py | doc: Structural inventory and adapter manifest for Kimi K3 GGUF expert packs. defines: KimiK3Spec, TensorRecord, PackEntryRecord, _field_value, _sha256_range, sha256_file, canonical_sha256,… |
| [python/sglang/srt/model_loader/expert_pack/prepare_deepseek_pack.py :L25-L49](../../../../OSS/sglang/python/sglang/srt/model_loader/expert_pack/prepare_deepseek_pack.py#L25-L49) | .py | doc: Validate or build the DeepSeek expert-pack used by the RTX 5090 benchmark. defines: sha256_file, write_json_atomic, normalize_manifest_identity, artifact_paths, validate_pack, load_bui… |
| [python/sglang/srt/model_loader/expert_pack/prepare_kimi_manifest.py :L18-L42](../../../../OSS/sglang/python/sglang/srt/model_loader/expert_pack/prepare_kimi_manifest.py#L18-L42) | .py | doc: Prepare a small, zero-copy Kimi K3 GGUF/expert-pack adapter manifest. defines: parse_args, main |
| [python/sglang/srt/model_loader/expert_pack/prepare_kimi_pack.py :L37-L61](../../../../OSS/sglang/python/sglang/srt/model_loader/expert_pack/prepare_kimi_pack.py#L37-L61) | .py | doc: Validate or build the Kimi K3 expert pack derived from GGUF shards. defines: expert_pack_path, validate_pack, parse_args, main |
| [python/sglang/srt/model_loader/expert_pack/validate.py :L34-L58](../../../../OSS/sglang/python/sglang/srt/model_loader/expert_pack/validate.py#L34-L58) | .py | defines: hash_range, compare_ranges, validate, parse_args, main |
| [python/sglang/srt/model_loader/expert_pack_config.py :L25-L41](../../../../OSS/sglang/python/sglang/srt/model_loader/expert_pack_config.py#L25-L41) | .py | doc: Lightweight model constraints shared by expert-pack startup and loading. defines: validate_expert_pack_model_config |
| [python/sglang/srt/model_loader/expert_pack_loader.py :L49-L73](../../../../OSS/sglang/python/sglang/srt/model_loader/expert_pack_loader.py#L49-L73) | .py | doc: SSD expert-pack loader for deepseek-v4-flash and text-only kimi-k3. defines: _bf16_tensor, _compressor_component, _fused_compressor_name, deepseek4_nonexpert_weights_iterator, ExpertPa… |
| [python/sglang/srt/model_loader/expert_pack_runtime.py :L26-L50](../../../../OSS/sglang/python/sglang/srt/model_loader/expert_pack_runtime.py#L26-L50) | .py | doc: Internal preparation of source assets for the expert-pack load format. defines: cache_root, artifact_dir_for_source, _tokenizer_candidate, resolve_kimi_tokenizer, _write_json_atomic, p… |
| [python/sglang/srt/model_loader/gguf_name_maps.py :L56-L72](../../../../OSS/sglang/python/sglang/srt/model_loader/gguf_name_maps.py#L56-L72) | .py | doc: Per-architecture GGUF -> HF tensor name maps. defines: build_muse_glimmer_name_map |
| [python/sglang/srt/model_loader/kimi_k3_gguf.py :L70-L94](../../../../OSS/sglang/python/sglang/srt/model_loader/kimi_k3_gguf.py#L70-L94) | .py | doc: Exact non-routed GGUF loader for the Kimi-K3 expert-pack runtime. defines: routed_expert_tensor, kimi_k3_checkpoint_targets, _runtime_name, _residual_target_value, _kda_a_log_target_va… |
| [python/sglang/srt/model_loader/loader.py :L158-L182](../../../../OSS/sglang/python/sglang/srt/model_loader/loader.py#L158-L182) | .py | defines: device_loading_context, loaded_checkpoint_files, _get_quantization_config, built_quant_config, _initialize_model, post_load_weights, _modules_with_quant_method, BaseModelLoader … |
| [python/sglang/srt/model_loader/post_load.py :L18-L42](../../../../OSS/sglang/python/sglang/srt/model_loader/post_load.py#L18-L42) | .py | doc: Device staging for post-load weight processing. defines: _TensorState, _iter_registered_tensors, _slot_key, _same_staged_data, _copy_data_to_device, _restore_tensor, stage_module_for_p… |
| [python/sglang/srt/model_loader/remote_instance_weight_loader_utils.py :L16-L40](../../../../OSS/sglang/python/sglang/srt/model_loader/remote_instance_weight_loader_utils.py#L16-L40) | .py | defines: _seed_admin_headers, RemoteInstanceWeightLoaderBackend, trigger_init_weights_send_group_for_remote_instance_request, trigger_transferring_weights_request, get_remote_instance_trans… |
| [python/sglang/srt/model_loader/utils.py :L25-L49](../../../../OSS/sglang/python/sglang/srt/model_loader/utils.py#L25-L49) | .py | doc: Utilities for selecting and loading models. defines: set_default_torch_dtype, _is_moe_model, _is_sequence_classification_model, _get_transformers_backend_arch, _model_impl_from_archite… |
| [python/sglang/srt/model_loader/weight_utils.py :L107-L131](../../../../OSS/sglang/python/sglang/srt/model_loader/weight_utils.py#L107-L131) | .py | doc: Utilities for downloading and initializing model weights. defines: probe_routed_expert_weight_dtype, _get_prefetch_block_size, get_lock, replace_prefix, replace_substrings, DisabledTqd… |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
