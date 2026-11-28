# Registered tests: rl

**Scope:** test/registered/rl · **Tracked files:** 14 · **Revision:** 0d311f2508d8

CI-registered behavior with hardware, model, stage and runtime-cost metadata. Read registration constants, fixtures, suite inclusion and source contract together.

## How the files collaborate

Tests define the observable boundary for their named subsystem. Start with registration metadata/fixtures and the assertion, then find the implementation under test; note skips, required accelerator, model assets, marks and cleanup. A passing test only covers the shapes, modes and platform it actually executes.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 14 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [test/registered/rl/test_fp32_lm_head.py :L19-L43](../../../../OSS/sglang/test/registered/rl/test_fp32_lm_head.py#L19-L43) | .py | defines: LMHeadStub, DummyMeta, TestLMHeadFP32 |
| [test/registered/rl/test_lora_load_from_tensor.py :L27-L51](../../../../OSS/sglang/test/registered/rl/test_lora_load_from_tensor.py#L27-L51) | .py | defines: TestLoRALoadFromTensor |
| [test/registered/rl/test_multi_instance_release_memory_occupation.py :L43-L67](../../../../OSS/sglang/test/registered/rl/test_multi_instance_release_memory_occupation.py#L43-L67) | .py | defines: EngineWrapper, get_gpu_memory_mb, assert_memory_decreased, assert_memory_increased, TestMultiInstanceReleaseMemoryOccupation, _run_sglang_subprocess |
| [test/registered/rl/test_patch_torch.py :L16-L40](../../../../OSS/sglang/test/registered/rl/test_patch_torch.py#L16-L40) | .py | defines: TestReleaseMemoryOccupation, _run_subprocess |
| [test/registered/rl/test_return_indexer_topk.py :L35-L59](../../../../OSS/sglang/test/registered/rl/test_return_indexer_topk.py#L35-L59) | .py | defines: TestReturnIndexerTopk, make_request |
| [test/registered/rl/test_return_routed_experts.py :L42-L66](../../../../OSS/sglang/test/registered/rl/test_return_routed_experts.py#L42-L66) | .py | defines: TestReturnRoutedExperts, make_request, extract_routed_experts_from_openai_response, check_all_experts_id_valid, compare_baseline_w_reference, TestRoutedExpertsStartLen |
| [test/registered/rl/test_return_routed_experts_pp.py :L14-L38](../../../../OSS/sglang/test/registered/rl/test_return_routed_experts_pp.py#L14-L38) | .py | doc: Routed experts from a pipeline-parallel server match a server without defines: TestReturnRoutedExpertsPipelineParallel, TestReturnRoutedExpertsPipelineParallelAttentionDP |
| [test/registered/rl/test_tensor_bucket.py :L13-L37](../../../../OSS/sglang/test/registered/rl/test_tensor_bucket.py#L13-L37) | .py | defines: test_receive_bucket_preserves_mixed_dtype_wire_bytes, test_receive_bucket_rejects_invalid_metadata |
| [test/registered/rl/test_update_weights_from_disk_blackwell.py :L26-L50](../../../../OSS/sglang/test/registered/rl/test_update_weights_from_disk_blackwell.py#L26-L50) | .py | defines: UpdateWeightsFromDiskBase, TestServerUpdateWeightsFromDiskMXFP8, TestServerUpdateWeightsFromDiskNVFP4, TestServerUpdateWeightsFromDiskNVFP4CuteDSL, TestServerUpdateWeightsFromDiskN… |
| [test/registered/rl/test_update_weights_from_distributed.py :L55-L79](../../../../OSS/sglang/test/registered/rl/test_update_weights_from_distributed.py#L55-L79) | .py | defines: verify_params_close, verify_params_not_close, _warmup_broadcast, _warmup_update, init_process, init_process_hf, init_process_sgl, assert_tied_weights … |
| [test/registered/rl/test_update_weights_from_tensor.py :L30-L54](../../../../OSS/sglang/test/registered/rl/test_update_weights_from_tensor.py#L30-L54) | .py | defines: test_update_weights_from_tensor, TestUpdateWeightsFromTensor, TestServerUpdateWeightsFromTensorNonBlocking, _check_param |
| [test/registered/rl/test_update_weights_from_tensor_spec.py :L36-L60](../../../../OSS/sglang/test/registered/rl/test_update_weights_from_tensor_spec.py#L36-L60) | .py | defines: _load_checkpoint_tensors, TestUpdateWeightsFromTensorWithDraft |
| [test/registered/rl/test_weight_checker_e2e.py :L50-L74](../../../../OSS/sglang/test/registered/rl/test_weight_checker_e2e.py#L50-L74) | .py | doc: End-to-end test for the /weights_checker HTTP endpoint. defines: TestWeightCheckerE2E |
| [test/registered/rl/test_weight_version_spans.py :L33-L57](../../../../OSS/sglang/test/registered/rl/test_weight_version_spans.py#L33-L57) | .py | defines: _assert_spans_contiguous, _assert_prefill_spans_contiguous, _assert_contiguous, TestWeightVersionSpans |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
