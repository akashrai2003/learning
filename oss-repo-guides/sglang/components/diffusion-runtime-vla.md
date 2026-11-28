# Diffusion runtime: vla

**Scope:** python/sglang/multimodal_gen/runtime/vla · **Tracked files:** 13 · **Revision:** 0d311f2508d8

Launcher, loader, pipeline, stages and model components collaborate through runtime contracts. Follow a request from config/model selection through stages to output, including residency/offload and output materialization.

## How the files collaborate

The diffusion request selects a model/config, constructs components and stage executors, runs preprocessing/denoising/decoding stages, and materializes output. Follow component residency and device/stream transitions as well as stage contracts; check how cancellation, offload and model-specific pipelines alter the generic path.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 13 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [python/sglang/multimodal_gen/runtime/vla/__init__.py :L1-L3](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/vla/__init__.py#L1-L3) | .py | doc: Shared VLA runtime contracts and execution infrastructure. |
| [python/sglang/multimodal_gen/runtime/vla/cuda_graph.py :L28-L52](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/vla/cuda_graph.py#L28-L52) | .py | defines: VLAPrefixGraphSignature, _CapturedPrefixGraph, VLADenoiseGraphSignature, _CapturedDenoiseGraph, VLAGraphCacheInfo, _BoundedCaptureCache, _clone_past_key_values, _copy_past_key_valu… |
| [python/sglang/multimodal_gen/runtime/vla/observation.py :L14-L38](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/vla/observation.py#L14-L38) | .py | defines: VLAObservationBatch, tensor_fingerprint, collate_vla_observation_batches |
| [python/sglang/multimodal_gen/runtime/vla/parallel.py :L23-L47](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/vla/parallel.py#L23-L47) | .py | defines: VLASplitGroup, get_vla_split_group, broadcast_tensor_from_rank, broadcast_prefix_context |
| [python/sglang/multimodal_gen/runtime/vla/pi05_quantization.py :L30-L54](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/vla/pi05_quantization.py#L30-L54) | .py | doc: Pi0.5's fused, per-tensor ModelOpt FP8 checkpoint contract. defines: _is_selected_projection, _wrap_tuple_output, Pi05Fp8Linear, _validate_components, get_projection_names, validate_qu… |
| [python/sglang/multimodal_gen/runtime/vla/pi05_segment.py :L24-L48](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/vla/pi05_segment.py#L24-L48) | .py | doc: Request-local Euler state for opt-in pi0.5 completion-boundary execution. defines: Pi05FlowState, prefix_compatibility_key, collate_prefixes, advance_pi05_segment |
| [python/sglang/multimodal_gen/runtime/vla/praxis_bimanual.py :L68-L92](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/vla/praxis_bimanual.py#L68-L92) | .py | doc: Praxis-1 bimanual (YAM) rig: three-view canvas, two-arm poses, proprio, command decoding and the session state. defines: pose_keys, grip_keys, canvas_size, q99_dims, _pick, StackMismat… |
| [python/sglang/multimodal_gen/runtime/vla/praxis_geometry.py :L23-L47](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/vla/praxis_geometry.py#L23-L47) | .py | doc: Praxis-1 chunk geometry, rotations, normalization and the observed context stream. defines: latent_frames, contiguous_chunk_geometry, quat_wxyz_to_matrix, unit_quat_wxyz_to_matrix, rot… |
| [python/sglang/multimodal_gen/runtime/vla/praxis_policy.py :L43-L67](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/vla/praxis_policy.py#L43-L67) | .py | doc: Praxis-1 policy: the transformer, the autoencoder and the text encoder behind one episode of calls. defines: PolicyLayout, StepResult, _to_device, PraxisPolicy, PraxisEpisode |
| [python/sglang/multimodal_gen/runtime/vla/praxis_rig.py :L58-L82](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/vla/praxis_rig.py#L58-L82) | .py | doc: Praxis-1 single-arm rig: camera canvas, pose frames, proprio, command decoding and the session state. defines: RigFrame, _rows, control_mode_payload, canvas_size, q99_dims, _pick, extr… |
| [python/sglang/multimodal_gen/runtime/vla/praxis_sampler.py :L27-L51](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/vla/praxis_sampler.py#L27-L51) | .py | doc: Praxis-1 window-joint sampler: float64 time grid, seeded CPU noise, text guidance and the Euler loop. defines: SamplerSettings, window_time_grid, seeded_normal, guidance_combine, CfgPa… |
| [python/sglang/multimodal_gen/runtime/vla/prefix_cache.py :L16-L40](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/vla/prefix_cache.py#L16-L40) | .py | defines: PrefixContext, VLADensePrefixCache, slice_prefix_context, VLAPrefixCacheManager |
| [python/sglang/multimodal_gen/runtime/vla/prompt_bucketing.py :L11-L35](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/vla/prompt_bucketing.py#L11-L35) | .py | defines: effective_token_length, select_prompt_token_bucket, bucket_prompt_tokens |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
