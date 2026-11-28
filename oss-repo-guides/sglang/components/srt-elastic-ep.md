# SRT elastic ep

**Scope:** python/sglang/srt/elastic_ep · **Tracked files:** 9 · **Revision:** 0d311f2508d8

SRT subsystem; follow public entry points into state owners, shared contracts and registered tests.

## How the files collaborate

Use the path and declaration cues below to locate this group’s entrypoint, contract, implementation, configuration/build inputs and nearest tests. Read these linked files in that order, then use repository-wide search to find call sites and consumers; preserve the state and error boundary described above.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 9 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [python/sglang/srt/elastic_ep/elastic_ep.py :L34-L58](../../../../OSS/sglang/python/sglang/srt/elastic_ep/elastic_ep.py#L34-L58) | .py | defines: ScaleCohort, register_scale_cohort, get_scale_cohort, validate_scale_cohort_topology, update_dp_attention_for_elastic_ep, register_recover_cohort, clear_recover_cohort, announced_r… |
| [python/sglang/srt/elastic_ep/errors.py :L4-L5](../../../../OSS/sglang/python/sglang/srt/elastic_ep/errors.py#L4-L5) | .py | doc: Elastic EP failures a rank cannot serve through, in a light module raisers share. defines: ElasticLayoutFatal |
| [python/sglang/srt/elastic_ep/expert_backup_client.py :L20-L44](../../../../OSS/sglang/python/sglang/srt/elastic_ep/expert_backup_client.py#L20-L44) | .py | defines: extract_layer_and_expert_id, ExpertBackupClient |
| [python/sglang/srt/elastic_ep/expert_backup_manager.py :L37-L61](../../../../OSS/sglang/python/sglang/srt/elastic_ep/expert_backup_manager.py#L37-L61) | .py | defines: extract_expert_id, ExpertBackupManager, run_expert_backup_manager_process, run_expert_backup_manager |
| [python/sglang/srt/elastic_ep/expert_map_repair.py :L24-L48](../../../../OSS/sglang/python/sglang/srt/elastic_ep/expert_map_repair.py#L24-L48) | .py | doc: Expert-map repair for an elastic shrink. Survivors repair independently without defines: local_relabelled_logicals, repair_orphan_logicals, shrink_expert_metadata |
| [python/sglang/srt/elastic_ep/scale_down_driver.py :L27-L51](../../../../OSS/sglang/python/sglang/srt/elastic_ep/scale_down_driver.py#L27-L51) | .py | doc: Adapter from ``ScaleDownStateMachine`` transitions to their side effects; the two defines: ScaleDownDriver, advance_scale_down |
| [python/sglang/srt/elastic_ep/scale_down_finalizer.py :L32-L56](../../../../OSS/sglang/python/sglang/srt/elastic_ep/scale_down_finalizer.py#L32-L56) | .py | doc: Survivor and retiree tails of a Mooncake-native scale-down. Collaborators arrive by defines: ScaleDownFinalizeResult, retire_and_exit, finalize_scale_down |
| [python/sglang/srt/elastic_ep/scale_down_state.py :L16-L40](../../../../OSS/sglang/python/sglang/srt/elastic_ep/scale_down_state.py#L16-L40) | .py | doc: Mooncake-native scale-down state machine, advanced one stage per scheduler tick. defines: ScaleDownState, ScaleDownStateMachine |
| [python/sglang/srt/elastic_ep/topology.py :L8-L32](../../../../OSS/sglang/python/sglang/srt/elastic_ep/topology.py#L8-L32) | .py | defines: attn_replica_size, validate_matching_attention_topology, physical_ep_size_to_dp_size, physical_ep_rank_to_dp_rank, collapse_physical_rank_status |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
