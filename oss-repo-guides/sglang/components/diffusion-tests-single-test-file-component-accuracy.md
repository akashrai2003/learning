# Diffusion tests: single test file/component accuracy

**Scope:** python/sglang/multimodal_gen/test/single_test_file/component_accuracy · **Tracked files:** 9 · **Revision:** 0d311f2508d8

Diffusion tests state runtime, API and model-family behavior; pair fixtures/assertions with the runtime contract and record device/model prerequisites.

## How the files collaborate

Tests define the observable boundary for their named subsystem. Start with registration metadata/fixtures and the assertion, then find the implementation under test; note skips, required accelerator, model assets, marks and cleanup. A passing test only covers the shapes, modes and platform it actually executes.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 9 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [python/sglang/multimodal_gen/test/single_test_file/component_accuracy/__init__.py :L1-L1](../../../../OSS/sglang/python/sglang/multimodal_gen/test/single_test_file/component_accuracy/__init__.py#L1-L1) | .py | doc: Component accuracy test helpers and suites. |
| [python/sglang/multimodal_gen/test/single_test_file/component_accuracy/config.py :L10-L34](../../../../OSS/sglang/python/sglang/multimodal_gen/test/single_test_file/component_accuracy/config.py#L10-L34) | .py | defines: ComponentType, ComponentSkip, get_threshold, get_skip_reason, should_skip_component |
| [python/sglang/multimodal_gen/test/single_test_file/component_accuracy/engine.py :L88-L112](../../../../OSS/sglang/python/sglang/multimodal_gen/test/single_test_file/component_accuracy/engine.py#L88-L112) | .py | defines: _temporary_vae_channels_last_3d, Conv3dLayoutStats, _record_conv3d_layouts, ComponentSpec, _load_sglang_component, _load_wan_reference_vae, _load_reference_component_from_local_saf… |
| [python/sglang/multimodal_gen/test/single_test_file/component_accuracy/hooks.py :L46-L70](../../../../OSS/sglang/python/sglang/multimodal_gen/test/single_test_file/component_accuracy/hooks.py#L46-L70) | .py | defines: TransformerHookCompat, _resolve_transformer_hook_compat, HookCall, NativeHookProfile, _DeterministicRNG, _resolve_nested_attr, _read_config_value, _forward_parameter_names … |
| [python/sglang/multimodal_gen/test/single_test_file/component_accuracy/suite.py :L19-L43](../../../../OSS/sglang/python/sglang/multimodal_gen/test/single_test_file/component_accuracy/suite.py#L19-L43) | .py | defines: _skip_component_if_needed, ComponentAccuracySuite, VAEChannelsLast3DParitySuite |
| [python/sglang/multimodal_gen/test/single_test_file/component_accuracy/test_component_accuracy_1_gpu.py :L17-L25](../../../../OSS/sglang/python/sglang/multimodal_gen/test/single_test_file/component_accuracy/test_component_accuracy_1_gpu.py#L17-L25) | .py | defines: TestComponentAccuracy1GPU, TestVAEChannelsLast3DParity1GPU |
| [python/sglang/multimodal_gen/test/single_test_file/component_accuracy/test_component_accuracy_2_gpu.py :L17-L25](../../../../OSS/sglang/python/sglang/multimodal_gen/test/single_test_file/component_accuracy/test_component_accuracy_2_gpu.py#L17-L25) | .py | defines: TestComponentAccuracy2GPU, TestVAEChannelsLast3DParity2GPU |
| [python/sglang/multimodal_gen/test/single_test_file/component_accuracy/testcase_configs.py :L20-L44](../../../../OSS/sglang/python/sglang/multimodal_gen/test/single_test_file/component_accuracy/testcase_configs.py#L20-L44) | .py | defines: _component_accuracy_key, _select_accuracy_cases, get_component_duplicate_skip_reason |
| [python/sglang/multimodal_gen/test/single_test_file/component_accuracy/utils.py :L68-L92](../../../../OSS/sglang/python/sglang/multimodal_gen/test/single_test_file/component_accuracy/utils.py#L68-L92) | .py | defines: ComponentSelection, ParameterShardContext, seed_and_broadcast, read_json_file, has_component_files, list_safetensor_files, is_text_encoder_config, _resolve_component_subfolder … |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
