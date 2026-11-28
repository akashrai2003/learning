# Tests / Models / Flint

**Repository:** vLLM · **Pinned revision:** [`d9c167204953cfa654e512b96453524f756e64e6`](https://github.com/vllm-project/vllm/tree/d9c167204953cfa654e512b96453524f756e64e6) · **Tracked files:** 6

## Component responsibility

This guide groups the tracked files owned by `tests/models/flint` (or this directory’s direct files) into one study unit. Read the files as a connected subsystem: locate the public or local entry point, identify the state it creates and mutates, follow calls into adjacent components, and finish at the tests/build/configuration that enforce its contract. The repository-wide process and request path is in the [vLLM traversal README](../README.md).

## File-by-file map

Each row links to a real source line when the file has a discoverable declaration; the name/docstring note helps you choose what to read first. For every implementation file, continue beyond the first symbol to its callers, helpers, error path, and nearest test.

| Tracked file | Entry symbols / file role |
|---|---|
| [`tests/models/flint/test_decode_attention.py#L26`](../../../../OSS/vllm/tests/models/flint/test_decode_attention.py#L26) | Regression/integration test surface: _make, _reference, _flashinfer, _flint, _rel_err. Read each assertion with the fixture and the production behavior it protects. **Symbols:** `_make` (L26), `_reference` (L47), `_flashinfer` (L66), `_flint` (L84), `_rel_err` (L89), `test_matches_reference_and_flashinfer` (L109), `test_window_crosses_block_boundary` (L124), `test_launch_from_another_stream_waits_for_the_previous_one` (L132). |
| [`tests/models/flint/test_flint_moe.py#L22`](../../../../OSS/vllm/tests/models/flint/test_flint_moe.py#L22) | Regression/integration test surface: _nvfp4, weights, flint_weights, _inputs, _reference. Read each assertion with the fixture and the production behavior it protects. **Symbols:** `_nvfp4` (L22), `weights` (L35), `flint_weights` (L44), `_inputs` (L55), `_reference` (L65), `_rel` (L94), `_run` (L98), `test_dequant_exact` (L111). |
| [`tests/models/flint/test_flint_ops.py#L24`](../../../../OSS/vllm/tests/models/flint/test_flint_ops.py#L24) | Regression/integration test surface: _cases, _nvfp4, _reference, _silu_and_mul_ref, _check. Read each assertion with the fixture and the production behavior it protects. **Symbols:** `_cases` (L24), `_nvfp4` (L34), `_reference` (L47), `_silu_and_mul_ref` (L51), `_check` (L56), `test_gemv_matches_dequantized_reference` (L65), `test_gemv_dequantizes_every_code_exactly` (L72), `test_gemv_strided_input` (L89). |
| [`tests/models/flint/test_gguf_nvfp4.py#L23`](../../../../OSS/vllm/tests/models/flint/test_gguf_nvfp4.py#L23) | Regression/integration test surface: _random_blocks, test_repack_matches_gguf_dequantize, test_unrepresentable_scale_raises, test_iterator_maps_names_and_scales, add_nvfp4. Read each assertion with the fixture and the production behavior it protects. **Symbols:** `_random_blocks` (L23), `test_repack_matches_gguf_dequantize` (L32), `test_unrepresentable_scale_raises` (L43), `test_iterator_maps_names_and_scales` (L50), `add_nvfp4` (L55), `test_find_gguf_file_resolves_hub_repo_ids` (L103). |
| [`tests/models/flint/test_qk_norm_rope.py#L21`](../../../../OSS/vllm/tests/models/flint/test_qk_norm_rope.py#L21) | Regression/integration test surface: test_matches_unfused_ops. Read each assertion with the fixture and the production behavior it protects. **Symbols:** `test_matches_unfused_ops` (L21). |
| [`tests/models/flint/test_qkv_fused.py#L30`](../../../../OSS/vllm/tests/models/flint/test_qkv_fused.py#L30) | Regression/integration test surface: _weights, test_matches_unfused_kernels. Read each assertion with the fixture and the production behavior it protects. **Symbols:** `_weights` (L30), `test_matches_unfused_kernels` (L49). |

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
