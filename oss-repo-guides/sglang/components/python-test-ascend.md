# Python package: test/ascend

**Scope:** python/sglang/test/ascend · **Tracked files:** 27 · **Revision:** 0d311f2508d8

Installable Python package component; trace public API, runtime imports, packaging and nearest tests.

## How the files collaborate

Tests define the observable boundary for their named subsystem. Start with registration metadata/fixtures and the assertion, then find the implementation under test; note skips, required accelerator, model assets, marks and cleanup. A passing test only covers the shapes, modes and platform it actually executes.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 27 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [python/sglang/test/ascend/__init__.py](../../../../OSS/sglang/python/sglang/test/ascend/__init__.py) | .py | Python implementation/support module; follow imports and callers. |
| [python/sglang/test/ascend/disaggregation_utils.py :L21-L45](../../../../OSS/sglang/python/sglang/test/ascend/disaggregation_utils.py#L21-L45) | .py | defines: TestDisaggregationBase, get_rdma_devices_args |
| [python/sglang/test/ascend/e2e/__init__.py](../../../../OSS/sglang/python/sglang/test/ascend/e2e/__init__.py) | .py | Python implementation/support module; follow imports and callers. |
| [python/sglang/test/ascend/e2e/gen_dataset_fixed_len.py :L11-L35](../../../../OSS/sglang/python/sglang/test/ascend/e2e/gen_dataset_fixed_len.py#L11-L35) | .py | defines: load_jsonl, save_jsonl, format_qa, pad_to_target_tokens, generate_custom_dataset, generate_random_images, generate_mm_dataset, generate_gsm8k_dataset … |
| [python/sglang/test/ascend/e2e/k8s_multi_pd_mix.yaml.jinja2 :L1-L25](../../../../OSS/sglang/python/sglang/test/ascend/e2e/k8s_multi_pd_mix.yaml.jinja2#L1-L25) | .jinja2 | .jinja2 file; use component purpose and neighboring imports/build rules/tests to assign exact role. |
| [python/sglang/test/ascend/e2e/k8s_multi_pd_mix_green.yaml.jinja2 :L1-L25](../../../../OSS/sglang/python/sglang/test/ascend/e2e/k8s_multi_pd_mix_green.yaml.jinja2#L1-L25) | .jinja2 | .jinja2 file; use component purpose and neighboring imports/build rules/tests to assign exact role. |
| [python/sglang/test/ascend/e2e/k8s_multi_pd_separation.yaml.jinja2 :L1-L25](../../../../OSS/sglang/python/sglang/test/ascend/e2e/k8s_multi_pd_separation.yaml.jinja2#L1-L25) | .jinja2 | .jinja2 file; use component purpose and neighboring imports/build rules/tests to assign exact role. |
| [python/sglang/test/ascend/e2e/k8s_multi_pd_separation_green.yaml.jinja2 :L1-L25](../../../../OSS/sglang/python/sglang/test/ascend/e2e/k8s_multi_pd_separation_green.yaml.jinja2#L1-L25) | .jinja2 | .jinja2 file; use component purpose and neighboring imports/build rules/tests to assign exact role. |
| [python/sglang/test/ascend/e2e/k8s_single.yaml.jinja2 :L1-L25](../../../../OSS/sglang/python/sglang/test/ascend/e2e/k8s_single.yaml.jinja2#L1-L25) | .jinja2 | .jinja2 file; use component purpose and neighboring imports/build rules/tests to assign exact role. |
| [python/sglang/test/ascend/e2e/run_aisbench.sh :L1-L25](../../../../OSS/sglang/python/sglang/test/ascend/e2e/run_aisbench.sh#L1-L25) | .sh | .sh file; use component purpose and neighboring imports/build rules/tests to assign exact role. |
| [python/sglang/test/ascend/e2e/run_evalscope.sh :L1-L25](../../../../OSS/sglang/python/sglang/test/ascend/e2e/run_evalscope.sh#L1-L25) | .sh | .sh file; use component purpose and neighboring imports/build rules/tests to assign exact role. |
| [python/sglang/test/ascend/e2e/run_npu_e2e_test.py :L51-L75](../../../../OSS/sglang/python/sglang/test/ascend/e2e/run_npu_e2e_test.py#L51-L75) | .py | defines: get_unique_random_string, create_kube_yaml, create_pod, delete_pod, check_parent_process, check_pods_ready, create_or_update_configmap, prepare_cm_data … |
| [python/sglang/test/ascend/e2e/run_npu_testcase.sh :L1-L25](../../../../OSS/sglang/python/sglang/test/ascend/e2e/run_npu_testcase.sh#L1-L25) | .sh | .sh file; use component purpose and neighboring imports/build rules/tests to assign exact role. |
| [python/sglang/test/ascend/e2e/test_npu_accuracy_utils.py :L79-L103](../../../../OSS/sglang/python/sglang/test/ascend/e2e/test_npu_accuracy_utils.py#L79-L103) | .py | defines: get_accuracy_threshold, get_max_retries, apply_accuracy_dataset_override, extract_report_accuracy, run_evalscope, assert_metrics, run_evalscope_with_retry, TestNpuAccuracyTestCaseB… |
| [python/sglang/test/ascend/e2e/test_npu_multi_node_utils.py :L56-L80](../../../../OSS/sglang/python/sglang/test/ascend/e2e/test_npu_multi_node_utils.py#L56-L80) | .py | defines: get_nic_name, get_host_name, get_host_ip, get_k8s_api, query_configmap, upsert_configmap_field_strict, wait_for_prefill_decode_exit, discover_worker_nodes … |
| [python/sglang/test/ascend/e2e/test_npu_performance_utils.py :L231-L255](../../../../OSS/sglang/python/sglang/test/ascend/e2e/test_npu_performance_utils.py#L231-L255) | .py | defines: _get_spec_num_draft_tokens, retry, get_cann_version, write_pkg_info_to_file, run_bench_serving, run_aisbench, assert_metrics, TestNpuPerformanceTestCaseBase … |
| [python/sglang/test/ascend/gsm8k_ascend_mixin.py :L17-L41](../../../../OSS/sglang/python/sglang/test/ascend/gsm8k_ascend_mixin.py#L17-L41) | .py | defines: GSM8KAscendMixin |
| [python/sglang/test/ascend/npu_eval_accuracy_kit.py :L35-L59](../../../../OSS/sglang/python/sglang/test/ascend/npu_eval_accuracy_kit.py#L35-L59) | .py | doc: NPU accuracy test mixin. defines: run_npu_pr_smoke, NPUGSM8KMixin |
| [python/sglang/test/ascend/output_capturer.py :L6-L30](../../../../OSS/sglang/python/sglang/test/ascend/output_capturer.py#L6-L30) | .py | defines: OutputCapturer |
| [python/sglang/test/ascend/test_ascend_utils.py :L385-L409](../../../../OSS/sglang/python/sglang/test/ascend/test_ascend_utils.py#L385-L409) | .py | doc: Common utilities for testing and benchmarking on NPU. defines: ModelTestConfig, run_command, get_benchmark_args, run_bench_serving, create_attention_monitor_hook_factory, read_output, … |
| [python/sglang/test/ascend/test_embedding_base.py :L12-L36](../../../../OSS/sglang/python/sglang/test/ascend/test_embedding_base.py#L12-L36) | .py | defines: BaseEmbeddingTest |
| [python/sglang/test/ascend/test_mmlu.py :L8-L32](../../../../OSS/sglang/python/sglang/test/ascend/test_mmlu.py#L8-L32) | .py | defines: TestMMLU |
| [python/sglang/test/ascend/test_no_hf_reward_base.py :L20-L44](../../../../OSS/sglang/python/sglang/test/ascend/test_no_hf_reward_base.py#L20-L44) | .py | defines: BaseNoHFRewardModelTest |
| [python/sglang/test/ascend/test_npu_logging.py :L18-L42](../../../../OSS/sglang/python/sglang/test/ascend/test_npu_logging.py#L18-L42) | .py | defines: TestNPULoggingBase |
| [python/sglang/test/ascend/test_npu_rl_utils.py :L50-L74](../../../../OSS/sglang/python/sglang/test/ascend/test_npu_rl_utils.py#L50-L74) | .py | doc: Shared harness for NPU RLHF lifecycle tests. defines: _torch_mem, _is_ascend_950, admin_headers, npu_rl_env, npu_free_bytes, npu_total_bytes, wait_for_free_memory, _wait_for_hbm_baseli… |
| [python/sglang/test/ascend/test_npu_rl_weights.py :L52-L76](../../../../OSS/sglang/python/sglang/test/ascend/test_npu_rl_weights.py#L52-L76) | .py | doc: Deterministic reduced-model payloads for NPU RL weight-transfer tests. defines: WeightUpdateModelCase, model_path, case_available, _raw_config, _config_dict, _fill_and_slice_overrides,… |
| [python/sglang/test/ascend/vlm_utils.py :L15-L39](../../../../OSS/sglang/python/sglang/test/ascend/vlm_utils.py#L15-L39) | .py | defines: TestVLMModels |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
