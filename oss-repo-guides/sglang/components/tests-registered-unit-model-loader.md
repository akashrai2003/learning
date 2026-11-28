# Registered tests: unit/model loader

**Scope:** test/registered/unit/model_loader · **Tracked files:** 15 · **Revision:** 0d311f2508d8

CI-registered behavior with hardware, model, stage and runtime-cost metadata. Read registration constants, fixtures, suite inclusion and source contract together.

## How the files collaborate

Tests define the observable boundary for their named subsystem. Start with registration metadata/fixtures and the assertion, then find the implementation under test; note skips, required accelerator, model assets, marks and cleanup. A passing test only covers the shapes, modes and platform it actually executes.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 15 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [test/registered/unit/model_loader/test_default_model_loader.py :L20-L44](../../../../OSS/sglang/test/registered/unit/model_loader/test_default_model_loader.py#L20-L44) | .py | defines: TestDefaultModelLoader, TestModelOptLoaderSelection |
| [test/registered/unit/model_loader/test_dspark_npu_quarot_loading.py :L46-L70](../../../../OSS/sglang/test/registered/unit/model_loader/test_dspark_npu_quarot_loading.py#L46-L70) | .py | doc: Exercise the opt-in QuaRot draft loader with a real, small BF16 checkpoint. defines: TestDSparkNpuQuaRotLoading |
| [test/registered/unit/model_loader/test_dspark_weight_loading.py :L40-L64](../../../../OSS/sglang/test/registered/unit/model_loader/test_dspark_weight_loading.py#L40-L64) | .py | doc: Load a small dense DSpark checkpoint through the production CPU loader. defines: _checkpoint, TestDSparkWeightLoading |
| [test/registered/unit/model_loader/test_instanttensor_loader.py :L25-L49](../../../../OSS/sglang/test/registered/unit/model_loader/test_instanttensor_loader.py#L25-L49) | .py | defines: _Backend, _BackendPolicy, _FakeSafeOpen, TestInstantTensorLoader |
| [test/registered/unit/model_loader/test_load_diff_format.py :L45-L69](../../../../OSS/sglang/test/registered/unit/model_loader/test_load_diff_format.py#L45-L69) | .py | doc: load_diff_format: the load-diff format: where the walk looks, storages and views, values defines: Kind, module_level_function, Holder, Layer, Model, walk, TestWalk, TestStorageTable … |
| [test/registered/unit/model_loader/test_modelopt_loader.py :L60-L84](../../../../OSS/sglang/test/registered/unit/model_loader/test_modelopt_loader.py#L60-L84) | .py | doc: Unit tests for ModelOptModelLoader class. defines: TestModelOptModelLoader, TestParseQuantHfConfig, TestModelOptFp4LoaderSelection, TestModelOptMixedPrecisionConfig |
| [test/registered/unit/model_loader/test_prefetch_checkpoints.py :L35-L59](../../../../OSS/sglang/test/registered/unit/model_loader/test_prefetch_checkpoints.py#L35-L59) | .py | doc: Unit tests for coordinated checkpoint prefetch. defines: _InlineThread, _InlineExecutor, _wait_all, TestPrefetchCheckpoints, TestPrefetchDispatch |
| [test/registered/unit/model_loader/test_presharded_loader.py :L26-L50](../../../../OSS/sglang/test/registered/unit/model_loader/test_presharded_loader.py#L26-L50) | .py | doc: Unit tests for PreshardedModelLoader's pure helpers. defines: TestPreshardedHashTensor, TestPreshardedFilename, TestBuildDumpPlan, TestStructuralSignature, TestShardConfig |
| [test/registered/unit/model_loader/test_quantized_reload_scale_layout.py :L32-L56](../../../../OSS/sglang/test/registered/unit/model_loader/test_quantized_reload_scale_layout.py#L32-L56) | .py | doc: Quantized reload scales follow their destination projection's layout. defines: values, checkpoint, build_model, loading_scope, assert_same_parameters, check_reload, TestQuantizedReload… |
| [test/registered/unit/model_loader/test_remote_instance_loader.py :L32-L56](../../../../OSS/sglang/test/registered/unit/model_loader/test_remote_instance_loader.py#L32-L56) | .py | doc: Unit tests for RemoteInstanceModelLoader construction - no server, no weights. defines: _load_config, TestRemoteInstanceModelLoaderExtraConfig |
| [test/registered/unit/model_loader/test_runai_model_streamer_loader.py :L34-L58](../../../../OSS/sglang/test/registered/unit/model_loader/test_runai_model_streamer_loader.py#L34-L58) | .py | defines: _FakeModel, TestRunaiModelStreamerLoader |
| [test/registered/unit/model_loader/test_transformers_fallback.py :L12-L36](../../../../OSS/sglang/test/registered/unit/model_loader/test_transformers_fallback.py#L12-L36) | .py | doc: Unit tests for the shared Transformers-fallback loader path in SGLang. defines: TestTransformersFallbackWeightMapper |
| [test/registered/unit/model_loader/test_weight_cache_protocol.py :L55-L79](../../../../OSS/sglang/test/registered/unit/model_loader/test_weight_cache_protocol.py#L55-L79) | .py | doc: CPU-only unit tests for the weight cache protocol layer. defines: _make_cache_config, TestProtocolFraming, TestTransportBackend, TestCacheConfig, TestQuantConfigHashing, TestGlobalRank… |
| [test/registered/unit/model_loader/test_weight_cache_vmm_fd.py :L77-L101](../../../../OSS/sglang/test/registered/unit/model_loader/test_weight_cache_vmm_fd.py#L77-L101) | .py | doc: CPU-only unit tests for the weight cache's vmm_fd transport. defines: _cpu_storage, _cpu_tensor_from_pointer, _HostReservation, _host_vmm, _open_fd_count, _memfds, _close_all, _proc_st… |
| [test/registered/unit/model_loader/test_weight_utils.py :L30-L54](../../../../OSS/sglang/test/registered/unit/model_loader/test_weight_utils.py#L30-L54) | .py | doc: Unit tests for srt/model_loader/weight_utils.py shard-index consistency. defines: _write_index, _touch, TestFilterDuplicateSafetensorsFiles, TestMaybeAddMtpSafetensors, _OpenOnUnpickle… |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
