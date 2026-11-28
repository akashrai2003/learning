# Tests / Kernels / Ultraquant

**Repository:** vLLM · **Pinned revision:** [`d9c167204953cfa654e512b96453524f756e64e6`](https://github.com/vllm-project/vllm/tree/d9c167204953cfa654e512b96453524f756e64e6) · **Tracked files:** 6

## Component responsibility

This guide groups the tracked files owned by `tests/kernels/ultraquant` (or this directory’s direct files) into one study unit. Read the files as a connected subsystem: locate the public or local entry point, identify the state it creates and mutates, follow calls into adjacent components, and finish at the tests/build/configuration that enforce its contract. The repository-wide process and request path is in the [vLLM traversal README](../README.md).

## File-by-file map

Each row links to a real source line when the file has a discoverable declaration; the name/docstring note helps you choose what to read first. For every implementation file, continue beyond the first symbol to its callers, helpers, error path, and nearest test.

| Tracked file | Entry symbols / file role |
|---|---|
| [`tests/kernels/ultraquant/test_config.py#L13`](../../../../OSS/vllm/tests/kernels/ultraquant/test_config.py#L13) | Regression/integration test surface: test_ultraquant_prefers_block_size_64, test_ultraquant_flydsl_decode_routing. Read each assertion with the fixture and the production behavior it protects. **Symbols:** `test_ultraquant_prefers_block_size_64` (L13), `test_ultraquant_flydsl_decode_routing` (L19). |
| [`tests/kernels/ultraquant/test_decode_vs_reference.py#L23`](../../../../OSS/vllm/tests/kernels/ultraquant/test_decode_vs_reference.py#L23) | Regression/integration test surface: _build_paged_cache, _attention_quality, _unified_decode, test_unified_decode_d256_matches_reference. Read each assertion with the fixture and the production behavior it protects. **Symbols:** `_build_paged_cache` (L23), `_attention_quality` (L53), `_unified_decode` (L65), `test_unified_decode_d256_matches_reference` (L83). |
| [`tests/kernels/ultraquant/test_dequant_vs_reference.py#L35`](../../../../OSS/vllm/tests/kernels/ultraquant/test_dequant_vs_reference.py#L35) | Regression/integration test surface: test_full_dequant_matches_reference. Read each assertion with the fixture and the production behavior it protects. **Symbols:** `test_full_dequant_matches_reference` (L35). |
| [`tests/kernels/ultraquant/test_flydsl_decode_d256.py#L26`](../../../../OSS/vllm/tests/kernels/ultraquant/test_flydsl_decode_d256.py#L26) | Regression/integration test surface: _build_paged_cache, test_flydsl_decode_matches_reference. Read each assertion with the fixture and the production behavior it protects. **Symbols:** `_build_paged_cache` (L26), `test_flydsl_decode_matches_reference` (L71). |
| [`tests/kernels/ultraquant/test_seam_contract.py#L22`](../../../../OSS/vllm/tests/kernels/ultraquant/test_seam_contract.py#L22) | Regression/integration test surface: _method_ast, _tq_attrs_read, _tq_attrs_written, test_ultraquant_matches_turboquant_seam_contract. Read each assertion with the fixture and the production behavior it protects. **Symbols:** `_method_ast` (L22), `_tq_attrs_read` (L26), `_tq_attrs_written` (L44), `test_ultraquant_matches_turboquant_seam_contract` (L55). |
| [`tests/kernels/ultraquant/test_store_vs_reference.py#L31`](../../../../OSS/vllm/tests/kernels/ultraquant/test_store_vs_reference.py#L31) | Regression/integration test surface: _make_cache, _read_codes_and_scales, test_store_matches_reference. Read each assertion with the fixture and the production behavior it protects. **Symbols:** `_make_cache` (L31), `_read_codes_and_scales` (L44), `test_store_matches_reference` (L93). |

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

**Coverage ledger:** 6 tracked paths at `d9c167204953cfa654e512b96453524f756e64e6` are assigned to this page. A file is understood only after you have read its full implementation or identified its generated/binary/vendor provenance and followed its producer/consumer.
