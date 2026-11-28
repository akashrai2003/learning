# Vllm / Model Executor / Layers / Hpc

**Repository:** vLLM · **Pinned revision:** [`d9c167204953cfa654e512b96453524f756e64e6`](https://github.com/vllm-project/vllm/tree/d9c167204953cfa654e512b96453524f756e64e6) · **Tracked files:** 5

## Component responsibility

This guide groups the tracked files owned by `vllm/model_executor/layers/hpc` (or this directory’s direct files) into one study unit. Read the files as a connected subsystem: locate the public or local entry point, identify the state it creates and mutates, follow calls into adjacent components, and finish at the tests/build/configuration that enforce its contract. The repository-wide process and request path is in the [vLLM traversal README](../README.md).

## File-by-file map

Each row links to a real source line when the file has a discoverable declaration; the name/docstring note helps you choose what to read first. For every implementation file, continue beyond the first symbol to its callers, helpers, error path, and nearest test.

| Tracked file | Entry symbols / file role |
|---|---|
| [`vllm/model_executor/layers/hpc/__init__.py#L1`](../../../../OSS/vllm/vllm/model_executor/layers/hpc/__init__.py#L1) | Python implementation module. Trace its callers, state owner, return contract, and nearest test. |
| [`vllm/model_executor/layers/hpc/gated_mla.py#L33`](../../../../OSS/vllm/vllm/model_executor/layers/hpc/gated_mla.py#L33) | Enablement gate for the HPC fused gated-MLA GEMM. **Symbols:** `hpc_gated_mla_supported` (L33), `hpc_gated_mla_gemm` (L95). |
| [`vllm/model_executor/layers/hpc/hpc_ihc.py#L48`](../../../../OSS/vllm/vllm/model_executor/layers/hpc/hpc_ihc.py#L48) | HPC fused iHC (independent Hyper-Connections) kernels for HY V4. **Symbols:** `_ihc_supported` (L48), `HpcIHCPre` (L102), `__init__` (L128), `support` (L152), `forward` (L155), `HpcIHCPost` (L173), `__init__` (L181), `support` (L187). |
| [`vllm/model_executor/layers/hpc/hpc_module.py#L6`](../../../../OSS/vllm/vllm/model_executor/layers/hpc/hpc_module.py#L6) | Python implementation module: HpcModule, __init__, support, forward. Trace its callers, state owner, return contract, and nearest test. **Symbols:** `HpcModule` (L6), `__init__` (L7), `support` (L11), `forward` (L14). |
| [`vllm/model_executor/layers/hpc/rope_norm.py#L31`](../../../../OSS/vllm/vllm/model_executor/layers/hpc/rope_norm.py#L31) | HPC fused RoPE + QK-Norm + KV-Cache-Write (+ optional FP8 Q quant). **Symbols:** `QkNormPolicy` (L31), `hpc_rope_norm_forward` (L46), `HpcRopeNorm` (L89), `__init__` (L103), `support` (L166), `register_layer_name` (L201), `forward_native` (L215), `forward_cuda` (L227). |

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
