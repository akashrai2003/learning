# Registered tests: unit/root-files

**Scope:** test/registered/unit/root-files · **Tracked files:** 27 · **Revision:** 0d311f2508d8

CI-registered behavior with hardware, model, stage and runtime-cost metadata. Read registration constants, fixtures, suite inclusion and source contract together.

## How the files collaborate

Tests define the observable boundary for their named subsystem. Start with registration metadata/fixtures and the assertion, then find the implementation under test; note skips, required accelerator, model assets, marks and cleanup. A passing test only covers the shapes, modes and platform it actually executes.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 27 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [test/registered/unit/README.md :L1-L25](../../../../OSS/sglang/test/registered/unit/README.md#L1-L25) | .md | Headings: Unit Tests; Quick Start; Examples; Basic unit test; Stubbing GPU-only imports for CPU tests |
| [test/registered/unit/test_check_env.py :L15-L39](../../../../OSS/sglang/test/registered/unit/test_check_env.py#L15-L39) | .py | doc: Regression tests for environment checker backend selection. defines: TestCheckEnvBackendSelection, TestCheckEnvMissingVendorTool |
| [test/registered/unit/test_checkpoint_quantization.py :L19-L43](../../../../OSS/sglang/test/registered/unit/test_checkpoint_quantization.py#L19-L43) | .py | defines: TestResolveCheckpointQuantSpec |
| [test/registered/unit/test_cuda_vmm_utils.py :L52-L76](../../../../OSS/sglang/test/registered/unit/test_cuda_vmm_utils.py#L52-L76) | .py | doc: Unit tests for the VMM cross-process handle helpers in ``vmm_utils``. defines: _gloo_group, _make_prop, _fabric_available, _create_alloc, _byte, _assert_region, test_default_handle_typ… |
| [test/registered/unit/test_dsa_dcp_backend_defaults.py :L21-L45](../../../../OSS/sglang/test/registered/unit/test_dsa_dcp_backend_defaults.py#L21-L45) | .py | doc: DSA DCP resolves unset backends to the platform's DCP path. defines: _cfg, _backends, TestDsaDcpBackendDefaults, TestKimiK31DsaBackendDefault, TestDsaDcpBackendConstraints |
| [test/registered/unit/test_dsa_tilelang_fp8_validation.py :L16-L40](../../../../OSS/sglang/test/registered/unit/test_dsa_tilelang_fp8_validation.py#L16-L40) | .py | doc: Validate raw TileLang FP8 KV against incompatible backends and platforms. defines: TestDsaTilelangFp8Validation |
| [test/registered/unit/test_environ.py :L60-L84](../../../../OSS/sglang/test/registered/unit/test_environ.py#L60-L84) | .py | doc: Unit tests for sglang.srt.environ: EnvField semantics and the deprecated-env registry. defines: TestEnvField, TestDeprecatedEnvRegistry, TestDocumentedBooleanKnobs, TestFreezeEnvReads,… |
| [test/registered/unit/test_flashinfer_sparse_mla.py :L17-L41](../../../../OSS/sglang/test/registered/unit/test_flashinfer_sparse_mla.py#L17-L41) | .py | defines: TestFlashInferSparseMLAAdapter, TestFlashInferSparseMLABackendGate |
| [test/registered/unit/test_global_config_read_ratchet.py :L29-L53](../../../../OSS/sglang/test/registered/unit/test_global_config_read_ratchet.py#L29-L53) | .py | doc: Runtime config reads use namespace accessors instead of the raw startup record. defines: _is_global_call, _collect, _field_reads, TestGlobalConfigReads, TestNoRenamedAccessorImports |
| [test/registered/unit/test_import_without_flashinfer.py :L22-L35](../../../../OSS/sglang/test/registered/unit/test_import_without_flashinfer.py#L22-L35) | .py | doc: Server start must not need FlashInfer. defines: test_http_server_imports_without_flashinfer |
| [test/registered/unit/test_model_overrides.py :L51-L75](../../../../OSS/sglang/test/registered/unit/test_model_overrides.py#L51-L75) | .py | doc: Unit tests for the model-override machinery: whitelist metadata, registry, defines: _confidential_compute, _FakeArgs, TestBoundaryParallelismResolution, TestModelOverridableWhitelist, … |
| [test/registered/unit/test_mxfp8_moe_runner_backend.py :L20-L44](../../../../OSS/sglang/test/registered/unit/test_mxfp8_moe_runner_backend.py#L20-L44) | .py | doc: Unit tests for the mxfp8 moe_runner_backend constraints in defines: _platform, _resolve, TestMxfp8MoeRunnerBackend |
| [test/registered/unit/test_parallel_consumers.py :L20-L44](../../../../OSS/sglang/test/registered/unit/test_parallel_consumers.py#L20-L44) | .py | doc: Cross-node placement and scoped logits layout regressions. defines: TestParallelConsumers |
| [test/registered/unit/test_platform_context.py :L22-L46](../../../../OSS/sglang/test/registered/unit/test_platform_context.py#L22-L46) | .py | doc: A platform fact has one address, and one place to change it. defines: TestPlatformContext |
| [test/registered/unit/test_pre_publish_readers.py :L37-L61](../../../../OSS/sglang/test/registered/unit/test_pre_publish_readers.py#L37-L61) | .py | doc: The launch path runs before `publish`, so nothing on it may ask a config bag. defines: TestPrePublishReaders |
| [test/registered/unit/test_profiler_cli.py :L13-L34](../../../../OSS/sglang/test/registered/unit/test_profiler_cli.py#L13-L34) | .py | doc: Regression test for the `python -m sglang.profiler` entry point. defines: TestProfilerEntryPoint |
| [test/registered/unit/test_quantization_post_load.py :L17-L41](../../../../OSS/sglang/test/registered/unit/test_quantization_post_load.py#L17-L41) | .py | defines: _process_device, TestModulePostLoadStaging, TestModulePostLoadValidation |
| [test/registered/unit/test_rocm_pageable_h2d_staging.py :L23-L47](../../../../OSS/sglang/test/registered/unit/test_rocm_pageable_h2d_staging.py#L23-L47) | .py | doc: The HIP weight loader must stage large pageable copies, not pin them in place. defines: _Platform, TestRocmPageableH2DStaging, TestGfx1250AiterA8W4Default |
| [test/registered/unit/test_runai_utils.py :L12-L36](../../../../OSS/sglang/test/registered/unit/test_runai_utils.py#L12-L36) | .py | defines: TestRunaiUtils |
| [test/registered/unit/test_runtime_context.py :L68-L92](../../../../OSS/sglang/test/registered/unit/test_runtime_context.py#L68-L92) | .py | doc: Unit tests for runtime configuration, process placement, and overrides. defines: _sources, _source_texts, _package_texts, _parallel_state, _IsolatedOverrides, TestTheBuildStatesEveryGr… |
| [test/registered/unit/test_runtime_context_config_bags.py :L26-L50](../../../../OSS/sglang/test/registered/unit/test_runtime_context_config_bags.py#L26-L50) | .py | doc: Config namespace bags. defines: _DeepFake, _CollisionFake, TestConfigBags, TestConfigBagTree, TestRoleNamespaceEnforcement |
| [test/registered/unit/test_runtime_context_override.py :L21-L45](../../../../OSS/sglang/test/registered/unit/test_runtime_context_override.py#L21-L45) | .py | doc: Context-first mutation. defines: TestContextOverride |
| [test/registered/unit/test_server_args_cli_metadata.py :L13-L37](../../../../OSS/sglang/test/registered/unit/test_server_args_cli_metadata.py#L13-L37) | .py | doc: Unit tests for migrated ServerArgs CLI metadata. defines: TestServerArgsMigratedCliMetadata |
| [test/registered/unit/test_server_args_migration.py :L32-L56](../../../../OSS/sglang/test/registered/unit/test_server_args_migration.py#L32-L56) | .py | doc: Tests for ServerArgs CLI argument auto-derivation from A[T, Arg(...)] annotations. defines: TestServerArgsAnnotatedCli |
| [test/registered/unit/test_server_args_namespaces.py :L53-L77](../../../../OSS/sglang/test/registered/unit/test_server_args_namespaces.py#L53-L77) | .py | doc: Coverage lint for the ServerArgs -> RuntimeContext namespace split. defines: _field_names, _config_reads, TestServerArgsNamespaces |
| [test/registered/unit/test_split_attention_backend_decisions.py :L40-L64](../../../../OSS/sglang/test/registered/unit/test_split_attention_backend_decisions.py#L40-L64) | .py | doc: Decisions keyed on the attention backend must read the configured pair. defines: TestSplitBackendsReachTheDecisions, TestDraftFactoryStamping |
| [test/registered/unit/test_token_scoring.py :L24-L48](../../../../OSS/sglang/test/registered/unit/test_token_scoring.py#L24-L48) | .py | defines: ScoringManager, TestTokenScoring, TestSyncTokenScoring |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
