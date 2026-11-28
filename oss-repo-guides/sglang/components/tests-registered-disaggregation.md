# Registered tests: disaggregation

**Scope:** test/registered/disaggregation · **Tracked files:** 24 · **Revision:** 0d311f2508d8

CI-registered behavior with hardware, model, stage and runtime-cost metadata. Read registration constants, fixtures, suite inclusion and source contract together.

## How the files collaborate

Tests define the observable boundary for their named subsystem. Start with registration metadata/fixtures and the assertion, then find the implementation under test; note skips, required accelerator, model assets, marks and cleanup. A passing test only covers the shapes, modes and platform it actually executes.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 24 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [test/registered/disaggregation/test_disaggregation_aarch64.py :L24-L48](../../../../OSS/sglang/test/registered/disaggregation/test_disaggregation_aarch64.py#L24-L48) | .py | defines: TestDisaggregationMooncakeAARCH64Accuracy |
| [test/registered/disaggregation/test_disaggregation_basic.py :L37-L61](../../../../OSS/sglang/test/registered/disaggregation/test_disaggregation_basic.py#L37-L61) | .py | defines: TestDisaggregationAccuracy, TestDisaggregationMooncakeFailure, TestDisaggregationMooncakeSpec, TestDisaggregationNgram, TestDisaggregationSimulatedRetract, TestDisaggregationPauseR… |
| [test/registered/disaggregation/test_disaggregation_chunked_prefill_abort.py :L30-L54](../../../../OSS/sglang/test/registered/disaggregation/test_disaggregation_chunked_prefill_abort.py#L30-L54) | .py | defines: _decode_response, _is_abort_result, TestDisaggChunkedPrefillAbort |
| [test/registered/disaggregation/test_disaggregation_decode_offload.py :L26-L50](../../../../OSS/sglang/test/registered/disaggregation/test_disaggregation_decode_offload.py#L26-L50) | .py | defines: TestDisaggregationDecodeOffload |
| [test/registered/disaggregation/test_disaggregation_decode_radix_cache.py :L33-L57](../../../../OSS/sglang/test/registered/disaggregation/test_disaggregation_decode_radix_cache.py#L33-L57) | .py | defines: _has_mooncake, DisaggregationDecodeRadixCacheTestMixin, TestDisaggregationDecodeRadixCacheMooncake, TestDisaggregationDecodeRadixHiCacheFileBackend |
| [test/registered/disaggregation/test_disaggregation_decode_radix_cache_swa.py :L25-L43](../../../../OSS/sglang/test/registered/disaggregation/test_disaggregation_decode_radix_cache_swa.py#L25-L43) | .py | doc: SWA coverage for decode-side radix cache on gpt-oss-20b. defines: TestDisaggregationDecodeRadixCacheSWAMooncake |
| [test/registered/disaggregation/test_disaggregation_decode_radix_linker.py :L52-L76](../../../../OSS/sglang/test/registered/disaggregation/test_disaggregation_decode_radix_linker.py#L52-L76) | .py | doc: PD with decode radix cache and the Mooncake direct linker on Kimi Linear (MLA + KDA). defines: TestDisaggregationDecodeRadixLinker |
| [test/registered/disaggregation/test_disaggregation_different_tp.py :L22-L46](../../../../OSS/sglang/test/registered/disaggregation/test_disaggregation_different_tp.py#L22-L46) | .py | defines: TestDisaggregationMooncakeMHAPrefillLargerTP, TestDisaggregationStagingDecodeLargerTP, TestDisaggregationGDNHybridHeteroTP, TestDisaggregationStagingRadixPrefillLargerTP |
| [test/registered/disaggregation/test_disaggregation_different_tp_deepseek_v3.py :L20-L44](../../../../OSS/sglang/test/registered/disaggregation/test_disaggregation_different_tp_deepseek_v3.py#L20-L44) | .py | defines: TestDisaggregationMooncakePrefillLargerTP, TestDisaggregationMooncakeDecodeLargerTP |
| [test/registered/disaggregation/test_disaggregation_dp_attention.py :L20-L44](../../../../OSS/sglang/test/registered/disaggregation/test_disaggregation_dp_attention.py#L20-L44) | .py | defines: TestDisaggregationDPAttention |
| [test/registered/disaggregation/test_disaggregation_dsv4.py :L49-L73](../../../../OSS/sglang/test/registered/disaggregation/test_disaggregation_dsv4.py#L49-L73) | .py | defines: TestDisaggregationDSV4 |
| [test/registered/disaggregation/test_disaggregation_dwdp_gpt_oss.py :L16-L40](../../../../OSS/sglang/test/registered/disaggregation/test_disaggregation_dwdp_gpt_oss.py#L16-L40) | .py | defines: TestDisaggregationDWDPGptOss |
| [test/registered/disaggregation/test_disaggregation_hisparse.py :L28-L52](../../../../OSS/sglang/test/registered/disaggregation/test_disaggregation_hisparse.py#L28-L52) | .py | defines: TestDisaggregationDSV4HiSparseBase |
| [test/registered/disaggregation/test_disaggregation_hybrid_attention.py :L17-L41](../../../../OSS/sglang/test/registered/disaggregation/test_disaggregation_hybrid_attention.py#L17-L41) | .py | defines: TestDisaggregationHybridAttentionGDNExtraBuffer, TestDisaggregationHybridAttentionGDNDPDecode, TestDisaggregationHybridAttentionMamba, TestDisaggregationHybridAttentionMambaExtraBu… |
| [test/registered/disaggregation/test_disaggregation_inkling_mxfp8.py :L64-L88](../../../../OSS/sglang/test/registered/disaggregation/test_disaggregation_inkling_mxfp8.py#L64-L88) | .py | doc: PD disaggregation for Inkling with MXFP8 KV and a hierarchical prefill cache. defines: TestDisaggregationInklingMXFP8 |
| [test/registered/disaggregation/test_disaggregation_kimi_linear.py :L55-L79](../../../../OSS/sglang/test/registered/disaggregation/test_disaggregation_kimi_linear.py#L55-L79) | .py | defines: _boundary_prompts, TestKimiLinearTPDisaggregation, TestKimiLinearDCPDisaggregation |
| [test/registered/disaggregation/test_disaggregation_kv_checksum.py :L36-L60](../../../../OSS/sglang/test/registered/disaggregation/test_disaggregation_kv_checksum.py#L36-L60) | .py | doc: End-to-end coverage for --disaggregation-enable-kv-checksum. defines: _is_abort_result, TestDisaggregationKVChecksum, TestDisaggregationKVChecksumDecodeRadixCache |
| [test/registered/disaggregation/test_disaggregation_nixl.py :L40-L64](../../../../OSS/sglang/test/registered/disaggregation/test_disaggregation_nixl.py#L40-L64) | .py | defines: _nixl_backend_config, _nixl_prefill_ucx_backend_env, _get_configured_nixl_backend_probe_error, _has_configured_nixl_backend, _require_configured_nixl_backend, _clear_disagg_failure… |
| [test/registered/disaggregation/test_disaggregation_optimistic_prefill.py :L62-L86](../../../../OSS/sglang/test/registered/disaggregation/test_disaggregation_optimistic_prefill.py#L62-L86) | .py | defines: rid_that_forces_retry, OptimisticPrefillRetryCounterMixin, TestOptimisticPrefill, TestOptimisticPrefillFailure, TestOptimisticPrefillL3BufferWriteThrough, TestOptimisticPrefillMamb… |
| [test/registered/disaggregation/test_disaggregation_pp.py :L20-L44](../../../../OSS/sglang/test/registered/disaggregation/test_disaggregation_pp.py#L20-L44) | .py | defines: TestDisaggregationPrefillPPDynamicChunkAccuracy, TestDisaggregationDecodePPAccuracy |
| [test/registered/disaggregation/test_disaggregation_rust_server.py :L37-L61](../../../../OSS/sglang/test/registered/disaggregation/test_disaggregation_rust_server.py#L37-L61) | .py | doc: PD disaggregation with the embedded Rust server on both sides. defines: TestDisaggregationRustServer |
| [test/registered/disaggregation/test_disaggregation_unified_memory.py :L48-L72](../../../../OSS/sglang/test/registered/disaggregation/test_disaggregation_unified_memory.py#L48-L72) | .py | defines: TestUnifiedMemoryDisaggregation, TestUnifiedMemoryDisaggregationChunkedPrefill, TestUnifiedMemoryDisaggregationMHA |
| [test/registered/disaggregation/test_disaggregation_xpu.py :L55-L79](../../../../OSS/sglang/test/registered/disaggregation/test_disaggregation_xpu.py#L55-L79) | .py | doc: Disaggregation integration tests for the Mooncake and NIXL transfer backends on Intel XPU. defines: _DisaggregationXpuTestMixin, TestDisaggregationMooncakeBasic, TestDisaggregationNixl… |
| [test/registered/disaggregation/test_epd_disaggregation.py :L30-L54](../../../../OSS/sglang/test/registered/disaggregation/test_epd_disaggregation.py#L30-L54) | .py | defines: TestEPDDisaggregationKimiVL, TestEPDDisaggregationMultiEncoders |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
