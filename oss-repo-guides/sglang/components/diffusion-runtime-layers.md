# Diffusion runtime: layers

**Scope:** python/sglang/multimodal_gen/runtime/layers · **Tracked files:** 15 · **Revision:** 0d311f2508d8

Launcher, loader, pipeline, stages and model components collaborate through runtime contracts. Follow a request from config/model selection through stages to output, including residency/offload and output materialization.

## How the files collaborate

The diffusion request selects a model/config, constructs components and stage executors, runs preprocessing/denoising/decoding stages, and materializes output. Follow component residency and device/stream transitions as well as stage contracts; check how cancellation, offload and model-specific pipelines alter the generic path.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 15 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [python/sglang/multimodal_gen/runtime/layers/__init__.py :L1-L1](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/layers/__init__.py#L1-L1) | .py | Python implementation/support module; follow imports and callers. |
| [python/sglang/multimodal_gen/runtime/layers/activation.py :L34-L58](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/layers/activation.py#L34-L58) | .py | doc: Custom activation functions. defines: SiluAndMul, GeluAndMul, NewGELU, QuickGELU, get_act_fn |
| [python/sglang/multimodal_gen/runtime/layers/custom_op.py :L19-L43](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/layers/custom_op.py#L19-L43) | .py | defines: CustomOp |
| [python/sglang/multimodal_gen/runtime/layers/elementwise.py :L7-L31](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/layers/elementwise.py#L7-L31) | .py | defines: MulAdd |
| [python/sglang/multimodal_gen/runtime/layers/flux3_fused_ops.py :L31-L55](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/layers/flux3_fused_ops.py#L31-L55) | .py | doc: FLUX.3 projection operators with PrimsTS and generic implementations. defines: _base_layer, _lora_active, _lora_delta_kwargs, _prims_ts_method, _unpack_qkv, _Flux3PrimsTsOp, Flux3Linea… |
| [python/sglang/multimodal_gen/runtime/layers/fused_scale_shift_gate.py :L20-L44](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/layers/fused_scale_shift_gate.py#L20-L44) | .py | defines: FusedLayerNormScaleShiftGateSelect01, FusedResidualLayerNormScaleShiftGateSelect01 |
| [python/sglang/multimodal_gen/runtime/layers/layernorm.py :L110-L134](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/layers/layernorm.py#L110-L134) | .py | doc: Custom normalization layers. defines: RMSNorm, RMSNormNoWeight, LayerNorm, FP32LayerNorm, _ensure_contiguous, _is_scalar_or_hidden_modulation, _can_use_npu_fused_scale_shift, _try_npu_… |
| [python/sglang/multimodal_gen/runtime/layers/linear.py :L98-L122](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/layers/linear.py#L98-L122) | .py | defines: _use_flydsl_linear, _uses_weight_loader_v2, adjust_scalar_to_fused_array, _load_tensor_parallel_weight, LinearMethodBase, apply_unquantized_linear, pack_rows_into_one_buffer, rows_… |
| [python/sglang/multimodal_gen/runtime/layers/mlp.py :L26-L50](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/layers/mlp.py#L26-L50) | .py | defines: MLP, FeedForward |
| [python/sglang/multimodal_gen/runtime/layers/moe.py :L12-L36](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/layers/moe.py#L12-L36) | .py | defines: LingBotVideoMLP, LingBotVideoRouter, LingBotVideoGroupedExperts, LingBotVideoSparseMoeBlock |
| [python/sglang/multimodal_gen/runtime/layers/parallel_conv.py :L42-L66](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/layers/parallel_conv.py#L42-L66) | .py | defines: fused_causal_conv3d_cat_pad, disable_spatial_parallel_decode, spatial_parallel_decode_disabled, _parallel_rank_and_world_size, _tensor_pad, _tensor_chunk, _can_fuse_causal_conv3d_c… |
| [python/sglang/multimodal_gen/runtime/layers/usp.py :L41-L65](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/layers/usp.py#L41-L65) | .py | defines: uncached_a2a_staging, drop_a2a_staging_buffers, _a2a_staging_buffer, _usp_all_to_all_single, _usp_all_gather, _usp_all_to_all_single_varlen, _ipc_ready_group, _ipc_varlen_fast … |
| [python/sglang/multimodal_gen/runtime/layers/utils.py :L17-L41](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/layers/utils.py#L17-L41) | .py | doc: Utility methods for model layers. defines: get_group_size, get_group_rank, direct_register_custom_op, CustomOpWrapper, register_custom_op |
| [python/sglang/multimodal_gen/runtime/layers/visual_embedding.py :L34-L58](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/layers/visual_embedding.py#L34-L58) | .py | defines: PatchEmbed, WanCamControlPatchEmbedding, Timesteps, CombinedTimestepGuidanceTextProjEmbeddings, CombinedTimestepTextProjEmbeddings, TimestepEmbedder, timestep_embedding, ModulatePr… |
| [python/sglang/multimodal_gen/runtime/layers/vocab_parallel_embedding.py :L31-L55](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/layers/vocab_parallel_embedding.py#L31-L55) | .py | defines: UnquantizedEmbeddingMethod, pad_vocab_size, vocab_range_from_per_partition_vocab_size, vocab_range_from_global_vocab_size, VocabParallelEmbeddingShardIndices, get_masked_input_and_… |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
