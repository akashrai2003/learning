# Diffusion runtime: pipelines core/lora

**Scope:** python/sglang/multimodal_gen/runtime/pipelines_core/lora · **Tracked files:** 5 · **Revision:** 0d311f2508d8

Launcher, loader, pipeline, stages and model components collaborate through runtime contracts. Follow a request from config/model selection through stages to output, including residency/offload and output materialization.

## How the files collaborate

The diffusion request selects a model/config, constructs components and stage executors, runs preprocessing/denoising/decoding stages, and materializes output. Follow component residency and device/stream transitions as well as stage contracts; check how cancellation, offload and model-specific pipelines alter the generic path.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 5 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [python/sglang/multimodal_gen/runtime/pipelines_core/lora/__init__.py :L1-L1](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/pipelines_core/lora/__init__.py#L1-L1) | .py | doc: LoRA loading and pipeline integration. |
| [python/sglang/multimodal_gen/runtime/pipelines_core/lora/format_adapter.py :L19-L43](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/pipelines_core/lora/format_adapter.py#L19-L43) | .py | defines: LoRAFormat, _sample_keys, _has_substring_key, _has_prefix_key, _looks_like_xlabs_flux_key, _looks_like_kohya_minimax_h3, _convert_kohya_minimax_h3, _looks_like_musubi_wan … |
| [python/sglang/multimodal_gen/runtime/pipelines_core/lora/lora_merge_cache.py :L37-L61](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/pipelines_core/lora/lora_merge_cache.py#L37-L61) | .py | doc: File-backed store for LoRA-merged weights. defines: lora_merge_cache_key, LoraMergeCache |
| [python/sglang/multimodal_gen/runtime/pipelines_core/lora/peft_adapter.py :L36-L60](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/pipelines_core/lora/peft_adapter.py#L36-L60) | .py | doc: Adapt PEFT checkpoint semantics to native diffusion LoRA layers. defines: _has_unambiguous_global_alpha, _diffusers_peft_config, _load_safetensors_peft_config, _declared_global_alpha, … |
| [python/sglang/multimodal_gen/runtime/pipelines_core/lora/pipeline.py :L70-L94](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/pipelines_core/lora/pipeline.py#L70-L94) | .py | defines: _has_lora_pair, merge_rounding_loss, _swap_peft_swiglu_fc1_lora_b, stack_or_compose_fused_lora, _store_fused_lora_groups, map_lora_state_dict_to_dit, strip_diffusers_transformer_pr… |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
