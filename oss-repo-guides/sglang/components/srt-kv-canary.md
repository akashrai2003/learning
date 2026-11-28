# SRT kv canary

**Scope:** python/sglang/srt/kv_canary · **Tracked files:** 57 · **Revision:** 0d311f2508d8

SRT subsystem; follow public entry points into state owners, shared contracts and registered tests.

## How the files collaborate

Use the path and declaration cues below to locate this group’s entrypoint, contract, implementation, configuration/build inputs and nearest tests. Read these linked files in that order, then use repository-wide search to find call sites and consumers; preserve the state and error boundary described above.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 57 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [python/sglang/srt/kv_canary/__init__.py](../../../../OSS/sglang/python/sglang/srt/kv_canary/__init__.py) | .py | Python implementation/support module; follow imports and callers. |
| [python/sglang/srt/kv_canary/api.py :L35-L59](../../../../OSS/sglang/python/sglang/srt/kv_canary/api.py#L35-L59) | .py | defines: torch_reference_conflicts_with_decode_graph, install_canary, _patch_model_forward, _extract_forward_batch |
| [python/sglang/srt/kv_canary/buffer_group.py :L12-L36](../../../../OSS/sglang/python/sglang/srt/kv_canary/buffer_group.py#L12-L36) | .py | defines: PoolKind, CanaryBufferGroup |
| [python/sglang/srt/kv_canary/canary_info/__init__.py](../../../../OSS/sglang/python/sglang/srt/kv_canary/canary_info/__init__.py) | .py | Python implementation/support module; follow imports and callers. |
| [python/sglang/srt/kv_canary/canary_info/aux_output.py :L16-L40](../../../../OSS/sglang/python/sglang/srt/kv_canary/canary_info/aux_output.py#L16-L40) | .py | defines: CanaryInfoDeviceOutput, CanaryInfoHostOutput |
| [python/sglang/srt/kv_canary/canary_info/checker.py :L28-L52](../../../../OSS/sglang/python/sglang/srt/kv_canary/canary_info/checker.py#L28-L52) | .py | defines: CanaryInfoMismatch, CanaryInfoChecker |
| [python/sglang/srt/kv_canary/canary_info/digest.py :L11-L17](../../../../OSS/sglang/python/sglang/srt/kv_canary/canary_info/digest.py#L11-L17) | .py | defines: sampling_digest |
| [python/sglang/srt/kv_canary/canary_info/tokenizer_manager_hook.py :L20-L44](../../../../OSS/sglang/python/sglang/srt/kv_canary/canary_info/tokenizer_manager_hook.py#L20-L44) | .py | defines: ReqStateCanaryInfo, CanaryInfoTokenizerManagerHook, _build_canary_info_checker, _check_canary_infos, _canary_infos_at |
| [python/sglang/srt/kv_canary/capacities.py :L18-L42](../../../../OSS/sglang/python/sglang/srt/kv_canary/capacities.py#L18-L42) | .py | defines: CanaryLaunchCapacities |
| [python/sglang/srt/kv_canary/config.py :L21-L45](../../../../OSS/sglang/python/sglang/srt/kv_canary/config.py#L21-L45) | .py | defines: CanaryMode, _parse_canary_mode, kv_canary_mode, CanaryConfig |
| [python/sglang/srt/kv_canary/endpoint.py :L31-L55](../../../../OSS/sglang/python/sglang/srt/kv_canary/endpoint.py#L31-L55) | .py | defines: CanaryEndpoint, is_sweep_tag, _resolve_canary_buf, _resolve_real_kv_sources, build_endpoints_from_group |
| [python/sglang/srt/kv_canary/expected_inputs.py :L9-L28](../../../../OSS/sglang/python/sglang/srt/kv_canary/expected_inputs.py#L9-L28) | .py | defines: ExpectedInputs |
| [python/sglang/srt/kv_canary/perturb/__init__.py](../../../../OSS/sglang/python/sglang/srt/kv_canary/perturb/__init__.py) | .py | Python implementation/support module; follow imports and callers. |
| [python/sglang/srt/kv_canary/perturb/config.py :L10-L34](../../../../OSS/sglang/python/sglang/srt/kv_canary/perturb/config.py#L10-L34) | .py | defines: TargetGroupKind, PerturbConfig, _parse_target_group_kind_from_env, require_target_group_kind, _parse_target_group_kind |
| [python/sglang/srt/kv_canary/perturb/detokenizer.py :L15-L18](../../../../OSS/sglang/python/sglang/srt/kv_canary/perturb/detokenizer.py#L15-L18) | .py | defines: maybe_perturb_batch_token_id_out |
| [python/sglang/srt/kv_canary/perturb/detokenizer_swap.py :L29-L53](../../../../OSS/sglang/python/sglang/srt/kv_canary/perturb/detokenizer_swap.py#L29-L53) | .py | defines: DetokenizerSwapSide, DetokenizerSwapRecord, DetokenizerSwapConfig, _get_config, maybe_perturb_detokenizer_swap, _swap_due_pairs, _swap_side |
| [python/sglang/srt/kv_canary/perturb/manager.py :L22-L46](../../../../OSS/sglang/python/sglang/srt/kv_canary/perturb/manager.py#L22-L46) | .py | defines: PerturbManager |
| [python/sglang/srt/kv_canary/perturb/next_token_swap.py :L23-L47](../../../../OSS/sglang/python/sglang/srt/kv_canary/perturb/next_token_swap.py#L23-L47) | .py | doc: Swap two requests' sampled next tokens at the sampler exit. defines: NextTokenSwapConfig, _get_config, maybe_perturb_swap_next_tokens |
| [python/sglang/srt/kv_canary/perturb/real_kv_post_forward.py :L35-L59](../../../../OSS/sglang/python/sglang/srt/kv_canary/perturb/real_kv_post_forward.py#L35-L59) | .py | doc: Pick a random real-KV source byte derived from out_cache_loc and flip it defines: run |
| [python/sglang/srt/kv_canary/perturb/real_kv_unused_cache.py :L35-L59](../../../../OSS/sglang/python/sglang/srt/kv_canary/perturb/real_kv_unused_cache.py#L35-L59) | .py | doc: Flip the first byte of a radix-cached but currently-unused (orphan) slot. defines: run, _pick_sweep_slot_for_group, _translate_full_slots_to_swa_slots |
| [python/sglang/srt/kv_canary/perturb/real_kv_used.py :L38-L62](../../../../OSS/sglang/python/sglang/srt/kv_canary/perturb/real_kv_used.py#L38-L62) | .py | doc: Flip the first byte of a slot currently being used by an active req. defines: run, _pick_active_slot_for_group |
| [python/sglang/srt/kv_canary/perturb/req_to_token.py :L27-L51](../../../../OSS/sglang/python/sglang/srt/kv_canary/perturb/req_to_token.py#L27-L51) | .py | doc: Flip the req_to_token pointer of a currently-active req. defines: run |
| [python/sglang/srt/kv_canary/perturb/slot_picker.py :L15-L39](../../../../OSS/sglang/python/sglang/srt/kv_canary/perturb/slot_picker.py#L15-L39) | .py | defines: ReqToTokenEntry, collect_active_slots, pick_out_cache_loc_slot |
| [python/sglang/srt/kv_canary/perturb/utils.py :L21-L45](../../../../OSS/sglang/python/sglang/srt/kv_canary/perturb/utils.py#L21-L45) | .py | defines: WarmupGate, should_run_perturbation, pick_target_group, flip_random_source_byte_and_log, flip_first_byte_in_source, advance_delivered_counts |
| [python/sglang/srt/kv_canary/plan_input.py :L13-L37](../../../../OSS/sglang/python/sglang/srt/kv_canary/plan_input.py#L13-L37) | .py | defines: PlanInput, _extract_prefix_lens_and_extend_seq_lens |
| [python/sglang/srt/kv_canary/pool_patcher/__init__.py](../../../../OSS/sglang/python/sglang/srt/kv_canary/pool_patcher/__init__.py) | .py | Python implementation/support module; follow imports and callers. |
| [python/sglang/srt/kv_canary/pool_patcher/adapters/__init__.py](../../../../OSS/sglang/python/sglang/srt/kv_canary/pool_patcher/adapters/__init__.py) | .py | Python implementation/support module; follow imports and callers. |
| [python/sglang/srt/kv_canary/pool_patcher/adapters/dsv4.py :L10-L34](../../../../OSS/sglang/python/sglang/srt/kv_canary/pool_patcher/adapters/dsv4.py#L10-L34) | .py | defines: attach_dsv4 |
| [python/sglang/srt/kv_canary/pool_patcher/adapters/mha.py :L13-L37](../../../../OSS/sglang/python/sglang/srt/kv_canary/pool_patcher/adapters/mha.py#L13-L37) | .py | defines: attach_mha |
| [python/sglang/srt/kv_canary/pool_patcher/adapters/swa.py :L15-L39](../../../../OSS/sglang/python/sglang/srt/kv_canary/pool_patcher/adapters/swa.py#L15-L39) | .py | defines: attach_swa, _build_subpool_group |
| [python/sglang/srt/kv_canary/pool_patcher/api.py :L34-L58](../../../../OSS/sglang/python/sglang/srt/kv_canary/pool_patcher/api.py#L34-L58) | .py | defines: register_pool_attacher, attach_canary_buffers |
| [python/sglang/srt/kv_canary/pool_patcher/buf_info_splice.py :L13-L37](../../../../OSS/sglang/python/sglang/srt/kv_canary/pool_patcher/buf_info_splice.py#L13-L37) | .py | defines: patch_buf_info_method, splice_kv_buf_info, _entry_triple, _untranspose_entries |
| [python/sglang/srt/kv_canary/pool_patcher/buffer_alloc.py :L19-L43](../../../../OSS/sglang/python/sglang/srt/kv_canary/pool_patcher/buffer_alloc.py#L19-L43) | .py | defines: resolve_real_kv_read_bytes, alloc_canary_buf, _clip_read_bytes_aligned, make_row_source |
| [python/sglang/srt/kv_canary/pool_patcher/utils.py :L9-L33](../../../../OSS/sglang/python/sglang/srt/kv_canary/pool_patcher/utils.py#L9-L33) | .py | defines: wrap_method |
| [python/sglang/srt/kv_canary/radix_cache_walker.py :L14-L33](../../../../OSS/sglang/python/sglang/srt/kv_canary/radix_cache_walker.py#L14-L33) | .py | defines: walk_radix_cache_for_canary |
| [python/sglang/srt/kv_canary/req_to_expected_token_ids_manager.py :L17-L41](../../../../OSS/sglang/python/sglang/srt/kv_canary/req_to_expected_token_ids_manager.py#L17-L41) | .py | defines: compute_req_all_ids_info, populate_req_to_expected_token_ids |
| [python/sglang/srt/kv_canary/runner/__init__.py](../../../../OSS/sglang/python/sglang/srt/kv_canary/runner/__init__.py) | .py | Python implementation/support module; follow imports and callers. |
| [python/sglang/srt/kv_canary/runner/canary_manager.py :L47-L71](../../../../OSS/sglang/python/sglang/srt/kv_canary/runner/canary_manager.py#L47-L71) | .py | defines: CanaryManager, context_tuple |
| [python/sglang/srt/kv_canary/runner/enable_warner.py :L13-L35](../../../../OSS/sglang/python/sglang/srt/kv_canary/runner/enable_warner.py#L13-L35) | .py | defines: CanaryEnableWarner |
| [python/sglang/srt/kv_canary/runner/future_tensor.py :L18-L42](../../../../OSS/sglang/python/sglang/srt/kv_canary/runner/future_tensor.py#L18-L42) | .py | defines: FutureTensors, DelayedDeviceHostHandler |
| [python/sglang/srt/kv_canary/runner/health_checker.py :L22-L46](../../../../OSS/sglang/python/sglang/srt/kv_canary/runner/health_checker.py#L22-L46) | .py | defines: KernelRunCounterHealthChecker |
| [python/sglang/srt/kv_canary/runner/kernel_launcher.py :L33-L57](../../../../OSS/sglang/python/sglang/srt/kv_canary/runner/kernel_launcher.py#L33-L57) | .py | defines: invoke_plan, launch_endpoints_per_forward, launch_endpoints_sweep, _is_v_half_tag, passes_v_half_gate, _endpoint_belongs_to_group, _canonicalize_boundary_int64 |
| [python/sglang/srt/kv_canary/runner/stats_logger.py :L18-L42](../../../../OSS/sglang/python/sglang/srt/kv_canary/runner/stats_logger.py#L18-L42) | .py | defines: PeriodicCanaryStatsLogger |
| [python/sglang/srt/kv_canary/runner/swa_divergence.py :L28-L52](../../../../OSS/sglang/python/sglang/srt/kv_canary/runner/swa_divergence.py#L28-L52) | .py | defines: SwaDivergenceReporter, SwaDivergenceLog, compute_swa_out_of_window_tokens, compute_swa_full_idx_divergence |
| [python/sglang/srt/kv_canary/runner/sweep.py :L20-L44](../../../../OSS/sglang/python/sglang/srt/kv_canary/runner/sweep.py#L20-L44) | .py | defines: SweepOrchestrator |
| [python/sglang/srt/kv_canary/runner/violation_manager.py :L13-L37](../../../../OSS/sglang/python/sglang/srt/kv_canary/runner/violation_manager.py#L13-L37) | .py | defines: ViolationManager |
| [python/sglang/srt/kv_canary/runner/violation_reporter.py :L17-L41](../../../../OSS/sglang/python/sglang/srt/kv_canary/runner/violation_reporter.py#L17-L41) | .py | defines: _reason_label, ViolationReporter, _canary_kind_label, _format_violation |
| [python/sglang/srt/kv_canary/single_forward_manager/__init__.py](../../../../OSS/sglang/python/sglang/srt/kv_canary/single_forward_manager/__init__.py) | .py | Python implementation/support module; follow imports and callers. |
| [python/sglang/srt/kv_canary/single_forward_manager/data.py :L9-L33](../../../../OSS/sglang/python/sglang/srt/kv_canary/single_forward_manager/data.py#L9-L33) | .py | defines: PostOpsInsideGraphOutputBuffer |
| [python/sglang/srt/kv_canary/single_forward_manager/manager.py :L37-L61](../../../../OSS/sglang/python/sglang/srt/kv_canary/single_forward_manager/manager.py#L37-L61) | .py | defines: _SingleForwardPhase, _torch_reduce_minimum, _PreOpsMaybeInsideGraphOutput, SingleForwardManager, _is_head_tag, _is_tail_tag |
| [python/sglang/srt/kv_canary/state.py :L13-L37](../../../../OSS/sglang/python/sglang/srt/kv_canary/state.py#L13-L37) | .py | defines: ViolationLog, CanaryDeviceState |
| [python/sglang/srt/kv_canary/sweep_plan_builder.py :L14-L38](../../../../OSS/sglang/python/sglang/srt/kv_canary/sweep_plan_builder.py#L14-L38) | .py | defines: build_verify_plan_radix_sweep, _swa_translate |
| [python/sglang/srt/kv_canary/token_oracle/__init__.py](../../../../OSS/sglang/python/sglang/srt/kv_canary/token_oracle/__init__.py) | .py | Python implementation/support module; follow imports and callers. |
| [python/sglang/srt/kv_canary/token_oracle/install.py :L11-L18](../../../../OSS/sglang/python/sglang/srt/kv_canary/token_oracle/install.py#L11-L18) | .py | defines: install_token_oracle_from_env |
| [python/sglang/srt/kv_canary/token_oracle/oracle.py :L9-L33](../../../../OSS/sglang/python/sglang/srt/kv_canary/token_oracle/oracle.py#L9-L33) | .py | defines: TokenOracle, HashOracle, _splitmix64_tensor, _logical_shr, _uint64_mod |
| [python/sglang/srt/kv_canary/token_oracle/oracle_manager.py :L14-L38](../../../../OSS/sglang/python/sglang/srt/kv_canary/token_oracle/oracle_manager.py#L14-L38) | .py | defines: TokenOracleManager, _build_generalized_req_id_per_token, _expand_uniform, select_generalized_req_ids |
| [python/sglang/srt/kv_canary/token_oracle/sampler.py :L20-L44](../../../../OSS/sglang/python/sglang/srt/kv_canary/token_oracle/sampler.py#L20-L44) | .py | defines: install_oracle_sampler, _OracleSampler |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
