# SRT disaggregation

**Scope:** python/sglang/srt/disaggregation · **Tracked files:** 51 · **Revision:** 0d311f2508d8

SRT subsystem; follow public entry points into state owners, shared contracts and registered tests.

## How the files collaborate

Use the path and declaration cues below to locate this group’s entrypoint, contract, implementation, configuration/build inputs and nearest tests. Read these linked files in that order, then use repository-wide search to find call sites and consumers; preserve the state and error boundary described above.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 51 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [python/sglang/srt/disaggregation/ascend/__init__.py :L1-L6](../../../../OSS/sglang/python/sglang/srt/disaggregation/ascend/__init__.py#L1-L6) | .py | Python implementation/support module; follow imports and callers. |
| [python/sglang/srt/disaggregation/ascend/conn.py :L30-L54](../../../../OSS/sglang/python/sglang/srt/disaggregation/ascend/conn.py#L30-L54) | .py | defines: _build_page_interleaved_dcp_plan, AscendKVManager, AscendKVSender, AscendKVReceiver, AscendKVBootstrapServer |
| [python/sglang/srt/disaggregation/ascend/transfer_engine.py :L26-L50](../../../../OSS/sglang/python/sglang/srt/disaggregation/ascend/transfer_engine.py#L26-L50) | .py | defines: AscendTransferEngine |
| [python/sglang/srt/disaggregation/base/__init__.py :L1-L8](../../../../OSS/sglang/python/sglang/srt/disaggregation/base/__init__.py#L1-L8) | .py | Python implementation/support module; follow imports and callers. |
| [python/sglang/srt/disaggregation/base/conn.py :L17-L41](../../../../OSS/sglang/python/sglang/srt/disaggregation/base/conn.py#L17-L41) | .py | defines: StateType, KVTransferMetric, KVTransferDestination, KVArgs, KVPoll, BaseKVManager, BaseKVSender, BaseKVReceiver … |
| [python/sglang/srt/disaggregation/checksum.py :L15-L39](../../../../OSS/sglang/python/sglang/srt/disaggregation/checksum.py#L15-L39) | .py | defines: _flatten_ints, is_health_check_req, _to_page_indices_gpu, page_indices_for_request, _window_rows, state_indices_for_request, _state_indices, KvChecksumComputer |
| [python/sglang/srt/disaggregation/common/__init__.py :L1-L5](../../../../OSS/sglang/python/sglang/srt/disaggregation/common/__init__.py#L1-L5) | .py | Python implementation/support module; follow imports and callers. |
| [python/sglang/srt/disaggregation/common/bootstrap.py :L18-L42](../../../../OSS/sglang/python/sglang/srt/disaggregation/common/bootstrap.py#L18-L42) | .py | doc: Bookkeeping for bootstrap rendezvous before decode has reserved KV. defines: BootstrapRoom, DeferredBootstrap |
| [python/sglang/srt/disaggregation/common/conn.py :L92-L116](../../../../OSS/sglang/python/sglang/srt/disaggregation/common/conn.py#L92-L116) | .py | defines: _get_bootstrap_session, _pp_held_key, _PPStagingOutstanding, KVTransferError, PrefillServerInfo, PrefillRankInfo, AckTarget, AbortNotification … |
| [python/sglang/srt/disaggregation/common/dcp_pack.py :L17-L41](../../../../OSS/sglang/python/sglang/srt/disaggregation/common/dcp_pack.py#L17-L41) | .py | defines: dcp_pack_buffer_bytes, try_pack_dcp_src, dsa_index_k_item_lens, init_dcp_pack_buffers |
| [python/sglang/srt/disaggregation/common/head_slice_layout.py :L14-L38](../../../../OSS/sglang/python/sglang/srt/disaggregation/common/head_slice_layout.py#L14-L38) | .py | doc: Byte ranges that move one destination rank's KV heads between attention TP sizes. defines: HeadSliceSegment, _validate_head_split, page_row_head_segments, token_major_head_segments, pa… |
| [python/sglang/srt/disaggregation/common/staging_buffer.py :L38-L62](../../../../OSS/sglang/python/sglang/srt/disaggregation/common/staging_buffer.py#L38-L62) | .py | doc: GPU Staging Buffer for heterogeneous TP KV cache transfer. defines: _device_ptr_type_str, _check_kv_on_staging_device, _fused_gather_to_staging_kernel, _fused_scatter_from_staging_kern… |
| [python/sglang/srt/disaggregation/common/staging_handler.py :L48-L72](../../../../OSS/sglang/python/sglang/srt/disaggregation/common/staging_handler.py#L48-L72) | .py | doc: Staging handler for heterogeneous TP KV cache transfer. defines: DecodeStagingContext, PrefillStagingContext, build_staging_kv_buffer_info, DecodeStagingHandler, is_watermark_ready, ha… |
| [python/sglang/srt/disaggregation/common/utils.py :L18-L42](../../../../OSS/sglang/python/sglang/srt/disaggregation/common/utils.py#L18-L42) | .py | defines: TransferKVChunk, bind_thread_to_device, run_on_device, pack_list_of_buffers, unpack_list_of_buffers, pack_int_lists, unpack_int_lists, FastQueue … |
| [python/sglang/srt/disaggregation/decode.py :L195-L219](../../../../OSS/sglang/python/sglang/srt/disaggregation/decode.py#L195-L219) | .py | doc: Life cycle of a request in the decode server defines: _HostStagedAdmissionStats, _bootstrap_addr, _bind_root_prefix, DecodeReqToTokenPool, HybridMambaDecodeReqToTokenPool, DecodeReques… |
| [python/sglang/srt/disaggregation/decode_hicache_mixin.py :L28-L52](../../../../OSS/sglang/python/sglang/srt/disaggregation/decode_hicache_mixin.py#L28-L52) | .py | doc: HiCache integration mixins for the decode side of PD disaggregation defines: DecodePrefixMatch, HiCacheRestoreResult, _bigram_boundary_tokens, DecodeHiCachePreallocMixin, HiCacheRestor… |
| [python/sglang/srt/disaggregation/decode_kvcache_offload_manager.py :L55-L79](../../../../OSS/sglang/python/sglang/srt/disaggregation/decode_kvcache_offload_manager.py#L55-L79) | .py | defines: OffloadedState, DecodeKVCacheOffloadManager |
| [python/sglang/srt/disaggregation/decode_schedule_batch_mixin.py :L23-L47](../../../../OSS/sglang/python/sglang/srt/disaggregation/decode_schedule_batch_mixin.py#L23-L47) | .py | defines: ScheduleBatchDisaggregationDecodeMixin |
| [python/sglang/srt/disaggregation/encoder/__init__.py](../../../../OSS/sglang/python/sglang/srt/disaggregation/encoder/__init__.py) | .py | Python implementation/support module; follow imports and callers. |
| [python/sglang/srt/disaggregation/encoder/grpc_server.py :L50-L74](../../../../OSS/sglang/python/sglang/srt/disaggregation/encoder/grpc_server.py#L50-L74) | .py | doc: gRPC Encoder Server for SGLang EPD (Encode-Prefill-Decode) mode. defines: EncoderHealthServicer, SGLangEncoderServer, serve_grpc_encoder |
| [python/sglang/srt/disaggregation/encoder/http_server.py :L82-L106](../../../../OSS/sglang/python/sglang/srt/disaggregation/encoder/http_server.py#L82-L106) | .py | doc: HTTP API layer for the EPD encoder server. defines: _lifespan, _register_encoder_url_with_bootstrap, _unregister_encoder_url_from_bootstrap, launch_server, _summarise_dp_broadcast, _dr… |
| [python/sglang/srt/disaggregation/encoder/preprocessor.py :L69-L93](../../../../OSS/sglang/python/sglang/srt/disaggregation/encoder/preprocessor.py#L69-L93) | .py | doc: CPU-bound multimodal preprocessing for the EPD encoder. defines: _convert, _get_original_image_size, EncoderPreprocessResult, EncoderPreprocessor |
| [python/sglang/srt/disaggregation/encoder/receiver.py :L70-L94](../../../../OSS/sglang/python/sglang/srt/disaggregation/encoder/receiver.py#L70-L94) | .py | defines: is_epd_accelerator, _ReceiveRegistrationRunner, _mark_keep_device_embedding, EncoderBootstrapServer, _grpc_target, _normalize_embedding_ports, _grpc_scheduler_receive_url, _grpc_en… |
| [python/sglang/srt/disaggregation/encoder/runtime.py :L69-L93](../../../../OSS/sglang/python/sglang/srt/disaggregation/encoder/runtime.py#L69-L93) | .py | doc: Protocol-neutral runtime for the EPD encoder server. defines: PendingRequest, validate_encode_request, _resolve_encoder_batch_policy, EncoderScheduler, EncoderRuntime, DPDispatcher, _p… |
| [python/sglang/srt/disaggregation/encoder/server.py :L98-L122](../../../../OSS/sglang/python/sglang/srt/disaggregation/encoder/server.py#L98-L122) | .py | defines: _get_receive_condition, _notify_receive_waiters, await_task_completion_on_cancel, _await_transfer_completion, EncoderMetaRegistry, MMError, BadRequestError, InternalError … |
| [python/sglang/srt/disaggregation/fake/__init__.py :L1-L5](../../../../OSS/sglang/python/sglang/srt/disaggregation/fake/__init__.py#L1-L5) | .py | Python implementation/support module; follow imports and callers. |
| [python/sglang/srt/disaggregation/fake/conn.py :L24-L48](../../../../OSS/sglang/python/sglang/srt/disaggregation/fake/conn.py#L24-L48) | .py | defines: FakeKVManager, FakeKVSender, FakeKVReceiver |
| [python/sglang/srt/disaggregation/kv_events.py :L44-L68](../../../../OSS/sglang/python/sglang/srt/disaggregation/kv_events.py#L44-L68) | .py | doc: Copyright 2025 SGLang Team defines: select_kv_publisher_dp_rank, is_kv_publisher_rank, parse_tcp_port, parse_advertisable_tcp, parse_bindable_tcp, resolve_load_pub_range, EventBatch, K… |
| [python/sglang/srt/disaggregation/minimax.py :L9-L19](../../../../OSS/sglang/python/sglang/srt/disaggregation/minimax.py#L9-L19) | .py | doc: Page selection for MiniMax index-K transfers. defines: minimax_index_transfer_pages |
| [python/sglang/srt/disaggregation/mode.py :L8-L19](../../../../OSS/sglang/python/sglang/srt/disaggregation/mode.py#L8-L19) | .py | doc: Disaggregation mode, kept free of heavy imports for request and IPC code. defines: DisaggregationMode |
| [python/sglang/srt/disaggregation/mooncake/__init__.py :L1-L6](../../../../OSS/sglang/python/sglang/srt/disaggregation/mooncake/__init__.py#L1-L6) | .py | Python implementation/support module; follow imports and callers. |
| [python/sglang/srt/disaggregation/mooncake/buffers.py :L15-L39](../../../../OSS/sglang/python/sglang/srt/disaggregation/mooncake/buffers.py#L15-L39) | .py | doc: Names of the buffers the Mooncake path registers and writes. defines: BufferKind, MooncakeBufferKey, BufferKeys, copy_ranges, group_units |
| [python/sglang/srt/disaggregation/mooncake/conn.py :L127-L151](../../../../OSS/sglang/python/sglang/srt/disaggregation/mooncake/conn.py#L127-L151) | .py | defines: FailedSessionProbe, TransferInfo, KVArgsRegisterInfo, PeerBuffers, _DcpEntryCopy, _DcpDraftSlice, _DcpIndexK, _dcp_draft_slice_copies … |
| [python/sglang/srt/disaggregation/mooncake/draft_head_packer.py :L26-L50](../../../../OSS/sglang/python/sglang/srt/disaggregation/mooncake/draft_head_packer.py#L26-L50) | .py | doc: Packs one decode rank's draft KV heads into registered GPU staging, page by page. defines: DraftEntryJob, _StagingBuffer, DraftHeadPacker |
| [python/sglang/srt/disaggregation/mooncake/transport.py :L22-L46](../../../../OSS/sglang/python/sglang/srt/disaggregation/mooncake/transport.py#L22-L46) | .py | defines: Registration, MooncakeRemoteBuffers, MooncakeHandle, MooncakeTransport |
| [python/sglang/srt/disaggregation/mooncake/utils.py :L30-L54](../../../../OSS/sglang/python/sglang/srt/disaggregation/mooncake/utils.py#L30-L54) | .py | doc: Mooncake-specific utilities for custom memory pool management. defines: _cuda_expandable_segments_enabled, _validate_efa_allocator_compatibility, init_mooncake_custom_mem_pool, check_m… |
| [python/sglang/srt/disaggregation/mori/__init__.py :L1-L6](../../../../OSS/sglang/python/sglang/srt/disaggregation/mori/__init__.py#L1-L6) | .py | Python implementation/support module; follow imports and callers. |
| [python/sglang/srt/disaggregation/mori/buffers.py :L15-L39](../../../../OSS/sglang/python/sglang/srt/disaggregation/mori/buffers.py#L15-L39) | .py | doc: Names of the buffers the Mori path registers and writes. defines: BufferKind, MoriBufferKey, BufferKeys, copy_ranges |
| [python/sglang/srt/disaggregation/mori/conn.py :L69-L93](../../../../OSS/sglang/python/sglang/srt/disaggregation/mori/conn.py#L69-L93) | .py | defines: _normalize_state_indices_per_component, _pack_state_indices, _unpack_state_indices, _pack_mem_desc_list, _unpack_mem_desc_list, _pack_mem_desc_lists, _unpack_mem_desc_lists, Transf… |
| [python/sglang/srt/disaggregation/mori/transport.py :L40-L64](../../../../OSS/sglang/python/sglang/srt/disaggregation/mori/transport.py#L40-L64) | .py | defines: MoriRemoteBuffers, MoriHandle, _ConvertedRanges, MoriTransport |
| [python/sglang/srt/disaggregation/nixl/__init__.py :L1-L6](../../../../OSS/sglang/python/sglang/srt/disaggregation/nixl/__init__.py#L1-L6) | .py | Python implementation/support module; follow imports and callers. |
| [python/sglang/srt/disaggregation/nixl/buffers.py :L15-L39](../../../../OSS/sglang/python/sglang/srt/disaggregation/nixl/buffers.py#L15-L39) | .py | doc: Names of the buffers the NIXL path registers and writes. defines: BufferKind, NixlBufferKey, BufferKeys, copy_ranges, group_units |
| [python/sglang/srt/disaggregation/nixl/conn.py :L137-L161](../../../../OSS/sglang/python/sglang/srt/disaggregation/nixl/conn.py#L137-L161) | .py | defines: _nth, _dcp_entry_copies, _buffer_devices, _state_slot_capacities, _prepared_state_runs, _prepared_state_selectors, _PreparedStateComponent, _PreparedStatePlan … |
| [python/sglang/srt/disaggregation/nixl/packed.py :L14-L38](../../../../OSS/sglang/python/sglang/srt/disaggregation/nixl/packed.py#L14-L38) | .py | defines: _raise_failure, packed_page_indices, PackedKVSender |
| [python/sglang/srt/disaggregation/nixl/transport.py :L27-L51](../../../../OSS/sglang/python/sglang/srt/disaggregation/nixl/transport.py#L27-L51) | .py | defines: Registration, StridedRun, _mem_kind, _nixl_device_id, _expand_runs, NixlRemoteBuffers, NixlHandle, _Layout … |
| [python/sglang/srt/disaggregation/pp_consensus_store.py :L23-L47](../../../../OSS/sglang/python/sglang/srt/disaggregation/pp_consensus_store.py#L23-L47) | .py | defines: _OpKind, _ReplicationOp, PPConsensusStore |
| [python/sglang/srt/disaggregation/prefill.py :L141-L165](../../../../OSS/sglang/python/sglang/srt/disaggregation/prefill.py#L141-L165) | .py | doc: Life cycle of a request in the prefill server defines: should_force_retry, clamp_kv_send_end, _uses_write_through_cache, _transfer_start_layer, _DeviceRows, _rows_on_host, _rows_on_dev… |
| [python/sglang/srt/disaggregation/role_switch.py :L30-L54](../../../../OSS/sglang/python/sglang/srt/disaggregation/role_switch.py#L30-L54) | .py | doc: Runtime prefill<->decode role switching for PD disaggregation. defines: PdRoleSwitchRestart, run_event_loop_supervisor, handle_pd_role_switch, _reject_reason, _current_kv_manager, tear… |
| [python/sglang/srt/disaggregation/transport/__init__.py](../../../../OSS/sglang/python/sglang/srt/disaggregation/transport/__init__.py) | .py | Python implementation/support module; follow imports and callers. |
| [python/sglang/srt/disaggregation/transport/base.py :L20-L44](../../../../OSS/sglang/python/sglang/srt/disaggregation/transport/base.py#L20-L44) | .py | doc: Per-backend transport interface of PD disaggregation (RFC #46455). defines: BufferKey, RemoteBuffers, Handle, Status, Result, Copy, Transport |
| [python/sglang/srt/disaggregation/utils.py :L70-L94](../../../../OSS/sglang/python/sglang/srt/disaggregation/utils.py#L70-L94) | .py | defines: pp_sync_polls, poll_and_all_reduce_pp, poll_and_all_reduce_prefill_pp, get_dsa_seed_metadata_dim, get_qsa_pending_state_indices, end_network_transfer, record_network_transfer, _sta… |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
