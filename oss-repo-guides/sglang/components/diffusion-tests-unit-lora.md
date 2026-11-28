# Diffusion tests: unit/lora

**Scope:** python/sglang/multimodal_gen/test/unit/lora · **Tracked files:** 12 · **Revision:** 0d311f2508d8

Diffusion tests state runtime, API and model-family behavior; pair fixtures/assertions with the runtime contract and record device/model prerequisites.

## How the files collaborate

Tests define the observable boundary for their named subsystem. Start with registration metadata/fixtures and the assertion, then find the implementation under test; note skips, required accelerator, model assets, marks and cleanup. A passing test only covers the shapes, modes and platform it actually executes.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 12 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [python/sglang/multimodal_gen/test/unit/test_fused_lora_compose.py :L42-L66](../../../../OSS/sglang/python/sglang/multimodal_gen/test/unit/test_fused_lora_compose.py#L42-L66) | .py | doc: Fused-layer LoRA groups: stack-vs-compose decision, loader wiring, IPC resolution. defines: _make_ab_lists, _make_mock_process_group, _reference_delta, test_compose_unequal_sections_ma… |
| [python/sglang/multimodal_gen/test/unit/test_lora_auto_merge_rounding.py :L23-L47](../../../../OSS/sglang/python/sglang/multimodal_gen/test/unit/test_lora_auto_merge_rounding.py#L23-L47) | .py | doc: merge_mode "auto" keeps a LoRA unmerged when merging would round its update away. defines: _layer, _inputs, test_estimate_matches_the_rounding_of_an_actual_merge, test_update_below_a_b… |
| [python/sglang/multimodal_gen/test/unit/test_lora_commit_as_base.py :L16-L40](../../../../OSS/sglang/python/sglang/multimodal_gen/test/unit/test_lora_commit_as_base.py#L16-L40) | .py | doc: Unit tests for BaseLayerWithLoRA.commit_merged_as_base. defines: _make_layer, _offload, test_commit_merged_as_base_promotes_weights_and_resets_state, test_lora_output_offset_tracks_dyn… |
| [python/sglang/multimodal_gen/test/unit/test_lora_diffusers_transformer_prefix.py :L18-L42](../../../../OSS/sglang/python/sglang/multimodal_gen/test/unit/test_lora_diffusers_transformer_prefix.py#L18-L42) | .py | doc: Diffusers `save_lora_weights` LoRAs (`transformer.` on every key) load onto DiT names. defines: _lora, test_uniform_transformer_prefix_is_dropped, test_mixed_component_prefixes_are_kept |
| [python/sglang/multimodal_gen/test/unit/test_lora_dynamic_delta_in_gemm.py :L42-L66](../../../../OSS/sglang/python/sglang/multimodal_gen/test/unit/test_lora_dynamic_delta_in_gemm.py#L42-L66) | .py | doc: The dynamic LoRA delta: bit-exact at quality "exact", inside the GEMM above it. defines: _batch, _activations, _adapter, _layer, _reference_chain, test_exact_tier_keeps_the_reference_c… |
| [python/sglang/multimodal_gen/test/unit/test_lora_format_adapter.py :L32-L56](../../../../OSS/sglang/python/sglang/multimodal_gen/test/unit/test_lora_format_adapter.py#L32-L56) | .py | doc: test_lora_format_adapter.py defines: download_lora, is_diffusers_style_keys, run_single_test, _run_all_tests, _print_summary, main, TestLoRAFormatAdapter |
| [python/sglang/multimodal_gen/test/unit/test_lora_hub_coverage.py :L162-L186](../../../../OSS/sglang/python/sglang/multimodal_gen/test/unit/test_lora_hub_coverage.py#L162-L186) | .py | doc: Popular Hub LoRAs must reach every layer they train. defines: _header_state_dict, _arch_config, _base_layers, _lora_layers, test_hub_lora_reaches_its_layers |
| [python/sglang/multimodal_gen/test/unit/test_lora_inference_mode.py :L24-L48](../../../../OSS/sglang/python/sglang/multimodal_gen/test/unit/test_lora_inference_mode.py#L24-L48) | .py | defines: test_request_lora_scale_preserves_delta_offset_and_base, _AddmmInplaceRecorder, test_stacked_lora_delta_preserves_projection_order, test_lora_merge_unmerge_handles_inference_base_w… |
| [python/sglang/multimodal_gen/test/unit/test_lora_merge_cache.py :L22-L46](../../../../OSS/sglang/python/sglang/multimodal_gen/test/unit/test_lora_merge_cache.py#L22-L46) | .py | doc: The merge cache is a pure byte vault: tensors in, mapped tensors out. defines: _cache_root, test_put_round_trips_and_returns_a_mapping, test_an_incomplete_cache_is_not_complete, test_a… |
| [python/sglang/multimodal_gen/test/unit/test_lora_peft.py :L24-L48](../../../../OSS/sglang/python/sglang/multimodal_gen/test/unit/test_lora_peft.py#L24-L48) | .py | doc: PEFT LoRA normalization and fail-closed capability tests. defines: test_peft_wrapper_slot_and_rslora_scaling_preserve_delta, test_unsupported_peft_runtime_semantics_fail_closed, test_i… |
| [python/sglang/multimodal_gen/test/unit/test_lora_pipeline.py :L37-L61](../../../../OSS/sglang/python/sglang/multimodal_gen/test/unit/test_lora_pipeline.py#L37-L61) | .py | defines: _TestLoRAPipeline, _make_layer, _make_pipeline, test_worker_metrics_count_individual_adapters_in_multi_lora, file_lora_pipeline, test_invalid_lora_switch_keeps_active_weights_and_c… |
| [python/sglang/multimodal_gen/test/unit/test_quality_fusion_lora.py :L80-L104](../../../../OSS/sglang/python/sglang/multimodal_gen/test/unit/test_quality_fusion_lora.py#L80-L104) | .py | doc: Mounting a quality fusion must not drop an active LoRA adapter's output. defines: _wan_gelu_mlp, _qwen_image_added_qkv, _attach_dynamic_lora, _site_with_dynamic_lora, test_every_qualit… |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
