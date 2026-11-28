# Registered tests: unit/hardware backend/mlx

**Scope:** test/registered/unit/hardware_backend/mlx · **Tracked files:** 21 · **Revision:** 0d311f2508d8

CI-registered behavior with hardware, model, stage and runtime-cost metadata. Read registration constants, fixtures, suite inclusion and source contract together.

## How the files collaborate

Tests define the observable boundary for their named subsystem. Start with registration metadata/fixtures and the assertion, then find the implementation under test; note skips, required accelerator, model assets, marks and cleanup. A passing test only covers the shapes, modes and platform it actually executes.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 21 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [test/registered/unit/hardware_backend/mlx/test_attention_patching.py :L68-L92](../../../../OSS/sglang/test/registered/unit/hardware_backend/mlx/test_attention_patching.py#L68-L92) | .py | doc: Unit tests for MLX attention discovery and generic cache handling. defines: _set_runner_cache_layout, _set_runner_decode_context_defaults, _set_dummy_server_args_for_auxiliary_state_te… |
| [test/registered/unit/hardware_backend/mlx/test_attn_dp_request_capacity.py :L34-L58](../../../../OSS/sglang/test/registered/unit/hardware_backend/mlx/test_attn_dp_request_capacity.py#L34-L58) | .py | doc: Request-capacity accounting for pure DP and DP attention on MLX. defines: _arch, _stub_for_initialize, _initialize_stub, TestAttentionDpRequestCapacity |
| [test/registered/unit/hardware_backend/mlx/test_auxiliary_state_acquire.py :L32-L56](../../../../OSS/sglang/test/registered/unit/hardware_backend/mlx/test_auxiliary_state_acquire.py#L32-L56) | .py | doc: MLX hybrid admission through the shared acquire entry point. defines: _req, TestMlxAuxiliaryStateAcquire |
| [test/registered/unit/hardware_backend/mlx/test_decode_kv_release.py :L42-L66](../../../../OSS/sglang/test/registered/unit/hardware_backend/mlx/test_decode_kv_release.py#L42-L66) | .py | doc: Decode KV must never be written through req_to_token entries past defines: _runner, TestDecodeKvRelease |
| [test/registered/unit/hardware_backend/mlx/test_fused_swiglu.py :L37-L61](../../../../OSS/sglang/test/registered/unit/hardware_backend/mlx/test_fused_swiglu.py#L37-L61) | .py | doc: Eligibility tests for the Path B fused swiglu kernel. defines: _max_rel_diff, _quantized_switch_glu, test_can_fuse_excludes_learned_gate_bias, test_patch_falls_back_on_gate_bias, test_… |
| [test/registered/unit/hardware_backend/mlx/test_max_running_requests.py :L48-L72](../../../../OSS/sglang/test/registered/unit/hardware_backend/mlx/test_max_running_requests.py#L48-L72) | .py | doc: Regression: MlxModelRunnerStub must honor --max-running-requests instead of defines: _arch, _published, _resolve, _stub, _hybrid_stub_for_initialize, _fake_req, TestMlxMaxRunningReques… |
| [test/registered/unit/hardware_backend/mlx/test_metal_profiler.py :L35-L59](../../../../OSS/sglang/test/registered/unit/hardware_backend/mlx/test_metal_profiler.py#L35-L59) | .py | doc: Unit tests for MLX Metal profiling patch (hardware_backend/mlx/profiler.py). defines: TestApplyMetalProfilerPatches, TestMetalCaptureProfilerMLX, TestSchedulerProfilerManagerMPS |
| [test/registered/unit/hardware_backend/mlx/test_mlx_pool_dtype.py :L45-L69](../../../../OSS/sglang/test/registered/unit/hardware_backend/mlx/test_mlx_pool_dtype.py#L45-L69) | .py | doc: Unit tests for MLX attention-KV pool dtype inference. defines: _tiny_qwen2_model, _runner_for, TestPoolDtypeInference |
| [test/registered/unit/hardware_backend/mlx/test_mlx_quantization_override.py :L18-L42](../../../../OSS/sglang/test/registered/unit/hardware_backend/mlx/test_mlx_quantization_override.py#L18-L42) | .py | doc: Unit tests for ``MlxQuantizationConfig.override_quantization_method``. defines: TestMlxQuantizationOverride |
| [test/registered/unit/hardware_backend/mlx/test_mlx_reference_correctness.py :L76-L100](../../../../OSS/sglang/test/registered/unit/hardware_backend/mlx/test_mlx_reference_correctness.py#L76-L100) | .py | doc: Reference-equivalence correctness for the MLX MoE execution path. defines: _available_gb, TestMlxReferenceCorrectness |
| [test/registered/unit/hardware_backend/mlx/test_mlx_remote_code_gate.py :L38-L62](../../../../OSS/sglang/test/registered/unit/hardware_backend/mlx/test_mlx_remote_code_gate.py#L38-L62) | .py | doc: Unit tests for the MLX remote-code gate. defines: _make_checkpoint, TestEnsureRemoteCodeAllowed, TestModelRunnerGateWiring |
| [test/registered/unit/hardware_backend/mlx/test_mlx_runner_pool_contract.py :L49-L73](../../../../OSS/sglang/test/registered/unit/hardware_backend/mlx/test_mlx_runner_pool_contract.py#L49-L73) | .py | doc: Guard the MLX stub's ``ModelRunner`` overrides against drift. defines: TestMlxRunnerPoolContract |
| [test/registered/unit/hardware_backend/mlx/test_mlx_sampling.py :L36-L60](../../../../OSS/sglang/test/registered/unit/hardware_backend/mlx/test_mlx_sampling.py#L36-L60) | .py | doc: Unit tests for MLX in-graph sampling (hardware_backend/mlx/sampling.py). defines: _reference_murmur3, _params, TestMurmurHashPort, TestSampleTokens, TestSanitizeAndLogprobs, TestRunner… |
| [test/registered/unit/hardware_backend/mlx/test_muse_glimmer_mlx_model.py :L77-L101](../../../../OSS/sglang/test/registered/unit/hardware_backend/mlx/test_muse_glimmer_mlx_model.py#L77-L101) | .py | doc: Unit tests for the Muse Glimmer MLX model file's load path — no weights, no server. defines: _raw_weights, _rc_weights, TestFlattenRcConfig, TestModelArgsValidation, TestSanitize |
| [test/registered/unit/hardware_backend/mlx/test_quantization.py :L46-L70](../../../../OSS/sglang/test/registered/unit/hardware_backend/mlx/test_quantization.py#L46-L70) | .py | doc: Unit tests for MLX backend on-the-fly quantization. defines: TestMlxQuantization |
| [test/registered/unit/hardware_backend/mlx/test_runtime.py :L21-L45](../../../../OSS/sglang/test/registered/unit/hardware_backend/mlx/test_runtime.py#L21-L45) | .py | doc: Tests for the opt-in MLX runtime gate. defines: _fake_mlx, _has_supported_mlx, TestMlxRuntime |
| [test/registered/unit/hardware_backend/mlx/test_scheduler_mixin.py :L30-L54](../../../../OSS/sglang/test/registered/unit/hardware_backend/mlx/test_scheduler_mixin.py#L30-L54) | .py | doc: Unit tests for the MLX overlap scheduler mixin (hardware_backend/mlx/scheduler_mixin.py). defines: _use_real_launch_hook, TestMlxLaunchBookkeeping, _StopLoop, TestOverlapLoopStampsLaun… |
| [test/registered/unit/hardware_backend/mlx/test_sliding_window_attention.py :L68-L92](../../../../OSS/sglang/test/registered/unit/hardware_backend/mlx/test_sliding_window_attention.py#L68-L92) | .py | doc: Unit tests for MLX sliding-window attention support (gpt-oss style models). defines: _tiny_gpt_oss_model, TestGptOssAttentionContract, TestShimMakeMask, TestBatchedDecodeSlidingWindow,… |
| [test/registered/unit/hardware_backend/mlx/test_swa_radix_pool.py :L53-L77](../../../../OSS/sglang/test/registered/unit/hardware_backend/mlx/test_swa_radix_pool.py#L53-L77) | .py | doc: Unit tests for sliding-window layers on the MLX radix/pool KV path. defines: _tiny_gpt_oss_model, _stub_runner, TestSwaLayoutAndPoolContract, TestSwaRadixPath |
| [test/registered/unit/hardware_backend/mlx/test_tp_worker_routing.py :L57-L81](../../../../OSS/sglang/test/registered/unit/hardware_backend/mlx/test_tp_worker_routing.py#L57-L81) | .py | doc: Unit tests for MLX extend-batch request routing in ``MlxTpModelWorker``. defines: _FakeRunner, _FakeReq, _FakeBatch, TestMlxExtendRouting |
| [test/registered/unit/hardware_backend/mlx/test_windowed_kv_cache.py :L51-L75](../../../../OSS/sglang/test/registered/unit/hardware_backend/mlx/test_windowed_kv_cache.py#L51-L75) | .py | doc: Unit tests for the MLX windowed per-request attention KV cache. defines: _dense_mask, _tiny_gpt_oss_model, TestWindowedCacheEquivalence, TestWindowedModelForward, TestWindowedBatchedDe… |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
