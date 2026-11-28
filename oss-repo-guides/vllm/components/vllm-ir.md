# Vllm / Ir

**Repository:** vLLM · **Pinned revision:** [`d9c167204953cfa654e512b96453524f756e64e6`](https://github.com/vllm-project/vllm/tree/d9c167204953cfa654e512b96453524f756e64e6) · **Tracked files:** 8

## Component responsibility

This guide groups the tracked files owned by `vllm/ir` (or this directory’s direct files) into one study unit. Read the files as a connected subsystem: locate the public or local entry point, identify the state it creates and mutates, follow calls into adjacent components, and finish at the tests/build/configuration that enforce its contract. The repository-wide process and request path is in the [vLLM traversal README](../README.md).

## File-by-file map

Each row links to a real source line when the file has a discoverable declaration; the name/docstring note helps you choose what to read first. For every implementation file, continue beyond the first symbol to its callers, helpers, error path, and nearest test.

| Tracked file | Entry symbols / file role |
|---|---|
| [`vllm/ir/__init__.py#L1`](../../../../OSS/vllm/vllm/ir/__init__.py#L1) | Python implementation module. Trace its callers, state owner, return contract, and nearest test. |
| [`vllm/ir/op.py#L26`](../../../../OSS/vllm/vllm/ir/op.py#L26) | `torch.ops` subtree for `lib.ns`; fall back if doc mocks replace `ns`. **Symbols:** `_torch_ops_subtree` (L26), `_validate_name` (L40), `set_default_torch_wrap` (L54), `enable_torch_wrap` (L61), `register_op` (L79), `register_op` (L84), `register_op` (L94), `register_op` (L102). |
| [`vllm/ir/ops/__init__.py#L1`](../../../../OSS/vllm/vllm/ir/ops/__init__.py#L1) | Python implementation module. Trace its callers, state owner, return contract, and nearest test. |
| [`vllm/ir/ops/activation.py#L12`](../../../../OSS/vllm/vllm/ir/ops/activation.py#L12) | Apply Gaussian sparsification, GELU, and gated multiplication. **Symbols:** `gelu_and_mul_sparse` (L12), `_gelu_and_mul_sparse_input_generator` (L26). |
| [`vllm/ir/ops/layernorm.py#L10`](../../../../OSS/vllm/vllm/ir/ops/layernorm.py#L10) | Weighted root-mean-square layer normalization. **Symbols:** `rms_norm` (L10), `_rms_norm_input_generator` (L25), `fused_add_rms_norm` (L44), `_fused_add_rms_norm_input_generator` (L70). |
| [`vllm/ir/ops/rotary_embedding.py#L16`](../../../../OSS/vllm/vllm/ir/ops/rotary_embedding.py#L16) | vLLM IR ops for rotary positional embedding (RoPE). **Symbols:** `_rotate` (L16), `_apply_rope` (L35), `_lookup_cos_sin` (L45), `rotary_embedding` (L59), `_rotary_embedding_fake` (L80), `rotary_embedding_query_only` (L92), `_rotary_embedding_query_only_fake` (L109), `_cos_sin_cache` (L119). |
| [`vllm/ir/tolerances.py#L1`](../../../../OSS/vllm/vllm/ir/tolerances.py#L1) | Python implementation module. Trace its callers, state owner, return contract, and nearest test. |
| [`vllm/ir/util.py#L12`](../../../../OSS/vllm/vllm/ir/util.py#L12) | Utility method to hash the sources of functions or objects. **Symbols:** `hash_source` (L12), `weak_lru_cache` (L37), `wrapper` (L45), `_func` (L47), `inner` (L51), `weak_cache` (L59). |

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

**Coverage ledger:** 8 tracked paths at `d9c167204953cfa654e512b96453524f756e64e6` are assigned to this page. A file is understood only after you have read its full implementation or identified its generated/binary/vendor provenance and followed its producer/consumer.
