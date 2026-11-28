# Diffusion tests: unit/config

**Scope:** python/sglang/multimodal_gen/test/unit/config · **Tracked files:** 6 · **Revision:** 0d311f2508d8

Diffusion tests state runtime, API and model-family behavior; pair fixtures/assertions with the runtime contract and record device/model prerequisites.

## How the files collaborate

Tests define the observable boundary for their named subsystem. Start with registration metadata/fixtures and the assertion, then find the implementation under test; note skips, required accelerator, model assets, marks and cleanup. A passing test only covers the shapes, modes and platform it actually executes.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 6 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [python/sglang/multimodal_gen/test/unit/test_dit_config_boundary.py :L21-L45](../../../../OSS/sglang/python/sglang/multimodal_gen/test/unit/test_dit_config_boundary.py#L21-L45) | .py | defines: _TestDiT, test_dit_runtime_keeps_architecture_and_component_config_separate, test_teacache_and_spectrum_resolve_cfg_support_from_their_own_prefix_sets, test_dit_arch_configs_exclud… |
| [python/sglang/multimodal_gen/test/unit/test_llada_image_config.py :L20-L44](../../../../OSS/sglang/python/sglang/multimodal_gen/test/unit/test_llada_image_config.py#L20-L44) | .py | defines: TestLLaDAImageConfig |
| [python/sglang/multimodal_gen/test/unit/test_longcat_image_edit_config.py :L21-L45](../../../../OSS/sglang/python/sglang/multimodal_gen/test/unit/test_longcat_image_edit_config.py#L21-L45) | .py | doc: Unit tests for LongCat-Image-Edit pipeline config hooks (CPU only). defines: edit_config, _make_batch, test_edit_dimensions_match_diffusers_formula, test_explicit_warmup_image_preserve… |
| [python/sglang/multimodal_gen/test/unit/test_longlive2_pipeline_config.py :L7-L26](../../../../OSS/sglang/python/sglang/multimodal_gen/test/unit/test_longlive2_pipeline_config.py#L7-L26) | .py | defines: TestLongLive2AdjustNumFrames |
| [python/sglang/multimodal_gen/test/unit/test_task_type_config_args.py :L11-L35](../../../../OSS/sglang/python/sglang/multimodal_gen/test/unit/test_task_type_config_args.py#L11-L35) | .py | defines: MultiConfig, test_request_task_and_capabilities_are_not_pipeline_overrides, test_config_construction_preserves_nested_default_and_request_task, test_request_cannot_expand_legacy_ca… |
| [python/sglang/multimodal_gen/test/unit/test_torch_compile_inductor_config.py :L15-L39](../../../../OSS/sglang/python/sglang/multimodal_gen/test/unit/test_torch_compile_inductor_config.py#L15-L39) | .py | doc: Per-model inductor overrides, and what they must switch off alongside. defines: TestApplyInductorConfig |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
