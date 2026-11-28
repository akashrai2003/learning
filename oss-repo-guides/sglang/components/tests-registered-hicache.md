# Registered tests: hicache

**Scope:** test/registered/hicache · **Tracked files:** 18 · **Revision:** 0d311f2508d8

CI-registered behavior with hardware, model, stage and runtime-cost metadata. Read registration constants, fixtures, suite inclusion and source contract together.

## How the files collaborate

Tests define the observable boundary for their named subsystem. Start with registration metadata/fixtures and the assertion, then find the implementation under test; note skips, required accelerator, model assets, marks and cleanup. A passing test only covers the shapes, modes and platform it actually executes.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 18 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [test/registered/hicache/test_dsa_host_release.py :L20-L44](../../../../OSS/sglang/test/registered/hicache/test_dsa_host_release.py#L20-L44) | .py | defines: TestDSAHostRelease |
| [test/registered/hicache/test_hicache_l3_object_layout.py :L61-L85](../../../../OSS/sglang/test/registered/hicache/test_hicache_l3_object_layout.py#L61-L85) | .py | doc: Unit tests for the HiCache L3 (mooncake) object-key layout reported to external defines: _sidecar, TestHiCacheL3ObjectLayout |
| [test/registered/hicache/test_hicache_spec_file_storage.py :L24-L48](../../../../OSS/sglang/test/registered/hicache/test_hicache_spec_file_storage.py#L24-L48) | .py | doc: E2E test for HiCache file storage with EAGLE3 speculative decoding. defines: TestHiCacheSpecFileStorage |
| [test/registered/hicache/test_hicache_spec_mooncake_storage.py :L38-L62](../../../../OSS/sglang/test/registered/hicache/test_hicache_spec_mooncake_storage.py#L38-L62) | .py | doc: E2E test for HiCache mooncake storage with EAGLE3 speculative decoding. defines: TestHiCacheSpecMooncakeStorage |
| [test/registered/hicache/test_hicache_storage.py :L23-L47](../../../../OSS/sglang/test/registered/hicache/test_hicache_storage.py#L23-L47) | .py | defines: TestHiCache |
| [test/registered/hicache/test_hicache_storage_3fs_backend.py :L30-L54](../../../../OSS/sglang/test/registered/hicache/test_hicache_storage_3fs_backend.py#L30-L54) | .py | doc: Benchmark tests for HiCache Storage with 3FS backend. defines: HiCacheStorage3FSBackendBaseMixin, TestHf3fsBackendLayerFirstLayout, TestHf3fsBackendAccuracy, _StatePool, TestHf3fsMamba… |
| [test/registered/hicache/test_hicache_storage_file_backend.py :L37-L61](../../../../OSS/sglang/test/registered/hicache/test_hicache_storage_file_backend.py#L37-L61) | .py | doc: E2E tests for HiCache Storage functionality. defines: HiCacheStorageBaseMixin, TestHiCacheStoragePageFirstDirectIO, TestHiCacheStorageFastFilePageFirstDirectIO, TestHiCacheStorageRando… |
| [test/registered/hicache/test_hicache_storage_mooncake_backend.py :L26-L50](../../../../OSS/sglang/test/registered/hicache/test_hicache_storage_mooncake_backend.py#L26-L50) | .py | doc: Benchmark tests for HiCache Storage with Mooncake backend. defines: HiCacheStorageMooncakeBackendBaseMixin, TestMooncakeBackendMLAModel, TestMooncakeBackendQwen330BCP2, TestMooncakeBac… |
| [test/registered/hicache/test_hicache_storage_mooncake_unified.py :L32-L56](../../../../OSS/sglang/test/registered/hicache/test_hicache_storage_mooncake_unified.py#L32-L56) | .py | doc: E2E tests for the unified L3 key scheme on the Mooncake HiCache backend. defines: run_gsm8k, l3_loaded_tokens, HiCacheMooncakeUnifiedMixin, TestMooncakeUnifiedMHA, TestMooncakeUnifiedM… |
| [test/registered/hicache/test_hicache_storage_mooncake_unified_cross_tp.py :L50-L74](../../../../OSS/sglang/test/registered/hicache/test_hicache_storage_mooncake_unified_cross_tp.py#L50-L74) | .py | doc: E2E test: an L3 cache written under the unified key scheme at one attention-TP defines: _prompts, TestMooncakeUnifiedCrossTopology |
| [test/registered/hicache/test_hicache_storage_runtime_attach_detach.py :L34-L58](../../../../OSS/sglang/test/registered/hicache/test_hicache_storage_runtime_attach_detach.py#L34-L58) | .py | doc: E2E check for HiCache storage runtime attach/detach. defines: TestHiCacheStorageRuntimeAttachDetach |
| [test/registered/hicache/test_hicache_storage_umbp_backend.py :L57-L81](../../../../OSS/sglang/test/registered/hicache/test_hicache_storage_umbp_backend.py#L57-L81) | .py | doc: E2E test for DeepSeek-V4 HiCache storage with the UMBP backend. defines: TestHiCacheStorageUMBPBackend |
| [test/registered/hicache/test_hicache_variants.py :L30-L54](../../../../OSS/sglang/test/registered/hicache/test_hicache_variants.py#L30-L54) | .py | defines: HiCacheBaseServer, TestHiCacheStandard, TestHiCacheMLA, TestHiCacheEagle, TestHiCachePage |
| [test/registered/hicache/test_k_only_host_release.py :L21-L45](../../../../OSS/sglang/test/registered/hicache/test_k_only_host_release.py#L21-L45) | .py | defines: TestKOnlyHostRelease |
| [test/registered/hicache/test_page_unified_qwen3_30b_accuracy.py :L49-L73](../../../../OSS/sglang/test/registered/hicache/test_page_unified_qwen3_30b_accuracy.py#L49-L73) | .py | doc: GSM8K accuracy when Qwen3-30B-A3B L3 pages move between TP2 and PP2. defines: TestPageUnifiedQwen330BAccuracy |
| [test/registered/hicache/test_page_unified_storage.py :L35-L59](../../../../OSS/sglang/test/registered/hicache/test_page_unified_storage.py#L35-L59) | .py | doc: Reuse page_unified L3 objects across independent TP/CP server instances. defines: TestPageUnifiedStorage |
| [test/registered/hicache/test_pp_with_hicache.py :L29-L53](../../../../OSS/sglang/test/registered/hicache/test_pp_with_hicache.py#L29-L53) | .py | doc: Usage: defines: TestPPWithHiCache |
| [test/registered/hicache/test_qwen35_hicache.py :L31-L55](../../../../OSS/sglang/test/registered/hicache/test_qwen35_hicache.py#L31-L55) | .py | defines: TestQwen35WithHiCache |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
