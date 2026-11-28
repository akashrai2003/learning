# Registered tests: kernels/benchmark/kvcache

**Scope:** test/registered/kernels/benchmark/kvcache · **Tracked files:** 7 · **Revision:** 0d311f2508d8

CI-registered behavior with hardware, model, stage and runtime-cost metadata. Read registration constants, fixtures, suite inclusion and source contract together.

## How the files collaborate

Tests define the observable boundary for their named subsystem. Start with registration metadata/fixtures and the assertion, then find the implementation under test; note skips, required accelerator, model assets, marks and cleanup. A passing test only covers the shapes, modes and platform it actually executes.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 7 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [test/registered/kernels/benchmark/kvcache/bench_fused_fp8_qkv_kv_cache.py :L15-L39](../../../../OSS/sglang/test/registered/kernels/benchmark/kvcache/bench_fused_fp8_qkv_kv_cache.py#L15-L39) | .py | defines: fused_qkv, fused_kv_only, benchmark |
| [test/registered/kernels/benchmark/kvcache/bench_hicache.py :L46-L70](../../../../OSS/sglang/test/registered/kernels/benchmark/kvcache/bench_hicache.py#L46-L70) | .py | doc: Benchmark for HiCache JIT kernel performance. defines: HiCacheCache, gen_indices, sglang_aot_transfer_one, sglang_jit_transfer_one, sglang_aot_transfer_all, sglang_jit_transfer_all, sg… |
| [test/registered/kernels/benchmark/kvcache/bench_hisparse.py :L46-L70](../../../../OSS/sglang/test/registered/kernels/benchmark/kvcache/bench_hisparse.py#L46-L70) | .py | defines: _make_top_k_tokens, _miss_tokens_per_req, _build_inputs, _time_kernel, _time_planned_copy, benchmark_latency, benchmark_planned_copy_latency |
| [test/registered/kernels/benchmark/kvcache/bench_hisparse_spec.py :L38-L62](../../../../OSS/sglang/test/registered/kernels/benchmark/kvcache/bench_hisparse_spec.py#L38-L62) | .py | defines: _BenchmarkState, _make_top_k_tokens, _make_cache_index, _build_state, _run_spec_layer, _run_four_full_layers, _run_planned_copies, _run_lru_step … |
| [test/registered/kernels/benchmark/kvcache/bench_minimax_store_kv_index.py :L22-L46](../../../../OSS/sglang/test/registered/kernels/benchmark/kvcache/bench_minimax_store_kv_index.py#L22-L46) | .py | doc: Benchmark: fused MiniMax-M3 KV + index cache store (1 launch) vs the separate defines: _separate, _fused, benchmark |
| [test/registered/kernels/benchmark/kvcache/bench_set_mla_kv_buffer.py :L33-L57](../../../../OSS/sglang/test/registered/kernels/benchmark/kvcache/bench_set_mla_kv_buffer.py#L33-L57) | .py | doc: Benchmark the set_mla_kv_buffer dispatcher. defines: _triton_baseline, benchmark |
| [test/registered/kernels/benchmark/kvcache/bench_store_cache.py :L19-L43](../../../../OSS/sglang/test/registered/kernels/benchmark/kvcache/bench_store_cache.py#L19-L43) | .py | defines: torch_compile_store_cache, torch_streams_store_cache, benchmark, benchmark_asymmetric |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
