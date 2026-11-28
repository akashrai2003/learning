# Registered tests: kernels/ops/attention/qsa

**Scope:** test/registered/kernels/ops/attention/qsa · **Tracked files:** 9 · **Revision:** 0d311f2508d8

CI-registered behavior with hardware, model, stage and runtime-cost metadata. Read registration constants, fixtures, suite inclusion and source contract together.

## How the files collaborate

Treat each wrapper as the semantic boundary: establish shape/stride/dtype/device constraints, locate dispatch and capability checks, follow JIT/AOT implementation, compare against an independent reference test, then benchmark the same selected branch. Do not infer kernel coverage from the operation filename alone.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 9 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [test/registered/kernels/ops/attention/qsa/test_qsa.py :L51-L75](../../../../OSS/sglang/test/registered/kernels/ops/attention/qsa/test_qsa.py#L51-L75) | .py | defines: test_qsa_chunk_prefill_accepts_fp8_cached_prefix, test_is_sm120_matches_exact_capability, test_is_sm121_matches_exact_capability, test_qsa_trtllm_sparse_decode_arch_gate, test_qsa_… |
| [test/registered/kernels/ops/attention/qsa/test_qsa_determinism.py :L26-L50](../../../../OSS/sglang/test/registered/kernels/ops/attention/qsa/test_qsa_determinism.py#L26-L50) | .py | defines: batch_invariant_mode, test_qsa_topk_ragged_ties_and_graph, test_qsa_decode_topk_repeatability, test_qsa_prefill_batch_invariance |
| [test/registered/kernels/ops/attention/qsa/test_qsa_flydsl_decode.py :L22-L46](../../../../OSS/sglang/test/registered/kernels/ops/attention/qsa/test_qsa_flydsl_decode.py#L22-L46) | .py | doc: QwenSparseAttnBackend wiring of AITER's fused FlyDSL QSA sparse decode (gfx950). defines: _gfx950_available, _make_inputs, test_backend_decode_matches_triton_fallback |
| [test/registered/kernels/ops/attention/qsa/test_qsa_fused_kv_prepare.py :L31-L55](../../../../OSS/sglang/test/registered/kernels/ops/attention/qsa/test_qsa_fused_kv_prepare.py#L31-L55) | .py | defines: test_fused_kv_prepare, test_qsa_pool_routes_to_fused_prepare, test_fused_block_expansion, test_fused_block_expansion_writes_only_visible_pages, test_block_indices_expand_on_attenti… |
| [test/registered/kernels/ops/attention/qsa/test_qsa_hicache.py :L35-L59](../../../../OSS/sglang/test/registered/kernels/ops/attention/qsa/test_qsa_hicache.py#L35-L59) | .py | doc: Exercise real QSA host transfers and File L3 with reordered physical pages. defines: build_indexer_host, make_device_pool, pools, slots, compressed_slots, test_qsa_host_roundtrip_and_c… |
| [test/registered/kernels/ops/attention/qsa/test_qsa_indexer.py :L33-L57](../../../../OSS/sglang/test/registered/kernels/ops/attention/qsa/test_qsa_indexer.py#L33-L57) | .py | doc: Fused QSA indexer-prep kernels must match the eager indexer path bit-for-bit, defines: runtime_context, _make_config, _make_rotary, _make_indexer, FakePool, assert_bit_comparable, asse… |
| [test/registered/kernels/ops/attention/qsa/test_qsa_npu.py :L26-L50](../../../../OSS/sglang/test/registered/kernels/ops/attention/qsa/test_qsa_npu.py#L26-L50) | .py | doc: NPU QSA selection, KV layout and graph metadata updates. defines: runtime_context, _index_keys, _check_selected, test_qwen38_packed_prefill_selection, test_qsa_graph_request_updates, t… |
| [test/registered/kernels/ops/attention/qsa/test_qsa_rocm.py :L23-L47](../../../../OSS/sglang/test/registered/kernels/ops/attention/qsa/test_qsa_rocm.py#L23-L47) | .py | doc: ROCm coverage for the QSA packed-varlen decode fallback. defines: _fake_aiter, test_qsa_hip_resolves_aiter_varlen_kernel, test_qsa_hip_without_aiter_falls_through_to_flash_attn, test_q… |
| [test/registered/kernels/ops/attention/qsa/test_qsa_strided_zero_fill.py :L35-L59](../../../../OSS/sglang/test/registered/kernels/ops/attention/qsa/test_qsa_strided_zero_fill.py#L35-L59) | .py | doc: Regression test for the QSA strided sparse-decode scratch zero-fill. defines: test_strided_gather_zero_fills_tail, test_compact_gather_unchanged, test_strided_gather_addresses_pool_bey… |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
