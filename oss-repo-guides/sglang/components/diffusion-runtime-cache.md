# Diffusion runtime: cache

**Scope:** python/sglang/multimodal_gen/runtime/cache · **Tracked files:** 5 · **Revision:** 0d311f2508d8

Launcher, loader, pipeline, stages and model components collaborate through runtime contracts. Follow a request from config/model selection through stages to output, including residency/offload and output materialization.

## How the files collaborate

The diffusion request selects a model/config, constructs components and stage executors, runs preprocessing/denoising/decoding stages, and materializes output. Follow component residency and device/stream transitions as well as stage contracts; check how cancellation, offload and model-specific pipelines alter the generic path.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 5 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [python/sglang/multimodal_gen/runtime/cache/__init__.py :L1-L25](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/cache/__init__.py#L1-L25) | .py | doc: Cache acceleration module for SGLang-diffusion |
| [python/sglang/multimodal_gen/runtime/cache/cache_dit_integration.py :L62-L86](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/cache/cache_dit_integration.py#L62-L86) | .py | doc: cache-dit integration module for SGLang DiT pipelines. defines: disable_cache_on_transformer, _patch_cache_dit_similarity, _build_parallelism_config, _mark_transformer_parallelized, ge… |
| [python/sglang/multimodal_gen/runtime/cache/conditioning.py :L48-L72](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/cache/conditioning.py#L48-L72) | .py | doc: Exact conditioning reuse within grouped stages and across requests. defines: invalidate_conditioning_caches, conditioning_weights_epoch, register_conditioning_container, Uncacheable, c… |
| [python/sglang/multimodal_gen/runtime/cache/spectrum.py :L26-L50](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/cache/spectrum.py#L26-L50) | .py | doc: Spectrum: Adaptive Spectral Feature Forecasting for diffusion sampling acceleration. defines: _flatten, _unflatten, _is_missing_linalg_backend_error, _cholesky_lower, _cholesky_solve_l… |
| [python/sglang/multimodal_gen/runtime/cache/teacache.py :L31-L55](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/cache/teacache.py#L31-L55) | .py | doc: TeaCache: Temporal similarity-based caching for diffusion models. defines: TeaCacheContext, TeaCacheMixin |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
