# Registered tests: unit/model executor/model runner components

**Scope:** test/registered/unit/model_executor/model_runner_components · **Tracked files:** 10 · **Revision:** 0d311f2508d8

CI-registered behavior with hardware, model, stage and runtime-cost metadata. Read registration constants, fixtures, suite inclusion and source contract together.

## How the files collaborate

Tests define the observable boundary for their named subsystem. Start with registration metadata/fixtures and the assertion, then find the implementation under test; note skips, required accelerator, model assets, marks and cleanup. A passing test only covers the shapes, modes and platform it actually executes.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 10 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [test/registered/unit/model_executor/model_runner_components/test_attention_backend_setup.py :L20-L44](../../../../OSS/sglang/test/registered/unit/model_executor/model_runner_components/test_attention_backend_setup.py#L20-L44) | .py | defines: _FakeBackend, test_split_full_attention_applies_model_wrapper_once, test_equal_resolved_backends_ignore_stale_global_backend |
| [test/registered/unit/model_executor/model_runner_components/test_aux_hidden_state_capture.py :L29-L53](../../../../OSS/sglang/test/registered/unit/model_executor/model_runner_components/test_aux_hidden_state_capture.py#L29-L53) | .py | doc: Unit tests for --enable-return-aux-hidden-states (aux capture without a draft). defines: _resolve, _resolved, test_cli_maps_the_flag_and_algorithm_to_the_capture_method, test_invalid_c… |
| [test/registered/unit/model_executor/model_runner_components/test_cuda_graph_setup.py :L34-L58](../../../../OSS/sglang/test/registered/unit/model_executor/model_runner_components/test_cuda_graph_setup.py#L34-L58) | .py | defines: test_cp_decode_dispatch_capture_buckets, test_standard_gqa_gate_uses_pipeline_local_layer_range, test_standard_gqa_gate_is_unchanged_without_pipeline_parallelism, test_pipeline_att… |
| [test/registered/unit/model_executor/model_runner_components/test_dcp_target_verify_backend.py :L32-L56](../../../../OSS/sglang/test/registered/unit/model_executor/model_runner_components/test_dcp_target_verify_backend.py#L32-L56) | .py | doc: Reject unsupported DCP target verify on the backend selected by speculative mode. defines: _hybrid, _require, _kimi_k3_mode, TestDcpTargetVerifyBackend |
| [test/registered/unit/model_executor/model_runner_components/test_layer_setup.py :L23-L47](../../../../OSS/sglang/test/registered/unit/model_executor/model_runner_components/test_layer_setup.py#L23-L47) | .py | doc: Unit tests for model-runner layer discovery. defines: TestComputeAttentionAndMoeLayers, _hybrid_swa_model_config, TestResolveHybridSWALayerIds, _attention_layers, TestCheckLayerTypesHy… |
| [test/registered/unit/model_executor/model_runner_components/test_load_kv_cache_scales.py :L16-L40](../../../../OSS/sglang/test/registered/unit/model_executor/model_runner_components/test_load_kv_cache_scales.py#L16-L40) | .py | doc: --quantization-param-path KV scales are stored the way checkpoint KV scales are. defines: _Model, TestLoadKvCacheScales |
| [test/registered/unit/model_executor/model_runner_components/test_ngram_embedding_manager.py :L21-L45](../../../../OSS/sglang/test/registered/unit/model_executor/model_runner_components/test_ngram_embedding_manager.py#L21-L45) | .py | doc: Unit tests for LongCat ngram token table updates. defines: _make_ngram_info, TestNgramTokenTableUpdate |
| [test/registered/unit/model_executor/model_runner_components/test_spec_aux_hidden_state.py :L37-L61](../../../../OSS/sglang/test/registered/unit/model_executor/model_runner_components/test_spec_aux_hidden_state.py#L37-L61) | .py | defines: test_muse_target_layer_id_mapping, test_draft_kv_budget_matches_attention_sharding, test_packer_writes_into_graph_buffer_like_list_path, _SharedAuxModel, test_only_dflash_target_mo… |
| [test/registered/unit/model_executor/model_runner_components/test_startup_weight_load.py :L48-L72](../../../../OSS/sglang/test/registered/unit/model_executor/model_runner_components/test_startup_weight_load.py#L48-L72) | .py | doc: Unit tests for the post-capture startup weight-loading component. defines: _CanonicalModel, _ExternalModel, _make_options, _make_model_config, _RecordingPrefetchHandle, _RecordingLoade… |
| [test/registered/unit/model_executor/model_runner_components/test_weight_exporter.py :L17-L40](../../../../OSS/sglang/test/registered/unit/model_executor/model_runner_components/test_weight_exporter.py#L17-L40) | .py | doc: Unit tests for the remote-instance weight export component. defines: TestSendWeightsToRemoteInstance |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
