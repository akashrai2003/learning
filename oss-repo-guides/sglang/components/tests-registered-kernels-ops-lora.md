# Registered tests: kernels/ops/lora

**Scope:** test/registered/kernels/ops/lora · **Tracked files:** 27 · **Revision:** 0d311f2508d8

CI-registered behavior with hardware, model, stage and runtime-cost metadata. Read registration constants, fixtures, suite inclusion and source contract together.

## How the files collaborate

Treat each wrapper as the semantic boundary: establish shape/stride/dtype/device constraints, locate dispatch and capability checks, follow JIT/AOT implementation, compare against an independent reference test, then benchmark the same selected branch. Do not infer kernel coverage from the operation filename alone.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 27 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [test/registered/kernels/ops/lora/test_chunked_sgmv_cuda_graph.py :L56-L80](../../../../OSS/sglang/test/registered/kernels/ops/lora/test_chunked_sgmv_cuda_graph.py#L56-L80) | .py | doc: CUDA-graph replay regressions for chunked-SGMV LoRA. defines: _make_batch_info, _set_segment_state, _capture, test_shrink_replay_uses_all_current_segments, test_expand_replay_uses_all_… |
| [test/registered/kernels/ops/lora/test_chunked_sgmv_split_k.py :L44-L68](../../../../OSS/sglang/test/registered/kernels/ops/lora/test_chunked_sgmv_split_k.py#L44-L68) | .py | doc: Chunked-SGMV split-K shrink and compact-expand numerics. defines: _make_batch_info, _set_segment_state, _set_mixed_segment_state, test_split_k_preserves_fp32_partials_and_reduction_tai… |
| [test/registered/kernels/ops/lora/test_dense_lora_backend.py :L39-L63](../../../../OSS/sglang/test/registered/kernels/ops/lora/test_dense_lora_backend.py#L39-L63) | .py | doc: Dense LoRA wrappers against the legacy backend in eager and graph execution. defines: _dist, _pool, _batch, _layers, _prepare_batch, _prepare, test_wrappers_match_legacy, _FixedPlanTab… |
| [test/registered/kernels/ops/lora/test_dense_lora_geometry.py :L32-L56](../../../../OSS/sglang/test/registered/kernels/ops/lora/test_dense_lora_geometry.py#L32-L56) | .py | doc: Expand geometry caching and graph lifetime. defines: _site, _expand, test_cache_normalizes_device_and_keeps_distinct_destination_columns, test_a_captured_graph_keeps_its_tables_when_ot… |
| [test/registered/kernels/ops/lora/test_dense_lora_inkling_sink.py :L47-L71](../../../../OSS/sglang/test/registered/kernels/ops/lora/test_dense_lora_inkling_sink.py#L47-L71) | .py | doc: Inkling sink graph replay across adapter switches, slot swaps and loader reloads. defines: _loaded_v2, _capture, test_v2_graph_replay_follows_adapters_and_slot_swaps, test_w13_reload_t… |
| [test/registered/kernels/ops/lora/test_dense_lora_inkling_sink_matrix.py :L58-L82](../../../../OSS/sglang/test/registered/kernels/ops/lora/test_dense_lora_inkling_sink_matrix.py#L58-L82) | .py | doc: Nightly Inkling sink executor, tail-width, layout and TP-shard matrix. defines: _tiles, _pin_plan, test_v2_tail_width_matches_reference, test_v2_every_executor_family, test_v2_tp4_loca… |
| [test/registered/kernels/ops/lora/test_dense_lora_kernels.py :L57-L81](../../../../OSS/sglang/test/registered/kernels/ops/lora/test_dense_lora_kernels.py#L57-L81) | .py | doc: Dense executors against torch, including stale rank tails and no adapter. defines: _pool, _reference, _batch, _engine, test_engine_matches_reference, test_row_site_with_all_reduce, tes… |
| [test/registered/kernels/ops/lora/test_dense_lora_mla_correction.py :L41-L65](../../../../OSS/sglang/test/registered/kernels/ops/lora/test_dense_lora_mla_correction.py#L41-L65) | .py | doc: Absorbed MLA correction: legacy parity, rounded reference, and graph replay. defines: _batch, _engine, _pool, _attention, _reference, test_correction_matches_legacy_and_reference, test… |
| [test/registered/kernels/ops/lora/test_dense_lora_routing_graph.py :L31-L55](../../../../OSS/sglang/test/registered/kernels/ops/lora/test_dense_lora_routing_graph.py#L31-L55) | .py | doc: Dense route cache lifetime across warmup, capture, and replay. defines: _bind, test_dense_moe_token_route_reuse_graph_replay, test_route_cache_visibility_follows_parallel_stream_joins |
| [test/registered/kernels/ops/lora/test_fused_moe_lora_kernel.py :L27-L51](../../../../OSS/sglang/test/registered/kernels/ops/lora/test_fused_moe_lora_kernel.py#L27-L51) | .py | defines: CEILDIV, assign_loras_to_tokens, assign_experts_to_tokens, use_fused_moe_lora_kernel, use_torch, test_fused_moe_lora_kernel |
| [test/registered/kernels/ops/lora/test_moe_lora_align_block_size.py :L23-L47](../../../../OSS/sglang/test/registered/kernels/ops/lora/test_moe_lora_align_block_size.py#L23-L47) | .py | defines: round_up, CEILDIV, sample_data, test_moe_lora_align_block_size |
| [test/registered/kernels/ops/lora/test_moe_lora_contiguous_row_domain.py :L42-L66](../../../../OSS/sglang/test/registered/kernels/ops/lora/test_moe_lora_contiguous_row_domain.py#L42-L66) | .py | doc: Contiguous row domain on a CUDA device: the dispatch metadata contract and defines: _menu, _shipped_launch, _host_aligned_prefix, _DomainStub, published_server_args, test_contiguous_di… |
| [test/registered/kernels/ops/lora/test_moe_lora_down_b_into_base.py :L42-L66](../../../../OSS/sglang/test/registered/kernels/ops/lora/test_moe_lora_down_b_into_base.py#L42-L66) | .py | doc: MoE LoRA down-B fold parity and CUDA-graph replay. defines: _kernel_case, _pair_to_row_rows, _fp32_finalize_oracle, _post_reorder, test_into_base_matches_the_standalone_downb_plus_post… |
| [test/registered/kernels/ops/lora/test_moe_lora_down_b_into_base_matrix.py :L33-L57](../../../../OSS/sglang/test/registered/kernels/ops/lora/test_moe_lora_down_b_into_base_matrix.py#L33-L57) | .py | doc: Nightly fused-stage parity and unsafe-overlap rejection for the down-B fold. defines: TestDownBIntoBasePlan, test_runner_fused_stages_match_the_materialized_reference |
| [test/registered/kernels/ops/lora/test_moe_lora_fp8_provider_numerics.py :L30-L54](../../../../OSS/sglang/test/registered/kernels/ops/lora/test_moe_lora_fp8_provider_numerics.py#L30-L54) | .py | doc: FP8 providers against FP32 references from dequantized checkpoint bytes. defines: _skip_unless_supported, _block_quant, _case, _quant_info, _gather_pairs, test_fp8_gateup_and_down_matc… |
| [test/registered/kernels/ops/lora/test_moe_lora_fused_dispatch.py :L29-L53](../../../../OSS/sglang/test/registered/kernels/ops/lora/test_moe_lora_fused_dispatch.py#L29-L53) | .py | doc: Dispatch invariants and fused FP8 row-mover/activation parity. defines: _routed_topk_ids, _rand_hidden, _masked_buffers, _assert_matches_reference, test_matches_two_kernel_composition,… |
| [test/registered/kernels/ops/lora/test_moe_lora_masked_capacity_graph.py :L17-L41](../../../../OSS/sglang/test/registered/kernels/ops/lora/test_moe_lora_masked_capacity_graph.py#L17-L41) | .py | doc: CuTe provider replay across slab boundaries. defines: _require_cuda, masked_provider, _capture, _set_routing, _check_pairs, test_masked_capacity_boundary_graphs |
| [test/registered/kernels/ops/lora/test_moe_lora_moe_runner_numerics.py :L43-L67](../../../../OSS/sglang/test/registered/kernels/ops/lora/test_moe_lora_moe_runner_numerics.py#L43-L67) | .py | doc: Per-expert MoE LoRA against independent FP32 and staged-BF16 references, defines: _bind_test_menu, _rand_bf16, _resolve_execution, _make_cpu_tensors, _fp8_blocks, _fp8_groups, _referen… |
| [test/registered/kernels/ops/lora/test_moe_lora_nvfp4_provider_numerics.py :L41-L65](../../../../OSS/sglang/test/registered/kernels/ops/lora/test_moe_lora_nvfp4_provider_numerics.py#L41-L65) | .py | doc: NVFP4 provider against exact dequantization, using the serving repack helper. defines: _skip_unless_supported, _quant_nvfp4, _fake_layer, _marlin_quant_info, test_nvfp4_marlin_gateup_a… |
| [test/registered/kernels/ops/lora/test_moe_lora_per_row_b.py :L51-L75](../../../../OSS/sglang/test/registered/kernels/ops/lora/test_moe_lora_per_row_b.py#L51-L75) | .py | defines: _routing_case, _views, _site_tensors, _destination, test_per_row_matches_grouped_on_identical_inputs, test_per_row_on_slot_planes_matches_reference |
| [test/registered/kernels/ops/lora/test_moe_lora_prepared_input_reuse.py :L34-L58](../../../../OSS/sglang/test/registered/kernels/ops/lora/test_moe_lora_prepared_input_reuse.py#L34-L58) | .py | doc: Prepared-row reuse through BF16/FP8 CuTe GEMMs and graph replay. defines: provider_case, _block_quant, _traffic, _reference, _case, _check, _capture, test_prepared_rows_reused_in_eager… |
| [test/registered/kernels/ops/lora/test_moe_lora_routing.py :L17-L41](../../../../OSS/sglang/test/registered/kernels/ops/lora/test_moe_lora_routing.py#L17-L41) | .py | doc: Numerical routing and CUDA-graph workspace regressions. defines: _tensors, TestMoeLoraRouting |
| [test/registered/kernels/ops/lora/test_moe_lora_schedule_builder.py :L28-L52](../../../../OSS/sglang/test/registered/kernels/ops/lora/test_moe_lora_schedule_builder.py#L28-L52) | .py | doc: Packed schedule coverage, caller-owned output reuse, and geometry admission. defines: _decode, TestMoeLoraScheduleBuilder |
| [test/registered/kernels/ops/lora/test_moe_lora_shared_outer_numerics.py :L35-L59](../../../../OSS/sglang/test/registered/kernels/ops/lora/test_moe_lora_shared_outer_numerics.py#L35-L59) | .py | doc: Shared-outer LoRA against an independent FP32 reference. defines: _published_server_args, _rand_bf16, _make_cpu_tensors, _fp32_reference, _build_runner, _run_once, _skip_unless_support… |
| [test/registered/kernels/ops/lora/test_moe_lora_small_masked_prepare_paths.py :L18-L42](../../../../OSS/sglang/test/registered/kernels/ops/lora/test_moe_lora_small_masked_prepare_paths.py#L18-L42) | .py | doc: Small masked prepare matches standard metadata and live rows, including replay. defines: _provider, _same_rows, test_small_prepare_admission_boundaries, test_single_launch_prepare_matc… |
| [test/registered/kernels/ops/lora/test_virtual_experts_kernels.py :L28-L52](../../../../OSS/sglang/test/registered/kernels/ops/lora/test_virtual_experts_kernels.py#L28-L52) | .py | doc: Sentinel handling in the LoRA virtual-experts kernels. defines: _require_accelerator_device, TestFusedVirtualTopkIdsPreservesSentinels, _AlignBlockSizeSentinelBucketBase, TestAlignBloc… |
| [test/registered/kernels/ops/lora/test_virtual_experts_kernels_matrix.py :L19-L43](../../../../OSS/sglang/test/registered/kernels/ops/lora/test_virtual_experts_kernels_matrix.py#L19-L43) | .py | doc: Capacity, staged-routing and graph-replay matrices for the LoRA defines: TestVirtualExpertsRoutingMatrix |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
