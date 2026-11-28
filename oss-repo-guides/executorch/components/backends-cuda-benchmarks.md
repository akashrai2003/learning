# Backends / Cuda / Benchmarks

**Repository:** ExecuTorch · **Pinned revision:** [`48afcd7b824eb6e1a8e82c5916699c9a0812fa28`](https://github.com/pytorch/executorch/tree/48afcd7b824eb6e1a8e82c5916699c9a0812fa28) · **Tracked files:** 5

## Component responsibility

This study unit covers `backends/cuda/benchmarks` and the files assigned below. Treat them as a module boundary: start with its public inputs or build entry, identify the graph/runtime/device state it owns, follow the call to the neighboring layer, then read the matching tests. The complete repository flow is in the [ExecuTorch traversal guide](../README.md).

## File-by-file map

Each tracked file is linked to a local code location when it has a readable declaration. The role/symbol cue gives you an entry point; read through callers, helpers, cleanup/error paths and the relevant test before marking a file understood.

| Tracked file | Entry symbol and role |
|---|---|
| [`backends/cuda/benchmarks/benchmark_moe.py#L45`](../../../../OSS/executorch/backends/cuda/benchmarks/benchmark_moe.py#L45) | Benchmark the Triton fused MoE kernel against eager and torch.compile baselines. **Symbols:** `_make_int4_weights` (L45), `_dequant_int4` (L67), `_run_eager` (L90), `_run_eager_vectorized` (L123), `_run_compiled` (L160), `_run_triton` (L189), `_run_triton_batched` (L224), `_max_abs_error` (L257). |
| [`backends/cuda/benchmarks/benchmark_sdpa.py#L53`](../../../../OSS/executorch/backends/cuda/benchmarks/benchmark_sdpa.py#L53) | Benchmark the Triton SDPA kernels against PyTorch SDPA backends at decode. **Symbols:** `run_standard` (L53), `run_splitk` (L57), `time_us` (L61), `measure_us` (L86), `_expand_kv` (L100), `_expand_mask` (L107), `_run_pytorch_default` (L113), `_make_pytorch_runner` (L119). |
| [`backends/cuda/benchmarks/conv/benchmark_depthwise.py#L93`](../../../../OSS/executorch/backends/cuda/benchmarks/conv/benchmark_depthwise.py#L93) | Benchmark triton::convolution on depthwise and few-channel grouped shapes **Symbols:** `Case` (L93), `groups` (L108), `representative_cases` (L112), `_same` (L119), `envelope_cases` (L124), `layout_cases` (L188), `extent_cases` (L203), `grouped_cases` (L241). |
| [`backends/cuda/benchmarks/conv/benchmark_implicit_gemm.py#L61`](../../../../OSS/executorch/backends/cuda/benchmarks/conv/benchmark_implicit_gemm.py#L61) | Benchmark the implicit-GEMM template of triton::convolution on dense **Symbols:** `Case` (L61), `Pad` (L79), `_case` (L86), `expand` (L99), `shape_cases` (L399), `_envelope_geometries` (L413), `envelope_cases` (L480), `boundary_cases` (L497). |
| [`backends/cuda/benchmarks/gemm/benchmark_linear.py#L52`](../../../../OSS/executorch/backends/cuda/benchmarks/gemm/benchmark_linear.py#L52) | Benchmark triton::linear on strict FP32 ``x @ weight.T + bias`` against what **Symbols:** `Case` (L52), `shape_cases` (L84), `envelope_cases` (L88), `short_rows_envelope_cases` (L98), `many_rows_envelope_cases` (L108), `gemv_boundary_cases` (L118), `short_boundary_cases` (L133), `time_us` (L150). |

## How to learn this module

1. Identify the input contract: model graph, exported program, serialized buffer, runtime value, delegate request, build option, or test fixture.
2. Follow one representative operation through this module. Record data layout, dtype, device, memory ownership, error propagation, and whether control returns to Python, the portable runtime, or a delegated backend.
3. Pair implementation with its closest test and docs. For generated files, locate the generator; for binary/model artifacts, identify the producer and consumer.
4. Compare the local path with the repository-wide diagram in the [traversal guide](../README.md), then write one invariant and one smallest contribution-sized exercise. No build or test is run as part of this guide.

## Questions to answer

- Which layer owns this decision and which layer only executes it?
- What representation crosses the boundary, and who owns/frees each buffer?
- What fallback or error is selected when an operator/backend/target is unsupported?
- Which test demonstrates the behavior on the actual public or runtime path?

**Coverage ledger:** 5 Git-tracked paths at `48afcd7b824eb6e1a8e82c5916699c9a0812fa28` are assigned to this component. The ledger is not evidence that every source line or binary byte was reviewed.
