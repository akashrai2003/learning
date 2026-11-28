# Registered tests: unit/multimodal gen

**Scope:** test/registered/unit/multimodal_gen · **Tracked files:** 7 · **Revision:** 0d311f2508d8

CI-registered behavior with hardware, model, stage and runtime-cost metadata. Read registration constants, fixtures, suite inclusion and source contract together.

## How the files collaborate

Tests define the observable boundary for their named subsystem. Start with registration metadata/fixtures and the assertion, then find the implementation under test; note skips, required accelerator, model assets, marks and cleanup. A passing test only covers the shapes, modes and platform it actually executes.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 7 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [test/registered/unit/multimodal_gen/test_flux3_swiglu_fp8.py :L19-L43](../../../../OSS/sglang/test/registered/unit/multimodal_gen/test_flux3_swiglu_fp8.py#L19-L43) | .py | doc: FLUX3 packed MLP inputs must preserve SwiGLU rounding through FP8 GEMM. defines: TestFlux3SwiGLUFp8 |
| [test/registered/unit/multimodal_gen/test_hunyuan3d_gpu_grid.py :L20-L44](../../../../OSS/sglang/test/registered/unit/multimodal_gen/test_hunyuan3d_gpu_grid.py#L20-L44) | .py | defines: TestHunyuan3DGPUGrid |
| [test/registered/unit/multimodal_gen/test_image_preprocessing.py :L41-L65](../../../../OSS/sglang/test/registered/unit/multimodal_gen/test_image_preprocessing.py#L41-L65) | .py | doc: Guard input rounding, crop geometry and strides across CPU/CUDA preprocessing. defines: TestImagePreprocessing, _StopEncoding, _RecordingVAE, _edit_batch, _vae_encoder_input |
| [test/registered/unit/multimodal_gen/test_lora_merge_cache_key.py :L17-L41](../../../../OSS/sglang/test/registered/unit/multimodal_gen/test_lora_merge_cache_key.py#L17-L41) | .py | doc: CPU regressions for persistent diffusion LoRA cache invalidation. defines: merge_cache_module, test_same_size_adapter_update_does_not_reuse_merged_weights |
| [test/registered/unit/multimodal_gen/test_minimax_h3_step_contract.py :L51-L75](../../../../OSS/sglang/test/registered/unit/multimodal_gen/test_minimax_h3_step_contract.py#L51-L75) | .py | defines: global_server_args, admission, _request, test_admission_schedule_loop_and_workload_agree, test_online_adaln_admission_capacity_boundary, test_distilled_models_keep_their_trained_gr… |
| [test/registered/unit/multimodal_gen/test_modelopt_fp8_scaled_mm.py :L28-L52](../../../../OSS/sglang/test/registered/unit/multimodal_gen/test_modelopt_fp8_scaled_mm.py#L28-L52) | .py | defines: _modelopt_fp8_supported, _calc_diff, _dequantize_fp8_input, _dequantize_fp8_weight, _build_layer, test_checkpoint_processing, test_shape_correctness |
| [test/registered/unit/multimodal_gen/test_sm120_bf16_linear_dispatch.py :L36-L60](../../../../OSS/sglang/test/registered/unit/multimodal_gen/test_sm120_bf16_linear_dispatch.py#L36-L60) | .py | doc: Diffusion Linear routing, exact-quality fallback and cold/hot graph behavior. defines: TestSm120Bf16Linear |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
