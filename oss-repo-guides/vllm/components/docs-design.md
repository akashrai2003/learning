# Docs / Design

**Repository:** vLLM · **Pinned revision:** [`d9c167204953cfa654e512b96453524f756e64e6`](https://github.com/vllm-project/vllm/tree/d9c167204953cfa654e512b96453524f756e64e6) · **Tracked files:** 32

## Component responsibility

This guide groups the tracked files owned by `docs/design` (or this directory’s direct files) into one study unit. Read the files as a connected subsystem: locate the public or local entry point, identify the state it creates and mutates, follow calls into adjacent components, and finish at the tests/build/configuration that enforce its contract. The repository-wide process and request path is in the [vLLM traversal README](../README.md).

## File-by-file map

Each row links to a real source line when the file has a discoverable declaration; the name/docstring note helps you choose what to read first. For every implementation file, continue beyond the first symbol to its callers, helpers, error path, and nearest test.

| Tracked file | Entry symbols / file role |
|---|---|
| [`docs/design/arch_overview.md#L255`](../../../../OSS/vllm/docs/design/arch_overview.md#L255) | Documentation contract or contributor workflow; connect its promises to the implementation and tests. **Symbols:** `is` (L255), `__init__` (L283), `MyOldModel` (L291), `__init__` (L292), `MyNewModel` (L303), `__init__` (L304). |
| [`docs/design/attention_backends.md#L1`](../../../../OSS/vllm/docs/design/attention_backends.md#L1) | vllm serve <model> --attention-config.backend FLASH_ATTN |
| [`docs/design/cuda_graphs.md#L84`](../../../../OSS/vllm/docs/design/cuda_graphs.md#L84) | Documentation contract or contributor workflow; connect its promises to the implementation and tests. **Symbols:** `BatchDescriptor` (L84), `AttentionCGSupport` (L134). |
| [`docs/design/cuda_graphs_multimodal.md#L78`](../../../../OSS/vllm/docs/design/cuda_graphs_multimodal.md#L78) | Documentation contract or contributor workflow; connect its promises to the implementation and tests. **Symbols:** `BudgetGraphMetadata` (L78). |
| [`docs/design/custom_op.md#L192`](../../../../OSS/vllm/docs/design/custom_op.md#L192) | Documentation contract or contributor workflow; connect its promises to the implementation and tests. **Symbols:** `MMEncoderAttention` (L192), `__init__` (L194), `forward_native` (L206), `forward_cuda` (L216), `forward_cpu` (L226), `forward_xpu` (L236), `forward_tpu` (L246), `CustomMMEncoderAttention` (L282). |
| [`docs/design/dbo.md#L1`](../../../../OSS/vllm/docs/design/dbo.md#L1) | #    S = Shared expert |
| [`docs/design/debug_vllm_compile.md#L1`](../../../../OSS/vllm/docs/design/debug_vllm_compile.md#L1) | tlparse ~/trace_dir/<rank_0_log_file> |
| [`docs/design/endpoint_plugins.md#L14`](../../../../OSS/vllm/docs/design/endpoint_plugins.md#L14) | [project.entry-points."vllm.endpoint_plugins"] **Symbols:** `EndpointPlugin` (L14), `attach_router` (L18), `init_state` (L20), `MyAdminEndpointPlugin` (L62), `attach_router` (L66), `scheduler_config` (L68), `init_state` (L73). |
| [`docs/design/expert_substitution.md#L1`](../../../../OSS/vllm/docs/design/expert_substitution.md#L1) | Documentation contract or contributor workflow; connect its promises to the implementation and tests. |
| [`docs/design/fused_moe_modular_kernel.md#L99`](../../../../OSS/vllm/docs/design/fused_moe_modular_kernel.md#L99) | Documentation contract or contributor workflow; connect its promises to the implementation and tests. **Symbols:** `FusedMoEModularKernel` (L99), `__init__` (L100), `forward` (L107). |
| [`docs/design/fusions.md#L1`](../../../../OSS/vllm/docs/design/fusions.md#L1) | vllm serve meta-llama/Llama-3.1-8B-Instruct -O2 -cc.pass_config.fuse_allreduce_rms=False |
| [`docs/design/hisparse.md#L1`](../../../../OSS/vllm/docs/design/hisparse.md#L1) | Documentation contract or contributor workflow; connect its promises to the implementation and tests. |
| [`docs/design/huggingface_integration.md#L1`](../../../../OSS/vllm/docs/design/huggingface_integration.md#L1) | Documentation contract or contributor workflow; connect its promises to the implementation and tests. |
| [`docs/design/hybrid_kv_cache_manager.md#L1`](../../../../OSS/vllm/docs/design/hybrid_kv_cache_manager.md#L1) | Documentation contract or contributor workflow; connect its promises to the implementation and tests. |
| [`docs/design/io_processor_plugins.md#L15`](../../../../OSS/vllm/docs/design/io_processor_plugins.md#L15) | Documentation contract or contributor workflow; connect its promises to the implementation and tests. **Symbols:** `IOProcessor` (L15), `__init__` (L18), `parse_data` (L23), `merge_sampling_params` (L26), `merge_pooling_params` (L32), `pre_process` (L39), `pre_process_async` (L47), `post_process` (L56). |
| [`docs/design/lora_resolver_plugins.md#L163`](../../../../OSS/vllm/docs/design/lora_resolver_plugins.md#L163) | Documentation contract or contributor workflow; connect its promises to the implementation and tests. **Symbols:** `CustomResolver` (L163), `resolve_lora` (L164), `register_custom_resolver` (L171). |
| [`docs/design/metrics.md#L1`](../../../../OSS/vllm/docs/design/metrics.md#L1) | # TYPE vllm:num_requests_running gauge |
| [`docs/design/mm_processing.md#L1`](../../../../OSS/vllm/docs/design/mm_processing.md#L1) | Documentation contract or contributor workflow; connect its promises to the implementation and tests. |
| [`docs/design/model_runner_v2.md#L60`](../../../../OSS/vllm/docs/design/model_runner_v2.md#L60) | state = StagedWriteTensor(size=(1024, 1000), dtype=torch.int32, device="cuda") **Symbols:** `ModelRunner` (L60), `__init__` (L61), `execute_step` (L67), `ModelRunner` (L87), `__init__` (L88), `execute_step` (L94). |
| [`docs/design/moe_kernel_features.md#L1`](../../../../OSS/vllm/docs/design/moe_kernel_features.md#L1) | Documentation contract or contributor workflow; connect its promises to the implementation and tests. |
| [`docs/design/multiprocessing.md#L1`](../../../../OSS/vllm/docs/design/multiprocessing.md#L1) | Documentation contract or contributor workflow; connect its promises to the implementation and tests. |
| [`docs/design/nixl_kv_cache_lease.md#L1`](../../../../OSS/vllm/docs/design/nixl_kv_cache_lease.md#L1) | Documentation contract or contributor workflow; connect its promises to the implementation and tests. |
| [`docs/design/nixl_kv_push_connector.md#L1`](../../../../OSS/vllm/docs/design/nixl_kv_push_connector.md#L1) | Documentation contract or contributor workflow; connect its promises to the implementation and tests. |
| [`docs/design/optimization_levels.md#L1`](../../../../OSS/vllm/docs/design/optimization_levels.md#L1) | vllm serve RedHatAI/Llama-3.2-1B-FP8 -O1 |
| [`docs/design/paged_attention.md#L1`](../../../../OSS/vllm/docs/design/paged_attention.md#L1) | Documentation contract or contributor workflow; connect its promises to the implementation and tests. |
| [`docs/design/plugin_system.md#L28`](../../../../OSS/vllm/docs/design/plugin_system.md#L28) | Documentation contract or contributor workflow; connect its promises to the implementation and tests. **Symbols:** `register` (L28), `register` (L96). |
| [`docs/design/prefix_caching.md#L107`](../../../../OSS/vllm/docs/design/prefix_caching.md#L107) | Documentation contract or contributor workflow; connect its promises to the implementation and tests. **Symbols:** `KVCacheBlock` (L107). |
| [`docs/design/rocm_octave.md#L1`](../../../../OSS/vllm/docs/design/rocm_octave.md#L1) | Documentation contract or contributor workflow; connect its promises to the implementation and tests. |
| [`docs/design/shm_tensor_arena.md#L123`](../../../../OSS/vllm/docs/design/shm_tensor_arena.md#L123) | Documentation contract or contributor workflow; connect its promises to the implementation and tests. **Symbols:** `_ArenaPickler` (L123), `reducer_override` (L124), `_rebuild_arena_tensor` (L162). |
| [`docs/design/torch_compile.md#L1`](../../../../OSS/vllm/docs/design/torch_compile.md#L1) | Documentation contract or contributor workflow; connect its promises to the implementation and tests. |
| [`docs/design/torch_compile_multimodal.md#L1`](../../../../OSS/vllm/docs/design/torch_compile_multimodal.md#L1) | Documentation contract or contributor workflow; connect its promises to the implementation and tests. |
| [`docs/design/vllm_ir.md#L50`](../../../../OSS/vllm/docs/design/vllm_ir.md#L50) | from torch import Tensor **Symbols:** `rms_norm` (L50), `rms_norm` (L80), `RMSNorm` (L100), `__init__` (L101), `forward` (L106), `dispatch` (L265), `op_name` (L364), `impl_fn` (L488). |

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

**Coverage ledger:** 32 tracked paths at `d9c167204953cfa654e512b96453524f756e64e6` are assigned to this page. A file is understood only after you have read its full implementation or identified its generated/binary/vendor provenance and followed its producer/consumer.
