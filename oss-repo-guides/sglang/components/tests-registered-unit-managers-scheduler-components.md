# Registered tests: unit/managers/scheduler components

**Scope:** test/registered/unit/managers/scheduler_components · **Tracked files:** 9 · **Revision:** 0d311f2508d8

CI-registered behavior with hardware, model, stage and runtime-cost metadata. Read registration constants, fixtures, suite inclusion and source contract together.

## How the files collaborate

Tests define the observable boundary for their named subsystem. Start with registration metadata/fixtures and the assertion, then find the implementation under test; note skips, required accelerator, model assets, marks and cleanup. A passing test only covers the shapes, modes and platform it actually executes.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 9 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [test/registered/unit/managers/scheduler_components/test_dp_attn.py :L29-L53](../../../../OSS/sglang/test/registered/unit/managers/scheduler_components/test_dp_attn.py#L29-L53) | .py | defines: TestDPAttnSchedulerMetadata, TestDPBalanceStats, TestDecodeToExtendConversionVote, TestPrefillCudaGraphVote, TestDPShutdownVote, TestDPDrainColumn, _exchange_worker, TestSyncRowExc… |
| [test/registered/unit/managers/scheduler_components/test_dynamic_chunk_sizer.py :L16-L40](../../../../OSS/sglang/test/registered/unit/managers/scheduler_components/test_dynamic_chunk_sizer.py#L16-L40) | .py | doc: Synthetic chunk profiling must stay within request bounds and release on failure. defines: TestDynamicChunkSizerProfiling |
| [test/registered/unit/managers/scheduler_components/test_exit_ledger.py :L20-L44](../../../../OSS/sglang/test/registered/unit/managers/scheduler_components/test_exit_ledger.py#L20-L44) | .py | defines: _accumulator, TestRetireOnce |
| [test/registered/unit/managers/scheduler_components/test_gc_freezer.py :L16-L40](../../../../OSS/sglang/test/registered/unit/managers/scheduler_components/test_gc_freezer.py#L16-L40) | .py | defines: _Node, TestGCFreezer, TestRefreezeGC |
| [test/registered/unit/managers/scheduler_components/test_invariant_checker.py :L48-L72](../../../../OSS/sglang/test/registered/unit/managers/scheduler_components/test_invariant_checker.py#L48-L72) | .py | defines: TestCheckTreeCacheGate, _checker_over, TestEndedRequests, TestListedRequestsUnfinished, TestEveryWindowIsConserved, TestPrivateSwaTokens, TestShardedFullPoolInvariant |
| [test/registered/unit/managers/scheduler_components/test_output_sender.py :L19-L43](../../../../OSS/sglang/test/registered/unit/managers/scheduler_components/test_output_sender.py#L19-L43) | .py | defines: _make_scheduler_req, TestSenderWrapper |
| [test/registered/unit/managers/scheduler_components/test_request_list.py :L58-L82](../../../../OSS/sglang/test/registered/unit/managers/scheduler_components/test_request_list.py#L58-L82) | .py | defines: _fields_holding_requests, TestRequestHoldersAreLists, _EditCalls, TestListEdits, TestKeyedReqList, _reqs, TestMove, TestAssertEmpty … |
| [test/registered/unit/managers/scheduler_components/test_request_retirer.py :L37-L61](../../../../OSS/sglang/test/registered/unit/managers/scheduler_components/test_request_retirer.py#L37-L61) | .py | defines: _is_step, _step_callers, TestReleaseStepsLiveInRequestRetirer, _req, TestRelease, TestPenaltyIndexExit, TestTakeOutWithoutRelease |
| [test/registered/unit/managers/scheduler_components/test_shm_tag_exchange.py :L35-L59](../../../../OSS/sglang/test/registered/unit/managers/scheduler_components/test_shm_tag_exchange.py#L35-L59) | .py | doc: Unit tests for srt/managers/scheduler_components/shm_tag_exchange.py. defines: _queue, _hicache_tp_rank, _shm_names, _sleep_on_idle, _sync_hicache_ready_counts, _exchange_rounds, TestS… |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
