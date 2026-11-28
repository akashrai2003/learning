# SRT managers

**Scope:** python/sglang/srt/managers · **Tracked files:** 70 · **Revision:** 0d311f2508d8

Tokenizer, scheduler, detokenizer, worker-facing managers own request state, process messages, batching and streaming; follow one request across process/channel boundaries.

## How the files collaborate

Request state crosses process boundaries here. Trace the public manager entrypoint to its typed request/result message, the IPC send/receive pair, and the scheduler/detokenizer owner; then read cleanup, cancellation, watchdog, and restart handling. Shared mutable request maps and async waiters are concurrency-critical.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 70 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [python/sglang/srt/managers/async_d2h_copy_worker.py :L11-L35](../../../../OSS/sglang/python/sglang/srt/managers/async_d2h_copy_worker.py#L11-L35) | .py | defines: HostCopyDone, AsyncD2HCopyWorker |
| [python/sglang/srt/managers/async_dynamic_batch_tokenizer.py :L17-L41](../../../../OSS/sglang/python/sglang/srt/managers/async_dynamic_batch_tokenizer.py#L17-L41) | .py | doc: Asynchronous dynamic batch tokenizer for SGLang. defines: AsyncDynamicbatchTokenizer |
| [python/sglang/srt/managers/auxiliary_output.py :L15-L39](../../../../OSS/sglang/python/sglang/srt/managers/auxiliary_output.py#L15-L39) | .py | doc: Auxiliary outputs carried through the generation-result lifecycle. defines: CommittedTokens, DeviceAuxiliaryOutput, HostAuxiliaryOutput, CompositeHostAuxiliaryOutput, CompositeDeviceAu… |
| [python/sglang/srt/managers/cache_controller.py :L64-L88](../../../../OSS/sglang/python/sglang/srt/managers/cache_controller.py#L64-L88) | .py | defines: storage_model_name, LayerLoadingEvent, LayerDoneCounter, CacheOperation, HiCacheAck, PrefetchAck, StorageOperation, PrefetchOperation … |
| [python/sglang/srt/managers/communicator.py :L13-L37](../../../../OSS/sglang/python/sglang/srt/managers/communicator.py#L13-L37) | .py | defines: FanOutCommunicator |
| [python/sglang/srt/managers/configure_logging.py :L31-L55](../../../../OSS/sglang/python/sglang/srt/managers/configure_logging.py#L31-L55) | .py | doc: Copyright 2023-2025 SGLang Team defines: _parse_args, _build_payload |
| [python/sglang/srt/managers/data_parallel_controller.py :L102-L126](../../../../OSS/sglang/python/sglang/srt/managers/data_parallel_controller.py#L102-L126) | .py | doc: A controller that dispatches requests to multiple data parallel workers. defines: WorkerPortHandshake, DPRoutingUnavailable, LoadBalanceMethod, DPBudget, DataParallelController, run_sc… |
| [python/sglang/srt/managers/deferred_output.py :L18-L29](../../../../OSS/sglang/python/sglang/srt/managers/deferred_output.py#L18-L29) | .py | doc: Completion contract for ``Scheduler.defer_response(req, completion)``. defines: ResponseCompletion |
| [python/sglang/srt/managers/detokenizer_manager.py :L80-L104](../../../../OSS/sglang/python/sglang/srt/managers/detokenizer_manager.py#L80-L104) | .py | doc: DetokenizerManager is a process that detokenizes the token ids. defines: DetokenizerManager, run_detokenizer_process |
| [python/sglang/srt/managers/disagg_service.py :L17-L41](../../../../OSS/sglang/python/sglang/srt/managers/disagg_service.py#L17-L41) | .py | doc: Start bootstrap/kv-store-related server defines: start_disagg_service, rust_server_serves_kv_bootstrap, start_disagg_service_for_rust_server, maybe_create_ascend_config_store |
| [python/sglang/srt/managers/embed_types.py :L31-L55](../../../../OSS/sglang/python/sglang/srt/managers/embed_types.py#L31-L55) | .py | doc: Structs for embedding injection. defines: PositionalEmbeds, validate_positional_embed_overrides |
| [python/sglang/srt/managers/hisparse_coordinator.py :L84-L108](../../../../OSS/sglang/python/sglang/srt/managers/hisparse_coordinator.py#L84-L108) | .py | defines: HiSparseAct, HiSparseTokenStats, resolve_shared_index_layers, _build_prefetch_groups, HiSparseSpecSwapManager, HiSparseCoordinator |
| [python/sglang/srt/managers/incremental_detokenize.py :L27-L51](../../../../OSS/sglang/python/sglang/srt/managers/incremental_detokenize.py#L27-L51) | .py | doc: The detokenizer's incremental decoding: the DetokenizeHeader the scheduler defines: _is_chinese_char, find_printable_text, DetokenizeHeader, build_detokenize_header, _clamp_decode_ids,… |
| [python/sglang/srt/managers/io_struct.py :L97-L121](../../../../OSS/sglang/python/sglang/srt/managers/io_struct.py#L97-L121) | .py | doc: The definition of objects transferred between different defines: BaseReq, BaseBatchReq, MMInputsProcessError, BeamSearchOutput, PickleWrapper, SessionParams, _mm_input_count, _check_mm… |
| [python/sglang/srt/managers/kv_hints.py :L16-L40](../../../../OSS/sglang/python/sglang/srt/managers/kv_hints.py#L16-L40) | .py | doc: Versioned KV-hint envelope carried on a request. defines: KvHintAction, KvHintsEnvelope, decode_kv_hints_envelope |
| [python/sglang/srt/managers/load_snapshot.py :L75-L99](../../../../OSS/sglang/python/sglang/srt/managers/load_snapshot.py#L75-L99) | .py | doc: Load snapshot: publish scheduler load metrics for DP balancing and /v1/loads. defines: should_use_zmq, _tokenizer_load_snapshot_owner_caller, zmq_reader_owner, MemoryMetrics, Speculati… |
| [python/sglang/srt/managers/lpm_opportunity.py :L9-L33](../../../../OSS/sglang/python/sglang/srt/managers/lpm_opportunity.py#L9-L33) | .py | doc: Bounded-window opportunity estimates for cache-aware scheduling. defines: _lcp, _union_size, competition_opportunity |
| [python/sglang/srt/managers/min_free_slots_delayer.py :L4-L28](../../../../OSS/sglang/python/sglang/srt/managers/min_free_slots_delayer.py#L4-L28) | .py | defines: resolve_min_free_slots, MinFreeSlotsDelayer |
| [python/sglang/srt/managers/mm_schedule.py :L28-L52](../../../../OSS/sglang/python/sglang/srt/managers/mm_schedule.py#L28-L52) | .py | doc: Multimodal embedding scheduling and cache coordination. defines: init_mm_embedding_cache, get_embedding_chunk, _get_precomputed_embedding, PrefetchedEmbeddingFunc, _prefetched_source, … |
| [python/sglang/srt/managers/mm_utils.py :L66-L90](../../../../OSS/sglang/python/sglang/srt/managers/mm_utils.py#L66-L90) | .py | doc: Multi-modality utils defines: init_feature_buffer, reset_buffer_offset, is_feature_buffer_initialized, try_add_to_buffer, duplicate_pad_mm_input_ids, pad_mm_token_pairs, _mm_placeholde… |
| [python/sglang/srt/managers/multi_tokenizer_mixin.py :L89-L113](../../../../OSS/sglang/python/sglang/srt/managers/multi_tokenizer_mixin.py#L89-L113) | .py | defines: SocketMapping, _extract_field_by_index, _extract_output_ids_by_indices, _extract_pooled_hidden_states_by_index, _CannotSplitBatch, _extract_field_by_indices, _handle_output_by_inde… |
| [python/sglang/srt/managers/multimodal_processor.py :L24-L48](../../../../OSS/sglang/python/sglang/srt/managers/multimodal_processor.py#L24-L48) | .py | defines: import_processors, get_mm_processor_cls, get_mm_processor |
| [python/sglang/srt/managers/overlap_utils.py :L26-L50](../../../../OSS/sglang/python/sglang/srt/managers/overlap_utils.py#L26-L50) | .py | defines: decide_needs_cpu_seq_lens, decide_needs_confidence_relay, spec_relay_bypass_enabled, _assert_nonneg_and_invalidate, FutureRelayBuffers, offer_future_relay_buffers, resolve_forward_… |
| [python/sglang/srt/managers/positional_embeds_transport.py :L24-L48](../../../../OSS/sglang/python/sglang/srt/managers/positional_embeds_transport.py#L24-L48) | .py | doc: Send CUDA override embeds to the scheduler through a CUDA IPC pool, not by value. defines: PositionalEmbedsTransport |
| [python/sglang/srt/managers/prefill_delayer.py :L26-L50](../../../../OSS/sglang/python/sglang/srt/managers/prefill_delayer.py#L26-L50) | .py | defines: RecentPrefillBatchSizeTracker, _State, _NegotiateOutput, PrefillDelayer, PrefillDelayerSinglePassExecutor, _record_single_pass_result |
| [python/sglang/srt/managers/req_types.py :L54-L78](../../../../OSS/sglang/python/sglang/srt/managers/req_types.py#L54-L78) | .py | doc: Request data types shared by io_struct and the scheduler. defines: get_return_hidden_states_mode, get_request_return_hidden_states_mode, _compute_pad_values, MultimodalDataItem, Multim… |
| [python/sglang/srt/managers/schedule_batch.py :L180-L204](../../../../OSS/sglang/python/sglang/srt/managers/schedule_batch.py#L180-L204) | .py | defines: get_batch_return_hidden_states_mode, sanity_check_mm_pad_shift_value, split_cached_prefix_by_tier, ReqLogprob, ReqKvInfo, Req, _MambaRadixCacheV2TrackEntry, _gather_mamba_track_ind… |
| [python/sglang/srt/managers/schedule_policy.py :L105-L129](../../../../OSS/sglang/python/sglang/srt/managers/schedule_policy.py#L105-L129) | .py | defines: _use_exact_chunk_fill, _ceil_div, estimate_prefill_extend_tile_metrics, CacheAwarePolicy, CacheAgnosticPolicy, SchedulePolicy, AddReqResult, _PrefillAdmission … |
| [python/sglang/srt/managers/scheduler.py :L466-L490](../../../../OSS/sglang/python/sglang/srt/managers/scheduler.py#L466-L490) | .py | defines: _prewarm_hccl_group, _MultimodalInputBroadcast, _MultimodalInputProcessingError, _accumulate_decode_moment, Scheduler, dispatch_event_loop, _dispatch_event_loop_once, resolve_spawn… |
| [python/sglang/srt/managers/scheduler_components/__init__.py](../../../../OSS/sglang/python/sglang/srt/managers/scheduler_components/__init__.py) | .py | Python implementation/support module; follow imports and callers. |
| [python/sglang/srt/managers/scheduler_components/batch_result_processor.py :L91-L115](../../../../OSS/sglang/python/sglang/srt/managers/scheduler_components/batch_result_processor.py#L91-L115) | .py | defines: _top_logprobs_to_lists, _get_speculative_output_stride, materialize_typed_customized_info, _record_token_values, _rows_to_lists, SchedulerBatchResultProcessor |
| [python/sglang/srt/managers/scheduler_components/deferred_responses.py :L29-L53](../../../../OSS/sglang/python/sglang/srt/managers/scheduler_components/deferred_responses.py#L29-L53) | .py | defines: DeferredResponses |
| [python/sglang/srt/managers/scheduler_components/dp_attn.py :L69-L93](../../../../OSS/sglang/python/sglang/srt/managers/scheduler_components/dp_attn.py#L69-L93) | .py | defines: exchange_sync_rows, _spec_input_cuda_graph_compatible, _resolve_elastic_world_num_dp_ranks, MLPSyncBatchInfo, _update_gather_batch, should_skip_scheduler_all_gather, _local_decode_… |
| [python/sglang/srt/managers/scheduler_components/dynamic_chunk_sizer.py :L37-L61](../../../../OSS/sglang/python/sglang/srt/managers/scheduler_components/dynamic_chunk_sizer.py#L37-L61) | .py | defines: DynamicChunkSizer, ChunkSizePredictor |
| [python/sglang/srt/managers/scheduler_components/exit_ledger.py :L22-L42](../../../../OSS/sglang/python/sglang/srt/managers/scheduler_components/exit_ledger.py#L22-L42) | .py | doc: CI-only check that a request exits and sends its final output at most once. defines: record_exit, record_send |
| [python/sglang/srt/managers/scheduler_components/flush_wrapper.py :L8-L32](../../../../OSS/sglang/python/sglang/srt/managers/scheduler_components/flush_wrapper.py#L8-L32) | .py | defines: SchedulerFlushWrapper |
| [python/sglang/srt/managers/scheduler_components/gc_freezer.py :L15-L39](../../../../OSS/sglang/python/sglang/srt/managers/scheduler_components/gc_freezer.py#L15-L39) | .py | defines: GCFreezer |
| [python/sglang/srt/managers/scheduler_components/idle_sleeper.py :L16-L40](../../../../OSS/sglang/python/sglang/srt/managers/scheduler_components/idle_sleeper.py#L16-L40) | .py | defines: IdleSleeper, RustServerIdleSleeper |
| [python/sglang/srt/managers/scheduler_components/internal_state.py :L33-L57](../../../../OSS/sglang/python/sglang/srt/managers/scheduler_components/internal_state.py#L33-L57) | .py | doc: Readback and runtime updates for the scheduler's internal state. defines: UpdateRejected, SchedulerInternalStateController, _UpdateHandler, _override |
| [python/sglang/srt/managers/scheduler_components/invariant_checker.py :L65-L89](../../../../OSS/sglang/python/sglang/srt/managers/scheduler_components/invariant_checker.py#L65-L89) | .py | defines: SchedulerInvariantChecker, create_scheduler_watchdog |
| [python/sglang/srt/managers/scheduler_components/ipc_channels.py :L17-L41](../../../../OSS/sglang/python/sglang/srt/managers/scheduler_components/ipc_channels.py#L17-L41) | .py | defines: SchedulerIpcChannels |
| [python/sglang/srt/managers/scheduler_components/kv_events_publisher.py :L31-L55](../../../../OSS/sglang/python/sglang/srt/managers/scheduler_components/kv_events_publisher.py#L31-L55) | .py | defines: KvMetrics, SchedulerKvEventsPublisher |
| [python/sglang/srt/managers/scheduler_components/load_inquirer.py :L36-L60](../../../../OSS/sglang/python/sglang/srt/managers/scheduler_components/load_inquirer.py#L36-L60) | .py | defines: SchedulerLoadInquirer |
| [python/sglang/srt/managers/scheduler_components/load_publisher.py :L71-L95](../../../../OSS/sglang/python/sglang/srt/managers/scheduler_components/load_publisher.py#L71-L95) | .py | doc: Per-scheduler load reporting for load-aware routers. defines: LoadStat, _open_pub_socket, SchedulerLoadPublisher |
| [python/sglang/srt/managers/scheduler_components/logprob_result_processor.py :L24-L48](../../../../OSS/sglang/python/sglang/srt/managers/scheduler_components/logprob_result_processor.py#L24-L48) | .py | defines: SchedulerLogprobResultProcessor |
| [python/sglang/srt/managers/scheduler_components/memory_usage.py :L8-L32](../../../../OSS/sglang/python/sglang/srt/managers/scheduler_components/memory_usage.py#L8-L32) | .py | defines: combine_graph_memory_usage, build_memory_usage |
| [python/sglang/srt/managers/scheduler_components/metrics_reporter.py :L85-L109](../../../../OSS/sglang/python/sglang/srt/managers/scheduler_components/metrics_reporter.py#L85-L109) | .py | defines: _CacheHitRateWindow, _decode_total_seq_lens, _prefill_attention_pairs, PrefillStats, _SchedulerTimeAccountingSnapshot, _ForwardOccupancyLogWindow, SchedulerMetricsReporter |
| [python/sglang/srt/managers/scheduler_components/new_token_ratio_tracker.py :L14-L38](../../../../OSS/sglang/python/sglang/srt/managers/scheduler_components/new_token_ratio_tracker.py#L14-L38) | .py | defines: NewTokenRatioTracker |
| [python/sglang/srt/managers/scheduler_components/output_sender.py :L8-L29](../../../../OSS/sglang/python/sglang/srt/managers/scheduler_components/output_sender.py#L8-L29) | .py | defines: SenderWrapper |
| [python/sglang/srt/managers/scheduler_components/output_streamer.py :L68-L92](../../../../OSS/sglang/python/sglang/srt/managers/scheduler_components/output_streamer.py#L68-L92) | .py | defines: OutputSink, _scheduler_decode_latency, SchedulerOutputStreamer, _GenerationStreamAccumulator |
| [python/sglang/srt/managers/scheduler_components/pause_state.py :L13-L37](../../../../OSS/sglang/python/sglang/srt/managers/scheduler_components/pause_state.py#L13-L37) | .py | defines: PauseState |
| [python/sglang/srt/managers/scheduler_components/pool_stats_observer.py :L31-L55](../../../../OSS/sglang/python/sglang/srt/managers/scheduler_components/pool_stats_observer.py#L31-L55) | .py | defines: kv_private_tokens, kv_private_window_tokens, kv_mamba_slots, WindowPoolStats, PoolStats, SchedulerPoolStatsObserver |
| [python/sglang/srt/managers/scheduler_components/prefill_busy_clock.py :L9-L33](../../../../OSS/sglang/python/sglang/srt/managers/scheduler_components/prefill_busy_clock.py#L9-L33) | .py | doc: Busy time of a disaggregated prefill engine, as reported to the autoscaler. defines: PrefillBusyClock |
| [python/sglang/srt/managers/scheduler_components/profiler_manager.py :L49-L73](../../../../OSS/sglang/python/sglang/srt/managers/scheduler_components/profiler_manager.py#L49-L73) | .py | defines: SchedulerProfilerManager |
| [python/sglang/srt/managers/scheduler_components/recv_skipper.py :L13-L37](../../../../OSS/sglang/python/sglang/srt/managers/scheduler_components/recv_skipper.py#L13-L37) | .py | defines: SchedulerRecvSkipper |
| [python/sglang/srt/managers/scheduler_components/request_list.py :L22-L46](../../../../OSS/sglang/python/sglang/srt/managers/scheduler_components/request_list.py#L22-L46) | .py | defines: ListKind, assert_empty, ReqList, KeyedReqList, IndexedReqList, move |
| [python/sglang/srt/managers/scheduler_components/request_receiver.py :L73-L97](../../../../OSS/sglang/python/sglang/srt/managers/scheduler_components/request_receiver.py#L73-L97) | .py | defines: SchedulerRequestReceiver, _draw_filler_seeds, _broadcast_via_exchange |
| [python/sglang/srt/managers/scheduler_components/request_retirer.py :L32-L56](../../../../OSS/sglang/python/sglang/srt/managers/scheduler_components/request_retirer.py#L32-L56) | .py | defines: RequestRetirer, _leave_owner_list |
| [python/sglang/srt/managers/scheduler_components/shm_tag_exchange.py :L48-L72](../../../../OSS/sglang/python/sglang/srt/managers/scheduler_components/shm_tag_exchange.py#L48-L72) | .py | doc: Shared-memory all-gather of a few small integers among the ranks of one host. defines: ShmTagExchange, _LeaderLink, HierTagExchange, get_shm_exchange, fold_u64 |
| [python/sglang/srt/managers/scheduler_components/state_check.py :L22-L46](../../../../OSS/sglang/python/sglang/srt/managers/scheduler_components/state_check.py#L22-L46) | .py | doc: The vocabulary of a scheduler state check. defines: CheckPhase, StateCheck, StateCheckError, Severity, FailureReporter |
| [python/sglang/srt/managers/scheduler_components/weight_updater.py :L84-L108](../../../../OSS/sglang/python/sglang/srt/managers/scheduler_components/weight_updater.py#L84-L108) | .py | defines: _merge_checksum_payloads, _parse_runner_selector, PluginWeightUpdateContext, _WeightUpdateSession, SchedulerWeightUpdaterManager, _is_later_dp_replica, _export_static_state, _impor… |
| [python/sglang/srt/managers/scheduler_input_blocker.py :L25-L49](../../../../OSS/sglang/python/sglang/srt/managers/scheduler_input_blocker.py#L25-L49) | .py | defines: SchedulerInputBlocker, _State, input_blocker_guard_region |
| [python/sglang/srt/managers/scheduler_pp_mixin.py :L74-L98](../../../../OSS/sglang/python/sglang/srt/managers/scheduler_pp_mixin.py#L74-L98) | .py | defines: _pp_can_skip_output_comm, _pp_routed_experts_slots, _pp_snapshot_forward_batch, _pp_exchange_outputs_before_forward, PPBatchMetadata, SchedulerPPMixin |
| [python/sglang/srt/managers/shortest_prefill_load.py :L21-L45](../../../../OSS/sglang/python/sglang/srt/managers/shortest_prefill_load.py#L21-L45) | .py | doc: Load-scaled shortest-prefill-first: a class boundary and a prefill token budget defines: ShortestPrefillLoadScaling |
| [python/sglang/srt/managers/tokenizer_control_mixin.py :L164-L188](../../../../OSS/sglang/python/sglang/srt/managers/tokenizer_control_mixin.py#L164-L188) | .py | defines: _merge_lora_update_results, _lora_load_needs_cleanup, check_one_payload_per_engine_rank, TokenizerControlMixin |
| [python/sglang/srt/managers/tokenizer_manager.py :L258-L282](../../../../OSS/sglang/python/sglang/srt/managers/tokenizer_manager.py#L258-L282) | .py | doc: TokenizerManager is a process that tokenizes the text. defines: elastic_stage_plan, _validate_watermark_request, _reject_missing_dispatched_encoder_embedding, ReqState, _slice_streamin… |
| [python/sglang/srt/managers/tokenizer_manager_score_mixin.py :L35-L59](../../../../OSS/sglang/python/sglang/srt/managers/tokenizer_manager_score_mixin.py#L35-L59) | .py | defines: ScoreResult, TokenizerManagerScoreMixin |
| [python/sglang/srt/managers/tp_worker.py :L88-L112](../../../../OSS/sglang/python/sglang/srt/managers/tp_worker.py#L88-L112) | .py | doc: A tensor parallel worker. defines: BaseTpWorker, TpModelWorker |
| [python/sglang/srt/managers/uniboost_gamma_ada.py :L28-L52](../../../../OSS/sglang/python/sglang/srt/managers/uniboost_gamma_ada.py#L28-L52) | .py | doc: gamma-Ada: adapts the UniBoost boost rate gamma to the latency tail. defines: GammaAdaController |
| [python/sglang/srt/managers/utils.py :L57-L81](../../../../OSS/sglang/python/sglang/srt/managers/utils.py#L57-L81) | .py | defines: _async_d2h_top_logprobs, allocate_distinct_stream, is_war_barrier_enabled, _async_d2h_rows, GenerationBatchResult, get_preserve_last_token_id, truncate_input_ids, get_request_lengt… |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).

<!-- OSS_CURRICULUM_BACKLINKS:v1 -->
## Curriculum connections

These readings connect the implementation in this component to its theory and practice. Use the source line in each reading to follow the same behavior back into code.

### Original readings and projects
- [Module 15 — Multimodal Inference](../../../originals/inference-engineering-curriculum/modules/15-multimodal-inference.md)
- [Module 34 — Continuous Batching, Chunked Prefill, and Prefix Cache](../../../originals/inference-engineering-curriculum/modules/34-continuous-batching-chunked-prefill-and-prefix-cache.md)
- [Module 47 — SGLang Internals and Contributions](../../../originals/inference-engineering-curriculum/modules/47-sglang-internals-and-contributions.md)

### Combined weekly plans
- [Week 23: Cache allocation and serving schedules](../../../weeks/week-23.md)
- [Week 24: Buffer 2 — consolidate quantization, kernels and serving](../../../weeks/week-24.md)
- [Week 25: A production runtime: vLLM as the default](../../../weeks/week-25.md)
- [Week 32: Architecture breadth and one focused model port](../../../weeks/week-32.md)
- [Week 33: Runtime alternatives and deployment choices](../../../weeks/week-33.md)
- [Week 34: Integrate the flagship](../../../weeks/week-34.md)
