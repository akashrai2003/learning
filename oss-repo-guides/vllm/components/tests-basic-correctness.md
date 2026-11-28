# Tests / Basic Correctness

**Repository:** vLLM · **Pinned revision:** [`d9c167204953cfa654e512b96453524f756e64e6`](https://github.com/vllm-project/vllm/tree/d9c167204953cfa654e512b96453524f756e64e6) · **Tracked files:** 13

## Component responsibility

This guide groups the tracked files owned by `tests/basic_correctness` (or this directory’s direct files) into one study unit. Read the files as a connected subsystem: locate the public or local entry point, identify the state it creates and mutates, follow calls into adjacent components, and finish at the tests/build/configuration that enforce its contract. The repository-wide process and request path is in the [vLLM traversal README](../README.md).

## File-by-file map

Each row links to a real source line when the file has a discoverable declaration; the name/docstring note helps you choose what to read first. For every implementation file, continue beyond the first symbol to its callers, helpers, error path, and nearest test.

| Tracked file | Entry symbols / file role |
|---|---|
| [`tests/basic_correctness/__init__.py`](../../../../OSS/vllm/tests/basic_correctness/__init__.py) | Regression/integration test surface. Read each assertion with the fixture and the production behavior it protects. |
| [`tests/basic_correctness/cpu_offload/__init__.py`](../../../../OSS/vllm/tests/basic_correctness/cpu_offload/__init__.py) | Regression/integration test surface. Read each assertion with the fixture and the production behavior it protects. |
| [`tests/basic_correctness/cpu_offload/test_cpu_offload.py#L24`](../../../../OSS/vllm/tests/basic_correctness/cpu_offload/test_cpu_offload.py#L24) | Regression/integration test surface: test_cpu_offload, test_cpu_offload_online_quantization, test_uva_offloader_skips_meta_weights, test_mrv2_weight_offloading, _is_offloaded. Read each assertion with the fixture and the production behavior it protects. **Symbols:** `test_cpu_offload` (L24), `test_cpu_offload_online_quantization` (L45), `test_uva_offloader_skips_meta_weights` (L59), `test_mrv2_weight_offloading` (L81), `_is_offloaded` (L113), `test_tower_weight_offloading` (L126), `test_transformers_backend_weight_offloading` (L189), `wrap_modules` (L202). |
| [`tests/basic_correctness/memory/__init__.py`](../../../../OSS/vllm/tests/basic_correctness/memory/__init__.py) | Regression/integration test surface. Read each assertion with the fixture and the production behavior it protects. |
| [`tests/basic_correctness/memory/cumem/__init__.py`](../../../../OSS/vllm/tests/basic_correctness/memory/cumem/__init__.py) | Regression/integration test surface. Read each assertion with the fixture and the production behavior it protects. |
| [`tests/basic_correctness/memory/cumem/test_cumem.py#L28`](../../../../OSS/vllm/tests/basic_correctness/memory/cumem/test_cumem.py#L28) | Regression/integration test surface: _get_allocator, mapped_usage, host_cache_bytes, cpu_backups, data_ptrs. Read each assertion with the fixture and the production behavior it protects. **Symbols:** `_get_allocator` (L28), `mapped_usage` (L39), `host_cache_bytes` (L54), `cpu_backups` (L60), `data_ptrs` (L75), `assert_released` (L79), `backup_state` (L85), `sleep_and_check_backups` (L102). |
| [`tests/basic_correctness/memory/sleep_mode/__init__.py`](../../../../OSS/vllm/tests/basic_correctness/memory/sleep_mode/__init__.py) | Regression/integration test surface. Read each assertion with the fixture and the production behavior it protects. |
| [`tests/basic_correctness/memory/sleep_mode/test_process_checkpoint.py#L19`](../../../../OSS/vllm/tests/basic_correctness/memory/sleep_mode/test_process_checkpoint.py#L19) | Regression/integration test surface: _graph_identity, counted_replay, counted_capture, test_process_checkpoint_preserves_outputs_and_graphs, generate. Read each assertion with the fixture and the production behavior it protects. **Symbols:** `_graph_identity` (L19), `counted_replay` (L28), `counted_capture` (L32), `test_process_checkpoint_preserves_outputs_and_graphs` (L55), `generate` (L99). |
| [`tests/basic_correctness/memory/sleep_mode/test_sleep_mode.py#L36`](../../../../OSS/vllm/tests/basic_correctness/memory/sleep_mode/test_sleep_mode.py#L36) | Regression/integration test surface: test_end_to_end, _model_state, test_deep_sleep, _embed_tokens, test_deep_sleep_keeps_preserved_parameters. Read each assertion with the fixture and the production behavior it protects. **Symbols:** `test_end_to_end` (L36), `_model_state` (L83), `test_deep_sleep` (L97), `_embed_tokens` (L131), `test_deep_sleep_keeps_preserved_parameters` (L137), `test_deep_sleep_lora` (L153), `_lora_logits_mapping_correct` (L193), `test_deep_sleep_lora_tp2` (L208). |
| [`tests/basic_correctness/models/__init__.py`](../../../../OSS/vllm/tests/basic_correctness/models/__init__.py) | Regression/integration test surface. Read each assertion with the fixture and the production behavior it protects. |
| [`tests/basic_correctness/models/test_basic_correctness.py#L38`](../../../../OSS/vllm/tests/basic_correctness/models/test_basic_correctness.py#L38) | Regression/integration test surface: _default_target_test_suite, _resolve_target_test_suite, test_vllm_gc_ed, _fix_prompt_embed_outputs, test_models. Read each assertion with the fixture and the production behavior it protects. **Symbols:** `_default_target_test_suite` (L38), `_resolve_target_test_suite` (L69), `test_vllm_gc_ed` (L89), `_fix_prompt_embed_outputs` (L99), `test_models` (L125), `test_models_distributed` (L203), `test_failed_model_execution` (L262), `test_raise_on_logit_nans` (L271). |
| [`tests/basic_correctness/prefetch_offload/__init__.py`](../../../../OSS/vllm/tests/basic_correctness/prefetch_offload/__init__.py) | Regression/integration test surface. Read each assertion with the fixture and the production behavior it protects. |
| [`tests/basic_correctness/prefetch_offload/test_prefetch_offload.py#L8`](../../../../OSS/vllm/tests/basic_correctness/prefetch_offload/test_prefetch_offload.py#L8) | Regression/integration test surface: test_prefetch_offload_llama. Read each assertion with the fixture and the production behavior it protects. **Symbols:** `test_prefetch_offload_llama` (L8). |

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

**Coverage ledger:** 13 tracked paths at `d9c167204953cfa654e512b96453524f756e64e6` are assigned to this page. A file is understood only after you have read its full implementation or identified its generated/binary/vendor provenance and followed its producer/consumer.
