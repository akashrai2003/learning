# Diffusion package: benchmarks

**Scope:** python/sglang/multimodal_gen/benchmarks · **Tracked files:** 7 · **Revision:** 0d311f2508d8

Diffusion support, examples, benchmarks and package metadata support separate pipeline workflows; follow their concrete entrypoint and consumer.

## How the files collaborate

Use the path and declaration cues below to locate this group’s entrypoint, contract, implementation, configuration/build inputs and nearest tests. Read these linked files in that order, then use repository-wide search to find call sites and consumers; preserve the state and error boundary described above.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 7 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [python/sglang/multimodal_gen/benchmarks/bench_flux3_action.py :L41-L65](../../../../OSS/sglang/python/sglang/multimodal_gen/benchmarks/bench_flux3_action.py#L41-L65) | .py | doc: Latency of a running FLUX 3 Action server, as reported in the cookbook. defines: _observation, _percentile, _run, main |
| [python/sglang/multimodal_gen/benchmarks/bench_offline_throughput.py :L67-L91](../../../../OSS/sglang/python/sglang/multimodal_gen/benchmarks/bench_offline_throughput.py#L67-L91) | .py | doc: Benchmark offline throughput for multimodal generation models (Image/Video Generation). defines: BatchOutput, RequestOutput, BenchArgs, initialize_engine, generate_batch, calculate_met… |
| [python/sglang/multimodal_gen/benchmarks/bench_pi05_openpi.py :L37-L61](../../../../OSS/sglang/python/sglang/multimodal_gen/benchmarks/bench_pi05_openpi.py#L37-L61) | .py | doc: Manual Pi0.5 SGLang vs OpenPI benchmark. defines: Pi05BenchProfile, _stats_ms, _inc, _summarize_torch_module, _torch_autocast_dtype, openpi_precision_metadata, sglang_precision_metadat… |
| [python/sglang/multimodal_gen/benchmarks/bench_serving.py :L55-L79](../../../../OSS/sglang/python/sglang/multimodal_gen/benchmarks/bench_serving.py#L55-L79) | .py | doc: Benchmark online serving for diffusion models (Image/Video Generation). defines: _get_response_output_count, _compute_scale_factor, _compute_expected_latency_ms_from_base, _infer_slo_b… |
| [python/sglang/multimodal_gen/benchmarks/compare_perf.py :L9-L33](../../../../OSS/sglang/python/sglang/multimodal_gen/benchmarks/compare_perf.py#L9-L33) | .py | defines: calculate_diff, calculate_upper_bound, calculate_lower_bound, get_perf_status_emoji, consolidate_steps, _load_benchmark_file, _get_status_emoji_from_diff_percent, _print_single_com… |
| [python/sglang/multimodal_gen/benchmarks/datasets.py :L21-L45](../../../../OSS/sglang/python/sglang/multimodal_gen/benchmarks/datasets.py#L21-L45) | .py | defines: RequestFuncInput, RequestFuncOutput, is_dir_not_empty, BaseDataset, VBenchDataset, RandomDataset |
| [python/sglang/multimodal_gen/benchmarks/request_manifest.py :L42-L66](../../../../OSS/sglang/python/sglang/multimodal_gen/benchmarks/request_manifest.py#L42-L66) | .py | doc: JSONL request manifests for reproducible offline diffusion benchmarks. defines: ManifestRequest, LoadedRequestManifest, file_sha256, _is_url, _resolve_image_paths, load_request_manifest |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
