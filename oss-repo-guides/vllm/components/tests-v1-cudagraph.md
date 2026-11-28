# Tests / V1 / Cudagraph

**Repository:** vLLM · **Pinned revision:** [`d9c167204953cfa654e512b96453524f756e64e6`](https://github.com/vllm-project/vllm/tree/d9c167204953cfa654e512b96453524f756e64e6) · **Tracked files:** 7

## Component responsibility

This guide groups the tracked files owned by `tests/v1/cudagraph` (or this directory’s direct files) into one study unit. Read the files as a connected subsystem: locate the public or local entry point, identify the state it creates and mutates, follow calls into adjacent components, and finish at the tests/build/configuration that enforce its contract. The repository-wide process and request path is in the [vLLM traversal README](../README.md).

## File-by-file map

Each row links to a real source line when the file has a discoverable declaration; the name/docstring note helps you choose what to read first. For every implementation file, continue beyond the first symbol to its callers, helpers, error path, and nearest test.

| Tracked file | Entry symbols / file role |
|---|---|
| [`tests/v1/cudagraph/__init__.py`](../../../../OSS/vllm/tests/v1/cudagraph/__init__.py) | Regression/integration test surface. Read each assertion with the fixture and the production behavior it protects. |
| [`tests/v1/cudagraph/test_breakable_cudagraph.py#L29`](../../../../OSS/vllm/tests/v1/cudagraph/test_breakable_cudagraph.py#L29) | Regression/integration test surface: _enable_breakable_cudagraph, test_piecewise_capture_builds_fresh_metadata_for_both_passes, create_forward_fn, forward_fn, _reset_breakable_tls. Read each assertion with the fixture and the production behavior it protects. **Symbols:** `_enable_breakable_cudagraph` (L29), `test_piecewise_capture_builds_fresh_metadata_for_both_passes` (L43), `create_forward_fn` (L61), `forward_fn` (L66), `_reset_breakable_tls` (L95), `cuda_capture_stream` (L106), `test_decorator_passthrough_outside_capture` (L135), `f` (L141). |
| [`tests/v1/cudagraph/test_cudagraph_dispatch.py#L34`](../../../../OSS/vllm/tests/v1/cudagraph/test_cudagraph_dispatch.py#L34) | Regression/integration test surface: SimpleMLP, __init__, forward, _create_vllm_config, TestCUDAGraphWrapper. Read each assertion with the fixture and the production behavior it protects. **Symbols:** `SimpleMLP` (L34), `__init__` (L35), `forward` (L40), `_create_vllm_config` (L44), `TestCUDAGraphWrapper` (L77), `setup_method` (L78), `test_capture_and_replay` (L84), `test_bypass_on_mode_mismatch` (L137). |
| [`tests/v1/cudagraph/test_cudagraph_manager.py#L46`](../../../../OSS/vllm/tests/v1/cudagraph/test_cudagraph_manager.py#L46) | Regression/integration test surface: _reset_graph_pool_id, _create_vllm_config, test_full_capture_sets_graph_pool_id_before_cuda_graph, create_forward_fn, fake_graph_capture. Read each assertion with the fixture and the production behavior it protects. **Symbols:** `_reset_graph_pool_id` (L46), `_create_vllm_config` (L52), `test_full_capture_sets_graph_pool_id_before_cuda_graph` (L71), `create_forward_fn` (L105), `fake_graph_capture` (L109), `cuda_graph_enter` (L114), `test_piecewise_capture_uses_pcp_dummy_slot_mappings` (L137), `test_dcp_full_capture_has_kv_context` (L190). |
| [`tests/v1/cudagraph/test_cudagraph_mode.py#L44`](../../../../OSS/vllm/tests/v1/cudagraph/test_cudagraph_mode.py#L44) | Regression/integration test surface: test_backend_and_cudagraph_mode_combo, test_cudagraph_compilation_combo, test_breakable_cudagraph_inputs_embeds_debug_replay. Read each assertion with the fixture and the production behavior it protects. **Symbols:** `test_backend_and_cudagraph_mode_combo` (L44), `test_cudagraph_compilation_combo` (L100), `test_breakable_cudagraph_inputs_embeds_debug_replay` (L127). |
| [`tests/v1/cudagraph/test_encoder_cudagraph.py#L57`](../../../../OSS/vllm/tests/v1/cudagraph/test_encoder_cudagraph.py#L57) | Regression/integration test surface: _MockCompilationConfig, __init__, _MockMultimodalConfig, get_limit_per_prompt, _MockModelConfig. Read each assertion with the fixture and the production behavior it protects. **Symbols:** `_MockCompilationConfig` (L57), `__init__` (L60), `_MockMultimodalConfig` (L72), `get_limit_per_prompt` (L75), `_MockModelConfig` (L81), `_MockParallelConfig` (L85), `_MockVllmConfig` (L89), `__init__` (L92). |
| [`tests/v1/cudagraph/test_encoder_only_full_cudagraph.py#L16`](../../../../OSS/vllm/tests/v1/cudagraph/test_encoder_only_full_cudagraph.py#L16) | Regression/integration test surface: _tiny_config, model_path, _last_logprobs, test_encoder_only_full_cudagraph_matches_eager. Read each assertion with the fixture and the production behavior it protects. **Symbols:** `_tiny_config` (L16), `model_path` (L70), `_last_logprobs` (L84), `test_encoder_only_full_cudagraph_matches_eager` (L118). |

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

**Coverage ledger:** 7 tracked paths at `d9c167204953cfa654e512b96453524f756e64e6` are assigned to this page. A file is understood only after you have read its full implementation or identified its generated/binary/vendor provenance and followed its producer/consumer.
