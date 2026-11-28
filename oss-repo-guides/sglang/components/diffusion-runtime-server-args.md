# Diffusion runtime: server args

**Scope:** python/sglang/multimodal_gen/runtime/server_args · **Tracked files:** 4 · **Revision:** 0d311f2508d8

Launcher, loader, pipeline, stages and model components collaborate through runtime contracts. Follow a request from config/model selection through stages to output, including residency/offload and output materialization.

## How the files collaborate

The diffusion request selects a model/config, constructs components and stage executors, runs preprocessing/denoising/decoding stages, and materializes output. Follow component residency and device/stream transitions as well as stage contracts; check how cancellation, offload and model-specific pipelines alter the generic path.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 4 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [python/sglang/multimodal_gen/runtime/server_args/__init__.py :L41-L44](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/server_args/__init__.py#L41-L44) | .py | defines: __getattr__ |
| [python/sglang/multimodal_gen/runtime/server_args/auto_tune.py :L52-L76](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/server_args/auto_tune.py#L52-L76) | .py | doc: ServerArgsAutoTuner tunes the ServerArgs based on the desired performance mode defines: _uses_svdquant, auto_residency_args_skip_reason, apply_shared_pool_cpu_allocator_defaults, Serve… |
| [python/sglang/multimodal_gen/runtime/server_args/disagg.py :L17-L41](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/server_args/disagg.py#L17-L41) | .py | doc: Disaggregated diffusion server argument helpers. defines: DisaggServerArgsMixin |
| [python/sglang/multimodal_gen/runtime/server_args/server_args.py :L119-L143](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/server_args/server_args.py#L119-L143) | .py | doc: The arguments of sglang-diffusion Inference. defines: _normalize_ltx2_two_stage_device_mode, is_ltx2_two_stage_pipeline_name, _infer_direct_constructor_explicit_arg_names, _normalize_c… |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
