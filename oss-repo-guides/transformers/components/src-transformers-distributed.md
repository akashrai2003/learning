# Src / Transformers / Distributed

**Repository:** Transformers · **Pinned revision:** [`e5bbd1d6fe33295fa200d34dabfbc20579d249cf`](https://github.com/huggingface/transformers/tree/e5bbd1d6fe33295fa200d34dabfbc20579d249cf) · **Tracked files in this component:** 11

## Component responsibility

This package/module participates in the Transformers runtime. Read the file map from entry point to helper, record input/output types, optional dependencies and state ownership, then find its closest tests and public callers.

This page is both a component walkthrough and a file ledger. It lists every tracked file assigned to this unit exactly once. A symbol/doc heading cue is a navigation aid; read the full implementation and its callers before treating it as understood.

## File-by-file map

| Tracked file | What the file owns / where to start |
|---|---|
| [`src/transformers/distributed/__init__.py`#L1](../../../../OSS/transformers/src/transformers/distributed/__init__.py#L1) | Python implementation/support module |
| [`src/transformers/distributed/checkpoint.py`#L47](../../../../OSS/transformers/src/transformers/distributed/checkpoint.py#L47) | The DTensor hooks used by DCP to save/load a state dict are broken for `_StridedShard` placements.

Example:
    Context:
        - Global tensor: [10, 11, 12, 13, 14, 15, 16, 17]
        - Placement: _StridedShard(dim=0; key declarations: _redistribute_state_dict, _save_model_checkpoint_distributed, consolidate_distributed_checkpoint, is_sharded_checkpoint, _load_model_checkpoint_distributed, save_optimizer_distributed, load_optimizer_distributed, get_distributed_checkpoint_dir **Declarations:** `_redistribute_state_dict` (L47), `_save_model_checkpoint_distributed` (L117), `consolidate_distributed_checkpoint` (L144), `is_sharded_checkpoint` (L168), `_load_model_checkpoint_distributed` (L176), `save_optimizer_distributed` (L201), `load_optimizer_distributed` (L219), `get_distributed_checkpoint_dir` (L243), `_get_resolved_distributed_checkpoint_files` (L258). |
| [`src/transformers/distributed/configuration_utils.py`#L26](../../../../OSS/transformers/src/transformers/distributed/configuration_utils.py#L26) | Configuration for native distributed inference and training with tensor, pipeline, or FSDP2 parallelism.

Args:
    tp_size (`int`, *optional*):
        Number of devices for tensor parallelism. If `None` and `tp_plan` i; key declarations: DistributedConfig **Declarations:** `DistributedConfig` (L26). |
| [`src/transformers/distributed/expert_parallel.py`#L45](../../../../OSS/transformers/src/transformers/distributed/expert_parallel.py#L45) | Expert parallelism (EP) for MoE models: the EP styles and the plan application.; key declarations: ExpertParallelLayer, MoEParamShard, EPImplementation, _AllToAllState, AllToAllEP, AllReduceEP, _uses_megamoe, AutoEP **Declarations:** `ExpertParallelLayer` (L45), `MoEParamShard` (L85), `EPImplementation` (L117), `_AllToAllState` (L151), `AllToAllEP` (L159), `AllReduceEP` (L262), `_uses_megamoe` (L296), `AutoEP` (L301), `MegaMoeEP` (L326), `EPImplementationInterface` (L367), `EpDispatchExpertsParallel` (L379), `apply_expert_parallelism` (L420). |
| [`src/transformers/distributed/fsdp.py`#L45](../../../../OSS/transformers/src/transformers/distributed/fsdp.py#L45) | Check if FSDP is active via Accelerate (env var based) — covers FSDP1 only.; key declarations: is_fsdp_enabled, is_fsdp_managed_module, _get_fsdp_policy_kwargs, _get_input_output_embeddings, is_norm_and_head_pair, _resolve_tied_embed_lm_head_plan, verify_fsdp_plan, apply_fully_sharded_data_parallelism **Declarations:** `is_fsdp_enabled` (L45), `is_fsdp_managed_module` (L54), `_get_fsdp_policy_kwargs` (L68), `_get_input_output_embeddings` (L85), `is_norm_and_head_pair` (L95), `_resolve_tied_embed_lm_head_plan` (L111), `verify_fsdp_plan` (L149), `apply_fully_sharded_data_parallelism` (L176), `get_fsdp_ckpt_kwargs` (L252), `update_fsdp_plugin_peft` (L267). |
| [`src/transformers/distributed/mixin.py`#L58](../../../../OSS/transformers/src/transformers/distributed/mixin.py#L58) | Distributed orchestration and save/load hooks for [`PreTrainedModel`].; key declarations: DistributedMixin **Declarations:** `DistributedMixin` (L58). |
| [`src/transformers/distributed/parallel_utils.py`#L30](../../../../OSS/transformers/src/transformers/distributed/parallel_utils.py#L30) | Registry of the named parallel styles: `tensor_parallel.py` registers the TP styles, `expert_parallel.py` the EP ones.; key declarations: ParallelInterface, replace_layer_number_by_wildcard, _get_parameter_plan, _use_local_dtensor_params **Declarations:** `ParallelInterface` (L30), `replace_layer_number_by_wildcard` (L39), `_get_parameter_plan` (L49), `_use_local_dtensor_params` (L68). |
| [`src/transformers/distributed/pipeline_parallel.py`#L35](../../../../OSS/transformers/src/transformers/distributed/pipeline_parallel.py#L35) | An identity layer replacing modules not owned by the current pipeline stage.; key declarations: _bind_forward_kwargs, PipelineIdentityLayer, PipelineStage, apply_pipeline_parallelism, _hidden_states_shape, _feed_hidden_states_as_input_embeds, pipeline_parallel_naive_forward **Declarations:** `_bind_forward_kwargs` (L35), `PipelineIdentityLayer` (L41), `PipelineStage` (L52), `apply_pipeline_parallelism` (L181), `_hidden_states_shape` (L230), `_feed_hidden_states_as_input_embeds` (L238), `pipeline_parallel_naive_forward` (L245). |
| [`src/transformers/distributed/sharding_utils.py`#L47](../../../../OSS/transformers/src/transformers/distributed/sharding_utils.py#L47) | Shard-on-read: slice a full disk tensor down to this rank's local
DTensor shard, for any combination of placements on a 1-D or n-D mesh.  It's on
read because instructions are made so the cpu only fetches on disk the par; key declarations: DtensorShardOperation, _dtensor_from_local_like, _tied_params_are_equal **Declarations:** `DtensorShardOperation` (L47), `_dtensor_from_local_like` (L334), `_tied_params_are_equal` (L347). |
| [`src/transformers/distributed/tensor_parallel.py`#L53](../../../../OSS/transformers/src/transformers/distributed/tensor_parallel.py#L53) | Verify the TP plan of the model, log a warning if the layers that were not sharded and the rules that were not applied.; key declarations: verify_tp_plan, get_kv_heads_per_rank, TensorParallelLayer, ColwiseParallel, UnitColwiseParallel, RowwiseParallel, UnitRowwiseParallel, EmbeddingParallel **Declarations:** `verify_tp_plan` (L53), `get_kv_heads_per_rank` (L82), `TensorParallelLayer` (L96), `ColwiseParallel` (L143), `UnitColwiseParallel` (L216), `RowwiseParallel` (L281), `UnitRowwiseParallel` (L383), `EmbeddingParallel` (L432), `ReplicatedWithGradAllReduce` (L476), `AllReduceParallel` (L509), `MlaKvAProjParallel` (L522), `SequenceParallel` (L563) … 8 more top-level declarations. |
| [`src/transformers/distributed/utils.py`#L44](../../../../OSS/transformers/src/transformers/distributed/utils.py#L44) | Log a warning once per process, on rank 0 only.; key declarations: _check_distributed_checkpointing_available, _is_torch_distributed_initialized, is_dtensor, _get_torch_distributed_rank, _warning_once_on_rank_zero, _get_torch_distributed_world_size, is_local_dist_rank_0, get_distributed_backend **Declarations:** `_check_distributed_checkpointing_available` (L44), `_is_torch_distributed_initialized` (L49), `is_dtensor` (L55), `_get_torch_distributed_rank` (L63), `_warning_once_on_rank_zero` (L69), `_get_torch_distributed_world_size` (L75), `is_local_dist_rank_0` (L81), `get_distributed_backend` (L95), `_bind_local_device` (L103), `_ensure_torch_distributed` (L113), `_distributed_barrier` (L156), `TransformersDeviceMesh` (L172) … 4 more top-level declarations. |

## Read this component as a system

1. Start from the file that defines the public entry point or main responsibility. Follow imports and callers into the neighboring package instead of reading the list alphabetically.
2. Record the input contract, key state, return/output contract, failure path and external dependencies. For tests, state what regression the assertions would catch.
3. Identify the closest production caller, documentation promise, or CI/test selector. Search adjacent package paths when a file is only a registration, generated artifact, fixture or script.
4. For documentation/assets/configuration, identify the page builder/runtime/test that consumes each file. For generated/vendor/lockfile/binary content, follow its source/provenance rather than treating it as handwritten implementation.

## Questions for the study notebook

- Which layer owns this component’s rule, and which layer consumes its output?
- Which user-visible behavior or test changes if a declaration, config value, or generated file changes?
- What are the important type, shape, serialization, optional-dependency, error and compatibility boundaries?
- Which other component must be read before a safe contribution can be proposed?

**Coverage note:** these 11 paths are assigned to this component at `e5bbd1d6fe33295fa200d34dabfbc20579d249cf`. The ledger confirms repository-path coverage, not that every line of every file has been manually read; generated copies, model fixtures, media, vendored files and translations require the provenance/consumer method described above.
