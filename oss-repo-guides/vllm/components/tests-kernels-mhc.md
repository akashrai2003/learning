# Tests / Kernels / Mhc

**Repository:** vLLM · **Pinned revision:** [`d9c167204953cfa654e512b96453524f756e64e6`](https://github.com/vllm-project/vllm/tree/d9c167204953cfa654e512b96453524f756e64e6) · **Tracked files:** 5

## Component responsibility

This guide groups the tracked files owned by `tests/kernels/mhc` (or this directory’s direct files) into one study unit. Read the files as a connected subsystem: locate the public or local entry point, identify the state it creates and mutates, follow calls into adjacent components, and finish at the tests/build/configuration that enforce its contract. The repository-wide process and request path is in the [vLLM traversal README](../README.md).

## File-by-file map

Each row links to a real source line when the file has a discoverable declaration; the name/docstring note helps you choose what to read first. For every implementation file, continue beyond the first symbol to its callers, helpers, error path, and nearest test.

| Tracked file | Entry symbols / file role |
|---|---|
| [`tests/kernels/mhc/__init__.py`](../../../../OSS/vllm/tests/kernels/mhc/__init__.py) | Regression/integration test surface. Read each assertion with the fixture and the production behavior it protects. |
| [`tests/kernels/mhc/test_mhc_flashinfer_mega.py#L27`](../../../../OSS/vllm/tests/kernels/mhc/test_mhc_flashinfer_mega.py#L27) | Regression/integration test surface: _mega_supported, _weights, _inputs, _mega, _tilelang. Read each assertion with the fixture and the production behavior it protects. **Symbols:** `_mega_supported` (L27), `_weights` (L49), `_inputs` (L60), `_mega` (L71), `_tilelang` (L79), `_reference` (L87), `_errors` (L109), `rel_l2` (L110). |
| [`tests/kernels/mhc/test_mhc_jit_warmup.py#L64`](../../../../OSS/vllm/tests/kernels/mhc/test_mhc_jit_warmup.py#L64) | Regression/integration test surface: test_hc_prenorm_gemm_dispatch_matches_legacy_runtime_config, test_mhc_pre_big_fuse_dispatch_matches_legacy_runtime_config, test_mhc_fused_dispatch_matches_the_launch_config, test_mhc_fused_declines_shapes_it_cannot_tile, test_tilelang_warmup_inputs_reproduce_compile_key. Read each assertion with the fixture and the production behavior it protects. **Symbols:** `test_hc_prenorm_gemm_dispatch_matches_legacy_runtime_config` (L64), `test_mhc_pre_big_fuse_dispatch_matches_legacy_runtime_config` (L81), `test_mhc_fused_dispatch_matches_the_launch_config` (L132), `test_mhc_fused_declines_shapes_it_cannot_tile` (L162), `test_tilelang_warmup_inputs_reproduce_compile_key` (L316). |
| [`tests/kernels/mhc/test_mhc_kernels.py#L67`](../../../../OSS/vllm/tests/kernels/mhc/test_mhc_kernels.py#L67) | Regression/integration test surface: test_deepseek_v41_all_reduce_fusion_requires_kernel_support, test_hc_collapse_preserves_weighted_residual_sum, test_hc_collapse_custom_op_supports_compile, test_v41_dspark_head_collapses_with_last_ffn_mix, make_layer. Read each assertion with the fixture and the production behavior it protects. **Symbols:** `test_deepseek_v41_all_reduce_fusion_requires_kernel_support` (L67), `test_hc_collapse_preserves_weighted_residual_sum` (L116), `test_hc_collapse_custom_op_supports_compile` (L156), `test_v41_dspark_head_collapses_with_last_ffn_mix` (L164), `make_layer` (L176), `forward` (L177), `test_hc_collapse_before_gather_is_bitwise_equal` (L212), `test_deepseek_v41_mhc_pre_delayed` (L245). |
| [`tests/kernels/mhc/test_mhc_tilelang_jit.py#L18`](../../../../OSS/vllm/tests/kernels/mhc/test_mhc_tilelang_jit.py#L18) | Regression/integration test surface: _PassConfigKey, _install_tilelang_stub, _JitImpl, __init__, __call__. Read each assertion with the fixture and the production behavior it protects. **Symbols:** `_PassConfigKey` (L18), `_install_tilelang_stub` (L24), `_JitImpl` (L31), `__init__` (L32), `__call__` (L35), `compile` (L39), `jit` (L43), `decorate` (L44). |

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
