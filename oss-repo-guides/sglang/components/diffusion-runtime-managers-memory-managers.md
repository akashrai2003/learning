# Diffusion runtime: managers/memory managers

**Scope:** python/sglang/multimodal_gen/runtime/managers/memory_managers · **Tracked files:** 12 · **Revision:** 0d311f2508d8

Launcher, loader, pipeline, stages and model components collaborate through runtime contracts. Follow a request from config/model selection through stages to output, including residency/offload and output materialization.

## How the files collaborate

The diffusion request selects a model/config, constructs components and stage executors, runs preprocessing/denoising/decoding stages, and materializes output. Follow component residency and device/stream transitions as well as stage contracts; check how cancellation, offload and model-specific pipelines alter the generic path.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 12 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [python/sglang/multimodal_gen/runtime/managers/memory_managers/auto_residency.py :L107-L131](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/managers/memory_managers/auto_residency.py#L107-L131) | .py | doc: Warmup memory estimates for the default workload. defines: AutoResidencyRollbackError, describe_error, WarmupMemoryRecord, ResidencyTarget, DefaultWorkload, RankResidencyReport, AutoRe… |
| [python/sglang/multimodal_gen/runtime/managers/memory_managers/component_loading_order.py :L24-L48](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/managers/memory_managers/component_loading_order.py#L24-L48) | .py | doc: Memory-aware ordering for pipeline component weight loads to avoid OOM while loading. defines: ComponentLoadSpec, _component_variant_priority, component_load_risk_rank, _safe_file_size… |
| [python/sglang/multimodal_gen/runtime/managers/memory_managers/component_manager.py :L40-L64](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/managers/memory_managers/component_manager.py#L40-L64) | .py | defines: ComponentUse, ResidencyState, ResidencyBatch, ComponentResidencyStage, ComponentResidencyPipeline, build_component_residency_strategy, ComponentResidencyManager, peek_global_compon… |
| [python/sglang/multimodal_gen/runtime/managers/memory_managers/component_residency.py :L33-L57](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/managers/memory_managers/component_residency.py#L33-L57) | .py | doc: Parsing and resolution for component residency CLI modes. defines: ComponentResidencyError, normalize_component_residency, component_residency_selector_matches, resolve_component_resid… |
| [python/sglang/multimodal_gen/runtime/managers/memory_managers/component_residency_strategies.py :L48-L72](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/managers/memory_managers/component_residency_strategies.py#L48-L72) | .py | doc: Runtime strategies used by the component residency manager. defines: _module_to_local_device, _module_reference_tensor, _module_ready_on_local_device, _cpu_module_nbytes, _device_free_… |
| [python/sglang/multimodal_gen/runtime/managers/memory_managers/host_memory_breakdown.py :L22-L46](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/managers/memory_managers/host_memory_breakdown.py#L22-L46) | .py | doc: Where a worker's host memory sits, by component and by kind. defines: _file_backed_ranges, _kind, _anon_vmas, _file_mapping_cow, _mallinfo, _sample_anon_vma, _tensor_ptrs_inside, _smap… |
| [python/sglang/multimodal_gen/runtime/managers/memory_managers/host_memory_budget.py :L55-L79](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/managers/memory_managers/host_memory_budget.py#L55-L79) | .py | doc: How much host memory this process may still commit, and to what. defines: _read_int, _own_cgroup_path, _cgroup_dirs, _cgroup_file_cache_bytes, cgroup_memory_limit_bytes, physical_host_… |
| [python/sglang/multimodal_gen/runtime/managers/memory_managers/layerwise_offload.py :L68-L92](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/managers/memory_managers/layerwise_offload.py#L68-L92) | .py | defines: compute_streamed_layers, _resolve_submodule, _host_resident_tables, detach_host_resident_tables, restore_host_resident_tables, _install_host_gather_hooks, _willneed_headroom_ok, ad… |
| [python/sglang/multimodal_gen/runtime/managers/memory_managers/layerwise_offload_components.py :L77-L101](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/managers/memory_managers/layerwise_offload_components.py#L77-L101) | .py | defines: component_base_name, is_dit_component_name, is_legacy_dit_offload_component_name, normalize_cpu_offload_components, cpu_offload_component_matches, is_text_encoder_component_name, i… |
| [python/sglang/multimodal_gen/runtime/managers/memory_managers/memory_occupation_controller.py :L22-L46](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/managers/memory_managers/memory_occupation_controller.py#L22-L46) | .py | defines: _module_to_pinned_cpu, _get_module_device, _move_unregistered_tensors, _release_cuda_graphs, _is_layerwise_offload_managed, MemoryOccupationController |
| [python/sglang/multimodal_gen/runtime/managers/memory_managers/placement_budget.py :L11-L35](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/managers/memory_managers/placement_budget.py#L11-L35) | .py | doc: Joint placement optimization across every constrained memory resource. defines: NoFeasiblePlacementError, PlacementOption, PlacementPlan, _selection_key, _better_same_cost, _dominates,… |
| [python/sglang/multimodal_gen/runtime/managers/memory_managers/weight_snapshot.py :L12-L36](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/managers/memory_managers/weight_snapshot.py#L12-L36) | .py | doc: CPU weight ownership while a snapshot-offloaded component runs on device. defines: weight_snapshot, capture_weight_snapshot, restore_weight_snapshot |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
