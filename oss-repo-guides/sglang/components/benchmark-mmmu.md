# benchmark: mmmu

**Scope:** benchmark/mmmu · **Tracked files:** 6 · **Revision:** 0d311f2508d8

Benchmark harnesses measure selected layers of the system; read workload, warmup, synchronization, device placement and result schema.

## How the files collaborate

Trace workload construction → warmup → timed region → synchronization → aggregation/output. Identify whether the result includes tokenization, queueing, prefill, decode, streaming and transport; benchmark comparisons are meaningful only when workload, model and measurement boundary match.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 6 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [benchmark/mmmu/README.md :L1-L25](../../../../OSS/sglang/benchmark/mmmu/README.md#L1-L25) | .md | Headings: Run evaluation; Evaluate sglang; Launch server with LoRA enabled; Apply LoRA adapter during inferencing; Evaluate HF |
| [benchmark/mmmu/bench_hf.py :L18-L42](../../../../OSS/sglang/benchmark/mmmu/bench_hf.py#L18-L42) | .py | defines: eval_mmmu |
| [benchmark/mmmu/bench_sglang.py :L43-L67](../../../../OSS/sglang/benchmark/mmmu/bench_sglang.py#L43-L67) | .py | doc: Bench the sglang-hosted vLM with benchmark MMMU defines: RequestFuncOutput, async_request_profile, _get_prefix_suffix, process_sample, process_sample_with_semaphore, eval_mmmu, parse_a… |
| [benchmark/mmmu/data_utils.py :L78-L102](../../../../OSS/sglang/benchmark/mmmu/data_utils.py#L78-L102) | .py | doc: Utils for data load, save, and process (e.g., prompt construction) defines: load_yaml, parse_img_path, process_single_sample, save_json, construct_prompt |
| [benchmark/mmmu/eval_utils.py :L28-L52](../../../../OSS/sglang/benchmark/mmmu/eval_utils.py#L28-L52) | .py | doc: Response Parsing and Evaluation for various models defines: EvalArgs, set_seed, prepare_samples, get_sampling_params, _parse_explicit_multi_choice_answer, parse_multi_choice_response, … |
| [benchmark/mmmu/prompt_format.yaml :L1-L15](../../../../OSS/sglang/benchmark/mmmu/prompt_format.yaml#L1-L15) | .yaml | Config sections/keys: task_instructions, multi_choice_example_format, short_ans_example_format, temperature |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
