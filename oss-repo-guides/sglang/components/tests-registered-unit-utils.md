# Registered tests: unit/utils

**Scope:** test/registered/unit/utils · **Tracked files:** 25 · **Revision:** 0d311f2508d8

CI-registered behavior with hardware, model, stage and runtime-cost metadata. Read registration constants, fixtures, suite inclusion and source contract together.

## How the files collaborate

Tests define the observable boundary for their named subsystem. Start with registration metadata/fixtures and the assertion, then find the implementation under test; note skips, required accelerator, model assets, marks and cleanup. A passing test only covers the shapes, modes and platform it actually executes.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 25 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [test/registered/unit/utils/test_auth.py :L27-L51](../../../../OSS/sglang/test/registered/unit/utils/test_auth.py#L27-L51) | .py | doc: Unit tests for srt/utils/auth.py — no server, no model loading. defines: TestAuthDecision, TestAuthLevel, TestDecideRequestAuth, build_auth_decisions_fixture, render_auth_decisions_fix… |
| [test/registered/unit/utils/test_common.py :L40-L64](../../../../OSS/sglang/test/registered/unit/utils/test_common.py#L40-L64) | .py | defines: TestFlattenArraysToInt64Tensor, TestAsyncH2dTensor, TestNvidiaDriverVersionStr, TestLoadImage, _FakePynvml, TestGetDeviceSmViaNvml, TestHipProbes, TestFreezeGc … |
| [test/registered/unit/utils/test_cpp_extension_loader.py :L13-L37](../../../../OSS/sglang/test/registered/unit/utils/test_cpp_extension_loader.py#L13-L37) | .py | defines: test_stale_torch_lock_is_removed_before_loading, test_broken_extension_is_rebuilt_under_the_same_lock |
| [test/registered/unit/utils/test_custom_op_eager_direct.py :L30-L54](../../../../OSS/sglang/test/registered/unit/utils/test_custom_op_eager_direct.py#L30-L54) | .py | doc: ``register_custom_op`` ops skip the dispatcher in plain eager execution. defines: _fake_add, eager_direct_add, _operands, _took_direct_call, test_eager_call_skips_the_dispatcher, _Seen… |
| [test/registered/unit/utils/test_device.py :L15-L39](../../../../OSS/sglang/test/registered/unit/utils/test_device.py#L15-L39) | .py | doc: Unit tests for sglang.srt.utils.device — no server, no model loading. defines: TestGetXpuMemoryCapacity |
| [test/registered/unit/utils/test_diffusion_torch_fallback.py :L22-L46](../../../../OSS/sglang/test/registered/unit/utils/test_diffusion_torch_fallback.py#L22-L46) | .py | doc: Correctness tests for the PyTorch diffusion fallbacks used on MPS. defines: TestDiffusionTorchFallback |
| [test/registered/unit/utils/test_field_validators.py :L13-L37](../../../../OSS/sglang/test/registered/unit/utils/test_field_validators.py#L13-L37) | .py | defines: TestValidateListI64_1d, TestValidateOptionalListI64_1d_2d |
| [test/registered/unit/utils/test_foundry_adapter.py :L31-L55](../../../../OSS/sglang/test/registered/unit/utils/test_foundry_adapter.py#L31-L55) | .py | doc: Unit tests for the Foundry adapter, against a fake Foundry api, and its call sites; defines: _Unsupported, _fake_api, _sa, _graph_sa, _hook_sa, _pin_lines, _installed, _drive … |
| [test/registered/unit/utils/test_gauge_histogram.py :L11-L35](../../../../OSS/sglang/test/registered/unit/utils/test_gauge_histogram.py#L11-L35) | .py | defines: TestBucketLabels |
| [test/registered/unit/utils/test_hf_transformers.py :L60-L84](../../../../OSS/sglang/test/registered/unit/utils/test_hf_transformers.py#L60-L84) | .py | doc: Unit tests for the sglang.srt.hf_transformers subpackage. defines: TestSpeculatorsDsparkConfig, TestGetProcessor, TestGetTokenizerRevision, TestMistralConfigRevision, TestImageProcesso… |
| [test/registered/unit/utils/test_hf_transformers_fastokens.py :L30-L54](../../../../OSS/sglang/test/registered/unit/utils/test_hf_transformers_fastokens.py#L30-L54) | .py | doc: End-to-end verification that --tokenizer-backend=fastokens swaps the defines: TestFastokensBackend |
| [test/registered/unit/utils/test_hf_transformers_loading.py :L37-L61](../../../../OSS/sglang/test/registered/unit/utils/test_hf_transformers_loading.py#L37-L61) | .py | doc: Fast HF loader contracts for SGLang and downstream Transformers CI. defines: TestHFTransformersLoading |
| [test/registered/unit/utils/test_invariants.py :L45-L69](../../../../OSS/sglang/test/registered/unit/utils/test_invariants.py#L45-L69) | .py | doc: Unit tests for srt/utils/invariants.py -- CPU, no server. defines: TestInvariants |
| [test/registered/unit/utils/test_json_response.py :L30-L54](../../../../OSS/sglang/test/registered/unit/utils/test_json_response.py#L30-L54) | .py | defines: TestJSONResponseUtils, _chat_response_with_top_logprobs, TestModelJSONResponse |
| [test/registered/unit/utils/test_make_pp_layers.py :L16-L40](../../../../OSS/sglang/test/registered/unit/utils/test_make_pp_layers.py#L16-L40) | .py | defines: _layer, _stage, TestMakePPLayers |
| [test/registered/unit/utils/test_network.py :L15-L39](../../../../OSS/sglang/test/registered/unit/utils/test_network.py#L15-L39) | .py | doc: Unit tests for srt/utils/network.py: ZMQ peer allowlist and source pinning. defines: TestZmqSourceIpEndpoint, TestZmqAllowlistAdmitsPinnedSource |
| [test/registered/unit/utils/test_patch_tokenizer.py :L18-L42](../../../../OSS/sglang/test/registered/unit/utils/test_patch_tokenizer.py#L18-L42) | .py | defines: TestPatchTokenizerEndToEndTest, TestPatchTokenizerUnitTest, TestPadPaddingSideShimUnitTest, _FakeStaleTokenizer, _FakeRaisingTokenizer, _get_class_attr_ids, _load_tokenizer, _patch… |
| [test/registered/unit/utils/test_profile_merger.py :L23-L47](../../../../OSS/sglang/test/registered/unit/utils/test_profile_merger.py#L23-L47) | .py | doc: Unit tests for the ProfileMerger implementation. defines: TestProfileMerger, TestProfileMergerEdgeCases |
| [test/registered/unit/utils/test_pyspy_attach.py :L21-L45](../../../../OSS/sglang/test/registered/unit/utils/test_pyspy_attach.py#L21-L45) | .py | doc: Tests that py-spy can dump a process whose watchdog opted it in under CI. defines: _yama_ptrace_scope, TestAllowPyspyAttach |
| [test/registered/unit/utils/test_rust_request_log.py :L449-L473](../../../../OSS/sglang/test/registered/unit/utils/test_rust_request_log.py#L449-L473) | .py | doc: The Rust tests (rust/sglang-server/src/api_server/core/request_log/tests.rs) defines: _Request, _FixedDatetime, build_rust_request_log_fixture, _logger, _kept_settings, _project, _proj… |
| [test/registered/unit/utils/test_safe_unpickler.py :L20-L44](../../../../OSS/sglang/test/registered/unit/utils/test_safe_unpickler.py#L20-L44) | .py | defines: TestSafeUnpickler |
| [test/registered/unit/utils/test_subprocess_watchdog.py :L31-L55](../../../../OSS/sglang/test/registered/unit/utils/test_subprocess_watchdog.py#L31-L55) | .py | doc: Tests for SubprocessWatchdog in watchdog.py defines: healthy_worker, crashing_worker, slow_crash_worker, noop_worker, TestSubprocessWatchdog |
| [test/registered/unit/utils/test_tensor_bridge.py :L27-L51](../../../../OSS/sglang/test/registered/unit/utils/test_tensor_bridge.py#L27-L51) | .py | doc: Correctness and sharing tests for the PyTorch/MLX tensor bridge. defines: _has_stable_version_at_least, TestTensorBridgeImport, TestTensorBridgeCpu, TestTensorBridgeMetalSharing |
| [test/registered/unit/utils/test_torch_npu_patch_utils.py :L14-L38](../../../../OSS/sglang/test/registered/unit/utils/test_torch_npu_patch_utils.py#L14-L38) | .py | doc: The compatibility shim forwards the requested profiler replacements. defines: TestTorchNPUPatchUtils |
| [test/registered/unit/utils/test_weight_versions.py :L31-L55](../../../../OSS/sglang/test/registered/unit/utils/test_weight_versions.py#L31-L55) | .py | defines: _ReqStub, _expected_spans, TestComputeWeightVersionSpans, _ServingStub, _ContextStub, TestSchedulerRecordWeightVersionChange, TestRecordWeightVersionEvents, TestTruncateWeightVersi… |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
