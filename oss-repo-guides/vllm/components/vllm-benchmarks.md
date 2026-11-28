# Vllm / Benchmarks

**Repository:** vLLM · **Pinned revision:** [`d9c167204953cfa654e512b96453524f756e64e6`](https://github.com/vllm-project/vllm/tree/d9c167204953cfa654e512b96453524f756e64e6) · **Tracked files:** 35

## Component responsibility

This guide groups the tracked files owned by `vllm/benchmarks` (or this directory’s direct files) into one study unit. Read the files as a connected subsystem: locate the public or local entry point, identify the state it creates and mutates, follow calls into adjacent components, and finish at the tests/build/configuration that enforce its contract. The repository-wide process and request path is in the [vLLM traversal README](../README.md).

## File-by-file map

Each row links to a real source line when the file has a discoverable declaration; the name/docstring note helps you choose what to read first. For every implementation file, continue beyond the first symbol to its callers, helpers, error path, and nearest test.

| Tracked file | Entry symbols / file role |
|---|---|
| [`vllm/benchmarks/__init__.py`](../../../../OSS/vllm/vllm/benchmarks/__init__.py) | Empty package marker; the namespace/package boundary is represented by neighboring implementation modules. |
| [`vllm/benchmarks/datasets/__init__.py#L1`](../../../../OSS/vllm/vllm/benchmarks/datasets/__init__.py#L1) | Python implementation module. Trace its callers, state owner, return contract, and nearest test. |
| [`vllm/benchmarks/datasets/create_txt_slices_dataset.py#L46`](../../../../OSS/vllm/vllm/benchmarks/datasets/create_txt_slices_dataset.py#L46) | Convert a plain-text file (local path or URL) into a JSONL dataset **Symbols:** `load_text` (L46), `create_txt_slices_jsonl` (L55), `main` (L121). |
| [`vllm/benchmarks/datasets/datasets.py#L74`](../../../../OSS/vllm/vllm/benchmarks/datasets/datasets.py#L74) | This module defines a framework for sampling benchmark requests from various **Symbols:** `SampleRequest` (L74), `BenchmarkDataset` (L99), `__init__` (L103), `apply_multimodal_chat_transformation` (L129), `load_data` (L150), `get_random_lora_request` (L164), `get_round_robin_lora_request` (L197), `get_lora_request` (L232). |
| [`vllm/benchmarks/datasets/utils.py#L19`](../../../../OSS/vllm/vllm/benchmarks/datasets/utils.py#L19) | Shared utilities for benchmark dataset sampling. **Symbols:** `_resolve_range_ratios` (L19), `get_sampling_params` (L39). |
| [`vllm/benchmarks/forward/__init__.py#L1`](../../../../OSS/vllm/vllm/benchmarks/forward/__init__.py#L1) | Python implementation module. Trace its callers, state owner, return contract, and nearest test. |
| [`vllm/benchmarks/forward/batch.py#L22`](../../../../OSS/vllm/vllm/benchmarks/forward/batch.py#L22) | Build a `SchedulerOutput` for an exact batch, without the scheduler. **Symbols:** `BenchBatch` (L22), `num_tokens` (L33), `req_ids` (L37), `finish` (L40), `kv_block_size` (L47), `_num_blocks` (L53), `build_batch` (L71). |
| [`vllm/benchmarks/forward/capture.py#L30`](../../../../OSS/vllm/vllm/benchmarks/forward/capture.py#L30) | Capture the forward of one exact batch as a one-shot CUDA graph and time it. **Symbols:** `_first_tensor` (L30), `_compare` (L37), `check_sampled` (L46), `write_input_ids` (L52), `ForwardBench` (L71), `__init__` (L80), `run` (L108), `prepare_and_check` (L116). |
| [`vllm/benchmarks/forward/kv_init.py#L23`](../../../../OSS/vllm/vllm/benchmarks/forward/kv_init.py#L23) | KV blocks of a benchmark case: initialization and the blocks a step writes. **Symbols:** `_tensors` (L23), `_block_dim` (L32), `_group_tensors` (L40), `zero_kv_blocks` (L52), `touched_kv_views` (L66). |
| [`vllm/benchmarks/forward/main.py#L41`](../../../../OSS/vllm/vllm/benchmarks/forward/main.py#L41) | Benchmark the model forward of exact batches as one-shot CUDA graphs. **Symbols:** `add_cli_args` (L41), `_setup_env` (L107), `_make_engine_args` (L125), `_sampling_params` (L151), `run_case` (L159), `main` (L257). |
| [`vllm/benchmarks/forward/pipeline.py#L33`](../../../../OSS/vllm/vllm/benchmarks/forward/pipeline.py#L33) | Pipeline forwards with identical microbatches and no per-step host barrier. **Symbols:** `ForwardPipelineExecutor` (L33), `collective_rpc` (L43), `determine_available_memory` (L63), `initialize_from_config` (L67), `execute_model` (L71), `_tensors` (L75), `PipelineClock` (L83), `__init__` (L91). |
| [`vllm/benchmarks/forward/profile.py#L39`](../../../../OSS/vllm/vllm/benchmarks/forward/profile.py#L39) | GPU kernel profiles of `vllm bench forward` cases. **Symbols:** `_match_back` (L39), `short_name` (L59), `summarize` (L81), `profile_graph` (L145), `run` (L160), `format_summary` (L191), `format_diff` (L206), `main` (L232). |
| [`vllm/benchmarks/forward/routing.py#L39`](../../../../OSS/vllm/vllm/benchmarks/forward/routing.py#L39) | Synthetic MoE routing for forward benchmarks. **Symbols:** `balanced_topk_ids` (L39), `zipf_topk_ids` (L60), `_fixture_rows` (L76), `_moe_layers` (L88), `_top_k` (L102), `RoutingFixture` (L112), `__init__` (L115), `_substitute` (L188). |
| [`vllm/benchmarks/forward/shapes.py#L15`](../../../../OSS/vllm/vllm/benchmarks/forward/shapes.py#L15) | Exact batch shapes for `vllm bench forward`. **Symbols:** `BenchRequest` (L15), `__post_init__` (L27), `prefix_len` (L42), `is_decode` (L46), `prefix_hit` (L51), `BenchCase` (L56), `num_tokens` (L61), `jitter_kv_lens` (L65). |
| [`vllm/benchmarks/forward/speculator.py#L12`](../../../../OSS/vllm/vllm/benchmarks/forward/speculator.py#L12) | Run the configured drafter with fixed, fully accepted target results. **Symbols:** `DraftBench` (L12), `__init__` (L13), `prepare` (L24), `propose` (L56), `check` (L82). |
| [`vllm/benchmarks/latency.py#L21`](../../../../OSS/vllm/vllm/benchmarks/latency.py#L21) | Benchmark the latency of processing a single batch of requests. **Symbols:** `save_to_pytorch_benchmark_format` (L21), `add_cli_args` (L34), `main` (L80), `llm_generate` (L112), `run_to_completion` (L126). |
| [`vllm/benchmarks/lib/__init__.py#L1`](../../../../OSS/vllm/vllm/benchmarks/lib/__init__.py#L1) | Benchmark library utilities. |
| [`vllm/benchmarks/lib/endpoint_request_func.py#L25`](../../../../OSS/vllm/vllm/benchmarks/lib/endpoint_request_func.py#L25) | The request function for API endpoints. **Symbols:** `StreamedResponseHandler` (L25), `__init__` (L29), `add_chunk` (L33), `RequestFuncInput` (L68), `RequestFuncOutput` (L91), `_update_server_metrics` (L114), `to_seconds` (L122), `RequestFunc` (L132). |
| [`vllm/benchmarks/lib/ready_checker.py#L18`](../../../../OSS/vllm/vllm/benchmarks/lib/ready_checker.py#L18) | Utilities for checking endpoint readiness. **Symbols:** `wait_for_endpoint` (L18). |
| [`vllm/benchmarks/lib/utils.py#L12`](../../../../OSS/vllm/vllm/benchmarks/lib/utils.py#L12) | Return a copy of CLI arguments with selected values redacted. **Symbols:** `redact_sensitive_namespace` (L12), `extract_field` (L23), `use_compile` (L38), `convert_to_pytorch_benchmark_format` (L47), `InfEncoder` (L102), `clear_inf` (L103), `iterencode` (L117), `write_to_json` (L121). |
| [`vllm/benchmarks/mm_processor.py#L46`](../../../../OSS/vllm/vllm/benchmarks/mm_processor.py#L46) | Benchmark multimodal processor latency. **Symbols:** `get_timing_stats_from_engine` (L46), `collect_mm_processor_stats` (L128), `calculate_mm_processor_metrics` (L143), `validate_args` (L180), `benchmark_multimodal_processor` (L209), `add_cli_args` (L368), `main` (L451). |
| [`vllm/benchmarks/plot.py#L25`](../../../../OSS/vllm/vllm/benchmarks/plot.py#L25) | Generate plots for benchmark results. **Symbols:** `generate_timeline_plot` (L25), `construct_timeline_data` (L115), `tostr` (L132), `itl_type` (L140), `generate_dataset_stats_plot` (L227). |
| [`vllm/benchmarks/serve.py#L69`](../../../../OSS/vllm/vllm/benchmarks/serve.py#L69) | Benchmark online serving throughput. **Symbols:** `_merge_overrides` (L69), `_with_unique_cache_salt` (L76), `_rejects_cache_salt` (L88), `_align_prompts_to_server_tokenizer` (L100), `_tokenize` (L117), `_detokenize` (L132), `_fix_one` (L172), `get_first_model_from_server` (L189). |
| [`vllm/benchmarks/startup.py#L39`](../../../../OSS/vllm/vllm/benchmarks/startup.py#L39) | Benchmark the cold and warm startup time of vLLM models. **Symbols:** `MetricDesc` (L39), `MetricStats` (L47), `_compute_metric` (L72), `_collect_phase_metrics` (L88), `_print_phase` (L99), `_metric_to_json` (L109), `cold_startup` (L118), `run_startup_in_subprocess` (L142). |
| [`vllm/benchmarks/sweep/__init__.py`](../../../../OSS/vllm/vllm/benchmarks/sweep/__init__.py) | Empty package marker; the namespace/package boundary is represented by neighboring implementation modules. |
| [`vllm/benchmarks/sweep/cli.py#L28`](../../../../OSS/vllm/vllm/benchmarks/sweep/cli.py#L28) | Python implementation module: add_cli_args, main. Trace its callers, state owner, return contract, and nearest test. **Symbols:** `add_cli_args` (L28), `main` (L44). |
| [`vllm/benchmarks/sweep/param_sweep.py#L7`](../../../../OSS/vllm/vllm/benchmarks/sweep/param_sweep.py#L7) | Python implementation module: ParameterSweep, read_json, read_from_dict, from_records, ParameterSweepItem, from_record. Trace its callers, state owner, return contract, and nearest test. **Symbols:** `ParameterSweep` (L7), `read_json` (L9), `read_from_dict` (L20), `from_records` (L34), `ParameterSweepItem` (L53), `from_record` (L55), `__or__` (L64), `name` (L68). |
| [`vllm/benchmarks/sweep/plot.py#L26`](../../../../OSS/vllm/vllm/benchmarks/sweep/plot.py#L26) | Parse a filter target using the column's value type when needed. **Symbols:** `PlotFilterBase` (L26), `parse_str` (L31), `apply` (L46), `_parse_filter_target` (L51), `PlotEqualTo` (L70), `apply` (L72), `PlotNotEqualTo` (L78), `apply` (L80). |
| [`vllm/benchmarks/sweep/plot_pareto.py#L22`](../../../../OSS/vllm/vllm/benchmarks/sweep/plot_pareto.py#L22) | Python implementation module: _first_present, _get_numeric, _infer_user_count, _infer_gpu_count, _get_throughput, _prepare_records. Trace its callers, state owner, return contract, and nearest test. **Symbols:** `_first_present` (L22), `_get_numeric` (L30), `_infer_user_count` (L54), `_infer_gpu_count` (L68), `_get_throughput` (L91), `_prepare_records` (L105), `_pareto_frontier` (L138), `_get_fig_path` (L158). |
| [`vllm/benchmarks/sweep/serve.py#L27`](../../../../OSS/vllm/vllm/benchmarks/sweep/serve.py#L27) | Python implementation module: run_server, _update_run_data, run_benchmark, _get_comb_base_path, _get_comb_run_path, _comb_needs_server. Trace its callers, state owner, return contract, and nearest test. **Symbols:** `run_server` (L27), `_update_run_data` (L54), `run_benchmark` (L67), `_get_comb_base_path` (L139), `_get_comb_run_path` (L157), `_comb_needs_server` (L164), `server_ctx` (L177), `_comb_is_valid` (L201). |
| [`vllm/benchmarks/sweep/serve_workload.py#L33`](../../../../OSS/vllm/vllm/benchmarks/sweep/serve_workload.py#L33) | Python implementation module: _estimate_workload_value, _estimate_workload_avg, run_comb_workload, explore_comb_workloads, explore_combs_workloads, SweepServeWorkloadArgs. Trace its callers, state owner, return contract, and nearest test. **Symbols:** `_estimate_workload_value` (L33), `_estimate_workload_avg` (L47), `run_comb_workload` (L55), `explore_comb_workloads` (L91), `explore_combs_workloads` (L210), `SweepServeWorkloadArgs` (L275), `from_cli_args` (L285), `add_cli_args` (L296). |
| [`vllm/benchmarks/sweep/server.py#L17`](../../../../OSS/vllm/vllm/benchmarks/sweep/server.py#L17) | Python implementation module: ServerProcess, __init__, __enter__, __exit__, start, stop. Trace its callers, state owner, return contract, and nearest test. **Symbols:** `ServerProcess` (L17), `__init__` (L24), `__enter__` (L40), `__exit__` (L44), `start` (L52), `stop` (L73), `_kill_group` (L91), `run_subcommand` (L99). |
| [`vllm/benchmarks/sweep/startup.py#L28`](../../../../OSS/vllm/vllm/benchmarks/sweep/startup.py#L28) | Python implementation module: _get_supported_startup_keys, _is_supported_param, _filter_params, _update_run_data, _strip_arg, _apply_output_json. Trace its callers, state owner, return contract, and nearest test. **Symbols:** `_get_supported_startup_keys` (L28), `_is_supported_param` (L43), `_filter_params` (L51), `_update_run_data` (L80), `_strip_arg` (L92), `_apply_output_json` (L108), `_get_comb_base_path` (L114), `_get_comb_run_path` (L128). |
| [`vllm/benchmarks/sweep/utils.py#L3`](../../../../OSS/vllm/vllm/benchmarks/sweep/utils.py#L3) | Python implementation module: sanitize_filename. Trace its callers, state owner, return contract, and nearest test. **Symbols:** `sanitize_filename` (L3). |
| [`vllm/benchmarks/throughput.py#L39`](../../../../OSS/vllm/vllm/benchmarks/throughput.py#L39) | Benchmark offline inference throughput. **Symbols:** `run_vllm` (L39), `_run_vllm_requests` (L84), `run_vllm_chat` (L192), `_run_vllm_chat_requests` (L240), `run_vllm_async` (L302), `_run_vllm_async_requests` (L350), `run_hf` (L409), `_run_hf_requests` (L451). |

## Read the component as a system

1. Start from the file that accepts the component’s input: route/CLI, engine request, model/config loader, operator wrapper, or build target. Write down the exact input type and which validation belongs here.
2. Follow the main implementation symbol into the next owner. Record state before and after, allocations/ownership, synchronization, errors, and observable output.
3. Pair each behavior with the closest test. For CUDA/native code, also trace Python/custom-op registration, CMake source selection, architecture guards, and fallback behavior.
4. Return to the [repository traversal](../README.md) to connect this local module to the full request lifecycle. Read repository `AGENTS.md` before changing a domain; this guide performs no build or tests.

## Questions to answer while reading

- Which invariant does this component own, and which neighboring layer assumes it?
- What happens for unsupported dtype/shape/device, missing dependency, cancellation, and partial failure?
- Which values are borrowed, copied, persisted, sent over IPC, or freed here?
- Which test fails if its public or cross-process contract changes?

**Coverage ledger:** 35 tracked paths at `d9c167204953cfa654e512b96453524f756e64e6` are assigned to this page. A file is understood only after you have read its full implementation or identified its generated/binary/vendor provenance and followed its producer/consumer.

<!-- OSS_CURRICULUM_BACKLINKS:v1 -->
## Curriculum connections

These readings connect the implementation in this component to its theory and practice. Use the source line in each reading to follow the same behavior back into code.

### Original readings and projects
- [Module 05 — Performance Modeling and Roofline](../../../originals/inference-engineering-curriculum/modules/05-performance-modeling-and-roofline.md)
- [Module 44 — Profiling, Benchmarking, and Correctness](../../../originals/inference-engineering-curriculum/modules/44-profiling-benchmarking-and-correctness.md)

### Combined weekly plans
- [Week 01: Reproducible lab and a useful serving baseline](../../../weeks/week-01.md)
- [Week 02: Tensor shapes, layouts and C++ control flow](../../../weeks/week-02.md)
- [Week 03: Numerical reasoning, pointers and ownership](../../../weeks/week-03.md)
- [Week 04: Autograd, RAII and the first case study](../../../weeks/week-04.md)
- [Week 08: Positions, GQA and cached decoding](../../../weeks/week-08.md)
- [Week 10: Quality evaluation and a stronger serving report](../../../weeks/week-10.md)
- [Week 12: Buffer 1 — repair fundamentals and assess the first quarter](../../../weeks/week-12.md)
- [Week 13: INT4 packing and real storage cost](../../../weeks/week-13.md)
- [Week 15: FX graphs and torch.compile](../../../weeks/week-15.md)
- [Week 17: Triton fundamentals and one fused operator](../../../weeks/week-17.md)
- [Week 19: CUDA programming and memory movement](../../../weeks/week-19.md)
- [Week 20: GEMM, tiling and fusion](../../../weeks/week-20.md)
- [Week 22: CUDA Graphs, profiling and optimization integration](../../../weeks/week-22.md)
- [Week 24: Buffer 2 — consolidate quantization, kernels and serving](../../../weeks/week-24.md)
- [Week 25: A production runtime: vLLM as the default](../../../weeks/week-25.md)
- [Week 34: Integrate the flagship](../../../weeks/week-34.md)
- [Week 35: One upstream-quality contribution](../../../weeks/week-35.md)
- [Week 36: Buffer 3 — deployment and contribution repairs](../../../weeks/week-36.md)
- [Week 37: Regression suite and reproducible release](../../../weeks/week-37.md)
- [Week 38: Portfolio, interviews and systems explanations](../../../weeks/week-38.md)
