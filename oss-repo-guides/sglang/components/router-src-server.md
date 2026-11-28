# SGLang router: src/server

**Scope:** sgl-router/src/server · **Tracked files:** 26 · **Revision:** 0d311f2508d8

Gateway and KV-indexer code discover engines and apply health, admission, cache-aware and routing policy; router selects an engine but does not execute model kernels.

## How the files collaborate

The router entrypoint constructs configuration, discovery and server state; handlers apply admission/auth/health, choose a policy, call an engine client and stream or aggregate its response. Follow cancellation and unhealthy-engine behavior. The router selects an SRT endpoint; it does not own model weights or GPU kernels.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 26 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [sgl-router/src/server/app.rs :L26-L50](../../../../OSS/sglang/sgl-router/src/server/app.rs#L26-L50) | .rs | Rust declarations: is_infra_path, normalize_method, pod_id, access_log_and_record, log_413, messages_route, build_router, build_router_with_body_limit, tests, VecWriter |
| [sgl-router/src/server/app_context.rs :L38-L62](../../../../OSS/sglang/sgl-router/src/server/app_context.rs#L38-L62) | .rs | Rust declarations: ChatRouting, needs_request_tokens, AppContext, new, with_router_inflight_load, kv_bootstrap_admit_ready, mark_ready, mark_not_ready, is_ready, stub |
| [sgl-router/src/server/error.rs :L26-L50](../../../../OSS/sglang/sgl-router/src/server/error.rs#L26-L50) | .rs | Rust declarations: ErrorClass, status, grpc_error_class, ApiError, class, error_code, upstream_status, status_code, ErrorEnvelope, ErrorBody |
| [sgl-router/src/server/grpc.rs :L24-L48](../../../../OSS/sglang/sgl-router/src/server/grpc.rs#L24-L48) | .rs | Rust declarations: RpcResult, unserved, serve, RouterGrpc, Routed, log_call, finish, GenerateStream, generate |
| [sgl-router/src/server/header_utils.rs :L10-L34](../../../../OSS/sglang/sgl-router/src/server/header_utils.rs#L10-L34) | .rs | Rust declarations: should_forward_request_header, tests, whitelist_basics, whitelist_prefix_negatives |
| [sgl-router/src/server/inflight.rs :L29-L53](../../../../OSS/sglang/sgl-router/src/server/inflight.rs#L29-L53) | .rs | Rust declarations: InflightHttp, new, count, enter, InflightGuard, drop, TrackedBody, track_body, Data, Error |
| [sgl-router/src/server/metrics.rs :L175-L199](../../../../OSS/sglang/sgl-router/src/server/metrics.rs#L175-L199) | .rs | Rust declarations: RequestOutcome, as_str, outcome_from_status, RequestLogContext, MediaCounts, add_part, add, StreamOutcome, classify_stream_end, as_str |
| [sgl-router/src/server/mod.rs :L3-L12](../../../../OSS/sglang/sgl-router/src/server/mod.rs#L3-L12) | .rs | Rust declarations: app, app_context, error, grpc, header_utils, inflight, metrics, routes, shutdown |
| [sgl-router/src/server/routes/cache.rs :L27-L51](../../../../OSS/sglang/sgl-router/src/server/routes/cache.rs#L27-L51) | .rs | Rust declarations: FailedWorker, FlushCacheResult, from_outcomes, SnapshotParams, kv_snapshot, accepts_gzip, json_ok, json_error, FlushParams, flush_cache |
| [sgl-router/src/server/routes/chat.rs :L3-L27](../../../../OSS/sglang/sgl-router/src/server/routes/chat.rs#L3-L27) | .rs | Rust declarations: forward, openai, preparation, reorg, max_chat_body_bytes, BodyCapSource, resolve_max_body_bytes, Endpoint, chat_completions, completions |
| [sgl-router/src/server/routes/chat/forward.rs :L42-L66](../../../../OSS/sglang/sgl-router/src/server/routes/chat/forward.rs#L42-L66) | .rs | Rust declarations: LoadGuards, SelectedWorkers, HttpDispatched, forward_request, forward_request_grpc, Dispatched, dispatch, admit_decode, ReleaseOnDrop, drop |
| [sgl-router/src/server/routes/chat/openai.rs :L13-L37](../../../../OSS/sglang/sgl-router/src/server/routes/chat/openai.rs#L13-L37) | .rs | Rust declarations: respond, generate_result, unary_reply, stream_data, after, json_response, sse_data, tests, responder, unary_decoding_preserves_engine_errors_and_malformed_text |
| [sgl-router/src/server/routes/chat/preparation.rs :L32-L56](../../../../OSS/sglang/sgl-router/src/server/routes/chat/preparation.rs#L32-L56) | .rs | Rust declarations: Preprocessor, new, tokenizers, forwarding_scope, lower_openai, tokenize_text, apply_sampling_overrides, forwards_text_ids, tokenize_input_text, cache_namespace |
| [sgl-router/src/server/routes/chat/reorg.rs :L18-L42](../../../../OSS/sglang/sgl-router/src/server/routes/chat/reorg.rs#L18-L42) | .rs | Rust declarations: select_workers, selection_error |
| [sgl-router/src/server/routes/health.rs :L12-L36](../../../../OSS/sglang/sgl-router/src/server/routes/health.rs#L12-L36) | .rs | Rust declarations: healthz, readyz, tests, healthz_always_200, readyz_503_when_not_ready, readyz_503_when_ready_but_registry_empty, readyz_200_when_ready_and_worker_registered, readiness_re… |
| [sgl-router/src/server/routes/messages.rs :L29-L53](../../../../OSS/sglang/sgl-router/src/server/routes/messages.rs#L29-L53) | .rs | Rust declarations: messages, count_tokens, parse, adapt, envelope_413 |
| [sgl-router/src/server/routes/metrics.rs :L27-L51](../../../../OSS/sglang/sgl-router/src/server/routes/metrics.rs#L27-L51) | .rs | Rust declarations: metrics, render_kv_bootstrap, push_gauge, push_closed_counter, render_kv_peers, render_kv_tiers, tests, kv_bootstrap_series_report_state_and_verdicts, kv_peer_series_dist… |
| [sgl-router/src/server/routes/mod.rs :L3-L15](../../../../OSS/sglang/sgl-router/src/server/routes/mod.rs#L3-L15) | .rs | Rust declarations: cache, chat, health, messages, metrics, models, reply, responses, tokenize, unsupported |
| [sgl-router/src/server/routes/models.rs :L11-L35](../../../../OSS/sglang/sgl-router/src/server/routes/models.rs#L11-L35) | .rs | Rust declarations: ModelsList, ModelEntry, list_models, tests, lists_configured_model |
| [sgl-router/src/server/routes/reply.rs :L23-L46](../../../../OSS/sglang/sgl-router/src/server/routes/reply.rs#L23-L46) | .rs | Rust declarations: model_supports_inline_system, is_sse, rebuild |
| [sgl-router/src/server/routes/responses.rs :L25-L49](../../../../OSS/sglang/sgl-router/src/server/routes/responses.rs#L25-L49) | .rs | Rust declarations: responses, adapt |
| [sgl-router/src/server/routes/tokenize.rs :L16-L40](../../../../OSS/sglang/sgl-router/src/server/routes/tokenize.rs#L16-L40) | .rs | Rust declarations: TokenizeRequest, TokenizeResponse, DetokenizeRequest, DetokenizeResponse, served_tokenizer, tokenize, detokenize, tests, ctx_with_tiny, tokenize_round_trip |
| [sgl-router/src/server/routes/unsupported.rs :L21-L45](../../../../OSS/sglang/sgl-router/src/server/routes/unsupported.rs#L21-L45) | .rs | Rust declarations: unsupported, tests, unsupported_paths_answer_501 |
| [sgl-router/src/server/routes/worker_info.rs :L27-L51](../../../../OSS/sglang/sgl-router/src/server/routes/worker_info.rs#L27-L51) | .rs | Rust declarations: server_info, model_info, health_generate, forward_to_first_stage, select, pools, pick, forward, tests, spawn_engine |
| [sgl-router/src/server/routes/workers.rs :L21-L45](../../../../OSS/sglang/sgl-router/src/server/routes/workers.rs#L21-L45) | .rs | Rust declarations: WorkerListQuery, create_worker, list_workers, get_worker, replace_worker, remove_worker, control, mutation_auth_rejection, worker_input, expected_revision |
| [sgl-router/src/server/shutdown.rs :L46-L70](../../../../OSS/sglang/sgl-router/src/server/shutdown.rs#L46-L70) | .rs | Rust declarations: drain_for_termination, tests, drain_zero_flips_readiness_without_pausing, drain_holds_for_the_delay_after_flipping_readiness, drain_holds_for_exactly_the_configured_delay… |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
