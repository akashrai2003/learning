# Diffusion runtime: entrypoints/action

**Scope:** python/sglang/multimodal_gen/runtime/entrypoints/action · **Tracked files:** 6 · **Revision:** 0d311f2508d8

Launcher, loader, pipeline, stages and model components collaborate through runtime contracts. Follow a request from config/model selection through stages to output, including residency/offload and output materialization.

## How the files collaborate

The diffusion request selects a model/config, constructs components and stage executors, runs preprocessing/denoising/decoding stages, and materializes output. Follow component residency and device/stream transitions as well as stage contracts; check how cancellation, offload and model-specific pipelines alter the generic path.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 6 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [python/sglang/multimodal_gen/runtime/entrypoints/action/__init__.py :L1-L1](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/entrypoints/action/__init__.py#L1-L1) | .py | Python implementation/support module; follow imports and callers. |
| [python/sglang/multimodal_gen/runtime/entrypoints/action/api.py :L60-L84](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/entrypoints/action/api.py#L60-L84) | .py | defines: _wants_msgpack, _response_format, _prefer_numpy_output, _parse_form_value, _parse_extra_params, _is_form_upload, _is_probably_video_upload, _save_action_upload … |
| [python/sglang/multimodal_gen/runtime/entrypoints/action/cosmos3.py :L16-L40](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/entrypoints/action/cosmos3.py#L16-L40) | .py | doc: Cosmos3 adapter for the generic action endpoint. defines: cosmos3_action_metadata, _images_from_observation, _action_prompt, build_cosmos3_action_sampling_params |
| [python/sglang/multimodal_gen/runtime/entrypoints/action/openpi.py :L17-L29](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/entrypoints/action/openpi.py#L17-L29) | .py | defines: _prefer_numpy_output, openpi_policy_ws |
| [python/sglang/multimodal_gen/runtime/entrypoints/action/protocol.py :L30-L54](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/entrypoints/action/protocol.py#L30-L54) | .py | defines: pack_numpy_payload, unpack_numpy_payload, pack_msgpack, unpack_msgpack, _decode_b64_image, _decode_tensor_payload, _uint8_pixels, _pixel_list_to_array … |
| [python/sglang/multimodal_gen/runtime/entrypoints/action/ws_utils.py :L21-L45](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/entrypoints/action/ws_utils.py#L21-L45) | .py | defines: run_action_msgpack_ws |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
