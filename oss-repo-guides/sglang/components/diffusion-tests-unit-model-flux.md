# Diffusion tests: unit/model-flux

**Scope:** python/sglang/multimodal_gen/test/unit/model-flux · **Tracked files:** 9 · **Revision:** 0d311f2508d8

Diffusion tests state runtime, API and model-family behavior; pair fixtures/assertions with the runtime contract and record device/model prerequisites.

## How the files collaborate

Tests define the observable boundary for their named subsystem. Start with registration metadata/fixtures and the assertion, then find the implementation under test; note skips, required accelerator, model assets, marks and cleanup. A passing test only covers the shapes, modes and platform it actually executes.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 9 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [python/sglang/multimodal_gen/test/unit/test_flux2_fp8_norm_quant_gate.py :L16-L40](../../../../OSS/sglang/python/sglang/multimodal_gen/test/unit/test_flux2_fp8_norm_quant_gate.py#L16-L40) | .py | doc: Unit tests for FLUX.2 ModelOpt FP8 norm+quant activation gates. defines: _double_block, TestFlux2Fp8NormQuantGate |
| [python/sglang/multimodal_gen/test/unit/test_flux3_action.py :L74-L98](../../../../OSS/sglang/python/sglang/multimodal_gen/test/unit/test_flux3_action.py#L74-L98) | .py | defines: _droid_config, _write_package, test_policy_config_adopts_droid_recipe, test_policy_config_rejects_unsupported_profiles, _parallel_args, test_multi_gpu_layouts_are_tp_times_sp_times… |
| [python/sglang/multimodal_gen/test/unit/test_flux3_image_dit.py :L70-L94](../../../../OSS/sglang/python/sglang/multimodal_gen/test/unit/test_flux3_image_dit.py#L70-L94) | .py | doc: Tests for the FLUX.3 image DiT (``Flux3ImageDiT``). defines: _tiny_native_dit, _sample, _pack, test_native_module_tree_matches_the_image_checkpoint, test_attention_backend_failure_is_n… |
| [python/sglang/multimodal_gen/test/unit/test_flux3_image_dit_quant.py :L65-L89](../../../../OSS/sglang/python/sglang/multimodal_gen/test/unit/test_flux3_image_dit_quant.py#L65-L89) | .py | doc: CPU-safe FLUX.3 tests for the rowwise-FP8 and ModelOpt NVFP4 DiT paths. defines: _bfl_checkpoint, _fp8r_checkpoint, TestBflCheckpointContract, _tiny_fp8_config, _tiny_nvfp4_config, _fl… |
| [python/sglang/multimodal_gen/test/unit/test_flux3_image_served.py :L47-L71](../../../../OSS/sglang/python/sglang/multimodal_gen/test/unit/test_flux3_image_served.py#L47-L71) | .py | doc: GPU-free package and registration tests for FLUX.3 Image Klein. defines: _config_dict, _write_dit, _write_package, _write_variant, TestFlux3ServedRegistration, TestFlux3ServedOutput, T… |
| [python/sglang/multimodal_gen/test/unit/test_flux3_image_stages.py :L41-L65](../../../../OSS/sglang/python/sglang/multimodal_gen/test/unit/test_flux3_image_stages.py#L41-L65) | .py | defines: _pack, _text_mean_velocity, _sequential_cfg_worker, TestFlux3PackedConditioning, TestFlux3PackedSampler, _CountingTextEncoder, TestFlux3TextConditioningCache, TestFlux3ExactVaeConv… |
| [python/sglang/multimodal_gen/test/unit/test_flux3_image_vae.py :L34-L58](../../../../OSS/sglang/python/sglang/multimodal_gen/test/unit/test_flux3_image_vae.py#L34-L58) | .py | doc: Tests for the FLUX.3 image VAE (:class:`Flux3ImageVAE`): fused GroupNorm+SiLU defines: _meta_vae, TestFlux3ImageVAE |
| [python/sglang/multimodal_gen/test/unit/test_flux3_prims_ts_config.py :L18-L42](../../../../OSS/sglang/python/sglang/multimodal_gen/test/unit/test_flux3_prims_ts_config.py#L18-L42) | .py | doc: CPU-safe tests for the FLUX.3 PrimsTS tactic table and its TMEM overlap upgrade. defines: _tuned, _table_keys, TestFlux3PrimsTsTmemOverlap |
| [python/sglang/multimodal_gen/test/unit/test_flux_true_cfg_scale.py :L10-L27](../../../../OSS/sglang/python/sglang/multimodal_gen/test/unit/test_flux_true_cfg_scale.py#L10-L27) | .py | defines: TestFluxTrueCFGScale |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
