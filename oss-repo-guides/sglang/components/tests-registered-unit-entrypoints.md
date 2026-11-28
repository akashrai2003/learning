# Registered tests: unit/entrypoints

**Scope:** test/registered/unit/entrypoints · **Tracked files:** 19 · **Revision:** 0d311f2508d8

CI-registered behavior with hardware, model, stage and runtime-cost metadata. Read registration constants, fixtures, suite inclusion and source contract together.

## How the files collaborate

Tests define the observable boundary for their named subsystem. Start with registration metadata/fixtures and the assertion, then find the implementation under test; note skips, required accelerator, model assets, marks and cleanup. A passing test only covers the shapes, modes and platform it actually executes.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 19 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [test/registered/unit/entrypoints/test_embedding_responses.py :L22-L46](../../../../OSS/sglang/test/registered/unit/entrypoints/test_embedding_responses.py#L22-L46) | .py | doc: JSON encoding of the OpenAI `/v1/embeddings` route, checked without a server. defines: TestEmbeddingResponses |
| [test/registered/unit/entrypoints/test_engine_encode.py :L16-L40](../../../../OSS/sglang/test/registered/unit/entrypoints/test_engine_encode.py#L16-L40) | .py | doc: Engine.encode / async_encode request construction, with a stub tokenizer manager. defines: _RecordingTokenizerManager, _make_engine, TestEngineEncode |
| [test/registered/unit/entrypoints/test_generate_api_contract.py :L22-L46](../../../../OSS/sglang/test/registered/unit/entrypoints/test_generate_api_contract.py#L22-L46) | .py | doc: The `/generate` schema gate (`entrypoints/api_contract.py`): the typed media defines: TestGenerateContract, TestGenerateRouteGate, TestGenerateStreamWrites |
| [test/registered/unit/entrypoints/test_grpc_bridge.py :L17-L41](../../../../OSS/sglang/test/registered/unit/entrypoints/test_grpc_bridge.py#L17-L41) | .py | defines: _ChunkStatus, _RecordingCallback, _FakeTokenizerManager, _make_runtime_handle, TestNativeGrpcParallelResponses, TestNativeGrpcOpenAIResponses, TestEngineStateNotifications, TestSer… |
| [test/registered/unit/entrypoints/test_http_server_auth_levels.py :L53-L77](../../../../OSS/sglang/test/registered/unit/entrypoints/test_http_server_auth_levels.py#L53-L77) | .py | defines: TestAuthLevels |
| [test/registered/unit/entrypoints/test_http_server_port_reservation.py :L30-L54](../../../../OSS/sglang/test/registered/unit/entrypoints/test_http_server_port_reservation.py#L30-L54) | .py | doc: The HTTP server binds host:port only after the model is loaded, so until then defines: _LoadFailed, _bind_error, _connect_error, _close, _launch, uvicorn_log, no_rust_server, test_http… |
| [test/registered/unit/entrypoints/test_http_server_reuseport.py :L28-L52](../../../../OSS/sglang/test/registered/unit/entrypoints/test_http_server_reuseport.py#L28-L52) | .py | doc: With --enable-http-worker-reuseport every uvicorn worker must own a private defines: restore_signal_handlers, config, _start, test_worker_listener_lifecycle, test_partial_spawn_failure… |
| [test/registered/unit/entrypoints/test_http_server_warmup.py :L15-L39](../../../../OSS/sglang/test/registered/unit/entrypoints/test_http_server_warmup.py#L15-L39) | .py | defines: TestDisaggregationServerWarmup |
| [test/registered/unit/entrypoints/test_ready.py :L13-L37](../../../../OSS/sglang/test/registered/unit/entrypoints/test_ready.py#L13-L37) | .py | defines: _call_endpoint, TestReadyEndpoint, TestSageMakerPingEndpoint |
| [test/registered/unit/entrypoints/test_rust_server_dp_ports.py :L33-L57](../../../../OSS/sglang/test/registered/unit/entrypoints/test_rust_server_dp_ports.py#L33-L57) | .py | defines: _scheduler_for_typed_config, _reported_deployment_info, test_typed_config_forwards_resolved_launch_fields, test_deployment_info_reports_listener_dp_rank, test_typed_config_carries_… |
| [test/registered/unit/entrypoints/test_rust_server_error_frames.py :L32-L56](../../../../OSS/sglang/test/registered/unit/entrypoints/test_rust_server_error_frames.py#L32-L56) | .py | doc: Python's native `/generate` error bodies, recorded for the Rust server. defines: _StatusValueError, _Request, _tokenizer_manager, _answer, build_rust_error_frames_fixture, TestRustServ… |
| [test/registered/unit/entrypoints/test_rust_server_shutdown.py :L46-L70](../../../../OSS/sglang/test/registered/unit/entrypoints/test_rust_server_shutdown.py#L46-L70) | .py | doc: The Python side of the Rust server's SIGTERM drain: the main process relays defines: restore_sigterm, _FakeServer, test_listener_drains_on_sigterm_and_stops_schedulers_once, test_force… |
| [test/registered/unit/entrypoints/test_rust_server_startup_flags.py :L30-L54](../../../../OSS/sglang/test/registered/unit/entrypoints/test_rust_server_startup_flags.py#L30-L54) | .py | doc: Rust-server mode honors the Python HTTP server's startup flags defines: _FakeListener, listener, registered_warmup, _launch, test_warmups_run_through_the_listener_before_health_is_rele… |
| [test/registered/unit/entrypoints/test_sagemaker_invocations.py :L25-L49](../../../../OSS/sglang/test/registered/unit/entrypoints/test_sagemaker_invocations.py#L25-L49) | .py | doc: SageMaker /invocations: dispatch by body key to the chat, completions and defines: _RecordingHandler, TestSageMakerInvocations |
| [test/registered/unit/entrypoints/test_server_info.py :L48-L72](../../../../OSS/sglang/test/registered/unit/entrypoints/test_server_info.py#L48-L72) | .py | doc: Endpoint-level tests for `/server_info`. defines: _CustomModelLoader, _stub_tokenizer_manager, TestModelInfoSerialization, _call_server_info_with, TestServerInfoTransportParity, TestSe… |
| [test/registered/unit/entrypoints/test_server_warmup.py :L19-L43](../../../../OSS/sglang/test/registered/unit/entrypoints/test_server_warmup.py#L19-L43) | .py | doc: Unit tests for model-specific server warmup inputs. defines: TestVlmWarmupImage |
| [test/registered/unit/entrypoints/test_ssl_cert_refresher.py :L14-L38](../../../../OSS/sglang/test/registered/unit/entrypoints/test_ssl_cert_refresher.py#L14-L38) | .py | defines: _make_temp_pem, TestSSLCertRefresher |
| [test/registered/unit/entrypoints/test_uvicorn_worker_spawn.py :L75-L99](../../../../OSS/sglang/test/registered/unit/entrypoints/test_uvicorn_worker_spawn.py#L75-L99) | .py | doc: uvicorn workers spawned by the multi-tokenizer HTTP server must not re-run defines: _free_port, TestLaunchedBySglangEntrypoint, TestUvicornWorkerSpawn |
| [test/registered/unit/entrypoints/test_v1_loads_aggregate.py :L37-L61](../../../../OSS/sglang/test/registered/unit/entrypoints/test_v1_loads_aggregate.py#L37-L61) | .py | doc: Unit tests for /v1/loads load snapshot response behavior. defines: _temp_path, _FakeTokenizerManager, _FakeHttpTokenizerManager, TestLoadsResponse, TestLoadsStorageCounters, TestLoadsA… |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
