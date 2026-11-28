# Diffusion tests: unit/comfyui

**Scope:** python/sglang/multimodal_gen/test/unit/comfyui · **Tracked files:** 12 · **Revision:** 0d311f2508d8

Diffusion tests state runtime, API and model-family behavior; pair fixtures/assertions with the runtime contract and record device/model prerequisites.

## How the files collaborate

Tests define the observable boundary for their named subsystem. Start with registration metadata/fixtures and the assertion, then find the implementation under test; note skips, required accelerator, model assets, marks and cleanup. A passing test only covers the shapes, modes and platform it actually executes.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 12 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [python/sglang/multimodal_gen/test/unit/test_comfyui_adapters.py :L31-L55](../../../../OSS/sglang/python/sglang/multimodal_gen/test/unit/test_comfyui_adapters.py#L31-L55) | .py | doc: Pack / unpack contract for ComfyUI model adapters. defines: test_registered_comfyui_model_types, test_zimage_pack_sets_seq_lens_and_time_dim, test_flux_pack_and_unpack_roundtrip, test_… |
| [python/sglang/multimodal_gen/test/unit/test_comfyui_checkpoint_spec.py :L13-L37](../../../../OSS/sglang/python/sglang/multimodal_gen/test/unit/test_comfyui_checkpoint_spec.py#L13-L37) | .py | doc: ComfyUI single-file checkpoint specs: the quant-marker and key-filter hooks. defines: _load, _spec, _is_dit_key, test_spec_quant_markers_and_key_filter, test_h3_spec_rejects_unverified… |
| [python/sglang/multimodal_gen/test/unit/test_comfyui_convert.py :L20-L44](../../../../OSS/sglang/python/sglang/multimodal_gen/test/unit/test_comfyui_convert.py#L20-L44) | .py | doc: Offline workflow converter: stock ComfyUI workflows -> SGLD integrated mode. defines: _Builder, _model_chain, _nodes, _link, test_loader_swap_and_lora_model_only, test_lora_loader_drop… |
| [python/sglang/multimodal_gen/test/unit/test_comfyui_generator.py :L21-L45](../../../../OSS/sglang/python/sglang/multimodal_gen/test/unit/test_comfyui_generator.py#L21-L45) | .py | doc: Process-wide SGLD worker ownership for ComfyUI loaders. defines: test_shared_is_process_singleton, test_reuse_requires_live_worker, test_ensure_rebuilds_when_another_model_owns_the_wor… |
| [python/sglang/multimodal_gen/test/unit/test_comfyui_h3.py :L24-L48](../../../../OSS/sglang/python/sglang/multimodal_gen/test/unit/test_comfyui_h3.py#L24-L48) | .py | doc: MiniMax-H3 ComfyUI contracts: layout, adapter, step kwargs, profile, QKV. defines: _axis_from_sqrt_area, _frame_grid, _video_t_spans, _video_t_grid, _ref_t_span, _audio_grid, _video_gr… |
| [python/sglang/multimodal_gen/test/unit/test_comfyui_h3_request.py :L22-L46](../../../../OSS/sglang/python/sglang/multimodal_gen/test/unit/test_comfyui_h3_request.py#L22-L46) | .py | doc: Tests for the MiniMax-H3 ComfyUI node's request shape. defines: _install_comfy_stubs, _load, _load_plugin, _Response, _tmp_file, _remove_tmp_files, _run_node, _image … |
| [python/sglang/multimodal_gen/test/unit/test_comfyui_lora_node.py :L28-L52](../../../../OSS/sglang/python/sglang/multimodal_gen/test/unit/test_comfyui_lora_node.py#L28-L52) | .py | doc: SGLD LoRA: loader nodes and binding the sampled MODEL's LoRAs to the worker. defines: _load_nodes, test_sgld_unet_list_adds_nested_gguf_without_registering_it, _Model, test_chained_lor… |
| [python/sglang/multimodal_gen/test/unit/test_comfyui_options.py :L20-L44](../../../../OSS/sglang/python/sglang/multimodal_gen/test/unit/test_comfyui_options.py#L20-L44) | .py | doc: SGLDOptions output, model-aware preflight, and request wiring. defines: _options, test_cache_mode_reaches_the_h3_request, test_manual_layout_derives_sp_and_checks_gpu_count, test_prefl… |
| [python/sglang/multimodal_gen/test/unit/test_comfyui_profile.py :L28-L52](../../../../OSS/sglang/python/sglang/multimodal_gen/test/unit/test_comfyui_profile.py#L28-L52) | .py | doc: Tests for the comfyui_mode profile of native pipelines. defines: _shrink, _write_comfyui_flux_checkpoint, comfyui_flux_pipeline, test_specs_cover_every_comfyui_supported_pipeline, test… |
| [python/sglang/multimodal_gen/test/unit/test_comfyui_server_mode.py :L26-L50](../../../../OSS/sglang/python/sglang/multimodal_gen/test/unit/test_comfyui_server_mode.py#L26-L50) | .py | doc: Regression tests for ComfyUI_SGLDiffusion server-mode bugs found in audit. defines: _install_comfy_stubs, _load, _load_plugin, _Response, _tmp_file, _remove_tmp_files, test_image_timeo… |
| [python/sglang/multimodal_gen/test/unit/test_comfyui_session.py :L31-L55](../../../../OSS/sglang/python/sglang/multimodal_gen/test/unit/test_comfyui_session.py#L31-L55) | .py | defines: _Req, test_latent_prep_verify_input_restores_cached_embeds, test_session_restores_conditioning_on_later_steps, test_release_run_state_keeps_conditioning, test_session_restores_extr… |
| [python/sglang/multimodal_gen/test/unit/test_comfyui_worker_patches.py :L22-L46](../../../../OSS/sglang/python/sglang/multimodal_gen/test/unit/test_comfyui_worker_patches.py#L22-L46) | .py | doc: Worker lifecycle, failure propagation and H3 compatibility constraints. defines: test_registered_names_only, test_composition_rejected, test_wrong_family_rejected, test_unsupported_con… |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
