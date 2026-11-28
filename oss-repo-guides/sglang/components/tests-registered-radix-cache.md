# Registered tests: radix cache

**Scope:** test/registered/radix_cache · **Tracked files:** 24 · **Revision:** 0d311f2508d8

CI-registered behavior with hardware, model, stage and runtime-cost metadata. Read registration constants, fixtures, suite inclusion and source contract together.

## How the files collaborate

Tests define the observable boundary for their named subsystem. Start with registration metadata/fixtures and the assertion, then find the implementation under test; note skips, required accelerator, model assets, marks and cleanup. A passing test only covers the shapes, modes and platform it actually executes.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 24 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [test/registered/radix_cache/test_int8_mamba_checkpoint_e2e.py :L40-L64](../../../../OSS/sglang/test/registered/radix_cache/test_int8_mamba_checkpoint_e2e.py#L40-L64) | .py | doc: End-to-end test for the int8 mamba checkpoint pool on a real GDN-hybrid model. defines: TestInt8MambaCheckpointE2E |
| [test/registered/radix_cache/test_mamba2_extra_buffer_kl.py :L32-L56](../../../../OSS/sglang/test/registered/radix_cache/test_mamba2_extra_buffer_kl.py#L32-L56) | .py | doc: Regression test: Mamba2 (NemotronH) ``extra_buffer`` state tracking stays defines: TestMamba2ExtraBufferKL |
| [test/registered/radix_cache/test_mamba_cache_kl.py :L20-L44](../../../../OSS/sglang/test/registered/radix_cache/test_mamba_cache_kl.py#L20-L44) | .py | doc: KL regression tests for Mamba prefix-cache correctness. defines: MambaCacheKLMixin, TestMambaLazyFullPoolKL, TestMambaSpecTruncationKL |
| [test/registered/radix_cache/test_radix_attention.py :L27-L51](../../../../OSS/sglang/test/registered/radix_cache/test_radix_attention.py#L27-L51) | .py | defines: TestRadixCacheFCFS, TestRadixCacheNonOverlapLPM |
| [test/registered/radix_cache/test_radix_cache_hit.py :L25-L49](../../../../OSS/sglang/test/registered/radix_cache/test_radix_cache_hit.py#L25-L49) | .py | defines: TestRadixCacheHit |
| [test/registered/radix_cache/test_swa_radix_cache_kl.py :L13-L28](../../../../OSS/sglang/test/registered/radix_cache/test_swa_radix_cache_kl.py#L13-L28) | .py | defines: TestSWARadixCacheKL |
| [test/registered/radix_cache/unified_radix_tree/linker/test_unified_cache_linker_kimi_linear.py :L39-L63](../../../../OSS/sglang/test/registered/radix_cache/unified_radix_tree/linker/test_unified_cache_linker_kimi_linear.py#L39-L63) | .py | doc: Mooncake direct linker on Kimi Linear (MLA + KDA, as Kimi-K3): an L3 hit decodes defines: TestKimiLinearUnifiedCacheLinker |
| [test/registered/radix_cache/unified_radix_tree/linker/test_unified_cache_linker_kl_dsv4.py :L26-L50](../../../../OSS/sglang/test/registered/radix_cache/unified_radix_tree/linker/test_unified_cache_linker_kl_dsv4.py#L26-L50) | .py | doc: DeepSeek-V4 Flash UnifiedRadixCache direct-linker load-back KL tests. defines: TestDeepSeekV4FlashUnifiedCacheLinkerKL |
| [test/registered/radix_cache/unified_radix_tree/linker/test_unified_cache_linker_kl_dsv41.py :L28-L52](../../../../OSS/sglang/test/registered/radix_cache/unified_radix_tree/linker/test_unified_cache_linker_kl_dsv41.py#L28-L52) | .py | doc: DeepSeek-V4.1-Flash UnifiedRadixCache direct-linker load-back KL tests. defines: _DSV41FlashLinkerServer, TestDSV41FlashLinkerKLPagedSWA, TestDSV41FlashLinkerKLEncoderReplay |
| [test/registered/radix_cache/unified_radix_tree/linker/test_unified_cache_linker_kl_glm52.py :L25-L49](../../../../OSS/sglang/test/registered/radix_cache/unified_radix_tree/linker/test_unified_cache_linker_kl_glm52.py#L25-L49) | .py | doc: GLM-5.2 UnifiedRadixCache direct-linker load-back KL tests. defines: TestGLM52UnifiedCacheLinkerKL |
| [test/registered/radix_cache/unified_radix_tree/linker/test_unified_cache_linker_kl_inkling.py :L73-L97](../../../../OSS/sglang/test/registered/radix_cache/unified_radix_tree/linker/test_unified_cache_linker_kl_inkling.py#L73-L97) | .py | doc: Bit-exact KL for the Mooncake direct linker on Inkling (FULL + SWA + Mamba): defines: TestInklingUnifiedCacheLinkerKL, TestInklingUnifiedCacheLinkerMTP |
| [test/registered/radix_cache/unified_radix_tree/linker/test_unified_cache_linker_runtime_attach.py :L26-L50](../../../../OSS/sglang/test/registered/radix_cache/unified_radix_tree/linker/test_unified_cache_linker_runtime_attach.py#L26-L50) | .py | defines: TestUnifiedCacheLinkerRuntimeAttach |
| [test/registered/radix_cache/unified_radix_tree/test_unified_radix_cache_hicache_pp_kl.py :L27-L51](../../../../OSS/sglang/test/registered/radix_cache/unified_radix_tree/test_unified_radix_cache_hicache_pp_kl.py#L27-L51) | .py | defines: _assert_pp_decode_cached_tokens, TestUnifiedQwen3HiCachePP, TestUnifiedQwen3HiCachePPL3 |
| [test/registered/radix_cache/unified_radix_tree/test_unified_radix_cache_kl_cp.py :L19-L43](../../../../OSS/sglang/test/registered/radix_cache/unified_radix_tree/test_unified_radix_cache_kl_cp.py#L19-L43) | .py | defines: TestUnifiedQwen3HiCacheCP |
| [test/registered/radix_cache/unified_radix_tree/test_unified_radix_cache_kl_dcp.py :L39-L63](../../../../OSS/sglang/test/registered/radix_cache/unified_radix_tree/test_unified_radix_cache_kl_dcp.py#L39-L63) | .py | doc: HiCache L2 under decode context parallelism (DCP) + UnifiedRadixCache. defines: TestUnifiedKimiLinearDcpHiCache |
| [test/registered/radix_cache/unified_radix_tree/test_unified_radix_cache_kl_dsv4.py :L31-L55](../../../../OSS/sglang/test/registered/radix_cache/unified_radix_tree/test_unified_radix_cache_kl_dsv4.py#L31-L55) | .py | defines: _assert_dsv4_decode_cached_tokens, TestUnifiedDeepSeekV4FlashHiCache, TestUnifiedDeepSeekV4FlashHiCachePageFirstDirect, TestUnifiedDeepSeekV4FlashHiCacheL3, TestUnifiedDeepSeekV4Fl… |
| [test/registered/radix_cache/unified_radix_tree/test_unified_radix_cache_kl_dsv4_pp.py :L10-L24](../../../../OSS/sglang/test/registered/radix_cache/unified_radix_tree/test_unified_radix_cache_kl_dsv4_pp.py#L10-L24) | .py | defines: TestUnifiedDeepSeekV4FlashHiCachePP4TP2 |
| [test/registered/radix_cache/unified_radix_tree/test_unified_radix_cache_kl_full.py :L21-L45](../../../../OSS/sglang/test/registered/radix_cache/unified_radix_tree/test_unified_radix_cache_kl_full.py#L21-L45) | .py | defines: TestUnifiedFullRadixCache, TestRustUnifiedFullRadixCache |
| [test/registered/radix_cache/unified_radix_tree/test_unified_radix_cache_kl_glm52.py :L27-L51](../../../../OSS/sglang/test/registered/radix_cache/unified_radix_tree/test_unified_radix_cache_kl_glm52.py#L27-L51) | .py | doc: UnifiedRadixTree + HiCache accuracy tests for GLM-5.2. defines: TestGLM5UnifiedRadixCacheL3Accuracy |
| [test/registered/radix_cache/unified_radix_tree/test_unified_radix_cache_kl_glm53_bcg.py :L51-L75](../../../../OSS/sglang/test/registered/radix_cache/unified_radix_tree/test_unified_radix_cache_kl_glm53_bcg.py#L51-L75) | .py | doc: GLM-5.3 Flash KL regression for KDA prefill graphs and slow HiCache loads. defines: _random_suffixes, TestUnifiedGLM53HiCacheSlowLoadBCG |
| [test/registered/radix_cache/unified_radix_tree/test_unified_radix_cache_kl_hybrid_bitexact.py :L121-L145](../../../../OSS/sglang/test/registered/radix_cache/unified_radix_tree/test_unified_radix_cache_kl_hybrid_bitexact.py#L121-L145) | .py | doc: Bit-exact KL guards for the unified radix cache on a hybrid SWA + mamba model. defines: _random_suffixes, _base_args, _prefill_graph_count, TestUnifiedHybridBitExact, TestUnifiedHybrid… |
| [test/registered/radix_cache/unified_radix_tree/test_unified_radix_cache_kl_mamba.py :L32-L56](../../../../OSS/sglang/test/registered/radix_cache/unified_radix_tree/test_unified_radix_cache_kl_mamba.py#L32-L56) | .py | defines: TestUnifiedMambaRadixCache, TestUnifiedMambaHiCache, TestUnifiedMambaHiCacheL3 |
| [test/registered/radix_cache/unified_radix_tree/test_unified_radix_cache_kl_mimo.py :L29-L53](../../../../OSS/sglang/test/registered/radix_cache/unified_radix_tree/test_unified_radix_cache_kl_mimo.py#L29-L53) | .py | doc: MiMo V2.5 HiCache host load-back accuracy regression test. defines: TestUnifiedMiMoHiCacheLoadBackKL |
| [test/registered/radix_cache/unified_radix_tree/test_unified_radix_cache_kl_swa.py :L19-L43](../../../../OSS/sglang/test/registered/radix_cache/unified_radix_tree/test_unified_radix_cache_kl_swa.py#L19-L43) | .py | defines: TestUnifiedSWARadixCache |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
