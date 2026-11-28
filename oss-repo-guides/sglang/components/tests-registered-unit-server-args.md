# Registered tests: unit/server args

**Scope:** test/registered/unit/server_args · **Tracked files:** 18 · **Revision:** 0d311f2508d8

CI-registered behavior with hardware, model, stage and runtime-cost metadata. Read registration constants, fixtures, suite inclusion and source contract together.

## How the files collaborate

Tests define the observable boundary for their named subsystem. Start with registration metadata/fixtures and the assertion, then find the implementation under test; note skips, required accelerator, model assets, marks and cleanup. A passing test only covers the shapes, modes and platform it actually executes.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 18 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [test/registered/unit/server_args/test_attn_dp_size.py :L33-L57](../../../../OSS/sglang/test/registered/unit/server_args/test_attn_dp_size.py#L33-L57) | .py | doc: --attn-dp-size sets the attention data-parallel width. defines: TestAttnDpSize, TestPublishedAttnDpSize |
| [test/registered/unit/server_args/test_compute_world_size.py :L12-L36](../../../../OSS/sglang/test/registered/unit/server_args/test_compute_world_size.py#L12-L36) | .py | doc: Unit tests for compute_world_size -- no server, no model loading. defines: TestComputeWorldSize |
| [test/registered/unit/server_args/test_declared_fallbacks.py :L43-L67](../../../../OSS/sglang/test/registered/unit/server_args/test_declared_fallbacks.py#L43-L67) | .py | doc: A field can declare what it means when nobody said anything. defines: _resolved, TestAFallbackIsWhatNobodySaid, TestAPassDecidingStillSeesUnset |
| [test/registered/unit/server_args/test_hicache_dsa_dcp_gate.py :L22-L46](../../../../OSS/sglang/test/registered/unit/server_args/test_hicache_dsa_dcp_gate.py#L22-L46) | .py | doc: HiCache with DSA DCP is accepted only for a ROCm DSA NextN MTP draft. defines: _override_cfg, _platform, _server_args, TestDsaDcpHiCacheOverride, TestHiCacheDcpDraftGate |
| [test/registered/unit/server_args/test_mamba_extra_buffer_platform.py :L13-L37](../../../../OSS/sglang/test/registered/unit/server_args/test_mamba_extra_buffer_platform.py#L13-L37) | .py | defines: _validate, TestMambaExtraBufferPlatform |
| [test/registered/unit/server_args/test_model_config_cache.py :L52-L76](../../../../OSS/sglang/test/registered/unit/server_args/test_model_config_cache.py#L52-L76) | .py | doc: `model_config_of()` caches, and the key is the path the record carried. defines: TestTheModelConfigCache |
| [test/registered/unit/server_args/test_model_source_paths.py :L65-L89](../../../../OSS/sglang/test/registered/unit/server_args/test_model_source_paths.py#L65-L89) | .py | doc: The model-source axis, on PR CI. defines: _ModelSourceCase, TestTheGgufArm, TestTheModelScopeArm, TestTheRemoteConnectorArm |
| [test/registered/unit/server_args/test_page_major_backend_allowlist.py :L50-L74](../../../../OSS/sglang/test/registered/unit/server_args/test_page_major_backend_allowlist.py#L50-L74) | .py | doc: `--enable-page-major-kv-layout` full-attention backend allowlist. defines: _accepts, TestPageMajorBackendAllowlist |
| [test/registered/unit/server_args/test_record_holds_the_raw_input.py :L61-L85](../../../../OSS/sglang/test/registered/unit/server_args/test_record_holds_the_raw_input.py#L61-L85) | .py | doc: After resolution the record still holds exactly what the caller passed. defines: TestRecordHoldsTheRawInput |
| [test/registered/unit/server_args/test_resolution_declarations.py :L119-L143](../../../../OSS/sglang/test/registered/unit/server_args/test_resolution_declarations.py#L119-L143) | .py | doc: Resolution writes are recorded, not just applied. defines: shape_key, _stash_overlay, _live_topology_leaves, TestResolutionDeclarations, TestDeclaredValuesAreNotEditedLater |
| [test/registered/unit/server_args/test_resolution_hook_registry.py :L46-L70](../../../../OSS/sglang/test/registered/unit/server_args/test_resolution_hook_registry.py#L46-L70) | .py | doc: Unit tests for the out-of-tree resolution-hook registry: whitelist defines: _IsolatedRegistry, TestWhitelist, TestWhitelistMatchesThePipeline, TestRunHook, TestEndToEnd |
| [test/registered/unit/server_args/test_resolution_is_reproducible.py :L182-L206](../../../../OSS/sglang/test/registered/unit/server_args/test_resolution_is_reproducible.py#L182-L206) | .py | doc: Resolution is a pure function of the raw input plus this node's environment. defines: _RestoresProcessState, TestResolutionIsReproducible, TestALateDeclarationKeepsTheResolution, TestR… |
| [test/registered/unit/server_args/test_server_args.py :L157-L181](../../../../OSS/sglang/test/registered/unit/server_args/test_server_args.py#L157-L181) | .py | defines: TestServerArgsPositionalOrder, TestMuseSparkLaunchDefaults, TestPrepareServerArgs, TestWatermarkServerArgs, TestMmEncoderDataParallelLogging, TestAdminApiKeyEnv, TestTokenSpaceProc… |
| [test/registered/unit/server_args/test_server_args_docs_coverage.py :L44-L68](../../../../OSS/sglang/test/registered/unit/server_args/test_server_args_docs_coverage.py#L44-L68) | .py | doc: Every live ServerArgs flag needs a row in server_arguments.mdx and every flag defines: _undocumented, _parser_actions, _doc_rows, _flags_in, TestServerArgsDocsCoverage |
| [test/registered/unit/server_args/test_unified_memory_spec_gate.py :L40-L64](../../../../OSS/sglang/test/registered/unit/server_args/test_unified_memory_spec_gate.py#L40-L64) | .py | doc: `--enable-unified-memory` speculative-decoding gates. defines: _PlainHFConfig, _accepts, TestUnifiedMemorySpecGate, TestUnifiedMemoryPDBackends |
| [test/registered/unit/server_args/test_unified_prefill_cuda_graph_gate.py :L54-L78](../../../../OSS/sglang/test/registered/unit/server_args/test_unified_prefill_cuda_graph_gate.py#L54-L78) | .py | doc: `--enable-unified-memory` and PREFILL cuda-graph capture. defines: _run_handler, _run_handler_on_record, TestUnifiedPrefillCudaGraphGate, TestUnifiedTrtllmMhaDecodeGraphGate |
| [test/registered/unit/server_args/test_unified_tbo_gate.py :L36-L60](../../../../OSS/sglang/test/registered/unit/server_args/test_unified_tbo_gate.py#L36-L60) | .py | doc: `--enable-unified-memory` refuses `--enable-two-batch-overlap`. defines: _run_handler, TestUnifiedTboGate |
| [test/registered/unit/server_args/test_unlimited_ocr_v2_server_args.py :L15-L39](../../../../OSS/sglang/test/registered/unit/server_args/test_unlimited_ocr_v2_server_args.py#L15-L39) | .py | doc: Unlimited-OCR v2 server-argument validation. defines: _v2_hf_config, _declared_overrides, TestDocSplitPageWindows, TestUnsupportedServingModes |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
