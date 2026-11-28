# Diffusion runtime: distributed

**Scope:** python/sglang/multimodal_gen/runtime/distributed · **Tracked files:** 10 · **Revision:** 0d311f2508d8

Launcher, loader, pipeline, stages and model components collaborate through runtime contracts. Follow a request from config/model selection through stages to output, including residency/offload and output materialization.

## How the files collaborate

The diffusion request selects a model/config, constructs components and stage executors, runs preprocessing/denoising/decoding stages, and materializes output. Follow component residency and device/stream transitions as well as stage contracts; check how cancellation, offload and model-specific pipelines alter the generic path.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 10 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [python/sglang/multimodal_gen/runtime/distributed/__init__.py :L1-L25](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/distributed/__init__.py#L1-L25) | .py | Python implementation/support module; follow imports and callers. |
| [python/sglang/multimodal_gen/runtime/distributed/cfg_parallel_utils.py :L38-L62](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/distributed/cfg_parallel_utils.py#L38-L62) | .py | defines: _run, run_cfg_parallel, run_two_branch_cfg_parallel, dispatch_branches |
| [python/sglang/multimodal_gen/runtime/distributed/cfg_policy.py :L14-L38](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/distributed/cfg_policy.py#L14-L38) | .py | defines: CFGBranch, CFGPolicy, _wrap, _unwrap, _apply_cfg_postprocess, _sp_latent_gather, _apply_cfg_normalization, _rescale_noise_cfg |
| [python/sglang/multimodal_gen/runtime/distributed/communication_op.py :L17-L41](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/distributed/communication_op.py#L17-L41) | .py | defines: tensor_model_parallel_all_reduce, tensor_model_parallel_all_gather, sequence_model_parallel_all_to_all_4D, sequence_model_parallel_all_gather, sequence_model_parallel_all_reduce, c… |
| [python/sglang/multimodal_gen/runtime/distributed/group_coordinator.py :L51-L75](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/distributed/group_coordinator.py#L51-L75) | .py | defines: get_local_torch_device, _resolve_all_to_all_communicator_cls, _get_unique_name, diffusion_all_reduce, _split_tensor_dict, _update_nested_dict, GraphCaptureContext, new_device_group… |
| [python/sglang/multimodal_gen/runtime/distributed/ipc_cuda.py :L34-L58](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/distributed/ipc_cuda.py#L34-L58) | .py | doc: Keep CUDA tensors off the pickle path for local scheduler hops. defines: _producer_key, _retain_producer_tensor, release_retained_producer_tensors, CudaIpcRef, spill_cuda_tensors, mate… |
| [python/sglang/multimodal_gen/runtime/distributed/parallel_groups.py :L7-L31](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/distributed/parallel_groups.py#L7-L31) | .py | defines: Singleton, ProcessGroupSingleton, set_seq_parallel_pg_by_sp_groups |
| [python/sglang/multimodal_gen/runtime/distributed/parallel_state.py :L82-L106](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/distributed/parallel_state.py#L82-L106) | .py | doc: sglang-diffusion distributed state. defines: get_world_group, world_group_is_initialized, init_world_group, _sync_srt_world_group, _clear_srt_world_group, _init_srt_moe_ep_group, _sync… |
| [python/sglang/multimodal_gen/runtime/distributed/sp_shard_utils.py :L33-L57](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/distributed/sp_shard_utils.py#L33-L57) | .py | doc: Unified sequence-parallel shard / pad / gather helpers. defines: SpShard, build_shard_plan, shard_like, shard_seq, gather_seq, shard_seq_prefix, join_seqs, split_seqs … |
| [python/sglang/multimodal_gen/runtime/distributed/utils.py :L40-L64](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/distributed/utils.py#L40-L64) | .py | defines: ensure_divisibility, divide, split_tensor_along_last_dim, StatelessProcessGroup, broadcast_pyobj, generate_masked_orthogonal_rank_groups, RankGenerator |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
