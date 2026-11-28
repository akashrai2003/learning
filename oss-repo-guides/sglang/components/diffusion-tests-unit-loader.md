# Diffusion tests: unit/loader

**Scope:** python/sglang/multimodal_gen/test/unit/loader · **Tracked files:** 4 · **Revision:** 0d311f2508d8

Diffusion tests state runtime, API and model-family behavior; pair fixtures/assertions with the runtime contract and record device/model prerequisites.

## How the files collaborate

Tests define the observable boundary for their named subsystem. Start with registration metadata/fixtures and the assertion, then find the implementation under test; note skips, required accelerator, model assets, marks and cleanup. A passing test only covers the shapes, modes and platform it actually executes.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 4 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [python/sglang/multimodal_gen/test/unit/test_plain_state_dict_loaders.py :L116-L140](../../../../OSS/sglang/python/sglang/multimodal_gen/test/unit/test_plain_state_dict_loaders.py#L116-L140) | .py | defines: _write_checkpoint, test_real_components_restore_weights_and_exact_policy, test_diffusion_decoder_restores_optional_keyframe_tag, _DecoderOnly, _WeightNormModule, test_plain_compone… |
| [python/sglang/multimodal_gen/test/unit/test_transformer_loader_fallback.py :L15-L39](../../../../OSS/sglang/python/sglang/multimodal_gen/test/unit/test_transformer_loader_fallback.py#L15-L39) | .py | defines: TestTransformerLoaderFallbackAdmission |
| [python/sglang/multimodal_gen/test/unit/test_vae_loader.py :L62-L86](../../../../OSS/sglang/python/sglang/multimodal_gen/test/unit/test_vae_loader.py#L62-L86) | .py | defines: _FakeServerArgs, TestCustomVAETrust, TestDeploymentBytesRoot, TestKeepCheckpointMapped, TestMatchCheckpointDtypes, TestPlainWeightNormCheckpoint, TestDirectGPUVAEState, TestVAELoad… |
| [python/sglang/multimodal_gen/test/unit/test_vae_loader_decode_dtype.py :L19-L43](../../../../OSS/sglang/python/sglang/multimodal_gen/test/unit/test_vae_loader_decode_dtype.py#L19-L43) | .py | doc: The loader rounds VAE decoder weights to the decode dtype it will compute in. defines: _RecordingVAE, _server_args, _amp_supported, test_the_decoder_is_rounded_to_the_decode_dtype_at_l… |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
