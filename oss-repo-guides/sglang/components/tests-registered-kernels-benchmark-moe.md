# Registered tests: kernels/benchmark/moe

**Scope:** test/registered/kernels/benchmark/moe · **Tracked files:** 8 · **Revision:** 0d311f2508d8

CI-registered behavior with hardware, model, stage and runtime-cost metadata. Read registration constants, fixtures, suite inclusion and source contract together.

## How the files collaborate

Tests define the observable boundary for their named subsystem. Start with registration metadata/fixtures and the assertion, then find the implementation under test; note skips, required accelerator, model assets, marks and cleanup. A passing test only covers the shapes, modes and platform it actually executes.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 8 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [test/registered/kernels/benchmark/moe/bench_fp8_per_token_to_per_tensor_quant.py :L30-L54](../../../../OSS/sglang/test/registered/kernels/benchmark/moe/bench_fp8_per_token_to_per_tensor_quant.py#L30-L54) | .py | doc: Benchmark the W4AFP8 DeepEP low-latency requant against its previous geometry. defines: _expected_m, _row_counts, _build, _tuned, _legacy_geometry, benchmark |
| [test/registered/kernels/benchmark/moe/bench_gguf_moe_weights.py :L17-L41](../../../../OSS/sglang/test/registered/kernels/benchmark/moe/bench_gguf_moe_weights.py#L17-L41) | .py | doc: Compare all-valid GGUF weighting with the original in-place product. defines: torch_weight, benchmark, benchmark_vector |
| [test/registered/kernels/benchmark/moe/bench_moe_finalize_fuse_shared.py :L25-L45](../../../../OSS/sglang/test/registered/kernels/benchmark/moe/bench_moe_finalize_fuse_shared.py#L25-L45) | .py | defines: benchmark |
| [test/registered/kernels/benchmark/moe/bench_moe_fused_gate.py :L18-L42](../../../../OSS/sglang/test/registered/kernels/benchmark/moe/bench_moe_fused_gate.py#L18-L42) | .py | defines: torch_router, benchmark |
| [test/registered/kernels/benchmark/moe/bench_moe_route_warp.py :L25-L49](../../../../OSS/sglang/test/registered/kernels/benchmark/moe/bench_moe_route_warp.py#L25-L49) | .py | defines: _triton, benchmark |
| [test/registered/kernels/benchmark/moe/bench_post_reorder_deepgemm.py :L18-L42](../../../../OSS/sglang/test/registered/kernels/benchmark/moe/bench_post_reorder_deepgemm.py#L18-L42) | .py | defines: _build, _new, benchmark |
| [test/registered/kernels/benchmark/moe/bench_shuffle_rows_with_scales.py :L41-L65](../../../../OSS/sglang/test/registered/kernels/benchmark/moe/bench_shuffle_rows_with_scales.py#L41-L65) | .py | defines: benchmark |
| [test/registered/kernels/benchmark/moe/bench_shuffle_weighted_sum.py :L19-L39](../../../../OSS/sglang/test/registered/kernels/benchmark/moe/bench_shuffle_weighted_sum.py#L19-L39) | .py | doc: Whole mapped reduction, with cold-L2 graph input/output rotation. defines: benchmark |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
