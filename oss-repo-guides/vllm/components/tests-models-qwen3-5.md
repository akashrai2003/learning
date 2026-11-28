# Tests / Models / Qwen3 5

**Repository:** vLLM · **Pinned revision:** [`d9c167204953cfa654e512b96453524f756e64e6`](https://github.com/vllm-project/vllm/tree/d9c167204953cfa654e512b96453524f756e64e6) · **Tracked files:** 7

## Component responsibility

This guide groups the tracked files owned by `tests/models/qwen3_5` (or this directory’s direct files) into one study unit. Read the files as a connected subsystem: locate the public or local entry point, identify the state it creates and mutates, follow calls into adjacent components, and finish at the tests/build/configuration that enforce its contract. The repository-wide process and request path is in the [vLLM traversal README](../README.md).

## File-by-file map

Each row links to a real source line when the file has a discoverable declaration; the name/docstring note helps you choose what to read first. For every implementation file, continue beyond the first symbol to its callers, helpers, error path, and nearest test.

| Tracked file | Entry symbols / file role |
|---|---|
| [`tests/models/qwen3_5/__init__.py#L1`](../../../../OSS/vllm/tests/models/qwen3_5/__init__.py#L1) | Regression/integration test surface. Read each assertion with the fixture and the production behavior it protects. |
| [`tests/models/qwen3_5/test_amd_model.py#L21`](../../../../OSS/vllm/tests/models/qwen3_5/test_amd_model.py#L21) | Regression/integration test surface: test_models. Read each assertion with the fixture and the production behavior it protects. **Symbols:** `test_models` (L21). |
| [`tests/models/qwen3_5/test_fused_allreduce_norm_quant.py#L33`](../../../../OSS/vllm/tests/models/qwen3_5/test_fused_allreduce_norm_quant.py#L33) | Regression/integration test surface: _worker, make_linear, run_one, test_forward_fused. Read each assertion with the fixture and the production behavior it protects. **Symbols:** `_worker` (L33), `make_linear` (L70), `run_one` (L114), `test_forward_fused` (L194). |
| [`tests/models/qwen3_5/test_gdn_ba_overlap.py#L18`](../../../../OSS/vllm/tests/models/qwen3_5/test_gdn_ba_overlap.py#L18) | Regression/integration test surface: test_ba_proj_overlaps_on_aux_stream_with_default_linear_backend. Read each assertion with the fixture and the production behavior it protects. **Symbols:** `test_ba_proj_overlaps_on_aux_stream_with_default_linear_backend` (L18). |
| [`tests/models/qwen3_5/test_gemma_add_rms_norm_quant.py#L27`](../../../../OSS/vllm/tests/models/qwen3_5/test_gemma_add_rms_norm_quant.py#L27) | Regression/integration test surface: _fp8_codes, _fp4_codes, _swizzled_sf_rows, test_gemma_add_rms_norm_quant_matches_chain, test_gemma_add_rms_norm_correctness. Read each assertion with the fixture and the production behavior it protects. **Symbols:** `_fp8_codes` (L27), `_fp4_codes` (L33), `_swizzled_sf_rows` (L39), `test_gemma_add_rms_norm_quant_matches_chain` (L67), `test_gemma_add_rms_norm_correctness` (L144). |
| [`tests/models/qwen3_5/xpu_specialized_decode/__init__.py#L1`](../../../../OSS/vllm/tests/models/qwen3_5/xpu_specialized_decode/__init__.py#L1) | Regression/integration test surface. Read each assertion with the fixture and the production behavior it protects. |
| [`tests/models/qwen3_5/xpu_specialized_decode/test_integration.py#L19`](../../../../OSS/vllm/tests/models/qwen3_5/xpu_specialized_decode/test_integration.py#L19) | Regression/integration test surface: _KernelUpdateInfo, _InProcessKernelTransferEngine, init_transfer_engine, start_weight_update, finish_weight_update. Read each assertion with the fixture and the production behavior it protects. **Symbols:** `_KernelUpdateInfo` (L19), `_InProcessKernelTransferEngine` (L23), `init_transfer_engine` (L31), `start_weight_update` (L34), `finish_weight_update` (L37), `shutdown` (L40), `receive_weights` (L44), `_check_xpu_moe_reload` (L53). |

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
