# Registered tests: kernels/benchmark/attention

**Scope:** test/registered/kernels/benchmark/attention · **Tracked files:** 22 · **Revision:** 0d311f2508d8

CI-registered behavior with hardware, model, stage and runtime-cost metadata. Read registration constants, fixtures, suite inclusion and source contract together.

## How the files collaborate

Tests define the observable boundary for their named subsystem. Start with registration metadata/fixtures and the assertion, then find the implementation under test; note skips, required accelerator, model assets, marks and cleanup. A passing test only covers the shapes, modes and platform it actually executes.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 22 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [test/registered/kernels/benchmark/attention/bench_clamp_position.py :L29-L53](../../../../OSS/sglang/test/registered/kernels/benchmark/attention/bench_clamp_position.py#L29-L53) | .py | defines: _torch_clamp_position, benchmark |
| [test/registered/kernels/benchmark/attention/bench_concat_mla.py :L33-L57](../../../../OSS/sglang/test/registered/kernels/benchmark/attention/bench_concat_mla.py#L33-L57) | .py | defines: aot_concat_mla_k, jit_concat_mla_k, torch_concat_mla_k, aot_concat_mla_absorb_q, jit_concat_mla_absorb_q, torch_concat_mla_absorb_q, _create_concat_mla_k_data, bench_concat_mla_k … |
| [test/registered/kernels/benchmark/attention/bench_dsa_prefill_fp4_indexer.py :L16-L40](../../../../OSS/sglang/test/registered/kernels/benchmark/attention/bench_dsa_prefill_fp4_indexer.py#L16-L40) | .py | doc: The fp4 DSA prefill indexer (candidate slab) against today's path, DeepGEMM bf16 logits defines: make_inputs, ours, deep_gemm_deep_select, benchmark |
| [test/registered/kernels/benchmark/attention/bench_dsa_prefill_fp8_indexer.py :L44-L68](../../../../OSS/sglang/test/registered/kernels/benchmark/attention/bench_dsa_prefill_fp8_indexer.py#L44-L68) | .py | doc: FP8 DSA prefill indexer candidate filter vs DeepGEMM `fp8_mqa_logits` defines: benchmark |
| [test/registered/kernels/benchmark/attention/bench_dsa_prefill_topk_candidates.py :L16-L40](../../../../OSS/sglang/test/registered/kernels/benchmark/attention/bench_dsa_prefill_topk_candidates.py#L16-L40) | .py | doc: Benchmark of the prefill DSA candidate top-k: fp32 vs bf16 slabs, on GLM-like defines: make_inputs, benchmark |
| [test/registered/kernels/benchmark/attention/bench_dsa_triton_sparse_mla_prefill.py :L34-L58](../../../../OSS/sglang/test/registered/kernels/benchmark/attention/bench_dsa_triton_sparse_mla_prefill.py#L34-L58) | .py | doc: Benchmark the fused Triton sparse-MLA prefill against the kernels the DSA defines: _flashmla_runnable, _make_inputs, bench_dsa_triton_sparse_mla_prefill |
| [test/registered/kernels/benchmark/attention/bench_dsv4_c2_decode.py :L50-L74](../../../../OSS/sglang/test/registered/kernels/benchmark/attention/bench_dsv4_c2_decode.py#L50-L74) | .py | doc: Benchmark the fused ratio-2 decode compressor (``c2_decode_norm_rope_store``). defines: benchmark |
| [test/registered/kernels/benchmark/attention/bench_dsv4_c4_indexer_rowgroup_hip.py :L54-L78](../../../../OSS/sglang/test/registered/kernels/benchmark/attention/bench_dsv4_c4_indexer_rowgroup_hip.py#L54-L78) | .py | doc: DeepSeek-V4 C4 FP4 indexer logits on gfx950: the schedule kernels against AITER's defines: _graph_time_us, _case, _logits, bench, main |
| [test/registered/kernels/benchmark/attention/bench_dsv4_fp4_indexer.py :L38-L62](../../../../OSS/sglang/test/registered/kernels/benchmark/attention/bench_dsv4_fp4_indexer.py#L38-L62) | .py | defines: _pack_fp8_cache, _pack_fp4_cache, _make_case, benchmark |
| [test/registered/kernels/benchmark/attention/bench_fp4_index_logits.py :L20-L44](../../../../OSS/sglang/test/registered/kernels/benchmark/attention/bench_fp4_index_logits.py#L20-L44) | .py | defines: index_topk, benchmark |
| [test/registered/kernels/benchmark/attention/bench_fused_qknorm_rope.py :L92-L116](../../../../OSS/sglang/test/registered/kernels/benchmark/attention/bench_fused_qknorm_rope.py#L92-L116) | .py | doc: Benchmark: fused_qknorm_rope JIT vs AOT (sgl_kernel) defines: bench_fused_qknorm_rope, bench_fused_qknorm_rope_production, calculate_diff |
| [test/registered/kernels/benchmark/attention/bench_kimi_k3_kda_decode.py :L16-L40](../../../../OSS/sglang/test/registered/kernels/benchmark/attention/bench_kimi_k3_kda_decode.py#L16-L40) | .py | doc: Allocation-free microbenchmark for the Kimi-K3 fused f_b + KDA decode. defines: main |
| [test/registered/kernels/benchmark/attention/bench_minimax_decode_topk.py :L33-L57](../../../../OSS/sglang/test/registered/kernels/benchmark/attention/bench_minimax_decode_topk.py#L33-L57) | .py | doc: Benchmark: MiniMax-M3 single-stage radix-select decode topk (JIT CUDA) vs the defines: _triton_2stage, _jit, benchmark |
| [test/registered/kernels/benchmark/attention/bench_minimax_qknorm_rope.py :L24-L48](../../../../OSS/sglang/test/registered/kernels/benchmark/attention/bench_minimax_qknorm_rope.py#L24-L48) | .py | doc: Benchmark: fused MiniMax-M3 Gemma-RMSNorm + partial NeoX RoPE (1 in-place defines: _cache, _unfused, _fused, benchmark, _combined_one, _combined_two, benchmark_combined, _fp8_cast_afte… |
| [test/registered/kernels/benchmark/attention/bench_mla_kv_pack_quantize_fp8.py :L30-L54](../../../../OSS/sglang/test/registered/kernels/benchmark/attention/bench_mla_kv_pack_quantize_fp8.py#L30-L54) | .py | doc: Bench the hybrid ``mla_kv_pack_quantize_fp8`` against an inlined naive Triton baseline. defines: _triton_mla_kv_pack_quantize_fp8_kernel, _triton_pack, benchmark |
| [test/registered/kernels/benchmark/attention/bench_online_c128_mtp.py :L44-L68](../../../../OSS/sglang/test/registered/kernels/benchmark/attention/bench_online_c128_mtp.py#L44-L68) | .py | doc: Benchmark online c128 MTP write-prefix kernel. defines: BenchmarkCase, round_up_div, make_seq_lens, make_req_to_token, make_case, call_write_prefix, benchmark |
| [test/registered/kernels/benchmark/attention/bench_qk_norm_rope.py :L17-L41](../../../../OSS/sglang/test/registered/kernels/benchmark/attention/bench_qk_norm_rope.py#L17-L41) | .py | defines: prepare, benchmark |
| [test/registered/kernels/benchmark/attention/bench_qsa_sparse_decode.py :L31-L55](../../../../OSS/sglang/test/registered/kernels/benchmark/attention/bench_qsa_sparse_decode.py#L31-L55) | .py | doc: Benchmark: QSA sparse decode attention on gfx950. defines: _flydsl_available, _fused_flydsl, _gather_triton, benchmark |
| [test/registered/kernels/benchmark/attention/bench_rope.py :L25-L49](../../../../OSS/sglang/test/registered/kernels/benchmark/attention/bench_rope.py#L25-L49) | .py | defines: create_cos_sin_cache, flashinfer_rope, sglang_pos_enc_rope, sglang_fused_rope, jit_rope_then_store, jit_fused_rope_store, benchmark, benchmark_store |
| [test/registered/kernels/benchmark/attention/bench_sparse_mla_q8kv8_prefill_sm90.py :L50-L74](../../../../OSS/sglang/test/registered/kernels/benchmark/attention/bench_sparse_mla_q8kv8_prefill_sm90.py#L50-L74) | .py | defines: _sm90_available, _make_indices, _make_q16_inputs, _make_q8_inputs, bench_sparse_mla_q8kv8_prefill_sm90 |
| [test/registered/kernels/benchmark/attention/bench_topk.py :L29-L53](../../../../OSS/sglang/test/registered/kernels/benchmark/attention/bench_topk.py#L29-L53) | .py | defines: _make_inputs, _build_paged_fn, _build_ragged_fn, benchmark_paged, benchmark_ragged, _make_packed_inputs, benchmark_packed |
| [test/registered/kernels/benchmark/attention/bench_unlimited_ocr_dash_decode.py :L39-L63](../../../../OSS/sglang/test/registered/kernels/benchmark/attention/bench_unlimited_ocr_dash_decode.py#L39-L63) | .py | doc: Benchmark: Unlimited-OCR v2 DASH decode hot path per layer -- tail page defines: _decode_state, _route, _attend, _graph, benchmark |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
