# Registered tests: scheduler

**Scope:** test/registered/scheduler · **Tracked files:** 11 · **Revision:** 0d311f2508d8

CI-registered behavior with hardware, model, stage and runtime-cost metadata. Read registration constants, fixtures, suite inclusion and source contract together.

## How the files collaborate

Tests define the observable boundary for their named subsystem. Start with registration metadata/fixtures and the assertion, then find the implementation under test; note skips, required accelerator, model assets, marks and cleanup. A passing test only covers the shapes, modes and platform it actually executes.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 11 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [test/registered/scheduler/test_abort_with_metrics.py :L36-L60](../../../../OSS/sglang/test/registered/scheduler/test_abort_with_metrics.py#L36-L60) | .py | doc: Unit test for _PureASGIDispatch: verify that the ASGI ``receive`` callable defines: TestPureASGIDispatchReceivePassthrough |
| [test/registered/scheduler/test_async_d2h_copy_worker_server.py :L49-L73](../../../../OSS/sglang/test/registered/scheduler/test_async_d2h_copy_worker_server.py#L49-L73) | .py | doc: Server-level coverage for the async D2H result readback (AsyncD2HCopyWorker). defines: TestAsyncD2HCopyWorkerServer, TestAsyncD2HCopyWorkerServerDelaySample |
| [test/registered/scheduler/test_load_snapshot_server.py :L26-L50](../../../../OSS/sglang/test/registered/scheduler/test_load_snapshot_server.py#L26-L50) | .py | doc: Integration tests for load snapshot with real servers. defines: _query_loads, _launch_and_check, TestLoadSnapshotNoDP, TestLoadSnapshotNormalDP |
| [test/registered/scheduler/test_min_free_slots_delayer.py :L12-L36](../../../../OSS/sglang/test/registered/scheduler/test_min_free_slots_delayer.py#L12-L36) | .py | defines: TestResolveMinFreeSlots, TestMinFreeSlotsDelayer |
| [test/registered/scheduler/test_mixed_chunked_prefill.py :L19-L43](../../../../OSS/sglang/test/registered/scheduler/test_mixed_chunked_prefill.py#L19-L43) | .py | defines: TestMixedChunkedPrefill, TestMixedChunkedPrefillNoRadixCache |
| [test/registered/scheduler/test_overlap_skip_finishing_decode.py :L27-L51](../../../../OSS/sglang/test/registered/scheduler/test_overlap_skip_finishing_decode.py#L27-L51) | .py | doc: The overlap scheduler skips the decode of requests whose queued result defines: _forward_pass_count, TestOverlapSkipFinishingDecode |
| [test/registered/scheduler/test_priority_scheduling.py :L24-L48](../../../../OSS/sglang/test/registered/scheduler/test_priority_scheduling.py#L24-L48) | .py | defines: TestPriorityScheduling, TestPrioritySchedulingMultipleRunningRequests, _send_in_waves, _verify_genereate_responses, _verify_max_running_requests_and_max_queued_request_validation |
| [test/registered/scheduler/test_retract_decode.py :L21-L45](../../../../OSS/sglang/test/registered/scheduler/test_retract_decode.py#L21-L45) | .py | defines: TestRetractDecode, TestRetractDecodeRadixDisabledPaged |
| [test/registered/scheduler/test_retract_decode_logprob.py :L66-L90](../../../../OSS/sglang/test/registered/scheduler/test_retract_decode_logprob.py#L66-L90) | .py | doc: Regression test for stream_output_generation logprob off-by-one under retract. defines: TestRetractDecodeLogprob |
| [test/registered/scheduler/test_routing_key_scheduling.py :L28-L52](../../../../OSS/sglang/test/registered/scheduler/test_routing_key_scheduling.py#L28-L52) | .py | defines: TestRoutingKeyScheduling |
| [test/registered/scheduler/test_scheduler_control.py :L29-L53](../../../../OSS/sglang/test/registered/scheduler/test_scheduler_control.py#L29-L53) | .py | defines: TestAbort, TestAbortWithApiKey, TestSchedulerControl, TestAbortAllWithRetraction, TestAbortWithWaitingTimeout, TestAbortWithRunningTimeout |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
