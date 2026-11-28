# Registered tests: kernels/benchmark/speculative

**Scope:** test/registered/kernels/benchmark/speculative · **Tracked files:** 3 · **Revision:** 0d311f2508d8

CI-registered behavior with hardware, model, stage and runtime-cost metadata. Read registration constants, fixtures, suite inclusion and source contract together.

## How the files collaborate

Tests define the observable boundary for their named subsystem. Start with registration metadata/fixtures and the assertion, then find the implementation under test; note skips, required accelerator, model assets, marks and cleanup. A passing test only covers the shapes, modes and platform it actually executes.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 3 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [test/registered/kernels/benchmark/speculative/bench_draft_sampling.py :L17-L41](../../../../OSS/sglang/test/registered/kernels/benchmark/speculative/bench_draft_sampling.py#L17-L41) | .py | doc: Benchmark the Gumbel-max draft sample: one-pass div_argmax vs clamp_min_ + division + argmax. defines: torch_sample, fused_sample, benchmark |
| [test/registered/kernels/benchmark/speculative/bench_dspark_markov_walk.py :L32-L56](../../../../OSS/sglang/test/registered/kernels/benchmark/speculative/bench_dspark_markov_walk.py#L32-L56) | .py | doc: One DSpark draft walk (gamma markov steps over [bs, gamma, V] base logits) per defines: _NoTpSync, _setup, _DefaultWalk, _default_walk, _int8_walk, benchmark |
| [test/registered/kernels/benchmark/speculative/bench_spec_topk1.py :L38-L62](../../../../OSS/sglang/test/registered/kernels/benchmark/speculative/bench_spec_topk1.py#L38-L62) | .py | doc: Benchmark CUDA topk=1 speculative decoding helpers. defines: make_logits, make_draft_case, make_chain_case, eager_draft_topk1_postprocess, fused_draft_topk1_postprocess, eager_chain_ma… |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
