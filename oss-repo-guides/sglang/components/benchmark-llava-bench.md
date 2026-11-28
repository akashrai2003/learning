# benchmark: llava bench

**Scope:** benchmark/llava_bench · **Tracked files:** 7 · **Revision:** 0d311f2508d8

Benchmark harnesses measure selected layers of the system; read workload, warmup, synchronization, device placement and result schema.

## How the files collaborate

Trace workload construction → warmup → timed region → synchronization → aggregation/output. Identify whether the result includes tokenization, queueing, prefill, decode, streaming and transport; benchmark comparisons are meaningful only when workload, model and measurement boundary match.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 7 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [benchmark/llava_bench/README.md :L1-L25](../../../../OSS/sglang/benchmark/llava_bench/README.md#L1-L25) | .md | Headings: Download benchmark images; Other Dependency; Run benchmark; Benchmark sglang; Run with local models |
| [benchmark/llava_bench/bench_hf_llava_bench.sh :L1-L9](../../../../OSS/sglang/benchmark/llava_bench/bench_hf_llava_bench.sh#L1-L9) | .sh | .sh file; use component purpose and neighboring imports/build rules/tests to assign exact role. |
| [benchmark/llava_bench/bench_hf_mme.sh :L1-L9](../../../../OSS/sglang/benchmark/llava_bench/bench_hf_mme.sh#L1-L9) | .sh | .sh file; use component purpose and neighboring imports/build rules/tests to assign exact role. |
| [benchmark/llava_bench/bench_sglang.py :L17-L41](../../../../OSS/sglang/benchmark/llava_bench/bench_sglang.py#L17-L41) | .py | defines: image_qa, main |
| [benchmark/llava_bench/bench_sglang_mme.sh :L1-L2](../../../../OSS/sglang/benchmark/llava_bench/bench_sglang_mme.sh#L1-L2) | .sh | .sh file; use component purpose and neighboring imports/build rules/tests to assign exact role. |
| [benchmark/llava_bench/download_images.py :L1-L20](../../../../OSS/sglang/benchmark/llava_bench/download_images.py#L1-L20) | .py | Python implementation/support module; follow imports and callers. |
| [benchmark/llava_bench/questions.jsonl :L1-L25](../../../../OSS/sglang/benchmark/llava_bench/questions.jsonl#L1-L25) | .jsonl | .jsonl file; use component purpose and neighboring imports/build rules/tests to assign exact role. |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
