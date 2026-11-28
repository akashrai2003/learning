# Diffusion package: tools

**Scope:** python/sglang/multimodal_gen/tools · **Tracked files:** 9 · **Revision:** 0d311f2508d8

Diffusion support, examples, benchmarks and package metadata support separate pipeline workflows; follow their concrete entrypoint and consumer.

## How the files collaborate

Use the path and declaration cues below to locate this group’s entrypoint, contract, implementation, configuration/build inputs and nearest tests. Read these linked files in that order, then use repository-wide search to find call sites and consumers; preserve the state and error boundary described above.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 9 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [python/sglang/multimodal_gen/tools/build_minimax_h3_adaln_cache.py :L46-L70](../../../../OSS/sglang/python/sglang/multimodal_gen/tools/build_minimax_h3_adaln_cache.py#L46-L70) | .py | doc: Build an inference-only AdaLN cache from a local MiniMax H3 transformer. defines: _parse_args, _cache_timestep_plans, _time_embed, _load_tensor, main |
| [python/sglang/multimodal_gen/tools/build_minimax_h3_pdd_weights.py :L32-L56](../../../../OSS/sglang/python/sglang/multimodal_gen/tools/build_minimax_h3_pdd_weights.py#L32-L56) | .py | doc: Merge alibaba-pai's PDD LoRA into a native MiniMax-H3 checkpoint. defines: _interleave_qkv, _diffusers_to_native_fc1, _target_of, main |
| [python/sglang/multimodal_gen/tools/build_modelopt_fp8_transformer.py :L214-L238](../../../../OSS/sglang/python/sglang/multimodal_gen/tools/build_modelopt_fp8_transformer.py#L214-L238) | .py | doc: Build an SGLang-loadable ModelOpt FP8 diffusion transformer. defines: _resolve_backbone_ckpt, _load_first_shard_metadata, _map_hunyuanvideo_runtime_module_name, _get_runtime_module_nam… |
| [python/sglang/multimodal_gen/tools/build_modelopt_nvfp4_transformer.py :L54-L78](../../../../OSS/sglang/python/sglang/multimodal_gen/tools/build_modelopt_nvfp4_transformer.py#L54-L78) | .py | doc: Build an SGLang-loadable ModelOpt NVFP4 diffusion transformer. defines: _write_config, _module_name_for_tensor, _matches_any_pattern, _preset_patterns, _updated_quant_config, build_mod… |
| [python/sglang/multimodal_gen/tools/compare_diffusion_trajectory_similarity.py :L39-L63](../../../../OSS/sglang/python/sglang/multimodal_gen/tools/compare_diffusion_trajectory_similarity.py#L39-L63) | .py | doc: Compare diffusion BF16 and quantized runs via trajectory-latent similarity. defines: parse_component_overrides, _cosine_similarity, compute_tensor_metrics, compute_uint8_frame_metrics,… |
| [python/sglang/multimodal_gen/tools/fuse_minimax_h3_pdd_heads.py :L42-L66](../../../../OSS/sglang/python/sglang/multimodal_gen/tools/fuse_minimax_h3_pdd_heads.py#L42-L66) | .py | doc: Fuse PDD's 32 position-level output heads into one per block, i.e. 8. defines: sigma_grid, fuse, main |
| [python/sglang/multimodal_gen/tools/modelopt_checkpoint.py :L20-L44](../../../../OSS/sglang/python/sglang/multimodal_gen/tools/modelopt_checkpoint.py#L20-L44) | .py | doc: Checkpoint I/O shared by the ModelOpt transformer conversion tools. defines: resolve_transformer_dir, load_weight_map, load_config, prepare_output_dir, load_selected_tensors |
| [python/sglang/multimodal_gen/tools/quantize_pi05_modelopt_fp8.py :L33-L57](../../../../OSS/sglang/python/sglang/multimodal_gen/tools/quantize_pi05_modelopt_fp8.py#L33-L57) | .py | doc: Calibrate fused Pi0.5 Linears and export a native SGLang FP8 checkpoint. defines: load_observations, dummy_observations, run_actions, export_state, make_quantization_config, file_sha25… |
| [python/sglang/multimodal_gen/tools/wan_repack.py :L69-L93](../../../../OSS/sglang/python/sglang/multimodal_gen/tools/wan_repack.py#L69-L93) | .py | defines: get_transformer_config, get_transformer_dirs, get_quant_subpath, update_dict_, load_sharded_safetensors, convert_transformer, repack, get_args |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
