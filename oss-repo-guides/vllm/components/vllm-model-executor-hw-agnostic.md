# Vllm / Model Executor / Hw Agnostic

**Repository:** vLLM · **Pinned revision:** [`d9c167204953cfa654e512b96453524f756e64e6`](https://github.com/vllm-project/vllm/tree/d9c167204953cfa654e512b96453524f756e64e6) · **Tracked files:** 6

## Component responsibility

This guide groups the tracked files owned by `vllm/model_executor/hw_agnostic` (or this directory’s direct files) into one study unit. Read the files as a connected subsystem: locate the public or local entry point, identify the state it creates and mutates, follow calls into adjacent components, and finish at the tests/build/configuration that enforce its contract. The repository-wide process and request path is in the [vLLM traversal README](../README.md).

## File-by-file map

Each row links to a real source line when the file has a discoverable declaration; the name/docstring note helps you choose what to read first. For every implementation file, continue beyond the first symbol to its callers, helpers, error path, and nearest test.

| Tracked file | Entry symbols / file role |
|---|---|
| [`vllm/model_executor/hw_agnostic/__init__.py#L1`](../../../../OSS/vllm/vllm/model_executor/hw_agnostic/__init__.py#L1) | Python implementation module. Trace its callers, state owner, return contract, and nearest test. |
| [`vllm/model_executor/hw_agnostic/_resolve.py#L16`](../../../../OSS/vllm/vllm/model_executor/hw_agnostic/_resolve.py#L16) | Import `hw_agnostic.layers.<module>`, or return None if there is none. **Symbols:** `_import_hw_agnostic` (L16), `resolve` (L31), `MySiluAndMul` (L50). |
| [`vllm/model_executor/hw_agnostic/custom_op.py#L25`](../../../../OSS/vllm/vllm/model_executor/hw_agnostic/custom_op.py#L25) | The out-of-tree override registered for `cls` as `name`, else `cls`. **Symbols:** `maybe_get_oot_by_class` (L25), `_class_to_instantiate` (L32), `PluggableLayer` (L71), `__new__` (L85), `register` (L99), `decorator` (L100), `register_oot` (L113), `decorator` (L114). |
| [`vllm/model_executor/hw_agnostic/layers/__init__.py#L1`](../../../../OSS/vllm/vllm/model_executor/hw_agnostic/layers/__init__.py#L1) | Python implementation module. Trace its callers, state owner, return contract, and nearest test. |
| [`vllm/model_executor/hw_agnostic/layers/activation.py#L10`](../../../../OSS/vllm/vllm/model_executor/hw_agnostic/layers/activation.py#L10) | SwiGLU: `x -> silu(x[:d]) * x[d:]` where `d = x.shape[-1] // 2`. **Symbols:** `SiluAndMul` (L10), `forward_native` (L13), `get_act_and_mul_fn` (L25). |
| [`vllm/model_executor/hw_agnostic/layers/layernorm.py#L11`](../../../../OSS/vllm/vllm/model_executor/hw_agnostic/layers/layernorm.py#L11) | `x -> w * x / sqrt(E[x^2] + eps)`. With `residual`, fuses **Symbols:** `RMSNorm` (L11), `__init__` (L15), `_rms_norm` (L37), `_fused_add_rms_norm` (L54), `forward_native` (L75), `extra_repr` (L89). |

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
