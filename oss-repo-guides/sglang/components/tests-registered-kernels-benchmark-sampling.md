# Registered tests: kernels/benchmark/sampling

**Scope:** test/registered/kernels/benchmark/sampling · **Tracked files:** 5 · **Revision:** 0d311f2508d8

CI-registered behavior with hardware, model, stage and runtime-cost metadata. Read registration constants, fixtures, suite inclusion and source contract together.

## How the files collaborate

Tests define the observable boundary for their named subsystem. Start with registration metadata/fixtures and the assertion, then find the implementation under test; note skips, required accelerator, model assets, marks and cleanup. A passing test only covers the shapes, modes and platform it actually executes.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 5 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [test/registered/kernels/benchmark/sampling/bench_argmax.py :L16-L40](../../../../OSS/sglang/test/registered/kernels/benchmark/sampling/bench_argmax.py#L16-L40) | .py | defines: torch_argmax, _argmax_partial_kernel, _argmax_final_kernel, triton_argmax, benchmark |
| [test/registered/kernels/benchmark/sampling/bench_draft_sample_fused.py :L13-L37](../../../../OSS/sglang/test/registered/kernels/benchmark/sampling/bench_draft_sample_fused.py#L13-L37) | .py | defines: fused, stock, softmax_only, benchmark |
| [test/registered/kernels/benchmark/sampling/bench_renorm.py :L17-L41](../../../../OSS/sglang/test/registered/kernels/benchmark/sampling/bench_renorm.py#L17-L41) | .py | defines: torch_top_k_renorm_probs, torch_top_p_renorm_probs, calculate_diff_top_k_renorm, calculate_diff_top_p_renorm, benchmark_top_k_renorm, benchmark_top_p_renorm |
| [test/registered/kernels/benchmark/sampling/bench_softmax.py :L16-L40](../../../../OSS/sglang/test/registered/kernels/benchmark/sampling/bench_softmax.py#L16-L40) | .py | defines: jit_softmax, torch_softmax, cake_softmax, benchmark |
| [test/registered/kernels/benchmark/sampling/bench_synthid.py :L25-L49](../../../../OSS/sglang/test/registered/kernels/benchmark/sampling/bench_synthid.py#L25-L49) | .py | doc: Compare SynthID sampling through the logits transform and a stock sampler defines: benchmark_stochastic |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
