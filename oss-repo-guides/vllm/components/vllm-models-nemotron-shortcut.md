# Vllm / Models / Nemotron Shortcut

**Repository:** vLLM · **Pinned revision:** [`d9c167204953cfa654e512b96453524f756e64e6`](https://github.com/vllm-project/vllm/tree/d9c167204953cfa654e512b96453524f756e64e6) · **Tracked files:** 21

## Component responsibility

This guide groups the tracked files owned by `vllm/models/nemotron_shortcut` (or this directory’s direct files) into one study unit. Read the files as a connected subsystem: locate the public or local entry point, identify the state it creates and mutates, follow calls into adjacent components, and finish at the tests/build/configuration that enforce its contract. The repository-wide process and request path is in the [vLLM traversal README](../README.md).

## File-by-file map

Each row links to a real source line when the file has a discoverable declaration; the name/docstring note helps you choose what to read first. For every implementation file, continue beyond the first symbol to its callers, helpers, error path, and nearest test.

| Tracked file | Entry symbols / file role |
|---|---|
| [`vllm/models/nemotron_shortcut/__init__.py#L1`](../../../../OSS/vllm/vllm/models/nemotron_shortcut/__init__.py#L1) | Nemotron Shortcut model package. |
| [`vllm/models/nemotron_shortcut/nvidia/__init__.py#L1`](../../../../OSS/vllm/vllm/models/nemotron_shortcut/nvidia/__init__.py#L1) | Python implementation module. Trace its callers, state owner, return contract, and nearest test. |
| [`vllm/models/nemotron_shortcut/nvidia/gdp.py#L45`](../../../../OSS/vllm/vllm/models/nemotron_shortcut/nvidia/gdp.py#L45) | Gated DeltaProduct (GDP) linear-attention mixer for Nemotron Shortcut. **Symbols:** `gdp_state_dtype` (L45), `gdp_state_shape` (L60), `missing_gdp_kernels` (L101), `gdp_prefill` (L114), `_pad_spec_window` (L147), `_make_gdp_sharded_weight_loader` (L152), `weight_loader` (L168), `install_gdp_in_proj_loaders` (L183). |
| [`vllm/models/nemotron_shortcut/nvidia/mlp.py#L18`](../../../../OSS/vllm/vllm/models/nemotron_shortcut/nvidia/mlp.py#L18) | Nemotron Shortcut dense MLP with the soft-clamped squared-ReLU activation. **Symbols:** `NemotronShortcutClampedActivation` (L18), `__init__` (L21), `forward` (L26), `NemotronShortcutMLP` (L34), `__init__` (L35), `forward` (L63). |
| [`vllm/models/nemotron_shortcut/nvidia/model.py#L73`](../../../../OSS/vllm/vllm/models/nemotron_shortcut/nvidia/model.py#L73) | Inference-only Nemotron Shortcut language model for HuggingFace weights. **Symbols:** `NemotronShortcutAttention` (L73), `__init__` (L74), `forward` (L124), `project` (L127), `forward_projected` (L132), `NemotronShortcutSparseAttention` (L138), `__init__` (L139), `forward` (L196). |
| [`vllm/models/nemotron_shortcut/nvidia/moe/__init__.py#L1`](../../../../OSS/vllm/vllm/models/nemotron_shortcut/nvidia/moe/__init__.py#L1) | Nemotron Shortcut's MoE: latent routed experts with a soft-clamped ReLU². |
| [`vllm/models/nemotron_shortcut/nvidia/moe/config.py#L11`](../../../../OSS/vllm/vllm/models/nemotron_shortcut/nvidia/moe/config.py#L11) | The MoE config of Nemotron Shortcut's clamped ReLU² experts. **Symbols:** `NemotronShortcutMoEConfig` (L11), `activation_clamp` (L18). |
| [`vllm/models/nemotron_shortcut/nvidia/moe/experts.py#L81`](../../../../OSS/vllm/vllm/models/nemotron_shortcut/nvidia/moe/experts.py#L81) | Nemotron Shortcut routed experts and their quantization methods. **Symbols:** `DispatchedTokens` (L81), `dispatch_tokens` (L94), `run_experts` (L129), `combine_tokens` (L181), `apply_moe_kernel` (L202), `NemotronShortcutTritonExperts` (L250), `__init__` (L258), `expects_unquantized_inputs` (L270). |
| [`vllm/models/nemotron_shortcut/nvidia/moe/flashinfer.py#L56`](../../../../OSS/vllm/vllm/models/nemotron_shortcut/nvidia/moe/flashinfer.py#L56) | FlashInfer experts that implement Nemotron Shortcut's clamped ReLU². **Symbols:** `_activation_type` (L56), `_cute_dsl_fused_moe` (L65), `has_cutlass_clamped_relu2` (L75), `has_cute_dsl_options` (L80), `has_cute_dsl_mxfp8` (L89), `_clamp_limit` (L102), `_check_aligned` (L111), `_tokens_replicated` (L122). |
| [`vllm/models/nemotron_shortcut/nvidia/moe/kernels.py#L21`](../../../../OSS/vllm/vllm/models/nemotron_shortcut/nvidia/moe/kernels.py#L21) | Triton expert GEMMs for Nemotron Shortcut's clamped ReLU² experts. **Symbols:** `mxfp8_quantize_block` (L21), `_expert_mm` (L37), `_expert_sum` (L127), `routed_experts` (L153). |
| [`vllm/models/nemotron_shortcut/nvidia/moe/layer.py#L39`](../../../../OSS/vllm/vllm/models/nemotron_shortcut/nvidia/moe/layer.py#L39) | Nemotron Shortcut's latent MoE. **Symbols:** `NemotronShortcutMoEOutput` (L39), `__init__` (L42), `forward` (L50), `NemotronShortcutMoE` (L60), `__init__` (L70), `route_logit_space` (L158), `begin_staged` (L180), `receive_staged` (L184). |
| [`vllm/models/nemotron_shortcut/nvidia/moe/runner.py#L63`](../../../../OSS/vllm/vllm/models/nemotron_shortcut/nvidia/moe/runner.py#L63) | A MoE runner whose routing and expert compute are separate graph nodes. **Symbols:** `_Routed` (L63), `_Combined` (L78), `StagedDispatch` (L89), `_launch_on_side_stream` (L106), `_capturing_graph_piece` (L128), `NemotronShortcutMoERunner` (L137), `__init__` (L144), `_op_layer_name` (L154). |
| [`vllm/models/nemotron_shortcut/nvidia/mtp.py#L66`](../../../../OSS/vllm/vllm/models/nemotron_shortcut/nvidia/mtp.py#L66) | Inference-only Nemotron Shortcut multi-token-prediction (MTP) draft head. **Symbols:** `NemotronShortcutMTPLayer` (L66), `__init__` (L69), `forward` (L118), `NemotronShortcutMultiTokenPredictor` (L129), `__init__` (L130), `get_input_embeddings` (L175), `forward` (L178), `NemotronShortcutMTP` (L194). |
| [`vllm/models/nemotron_shortcut/nvidia/sdsa/__init__.py#L1`](../../../../OSS/vllm/vllm/models/nemotron_shortcut/nvidia/sdsa/__init__.py#L1) | SDSA: Nemotron Shortcut's sparse attention layer. |
| [`vllm/models/nemotron_shortcut/nvidia/sdsa/attention.py#L65`](../../../../OSS/vllm/vllm/models/nemotron_shortcut/nvidia/sdsa/attention.py#L65) | The indexer's key cache, a key's value and scale bytes per key. It shares the **Symbols:** `SdsaIndexerCache` (L65), `__init__` (L73), `get_attn_backend` (L80), `nemotron_shortcut_sdsa_indexer` (L91), `nemotron_shortcut_sdsa_indexer_fake` (L102), `_split_at_indexer` (L120), `SdsaBuffers` (L141), `allocate_sdsa_buffers` (L151). |
| [`vllm/models/nemotron_shortcut/nvidia/sdsa/backend.py#L60`](../../../../OSS/vllm/vllm/models/nemotron_shortcut/nvidia/sdsa/backend.py#L60) | The indexer's key cache: packed NVFP4 keys and their scales. **Symbols:** `SdsaIndexerBackend` (L60), `get_name` (L64), `get_builder_cls` (L68), `get_supported_kernel_block_sizes` (L72), `supports_device_cpu_query_lens_mismatch` (L78), `SdsaPagesMetadata` (L83), `SdsaPagesMetadataBuilder` (L92), `__init__` (L97). |
| [`vllm/models/nemotron_shortcut/nvidia/sdsa/flashinfer_ops.py#L36`](../../../../OSS/vllm/vllm/models/nemotron_shortcut/nvidia/sdsa/flashinfer_ops.py#L36) | The kernels SDSA runs, and the startup check that they are installed. **Symbols:** `_missing` (L36), `missing_requirements` (L52), `has_nvfp4_kv_conversion` (L58), `check_requirements` (L71). |
| [`vllm/models/nemotron_shortcut/nvidia/sdsa/kv_cache_grouping.py#L23`](../../../../OSS/vllm/vllm/models/nemotron_shortcut/nvidia/sdsa/kv_cache_grouping.py#L23) | SDSA's KV cache grouping requirement. **Symbols:** `SdsaKVCacheGrouping` (L23), `get_kv_cache_groups` (L28). |
| [`vllm/models/nemotron_shortcut/nvidia/sdsa/mask.py#L11`](../../../../OSS/vllm/vllm/models/nemotron_shortcut/nvidia/sdsa/mask.py#L11) | FA4 mask_mod of the SDSA prefill core: query q_idx of a batch is prefill **Symbols:** `sdsa_mask_mod` (L11). |
| [`vllm/models/nemotron_shortcut/nvidia/sdsa/prefill.py#L68`](../../../../OSS/vllm/vllm/models/nemotron_shortcut/nvidia/sdsa/prefill.py#L68) | SDSA selection: each query row's exact Top-K keys, by one of two selectors. **Symbols:** `SdsaConfig` (L68), `decode` (L93), `prefill` (L104), `fused` (L135), `get_sdsa_config` (L140), `_fused` (L200), `union_group` (L206), `union_columns` (L211). |
| [`vllm/models/nemotron_shortcut/nvidia/vision.py#L107`](../../../../OSS/vllm/vllm/models/nemotron_shortcut/nvidia/vision.py#L107) | Nemotron Shortcut vision-language model. **Symbols:** `resize_video_frame` (L107), `get_video_temporal_patch_size` (L127), `select_video_frame_count` (L162), `pad_to_temporal_multiple` (L183), `group_frames_into_tubelets` (L198), `training_video_frame_times` (L220), `NemotronShortcutVideoBackend` (L302), `_frame_times` (L327). |

## Read the component as a system

1. Start from the file that accepts the component’s input: route/CLI, engine request, model/config loader, operator wrapper, or build target. Write down the exact input type and which validation belongs here.
2. Follow the main implementation symbol into the next owner. Record state before and after, allocations/ownership, synchronization, errors, and observable output.
3. Pair each behavior with the closest test. For CUDA/native code, also trace Python/custom-op registration, CMake source selection, architecture guards, and fallback behavior.
4. Return to the [repository traversal](../README.md) to connect this local module to the full request lifecycle. Read repository `AGENTS.md` before changing a domain; this guide performs no build or tests.

## Questions to answer while reading

- Which invariant does this component own, and which neighboring layer assumes it?
- What happens for unsupported dtype/shape/device, missing dependency, cancellation, and partial failure?
- Which values are borrowed, copied, persisted, sent over IPC, or freed here?
- Which test fails if its public or cross-process contract changes?

**Coverage ledger:** 21 tracked paths at `d9c167204953cfa654e512b96453524f756e64e6` are assigned to this page. A file is understood only after you have read its full implementation or identified its generated/binary/vendor provenance and followed its producer/consumer.
