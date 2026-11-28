# benchmark: bench linear attention

**Scope:** benchmark/bench_linear_attention · **Tracked files:** 10 · **Revision:** 0d311f2508d8

Benchmark harnesses measure selected layers of the system; read workload, warmup, synchronization, device placement and result schema.

## How the files collaborate

Trace workload construction → warmup → timed region → synchronization → aggregation/output. Identify whether the result includes tokenization, queueing, prefill, decode, streaming and transport; benchmark comparisons are meaningful only when workload, model and measurement boundary match.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 10 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [benchmark/bench_linear_attention/bench_cutedsl_kda_decode.py :L29-L53](../../../../OSS/sglang/benchmark/bench_linear_attention/bench_cutedsl_kda_decode.py#L29-L53) | .py | doc: Benchmark & Correctness: CuTe DSL KDA Decode vs Triton KDA Decode. defines: make_inputs, run_baseline, run_cutedsl, run_prefill_then_decode_baseline, run_prefill_then_decode_cutedsl, _… |
| [benchmark/bench_linear_attention/bench_fused_gate_cumsum.py :L32-L56](../../../../OSS/sglang/benchmark/bench_linear_attention/bench_fused_gate_cumsum.py#L32-L56) | .py | doc: Benchmark: Fused Gate+Cumsum vs Separate Gate + Cumsum. defines: make_inputs, run_ref, run_fused, verify_correctness, bench_shape, main |
| [benchmark/bench_linear_attention/bench_gdn_decode.py :L44-L68](../../../../OSS/sglang/benchmark/bench_linear_attention/bench_gdn_decode.py#L44-L68) | .py | doc: Benchmark & Correctness: GDN Packed Decode vs Baseline Decode. defines: make_inputs, run_baseline, run_packed, check_correctness, bench_shape, run_correctness, run_benchmark, main |
| [benchmark/bench_linear_attention/bench_gdn_prefill.py :L42-L66](../../../../OSS/sglang/benchmark/bench_linear_attention/bench_gdn_prefill.py#L42-L66) | .py | doc: Benchmark & Correctness: Triton GDN vs FlashInfer GDN (prefill). defines: make_k_contiguous, gdn_flops, gdn_bytes, make_inputs, run_triton, run_flashinfer, check_shape, bench_shape … |
| [benchmark/bench_linear_attention/bench_gdn_prefill_cutedsl.py :L43-L67](../../../../OSS/sglang/benchmark/bench_linear_attention/bench_gdn_prefill_cutedsl.py#L43-L67) | .py | doc: Benchmark & Correctness: Triton GDN vs CuTeDSL GDN (prefill, SM100 Blackwell). defines: make_k_contiguous, gdn_flops, gdn_bytes, make_inputs, run_triton, run_cutedsl, check_shape, benc… |
| [benchmark/bench_linear_attention/bench_gdn_qkv_split.py :L18-L42](../../../../OSS/sglang/benchmark/bench_linear_attention/bench_gdn_qkv_split.py#L18-L42) | .py | defines: parse_args, make_non_contiguous_view, split_reference, benchmark, check_close, run_case, main |
| [benchmark/bench_linear_attention/bench_int8_checkpoint_reuse.py :L57-L81](../../../../OSS/sglang/benchmark/bench_linear_attention/bench_int8_checkpoint_reuse.py#L57-L81) | .py | doc: Benchmark: int8 linear-attention checkpoint pool — prefix-reuse capacity & latency. defines: make_prefix, make_suffix, main |
| [benchmark/bench_linear_attention/bench_kda_decode.py :L37-L61](../../../../OSS/sglang/benchmark/bench_linear_attention/bench_kda_decode.py#L37-L61) | .py | doc: Benchmark & Correctness: KDA Packed Decode vs Baseline Decode. defines: make_inputs, run_baseline, run_packed, run_helion, check_correctness, bench_shape, run_correctness, run_benchmar… |
| [benchmark/bench_linear_attention/bench_kda_flashinfer_mtp.py :L37-L61](../../../../OSS/sglang/benchmark/bench_linear_attention/bench_kda_flashinfer_mtp.py#L37-L61) | .py | doc: Benchmark & Correctness: FlashInfer KDA (SM100) vs Triton KDA — decode & MTP verify. defines: _make_flashinfer_kernel, make_decode_inputs, make_verify_inputs, call_decode, call_helion,… |
| [benchmark/bench_linear_attention/bench_kda_prefill_cutedsl.py :L58-L82](../../../../OSS/sglang/benchmark/bench_linear_attention/bench_kda_prefill_cutedsl.py#L58-L82) | .py | doc: Benchmark & Correctness: Triton KDA vs CuTeDSL KDA (prefill, SM100 Blackwell). defines: _l2norm, kda_flops, kda_bytes, make_inputs, run_recurrent, cutedsl_buffers, run_cutedsl_pipeline… |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
