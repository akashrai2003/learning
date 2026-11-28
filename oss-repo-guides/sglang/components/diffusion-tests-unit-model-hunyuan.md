# Diffusion tests: unit/model-hunyuan

**Scope:** python/sglang/multimodal_gen/test/unit/model-hunyuan · **Tracked files:** 8 · **Revision:** 0d311f2508d8

Diffusion tests state runtime, API and model-family behavior; pair fixtures/assertions with the runtime contract and record device/model prerequisites.

## How the files collaborate

Tests define the observable boundary for their named subsystem. Start with registration metadata/fixtures and the assertion, then find the implementation under test; note skips, required accelerator, model assets, marks and cleanup. A passing test only covers the shapes, modes and platform it actually executes.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 8 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [python/sglang/multimodal_gen/test/unit/test_hunyuan3d_native_texture_models.py :L43-L67](../../../../OSS/sglang/python/sglang/multimodal_gen/test/unit/test_hunyuan3d_native_texture_models.py#L43-L67) | .py | defines: _reference_qem_vertex_quadrics, _unet_config, TestNativeStableDiffusionUNet, TestNativeStableDiffusionVAE, TestHunyuan3DWarmupOutput, TestHunyuan3DComponentResidency, TestHunyuan3D… |
| [python/sglang/multimodal_gen/test/unit/test_hunyuan_config.py :L9-L22](../../../../OSS/sglang/python/sglang/multimodal_gen/test/unit/test_hunyuan_config.py#L9-L22) | .py | defines: test_hunyuan_configs_default_to_parallel_tiled_vae_decode, test_hunyuan_parallel_decode_mode_can_be_overridden |
| [python/sglang/multimodal_gen/test/unit/test_hunyuan_image3_attn_backend.py :L14-L38](../../../../OSS/sglang/python/sglang/multimodal_gen/test/unit/test_hunyuan_image3_attn_backend.py#L14-L38) | .py | doc: FA3 segment gating must honor a transformer.self override over broader backends. defines: _args, TestResolveSelfAttnBackend |
| [python/sglang/multimodal_gen/test/unit/test_hunyuan_image3_masked_sdpa.py :L17-L33](../../../../OSS/sglang/python/sglang/multimodal_gen/test/unit/test_hunyuan_image3_masked_sdpa.py#L17-L33) | .py | doc: bs == 1 masked SDPA output must be viewable as [tokens, heads * dim]. defines: TestMaskedSdpaContiguous |
| [python/sglang/multimodal_gen/test/unit/test_hunyuan_image3_resolution.py :L31-L55](../../../../OSS/sglang/python/sglang/multimodal_gen/test/unit/test_hunyuan_image3_resolution.py#L31-L55) | .py | doc: Resolution-contract tests for HunyuanImage-3 image generation and editing. defines: test_edit_without_explicit_size_follows_reference_aspect_ratio, test_explicit_size_is_not_pre_aligne… |
| [python/sglang/multimodal_gen/test/unit/test_hunyuan_image3_rope_pairing.py :L19-L43](../../../../OSS/sglang/python/sglang/multimodal_gen/test/unit/test_hunyuan_image3_rope_pairing.py#L19-L43) | .py | doc: Unit tests for HunyuanImage-3 RoPE image-info span/shape pairing. defines: _tokenizer_output, _joint_section, TestHunyuanImage3RoPEPairing |
| [python/sglang/multimodal_gen/test/unit/test_hunyuan_image3_tp_broadcast.py :L26-L50](../../../../OSS/sglang/python/sglang/multimodal_gen/test/unit/test_hunyuan_image3_tp_broadcast.py#L26-L50) | .py | doc: HunyuanImage-3 denoising: tensor-parallel input broadcasts, per-step host defines: _FakeTensor, _FakeTPGroup, TestHunyuanImage3TPBroadcast, TestHunyuanImage3DenoiseStep, TestHunyuanIma… |
| [python/sglang/multimodal_gen/test/unit/test_hunyuan_vae_frame_attention.py :L31-L55](../../../../OSS/sglang/python/sglang/multimodal_gen/test/unit/test_hunyuan_vae_frame_attention.py#L31-L55) | .py | defines: test_frame_attention_matches_dense_causal_mask, test_bf16_frame_attention_matches_dense_with_same_math_backend, test_spatial_attention_avoids_dense_mask_and_preserves_height_shards… |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
