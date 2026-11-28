# benchmark: uno

**Scope:** benchmark/uno · **Tracked files:** 5 · **Revision:** 0d311f2508d8

Benchmark harnesses measure selected layers of the system; read workload, warmup, synchronization, device placement and result schema.

## How the files collaborate

Trace workload construction → warmup → timed region → synchronization → aggregation/output. Identify whether the result includes tokenization, queueing, prefill, decode, streaming and transport; benchmark comparisons are meaningful only when workload, model and measurement boundary match.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 5 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [benchmark/uno/README.md :L1-L25](../../../../OSS/sglang/benchmark/uno/README.md#L1-L25) | .md | Headings: UNO full-dataset math evaluation; Reproduce the H200 table; Other speculative decoders |
| [benchmark/uno/__init__.py :L1-L1](../../../../OSS/sglang/benchmark/uno/__init__.py#L1-L1) | .py | doc: Speculative-decoding benchmark utilities. |
| [benchmark/uno/math_data.py :L12-L36](../../../../OSS/sglang/benchmark/uno/math_data.py#L12-L36) | .py | doc: Pinned dataset preparation for speculative-decoding math evaluation. defines: BenchmarkConfig, get_benchmark, _load_dataset, _prepare_gsm8k, _prepare_math500, _prepare_aime, _prepare_a… |
| [benchmark/uno/math_grader.py :L15-L39](../../../../OSS/sglang/benchmark/uno/math_grader.py#L15-L39) | .py | doc: Minimal math scorer adapted from Nano-vLLM-UNO's Eval360 grader. defines: _require_math_verify, extract_last_boxed_content, _generation_list, _get_accuracy, _source_key, normalize_answ… |
| [benchmark/uno/run_math_eval.py :L36-L60](../../../../OSS/sglang/benchmark/uno/run_math_eval.py#L36-L60) | .py | doc: Run full-dataset AR or speculative-decoding math evaluation offline. defines: parse_args, _validate_args, _context_reserve, _model_ref, _read_jsonl, _first_value, _format_prompt, _prep… |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
