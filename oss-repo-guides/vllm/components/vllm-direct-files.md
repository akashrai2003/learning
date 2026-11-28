# Vllm

**Repository:** vLLM · **Pinned revision:** [`d9c167204953cfa654e512b96453524f756e64e6`](https://github.com/vllm-project/vllm/tree/d9c167204953cfa654e512b96453524f756e64e6) · **Tracked files:** 23

## Component responsibility

This guide groups the tracked files owned by `vllm` (or this directory’s direct files) into one study unit. Read the files as a connected subsystem: locate the public or local entry point, identify the state it creates and mutates, follow calls into adjacent components, and finish at the tests/build/configuration that enforce its contract. The repository-wide process and request path is in the [vLLM traversal README](../README.md).

## File-by-file map

Each row links to a real source line when the file has a discoverable declaration; the name/docstring note helps you choose what to read first. For every implementation file, continue beyond the first symbol to its callers, helpers, error path, and nearest test.

| Tracked file | Entry symbols / file role |
|---|---|
| [`vllm/__init__.py#L65`](../../../../OSS/vllm/vllm/__init__.py#L65) | vLLM: a high-throughput and memory-efficient inference engine for LLMs. **Symbols:** `__getattr__` (L65). |
| [`vllm/_aiter_ops.py#L47`](../../../../OSS/vllm/vllm/_aiter_ops.py#L47) | Create the AITER QR communicator used by fused QR+RMSNorm. **Symbols:** `_is_fp8_e4m3_tensor` (L47), `_get_or_create_aiter_qr_rmsnorm_comm` (L51), `_ensure_hipb_mm_extension_initialized` (L106), `is_aiter_found` (L115), `_DlInfo` (L128), `_find_torch_hip_runtime_path` (L140), `_promote_torch_hip_runtime` (L162), `_maybe_promote_torch_hip_runtime` (L197). |
| [`vllm/_cpu_ops.py#L16`](../../../../OSS/vllm/vllm/_cpu_ops.py#L16) | In-place top-p masking using the C++ ternary-search kernel (CPU only). **Symbols:** `register_fake` (L16), `mla_decode_kvcache_cpu` (L25), `gather_mla_context_cache_cpu` (L36), `gather_block_table_cpu` (L61), `compute_slot_mapping_cpu` (L77), `prepare_prefill_inputs_cpu` (L99), `get_prompt_logprobs_token_ids_cpu` (L119), `prepare_pos_seq_lens_cpu` (L135). |
| [`vllm/_custom_ops.py#L22`](../../../../OSS/vllm/vllm/_custom_ops.py#L22) | Allocate the output scale tensor for scaled_fp4_quant. **Symbols:** `register_fake` (L22), `create_fp4_scale_tensor` (L34), `create_fp4_output_tensors` (L66), `_scaled_fp4_quant_fake` (L90), `paged_attention_rocm` (L101), `merge_attn_states` (L150), `rotary_embedding` (L173), `rotary_embedding_out` (L200). |
| [`vllm/_xpu_ops.py#L20`](../../../../OSS/vllm/vllm/_xpu_ops.py#L20) | Custom op wrapping the XPU SYCL GDN kernel for torch.compile. **Symbols:** `register_fake` (L20), `_fp8_gemm_fake` (L31), `_fp8_gemm_w8a16_fake` (L48), `_fp4_gemm_fake` (L62), `_int4_gemm_w4a8_fake` (L80), `_int4_gemm_w4a16_fake` (L100), `_gemma_rms_norm_impl` (L115), `_fused_add_gemma_rms_norm_impl` (L127). |
| [`vllm/collect_env.py#L113`](../../../../OSS/vllm/vllm/collect_env.py#L113) | Return (return-code, stdout, stderr). **Symbols:** `run` (L113), `run_and_read_all` (L141), `run_and_parse_first_match` (L149), `get_conda_packages` (L160), `get_gcc_version` (L175), `get_clang_version` (L179), `get_cmake_version` (L185), `get_nvidia_driver_version` (L189). |
| [`vllm/connections.py#L36`](../../../../OSS/vllm/vllm/connections.py#L36) | Raised when an HTTP response exceeds a caller-supplied byte ceiling. **Symbols:** `HTTPResponseSizeExceededError` (L36), `__init__` (L39), `MediaDownloadSizeExceededError` (L50), `__init__` (L53), `MediaFetchDeadlineExceededError` (L66), `MediaRequestDownloadSizeExceededError` (L70), `MediaRequestDownloadBudget` (L74), `__init__` (L77). |
| [`vllm/env_override.py#L8`](../../../../OSS/vllm/vllm/env_override.py#L8) | Locate the installed torch package without importing it. **Symbols:** `_get_torch_root` (L8), `_get_torch_version_attr` (L20), `_get_torch_cuda_version` (L46), `_maybe_set_cuda_compatibility_path` (L51), `_maybe_promote_torch_symbols_for_rocm` (L97), `_apply_inductor_operator_str_patch` (L208), `operator_str` (L213), `_patch_inductor_operator_str_if_needed` (L222). |
| [`vllm/envs.py#L369`](../../../../OSS/vllm/vllm/envs.py#L369) | Create a lambda that validates environment variable against allowed choices. **Symbols:** `get_default_cache_root` (L369), `get_default_config_root` (L376), `maybe_convert_int` (L383), `maybe_convert_bool` (L389), `maybe_convert_json_str_or_file` (L395), `disable_compile_cache` (L404), `use_aot_compile` (L408), `use_mega_aot_artifact` (L414). |
| [`vllm/exceptions.py#L10`](../../../../OSS/vllm/vllm/exceptions.py#L10) | Custom exceptions for vLLM. **Symbols:** `VLLMError` (L10), `VLLMClientError` (L20), `VLLMServerError` (L24), `VLLMValidationError` (L28), `__init__` (L38), `__str__` (L49), `PromptUpdateMismatchError` (L59), `VLLMNotFoundError` (L63). |
| [`vllm/forward_context.py#L30`](../../../../OSS/vllm/vllm/forward_context.py#L30) | Batch descriptor for cudagraph dispatching. We should keep the num of **Symbols:** `BatchDescriptor` (L30), `_compute_sp_num_tokens` (L56), `DPMetadata` (L77), `make` (L84), `sp_local_sizes` (L106), `get_chunk_sizes_across_dp_rank` (L120), `cu_tokens_across_sp` (L128), `ForwardContext` (L137). |
| [`vllm/logger.py#L37`](../../../../OSS/vllm/vllm/logger.py#L37) | Logging configuration for vLLM. **Symbols:** `_VllmLogRecordFactory` (L37), `__init__` (L40), `__call__` (L43), `set_vllm_process_name` (L54), `_use_color` (L63), `_print_debug_once` (L115), `_print_info_once` (L121), `_print_warning_once` (L127). |
| [`vllm/logits_process.py#L1`](../../../../OSS/vllm/vllm/logits_process.py#L1) | Python implementation module. Trace its callers, state owner, return contract, and nearest test. |
| [`vllm/logprobs.py#L15`](../../../../OSS/vllm/vllm/logprobs.py#L15) | Infos for supporting OpenAI compatible logprobs and token ranks. **Symbols:** `Logprob` (L15), `_fits` (L36), `_Column` (L45), `__init__` (L50), `__len__` (L56), `append` (L59), `view` (L74), `item` (L77). |
| [`vllm/model_inspection.py#L11`](../../../../OSS/vllm/vllm/model_inspection.py#L11) | Model inspection utilities for vLLM. **Symbols:** `_get_module_info` (L11), `_get_child_signature` (L39), `_format_index_ranges` (L47), `_format_module_tree` (L64), `format_model_inspection` (L137), `LayerBackend` (L143), `_dtype_name` (L159), `_describe_kernel` (L163). |
| [`vllm/outputs.py#L23`](../../../../OSS/vllm/vllm/outputs.py#L23) | A request-level error that does not mark the engine as unhealthy. **Symbols:** `RequestError` (L23), `to_exception` (L30), `SamplingMask` (L39), `WeightVersionSpan` (L50), `CompletionOutput` (L59), `finished` (L100), `__repr__` (L103), `PoolingOutput` (L118). |
| [`vllm/pooling_params.py#L18`](../../../../OSS/vllm/vllm/pooling_params.py#L18) | Metadata for worker-side late-interaction scoring. **Symbols:** `LateInteractionParams` (L18), `verify` (L38), `LateChunkingParams` (L55), `__post_init__` (L73), `verify` (L76), `PoolingParams` (L83), `all_parameters` (L128), `valid_parameters` (L132). |
| [`vllm/py.typed#L1`](../../../../OSS/vllm/vllm/py.typed#L1) | Tracked support artifact; identify its producer, consumer, provenance, and whether it is source, generated data, or binary content. |
| [`vllm/sampling_params.py#L49`](../../../../OSS/vllm/vllm/sampling_params.py#L49) | Sampling parameters for text generation. **Symbols:** `_verify_num_sequences` (L49), `validate_thinking_token_budget` (L65), `SamplingType` (L94), `StructuredOutputsParams` (L102), `__post_init__` (L120), `all_constraints_none` (L143), `all_non_structural_tag_constraints_none` (L157), `RepetitionDetectionParams` (L172). |
| [`vllm/scalar_type.py#L13`](../../../../OSS/vllm/vllm/scalar_type.py#L13) | ScalarType can represent a wide range of floating point and integer **Symbols:** `NanRepr` (L13), `ScalarType` (L23), `_floating_point_max_int` (L70), `_floating_point_max` (L102), `_raw_max` (L106), `_raw_min` (L115), `id` (L136), `or_and_advance` (L144). |
| [`vllm/sequence.py#L12`](../../../../OSS/vllm/vllm/sequence.py#L12) | Sequence and its related classes. **Symbols:** `IntermediateTensors` (L12), `__init__` (L20), `__getitem__` (L30), `__setitem__` (L36), `items` (L39), `__len__` (L42), `__eq__` (L45), `__repr__` (L52). |
| [`vllm/tasks.py#L28`](../../../../OSS/vllm/vllm/tasks.py#L28) | Python implementation module: check_removed_pooling_task. Trace its callers, state owner, return contract, and nearest test. **Symbols:** `check_removed_pooling_task` (L28). |
| [`vllm/version.py#L15`](../../../../OSS/vllm/vllm/version.py#L15) | Check whether a given version matches the previous minor version. **Symbols:** `_prev_minor_version_was` (L15), `_prev_minor_version` (L33). |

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

**Coverage ledger:** 23 tracked paths at `d9c167204953cfa654e512b96453524f756e64e6` are assigned to this page. A file is understood only after you have read its full implementation or identified its generated/binary/vendor provenance and followed its producer/consumer.
