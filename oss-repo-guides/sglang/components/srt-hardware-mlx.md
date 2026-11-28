# Hardware backend: mlx

**Scope:** python/sglang/srt/hardware_backend/mlx · **Tracked files:** 22 · **Revision:** 0d311f2508d8

Platform adapters implement shared worker, attention, memory, and kernel contracts. Trace capability detection through backend selection and a device-specific test.

## How the files collaborate

Use the path and declaration cues below to locate this group’s entrypoint, contract, implementation, configuration/build inputs and nearest tests. Read these linked files in that order, then use repository-wide search to find call sites and consumers; preserve the state and error boundary described above.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 22 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [python/sglang/srt/hardware_backend/mlx/aot.py :L16-L40](../../../../OSS/sglang/python/sglang/srt/hardware_backend/mlx/aot.py#L16-L40) | .py | doc: AOT kernel selection and decode-context helpers for the MLX backend. defines: _load_metal_rope_pool_fused, MlxAOTRoPEKernel, MlxAOTKernelBuildInputs, MlxAOTKernelSpec, MlxAOTKernelSet,… |
| [python/sglang/srt/hardware_backend/mlx/fx_lowering.py :L31-L55](../../../../OSS/sglang/python/sglang/srt/hardware_backend/mlx/fx_lowering.py#L31-L55) | .py | doc: Architecture-independent FX planning for whole-forward MLX execution. defines: UnsupportedMlxFxGraphError, _torch_entry_point, MlxLowering, MlxFxNodePlan, MlxFxGraphPlan, MlxFxLowering… |
| [python/sglang/srt/hardware_backend/mlx/kv_cache/__init__.py :L1-L25](../../../../OSS/sglang/python/sglang/srt/hardware_backend/mlx/kv_cache/__init__.py#L1-L25) | .py | doc: Cache components for the MLX backend. |
| [python/sglang/srt/hardware_backend/mlx/kv_cache/attention_contract.py :L27-L51](../../../../OSS/sglang/python/sglang/srt/hardware_backend/mlx/kv_cache/attention_contract.py#L27-L51) | .py | doc: Attention helpers based on duck typing for the MLX backend. defines: first_present_attr, get_num_heads, get_num_kv_heads, get_head_dim, get_attention_scale, is_attention_module, langua… |
| [python/sglang/srt/hardware_backend/mlx/kv_cache/attention_kv_cache.py :L16-L40](../../../../OSS/sglang/python/sglang/srt/hardware_backend/mlx/kv_cache/attention_kv_cache.py#L16-L40) | .py | doc: Attention KV cache adapters for the MLX backend. defines: make_attention_mask, AttentionOffsetCache, ContiguousAttentionKVCache, WindowedAttentionKVCache, PoolBackedAttentionKVCache |
| [python/sglang/srt/hardware_backend/mlx/kv_cache/attention_kv_pool.py :L19-L43](../../../../OSS/sglang/python/sglang/srt/hardware_backend/mlx/kv_cache/attention_kv_pool.py#L19-L43) | .py | doc: Flat attention KV pool for the MLX backend. defines: MlxAttentionKVPool |
| [python/sglang/srt/hardware_backend/mlx/kv_cache/attention_wrapper.py :L33-L57](../../../../OSS/sglang/python/sglang/srt/hardware_backend/mlx/kv_cache/attention_wrapper.py#L33-L57) | .py | doc: Batched decode attention wrapper for MLX backend. defines: BatchedDecodeContext, set_context, get_context, clear_context, MLXAttentionWrapper |
| [python/sglang/srt/hardware_backend/mlx/kv_cache/auxiliary_state.py :L31-L55](../../../../OSS/sglang/python/sglang/srt/hardware_backend/mlx/kv_cache/auxiliary_state.py#L31-L55) | .py | doc: MLX auxiliary-state snapshots for unified radix cache. defines: _clone_tree, _arrays_in_tree, _CacheSnapshot, _snapshot_cache, _restore_cache, MlxAuxiliaryStatePool, MlxAuxiliaryStateS… |
| [python/sglang/srt/hardware_backend/mlx/kv_cache/layout.py :L10-L34](../../../../OSS/sglang/python/sglang/srt/hardware_backend/mlx/kv_cache/layout.py#L10-L34) | .py | doc: Model cache layout helpers for the MLX backend. defines: MlxModelCacheLayout |
| [python/sglang/srt/hardware_backend/mlx/kv_cache/model_patching.py :L20-L44](../../../../OSS/sglang/python/sglang/srt/hardware_backend/mlx/kv_cache/model_patching.py#L20-L44) | .py | doc: Model introspection and attention patching. defines: _find_attention_attr, find_attention_layers, patch_model_attention, get_num_layers |
| [python/sglang/srt/hardware_backend/mlx/model_runner.py :L87-L111](../../../../OSS/sglang/python/sglang/srt/hardware_backend/mlx/model_runner.py#L87-L111) | .py | doc: MLX model runner for Apple Silicon. defines: MlxPendingPrefill, MlxPendingExtend, MlxPendingDecode, MlxModelRunner |
| [python/sglang/srt/hardware_backend/mlx/model_runner_stub.py :L43-L67](../../../../OSS/sglang/python/sglang/srt/hardware_backend/mlx/model_runner_stub.py#L43-L67) | .py | doc: Lightweight ModelRunner stub for MLX on Apple Silicon. defines: _DummyKVCache, _DummyModel, MlxModelRunnerStub |
| [python/sglang/srt/hardware_backend/mlx/models/muse_glimmer_mlx.py :L166-L190](../../../../OSS/sglang/python/sglang/srt/hardware_backend/mlx/models/muse_glimmer_mlx.py#L166-L190) | .py | doc: Muse Glimmer (dense, text-only) for mlx-lm. defines: flatten_rc_config, ModelArgs, ScalelessRMSNorm, NoPE, MuseGlimmerAttention, MuseGlimmerMLP, MuseGlimmerDecoderLayer, MuseGlimmerMod… |
| [python/sglang/srt/hardware_backend/mlx/moe/__init__.py](../../../../OSS/sglang/python/sglang/srt/hardware_backend/mlx/moe/__init__.py) | .py | Python implementation/support module; follow imports and callers. |
| [python/sglang/srt/hardware_backend/mlx/moe/fused_swiglu.py :L210-L234](../../../../OSS/sglang/python/sglang/srt/hardware_backend/mlx/moe/fused_swiglu.py#L210-L234) | .py | doc: Path B fusion for SwitchGLU: gate gather_qmv with silu(gate) * x_up epilogue. defines: _get_kernel, fused_gate_qmv_silu_mul, _aot_warm_kernel, can_fuse, _fused_gate_or_fallback, FusedS… |
| [python/sglang/srt/hardware_backend/mlx/parent_watchdog.py :L16-L40](../../../../OSS/sglang/python/sglang/srt/hardware_backend/mlx/parent_watchdog.py#L16-L40) | .py | doc: Parent-death watchdog for MLX workers on Apple Silicon. defines: start_parent_death_watcher |
| [python/sglang/srt/hardware_backend/mlx/profiler.py :L22-L46](../../../../OSS/sglang/python/sglang/srt/hardware_backend/mlx/profiler.py#L22-L46) | .py | defines: MetalCaptureProfiler, _capture_error, MetalTorchProfiler, apply_metal_profiler_patches, _get_activities, _replace_activities, _has_cuda_activity, _is_cuda_activity … |
| [python/sglang/srt/hardware_backend/mlx/remote_code_gate.py :L38-L62](../../../../OSS/sglang/python/sglang/srt/hardware_backend/mlx/remote_code_gate.py#L38-L62) | .py | doc: Pre-execution gate for checkpoint-shipped model code on the MLX backend. defines: RemoteCodeGateError, resolve_model_directory, ensure_remote_code_allowed |
| [python/sglang/srt/hardware_backend/mlx/runtime.py :L14-L38](../../../../OSS/sglang/python/sglang/srt/hardware_backend/mlx/runtime.py#L14-L38) | .py | doc: Runtime gate for the opt-in MLX backend on Apple silicon. defines: _is_stable_series, _is_stable_at_least, _validate_runtime, use_mlx |
| [python/sglang/srt/hardware_backend/mlx/sampling.py :L52-L76](../../../../OSS/sglang/python/sglang/srt/hardware_backend/mlx/sampling.py#L52-L76) | .py | doc: MLX-native in-graph sampling for the MLX backend. defines: MlxSamplingParams, MlxLogprobSpec, MlxLazyLogprobs, MlxStepLogprobs, lazy_logprob_arrays, all_greedy, sanitize_logits, scale_… |
| [python/sglang/srt/hardware_backend/mlx/scheduler_mixin.py :L38-L62](../../../../OSS/sglang/python/sglang/srt/hardware_backend/mlx/scheduler_mixin.py#L38-L62) | .py | doc: MLX overlap scheduling mixin for the SGLang scheduler. defines: MlxPendingJob, SchedulerMlxOverlapMixin |
| [python/sglang/srt/hardware_backend/mlx/tp_worker.py :L50-L74](../../../../OSS/sglang/python/sglang/srt/hardware_backend/mlx/tp_worker.py#L50-L74) | .py | doc: MLX-specific TpModelWorker subclass for Apple Silicon. defines: MlxLaunch, MlxTpModelWorker |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
