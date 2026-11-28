# Registered tests: unit/mem cache/unified radix cache

**Scope:** test/registered/unit/mem_cache/unified_radix_cache · **Tracked files:** 8 · **Revision:** 0d311f2508d8

CI-registered behavior with hardware, model, stage and runtime-cost metadata. Read registration constants, fixtures, suite inclusion and source contract together.

## How the files collaborate

Tests define the observable boundary for their named subsystem. Start with registration metadata/fixtures and the assertion, then find the implementation under test; note skips, required accelerator, model assets, marks and cleanup. A passing test only covers the shapes, modes and platform it actually executes.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 8 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [test/registered/unit/mem_cache/unified_radix_cache/test_decode_state_free_radix.py :L26-L50](../../../../OSS/sglang/test/registered/unit/mem_cache/unified_radix_cache/test_decode_state_free_radix.py#L26-L50) | .py | doc: SGLANG_DECODE_STATE_FREE_RADIX: FULL KV only; each request's Mamba slot is freed. defines: _state_free_cache, _request, TestDecodeStateFreeRadix |
| [test/registered/unit/mem_cache/unified_radix_cache/test_unified_radix_cache_core.py :L113-L137](../../../../OSS/sglang/test/registered/unit/mem_cache/unified_radix_cache/test_unified_radix_cache_core.py#L113-L137) | .py | defines: TestUnifiedRadixComponentRegistryOverride, TestUnifiedRadixComponentLedgerUnits, TestDisabledUnifiedRadixCache, TestUnifiedTreeNodeGetPrefixHashValues, TestUnifiedRadixAllocationEv… |
| [test/registered/unit/mem_cache/unified_radix_cache/test_unified_radix_cache_hicache.py :L53-L77](../../../../OSS/sglang/test/registered/unit/mem_cache/unified_radix_cache/test_unified_radix_cache_hicache.py#L53-L77) | .py | defines: UnifiedRadixCacheHiCacheSuite |
| [test/registered/unit/mem_cache/unified_radix_cache/test_unified_radix_cache_insert_walk.py :L62-L86](../../../../OSS/sglang/test/registered/unit/mem_cache/unified_radix_cache/test_unified_radix_cache_insert_walk.py#L62-L86) | .py | defines: TestResumableInsertWalk, TestResumableInsertWalkSWA, TestResumableInsertWalkWriteBack, TestReturnedValuesDrain, TestSegmentLockProtocol, TestSegmentLockFuzz, TestSegmentLockFuzzWit… |
| [test/registered/unit/mem_cache/unified_radix_cache/test_unified_radix_cache_kv_events.py :L39-L63](../../../../OSS/sglang/test/registered/unit/mem_cache/unified_radix_cache/test_unified_radix_cache_kv_events.py#L39-L63) | .py | defines: TestUnifiedRadixCacheKVEvents |
| [test/registered/unit/mem_cache/unified_radix_cache/test_unified_radix_cache_load_back.py :L67-L91](../../../../OSS/sglang/test/registered/unit/mem_cache/unified_radix_cache/test_unified_radix_cache_load_back.py#L67-L91) | .py | defines: TestUnifiedTreeCoreLoadBackPending, TestUnifiedTreeCoreLoadBackOwnershipBackends, UnifiedRadixCacheLoadBackSuite, TestInflightAnchorStillLoads |
| [test/registered/unit/mem_cache/unified_radix_cache/test_unified_radix_cache_rust.py :L28-L48](../../../../OSS/sglang/test/registered/unit/mem_cache/unified_radix_cache/test_unified_radix_cache_rust.py#L28-L48) | .py | doc: Rerun the UnifiedRadixCache topic test modules with the Rust TreeCore, including the centralized Python fallbacks. defines: RustBackendSuite, load_tests |
| [test/registered/unit/mem_cache/unified_radix_cache/test_unified_radix_cache_storage.py :L89-L113](../../../../OSS/sglang/test/registered/unit/mem_cache/unified_radix_cache/test_unified_radix_cache_storage.py#L89-L113) | .py | doc: L3 storage, buffer-only host memory and prefetch tests for UnifiedRadixCache. defines: _window_hit, TestUnifiedRadixCacheEagleHiCacheStorageKey, UnifiedRadixCacheStorageSuite, TestBuff… |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
