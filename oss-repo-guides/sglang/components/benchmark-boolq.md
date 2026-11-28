# benchmark: boolq

**Scope:** benchmark/boolq · **Tracked files:** 4 · **Revision:** 0d311f2508d8

Benchmark harnesses measure selected layers of the system; read workload, warmup, synchronization, device placement and result schema.

## How the files collaborate

Trace workload construction → warmup → timed region → synchronization → aggregation/output. Identify whether the result includes tokenization, queueing, prefill, decode, streaming and transport; benchmark comparisons are meaningful only when workload, model and measurement boundary match.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 4 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [benchmark/boolq/README.md :L1-L19](../../../../OSS/sglang/benchmark/boolq/README.md#L1-L19) | .md | Headings: Download data; Convert parquet to json; Run benchmark; Benchmark sglang |
| [benchmark/boolq/bench_sglang.py :L15-L39](../../../../OSS/sglang/benchmark/boolq/bench_sglang.py#L15-L39) | .py | defines: get_example, few_shot_examples, main |
| [benchmark/boolq/convert_parquet_to_json.py :L6-L28](../../../../OSS/sglang/benchmark/boolq/convert_parquet_to_json.py#L6-L28) | .py | defines: convert_parquet_to_json |
| [benchmark/boolq/parquet_to_json.sh :L1-L25](../../../../OSS/sglang/benchmark/boolq/parquet_to_json.sh#L1-L25) | .sh | .sh file; use component purpose and neighboring imports/build rules/tests to assign exact role. |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
