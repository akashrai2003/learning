# Diffusion runtime: models/upsampler

**Scope:** python/sglang/multimodal_gen/runtime/models/upsampler · **Tracked files:** 3 · **Revision:** 0d311f2508d8

Launcher, loader, pipeline, stages and model components collaborate through runtime contracts. Follow a request from config/model selection through stages to output, including residency/offload and output materialization.

## How the files collaborate

The diffusion request selects a model/config, constructs components and stage executors, runs preprocessing/denoising/decoding stages, and materializes output. Follow component residency and device/stream transitions as well as stage contracts; check how cancellation, offload and model-specific pipelines alter the generic path.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 3 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [python/sglang/multimodal_gen/runtime/models/upsampler/__init__.py :L1-L5](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/models/upsampler/__init__.py#L1-L5) | .py | Python implementation/support module; follow imports and callers. |
| [python/sglang/multimodal_gen/runtime/models/upsampler/kandinsky6_sr_latent_upscaler.py :L27-L51](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/models/upsampler/kandinsky6_sr_latent_upscaler.py#L27-L51) | .py | doc: Kandinsky 6 SR x2/x4 upsampler bank for scaled [B, C, T, H, W] KVAE latents. defines: ReplicateTimeConv3d, RMSNorm, ModulatedRMSNorm, ResidualBlock, X2Finisher, PXSUpsample, _stem, Kan… |
| [python/sglang/multimodal_gen/runtime/models/upsampler/latent_upsampler.py :L17-L41](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/models/upsampler/latent_upsampler.py#L17-L41) | .py | defines: BlurDownsample, PixelShuffleND, ResBlock, _rational_for_scale, SpatialRationalResampler, LatentUpsampler |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
