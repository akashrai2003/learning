# Diffusion tests: unit/component

**Scope:** python/sglang/multimodal_gen/test/unit/component · **Tracked files:** 8 · **Revision:** 0d311f2508d8

Diffusion tests state runtime, API and model-family behavior; pair fixtures/assertions with the runtime contract and record device/model prerequisites.

## How the files collaborate

Tests define the observable boundary for their named subsystem. Start with registration metadata/fixtures and the assertion, then find the implementation under test; note skips, required accelerator, model assets, marks and cleanup. A passing test only covers the shapes, modes and platform it actually executes.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 8 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [python/sglang/multimodal_gen/test/unit/test_component_accuracy_inputs.py :L10-L34](../../../../OSS/sglang/python/sglang/multimodal_gen/test/unit/test_component_accuracy_inputs.py#L10-L34) | .py | defines: _TransformerWithOptionalMask, _case, test_omits_noop_attention_mask_for_ring_parallel_case, test_keeps_attention_mask_for_non_ring_case |
| [python/sglang/multimodal_gen/test/unit/test_component_accuracy_parallel_runtime.py :L27-L51](../../../../OSS/sglang/python/sglang/multimodal_gen/test/unit/test_component_accuracy_parallel_runtime.py#L27-L51) | .py | defines: isolate_srt_moe_groups, _tp_group, _server_args, _patch_current_topology, test_reinitializes_when_sp_decomposition_changes, test_reuses_matching_sp_decomposition, test_destroy_rele… |
| [python/sglang/multimodal_gen/test/unit/test_component_loader_identity.py :L43-L67](../../../../OSS/sglang/python/sglang/multimodal_gen/test/unit/test_component_loader_identity.py#L43-L67) | .py | defines: _AliasPipeline, TestComponentLoaderIdentity |
| [python/sglang/multimodal_gen/test/unit/test_component_loading_order.py :L11-L35](../../../../OSS/sglang/python/sglang/multimodal_gen/test/unit/test_component_loading_order.py#L11-L35) | .py | defines: _spec, _write_safetensors, test_component_load_order_prioritizes_weight_heavy_components, test_component_load_order_prioritizes_larger_numbered_variants, test_component_load_order_… |
| [python/sglang/multimodal_gen/test/unit/test_component_quantization_admission.py :L40-L64](../../../../OSS/sglang/python/sglang/multimodal_gen/test/unit/test_component_quantization_admission.py#L40-L64) | .py | defines: _TestLoader, _WeightOverrideLoader, _ModuleLoader, _loader_server_args, TestComponentQuantizationAdmission |
| [python/sglang/multimodal_gen/test/unit/test_component_residency.py :L57-L81](../../../../OSS/sglang/python/sglang/multimodal_gen/test/unit/test_component_residency.py#L57-L81) | .py | defines: _server_args, test_component_offload_releases_preferred_component_after_request, _expects_mapped_component_snapshot, test_snapshot_offload_preserves_host_storage_and_live_buffers, … |
| [python/sglang/multimodal_gen/test/unit/test_component_residency_report.py :L15-L39](../../../../OSS/sglang/python/sglang/multimodal_gen/test/unit/test_component_residency_report.py#L15-L39) | .py | doc: The loader reports where a component's weights are, not a zero delta. defines: _FakeOffloadManager, _Streamed, TestComponentResidencyBytes, TestFormatComponentResidency |
| [python/sglang/multimodal_gen/test/unit/test_plain_component_loader.py :L34-L58](../../../../OSS/sglang/python/sglang/multimodal_gen/test/unit/test_plain_component_loader.py#L34-L58) | .py | defines: _ProjectionPipeline, checkpoint, server_args, _load, test_pipeline_loads_strict_state_dict, test_weight_override_and_architecture_fallback, test_explicit_loader_never_falls_back, t… |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
