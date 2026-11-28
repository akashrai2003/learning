# SRT eplb

**Scope:** python/sglang/srt/eplb · **Tracked files:** 13 · **Revision:** 0d311f2508d8

SRT subsystem; follow public entry points into state owners, shared contracts and registered tests.

## How the files collaborate

Use the path and declaration cues below to locate this group’s entrypoint, contract, implementation, configuration/build inputs and nearest tests. Read these linked files in that order, then use repository-wide search to find call sites and consumers; preserve the state and error boundary described above.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 13 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [python/sglang/srt/eplb/__init__.py](../../../../OSS/sglang/python/sglang/srt/eplb/__init__.py) | .py | Python implementation/support module; follow imports and callers. |
| [python/sglang/srt/eplb/eplb_algorithms/__init__.py :L9-L33](../../../../OSS/sglang/python/sglang/srt/eplb/eplb_algorithms/__init__.py#L9-L33) | .py | defines: EplbAlgorithm, rebalance_experts, compute_algorithm |
| [python/sglang/srt/eplb/eplb_algorithms/deepseek.py :L8-L32](../../../../OSS/sglang/python/sglang/srt/eplb/eplb_algorithms/deepseek.py#L8-L32) | .py | defines: balanced_packing, _greedy_packing, replicate_experts, rebalance_experts_hierarchical, rebalance_experts |
| [python/sglang/srt/eplb/eplb_algorithms/deepseek_vec.py :L7-L31](../../../../OSS/sglang/python/sglang/srt/eplb/eplb_algorithms/deepseek_vec.py#L7-L31) | .py | defines: pack_groups, make_redundant_experts_chunkwise, decode_rebalance_experts, prefill_rebalance_experts, rebalance_experts |
| [python/sglang/srt/eplb/eplb_algorithms/elasticity_aware.py :L8-L32](../../../../OSS/sglang/python/sglang/srt/eplb/eplb_algorithms/elasticity_aware.py#L8-L32) | .py | defines: rebalance_experts |
| [python/sglang/srt/eplb/eplb_manager.py :L31-L55](../../../../OSS/sglang/python/sglang/srt/eplb/eplb_manager.py#L31-L55) | .py | defines: ExpertLayoutDivergence, EPLBManager, reload_missing_expert_weights, update_expert_location_with_recovery, _chunk_list |
| [python/sglang/srt/eplb/eplb_simulator/__init__.py :L1-L1](../../../../OSS/sglang/python/sglang/srt/eplb/eplb_simulator/__init__.py#L1-L1) | .py | Python implementation/support module; follow imports and callers. |
| [python/sglang/srt/eplb/eplb_simulator/reader.py :L16-L40](../../../../OSS/sglang/python/sglang/srt/eplb/eplb_simulator/reader.py#L16-L40) | .py | defines: read_mode_per_pass |
| [python/sglang/srt/eplb/expert_distribution.py :L68-L92](../../../../OSS/sglang/python/sglang/srt/eplb/expert_distribution.py#L68-L92) | .py | defines: megamoe_prefill_only_recorder_enabled, should_record_forward_pass, should_advance_eplb_counter, _is_model_capture_mode, ExpertDistributionMetrics, ExpertDistributionRecorder, _Expe… |
| [python/sglang/srt/eplb/expert_location.py :L41-L65](../../../../OSS/sglang/python/sglang/srt/eplb/expert_location.py#L41-L65) | .py | defines: _scale_published_ep_size, get_eplb_group, _prefer_same_node_experts, _compute_elastic_expert_layout, ExpertLocationMetadata, format_expert_location_layout, format_expert_location_l… |
| [python/sglang/srt/eplb/expert_location_dispatch.py :L27-L51](../../../../OSS/sglang/python/sglang/srt/eplb/expert_location_dispatch.py#L27-L51) | .py | defines: ExpertLocationDispatchInfo, transform_select_experts_inputs, topk_ids_logical_to_physical, topk_ids_logical_to_physical_and_record, _topk_ids_logical_to_physical_static, _topk_ids_… |
| [python/sglang/srt/eplb/expert_location_updater.py :L43-L67](../../../../OSS/sglang/python/sglang/srt/eplb/expert_location_updater.py#L43-L67) | .py | defines: ExpertLocationUpdater, _update_expert_weights, _update_expert_weights_with_canary, _update_expert_weights_raw, create_temp_buffers, _is_dense, _int64_view, update_expert_weights_si… |
| [python/sglang/srt/eplb/lplb_solver.py :L50-L74](../../../../OSS/sglang/python/sglang/srt/eplb/lplb_solver.py#L50-L74) | .py | doc: LPLBSolver — Linear-Programming Load Balancer for Expert Parallelism. defines: assert_lplb_supported_model, get_global_lplb_solver, set_global_lplb_solver, clear_global_lplb_solvers, L… |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
