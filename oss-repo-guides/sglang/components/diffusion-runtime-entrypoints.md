# Diffusion runtime: entrypoints

**Scope:** python/sglang/multimodal_gen/runtime/entrypoints · **Tracked files:** 5 · **Revision:** 0d311f2508d8

Launcher, loader, pipeline, stages and model components collaborate through runtime contracts. Follow a request from config/model selection through stages to output, including residency/offload and output materialization.

## How the files collaborate

The diffusion request selects a model/config, constructs components and stage executors, runs preprocessing/denoising/decoding stages, and materializes output. Follow component residency and device/stream transitions as well as stage contracts; check how cancellation, offload and model-specific pipelines alter the generic path.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 5 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [python/sglang/multimodal_gen/runtime/entrypoints/__init__.py :L1-L1](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/entrypoints/__init__.py#L1-L1) | .py | Python implementation/support module; follow imports and callers. |
| [python/sglang/multimodal_gen/runtime/entrypoints/control_requests.py :L18-L42](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/entrypoints/control_requests.py#L18-L42) | .py | doc: Control-request protocol between the HTTP process and scheduler workers. defines: SetLoraReq, MergeLoraWeightsReq, UnmergeLoraWeightsReq, ListLorasReq, ShutdownReq, ReleaseRealtimeSess… |
| [python/sglang/multimodal_gen/runtime/entrypoints/diffusion_generator.py :L69-L93](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/entrypoints/diffusion_generator.py#L69-L93) | .py | doc: DiffGenerator module for sglang-diffusion. defines: _replace_sampling_params_for_prompt, DiffGenerator |
| [python/sglang/multimodal_gen/runtime/entrypoints/http_server.py :L108-L132](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/entrypoints/http_server.py#L108-L132) | .py | defines: _wait_until_http_live, _run_server_warmup_after_http_live, build_route_request_models, lifespan, liveness, _backend_failure, _monitor_backend, health … |
| [python/sglang/multimodal_gen/runtime/entrypoints/utils.py :L52-L76](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/entrypoints/utils.py#L52-L76) | .py | doc: Shared entrypoint helpers: build a Req from SamplingParams and materialize/save generated images, videos and actions. defines: _CudaMemfdVideoBuffer, _acquire_cuda_video_buffer, _close… |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
