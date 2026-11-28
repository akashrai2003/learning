# Diffusion runtime: models/sensenova u1

**Scope:** python/sglang/multimodal_gen/runtime/models/sensenova_u1 · **Tracked files:** 14 · **Revision:** 0d311f2508d8

Launcher, loader, pipeline, stages and model components collaborate through runtime contracts. Follow a request from config/model selection through stages to output, including residency/offload and output materialization.

## How the files collaborate

The diffusion request selects a model/config, constructs components and stage executors, runs preprocessing/denoising/decoding stages, and materializes output. Follow component residency and device/stream transitions as well as stage contracts; check how cancellation, offload and model-specific pipelines alter the generic path.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 14 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [python/sglang/multimodal_gen/runtime/models/sensenova_u1/__init__.py :L1-L24](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/models/sensenova_u1/__init__.py#L1-L24) | .py | doc: SenseNova-U1 native model registration for multimodal generation. |
| [python/sglang/multimodal_gen/runtime/models/sensenova_u1/loader.py :L18-L42](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/models/sensenova_u1/loader.py#L18-L42) | .py | defines: load_model_and_tokenizer |
| [python/sglang/multimodal_gen/runtime/models/sensenova_u1/neo_unify/README.md :L1-L8](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/models/sensenova_u1/neo_unify/README.md#L1-L8) | .md | Headings: SenseNova-U1 Vendored Model Files |
| [python/sglang/multimodal_gen/runtime/models/sensenova_u1/neo_unify/__init__.py :L38-L57](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/models/sensenova_u1/neo_unify/__init__.py#L38-L57) | .py | defines: register |
| [python/sglang/multimodal_gen/runtime/models/sensenova_u1/neo_unify/configuration_neo_chat.py :L14-L38](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/models/sensenova_u1/neo_unify/configuration_neo_chat.py#L14-L38) | .py | defines: _restore_legacy_rope_theta, NEOLLMConfig, NEOMoELLMConfig, _is_moe_llm_config, _build_llm_config, NEOChatConfig |
| [python/sglang/multimodal_gen/runtime/models/sensenova_u1/neo_unify/configuration_neo_vit.py :L13-L37](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/models/sensenova_u1/neo_unify/configuration_neo_vit.py#L13-L37) | .py | defines: _as_singleton_tuple, NEOVisionConfig |
| [python/sglang/multimodal_gen/runtime/models/sensenova_u1/neo_unify/conversation.py :L17-L41](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/models/sensenova_u1/neo_unify/conversation.py#L17-L41) | .py | doc: Conversation prompt templates. defines: SeparatorStyle, Conversation, register_conv_template, get_conv_template |
| [python/sglang/multimodal_gen/runtime/models/sensenova_u1/neo_unify/modeling_fm_modules.py :L10-L34](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/models/sensenova_u1/neo_unify/modeling_fm_modules.py#L10-L34) | .py | defines: modulate, _timestep_freqs, TimestepEmbedder, ResBlock, FlowMatchingHead, SimpleMLPAdaLN, FinalLayer, ConvDecoder |
| [python/sglang/multimodal_gen/runtime/models/sensenova_u1/neo_unify/modeling_neo_chat.py :L33-L57](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/models/sensenova_u1/neo_unify/modeling_neo_chat.py#L33-L57) | .py | defines: version_cmp, _copy_right_aligned_prefix_bnsd, prepare_flash_kv_cache, clear_flash_kv_cache, optimized_scale, _randn_with_seed, NEOChatModel |
| [python/sglang/multimodal_gen/runtime/models/sensenova_u1/neo_unify/modeling_neo_vit.py :L14-L38](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/models/sensenova_u1/neo_unify/modeling_neo_vit.py#L14-L38) | .py | defines: precompute_rope_freqs_sincos, build_abs_positions_from_grid_hw, apply_rotary_emb_1d, apply_2d_rotary_pos_emb, NEOVisionEmbeddings, NEOVisionModel |
| [python/sglang/multimodal_gen/runtime/models/sensenova_u1/neo_unify/modeling_qwen3.py :L55-L79](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/models/sensenova_u1/neo_unify/modeling_qwen3.py#L55-L79) | .py | defines: npu_fia_available, set_attn_backend, get_attn_backend, effective_attn_backend, _sdpa_attn_func, _flash_or_sdpa, position_ids_from_indexes, create_block_causal_mask … |
| [python/sglang/multimodal_gen/runtime/models/sensenova_u1/neo_unify/modeling_qwen3_moe.py :L19-L43](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/models/sensenova_u1/neo_unify/modeling_qwen3_moe.py#L19-L43) | .py | defines: Qwen3MoeMLP, Qwen3MoeSparseMoeBlock, Qwen3MoeDecoderLayer, Qwen3MoePreTrainedModel, Qwen3MoeModel, Qwen3MoeForCausalLM |
| [python/sglang/multimodal_gen/runtime/models/sensenova_u1/neo_unify/transformers_compat.py :L26-L50](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/models/sensenova_u1/neo_unify/transformers_compat.py#L26-L50) | .py | doc: Small compatibility seams for the supported Transformers 4/5 window. defines: _parameter_names, causal_mask_kwargs, tied_weights_keys |
| [python/sglang/multimodal_gen/runtime/models/sensenova_u1/neo_unify/utils.py :L1-L21](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/models/sensenova_u1/neo_unify/utils.py#L1-L21) | .py | Python implementation/support module; follow imports and callers. |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
