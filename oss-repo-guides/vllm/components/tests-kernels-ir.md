# Tests / Kernels / Ir

**Repository:** vLLM · **Pinned revision:** [`d9c167204953cfa654e512b96453524f756e64e6`](https://github.com/vllm-project/vllm/tree/d9c167204953cfa654e512b96453524f756e64e6) · **Tracked files:** 5

## Component responsibility

This guide groups the tracked files owned by `tests/kernels/ir` (or this directory’s direct files) into one study unit. Read the files as a connected subsystem: locate the public or local entry point, identify the state it creates and mutates, follow calls into adjacent components, and finish at the tests/build/configuration that enforce its contract. The repository-wide process and request path is in the [vLLM traversal README](../README.md).

## File-by-file map

Each row links to a real source line when the file has a discoverable declaration; the name/docstring note helps you choose what to read first. For every implementation file, continue beyond the first symbol to its callers, helpers, error path, and nearest test.

| Tracked file | Entry symbols / file role |
|---|---|
| [`tests/kernels/ir/test_activation.py#L16`](../../../../OSS/vllm/tests/kernels/ir/test_activation.py#L16) | Regression/integration test surface: test_gelu_and_mul_sparse_registration, test_gelu_and_mul_sparse_triton, test_gelu_and_mul_sparse_triton_second_seed, test_gelu_and_mul_sparse_triton_small_sizes, test_gelu_and_mul_sparse_triton_nd_and_empty. Read each assertion with the fixture and the production behavior it protects. **Symbols:** `test_gelu_and_mul_sparse_registration` (L16), `test_gelu_and_mul_sparse_triton` (L32), `test_gelu_and_mul_sparse_triton_second_seed` (L54), `test_gelu_and_mul_sparse_triton_small_sizes` (L71), `test_gelu_and_mul_sparse_triton_nd_and_empty` (L89), `test_gelu_and_mul_sparse_triton_constant_rows` (L108), `test_gelu_and_mul_sparse_triton_nonfinite_gate` (L123), `test_gelu_and_mul_sparse_triton_fallback_conditions` (L135). |
| [`tests/kernels/ir/test_aiter_norm_dispatch.py#L23`](../../../../OSS/vllm/tests/kernels/ir/test_aiter_norm_dispatch.py#L23) | Regression/integration test surface: _qkv_slice_by_head, test_flattenable, test_not_flattenable. Read each assertion with the fixture and the production behavior it protects. **Symbols:** `_qkv_slice_by_head` (L23), `test_flattenable` (L42), `test_not_flattenable` (L57). |
| [`tests/kernels/ir/test_ir_ops.py#L18`](../../../../OSS/vllm/tests/kernels/ir/test_ir_ops.py#L18) | Regression/integration test surface: test_all_ops_have_input_generator. Read each assertion with the fixture and the production behavior it protects. **Symbols:** `test_all_ops_have_input_generator` (L18). |
| [`tests/kernels/ir/test_layernorm.py#L30`](../../../../OSS/vllm/tests/kernels/ir/test_layernorm.py#L30) | Regression/integration test surface: test_rms_norm_registration, TestRMSNorm, test_native_semantics, test_impls, test_torch_opcheck. Read each assertion with the fixture and the production behavior it protects. **Symbols:** `test_rms_norm_registration` (L30), `TestRMSNorm` (L55), `test_native_semantics` (L56), `test_impls` (L95), `test_torch_opcheck` (L129), `test_aiter_rejects_unsupported_dtypes` (L150), `test_vllm_c_rms_norm_accepts_nd_input` (L167), `test_vllm_c_rms_norm_accepts_transposed_input` (L191). |
| [`tests/kernels/ir/test_rotary_embedding.py#L24`](../../../../OSS/vllm/tests/kernels/ir/test_rotary_embedding.py#L24) | Regression/integration test surface: _seed, _inputs, test_rotary_embedding_registration, test_aiter_unsupported_shapes_fall_back, TestRotaryEmbedding. Read each assertion with the fixture and the production behavior it protects. **Symbols:** `_seed` (L24), `_inputs` (L28), `test_rotary_embedding_registration` (L45), `test_aiter_unsupported_shapes_fall_back` (L67), `TestRotaryEmbedding` (L92), `test_native_matches_forward_static` (L94), `test_impls_match_native` (L118), `test_functional_overload_matches_native` (L137). |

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

**Coverage ledger:** 5 tracked paths at `d9c167204953cfa654e512b96453524f756e64e6` are assigned to this page. A file is understood only after you have read its full implementation or identified its generated/binary/vendor provenance and followed its producer/consumer.
