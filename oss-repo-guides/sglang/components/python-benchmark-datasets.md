# Python package: benchmark/datasets

**Scope:** python/sglang/benchmark/datasets · **Tracked files:** 13 · **Revision:** 0d311f2508d8

Installable Python package component; trace public API, runtime imports, packaging and nearest tests.

## How the files collaborate

Trace workload construction → warmup → timed region → synchronization → aggregation/output. Identify whether the result includes tokenization, queueing, prefill, decode, streaming and transport; benchmark comparisons are meaningful only when workload, model and measurement boundary match.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 13 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [python/sglang/benchmark/datasets/__init__.py :L36-L53](../../../../OSS/sglang/python/sglang/benchmark/datasets/__init__.py#L36-L53) | .py | defines: get_dataset |
| [python/sglang/benchmark/datasets/agentic_trace.py :L18-L42](../../../../OSS/sglang/python/sglang/benchmark/datasets/agentic_trace.py#L18-L42) | .py | defines: AgenticTraceDataset |
| [python/sglang/benchmark/datasets/common.py :L24-L48](../../../../OSS/sglang/python/sglang/benchmark/datasets/common.py#L24-L48) | .py | defines: DatasetRow, BaseDataset, compute_random_lens, get_available_tokens, gen_prompt_ids, gen_prompt, get_available_multimodal_text_tokens, gen_mm_prompt … |
| [python/sglang/benchmark/datasets/custom.py :L18-L42](../../../../OSS/sglang/python/sglang/benchmark/datasets/custom.py#L18-L42) | .py | defines: CustomDataset, sample_custom_requests |
| [python/sglang/benchmark/datasets/generated_shared_prefix.py :L24-L48](../../../../OSS/sglang/python/sglang/benchmark/datasets/generated_shared_prefix.py#L24-L48) | .py | defines: _zipf_group_probs, GeneratedSharedPrefixDataset, get_gen_prefix_cache_path, sample_generated_shared_prefix_requests |
| [python/sglang/benchmark/datasets/image.py :L23-L47](../../../../OSS/sglang/python/sglang/benchmark/datasets/image.py#L23-L47) | .py | defines: ImageDataset, parse_image_resolution, parse_random_image_resolution, create_mm_data_row, sample_image_requests |
| [python/sglang/benchmark/datasets/longbench_v2.py :L14-L38](../../../../OSS/sglang/python/sglang/benchmark/datasets/longbench_v2.py#L14-L38) | .py | defines: _format_prompt, LongBenchV2Dataset, sample_longbench_v2_requests |
| [python/sglang/benchmark/datasets/mmmu.py :L17-L41](../../../../OSS/sglang/python/sglang/benchmark/datasets/mmmu.py#L17-L41) | .py | defines: MMMUDataset, sample_mmmu_requests |
| [python/sglang/benchmark/datasets/mooncake.py :L20-L44](../../../../OSS/sglang/python/sglang/benchmark/datasets/mooncake.py#L20-L44) | .py | defines: MooncakeDataset, get_mooncake_request_over_time |
| [python/sglang/benchmark/datasets/openai_dataset.py :L13-L37](../../../../OSS/sglang/python/sglang/benchmark/datasets/openai_dataset.py#L13-L37) | .py | defines: OpenAIDataset, sample_openai_requests |
| [python/sglang/benchmark/datasets/random.py :L22-L46](../../../../OSS/sglang/python/sglang/benchmark/datasets/random.py#L22-L46) | .py | defines: RandomDataset, sample_random_requests |
| [python/sglang/benchmark/datasets/sharegpt.py :L21-L45](../../../../OSS/sglang/python/sglang/benchmark/datasets/sharegpt.py#L21-L45) | .py | defines: ShareGPTDataset, sample_sharegpt_requests |
| [python/sglang/benchmark/datasets/speed_bench.py :L27-L51](../../../../OSS/sglang/python/sglang/benchmark/datasets/speed_bench.py#L27-L51) | .py | doc: SPEED-Bench (nvidia/SPEED-Bench) dataset for the SGLang serving benchmark. defines: SpeedBenchDataset |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
