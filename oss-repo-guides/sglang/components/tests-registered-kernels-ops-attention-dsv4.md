# Registered tests: kernels/ops/attention/dsv4

**Scope:** test/registered/kernels/ops/attention/dsv4 · **Tracked files:** 10 · **Revision:** 0d311f2508d8

CI-registered behavior with hardware, model, stage and runtime-cost metadata. Read registration constants, fixtures, suite inclusion and source contract together.

## How the files collaborate

Treat each wrapper as the semantic boundary: establish shape/stride/dtype/device constraints, locate dispatch and capability checks, follow JIT/AOT implementation, compare against an independent reference test, then benchmark the same selected branch. Do not infer kernel coverage from the operation filename alone.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 10 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [test/registered/kernels/ops/attention/dsv4/test_c2_prefill_ring.py :L40-L64](../../../../OSS/sglang/test/registered/kernels/ops/attention/dsv4/test_c2_prefill_ring.py#L40-L64) | .py | doc: The ratio-2 compressor's eager-extend path against its decode path. defines: _fused_c2_device, Stream, _make_inputs, _row_tensors, TestC2PrefillRing |
| [test/registered/kernels/ops/attention/dsv4/test_compact_attention_hip.py :L21-L45](../../../../OSS/sglang/test/registered/kernels/ops/attention/dsv4/test_compact_attention_hip.py#L21-L45) | .py | doc: `compact_attention_hip` against a torch softmax-with-sink over the dequantized pages. defines: _cache, _dequant, TestCompactAttentionHip |
| [test/registered/kernels/ops/attention/dsv4/test_dsv41_compact_verify.py :L25-L49](../../../../OSS/sglang/test/registered/kernels/ops/attention/dsv4/test_dsv41_compact_verify.py#L25-L49) | .py | doc: DeepSeek-V4.1 per-token request lookups under compact (packed) target verify. defines: make_hasher, verify_batch, packed_layout, packed_inputs, TestEngramCompactVerify, TestTokenReqInd… |
| [test/registered/kernels/ops/attention/dsv4/test_dsv41_decode_glue_hip.py :L48-L72](../../../../OSS/sglang/test/registered/kernels/ops/attention/dsv4/test_dsv41_decode_glue_hip.py#L48-L72) | .py | doc: The V4.1 HIP decode glue is bitwise the torch chains it replaces and selects within each row's reach. defines: index_slots, reference_position_mask, candidate_block_ids_to_mask, ids_to… |
| [test/registered/kernels/ops/attention/dsv4/test_flashmla_v41.py :L28-L52](../../../../OSS/sglang/test/registered/kernels/ops/attention/dsv4/test_flashmla_v41.py#L28-L52) | .py | doc: The current FlashMLA V4.1 kernels on the interleaved caches against the defines: paged_view, unpack_mega_output, reference_attention, Case, TestFlashMLAV41 |
| [test/registered/kernels/ops/attention/dsv4/test_flydsl_v4nm_decode.py :L55-L79](../../../../OSS/sglang/test/registered/kernels/ops/attention/dsv4/test_flydsl_v4nm_decode.py#L55-L79) | .py | doc: In-tree FlyDSL v4 nm MLA decode (ROCm/aiter#5882 copy, gfx950) vs an fp64 reference. defines: _cuda_default_device, pack_rows, dequant_rows, make_inputs, run_torch, inv_rope, rope_freq… |
| [test/registered/kernels/ops/attention/dsv4/test_index_score_reduce.py :L18-L42](../../../../OSS/sglang/test/registered/kernels/ops/attention/dsv4/test_index_score_reduce.py#L18-L42) | .py | doc: Bit-exact CUDA coverage for the BF16 prefill indexer score epilogue. defines: TestReduceHeadScoresCPU, TestReduceHeadScoresCUDA |
| [test/registered/kernels/ops/attention/dsv4/test_mega_attention.py :L42-L66](../../../../OSS/sglang/test/registered/kernels/ops/attention/dsv4/test_mega_attention.py#L42-L66) | .py | defines: unpack_output, paged_view, TestMegaAttention, pack_query_reference, _MegaQueryLayer, mega_backend, poison_allocator, forward … |
| [test/registered/kernels/ops/attention/dsv4/test_swapab_attention.py :L24-L48](../../../../OSS/sglang/test/registered/kernels/ops/attention/dsv4/test_swapab_attention.py#L24-L48) | .py | doc: V4 packed-page addressing, softmax/sink and dynamic graph replay checks. defines: make_cache, reference, TestSwapABAttention |
| [test/registered/kernels/ops/attention/dsv4/test_v41_kv_store.py :L54-L78](../../../../OSS/sglang/test/registered/kernels/ops/attention/dsv4/test_v41_kv_store.py#L54-L78) | .py | doc: Byte-exactness of the V4.1 (fp8 / fp4) FlashMLA KV cache store kernels. defines: _interleaved, rope_tail, token_rows, random_rows, reference_pages, _v41_store_kernels_available, TestV4… |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
