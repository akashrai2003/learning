# Registered tests: unit/model executor/runner

**Scope:** test/registered/unit/model_executor/runner · **Tracked files:** 15 · **Revision:** 0d311f2508d8

CI-registered behavior with hardware, model, stage and runtime-cost metadata. Read registration constants, fixtures, suite inclusion and source contract together.

## How the files collaborate

Tests define the observable boundary for their named subsystem. Start with registration metadata/fixtures and the assertion, then find the implementation under test; note skips, required accelerator, model assets, marks and cleanup. A passing test only covers the shapes, modes and platform it actually executes.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 15 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [test/registered/unit/model_executor/runner/test_breakable_capture_status.py :L30-L49](../../../../OSS/sglang/test/registered/unit/model_executor/runner/test_breakable_capture_status.py#L30-L49) | .py | defines: test_musa_uses_portable_stream_capture_status |
| [test/registered/unit/model_executor/runner/test_decode_cuda_graph_runner.py :L49-L73](../../../../OSS/sglang/test/registered/unit/model_executor/runner/test_decode_cuda_graph_runner.py#L49-L73) | .py | doc: Unit tests for ``DecodeCudaGraphRunner`` capture-phase profiling — CPU-only. defines: _make_fake_self, _make_runner, TestInitProfileBatchMode, TestInitProfileOriginalMode, TestOnTraceR… |
| [test/registered/unit/model_executor/runner/test_decode_cuda_graph_shared_read_fence.py :L21-L45](../../../../OSS/sglang/test/registered/unit/model_executor/runner/test_decode_cuda_graph_shared_read_fence.py#L21-L45) | .py | defines: _runner, _backend, test_resolve_shared_read_ends, test_publish_read_done |
| [test/registered/unit/model_executor/runner/test_dsv41_draft_metadata_glue.py :L21-L45](../../../../OSS/sglang/test/registered/unit/model_executor/runner/test_dsv41_draft_metadata_glue.py#L21-L45) | .py | doc: The DSpark draft runner's metadata prep through the glue graph. Only a backend that declares its prep host-free accepts it defines: _backend, _parallel, TestHostFreeDraftPrep, TestDraf… |
| [test/registered/unit/model_executor/runner/test_dsv41_target_verify_metadata_glue.py :L21-L45](../../../../OSS/sglang/test/registered/unit/model_executor/runner/test_dsv41_target_verify_metadata_glue.py#L21-L45) | .py | doc: The DSpark target verify runner's metadata prep through the glue graph: only behind defines: _backend, _parallel, TestHostFreeTargetVerifyPrep, _runner, TestRunnerGluesTheTargetVerify |
| [test/registered/unit/model_executor/runner/test_early_verify_metadata.py :L48-L72](../../../../OSS/sglang/test/registered/unit/model_executor/runner/test_early_verify_metadata.py#L48-L72) | .py | doc: SGLANG_OPT_DSV41_TARGET_METADATA_EARLY: verify inputs and their metadata glue defines: _registry, _sources, _variants, _staging_runner, test_runner_stages_only_captured_unpadded_early_… |
| [test/registered/unit/model_executor/runner/test_flashinfer_autotune_sync.py :L42-L66](../../../../OSS/sglang/test/registered/unit/model_executor/runner/test_flashinfer_autotune_sync.py#L42-L66) | .py | doc: FlashInfer autotune must reach the same tactics on every TP rank. defines: _gate_worker, TestAutotuneTacticSyncGroup, TestMegaMoEAutotuneStartup, TestAutotuneCacheDigest, TestDropDiver… |
| [test/registered/unit/model_executor/runner/test_flashinfer_capture_replay.py :L45-L69](../../../../OSS/sglang/test/registered/unit/model_executor/runner/test_flashinfer_capture_replay.py#L45-L69) | .py | doc: Decode graph capture is served entirely by the managed store. defines: _dummy_runner, _model_runner, _decode_runner, _PublishedConfig, TestCaptureReplayLifecycle, TestCaptureReplayElig… |
| [test/registered/unit/model_executor/runner/test_flashinfer_managed_autotune_cache.py :L43-L67](../../../../OSS/sglang/test/registered/unit/model_executor/runner/test_flashinfer_managed_autotune_cache.py#L43-L67) | .py | doc: Single-rank startups keep tuned tactics in FlashInfer's managed store. defines: _dummy_runner, _model_runner, _PublishedConfig, TestManagedAutotuneCache, TestManagedAutotuneCacheEligib… |
| [test/registered/unit/model_executor/runner/test_forked_draft_metadata_prep.py :L15-L39](../../../../OSS/sglang/test/registered/unit/model_executor/runner/test_forked_draft_metadata_prep.py#L15-L39) | .py | doc: SGLANG_OPT_DSV41_DSPARK_DRAFT_PREP_FORK: the draft graph's in-graph metadata prep defines: test_kv_store_location_joins_before_the_deferred_draft_kv_hook |
| [test/registered/unit/model_executor/runner/test_freeze_gc.py :L26-L50](../../../../OSS/sglang/test/registered/unit/model_executor/runner/test_freeze_gc.py#L26-L50) | .py | defines: _Cycle, _restore_gc_state, test_cyclic_garbage_is_not_collected_until_capture_ends, test_gc_disabled_by_the_caller_stays_disabled |
| [test/registered/unit/model_executor/runner/test_graph_routing_context.py :L54-L78](../../../../OSS/sglang/test/registered/unit/model_executor/runner/test_graph_routing_context.py#L54-L78) | .py | doc: Executor-owned routing bounds survive retained callbacks and padded CPU replay. defines: _batch, _attention_backend, _RoutingModel, _CpuStream, _NoDeviceGraph, TestGraphRoutingContext |
| [test/registered/unit/model_executor/runner/test_hidden_state_graph_recapture.py :L24-L48](../../../../OSS/sglang/test/registered/unit/model_executor/runner/test_hidden_state_graph_recapture.py#L24-L48) | .py | defines: TestHiddenStateGraphRecapture |
| [test/registered/unit/model_executor/runner/test_prefill_cuda_graph_padding.py :L32-L56](../../../../OSS/sglang/test/registered/unit/model_executor/runner/test_prefill_cuda_graph_padding.py#L32-L56) | .py | defines: TestPrefillCudaGraphPadding, TestPrefillGraphRankBarrierBreaks |
| [test/registered/unit/model_executor/runner/test_prefill_shared_read_done.py :L24-L48](../../../../OSS/sglang/test/registered/unit/model_executor/runner/test_prefill_shared_read_done.py#L24-L48) | .py | defines: _published_server_args, _Event, _model_runner, _batch, _prepare_and_publish, test_publishes_recorded_event_by_default, test_disabled_when_flag_is_false, test_kv_offload_keeps_the_c… |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
